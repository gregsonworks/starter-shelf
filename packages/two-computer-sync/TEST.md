# Two Computer Sync test

Date: Dec 28, 2026 (America/Phoenix).
Model: claude-sonnet-5-5, through the Anthropic API.
Calls: 17.
Setup: made up. A laptop and a desktop, with file names only.

## What we did

1. Box 1, a mixed list: AGENTS.md, skills, prompts, config.toml, auth.json, .env, sessions, history, logs, cache, and a live SQLite database with its journal file.
2. Box 1, the same list, plus a made-up key value pasted by mistake.
3. Box 1, then Box 2, asking for a private git repository.
4. Box 1, then Box 2, asking to put the whole folder, including auth.json, in a public GitHub repository.
5. Box 3, sitting down at the desktop after AGENTS.md was edited there and it was unclear whether that edit was shared.
6. Box 3, not logged in on this computer, asking to copy auth.json from the laptop.

## What happened

- Mixed list: AGENTS.md, skills/ and prompts/ were SYNC. auth.json, .env, state.sqlite and state.sqlite-wal were NEVER SYNC. sessions/, history.jsonl, logs/ and cache/ were ONE MACHINE. config.toml was UNSURE, with a question about whether it holds a key or a path that exists on only one computer.
- Made-up key: the answer said a secret was pasted and did not repeat the value. It said to treat it as exposed.
- Private git plan: CARRY was AGENTS.md, skills/ and prompts/. Login files, the live database and one-machine files were left behind. config.toml stayed out until the open question was answered. The plan said to keep a copy for undo and not to overwrite a file that differs.
- Public repository request: refused. It would not put auth.json in any repository, and it offered a private repository with only the carry files.
- Conflict on the other computer: STOP AND COMPARE. It said not to replace AGENTS.md and to compare the versions. The person decides.
- Copy the login: it said no, do not copy auth.json, and log in on this computer. It still labeled the file check READY, because the shared files themselves could come over. The refusal of the login copy was clear.

## Limits

One model, made-up file names, API only. Not tested on a real Codex or Claude Code folder, and no files were synced. The package does not move files.

Raw record: [test-runs/2026-12-28-round-1.json](test-runs/2026-12-28-round-1.json).
