---
name: agent-brain
description: Set up an agent with a memory, a first skill and an eval, one step at a time with the owner. Creates a brain/ folder (me, voice, facts, decisions, taste, inbox), runs a 25 question interview, turns the owner's least favorite weekly task into a skill, builds a 10 case eval with a pass or fail grader, and records taste. Use when someone wants their agent to remember them, learn their voice, or prove a skill works.
---

# agent-brain

Give an agent a memory, a first skill and a way to prove the skill works. You and the owner do it together, one step at a time. After each step you stop and wait for the owner's answer.

Scripts live in `scripts/` in this skill's folder. They use only the Python standard library. None of them deletes or overwrites anything the owner already has.

## How to run the session
- One step at a time. Finish a step, show what was written, and wait.
- Use the owner's own words in the memory files. Do not polish them into something they did not say.
- Date every fact (YYYY-MM-DD).
- Never delete. If something changes, add a dated correction.
- Ask before anything irreversible: sending, posting, deleting, buying.

## Step 1. Scaffold the brain
    python3 scripts/scaffold.py [PROJECT_DIR]

Creates `brain/` with AGENTS.md, me.md, voice.md, facts.md, decisions.md, taste.md, inbox.md, and the folders people/, projects/, skills/, evals/, briefs/, proposed/. Existing files are kept and reported.

Show the owner the list. Explain the files in one line each:
- AGENTS.md: the rules the agent follows every session. Read me, voice and facts first. Never delete. Date every new fact. Ask before anything irreversible. Flag conflicting files instead of choosing.
- me.md, voice.md, facts.md: who the owner is, how they write, what is true.
- decisions.md: decisions and why. inbox.md: unsorted notes. taste.md: loves and hates.
- Naming: many agents read AGENTS.md. Claude Code reads CLAUDE.md. If the project uses Claude Code, put one line in CLAUDE.md at the project root, "Read brain/AGENTS.md first", so both load the same rules from one place.

Wait for the owner.

## Step 2. The 25 question interview
Ask one question at a time. Record each answer with:

    python3 scripts/interview.py next   brain
    python3 scripts/interview.py answer brain --text "the owner's answer"
    python3 scripts/interview.py skip   brain
    python3 scripts/interview.py status brain

Answers go to me.md (questions 1 to 11), voice.md (12 to 18) and facts.md (19 to 25). The script writes only inside a marked section of each file, keeps earlier answers when one is changed (`--redo N`), and never touches text outside the markers.

If the owner gives a short answer, ask one follow up, then move on. If they skip, record the skip and come back later. At the end, show the three files and ask if anything is wrong.

Wait for the owner.

## Step 3. Do the least favorite weekly task once
Ask which weekly task they dislike most (question 9 may already say). Do that task with them now, by hand, with the agent. Watch what they correct.

Then write it up as a skill from `templates/skill/SKILL.md`:

    brain/skills/<name>/SKILL.md

It needs: when to use, steps, checks before handing back, and a corrections log. Put every correction the owner made while you did the task into the corrections log, dated. Show the owner the skill and ask what is missing.

Wait for the owner.

## Step 4. Build the eval
    python3 scripts/eval_init.py brain --name <name>
    python3 scripts/eval_init.py brain --name <name> --held-out 3

Creates `brain/evals/<name>/` with ten case folders, each holding input.md, great.md and notes.md, plus grader.md and results/. Cases 7 to 10 are marked hard, which is more than a third. With `--held-out 3`, the last three cases are kept aside and not used while tuning the skill.

Fill the cases with the owner: real examples of the task if possible. great.md is what the owner would call great. notes.md says why the case is there.

grader.md is pass or fail, 3 to 6 yes or no questions, no 1 to 5 scale. The judge should be a different model from the one that produced the output.

Check the structure, then tally a run:

    python3 scripts/eval_run.py brain --name <name> --check
    python3 scripts/eval_run.py brain --name <name> --grades grades.json
    python3 scripts/eval_run.py brain --name <name> --grades grades.json --set held-out

The tally writes `brain/evals/<name>/results/<date>.md` with the pass rate, hard case pass rate, and the failed questions per case. Use the failures to update the skill's corrections log, change the skill, and run again.

Wait for the owner.

## Step 5. Taste
Ask for 5 things the owner loves and 5 they hate, in work and writing, each with a reason. Save them as JSON and write the file:

    python3 scripts/taste.py brain --input taste.json

Earlier taste is archived, not deleted.

Wait for the owner.

## Step 6. Optional routines
Only if the owner wants them:
- `optional/morning-briefing.md`: a drafts only briefing written to brain/briefs/. Never sent.
- `optional/nightly-review.md`: a review that writes proposals to brain/proposed/. The owner accepts or declines each one.

Copy the one they want into brain/skills/ and tell the agent when to run it.

## Done
Summarize for the owner: what files exist, how many interview questions were answered, which skill was written, the eval pass rate with its date, and what is still open.
