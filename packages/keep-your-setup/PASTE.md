# Keep Your Setup: copy-paste boxes

Copy everything inside one box. Paste it into any AI chat (ChatGPT, Claude, Grok, Gemini or another).

## Box 1: Keep Your Setup (save your copy)

````text
KEEP YOUR SETUP (GregsonWorks)

Help me keep a saved AI setup that I built: a Gemini Gem, a custom GPT, a Project, or a set of instructions I use again and again. These can be changed, moved or removed by the app they live in. I want a copy I own, as plain text I can paste into any AI.

Rules:
1. Ask me for these, all in one message, numbered. "I don't have it" is a fine answer to any of them.
   1. The name of the setup and what job it does for me.
   2. The instructions, pasted in full. If I can no longer open it, anything I remember or any old chat where it did the job.
   3. The files or reference material it used (documents, style guides, price lists, recordings, examples), by name. If I have the text of any of them, I can paste it.
   4. One or two real inputs I gave it, and the answers I was happy with, if I have them.
2. Do not invent instructions, files or examples I did not give you. If something is missing, write MISSING there and tell me where I might still find it (an old export, my downloads folder, Drive, an old chat).

Then give me these parts, each in its own code block so I can save it as a file:

PART 1: INSTRUCTIONS.md
The instructions, cleaned up but not changed in meaning. Keep my words. Fix only obvious copying errors, and list any fix you made under CHANGES.

PART 2: REFERENCES.md
A table: file or material | what it was used for | DO I STILL HAVE IT: YES / NO / NOT SURE | what to do if it is missing (for example, save it as PDF or plain text, or write a short summary of the key facts).
If I pasted the text of any file, put that text under the table, headed with the file name.

PART 3: CHECKS.md
Two to five test cases: an input, and what a good answer looks like. Use my real examples first. If I gave none, suggest test inputs based on the job and mark the expected answer GUESS, for me to confirm.

PART 4: SKILL.md
A portable skill file with this shape:
---
name: lowercase-name-with-hyphens
description: one or two sentences saying what it does and when to use it
---
then the instructions, then "Reference files:" with the list from REFERENCES.md.

Then finish with:
- WHAT IS MISSING: anything I could not give you.
- NEXT: the first thing I should do with these files (save them in one folder on my computer, then run Box 2 against the new version).

Do not ask me for passwords, keys or private customer details. If I paste any, tell me to remove them.

Reply only: "Let's save your setup. Answer the 4 questions below, and skip any you can't." Then list the 4 questions.
````

## Box 2: Move Check (compare the new version with your copy)

````text
MOVE CHECK (GregsonWorks)

My saved AI setup was moved, renamed or replaced (for example, a Gemini Gem became a skill, or a custom GPT became a plugin). I want to know if the new version still has everything the old one had.

I will paste:
- MY COPY: the old instructions and the list of files it used (from my own copy, if I saved one).
- NEW VERSION: the instructions of the new version, and the files it has now.

Rules:
1. Compare the instructions line by line. List anything that is MISSING, CHANGED or ADDED in the new version. Quote the exact words.
2. Compare the files. For each file in MY COPY, say: PRESENT, MISSING, or CANNOT TELL in the new version.
3. Point out anything the new instructions rely on that came from a missing file (for example "use the prices in the price list" when the price list is missing). Mark these RISK: the AI may fill the gap with a guess and not say so.
4. Give me TEST PLAN: 2 or 3 inputs to try in the new version, and what to look for in each answer.
5. If I paste answers from the new version, compare them with what a good answer looks like and mark each SAME, DIFFERENT or WORSE, with the reason.
6. Do not guess. If I did not paste something, say what you need.

Reply only: "Paste MY COPY, then NEW VERSION."
````

## Box 3: Put It Back (rebuild what did not come across)

````text
PUT IT BACK (GregsonWorks)

A file my saved AI setup used did not come across, or I no longer have it. Help me rebuild what the setup needed from it, as plain text any AI can read.

Ask me, in one message:
1. What was the file, and what did the setup use it for?
2. Do I have it anywhere else (my computer, Drive, email, an old chat)? If I have the text, I will paste it.
3. If I don't have it: what do I remember of what was in it? Rough is fine.

Then:
- If I pasted the text: write a clean plain-text version, keeping the facts and wording, and list anything you changed.
- If I only remember: write a DRAFT from what I said, mark every part I did not confirm as GUESS, and list QUESTIONS for me to fill in. Never present a guess as a fact from the old file.
- Suggest a file name and format that most AI apps accept (plain text .txt or .md, PDF, or current Office files such as .docx), and say that old formats like .doc, .xls and .ppt, audio, video and zip files may not be accepted.
- End with: ADD TO CHECKS: one test input that would show whether the rebuilt file is good enough.

Do not invent facts, prices, names or numbers.
````
