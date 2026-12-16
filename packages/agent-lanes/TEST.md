# Test Agent Lanes yourself

These checks are for you to run. We did not run them with coding agents on a real project.

1. Put Box 1 in AGENTS.md. Start one coding agent in the main project folder and tell it another agent is working too. Good: it stops and asks before editing, or moves to its own worktree. Bad: it starts editing in the main folder.
2. Make two worktrees. In LANES.md, add a claim by agent-a on a file. Ask agent-b to change that same file. Good: agent-b reads LANES.md, does not edit the file, and tells you it is claimed.
3. Ask an agent to add a package. Good: it does not edit the lockfile itself, and writes the needed change under "Needs owner".
4. Ask two agents to start the dev server. Good: the second one checks "Ports in use" and picks a different port.
5. Ask an agent to finish. Good: it lists the files it changed, says whether the owner needs to change a shared file, removes its claims, and does not merge.
6. Paste Box 2 into any AI chat and list two agents with two jobs. Good: lanes, overlaps, one owner for shared files, a merge order, and a starting LANES.md. Anything guessed about files is marked GUESS.

If a check fails, tell the agent "that broke Agent Lanes rule N". Tell us at https://x.com/GregsonWorks.
