"""Tests run the scanner against tests/fixtures/messy, a small repo with planted problems:
unused imports (Python and JS), a duplicate helper (Python and JS), an orphan function,
and junk file names. They also prove baseline/verify catches a broken change."""
import json, os, shutil, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import tidy_scan as ts

FIX = os.path.join(HERE, "fixtures", "messy")


class ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = ts.scan(FIX)

    def test_unused_imports(self):
        got = {(u["file"], u["name"]) for u in self.r["unused_imports"]}
        for want in [("src/app.py", "os"), ("src/app.py", "sys"), ("src/app.py", "OrderedDict"),
                     ("src/web.js", "useEffect"), ("src/web.js", "lodash")]:
            self.assertIn(want, got)

    def test_used_imports_not_flagged(self):
        got = {(u["file"], u["name"]) for u in self.r["unused_imports"]}
        for ok in [("src/app.py", "json"), ("src/app.py", "defaultdict"), ("src/web.js", "useState"), ("src/web.js", "format")]:
            self.assertNotIn(ok, got)

    def test_duplicates(self):
        names = [{i["name"] for i in g} for g in self.r["duplicate_helpers"]]
        self.assertIn({"slugify", "make_slug"}, names)
        self.assertIn({"clampValue", "clampCopy"}, names)

    def test_dead_code(self):
        names = {d["name"] for d in self.r["dead_code_candidates"]}
        self.assertIn("orphan_helper", names)
        self.assertNotIn("load", names)      # used in main()
        self.assertNotIn("main", names)      # entry point, skipped by rule

    def test_layout_junk(self):
        self.assertIn("src/old-Style_name.py.bak", self.r["layout"]["junk_names"])

    def test_tests_detected(self):
        self.assertEqual(self.r["tooling"]["tests"], ["python3 -m unittest discover -s tests"])

    def test_scan_never_writes(self):
        before = sorted(os.listdir(os.path.join(FIX, "src")))
        ts.scan(FIX)
        self.assertEqual(before, sorted(os.listdir(os.path.join(FIX, "src"))))


class VerifyTest(unittest.TestCase):
    def test_regression_is_caught(self):
        with tempfile.TemporaryDirectory() as d:
            repo = os.path.join(d, "r")
            shutil.copytree(FIX, repo, ignore=shutil.ignore_patterns("__pycache__"))
            script = os.path.join(HERE, "..", "scripts", "tidy_scan.py")
            run = lambda a: subprocess.run([sys.executable, script, a, repo], capture_output=True, text=True, env={**os.environ, "HOME": d})
            self.assertEqual(run("baseline").returncode, 0)
            self.assertEqual(run("verify").returncode, 0)
            with open(os.path.join(repo, "src", "app.py"), "a") as f:
                f.write("\ndef broken(\n")
            res = run("verify")
            self.assertEqual(res.returncode, 1)
            self.assertIn("REGRESSION", res.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
