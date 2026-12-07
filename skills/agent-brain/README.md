# agent-brain

An agent skill that sets up an agent with a memory, a first skill and an eval, together with the owner, one step at a time. It gives you the files, not just the idea.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What you get

A `brain/` folder your agent reads every session:

    brain/
      AGENTS.md       the rules: read me, voice and facts first; never delete; date every new fact;
                      ask before anything irreversible; flag conflicting files
      me.md           who the owner is, what they do, what they are working on
      voice.md        how the owner writes and speaks
      facts.md        what is true, each fact dated
      decisions.md    decisions and why
      taste.md        5 loves and 5 hates, with reasons
      inbox.md        unsorted notes
      people/  projects/  skills/  evals/  briefs/  proposed/

And five scripts that do the mechanical work, standard library only, none of which overwrites or deletes anything you already have:

| Script | What it does |
|---|---|
| `scripts/scaffold.py` | Creates `brain/` and its starter files. Files that exist are kept and reported. |
| `scripts/interview.py` | The 25 question interview, one question at a time. Writes answers, dated, into me.md, voice.md and facts.md. |
| `scripts/taste.py` | Writes the taste section from 5 loves and 5 hates. Earlier versions are archived. |
| `scripts/eval_init.py` | Creates an eval: 10 case folders (input.md, great.md, notes.md), a pass or fail grader.md, a results folder. `--held-out N` keeps cases aside. |
| `scripts/eval_run.py` | Checks the eval structure, then tallies a grades file into `evals/<name>/results/<date>.md`. |

## The session, step by step

`SKILL.md` is the workflow your agent follows. In short:

1. **Scaffold.** Run the scaffold and show the owner what was created.
2. **Rules.** Walk through `brain/AGENTS.md`. Naming: many agents read AGENTS.md, and Claude Code reads CLAUDE.md. If the project uses Claude Code, put one line in CLAUDE.md at the project root, "Read brain/AGENTS.md first", so both load the same rules from one place.
3. **Interview.** 25 questions, one at a time. The owner can skip. Answers are the owner's own words, dated.
4. **First skill.** Do the owner's least favorite weekly task once, together. Then write `brain/skills/<name>/SKILL.md` with when to use, steps, checks and a corrections log (`templates/skill/SKILL.md` is the starting point).
5. **Eval.** 10 cases, at least a third hard. grader.md has 3 to 6 yes or no questions, no 1 to 5 scale, and the judge should be a different model from the one that produced the output. Tally the pass rate into a dated results file.
6. **Taste.** 5 loves and 5 hates.
7. **Optional.** A drafts only morning briefing (`optional/morning-briefing.md`) and a nightly review that writes proposals to `brain/proposed/` (`optional/nightly-review.md`).

After each step the agent stops and waits for the owner.

## Install

Needs Python 3.9 or newer. No packages to install.

This skill lives in the starter shelf at `skills/agent-brain/`.

Claude Code, from a clone of this repo:

    git clone https://github.com/gregsonworks/starter-shelf
    cp -R starter-shelf/skills/agent-brain ~/.claude/skills/agent-brain

Codex and other agents that read a skills folder or AGENTS.md: copy `skills/agent-brain` into your agent's skills directory, or point the agent at this folder's `SKILL.md`. The workflow is plain text, so any agent that can run shell commands can follow it.

Then ask your agent: "Set up my agent brain, one step at a time."

## Dry run (sample data)

A full run in a temporary folder on Dec 7, 2026. Every answer, case and grade below is **sample data** made up for the dry run, not a real person or business.

**Scaffold.** Creates everything, and a second run keeps what exists:

    $ python3 scripts/scaffold.py <dryrun>
    Scaffold of <dryrun>/brain
      created  brain/AGENTS.md
      created  brain/me.md
      created  brain/voice.md
      created  brain/facts.md
      created  brain/decisions.md
      created  brain/taste.md
      created  brain/inbox.md
      created  brain/people/
      created  brain/projects/
      created  brain/skills/
      created  brain/evals/
      created  brain/briefs/
      created  brain/proposed/

**Interview.** Two sample answers and one skip, then `brain/me.md`:

    $ python3 scripts/interview.py answer brain --text "SAMPLE: Alex, I run a small online shop"
    Recorded question 1 in brain/me.md.

    Question 2 of 25 (goes to me.md)
    What is your role right now: founder, employee, freelancer, student, or something else? What are you responsible for?

    # Me

    Who I am, what I do, what I am working on. Filled in by the interview. Newest entries at the bottom, each with a date.

    <!-- interview:begin -->
    ## From the interview

    - **Name and what I do** (2026-12-07): SAMPLE: Alex, I run a small online shop
    - **Role** (2026-12-07): SAMPLE: owner, responsible for stock, orders and marketing
    - **Current work** (2026-12-07): skipped, ask again later

    <!-- interview:end -->

**Eval.** A sample weekly stock report skill, 10 sample cases, 3 held out, and a sample grades file:

    $ python3 scripts/eval_run.py brain --name weekly-stock-report --check
    eval weekly-stock-report: 10 cases, 4 hard, 3 held out, 4 grader questions
    OK

    $ python3 scripts/eval_run.py brain --name weekly-stock-report --grades grades-sample.json

    # Eval results: weekly-stock-report

    Date: 2026-12-07. Set: all. Judge: SAMPLE judge model B.

    Outputs produced by: SAMPLE producer model A.

    **Pass rate: 5 of 10 graded (50%).**
    Hard cases: 1 of 4 passed (25%).

    | Case | Difficulty | Set | Result | Failed questions | Note |
    |---|---|---|---|---|---|
    | case-01 | normal | tune | pass |  |  |
    | case-02 | normal | tune | pass |  |  |
    | case-03 | normal | tune | fail | q1, q4 | guessed the missing SKU |
    | case-04 | normal | tune | pass |  |  |
    | case-05 | normal | tune | fail | q3 | wrote paragraphs, owner wants bullets |
    | case-06 | normal | tune | pass |  |  |
    | case-07 | hard | tune | fail | q4 | needed a hint to find the columns |
    | case-08 | hard | held-out | fail | q1, q2, q4 | used stale stock without flagging |
    | case-09 | hard | held-out | pass |  |  |
    | case-10 | hard | held-out | fail | q1, q2, q4 | added two currencies together |

    written to brain/evals/weekly-stock-report/results/2026-12-07.md

The held out set on its own (`--set held-out`) came to 1 of 3 graded (33%).

## Tests

    python3 tests/test_agent_brain.py

18 tests. They check that the scaffold creates every file and never overwrites, that the interview has 25 questions and routes each to the right file, that skips and re-answers keep history, that taste needs 5 and 5 and archives the old version, that the eval has 10 cases with at least a third hard and a held out split, that the tally computes the pass rate and never overwrites a results file, that a grades file with a 1 to 5 style score is rejected, and that a judge that is the same model as the producer is flagged.

## Honest limits

- The scripts organize files. The thinking, the interview and the judging are done by your agent and by you.
- The eval runner does not grade. It reads a grades file that a judge (a person or a different model) wrote, and tallies it.
- "Never delete" is a rule in AGENTS.md and a habit in the scripts. It cannot stop someone deleting a file by hand.
- The memory is only as good as what the owner tells it. Skipped questions stay visible as skipped.
- Nothing here sends, posts or publishes. The optional briefing and nightly review write files only.

## License

MIT. See LICENSE in this folder.

Part of what GregsonWorks builds and gives away: https://github.com/gregsonworks/starter-shelf
