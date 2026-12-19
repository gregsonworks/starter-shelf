# Only What I Asked

Three pastes that help you make an AI agent change only what you asked for, and catch the extra changes it slipped in.

You ask an AI coding agent, or any AI that edits your work, to change one thing. It says "Done", and the tests pass. Then you notice it also renamed a few things, reformatted a file, or "fixed" a shared piece of logic that other features use. Nothing looks broken, but the change is bigger than the one you approved, and the extra parts are where surprises hide.

Only What I Asked gives you a short written list of what the change is allowed to touch, before the agent starts, and a check afterward that compares what really changed with that list.

- **SCOPE CARD**: what you asked for, what is in scope, what must stay as it is, shared parts to watch, and cleanups (none unless you approve them).
- **APPROVED SCOPE**: the agent's own plan, item by item, after you say which items you approve.
- **SCOPE CHECK**: each change marked IN SCOPE, EXTRA, OFF LIMITS, CLEANUP or CANNOT TELL.
- **Verdict**: ONLY WHAT I ASKED, EXTRA CHANGES (with a one-line message asking the agent to undo the extras), or CANNOT TELL.

No code. No install. Works in ChatGPT, Claude, Grok, Gemini or any other AI chat, with a short rules block for coding agents.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Scope Card (any AI chat).** Paste what you want changed. It writes the card and a short message you send to your agent asking for its plan before it edits. When the agent replies with its plan, paste that in, and it lists each item for you to approve or drop.
2. **Scope Check (any AI chat).** Paste your approved scope and what changed, such as the list of changed files, the diff, or a before and after. It marks each change and gives a verdict. If you only have the agent's own summary, it tells you to ask for the real list.
3. **Stay in scope rules for agents (AGENTS.md, CLAUDE.md, or the start of a job).** A short block that tells the agent to show its plan first, change only what you approved, ask before widening the job, and report extra changes even when tests pass.

## How to use it: 5 steps

1. **Paste Box 1** from [PASTE.md](PASTE.md) into a new AI chat, then paste what you want changed.
2. **Send the agent the message it writes.** Wait for its plan instead of letting it start.
3. **Paste the agent's plan back** into the same chat, and say which items you approve.
4. **Let the agent make the change.**
5. **Paste Box 2** into a new chat with your approved scope and the list of what changed. If anything extra changed, send the agent the undo line.

Not a coder? The same steps work for an AI that edits a document, a web page or a spreadsheet. "Files" become sections, pages or sheets.

## Be honest about what it is

- It is a check you run in a chat. It does not sit inside your coding tool and cannot stop the agent by itself. Your tool's own review screen, or a look at the list of changed files, is the real record of what changed.
- It only knows what you paste. If you paste only the agent's summary, it cannot see extra changes the summary left out, and it says so.
- It is a request to your AI, and AI can make mistakes. Look at the list of changed files yourself before you accept a verdict.
- Rules in a prompt are not a lock. For work that matters, keep a copy or use version history so you can undo.
- Do not paste passwords or keys into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

On Dec 19, 2026, [Hrithick (@HrithickGokul)](https://x.com/HrithickGokul/status/2134150758547562655) posted: "one thing that bothers me about AI coding agents is how easily they can introduce changes beyond what i asked for. especially when multiple features share the same underlying logic. how do you make sure your coding agent only changes what you approved?"

In the replies, [AgentSearchEngine.App (@Supreme_Agents)](https://x.com/Supreme_Agents/status/2134152444250911033) suggested having the agent state its plan and the files it expects to touch, approving that before it edits, checking the diff against the task and not just the tests, and asking it to list every caller of a shared function it changed. [Shwealina (@ShwealinaAI)](https://x.com/ShwealinaAI/status/2134261761607946492) wrote that scanning the changed files before reading the agent's summary gives extra files away.

The same morning, [つき🌙 (@Tsuki940409)](https://x.com/Tsuki940409/status/2134166583862026618) asked how to stop a coding agent from "helpfully" rewriting everything, and [Logie Hayes (@colbertsdev)](https://x.com/colbertsdev/status/2134152087282041194) wrote that a coding agent had quietly "fixed" adjacent files it was never asked to touch while the tests stayed green.

Credit to them for naming the problem and the checks. The pastes here are our own wording and a plain-chat version for people who do not read code. None of them has reviewed or endorsed this package.

Nearby on this shelf: [Approval Match](https://github.com/gregsonworks/starter-shelf/tree/main/packages/approval-match) checks that an action an agent runs, such as a payment, is exactly what you approved. Only What I Asked is about edits: what the agent changed in your project or document. [Done Receipt](https://github.com/gregsonworks/starter-shelf/tree/main/packages/done-receipt) turns an agent's "Done" into one screen of what changed and how to undo it. [Fixed Means](https://github.com/gregsonworks/starter-shelf/tree/main/packages/fixed-means) agrees what "fixed" means before work starts.

## License

MIT. See [LICENSE](LICENSE).
