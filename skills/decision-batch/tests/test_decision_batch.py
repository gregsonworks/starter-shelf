"""Unit tests for decision_batch.py. Nothing here calls Google. The API is mocked two ways: a fake `post`
function for the run logic, and a local HTTP server that checks the real request (path, key header, body shape)."""
import contextlib, csv, datetime, io, json, os, struct, sys, tempfile, threading, unittest, zlib
from http.server import BaseHTTPRequestHandler, HTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import decision_batch as db

EXAMPLES = os.path.join(HERE, "..", "examples")


def png(w, h):
    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + b"\xff\xff\xff" * w for _ in range(h))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


def pdf(pages):
    body = b"%%PDF-1.4\n1 0 obj<</Type/Pages/Count %d>>endobj\n" % pages
    for i in range(pages):
        body += b"%d 0 obj<</Type /Page /Parent 1 0 R>>endobj\n" % (i + 2)
    return body + b"%%EOF"


def answer(p, conf=None):
    return {"type": "noul", "noul": p, "confidence": conf if conf is not None else max(p, 1 - p)}


def make_folder(files):
    d = tempfile.mkdtemp()
    for name, data in files.items():
        os.makedirs(os.path.dirname(os.path.join(d, name)), exist_ok=True)
        with open(os.path.join(d, name), "wb") as f:
            f.write(data)
    return d


def write_questions(d, qs=None):
    qs = qs or [{"id": "tag", "question": "Is the tag attached?"}, {"id": "clean", "question": "Is it clean?"}]
    p = os.path.join(d, "q.json")
    with open(p, "w") as f:
        json.dump({"name": "t", "questions": qs}, f)
    return p


class QuestionTests(unittest.TestCase):
    def test_example_sets_load(self):
        for name, sets in [("returns-photos.json", {}), ("turnover-photos.json", {}), ("bid-pdfs.json", {"state": "Arizona"})]:
            qs = db.load_questions(os.path.join(EXAMPLES, name), sets)
            self.assertGreaterEqual(len(qs["questions"]), 4)
            payload = db.build_questions_payload(qs["questions"])
            for q in payload.values():
                self.assertEqual(q["type"], "noul")
                self.assertTrue(q["instructions"])
                self.assertNotIn("{", q["instructions"])

    def test_bid_set_needs_state(self):
        with self.assertRaises(db.UserError) as c:
            db.load_questions(os.path.join(EXAMPLES, "bid-pdfs.json"))
        self.assertIn("state", str(c.exception))

    def test_date_math_is_done_in_code(self):
        qs = db.load_questions(os.path.join(EXAMPLES, "bid-pdfs.json"), {"state": "AZ"}, today=datetime.date(2026, 12, 8))
        text = json.dumps(qs)
        self.assertIn("2027-01-07", text)           # Dec 8 plus 30 days
        self.assertIn("2026-12-08", qs["context"])

    def test_criteria_only_when_both_sides_given(self):
        qs = db.load_questions(os.path.join(EXAMPLES, "bid-pdfs.json"), {"state": "AZ"})
        payload = db.build_questions_payload(qs["questions"])
        self.assertEqual(set(payload["no_bond_required"]["criteria"]), {"true_description", "false_description"})
        self.assertNotIn("criteria", payload["is_roofing"])

    def test_text_file_and_bad_ids(self):
        d = tempfile.mkdtemp()
        p = os.path.join(d, "q.txt")
        with open(p, "w") as f:
            f.write("# comment\nIs it red?\n\nIs it round?\n")
        qs = db.load_questions(p)["questions"]
        self.assertEqual([q["id"] for q in qs], ["q1", "q2"])
        bad = write_questions(d, [{"id": "has space", "question": "x?"}])
        with self.assertRaises(db.UserError):
            db.load_questions(bad)
        dup = write_questions(d, [{"id": "a", "question": "x?"}, {"id": "a", "question": "y?"}])
        with self.assertRaises(db.UserError):
            db.load_questions(dup)


class InterpretTests(unittest.TestCase):
    Q = [{"id": "a"}, {"id": "b"}, {"id": "c"}, {"id": "d"}]

    def test_labels_and_flags(self):
        resp = {"answers": {"a": answer(0.99), "b": answer(0.02), "c": answer(0.55), "d": answer(0.80)}}
        labels, reasons = db.interpret(resp, self.Q, 0.70, 0.90)
        self.assertEqual(labels["a"][0], "YES")
        self.assertEqual(labels["b"][0], "NO")
        self.assertEqual(labels["c"][0], "NOT SURE")    # confidence 0.55 is under 0.70
        self.assertEqual(labels["d"][0], "YES")          # kept, but flagged
        self.assertTrue(any(r.startswith("c: NOT SURE") for r in reasons))
        self.assertTrue(any(r.startswith("d: LOW CONFIDENCE") for r in reasons))
        self.assertFalse(any(r.startswith("a:") or r.startswith("b:") for r in reasons))

    def test_missing_answer_is_not_sure(self):
        labels, reasons = db.interpret({"answers": {}}, [{"id": "a"}], 0.7, 0.9)
        self.assertEqual(labels["a"][0], "NOT SURE")
        self.assertTrue(reasons)

    def test_confidence_falls_back_to_max_p(self):
        labels, _ = db.interpret({"answers": {"a": {"noul": 0.03}}}, [{"id": "a"}], 0.7, 0.9)
        self.assertEqual(labels["a"][0], "NO")
        self.assertAlmostEqual(labels["a"][1], 0.97)


class EstimateTests(unittest.TestCase):
    def test_image_tiles(self):
        d = make_folder({"small.png": png(300, 200), "big.png": png(1600, 900)})
        self.assertEqual(db.estimate_file_tokens(os.path.join(d, "small.png"), "image"), 258)
        self.assertEqual(db.estimate_file_tokens(os.path.join(d, "big.png"), "image"), 258 * 3 * 2)

    def test_pdf_pages(self):
        d = make_folder({"a.pdf": pdf(3)})
        self.assertEqual(db.pdf_pages(os.path.join(d, "a.pdf")), 3)
        self.assertEqual(db.estimate_file_tokens(os.path.join(d, "a.pdf"), "document"), 3 * db.PDF_TOKENS_PER_PAGE)

    def test_cost_math(self):
        d = make_folder({"a.png": png(100, 100)})
        qs = db.load_questions(write_questions(d))["questions"]
        est = db.estimate(d, ["a.png"], qs)
        self.assertEqual(est["files"], 1)
        self.assertAlmostEqual(est["usd"], est["tokens"] * 0.10 / 1e6)
        self.assertLess(est["usd"], 0.001)

    def test_find_files(self):
        d = make_folder({"b.jpg": b"x", "a.PNG": png(8, 8), "c.pdf": pdf(1), "d.mp4": b"v", "notes.txt": b"n",
                         ".hidden.jpg": b"h", "sub/e.jpg": b"e"})
        self.assertEqual(db.find_files(d), ["a.PNG", "b.jpg", "c.pdf", "d.mp4"])
        self.assertIn(os.path.join("sub", "e.jpg"), db.find_files(d, recursive=True))


class RequestTests(unittest.TestCase):
    def test_body_shape(self):
        d = make_folder({"a.png": png(8, 8)})
        qs = db.load_questions(write_questions(d))
        body = db.build_request(os.path.join(d, "a.png"), "image", "image/png", qs["questions"], "A return photo.", "low")
        self.assertEqual(body["model"], "gemini-decision-1")
        self.assertEqual(body["input"][0], {"type": "text", "text": "A return photo.\n"})
        blk = body["input"][1]
        self.assertEqual((blk["type"], blk["mime_type"], blk["resolution"]), ("image", "image/png", "low"))
        self.assertTrue(blk["data"].startswith("iVBOR"))
        self.assertEqual(body["questions"]["tag"], {"type": "noul", "instructions": "Is the tag attached?"})

    def test_pdf_is_a_document_block(self):
        d = make_folder({"a.pdf": pdf(1)})
        body = db.build_request(os.path.join(d, "a.pdf"), "document", "application/pdf", [{"id": "q", "question": "x?"}])
        self.assertEqual(body["input"][0]["type"], "document")
        self.assertEqual(body["input"][0]["mime_type"], "application/pdf")


class RunTests(unittest.TestCase):
    def setUp(self):
        self.d = make_folder({"f%d.png" % i: png(8, 8) for i in range(5)})
        self.q = write_questions(self.d)
        self.out = os.path.join(self.d, "out.csv")
        os.environ["GEMINI_API_KEY"] = "test-key-not-real"
        self.calls = []

    def post(self, body, key):
        self.calls.append((body, key))
        n = len(self.calls)
        if n == 2:      # second file: one unsure, one low confidence
            ans = {"tag": answer(0.55), "clean": answer(0.80)}
        elif n == 3:    # third file: the API fails
            raise db.UserError("HTTP 400 safety: blocked")
        else:
            ans = {"tag": answer(0.98), "clean": answer(0.03)}
        return {"answers": ans, "usage": {"total_input_tokens": 300, "total_output_tokens": 0}}

    def run_cli(self, *extra, yes=True):
        argv = ["run", self.d, "--questions", self.q, "--out", self.out] + (["--yes"] if yes else []) + list(extra)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ns = self._parse(argv)
            rc = db.cmd_run(ns, post=self.post)
        return rc, buf.getvalue()

    def _parse(self, argv):
        captured = {}
        orig = db.cmd_run
        db.cmd_run = lambda a, post=None: captured.setdefault("a", a) and 0
        try:
            db.main(argv)
        finally:
            db.cmd_run = orig
        return captured["a"]

    def rows(self):
        with open(self.out, newline="") as f:
            return list(csv.DictReader(f))

    def test_sample_first_then_all(self):
        rc, text = self.run_cli("--sample", "3")
        self.assertEqual(rc, 0)
        self.assertIn("SAMPLE (first 3)", text)
        self.assertEqual(len(self.calls), 3)
        rows = self.rows()
        self.assertEqual([r["file"] for r in rows], ["f0.png", "f1.png", "f2.png"])
        self.assertEqual((rows[0]["tag"], rows[0]["clean"], rows[0]["needs_review"]), ("YES", "NO", "no"))
        self.assertEqual(rows[0]["tag_confidence"], "0.98")
        self.assertEqual((rows[1]["tag"], rows[1]["needs_review"]), ("NOT SURE", "YES"))
        self.assertIn("LOW CONFIDENCE", rows[1]["review_reason"])
        self.assertEqual(rows[2]["needs_review"], "YES")
        self.assertIn("safety", rows[2]["error"])
        self.assertIn("2 file(s) remain", text)
        self.assertIn("flagged for a human", text)
        # the full run picks up the 2 left and retries the failed file
        self.calls.clear()
        rc, text = self.run_cli("--all")
        self.assertIn("FULL RUN", text)
        self.assertEqual(len(self.calls), 3)             # f2 (failed before) plus f3 and f4
        self.assertEqual(self.calls[0][1], "test-key-not-real")

    def test_questions_sent_with_every_file(self):
        self.run_cli("--sample", "1")
        self.assertEqual(set(self.calls[0][0]["questions"]), {"tag", "clean"})

    def test_no_yes_means_nothing_sent(self):
        rc, text = self.run_cli("--sample", "2", yes=False)    # stdin is not a terminal under test
        self.assertEqual(rc, 2)
        self.assertEqual(self.calls, [])
        self.assertFalse(os.path.exists(self.out))
        self.assertIn("estimated", text)

    def test_max_usd_blocks(self):
        with self.assertRaises(db.UserError):
            self.run_cli("--max-usd", "0.0000001")
        self.assertEqual(self.calls, [])

    def test_missing_key(self):
        del os.environ["GEMINI_API_KEY"]
        os.environ.pop("GOOGLE_API_KEY", None)
        with self.assertRaises(db.UserError) as c:
            self.run_cli("--sample", "1")
        self.assertIn("GEMINI_API_KEY", str(c.exception))
        self.assertEqual(self.calls, [])

    def test_csv_formula_cells_are_defused(self):
        self.assertEqual(db.safe_cell("=HYPERLINK(1)"), "'=HYPERLINK(1)")
        self.assertEqual(db.safe_cell("ok.jpg"), "ok.jpg")


class WireTests(unittest.TestCase):
    """Run the real urllib code against a local server that pretends to be the endpoint."""
    def serve(self, handler_fn):
        seen = []

        class H(BaseHTTPRequestHandler):
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                seen.append((self.path, self.headers.get("x-goog-api-key"), body))
                code, payload = handler_fn(len(seen))
                data = json.dumps(payload).encode()
                self.send_response(code); self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)

            def log_message(self, *a):
                pass
        srv = HTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.server_close)
        self.addCleanup(srv.shutdown)
        old = db.BASE_URL
        db.BASE_URL = "http://127.0.0.1:%d" % srv.server_port
        self.addCleanup(setattr, db, "BASE_URL", old)
        return seen

    def test_request_on_the_wire(self):
        seen = self.serve(lambda n: (200, {"answers": {"tag": answer(0.9)}, "usage": {"total_input_tokens": 5}}))
        resp = db.post_decision({"model": "gemini-decision-1", "input": "x", "questions": {"tag": {"type": "noul", "instructions": "y"}}}, "K123")
        self.assertEqual(seen[0][0], "/v1beta/decisions")
        self.assertEqual(seen[0][1], "K123")
        self.assertEqual(seen[0][2]["model"], "gemini-decision-1")
        self.assertEqual(resp["answers"]["tag"]["noul"], 0.9)

    def test_retries_429_then_succeeds(self):
        seen = self.serve(lambda n: (429, {"error": {"code": 429, "message": "slow down"}}) if n == 1 else (200, {"answers": {}}))
        old = db.time.sleep
        db.time.sleep = lambda s: None
        self.addCleanup(setattr, db.time, "sleep", old)
        self.assertEqual(db.post_decision({}, "K"), {"answers": {}})
        self.assertEqual(len(seen), 2)

    def test_400_message_never_leaks_key(self):
        self.serve(lambda n: (400, {"error": {"code": "safety", "message": "blocked K-SECRET-9"}}))
        with self.assertRaises(db.UserError) as c:
            db.post_decision({}, "K-SECRET-9")
        self.assertIn("safety", str(c.exception))
        self.assertNotIn("K-SECRET-9", str(c.exception))


if __name__ == "__main__":
    unittest.main()
