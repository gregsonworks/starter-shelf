---
name: code-tidy
description: Clean up and organize a codebase safely. Scans a repo, runs the project's own formatter and linter, finds unused imports, dead code, duplicate helpers and messy folder layout, proposes a plan, applies safe changes in small commits, and proves with tests before and after that behavior did not change. Use when asked to clean up, tidy, organize, declutter or refactor code without changing what it does.
---

# code-tidy

Tidy a codebase without changing what it does. Small commits, tests before and after, and a plain statement of anything that could change behavior.

The helper is `scripts/tidy_scan.py` in this skill's folder. It uses only the Python standard library and never edits your code.

## Rules

1. **Behavior stays the same.** A tidy change moves, renames, removes unused things or reformats. It does not fix bugs, change output, change a public name, or change a dependency. If you spot a bug, write it in the report. Do not fix it in a tidy commit.
2. **Tests first.** No baseline, no tidy. If there are no tests, say so and limit yourself to formatter output and removing imports the linter flags.
3. **One kind of change per commit.** Format in one, unused imports in another, a move in another. A reviewer should be able to read each in a minute.
4. **Say so when behavior might change.** Some changes cannot be proven safe by tests (a function used only through reflection, a public API, an import with side effects). Do not do those silently. Put them in a "needs your call" list.
5. **Work on a branch.** `git switch -c tidy/YYYY-MM-DD`. Never touch main directly. Never push, force push or rewrite history unless the user asks.
6. **Respect the project.** Follow its formatter, linter, naming and layout conventions. Do not introduce a new tool.

## Workflow

1. **Orient.** Confirm the repo path and that the git tree is clean (`git status --short`). If it is dirty, stop and ask the user to commit or stash.
2. **Scan.**

        python3 scripts/tidy_scan.py scan .          # human report
        python3 scripts/tidy_scan.py scan . --json   # for your own processing

   It reports the project's formatter, linter and test commands, unused imports (Python and JS/TS), dead code candidates, identical duplicate helpers, and layout smells (crowded root, mixed file naming, grab bag folders, junk file names, tracked junk, files over 600 lines).
3. **Baseline.**

        python3 scripts/tidy_scan.py baseline .                  # uses the detected test command
        python3 scripts/tidy_scan.py baseline . --cmd "pytest -q"

   If tests already fail, report that and stop. Do not tidy on a red baseline unless the user says to.
4. **Plan.** Write a short plan before editing. Sort every finding into three lists:
   - *Safe, do it:* formatter output, unused imports the linter agrees on, junk files, untracked temp files.
   - *Likely safe, verify:* dead code candidates (search the whole repo, docs, configs, scripts and tests for the name, and check for dynamic use), identical duplicate helpers (keep one, point callers at it).
   - *Needs the user's call:* anything public, anything moved across packages, anything the tests do not cover, renames that touch an API.
   Show the plan to the user. If they are not around, do the safe list only.
5. **Apply in small commits,** in this order, running `scripts/tidy_scan.py verify .` after each:
   1. Run the project's own formatter. Commit as `tidy: format`. If the diff is huge, tell the user before committing.
   2. Run the project's own linter with its safe auto fix. Commit as `tidy: lint fixes`.
   3. Remove unused imports. Keep imports that exist for side effects, re-exports (`__init__.py`, `__all__`) and type checking. Commit as `tidy: remove unused imports`.
   4. Remove dead code you verified. One module per commit. `tidy: remove unused <name>`.
   5. Merge duplicate helpers: keep the better placed copy, update callers, delete the other. `tidy: dedupe <name>`.
   6. Layout moves last (`git mv`, update imports and config paths). One folder per commit. `tidy: move <x> to <y>`.
   `verify` compares test results to the baseline. On a regression, revert that commit (`git revert --no-edit HEAD`) and move it to the "needs your call" list.
6. **Final check.** Run the full test command once more, then `scan` again to show what shrank.
7. **Report.** Give the user: the branch name, the commit list, test result before and after, what you did not touch and why, the "needs your call" list, and any bug you noticed but left alone. Use real numbers from the scan, not estimates.

## Honest limits to tell the user

- The scanner is heuristic. Dead code candidates are names that appear once in the repo. It cannot see reflection, plugin loading by string, or code used by other repos.
- Duplicate detection finds identical bodies, not similar ones.
- Unused import detection for JS and TS is text based. Check the linter agrees before removing.
- Tests prove only what they cover.

## Never

- Change behavior and call it a tidy.
- Delete something without searching for how it is used.
- Skip the baseline or the verify step.
- Commit to main, push, or rewrite history unprompted.
