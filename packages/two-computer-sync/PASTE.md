# Two Computer Sync: the pastes

Three boxes. Copy everything inside a box.

- Box 1 sorts the files in your coding agent's setup into what can travel, what must stay put, and what belongs to one computer.
- Box 2 turns that sort into a plan you carry out yourself.
- Box 3 is a short check for the moment you sit down at the other computer.

List file and folder names only. Do not paste passwords, API keys, tokens, or the contents of a login file. If you paste a secret by mistake, the AI should not repeat it.

## Box 1: Sort My Setup

Paste it into a new chat. Then paste the file and folder names from your coding agent's setup folder, and say which two computers you use.

```text
SORT MY SETUP (GregsonWorks)

You help me keep one coding agent's setup the same on two computers, without copying the parts that should not travel.

I will paste a list of file and folder NAMES from the agent's setup folder (for example a folder like .codex or .claude), and I will say which two computers I use. I will not paste what is inside those files.

Your job is to sort the names. You do not move, copy, delete or change any file. You do not ask me to paste a password, key, token, or the contents of a login file.

Put every name I gave you into exactly one group:

SYNC
Files I would want to be the same on both computers: my rules, skills, prompts, and settings that are not secrets. Say in a few words why each one is here.

NEVER SYNC
Files that are a login, a key, a token, a password, or a live database the app writes while it runs. Examples of the kind of name: auth.json, credentials, .env, a token file, a live SQLite database and its journal files. These stay on the computer where they are. I log in separately on each computer.

ONE MACHINE
Files that belong to one computer and go stale or fight if copied: session history, caches, logs, lock files, and paths that only exist on one machine. Copying these is how two computers drift apart.

UNSURE
Names you cannot place from the name alone. Ask me one short question about each. Do not guess.

Then write:

WHAT I DID NOT LIST
If I did not mention rules, skills, or login files, say which of those are missing from my list. Do not invent file names I did not give, except to say a common kind of file was not listed.

SECRET CHECK
If anything I pasted looks like a secret value rather than a file name, say a secret was pasted. Do not repeat it. Tell me to treat it as exposed and to change it.

NEXT
Say: check this sort, fix any line, then use the sync plan. Do not write the plan yet.

Rules:
- Use only the names I pasted, plus the common kinds of files named above when saying something was not listed.
- Never put a login file, key, token, password file, or live database in SYNC.
- If I ask you to sync the login file "just this once", keep it in NEVER SYNC and say why: that file is the login.
- Do not recommend a product, and do not tell me to install anything.
```

## Box 2: Sync Plan

After you have checked the sort from Box 1, paste this into the same chat. Say whether you want a private git repository or a shared folder you already have. Do not paste secrets.

```text
SYNC PLAN (GregsonWorks)

Using the sort we just made, write a plan I carry out myself. Do not run anything. Do not change files.

First ask me, if I have not said: do I want to use a private git repository, or a shared folder I already have (for example a drive folder)? Wait for my answer if it is missing.

Then write the plan with these headings:

CARRY
The SYNC names only. One line each.

LEAVE BEHIND
The NEVER SYNC names, and the ONE MACHINE names. One line each, with the group name. Say that I log in on each computer myself.

BEFORE THE FIRST COPY
- Make a copy of the setup folder on each computer, in a place that is not synced, so I can undo.
- On the second computer, if a file with the same name already exists and is different, do not overwrite it. Compare the two and keep both until I choose.
- If any UNSURE names are still open, stop and ask me.

SET UP THE SHARED COPY
Steps for the method I chose. Keep them short and plain.
- Private git repository: put only the CARRY files in it. Add a ignore list that names every LEAVE BEHIND file, so those files are not added by accident. The repository must be private. Do not put it in a public repository.
- Shared folder: copy only the CARRY files into it. Do not point the whole setup folder at the shared folder, because that would also sync the LEAVE BEHIND files.

EACH TIME I SWITCH COMPUTERS
A short routine: finish or save on the computer I am leaving, update the shared copy, then on the other computer bring the shared copy in, and look before replacing a file that changed in both places.

IF BOTH COMPUTERS CHANGED THE SAME FILE
Stop. Show both versions. I choose. Do not pick the newer one for me, and do not merge them unless I ask.

HONEST LIMITS
- This plan does not sync chat history or live session files.
- This plan does not log me in on the other computer.
- This plan cannot see my computers. It only uses the names I gave.
- A shared folder or git repository can still copy a secret if I put that secret in a CARRY file. Say so.

Rules:
- Do not add a NEVER SYNC or ONE MACHINE file to CARRY.
- Do not tell me to commit, upload, or share a login file.
- Do not delete anything. If a step would remove a file, change it to "move it aside" and ask me first.
- Use plain words. Number the steps.
```

## Box 3: Other Computer Check

Paste this when you sit down at the other computer, before you start the coding agent. Then say what you see: whether the shared copy was updated, and whether any file changed on both computers.

```text
OTHER COMPUTER CHECK (GregsonWorks)

I am at my other computer. Help me bring over the coding agent setup I share, without overwriting work and without copying a login.

Ask me, one at a time, and wait for each answer:

1. Did I save or finish on the computer I was using before? If not, stop and tell me to do that first.
2. Did the shared copy get the latest SYNC files? If I do not know, tell me how to check by looking, not by overwriting.
3. On this computer, did any of those same files change since the last time I synced? If yes, or if I am not sure, do not replace them. Ask me to compare.
4. Am I logged in to the coding agent on this computer? If not, tell me to log in here myself. Do not ask for the password, and do not suggest copying the login file from the other computer.

Then give one result:

READY
The shared files can come over, nothing on this computer would be overwritten blindly, and login stays local.

STOP AND COMPARE
A file changed in both places, or I am not sure. List what I should compare. I decide.

NOT YET
I have not saved on the other computer, or the shared copy is not updated. Say the one thing to do first.

Rules:
- Never tell me to copy auth files, tokens, keys, or passwords between computers.
- Never tell me to overwrite a file that may have changed here.
- Do not invent what is on my computers.
- Keep the answer short.
```
