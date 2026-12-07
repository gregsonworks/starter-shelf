#!/usr/bin/env python3
"""The 25 question interview, one question at a time, writing brain/me.md, voice.md and facts.md.

    python3 scripts/interview.py next   [BRAIN_DIR]
    python3 scripts/interview.py answer [BRAIN_DIR] --text "the owner's answer, in their words"
    python3 scripts/interview.py skip   [BRAIN_DIR]
    python3 scripts/interview.py status [BRAIN_DIR]
    python3 scripts/interview.py build  [BRAIN_DIR]      rewrite the interview section of the three files

Progress lives in brain/.interview/answers.json. Recorded answers are never
deleted: re-answering a question keeps the earlier answer and adds the new one
with its date. The generated section in each file sits between two markers, so
anything the owner or agent wrote outside the markers is left alone.
Standard library only.
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUESTIONS = json.loads((HERE / "questions.json").read_text(encoding="utf-8"))
TOTAL = len(QUESTIONS)
BEGIN = "<!-- interview:begin -->"
END = "<!-- interview:end -->"
LABELS = {
    "name": "Name and what I do", "role": "Role", "current_work": "Current work", "goals": "Goals",
    "measures": "How I measure a good week", "working_hours": "Working hours and time zone", "tools": "Daily tools",
    "people": "People I hear about most", "weekly_chores": "Weekly task I dislike most", "where_time_goes": "Where time goes",
    "agent_hopes": "What I want off my plate", "tone": "Tone", "length": "Length", "words_to_avoid": "Words and punctuation to avoid",
    "words_you_like": "Words I like", "own_writing": "Something I wrote that sounds like me", "bad_writing": "Writing I dislike",
    "format_habits": "Layout", "business_basics": "Work basics", "audience": "Audience", "hard_rules": "Hard rules",
    "off_limits": "Off limits", "deadlines": "Deadlines and recurring commitments", "decisions": "Recent decisions",
    "anything_else": "Anything else",
}


def state_file(brain: Path) -> Path:
    return brain / ".interview" / "answers.json"


def load(brain: Path) -> dict:
    p = state_file(brain)
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))


def save(brain: Path, data: dict) -> None:
    p = state_file(brain)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def next_unanswered(data: dict):
    for q in QUESTIONS:
        if str(q["n"]) not in data:
            return q
    return None


def today() -> str:
    return dt.date.today().isoformat()


def latest(entry):
    return entry["history"][-1]


def render_file(fname: str, data: dict) -> str:
    lines = [BEGIN, f"## From the interview", ""]
    for q in QUESTIONS:
        if q["file"] != fname:
            continue
        e = data.get(str(q["n"]))
        if e is None:
            continue
        last = latest(e)
        label = LABELS.get(q["key"], q["key"])
        if last.get("skipped"):
            lines.append(f"- **{label}** ({last['date']}): skipped, ask again later")
        else:
            text = last["text"].strip().replace("\n", "\n  ")
            lines.append(f"- **{label}** ({last['date']}): {text}")
        for old in e["history"][:-1]:
            if old.get("skipped"):
                continue
            lines.append(f"  - earlier ({old['date']}): {old['text'].strip()}")
    lines += ["", END]
    return "\n".join(lines) + "\n"


def build(brain: Path) -> list:
    data = load(brain)
    touched = []
    for fname in ("me.md", "voice.md", "facts.md"):
        p = brain / fname
        block = render_file(fname, data)
        old = p.read_text(encoding="utf-8") if p.exists() else f"# {fname[:-3].capitalize()}\n"
        if BEGIN in old and END in old:
            pre = old[: old.index(BEGIN)]
            post = old[old.index(END) + len(END):]
            new = pre + block.rstrip("\n") + post
        else:
            new = old.rstrip("\n") + "\n\n" + block
        if new != old:
            p.write_text(new, encoding="utf-8")
        touched.append(str(p))
    return touched


def record(brain: Path, text, skipped: bool, redo: int | None):
    data = load(brain)
    if redo is not None:
        q = next((x for x in QUESTIONS if x["n"] == redo), None)
        if q is None:
            print(f"no question {redo}", file=sys.stderr)
            return 2, None
    else:
        q = next_unanswered(data)
        if q is None:
            print("All 25 questions are answered. Use --redo N to change one.")
            return 0, None
    entry = data.setdefault(str(q["n"]), {"key": q["key"], "file": q["file"], "history": []})
    entry["history"].append({"date": today(), "text": "" if skipped else text, "skipped": skipped})
    save(brain, data)
    build(brain)
    return 0, q


def progress(data: dict) -> str:
    done = sum(1 for q in QUESTIONS if str(q["n"]) in data and not latest(data[str(q["n"])]).get("skipped"))
    skipped = sum(1 for q in QUESTIONS if str(q["n"]) in data and latest(data[str(q["n"])]).get("skipped"))
    return f"{done} of {TOTAL} answered, {skipped} skipped"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="action", required=True)
    for name in ("next", "answer", "skip", "status", "build"):
        s = sub.add_parser(name)
        s.add_argument("brain", nargs="?", default="brain")
        if name in ("answer", "skip"):
            s.add_argument("--redo", type=int, default=None, help="replace the answer to question N (the old one is kept)")
        if name == "answer":
            s.add_argument("--text", required=True)
    a = ap.parse_args(argv)
    brain = Path(a.brain)
    if not brain.is_dir():
        print(f"no brain folder at {brain}. Run scaffold.py first.", file=sys.stderr)
        return 2
    data = load(brain)

    if a.action == "next":
        q = next_unanswered(data)
        if q is None:
            print(f"All {TOTAL} questions are answered ({progress(data)}).")
            return 0
        print(f"Question {q['n']} of {TOTAL} (goes to {q['file']})")
        print(q["q"])
        return 0

    if a.action in ("answer", "skip"):
        if a.action == "answer" and not a.text.strip():
            print("empty answer. Use skip if the owner passed.", file=sys.stderr)
            return 2
        rc, q = record(brain, getattr(a, "text", ""), a.action == "skip", a.redo)
        if q is None:
            return rc
        data = load(brain)
        print(f"Recorded question {q['n']} in brain/{q['file']}.")
        nxt = next_unanswered(data)
        if nxt:
            print(f"\nQuestion {nxt['n']} of {TOTAL} (goes to {nxt['file']})")
            print(nxt["q"])
        else:
            print(f"\nAll {TOTAL} questions are answered ({progress(data)}).")
        return 0

    if a.action == "build":
        for p in build(brain):
            print(f"wrote interview section of {p}")
        return 0

    print(progress(data))
    for q in QUESTIONS:
        e = data.get(str(q["n"]))
        mark = "." if e is None else ("s" if latest(e).get("skipped") else "x")
        print(f"  [{mark}] {q['n']:>2} {q['file']:<9} {LABELS.get(q['key'], q['key'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
