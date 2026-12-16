# Agent Lanes

A short block you paste into the file your coding agents read, so two or more agents working on the same project stop stepping on each other.

You start Claude Code on one feature and Codex on another, in the same project. Later one agent's change is gone, a file has both edits mixed together, or the merge ends with duplicate lines in package-lock.json and two database migrations that clash. Separate folders (git worktrees) help with the files, but they do not stop two agents from both editing the lockfile, both adding a migration, or both trying to use the same port or the same local database.

Agent Lanes gives each agent its own lane, and gives the shared things one owner:

- **One folder per agent.** Each agent works in its own git worktree, on its own branch.
- **A claims list.** Before an agent edits a file, it writes down which files it is about to touch in one shared list, LANES.md. If another agent already claimed a file, it does not edit that file. It picks other work or asks you.
- **One owner for shared files.** Lockfiles (package-lock.json, yarn.lock, pnpm-lock.yaml and similar), database migrations, and other files every part of the project depends on are changed by one named owner, usually you, at merge time. Other agents write down what they need changed instead of changing it.
- **Shared machine things.** Ports, local databases and anything outside the project folder are not separated by worktrees. The agent checks the claims list before it starts a server or runs a migration.
- **One lane merged at a time.** After each merge, the owner updates the lockfile once and checks the migrations.

No install and no new tool. You copy one block into AGENTS.md (or CLAUDE.md), and there is a short paste for planning the split before you start.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Agent Lanes rules (AGENTS.md or CLAUDE.md).** The block every agent reads when it starts. It sets the lane, the claims list, the one-owner rule for shared files, and how to finish and hand back.
2. **Lane planner (any AI chat).** Paste it, then list your agents and the jobs. It splits the jobs into lanes that do not share files where it can, names the shared files that need one owner, and writes the starting LANES.md for you.

## How to use it: 4 steps

1. **Copy** Box 1 from [PASTE.md](PASTE.md) into the AGENTS.md in your project. If you use Claude Code and your project has a CLAUDE.md, put the same block there too, or make CLAUDE.md point to AGENTS.md, so every agent reads the same rules.
2. **Make one folder per agent** from the main project folder:
   `git worktree add ../my-project-agent-a -b lane/agent-a`
   `git worktree add ../my-project-agent-b -b lane/agent-b`
   Start each agent inside its own folder.
3. **Optional: plan first.** Paste Box 2 into any AI chat and list the jobs, so each agent starts with a lane that does not overlap.
4. **Merge one lane at a time.** When a lane is done, merge it, then let the owner update the lockfile and check the migrations before the next merge.

## Be honest about what it is

- It is a rule your agents are asked to follow, not a lock. An agent can still skip it. If one does, point it back to the Agent Lanes section.
- Git worktrees keep file edits apart. They do not separate ports, databases, or files outside the project, such as keys in your home folder. If agents run untrusted code, give each one its own container or machine.
- The claims list only works if every agent can see the same file. The block tells agents to keep LANES.md in the main project folder, which all worktrees share through git, and not to commit it.
- This does not merge your work for you. You still review and merge each lane.
- Not tested with coding agents on a real project. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

Several people on X asked how to run more than one coding agent on the same project without them fighting:

- Shakhzod Karimov (@shakhzod1001), Dec 14, 2026: ["How do you stop them from fighting over the same codebase?"](https://x.com/shakhzod1001/status/2132631976498872443)
- Cyborg (@0XCyborgX0), Dec 11, 2026: ["how you keep them from fighting over the same files?"](https://x.com/0XCyborgX0/status/2131292922419052848)
- Shipwithxec (@xectech34), Dec 15, 2026, who tried worktrees and [still had to resolve duplicate entries in package-lock.json and database migration files by hand](https://x.com/xectech34/status/2132824113358213381)
- Niv Asayag (@niv_ai), Dec 9, 2026: ["if you run two coding agents on the same repo at once, how do you keep them from stepping on each other?"](https://x.com/niv_ai/status/2130689994939404681)

In a reply to the first question, [@macldev](https://x.com/macldev/status/2133234593373339669) said what worked was giving the agents separate lanes instead of the same files. [@obaid_hour](https://x.com/obaid_hour/status/2133201086009790663) pointed out that worktrees keep edits apart but not ports, local databases or files in your home folder. Credit to them for naming the problem and these limits. The rules here are our own wording.

The people named above have not reviewed or endorsed this package.

Nearby on this shelf: [Handoff Envelope](https://github.com/gregsonworks/starter-shelf/tree/main/packages/handoff-envelope) passes a job from one AI to the next. Agent Lanes is for agents working at the same time.

## License

MIT. See [LICENSE](LICENSE).
