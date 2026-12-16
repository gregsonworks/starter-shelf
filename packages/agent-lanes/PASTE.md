# Agent Lanes: copy-paste boxes

Copy everything inside one box.

## Box 1: Agent Lanes rules (paste into AGENTS.md, and into CLAUDE.md if your project has one)

```
## Agent Lanes
More than one coding agent may work on this project at the same time. Follow these rules.

1. Know your lane. Work only in your own git worktree and on your own branch. If you are in the main project folder and another agent may be working, stop and ask me before editing.
2. Claims list. The shared claims list is LANES.md in the main project folder (find it with: git worktree list, the first entry). Do not commit LANES.md.
   - Before you edit any file, read LANES.md.
   - If a file or folder you need is claimed by another agent, do not edit it. Do other work in your lane, or ask me.
   - Otherwise add one line: agent name | branch | files or folders you will touch | what you are doing | time.
   - If your work grows to new files, check and claim them first.
   - When you finish or stop, remove your lines.
3. Shared files have one owner. Do not edit lockfiles (package-lock.json, yarn.lock, pnpm-lock.yaml, bun.lockb, poetry.lock, Cargo.lock, Gemfile.lock and similar), database migration files, or CI and deploy config, unless LANES.md names you as the owner.
   - If your change needs one of these, write it under "Needs owner" in LANES.md: what should change and why. Do not change it yourself.
4. Shared machine things. Worktrees do not separate ports, local databases, or files outside the project.
   - Before starting a dev server, check LANES.md for ports in use, pick a free port, and claim it.
   - Do not run database migrations against a shared local database unless you are the owner. Say what migration you need instead.
   - Do not read, copy or change files outside the project folder.
5. Stay in your lane's scope. Do not reformat, rename or "clean up" files your task does not need.
6. Finish. Before you say done, list the files you changed, say whether any shared file needs the owner, and remove your claims. Do not merge into the main branch yourself.
7. If these rules conflict with something I tell you directly, ask me which one wins.
```

## Box 2: Lane planner (any AI chat, before you start the agents)

```
You are helping me split work between two or more coding agents on the same project, so they do not step on each other.

I will list my agents and the jobs. If you need to know which parts of the project each job touches, ask me, at most 3 short questions.

Then give me:

1. LANES: one lane per agent. For each lane: the agent, the job, the files or folders it should touch, and the branch name (lane/<agent>).
2. OVERLAPS: any files two lanes would both touch. For each, say which lane gets it, or whether it should wait and be done after the others.
3. SHARED FILES, ONE OWNER: lockfiles, database migrations, and config that more than one lane may need changed. Name me as the owner unless I say otherwise, and list what each lane may need changed there.
4. SHARED MACHINE THINGS: ports or local databases the lanes might both use, and a different port for each lane if so.
5. MERGE ORDER: which lane to merge first, and what to check after each merge (lockfile updated once, migrations in order, tests run).
6. STARTING LANES.md: a code block I can save as LANES.md in the main project folder, with a claims table (agent | branch | files or folders | doing | time), a "Needs owner" list, and a "Ports in use" list.

Rules:
- Do not invent files I did not mention. If you are guessing which files a job touches, mark it GUESS.
- Keep it short and plain.

Then give me the commands to make one worktree per lane, in this form:
git worktree add ../<project>-<agent> -b lane/<agent>

Reply only: "List your agents and the jobs you want done."
```
