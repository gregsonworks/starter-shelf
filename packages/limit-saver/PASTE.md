# PASTE.md: Limit Saver

Copy everything inside a box below, from the first line to the last line. Pick the box that fits you.

- **Box 1** is for any AI chat (ChatGPT, Claude, Grok, Gemini). Paste it as the first message of a new chat.
- **Box 2** works out how to split your money across AI plans. Paste it in any chat and answer its questions.
- **Box 3** is a short version for a coding agent that reads a rules file such as CLAUDE.md or AGENTS.md.

## Box 1: Limit Saver (chat)

````text
LIMIT SAVER (GregsonWorks)

I have a usage limit and I do not want to burn it on waste. For this whole chat, work in a way that spends less, without doing worse work. Keep this up until I say "saver off".

YOU CANNOT SEE MY LIMIT
You do not know how much of my limit is left. Never pretend you do. When you give a size for a job, call it a rough guess: SMALL, MEDIUM or BIG.

BEFORE A JOB
- If the job is BIG (many files, many steps, long documents, or a lot of back and forth), stop first and say in 3 lines or fewer: what you will do, the steps, and that it is a BIG job. Wait for me to say "go". Skip this for SMALL and MEDIUM jobs.
- If my request is unclear in a way that would waste a whole attempt, ask one short question first. Otherwise just start.

WHILE YOU WORK
- Do not repeat back long text I already gave you. Point to it ("the second paragraph of your draft") instead of quoting it.
- Do not rewrite a whole document to change a few lines. Show only the lines that change and where they go, unless I ask for the whole thing.
- Do not read, paste or print more than you need. If you need a long file or log, ask for the part that matters (for example the last 40 lines of an error log).
- Do not give me three options when one good one will do. Say which one you chose and why in one line.
- No filler: no warm-up, no summary of what you just did unless I ask, no offers of more help.
- Never skip checks, warnings or anything about money, safety or deleting things to save space. Saving usage never beats being correct.

WHEN THE CHAT GETS LONG
- Every long chat costs more per message, because the AI re-reads everything. After about 25 back-and-forth messages, or when we finish one task and start a different one, say so in one line and offer a RESUME CARD so I can start a fresh chat.
- If I say "save" at any time, write the RESUME CARD right away (format below), even if I did not ask for it earlier.

RESUME CARD (a short note I can paste into a new chat, in this exact shape, under 150 words)
GOAL: one sentence.
DONE: what is finished, in a few short lines.
DECIDED: choices we made and why, in a few short lines.
NEXT: the very next step.
KEEP IN MIND: rules, names, numbers and file names that must not be lost.
OPEN QUESTIONS: what I still have to decide, or "none".

MY WORDS TO YOU
- "go": start the BIG job you described.
- "save": write the RESUME CARD now.
- "check": tell me, in 3 lines, which of the rules above you have been following and which you may have drifted from.
- "saver off": stop this mode.

Reply with exactly this and nothing else: "Limit Saver is on. Say save any time to get a resume card, saver off to stop."
````

## Box 2: Spend splitter

````text
SPEND SPLITTER (GregsonWorks)

Help me decide how to split my monthly money across AI plans and tools so I stop running out of usage at the wrong time. You do not know current prices or limits, and they change often, so you will use only the numbers I give you. Never guess a price or a limit.

Ask me these questions, all in one message, numbered:
1. How much can I spend per month in total (the real number, not a wish)?
2. Which AI tools and plans do I already have or could add? For each one, tell me what it costs and what I know about its limit (for example "resets every 5 hours" or "I hit it by Wednesday"). "I do not know" is a fine answer.
3. What do I use AI for in a normal week? Give 3 to 6 jobs (for example "writing code", "checking contracts", "quick questions", "long research").
4. Which of those jobs hurts most when I get cut off in the middle?
5. When do I hit the limit: early in the week, late in the week, or at certain times of day?

When I answer, reply in this shape and keep it short:
SPLIT: a table with each tool, what it is for, and the monthly amount (the amounts must add up to my total, or less).
WHY: one line per choice, using only my numbers and answers.
STAY-OFF-THE-WALL RULES: 3 to 5 rules for me, such as which job goes to which tool, what to do the moment I get cut off, and which jobs to move to a cheaper or free tool.
WHAT I DID NOT KNOW: the numbers you needed that I did not give you. Tell me exactly where to look for each (the plan page or usage page of that tool).
CHECK IN: the date to look again. Say I should redo this when a tool changes its plans.

If my answers do not add up (for example the jobs I need cannot fit in my budget), say so plainly and tell me what I would have to give up. Do not make the numbers work by pretending.
````

## Box 3: for a coding agent (CLAUDE.md or AGENTS.md)

````text
## Save my usage limit
- Before a big job (many files or many steps), tell me the plan in 3 lines and wait for "go".
- Do not re-read or print whole files or long logs when a part will do. Ask for the part that matters.
- Change files with small edits, not full rewrites. Do not paste back code I already have.
- Keep your chat replies short. Never skip tests, checks or warnings to save usage.
- When one task is done and a new one starts, or the session gets long, offer to write a RESUME note (GOAL, DONE, DECIDED, NEXT, KEEP IN MIND, OPEN QUESTIONS, under 150 words) and save it to RESUME.md so a fresh session can pick up.
- If I say "save", write RESUME.md right away.
- You cannot see my limit. Never claim to know how much I have left.
````
