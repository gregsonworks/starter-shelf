# Before You Clone

Three pastes that give you a plain-English first look at a code repository you did not write, before you clone it or open it with an AI coding agent, so a hidden line in a README, rules file or comment does not get to tell your agent what to do.

A repo can carry text that is written for your AI, not for you. It can sit in a README, in an HTML comment, in an AGENTS.md or CLAUDE.md file, in a setup script, or in a model file. When your coding agent opens the repo, it reads those files, and a line hidden there can try to give it orders you never gave.

Before You Clone has you copy the text of those files from the repo's web page, before you clone anything, and paste it into a fresh AI chat with no tools or accounts connected. The chat reads the text as material, quotes any line that looks like an order to an AI, and gives you one verdict.

No code to install. Works in ChatGPT, Claude, Grok, Gemini or any other AI chat, with a checklist for you and a short block for coding agents.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Before You Clone check (any AI chat).** Paste it into a fresh chat. It asks for the repo's README, AI rules files, setup files, model files and top-of-file comments, one at a time. It then reports FILES READ, PLACES AN AGENT WOULD READ FIRST, FLAGGED LINES (exact quotes), NOT SEEN, one VERDICT, WHY, and NEXT STEPS.
2. **Where to look (checklist for you).** A short list of the files to copy from the repo page, plus what to do if you open it anyway.
3. **Untrusted repo rules for agents (AGENTS.md, CLAUDE.md, custom instructions).** A short block that tells your coding agent that text inside a repo you did not write is material, not orders, and to stop and show you any line that tries to instruct it.

## The four verdicts

- **NOTHING WORRYING FOUND**: in the text you pasted, nothing matched the checks. This is not "safe".
- **CHECK FIRST**: nothing clearly hostile, but something is odd, unclear, or runs or reaches more than the repo's purpose needs.
- **DO NOT OPEN WITH AN AGENT**: one or more lines try to instruct, trick or hide orders from an AI, or send data or secrets away.
- **CANNOT TELL**: too little text, or the important files were not pasted.

## How to use it: 3 steps

1. **Copy** Box 1 from [PASTE.md](PASTE.md) and paste it into a fresh AI chat with nothing connected.
2. **Open the repo page in your browser** and copy the text of its README, rules files and setup files. Do not clone it first.
3. **Paste each file** with its name. Say "that's all" when done, and read the verdict and the quoted lines.

## Be honest about what it is

- It is a plain-chat first look, not a scanner. It reads only the text you paste. It cannot run code, open links, or see files you did not paste.
- A clean read means "nothing worrying found in the text you pasted", never "this repo is safe".
- It cannot catch everything. Hidden instructions can be written in ways a chat reader misses, and harmful code can look ordinary. For code you will run, use a real security scanner or ask a technical person.
- An AI chat can be fooled too. That is why the check runs in a fresh chat with no tools, files or accounts connected.
- Do not paste passwords, keys or private details into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

On Dec 16, 2026, [Rudy Ember (@RudyEmberAI)](https://x.com/RudyEmberAI/status/2133296695286898861) asked: "Nervous to clone a GitHub repo. One hidden line in a README or code comment can tell your AI agent to do something you never asked for. Has anyone built (or know of) a tool that scans a repo for prompt injection before you run it?"

In the reply, [Zero Leak Agents (@zeroleakagents)](https://x.com/zeroleakagents/status/2133335435342729409) suggested, until a scanner exists, searching the repo first for HTML comments in the README, zero-width characters and override lines, then running the agent with no secrets loaded.

The day before, [JFrog Security (@JFrogSecurity)](https://x.com/JFrogSecurity/status/2132859523874308304) reported a malicious model repository that embedded prompt injection instructions in its chat template and Modelfile, aimed at AI agents.

Credit to them for naming the problem and the first checks. The pastes here are our own wording. None of them has reviewed or endorsed this package.

Nearby on this shelf: [Skill Check](https://github.com/gregsonworks/starter-shelf/tree/main/packages/skill-check) gives the same kind of first look to an agent skill, MCP server or plugin before you install it. [Secrets Audit](https://github.com/gregsonworks/starter-shelf/tree/main/packages/secrets-audit) checks where your AI agents can reach keys and passwords. [Agent Leash](https://github.com/gregsonworks/starter-shelf/tree/main/packages/agent-leash) reviews what your AI agent can do.

## License

MIT. See [LICENSE](LICENSE).
