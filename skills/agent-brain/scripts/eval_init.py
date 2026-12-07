#!/usr/bin/env python3
"""Create an eval for one skill: brain/evals/<name>/ with 10 case folders, a grader and a results folder.

    python3 scripts/eval_init.py BRAIN_DIR --name weekly-report
    python3 scripts/eval_init.py BRAIN_DIR --name weekly-report --held-out 3

Each case folder has input.md, great.md and notes.md, plus case.json holding its
difficulty. At least a third of the cases are marked hard (cases 8, 9 and 10 by
default). Existing files are never overwritten. Standard library only.
"""
import argparse
import json
import re
import sys
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / "templates" / "eval"


def slug_ok(name):
    return re.fullmatch(r"[a-z0-9][a-z0-9-]{0,60}", name) is not None


def hard_cases(total, held_out):
    """Indices (1 based) that are hard: the last third, spread so both splits get hard cases."""
    n_hard = -(-total // 3)  # ceil
    idx = list(range(total - n_hard + 1, total + 1))
    return set(idx)


def init(brain: Path, name: str, cases: int, held_out: int):
    root = brain / "evals" / name
    created, kept = [], []
    hard = hard_cases(cases, held_out)
    held_start = cases - held_out + 1 if held_out else cases + 1

    def put(path: Path, text: str):
        if path.exists():
            kept.append(str(path.relative_to(brain.parent)))
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        created.append(str(path.relative_to(brain.parent)))

    for i in range(1, cases + 1):
        cid = f"case-{i:02d}"
        d = root / "cases" / cid
        difficulty = "hard" if i in hard else "normal"
        split = "held-out" if i >= held_start else "tune"
        put(d / "input.md", f"# {cid}: input\n\nThe task or material the skill receives. Replace this text.\n")
        put(d / "great.md", f"# {cid}: what a great result looks like\n\nDescribe or paste the result the owner would call great. The grader compares against this.\n")
        put(d / "notes.md", f"# {cid}: notes\n\nWhy this case is here, what it tests, and traps to watch for.\n")
        put(d / "case.json", json.dumps({"id": cid, "difficulty": difficulty, "split": split}, indent=2) + "\n")
    put(root / "grader.md", (TEMPLATES / "grader.md").read_text(encoding="utf-8").replace("{{SKILL}}", name))
    res = root / "results"
    if not res.is_dir():
        res.mkdir(parents=True)
        created.append(str(res.relative_to(brain.parent)) + "/")
    return created, kept


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("brain", nargs="?", default="brain")
    ap.add_argument("--name", required=True, help="skill name, lowercase with hyphens")
    ap.add_argument("--cases", type=int, default=10)
    ap.add_argument("--held-out", type=int, default=0, help="keep the last N cases for a held-out check")
    a = ap.parse_args(argv)
    brain = Path(a.brain)
    if not brain.is_dir():
        print(f"no brain folder at {brain}. Run scaffold.py first.", file=sys.stderr)
        return 2
    if not slug_ok(a.name):
        print("name must be lowercase letters, digits and hyphens", file=sys.stderr)
        return 2
    if a.cases < 3 or not (0 <= a.held_out < a.cases):
        print("need at least 3 cases, and held-out must be smaller than the total", file=sys.stderr)
        return 2
    created, kept = init(brain, a.name, a.cases, a.held_out)
    print(f"Eval for {a.name} in {brain / 'evals' / a.name}")
    for c in created:
        print(f"  created  {c}")
    for k in kept:
        print(f"  kept     {k} (already existed, not touched)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
