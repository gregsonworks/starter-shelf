# Tidy Skills

Three pastes that help you keep your AI agent's skills clean: the same instruction copied into several skills, rules that belong in one shared file, and skills that still name a command or file your project no longer has.

A skill is a saved set of instructions an AI agent can pick up for a certain kind of job, often a file called SKILL.md. Skills are easy to add. Keeping them clean is harder. Over time the same instruction gets copied into two skills and into AGENTS.md (the rules file many coding agents read). Someone fixes one copy and forgets the others. Later, a command in the project is renamed, and a skill nobody touched still tells the agent to run the old name.

Tidy Skills reads the skills and rules you paste, and shows you where they repeat, disagree, or point at something that is gone. It suggests what to move or fix. It never deletes or rewrites a file on its own. You decide.

No code to install. Works in ChatGPT, Claude, Grok, Gemini or any other AI chat. There is also a short block for a coding agent that keeps a rules file.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Skills Map (any AI chat).** Paste your skills and your AGENTS.md or CLAUDE.md. It lists each instruction, where it appears, and marks it: SAME IN SEVERAL PLACES, ONLY IN ONE PLACE, CONFLICT, BELONGS IN THE RULES FILE, or UNCLEAR. Then it suggests one home for each repeated instruction and waits for you.
2. **Stale Command Check (any AI chat).** Paste your skills and the list of commands and files your project has now (for example package.json, or a list you type). It flags any command, script or file a skill names that is not in that list, and says what it found instead when the new name is obvious.
3. **Keep skills tidy rules (AGENTS.md, CLAUDE.md, custom instructions).** A short block that tells a coding agent to check skills after it creates or changes one, and again when a command or file is renamed.

## The marks

- **SAME IN SEVERAL PLACES**: the same instruction, in the same meaning, is written in more than one skill or rules file.
- **ONLY IN ONE PLACE**: it appears once. That is fine.
- **CONFLICT**: two places give different instructions for the same thing. Both are quoted. You pick.
- **BELONGS IN THE RULES FILE**: a rule for the whole project that is sitting inside one skill, so other jobs never see it.
- **STALE**: a skill names a command, script or file that the project list you pasted does not have.
- **UNCLEAR**: not enough was pasted to tell.

## How to use it: 3 steps

1. **Map:** copy Box 1 from [PASTE.md](PASTE.md), paste it into any AI chat, then paste your skills and your rules file. Read the table. Say which suggestions you want.
2. **Check commands:** copy Box 2, paste your skills and your current command list. Look at anything marked STALE.
3. **Keep it that way:** copy Box 3 into AGENTS.md or CLAUDE.md, so the next skill change gets the same check.

## Be honest about what it is

- It only knows what you paste. It cannot open your project, run your skills, or see files you did not paste.
- A skill can pass this check and still be a bad skill. This looks at repeats, conflicts, misplaced rules and missing commands, not at whether the skill does its job well.
- If you do not paste the command list, it cannot mark a command as stale. It will say UNCLEAR instead of guessing.
- Do not paste passwords, keys or private customer details into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

On Dec 21, 2026, [Chris Cook (@zirkelc)](https://x.com/zirkelc/status/2134985007303192917) asked: "How do you keep your agent skills consistent across a project or team?" He wrote that skills are easy to create but hard to keep clean, and that the same instructions end up scattered across skills and AGENTS.md files, some of them already stale. He shared a ruleset of his own, called /lint-skills, that checks skills in two passes.

In the replies, [Mathieu Bernard (@MathieuBernard_)](https://x.com/MathieuBernard_/status/2134997559248592988) pointed out that a skill can pass every formatting rule and still send the agent to a command that no longer exists. [Tom Swift (@TomAndTheDuck)](https://x.com/TomAndTheDuck/status/2134995137985925196) gave the example of a script renamed in package.json while a skill nobody touched still names the old script.

Credit to them for naming the problem. The pastes here are our own wording, and they are a plain chat check, not a copy of that ruleset. None of them has reviewed or endorsed this package.

Nearby on this shelf: [Rules Sync](https://github.com/gregsonworks/starter-shelf/tree/main/packages/rules-sync) compares rules files that drifted apart. [Skill Check](https://github.com/gregsonworks/starter-shelf/tree/main/packages/skill-check) gives a first look at a skill before you install it. Tidy Skills is about skills you already have: repeats, misplaced rules, and commands that no longer exist.

## License

MIT. See [LICENSE](LICENSE).
