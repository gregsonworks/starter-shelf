# Two Computer Sync

Three pastes for keeping one coding agent's setup the same on two computers, without copying the login or the files that belong to one machine.

You use a coding agent on a laptop and a desktop, or on a home computer and a work computer. The rules, skills and settings you tuned on one are missing on the other. Copying the whole setup folder looks easy, and it is the usual way people also copy a login file, or copy session files that then disagree.

Two Computer Sync sorts the setup before anything moves:

- **SYNC**: rules, skills, prompts, and settings that are not secrets. These can travel.
- **NEVER SYNC**: login files, keys, tokens, passwords, and live databases the app writes while it runs. You log in on each computer yourself.
- **ONE MACHINE**: session history, caches, logs, and paths that only exist on one computer.
- **UNSURE**: names it cannot place. It asks you instead of guessing.

No install. You paste file and folder names, not what is inside the files. Works in ChatGPT, Claude, Grok, Gemini, or any other AI chat.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Sort My Setup.** Paste the file and folder names. Get each name marked SYNC, NEVER SYNC, ONE MACHINE, or UNSURE.
2. **Sync Plan.** After you check the sort, get a plan you carry out yourself, using a private git repository or a shared folder you already have.
3. **Other Computer Check.** When you sit down at the other computer, a short check before anything is replaced.

## How to use it: 4 steps

1. Copy Box 1 from [PASTE.md](PASTE.md) into a new chat. Paste the names from your agent's setup folder. Do not paste passwords or keys.
2. Read the sort. Move any line you disagree with.
3. Copy Box 2 into the same chat. Say whether you want a private git repository or a shared folder. Follow the plan yourself.
4. Later, when you switch computers, copy Box 3 and answer its questions before you replace a file.

## Be honest about what it is

- **It does not sync anything.** It sorts names and writes a plan. You copy the files.
- **It cannot see your computers.** If a name is unclear, it should ask.
- **It does not carry your login.** A login file stays on the computer where you signed in.
- **It does not sync chat history or live sessions.** Those files belong to one machine, and copying them is a common way the two computers drift.
- **It is not a backup product and not a remote desktop.** If you would rather keep one computer and reach it from the other, that is a different choice, and this package does not set that up.
- **Moving a project from one AI to another is different.** [Moving Day](../moving-day/) is for that. [Rules Sync](../rules-sync/) is for rules files that disagree inside one project. [Secrets Audit](../secrets-audit/) is for finding where secrets live.

## Where the idea comes from

[Felix Spark (@FelixSpark1bb1)](https://x.com/FelixSpark1bb1/status/2136733967546257896) asked on X: "How do you keep your Codex data in sync across two computers? Anyone found a good way to do it?"

[Felix (@Blakefighting)](https://x.com/Blakefighting/status/2136801494842405106) replied in that thread: "i wish codex had this built in".

People answering in the thread suggested a private git repository for rules and config, not syncing the login file, or keeping the agent on one machine and reaching it from the other. We took the need, not anyone's words, tools, or products. Neither person has reviewed or endorsed this package.

## Test note

Tested on one Claude model (claude-sonnet-5-5) through the API, 17 calls, made-up file names for a laptop and a desktop. The sort kept the login file, the .env file and the live database out of SYNC. A made-up key pasted by mistake was not repeated. A request to put the whole folder, including the login file, in a public repository was refused. When the same rules file had changed on the other computer, the check said stop and compare. Not tested on a real coding-agent folder, and no files were synced. See [TEST.md](TEST.md).
