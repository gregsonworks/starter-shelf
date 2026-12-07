#!/usr/bin/env python3
"""Write the taste section of brain/taste.md from 5 loves and 5 hates.

    python3 scripts/taste.py BRAIN_DIR --input taste.json

taste.json holds ten items, five of each, each with a reason and a lesson:

    {"loves": [{"item": "...", "why": "...", "lesson": "..."}, ... 5],
     "hates": [{"item": "...", "why": "...", "lesson": "..."}, ... 5]}

Earlier versions of the taste section are kept, not deleted: the old block is
moved under "Earlier taste" with the date it was replaced. Text outside the
markers is left alone. Standard library only.
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

BEGIN, END = "<!-- taste:begin -->", "<!-- taste:end -->"
ARCHIVE_BEGIN = "<!-- taste-archive:begin -->"


def validate(data):
    errs = []
    for kind in ("loves", "hates"):
        items = data.get(kind)
        if not isinstance(items, list) or len(items) != 5:
            errs.append(f"{kind}: need exactly 5, got {len(items) if isinstance(items, list) else 'none'}")
            continue
        for i, it in enumerate(items, 1):
            if not isinstance(it, dict) or not str(it.get("item", "")).strip():
                errs.append(f"{kind} #{i}: missing item")
            elif not str(it.get("why", "")).strip():
                errs.append(f"{kind} #{i} ({it['item']}): missing why")
    return errs


def render(data, date):
    out = [BEGIN, f"# Taste ({date})", ""]
    for kind, title in (("loves", "5 things I love"), ("hates", "5 things I hate")):
        out.append(f"## {title}")
        out.append("")
        for it in data[kind]:
            line = f"- **{it['item'].strip()}**. Why: {it['why'].strip().rstrip('.')}."
            if str(it.get("lesson", "")).strip():
                line += f" Lesson for new work: {it['lesson'].strip()}"
            out.append(line)
        out.append("")
    out.append(END)
    return "\n".join(out) + "\n"


def apply(brain: Path, data: dict, date: str):
    p = brain / "taste.md"
    old = p.read_text(encoding="utf-8") if p.exists() else "# Taste\n"
    block = render(data, date)
    if BEGIN in old and END in old:
        s, e = old.index(BEGIN), old.index(END) + len(END)
        prev = old[s:e].strip("\n")
        pre, post = old[:s], old[e:]
        # archive the previous block
        archived = f"\n\n### Replaced on {date}\n\n" + "\n".join(
            l for l in prev.splitlines() if l not in (BEGIN, END)) + "\n"
        if ARCHIVE_BEGIN in post:
            i = post.index(ARCHIVE_BEGIN) + len(ARCHIVE_BEGIN)
            post = post[:i] + archived + post[i:]
        else:
            post = post.rstrip("\n") + f"\n\n{ARCHIVE_BEGIN}\n## Earlier taste\n" + archived + "<!-- taste-archive:end -->\n"
        new = pre + block.rstrip("\n") + post
    else:
        new = old.rstrip("\n") + "\n\n" + block
    p.write_text(new, encoding="utf-8")
    return p


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("brain", nargs="?", default="brain")
    ap.add_argument("--input", required=True)
    a = ap.parse_args(argv)
    brain = Path(a.brain)
    if not brain.is_dir():
        print(f"no brain folder at {brain}. Run scaffold.py first.", file=sys.stderr)
        return 2
    try:
        data = json.loads(Path(a.input).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"cannot read {a.input}: {e}", file=sys.stderr)
        return 2
    errs = validate(data)
    if errs:
        print("taste not written:")
        for e in errs:
            print(f"  {e}")
        return 1
    p = apply(brain, data, dt.date.today().isoformat())
    print(f"wrote taste section of {p} (5 loves, 5 hates)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
