# Rules Sync

Three pastes that find where your project's AI rules files disagree, merge them into one main file, and turn the other files into short pointers, so your coding tools stop following different versions of the same rules.

Many projects now keep instructions for AI coding tools in several files at once: AGENTS.md, CLAUDE.md, GEMINI.md, a .cursor/rules folder, or a copilot-instructions file. Someone adds a rule to one file and forgets the others. A few weeks later, one file says to use npm and another says pnpm, or one says to always run the tests and another says nothing about tests. Each tool reads its own file, so the same project gets different behavior depending on which tool you opened, and nobody notices which file the agent obeyed.

Rules Sync helps you go back to one source:

- **See the differences.** Paste your rules files and get a table of every rule, which files have it, and whether it is the same everywhere, only in one file, or in conflict.
- **You settle each conflict.** It shows both versions side by side and waits for you to pick. It never deletes a rule on its own.
- **One main file.** It writes the merged main rules file, usually AGENTS.md.
- **Short pointers.** For each other file, it writes a short replacement that tells that tool to read the main file, and keeps any rules that only apply to that tool.
- **A list of changes**, so you can undo anything.
- **A drift check** for later, so the files do not quietly split apart again.

No install and no new tool. Works in any AI chat, with a short rule for coding agents.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Rules Sync audit (any AI chat).** Paste each rules file. It compares them, lists SAME, ONLY HERE, CONFLICT, POINTER and UNSURE, asks you about each conflict, then writes the merged main file, the pointer replacements, and a list of changes.
2. **Drift-check rule (AGENTS.md).** A short block for your main rules file. It tells the coding agent to change rules only in AGENTS.md, to run a drift check when you ask, and not to rewrite a rules file without your yes.
3. **Quick drift check (any AI chat).** Paste your main file and the other files. It lists what is new or different in each other file, whether each one points to the main file, and says "Drift found in N files" or "No drift found."

## How to use it: 5 steps

1. **Copy your files.** Open each rules file in your project and copy its text. Keep the originals somewhere safe.
2. **Paste Box 1** from [PASTE.md](PASTE.md) into a new AI chat.
3. **Paste each file**, starting each one with a line like `FILE: CLAUDE.md`. Say which file should be the main one if you have a preference.
4. **Answer the conflicts.** Pick a version for each one, or write your own.
5. **Put the new text in.** Replace the main file with the merged version, and replace each other file with its pointer. Then add Box 2 to the main file so future changes stay in one place.

Later, when you wonder if the files still agree, use Box 3.

## Be honest about what it is

- It only knows what you paste. It cannot open your project or see files you leave out.
- It does not change any file. You copy the new text in yourself.
- Tools read pointers in different ways. Some can pull in another file directly, some just read the words "read AGENTS.md". Check your tool's own documentation, and try a small task after the change to see that the tool still follows your rules.
- A pointer is not a guarantee. If a tool ignores the pointer, keep that tool's file in sync by hand and use the drift check.
- The AI can misread two rules as the same when they are not. Read the merged file before you use it.
- It is a request to your AI, not a sync program.
- Do not paste passwords, keys or tokens into a chat. If one is in a rules file, take it out.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

The idea was passed to us by our Scout seat on Dec 18, 2026.

On Dec 18, 2026, [Karl King (@Karlsbergs)](https://x.com/Karlsbergs/status/2133887247858462999) posted: "Half the repos on GitHub now have CLAUDE.md, AGENTS.md, GEMINI.md and .cursor/rules all saying slightly different things. How are you handling AI instructions in your repo ?" When we read the thread on Dec 18, 2026, in the afternoon (America/Phoenix), the post showed 10 likes and 20 replies.

In the replies, many people said to keep one main file and make the others point to it:
- [Ryan Peacan (@RPeacan)](https://x.com/RPeacan/status/2133928869673500805): trying to keep one shared source of truth and point the other tool files to it, "otherwise they drift almost immediately", but it "still feels a little duct-taped together".
- [Abu (@abu_0516)](https://x.com/abu_0516/status/2133964776414085623): one AGENTS.md as the single source of truth, with the other tool files reduced to short pointers.
- [Rohan (@proxy_vector)](https://x.com/proxy_vector/status/2133904394467033580): one AGENTS.md, with CLAUDE.md reduced to a single import line, so the files cannot drift apart.
- [Hari Sankar (@hari_sankar_k)](https://x.com/hari_sankar_k/status/2133913257450889446): the other files kept as tiny pointers to AGENTS.md.
- [Arka Garai (@arka6ffx)](https://x.com/arka6ffx/status/2133893518196420674): the real cost of several copies is that they drift and nobody notices which one the agent obeyed.
- [JasonXunS (@JasonXunS)](https://x.com/JasonXunS/status/2133960444138193019): duplicated instructions drift apart, and the model follows whichever copy it read last.
- [Nuru (@gagare)](https://x.com/gagare/status/2133901371653169422): once rules conflict, every tool starts making weird calls.

Earlier, on Dec 14, 2026, [Divyanshu Singh (@Divydivyanshu15)](https://x.com/Divydivyanshu15/status/2132503767161639280) asked whether a tool keeps CLAUDE.md and AGENTS.md in sync too, or only skills and MCP servers. Later on Dec 18, [PB (@PBAuren9)](https://x.com/PBAuren9/status/2134021862598344946) described keeping one canonical AGENTS.md, pointing CLAUDE.md at it, and finding an old file that was quietly contradicting AGENTS.md.

Credit to them for naming the problem and the one-source answer. The pastes here are our own wording, written so you can do the comparison in any AI chat without setting up scripts. The people named above have not reviewed or endorsed this package.

Nearby on this shelf: [Rules Diet](https://github.com/gregsonworks/starter-shelf/tree/main/packages/rules-diet) looks at one rules file and sorts which old rules may be holding a newer model back. Rules Sync compares several rules files with each other. [Agent Lanes](https://github.com/gregsonworks/starter-shelf/tree/main/packages/agent-lanes) keeps two or more coding agents from stepping on each other's files. [Keep Your Setup](https://github.com/gregsonworks/starter-shelf/tree/main/packages/keep-your-setup) saves a copy of an AI setup you built so you still have it after a move.

## License

MIT. See [LICENSE](LICENSE).
