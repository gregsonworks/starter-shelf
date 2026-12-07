#!/usr/bin/env python3
"""Create the brain/ folder and its starter files. Never overwrites an existing file.

    python3 scripts/scaffold.py [TARGET_DIR]

TARGET_DIR defaults to the current directory. Files that already exist are
left exactly as they are and reported as kept. Standard library only.
"""
import argparse
import sys
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / "templates"

FILES = {
    "AGENTS.md": "AGENTS.md",
    "me.md": "me.md",
    "voice.md": "voice.md",
    "facts.md": "facts.md",
    "decisions.md": "decisions.md",
    "taste.md": "taste.md",
    "inbox.md": "inbox.md",
}
DIRS = ["people", "projects", "skills", "evals", "briefs", "proposed"]


def scaffold(target: Path):
    brain = target / "brain"
    created, kept = [], []
    brain.mkdir(parents=True, exist_ok=True)
    for name, tpl in FILES.items():
        dest = brain / name
        if dest.exists():
            kept.append(f"brain/{name}")
            continue
        dest.write_text((TEMPLATES / tpl).read_text(encoding="utf-8"), encoding="utf-8")
        created.append(f"brain/{name}")
    for d in DIRS:
        p = brain / d
        keep = p / ".gitkeep"
        if p.is_dir():
            kept.append(f"brain/{d}/")
            continue
        if p.exists():
            kept.append(f"brain/{d} (exists but is not a folder)")
            continue
        p.mkdir(parents=True)
        keep.write_text("", encoding="utf-8")
        created.append(f"brain/{d}/")
    return created, kept


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", nargs="?", default=".")
    a = ap.parse_args(argv)
    target = Path(a.target)
    if target.exists() and not target.is_dir():
        print(f"not a directory: {target}", file=sys.stderr)
        return 2
    target.mkdir(parents=True, exist_ok=True)
    created, kept = scaffold(target)
    print(f"Scaffold of {target.resolve() / 'brain'}")
    for c in created:
        print(f"  created  {c}")
    for k in kept:
        print(f"  kept     {k} (already existed, not touched)")
    claude = target / "CLAUDE.md"
    agents = target / "AGENTS.md"
    if claude.exists() and not agents.exists():
        print("\nNote: this project has a CLAUDE.md at its root. Add one line to it, \"Read brain/AGENTS.md first\",")
        print("so Claude Code finds the same rules. Do not copy the rules twice, or they will drift apart.")
    else:
        print("\nFor Claude Code, which reads CLAUDE.md: put one line in CLAUDE.md at the project root,")
        print("\"Read brain/AGENTS.md first\", so both tools load the same rules from one place.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
