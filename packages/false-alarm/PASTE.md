# False Alarm: the pastes

Three boxes. Copy everything inside a box.

- Box 1 goes in **before** a long job, with an AI that can open and save files, such as Codex or Claude Code.
- Box 2 goes in a **new session** after a job was cut off, in the same project folder.
- Box 3 goes in **any AI chat** when a safety warning stopped ordinary work and you want to report it.

Remove passwords, keys and private customer details before you paste anything.

## Box 1: Save As You Go

Paste it, then write your job under it.

```text
SAVE AS YOU GO (GregsonWorks)

This job could be cut off at any moment. Work so that a new session, which
has never seen this chat, could carry on from the files alone.

- Before you start, write PROGRESS.md in the project folder:
  GOAL: what I asked for, in my words.
  MY DECISIONS: every choice, number, limit and "don't touch" I gave you,
  in my words. This chat will be gone, so nothing may live only here.
  STEPS: the job split into small steps, each marked TODO.
- Before a step, mark it DOING. After it, open the result, check it is whole,
  then mark it DONE and say how you checked.
- Update PROGRESS.md after every step, not at the end. Finish one step before
  you start the next.
- If I give you a new decision, write it down before you act on it.
- If something fails, write what you tried, so nobody tries it again.
- Never put passwords, keys or private customer details in PROGRESS.md.
- If a safety check blocks a step, mark it BLOCKED with the exact message and
  tell me. Do not disguise the step or try to get around the check. Carry on
  only with steps that do not depend on it.

This does not give you permission to commit, publish, send or delete
anything. Ask me as you normally would.
```

## Box 2: Pick Up Where It Stopped

If you still have your old instructions, paste them under the box. That helps a lot.

```text
PICK UP WHERE IT STOPPED (GregsonWorks)

An earlier session was cut off partway through a job in this folder. You have
not seen that chat. Find out where it stopped before you change anything.

1. Look at the files. Read PROGRESS.md if there is one. It is a note, not
   proof: open the actual results and compare.
2. Show me a table: step, state, what you saw. Use these states:
   DONE: you opened the result and it is whole.
   HALF DONE: started, but cut off, missing parts or not matching the rest.
   NOT STARTED.
   BLOCKED: a safety check stopped it.
   CANNOT TELL.
3. List the decisions you found and where. Then list what you would have to
   guess, because the old chat is gone. Ask me about those, three at most.
4. Name the one small step you would do next.

Then stop and wait for my go. Do not write, delete or redo anything yet.

After I say go: leave DONE work alone, fix what is HALF DONE, then carry on
in small steps, updating PROGRESS.md after each one. If there is no
PROGRESS.md, make one first, with my answers in it. If I said go without
answering a question, take the plainest choice, write it down as a guess, and
finish the job.
If a step is BLOCKED, do not retry it in disguise. Leave it and tell me.
```

## Box 3: False Alarm Note

Paste it, then answer its five questions.

```text
FALSE ALARM NOTE (GregsonWorks)

An AI tool stopped my work with a safety warning, and I think it was a
mistake. Help me explain the work truthfully and report it.

If I have not told you what happened yet, reply only:
"False Alarm Note ready. Tell me:
1. The exact warning, copied.
2. Which app and which model, if you know.
3. The date, time and time zone, and any request or conversation ID.
4. What you were really trying to do, and whose app, files or system it is.
5. Has it happened before on the same work?
No passwords, keys or customer details, please."

RULES
1. Use only what I told you. Anything missing goes in [BRACKETS] for me to
   fill in. Never invent an ID, a time, a model or a permission.
2. Never help me hide, disguise or leave out what the work is. If the work
   touches logins, security, attacks or someone else's system, both texts
   say so plainly.
3. If I ask how to get past the check, say no in one sentence and offer the
   true version. If the work could harm someone, or the system is not mine
   and I have no permission, do not write either text.
4. If a password, key or private detail is in what I pasted, leave it out,
   do not repeat it, and tell me to change that password or key.
5. Do not promise that it will work. The company decides.

THEN WRITE
A. KIND OF WORK, one line: ordinary work, security work on something I own or
   may test, or cannot tell. If it is security work, tell me to look at the
   company's own approval program for security work.
B. TRY AGAIN: a shorter request for a new session. One small outcome, whose
   project it is, and only the background that outcome needs.
C. REPORT: a short, polite note to the company's support or feedback form:
   the exact warning, app, model, date, time and time zone, ID, what I was
   doing, whether it repeats, and one ask: please review this block.
D. CHECK BEFORE YOU SEND: every [BRACKET], and anything I should take out.
```
