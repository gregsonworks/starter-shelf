#!/usr/bin/env python3
"""Check an eval's structure, or tally a grades file into a dated results file.

    python3 scripts/eval_run.py BRAIN_DIR --name weekly-report --check
    python3 scripts/eval_run.py BRAIN_DIR --name weekly-report --grades grades.json
    python3 scripts/eval_run.py BRAIN_DIR --name weekly-report --grades grades.json --set held-out

--check confirms there are 10 cases, each with input.md, great.md and notes.md,
that at least a third are hard, and that grader.md has 3 to 6 numbered yes/no questions.

--grades reads a grades file written by the judge:
    {"judge": "model name", "producer": "model that made the outputs",
     "cases": {"case-01": {"q1": true, "q2": false, ...}}}
A case passes only when every grader question is yes. The tally is written to
brain/evals/<name>/results/<date>.md (a second run on the same day gets -2, -3).
Nothing is ever overwritten. Standard library only.
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

Q_LINE = re.compile(r"^\s*(\d+)\.\s+(.*\S)\s*$")


def grader_questions(text: str):
    qs = []
    for line in text.splitlines():
        m = Q_LINE.match(line)
        if m and m.group(2).rstrip().endswith("?"):
            qs.append(m.group(2).strip())
    return qs


def load_cases(eval_dir: Path):
    cases = []
    cdir = eval_dir / "cases"
    for d in sorted(p for p in cdir.iterdir() if p.is_dir()) if cdir.is_dir() else []:
        meta = {"id": d.name, "difficulty": "normal", "split": "tune"}
        cj = d / "case.json"
        if cj.exists():
            try:
                meta.update(json.loads(cj.read_text(encoding="utf-8")))
            except ValueError:
                meta["bad_json"] = True
        meta["files_ok"] = all((d / f).is_file() for f in ("input.md", "great.md", "notes.md"))
        cases.append(meta)
    return cases


def check(eval_dir: Path):
    problems, notes = [], []
    cases = load_cases(eval_dir)
    if len(cases) != 10:
        problems.append(f"expected 10 cases, found {len(cases)}")
    for c in cases:
        if not c["files_ok"]:
            problems.append(f"{c['id']}: needs input.md, great.md and notes.md")
        if c.get("bad_json"):
            problems.append(f"{c['id']}: case.json is not valid JSON")
    hard = [c for c in cases if c.get("difficulty") == "hard"]
    if cases and len(hard) * 3 < len(cases):
        problems.append(f"only {len(hard)} of {len(cases)} cases are hard; need at least a third")
    g = eval_dir / "grader.md"
    if not g.is_file():
        problems.append("grader.md is missing")
        qs = []
    else:
        qs = grader_questions(g.read_text(encoding="utf-8"))
        if not 3 <= len(qs) <= 6:
            problems.append(f"grader.md has {len(qs)} numbered questions ending in '?'; need 3 to 6")
    held = [c for c in cases if c.get("split") == "held-out"]
    notes.append(f"{len(cases)} cases, {len(hard)} hard, {len(held)} held out, {len(qs)} grader questions")
    return problems, notes, cases, qs


def tally(cases, qs, grades: dict, which: str):
    keys = [f"q{i}" for i in range(1, len(qs) + 1)]
    chosen = [c for c in cases if which == "all" or c.get("split") == which]
    rows, problems = [], []
    graded = grades.get("cases", {})
    for c in chosen:
        g = graded.get(c["id"])
        if g is None:
            rows.append({"id": c["id"], "difficulty": c.get("difficulty", "normal"), "split": c.get("split", "tune"), "result": "not graded", "failed_qs": []})
            continue
        missing = [k for k in keys if k not in g]
        bad = [k for k in keys if k in g and not isinstance(g[k], bool)]
        if missing or bad:
            problems.append(f"{c['id']}: missing or non yes/no answers for {', '.join(missing + bad)}")
            continue
        failed = [k for k in keys if not g[k]]
        rows.append({"id": c["id"], "difficulty": c.get("difficulty", "normal"), "split": c.get("split", "tune"),
                     "result": "pass" if not failed else "fail", "failed_qs": failed, "note": str(g.get("note", "")).strip()})
    return rows, problems


def results_path(eval_dir: Path, date: str, which: str) -> Path:
    base = date + ("" if which == "all" else f"-{which}")
    p = eval_dir / "results" / f"{base}.md"
    n = 2
    while p.exists():
        p = eval_dir / "results" / f"{base}-{n}.md"
        n += 1
    return p


def render(name, rows, qs, grades, date, which):
    graded = [r for r in rows if r["result"] in ("pass", "fail")]
    passed = [r for r in graded if r["result"] == "pass"]
    hard = [r for r in graded if r["difficulty"] == "hard"]
    hard_pass = [r for r in hard if r["result"] == "pass"]
    pct = lambda a, b: f"{(100.0 * a / b):.0f}%" if b else "n/a"
    out = [f"# Eval results: {name}", "",
           f"Date: {date}. Set: {which}. Judge: {grades.get('judge', 'not recorded')}.", ""]
    prod = grades.get("producer")
    if prod:
        out.append(f"Outputs produced by: {prod}.")
        if grades.get("judge") and prod.strip().lower() == str(grades["judge"]).strip().lower():
            out.append("Warning: the judge is the same model as the producer. Use a different model as the judge.")
        out.append("")
    out += [f"**Pass rate: {len(passed)} of {len(graded)} graded ({pct(len(passed), len(graded))}).**",
            f"Hard cases: {len(hard_pass)} of {len(hard)} passed ({pct(len(hard_pass), len(hard))}).", ""]
    not_graded = [r for r in rows if r["result"] == "not graded"]
    if not_graded:
        out.append(f"Not graded: {len(not_graded)} ({', '.join(r['id'] for r in not_graded)}). They are not counted in the pass rate.")
        out.append("")
    out += ["| Case | Difficulty | Set | Result | Failed questions | Note |", "|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r['id']} | {r['difficulty']} | {r['split']} | {r['result']} | {', '.join(r['failed_qs']) or ''} | {r.get('note', '').replace('|', '/')} |")
    out += ["", "Grader questions (a case passes only when all are yes):", ""]
    for i, q in enumerate(qs, 1):
        out.append(f"{i}. {q}")
    return "\n".join(out) + "\n", len(passed), len(graded)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("brain", nargs="?", default="brain")
    ap.add_argument("--name", required=True)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--grades")
    ap.add_argument("--set", dest="which", choices=["all", "tune", "held-out"], default="all")
    ap.add_argument("--date", default=None, help="date for the results file, YYYY-MM-DD (default today)")
    a = ap.parse_args(argv)
    eval_dir = Path(a.brain) / "evals" / a.name
    if not eval_dir.is_dir():
        print(f"no eval at {eval_dir}. Run eval_init.py first.", file=sys.stderr)
        return 2
    problems, notes, cases, qs = check(eval_dir)
    if a.check or not a.grades:
        print(f"eval {a.name}: " + "; ".join(notes))
        for p in problems:
            print(f"  problem: {p}")
        print("OK" if not problems else "NOT OK")
        return 0 if not problems else 1
    if problems:
        print("eval structure problems, fix these first:")
        for p in problems:
            print(f"  {p}")
        return 1
    try:
        grades = json.loads(Path(a.grades).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"cannot read grades: {e}", file=sys.stderr)
        return 2
    rows, gproblems = tally(cases, qs, grades, a.which)
    if gproblems:
        print("grades file problems:")
        for p in gproblems:
            print(f"  {p}")
        return 1
    date = a.date or dt.date.today().isoformat()
    text, passed, graded = render(a.name, rows, qs, grades, date, a.which)
    p = results_path(eval_dir, date, a.which)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    print(text)
    print(f"written to {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
