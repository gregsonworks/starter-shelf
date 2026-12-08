#!/usr/bin/env python3
"""decision-batch: run a folder of photos, PDFs and videos against a list of yes or no questions.

Uses Google's Gemini Decisions API (POST /v1beta/decisions, model gemini-decision-1, question
type "noul"), which returns a calibrated probability of YES and a confidence for every question
and generates no text. Standard library only. Needs GEMINI_API_KEY or GOOGLE_API_KEY for `run`.
`estimate` and `questions` never touch the network.

Commands:
  estimate FOLDER --questions FILE   list files, estimate tokens and cost, no API call
  run      FOLDER --questions FILE   sample first, ask for a yes, call the API, write the CSV
  questions FILE                     print the questions as they will be sent
"""
import argparse, base64, csv, datetime, json, math, mimetypes, os, re, shutil, struct, subprocess, sys, time
import urllib.error, urllib.request

MODEL = "gemini-decision-1"
BASE_URL = os.environ.get("DECISION_BATCH_BASE_URL", "https://generativelanguage.googleapis.com")
ENDPOINT = "/v1beta/decisions"
PRICE_PER_MTOK_USD = 0.10          # paid tier, per 1M input tokens (free tier: no charge). Docs: Gemini Decision 1 pricing.
MAX_QUESTIONS = 1000               # per request, per the docs
KEY_RE = re.compile(r"^[A-Za-z0-9_-]{1,64}$")

IMAGE_MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp",
              ".heic": "image/heic", ".heif": "image/heif", ".gif": "image/gif", ".bmp": "image/bmp",
              ".tif": "image/tiff", ".tiff": "image/tiff"}
VIDEO_MIME = {".mp4": "video/mp4", ".mpeg": "video/mpeg", ".mpg": "video/mpeg", ".mov": "video/mov",
              ".avi": "video/avi", ".webm": "video/webm", ".wmv": "video/wmv", ".flv": "video/x-flv",
              ".3gp": "video/3gpp"}
PDF_MIME = {".pdf": "application/pdf"}
# Inline base64 limits from the docs: 100 MB per request, 50 MB for PDFs. Base64 adds a third, so raw limits are lower.
MAX_RAW_BYTES = {"image": 70 * 1024 * 1024, "video": 70 * 1024 * 1024, "document": 37 * 1024 * 1024}

# Token estimates. These are estimates from the public docs, not a bill. Real usage comes back on every call.
IMAGE_TILE_TOKENS = 258
VIDEO_TOKENS_PER_SECOND = 263      # upper figure in the docs; another docs page says about 100 at default resolution
PDF_TOKENS_PER_PAGE = 1100         # about 520 for the page image at medium resolution, plus an allowance for extracted text
QUESTION_OVERHEAD_TOKENS = 30
FALLBACK_VIDEO_BYTES_PER_SECOND = 250_000   # used only when ffprobe is missing


class UserError(Exception):
    pass


# ---------- questions ----------

def load_questions(path, set_vars=None, today=None):
    """Read a question set. JSON: {"name", "context", "questions": [{"id","question","yes_means","no_means"}]}.
    Plain text: one question per line, blank lines and # comments skipped. {today}, {cutoff_30d} (today plus 30 days) and --set values are filled in."""
    try:
        with open(path, encoding="utf-8") as f:
            raw = f.read()
    except OSError as e:
        raise UserError("cannot read questions file: %s" % e)
    day = today or datetime.date.today()
    # Date math is done here in code, not by the model (the docs say compare dates in code).
    values = {"today": day.isoformat(), "cutoff_30d": (day + datetime.timedelta(days=30)).isoformat()}
    values.update(set_vars or {})

    def fill(s):
        return re.sub(r"\{(\w+)\}", lambda m: str(values[m.group(1)]) if m.group(1) in values else m.group(0), s)

    if path.lower().endswith(".json"):
        try:
            data = json.loads(raw)
        except ValueError as e:
            raise UserError("questions file is not valid JSON: %s" % e)
        items, context, name = data.get("questions"), data.get("context", ""), data.get("name", os.path.basename(path))
    else:
        lines = [l.strip() for l in raw.splitlines() if l.strip() and not l.strip().startswith("#")]
        items = [{"id": "q%d" % (i + 1), "question": l} for i, l in enumerate(lines)]
        context, name = "", os.path.basename(path)
    if not isinstance(items, list) or not items:
        raise UserError("the questions file has no questions")
    if len(items) > MAX_QUESTIONS:
        raise UserError("too many questions: %d (the API takes at most %d per request)" % (len(items), MAX_QUESTIONS))
    questions, seen = [], set()
    for i, it in enumerate(items):
        if isinstance(it, str):
            it = {"question": it}
        text = (it.get("question") or "").strip()
        if not text:
            raise UserError("question %d has no text" % (i + 1))
        qid = it.get("id") or "q%d" % (i + 1)
        if not KEY_RE.match(qid):
            raise UserError("question id %r must be 1 to 64 characters of letters, digits, _ or -" % qid)
        if qid in seen:
            raise UserError("duplicate question id %r" % qid)
        seen.add(qid)
        q = {"id": qid, "question": fill(text)}
        if it.get("yes_means") or it.get("no_means"):
            q["yes_means"], q["no_means"] = fill(it.get("yes_means", "")), fill(it.get("no_means", ""))
        questions.append(q)
    context = fill(context)
    unfilled = sorted(set(re.findall(r"\{(\w+)\}", json.dumps(questions) + context)))
    if unfilled:
        raise UserError("fill these placeholders with --set NAME=value: %s" % ", ".join(unfilled))
    return {"name": name, "context": fill(context), "questions": questions}


def build_questions_payload(questions):
    """The `questions` map for the Decisions API: type noul, instructions, optional criteria."""
    out = {}
    for q in questions:
        item = {"type": "noul", "instructions": q["question"]}
        if q.get("yes_means") and q.get("no_means"):
            item["criteria"] = {"true_description": q["yes_means"], "false_description": q["no_means"]}
        out[q["id"]] = item
    return out


# ---------- files ----------

def classify(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in IMAGE_MIME:
        return "image", IMAGE_MIME[ext]
    if ext in VIDEO_MIME:
        return "video", VIDEO_MIME[ext]
    if ext in PDF_MIME:
        return "document", PDF_MIME[ext]
    return None, None


def find_files(folder, recursive=False):
    if not os.path.isdir(folder):
        raise UserError("not a folder: %s" % folder)
    found = []
    if recursive:
        for root, _, names in os.walk(folder):
            found += [os.path.join(root, n) for n in names]
    else:
        found = [os.path.join(folder, n) for n in os.listdir(folder)]
    files = sorted(p for p in found if os.path.isfile(p) and not os.path.basename(p).startswith(".") and classify(p)[0])
    return [os.path.relpath(p, folder) for p in files]


def image_size(path):
    """(width, height) for PNG, JPEG, GIF, BMP and WebP without any library, or None."""
    try:
        with open(path, "rb") as f:
            head = f.read(32)
            if head[:8] == b"\x89PNG\r\n\x1a\n":
                return struct.unpack(">II", head[16:24])
            if head[:6] in (b"GIF87a", b"GIF89a"):
                return struct.unpack("<HH", head[6:10])
            if head[:2] == b"BM":
                w, h = struct.unpack("<ii", head[18:26])
                return w, abs(h)
            if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
                if head[12:16] == b"VP8X":
                    return 1 + int.from_bytes(head[24:27], "little"), 1 + int.from_bytes(head[27:30], "little")
                if head[12:16] == b"VP8 ":
                    return struct.unpack("<HH", head[26:30])[0] & 0x3FFF, struct.unpack("<HH", head[26:30])[1] & 0x3FFF
                if head[12:16] == b"VP8L":
                    b = head[21:25]
                    bits = int.from_bytes(b, "little")
                    return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
            if head[:2] == b"\xff\xd8":
                f.seek(2)
                while True:
                    marker = f.read(2)
                    if len(marker) < 2 or marker[0] != 0xFF:
                        return None
                    if marker[1] in (0xD8, 0x01) or 0xD0 <= marker[1] <= 0xD7:
                        continue
                    size = struct.unpack(">H", f.read(2))[0]
                    if 0xC0 <= marker[1] <= 0xCF and marker[1] not in (0xC4, 0xC8, 0xCC):
                        f.read(1)
                        h, w = struct.unpack(">HH", f.read(4))
                        return w, h
                    f.seek(size - 2, 1)
    except (OSError, struct.error):
        return None
    return None


def pdf_pages(path):
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError:
        return 1
    n = len(re.findall(rb"/Type\s*/Page(?![s\w])", data))
    return max(n, 1)


def video_seconds(path):
    if shutil.which("ffprobe"):
        try:
            out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                 capture_output=True, text=True, timeout=30).stdout.strip()
            return float(out)
        except (ValueError, OSError, subprocess.SubprocessError):
            pass
    return max(os.path.getsize(path) / FALLBACK_VIDEO_BYTES_PER_SECOND, 1.0)


def estimate_file_tokens(path, kind):
    if kind == "image":
        size = image_size(path)
        if not size or (size[0] <= 384 and size[1] <= 384):
            return IMAGE_TILE_TOKENS
        return IMAGE_TILE_TOKENS * math.ceil(size[0] / 768) * math.ceil(size[1] / 768)
    if kind == "document":
        return PDF_TOKENS_PER_PAGE * pdf_pages(path)
    return int(VIDEO_TOKENS_PER_SECOND * video_seconds(path))


def estimate(folder, rels, questions, context=""):
    q_tokens = sum(len(q["question"]) // 4 + len(q.get("yes_means", "") + q.get("no_means", "")) // 4 + QUESTION_OVERHEAD_TOKENS
                   for q in questions) + len(context) // 4
    rows = []
    for rel in rels:
        full = os.path.join(folder, rel)
        kind, _ = classify(full)
        toks = estimate_file_tokens(full, kind) + q_tokens
        rows.append({"file": rel, "kind": kind, "tokens": toks})
    total = sum(r["tokens"] for r in rows)
    return {"files": len(rows), "tokens": total, "usd": total * PRICE_PER_MTOK_USD / 1e6, "rows": rows}


# ---------- API ----------

def api_key():
    key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not key:
        raise UserError("No API key. Set GEMINI_API_KEY (or GOOGLE_API_KEY). Get a free one in Google AI Studio. "
                        "`estimate` works without a key.")
    return key


def build_request(path, kind, mime, questions, context="", resolution=None, model=MODEL):
    size = os.path.getsize(path)
    if size > MAX_RAW_BYTES[kind]:
        raise UserError("file is %d MB, over the inline upload limit this skill uses (%d MB). Compress it or cut it shorter."
                        % (size // 2**20, MAX_RAW_BYTES[kind] // 2**20))
    with open(path, "rb") as f:
        data = base64.b64encode(f.read()).decode("ascii")
    block = {"type": kind, "data": data, "mime_type": mime}
    if resolution:
        block["resolution"] = resolution
    content = ([{"type": "text", "text": context.strip() + "\n"}] if context.strip() else []) + [block]
    return {"model": model, "input": content, "questions": build_questions_payload(questions)}


def post_decision(body, key, timeout=300, retries=3):
    """POST one decision request. Returns the parsed JSON. Retries 429 and 5xx with backoff. Never logs the key."""
    req = urllib.request.Request(BASE_URL + ENDPOINT, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "x-goog-api-key": key}, method="POST")
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            text = e.read().decode("utf-8", "replace")
            try:
                err = json.loads(text).get("error", {})
                detail = "%s: %s" % (err.get("code", e.code), err.get("message", ""))
            except ValueError:
                detail = text[:200]
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(min(2 ** attempt * 2, 30))
                continue
            raise UserError("HTTP %d %s" % (e.code, detail.replace(key, "***")))
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            if attempt < retries:
                time.sleep(2 ** attempt)
                continue
            raise UserError("network error: %s" % e)


def interpret(response, questions, unsure_below, review_below):
    """Turn one API response into per-question labels. `noul` is the probability of YES.
    confidence below unsure_below becomes NOT SURE. Between unsure_below and review_below the answer is kept
    but the row is flagged LOW CONFIDENCE. Anything missing from the response is NOT SURE."""
    answers = (response or {}).get("answers") or {}
    result, reasons = {}, []
    for q in questions:
        a = answers.get(q["id"])
        if not a or a.get("noul") is None:
            result[q["id"]] = ("NOT SURE", None)
            reasons.append("%s: no answer returned" % q["id"])
            continue
        p = float(a["noul"])
        conf = a.get("confidence")
        conf = float(conf) if conf is not None else max(p, 1 - p)
        if conf < unsure_below:
            result[q["id"]] = ("NOT SURE", conf)
            reasons.append("%s: NOT SURE" % q["id"])
        else:
            result[q["id"]] = ("YES" if p >= 0.5 else "NO", conf)
            if conf < review_below:
                reasons.append("%s: LOW CONFIDENCE %.2f" % (q["id"], conf))
    return result, reasons


# ---------- CSV ----------

def safe_cell(v):
    s = "" if v is None else str(v)
    return "'" + s if s[:1] in ("=", "+", "-", "@", "\t", "\r") else s


def csv_header(questions):
    cols = ["file"]
    for q in questions:
        cols += [q["id"], q["id"] + "_confidence"]
    return cols + ["needs_review", "review_reason", "error", "input_tokens"]


def result_row(rel, questions, labels, reasons, error="", tokens=""):
    row = {"file": rel, "needs_review": "YES" if (reasons or error) else "no",
           "review_reason": "; ".join(reasons), "error": error, "input_tokens": tokens}
    for q in questions:
        label, conf = labels.get(q["id"], ("NOT SURE", None)) if not error else ("NOT SURE", None)
        row[q["id"]] = label
        row[q["id"] + "_confidence"] = "" if conf is None else "%.2f" % conf
    return row


def read_done(csv_path):
    if not os.path.exists(csv_path):
        return set()
    with open(csv_path, newline="", encoding="utf-8") as f:
        return {r["file"] for r in csv.DictReader(f) if r.get("file") and not r.get("error")}


def append_row(csv_path, header, row):
    new = not os.path.exists(csv_path) or os.path.getsize(csv_path) == 0
    with open(csv_path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(header)
        w.writerow([safe_cell(row.get(c, "")) for c in header])


# ---------- commands ----------

def money(x):
    return "$%.4f" % x if x < 1 else "$%.2f" % x


def print_estimate(est, label):
    print("%s: %d file(s), about %s input tokens, estimated %s on the paid tier (the free tier is not billed)."
          % (label, est["files"], format(est["tokens"], ","), money(est["usd"])))
    print("  This is an estimate from public token rules (images 258 per 768 px tile, PDF pages about %d, video about %d per second)."
          % (PDF_TOKENS_PER_PAGE, VIDEO_TOKENS_PER_SECOND))
    print("  The real token count comes back on every call and is printed after the run. Price used: $%.2f per 1M input tokens, no output charge."
          % PRICE_PER_MTOK_USD)


def confirm(prompt, assume_yes):
    if assume_yes:
        print(prompt + " yes (--yes)")
        return True
    if not sys.stdin.isatty():
        print(prompt)
        print("Not a terminal, so I will not guess. Show this estimate to the person, and only after they say yes, run again with --yes.")
        return False
    return input(prompt + " Type yes to continue: ").strip().lower() in ("yes", "y")


def cmd_questions(args):
    qs = load_questions(args.file, parse_sets(args.set))
    if qs["context"]:
        print("Context sent with every file: %s\n" % qs["context"])
    for q in qs["questions"]:
        print("%-24s %s" % (q["id"], q["question"]))
    return 0


def parse_sets(items):
    out = {}
    for s in items or []:
        if "=" not in s:
            raise UserError("--set needs NAME=value, got %r" % s)
        k, v = s.split("=", 1)
        out[k.strip()] = v.strip()
    return out


def cmd_estimate(args):
    qs = load_questions(args.questions, parse_sets(args.set))
    rels = find_files(args.folder, args.recursive)
    if not rels:
        raise UserError("no photos, PDFs or videos found in %s" % args.folder)
    est = estimate(args.folder, rels, qs["questions"], qs["context"])
    print_estimate(est, "Whole folder")
    n = min(args.sample, len(rels)) if args.sample else len(rels)
    print_estimate(estimate(args.folder, rels[:n], qs["questions"], qs["context"]), "First %d (the sample)" % n)
    return 0


def cmd_run(args, post=None):
    post = post or post_decision
    qs = load_questions(args.questions, parse_sets(args.set))
    questions, context = qs["questions"], qs["context"]
    rels = find_files(args.folder, args.recursive)
    if not rels:
        raise UserError("no photos, PDFs or videos found in %s" % args.folder)
    out = args.out or "decision-batch-results.csv"
    done = read_done(out)
    todo = [r for r in rels if r not in done]
    if done:
        print("Resuming: %d file(s) already in %s, %d left." % (len(done & set(rels)), out, len(todo)))
    if not todo:
        print("Nothing left to do. Results are in %s" % out)
        return 0
    if args.all:
        batch, label = todo, "FULL RUN (all remaining files)"
    else:
        n = args.sample if args.sample else len(todo)
        batch, label = todo[:n], "SAMPLE (first %d)" % min(n, len(todo))
    est = estimate(args.folder, batch, questions, context)
    print("Question set: %s, %d question(s)." % (qs["name"], len(questions)))
    print_estimate(est, label)
    if args.max_usd is not None and est["usd"] > args.max_usd:
        raise UserError("estimate %s is over --max-usd %s. Nothing was sent." % (money(est["usd"]), money(args.max_usd)))
    if not confirm("Send these %d file(s) to Google's Gemini Decisions API?" % len(batch), args.yes):
        print("Stopped. Nothing was sent.")
        return 2
    key = api_key()
    header = csv_header(questions)
    spent_tokens, flagged, failed = 0, 0, 0
    for i, rel in enumerate(batch, 1):
        full = os.path.join(args.folder, rel)
        kind, mime = classify(full)
        try:
            body = build_request(full, kind, mime, questions, context, args.resolution, args.model)
            resp = post(body, key)
            labels, reasons = interpret(resp, questions, args.unsure_below, args.review_below)
            toks = ((resp or {}).get("usage") or {}).get("total_input_tokens", "")
            row = result_row(rel, questions, labels, reasons, tokens=toks)
            spent_tokens += toks or 0
        except UserError as e:
            row = result_row(rel, questions, {}, ["could not check, look yourself"], error=str(e))
            failed += 1
        flagged += row["needs_review"] == "YES"
        append_row(out, header, row)
        print("[%d/%d] %s%s" % (i, len(batch), rel, "  <- NEEDS REVIEW" if row["needs_review"] == "YES" else ""))
    print("\nDone: %d file(s) checked, %d flagged for a human, %d failed. Results: %s" % (len(batch), flagged, failed, out))
    print("Actual input tokens used: %s, about %s on the paid tier." % (format(spent_tokens, ","), money(spent_tokens * PRICE_PER_MTOK_USD / 1e6)))
    remaining = len(todo) - len(batch)
    if remaining > 0:
        per = spent_tokens / max(len(batch) - failed, 1)
        print("%d file(s) remain. At this sample's real average that is roughly %s. Review the sample, then run again with --all."
              % (remaining, money(per * remaining * PRICE_PER_MTOK_USD / 1e6)))
    print("This is a check, not a decision. Rows marked NEEDS REVIEW are for a person to look at.")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def common(sp):
        sp.add_argument("folder")
        sp.add_argument("--questions", required=True, help="JSON or text file of yes or no questions")
        sp.add_argument("--set", action="append", help="fill a {placeholder} in the questions, NAME=value (repeatable)")
        sp.add_argument("--sample", type=int, default=20, help="files in the first run (default 20, 0 means all)")
        sp.add_argument("--recursive", action="store_true", help="include subfolders")

    e = sub.add_parser("estimate"); common(e)
    r = sub.add_parser("run"); common(r)
    r.add_argument("--all", action="store_true", help="run every file not yet in the CSV (after the sample was reviewed)")
    r.add_argument("--out", help="CSV path (default decision-batch-results.csv)")
    r.add_argument("--yes", action="store_true", help="the person has already said yes to the estimate shown")
    r.add_argument("--max-usd", type=float, default=None, help="refuse to run if the estimate is over this")
    r.add_argument("--unsure-below", type=float, default=0.70, help="confidence below this becomes NOT SURE (default 0.70)")
    r.add_argument("--review-below", type=float, default=0.90, help="confidence below this is flagged LOW CONFIDENCE (default 0.90)")
    r.add_argument("--resolution", choices=["low", "medium", "high", "ultra_high"], help="media resolution (docs: lower is cheaper)")
    r.add_argument("--model", default=MODEL)
    q = sub.add_parser("questions"); q.add_argument("file"); q.add_argument("--set", action="append")
    args = p.parse_args(argv)
    try:
        return {"estimate": cmd_estimate, "run": cmd_run, "questions": cmd_questions}[args.cmd](args)
    except UserError as e:
        print("Error: %s" % e, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
