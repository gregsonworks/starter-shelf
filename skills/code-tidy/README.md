# code-tidy

An agent skill that cleans up and organizes a codebase without changing what it does.

Someone on X asked for a skill or plugin to clean up and organize code. This is our answer. It scans the repo, runs the project's own formatter and linter, finds unused imports, dead code, duplicate helpers and messy layout, proposes a plan, applies the safe changes in small commits, and proves with the project's tests, before and after, that behavior did not change.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What it does

1. Scans the repo (`scripts/tidy_scan.py scan`) and finds the project's own formatter, linter and test command.
2. Records a test baseline before anything changes (`baseline`).
3. Writes a plan that sorts every finding into safe, likely safe, and needs your call.
4. Applies changes one kind at a time, in small commits on a branch: format, lint fixes, unused imports, dead code, duplicate helpers, then folder moves.
5. Re-runs the tests after each commit (`verify`) and reverts any commit that breaks them.
6. Reports what changed, what it left alone, and any bug it noticed but did not touch.

The rule it works by: a tidy change never changes behavior. If a change might, it goes on a list for you and is not done silently.

## What the scanner finds

- Unused imports in Python (AST based) and JavaScript or TypeScript (text based).
- Dead code candidates: top level Python functions and classes whose name appears nowhere else in the repo.
- Duplicate helpers: functions with identical bodies, in Python (AST) and JS or TS (normalized text).
- Layout smells: crowded root, folders with over 40 files, grab bag folders, mixed file naming in one folder, junk names like `.bak` and `copy`, tracked junk like `.DS_Store`, files over 600 lines, very deep paths.
- Detected tooling: ruff, black, isort, flake8, eslint, prettier, biome, gofmt, go vet, cargo fmt, clippy, and the test command (npm test, pytest or unittest, go test, cargo test, make test).

It is read only. It never edits your files. The editing is done by your agent, following `SKILL.md`, using your project's own tools.

## Install

Needs Python 3.9 or newer. No packages to install.

This skill lives in the starter shelf at `skills/code-tidy/`.

Claude Code, from a clone of this repo:

    git clone https://github.com/gregsonworks/starter-shelf
    cp -R starter-shelf/skills/code-tidy ~/.claude/skills/code-tidy

Codex and other agents that read a skills folder or AGENTS.md: copy `skills/code-tidy` into your agent's skills directory, or point the agent at this folder's `SKILL.md`. The workflow is plain text, so any agent that can run shell commands can follow it.

Then ask your agent: "Use code-tidy to clean up this repo."

## Use the helper directly

    python3 scripts/tidy_scan.py scan path/to/repo
    python3 scripts/tidy_scan.py scan path/to/repo --json
    python3 scripts/tidy_scan.py baseline path/to/repo
    python3 scripts/tidy_scan.py baseline path/to/repo --cmd "pytest -q"
    python3 scripts/tidy_scan.py verify path/to/repo

The baseline is stored in `.git/code-tidy/` (or `~/.cache/code-tidy/` outside git), so it never shows up in your working tree.

## Real output

A scan of `tests/fixtures/messy`, a small repo in this project with problems planted on purpose (unused imports in Python and JS, a duplicate helper in Python and another in JS, an orphan function, a `.bak` file). Absolute path shortened, nothing else edited:

    $ python3 scripts/tidy_scan.py scan tests/fixtures/messy

    code-tidy scan of tests/fixtures/messy
    5 files, languages: python, javascript, git: yes

    Project tooling found (run these yourself, they are the project's own rules):
      formatters: none found
      linters:    none found
      tests:      python3 -m unittest discover -s tests

    Unused imports (6), high confidence. Check for side-effect imports before removing:
      src/app.py:1  os
      src/app.py:2  sys
      src/app.py:4  OrderedDict
      src/web.js:1  React
      src/web.js:1  useEffect
      src/web.js:2  lodash

    Dead code candidates (3), named nowhere else in the repo. Verify before deleting: public API, plugins, reflection and entry points can hide use:
      src/app.py:19  function orphan_helper  (medium)
      src/app.py:23  function _private_orphan  (high)
      src/util_copy.py:1  function make_slug  (medium)

    Duplicate helpers (2 groups), identical bodies:
      src/app.py:12 slugify  ==  src/util_copy.py:1 make_slug
      src/web.js:10 clampValue  ==  src/web.js:20 clampCopy

    Layout:
      junk looking names: ["src/old-Style_name.py.bak", "src/util_copy.py"]

    TODO/FIXME markers: 0

A scan of the gregsonworks/dashkill repo, a real project with nothing to tidy:

    $ python3 scripts/tidy_scan.py scan dashkill

    code-tidy scan of dashkill
    4 files, languages: python, git: yes

    Project tooling found (run these yourself, they are the project's own rules):
      formatters: none found
      linters:    none found
      tests:      python3 tests.py

    Unused imports (0), high confidence. Check for side-effect imports before removing:

    Dead code candidates (0), named nowhere else in the repo. Verify before deleting: public API, plugins, reflection and entry points can hide use:

    Duplicate helpers (0 groups), identical bodies:

    Layout:
      nothing flagged

    TODO/FIXME markers: 0

Baseline then verify on dashkill, run on Dec 7, 2026:

    $ python3 scripts/tidy_scan.py baseline dashkill
    baseline: `python3 tests.py` exit 0 in 0.2s
    corpus: 31 cases, 29 planted failure dashes, 29 caught
    cli smoke: done
    ALL PASS

    $ python3 scripts/tidy_scan.py verify dashkill
    before: exit 0   after: exit 0   (0.2s)
    ...
    OK: same result as baseline.

We also scanned a shallow clone of pallets/click (179 files) to look for false alarms. It found no unused imports and no dead code, which matches a well kept project, and flagged a handful of very large files and one pair of identical test functions.

## Tests

    python3 tests/test_tidy_scan.py

Eight tests. They run the scanner against the planted fixture and check each planted problem is found and each used import is not flagged. They also prove `verify` fails with a regression message when a change breaks the tests, and that `scan` writes nothing.

## Honest limits

- The scanner is heuristic. A dead code candidate is a name that appears once in the repo. Reflection, plugin loading by string, and use from other repos are invisible to it, so the skill tells your agent to search before deleting.
- Duplicate detection finds identical bodies. Near duplicates are not found.
- JS and TS import checks are text based, not a full parser. Let your linter confirm.
- Dead code detection covers Python only. Unused imports and duplicates cover Python and JS or TS. Go and Rust get tooling detection and layout checks only.
- Tests prove only what they cover. With no tests, the skill limits itself to formatter and linter output and says so.
- It will not decide for you what is public API. Those go on the "needs your call" list.

## License

MIT. See LICENSE.

Part of what GregsonWorks builds and gives away: https://github.com/gregsonworks
