"""Tests for the agent-brain scripts. Everything runs in temporary folders."""
import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
S = HERE.parent / "scripts"
sys.path.insert(0, str(S))
import scaffold, interview, taste, eval_init, eval_run  # noqa: E402


def run(script, *args):
    return subprocess.run([sys.executable, str(S / script), *map(str, args)], capture_output=True, text=True)


class ScaffoldTest(unittest.TestCase):
    def test_creates_everything(self):
        with tempfile.TemporaryDirectory() as d:
            r = run("scaffold.py", d)
            self.assertEqual(r.returncode, 0)
            for f in scaffold.FILES:
                self.assertTrue((Path(d) / "brain" / f).is_file(), f)
            for x in scaffold.DIRS:
                self.assertTrue((Path(d) / "brain" / x).is_dir(), x)

    def test_never_overwrites(self):
        with tempfile.TemporaryDirectory() as d:
            run("scaffold.py", d)
            p = Path(d) / "brain" / "me.md"
            p.write_text("OWNER CONTENT\n")
            r = run("scaffold.py", d)
            self.assertEqual(p.read_text(), "OWNER CONTENT\n")
            self.assertIn("kept     brain/me.md", r.stdout)

    def test_claude_note(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "CLAUDE.md").write_text("x")
            self.assertIn("CLAUDE.md at its root", run("scaffold.py", d).stdout)


class InterviewTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        run("scaffold.py", self.root)
        self.brain = self.root / "brain"

    def tearDown(self):
        self.tmp.cleanup()

    def test_has_25_questions_split_across_three_files(self):
        self.assertEqual(len(interview.QUESTIONS), 25)
        self.assertEqual({q["file"] for q in interview.QUESTIONS}, {"me.md", "voice.md", "facts.md"})
        self.assertEqual([q["n"] for q in interview.QUESTIONS], list(range(1, 26)))

    def test_one_at_a_time_and_routes_to_right_file(self):
        r = run("interview.py", "next", self.brain)
        self.assertIn("Question 1 of 25", r.stdout)
        r = run("interview.py", "answer", self.brain, "--text", "Sam, designer")
        self.assertIn("Question 2 of 25", r.stdout)          # shows the next one, not all
        for i in range(2, 26):
            run("interview.py", "answer", self.brain, "--text", f"answer {i}")
        self.assertIn("answer 1".replace("answer 1", "Sam, designer"), (self.brain / "me.md").read_text())
        self.assertIn("answer 12", (self.brain / "voice.md").read_text())
        self.assertIn("answer 19", (self.brain / "facts.md").read_text())
        self.assertIn("All 25 questions are answered", run("interview.py", "next", self.brain).stdout)

    def test_answers_are_dated(self):
        run("interview.py", "answer", self.brain, "--text", "hello")
        import datetime as dt
        self.assertIn(f"({dt.date.today().isoformat()})", (self.brain / "me.md").read_text())

    def test_skip_and_redo_keeps_history(self):
        run("interview.py", "skip", self.brain)
        self.assertIn("skipped, ask again later", (self.brain / "me.md").read_text())
        run("interview.py", "answer", self.brain, "--redo", "1", "--text", "first version")
        run("interview.py", "answer", self.brain, "--redo", "1", "--text", "second version")
        t = (self.brain / "me.md").read_text()
        self.assertIn("second version", t)
        self.assertIn("earlier", t)
        self.assertIn("first version", t)

    def test_text_outside_markers_is_kept(self):
        p = self.brain / "me.md"
        p.write_text(p.read_text() + "\nOWNER NOTE AT END\n")
        run("interview.py", "answer", self.brain, "--text", "a")
        run("interview.py", "answer", self.brain, "--text", "b")
        t = p.read_text()
        self.assertIn("OWNER NOTE AT END", t)
        self.assertEqual(t.count(interview.BEGIN), 1)


class TasteTest(unittest.TestCase):
    def make(self, loves=5, hates=5):
        return {"loves": [{"item": f"love {i}", "why": f"why {i}"} for i in range(loves)],
                "hates": [{"item": f"hate {i}", "why": f"why {i}."} for i in range(hates)]}

    def test_requires_five_and_five(self):
        self.assertTrue(taste.validate(self.make(4, 5)))
        self.assertTrue(taste.validate(self.make(5, 6)))
        self.assertFalse(taste.validate(self.make()))
        d = self.make(); d["loves"][0]["why"] = ""
        self.assertTrue(taste.validate(d))

    def test_writes_and_archives(self):
        with tempfile.TemporaryDirectory() as d:
            run("scaffold.py", d)
            f = Path(d) / "t.json"
            f.write_text(json.dumps(self.make()))
            self.assertEqual(run("taste.py", Path(d) / "brain", "--input", f).returncode, 0)
            m = self.make(); m["loves"][0]["item"] = "CHANGED LOVE"
            f.write_text(json.dumps(m))
            run("taste.py", Path(d) / "brain", "--input", f)
            t = (Path(d) / "brain" / "taste.md").read_text()
            self.assertIn("CHANGED LOVE", t)
            self.assertIn("Earlier taste", t)
            self.assertIn("love 0", t)          # old version kept
            self.assertNotIn("..", t.replace("...", ""))


class EvalTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        run("scaffold.py", self.root)
        self.brain = self.root / "brain"

    def tearDown(self):
        self.tmp.cleanup()

    def test_init_ten_cases_third_hard(self):
        run("eval_init.py", self.brain, "--name", "demo")
        base = self.brain / "evals" / "demo"
        cases = eval_run.load_cases(base)
        self.assertEqual(len(cases), 10)
        self.assertGreaterEqual(len([c for c in cases if c["difficulty"] == "hard"]) * 3, 10)
        for c in cases:
            for f in ("input.md", "great.md", "notes.md"):
                self.assertTrue((base / "cases" / c["id"] / f).is_file())
        self.assertTrue((base / "grader.md").is_file())
        self.assertEqual(run("eval_run.py", self.brain, "--name", "demo", "--check").returncode, 0)

    def test_held_out_split(self):
        run("eval_init.py", self.brain, "--name", "demo", "--held-out", "3")
        cases = eval_run.load_cases(self.brain / "evals" / "demo")
        self.assertEqual(len([c for c in cases if c["split"] == "held-out"]), 3)

    def test_init_never_overwrites(self):
        run("eval_init.py", self.brain, "--name", "demo")
        p = self.brain / "evals" / "demo" / "cases" / "case-01" / "input.md"
        p.write_text("MINE")
        run("eval_init.py", self.brain, "--name", "demo")
        self.assertEqual(p.read_text(), "MINE")

    def grades(self, n_fail_first=2, judge="judge-model", producer="producer-model"):
        cases = {}
        for i in range(1, 11):
            ok = i > n_fail_first
            cases[f"case-{i:02d}"] = {"q1": True, "q2": ok, "q3": True, "q4": True}
        return {"judge": judge, "producer": producer, "cases": cases}

    def test_tally_pass_rate_and_results_file(self):
        run("eval_init.py", self.brain, "--name", "demo")
        g = self.root / "g.json"
        g.write_text(json.dumps(self.grades()))
        r = run("eval_run.py", self.brain, "--name", "demo", "--grades", g, "--date", "2026-12-07")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("8 of 10 graded (80%)", r.stdout)
        out = self.brain / "evals" / "demo" / "results" / "2026-12-07.md"
        self.assertTrue(out.is_file())
        # second run same day does not overwrite
        run("eval_run.py", self.brain, "--name", "demo", "--grades", g, "--date", "2026-12-07")
        self.assertTrue((self.brain / "evals" / "demo" / "results" / "2026-12-07-2.md").is_file())

    def test_held_out_tally(self):
        run("eval_init.py", self.brain, "--name", "demo", "--held-out", "3")
        g = self.root / "g.json"
        g.write_text(json.dumps(self.grades()))
        r = run("eval_run.py", self.brain, "--name", "demo", "--grades", g, "--set", "held-out")
        self.assertIn("of 3 graded", r.stdout)
        self.assertNotIn("case-01", r.stdout)

    def test_bad_grades_rejected(self):
        run("eval_init.py", self.brain, "--name", "demo")
        bad = self.grades(); bad["cases"]["case-03"]["q2"] = 4      # a 1 to 5 style score is not yes/no
        g = self.root / "g.json"
        g.write_text(json.dumps(bad))
        r = run("eval_run.py", self.brain, "--name", "demo", "--grades", g)
        self.assertEqual(r.returncode, 1)
        self.assertIn("case-03", r.stdout)

    def test_same_judge_warning(self):
        run("eval_init.py", self.brain, "--name", "demo")
        g = self.root / "g.json"
        g.write_text(json.dumps(self.grades(judge="same", producer="same")))
        r = run("eval_run.py", self.brain, "--name", "demo", "--grades", g)
        self.assertIn("same model as the producer", r.stdout)

    def test_check_catches_too_few_hard_cases(self):
        run("eval_init.py", self.brain, "--name", "demo")
        for i in (7, 8, 9, 10):
            p = self.brain / "evals" / "demo" / "cases" / f"case-{i:02d}" / "case.json"
            d = json.loads(p.read_text()); d["difficulty"] = "normal"; p.write_text(json.dumps(d))
        r = run("eval_run.py", self.brain, "--name", "demo", "--check")
        self.assertEqual(r.returncode, 1)
        self.assertIn("hard", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
