# Approval Match

Three pastes that make sure what your AI agent does is exactly what you approved, even after a retry or a change.

Many people add a safety step to their agents: anything risky, like a payment, a refund, a price change or an ad budget, waits for a human to say yes. That feels safe. But an approval is often saved as a simple yes on the job, not as a record of what the yes was for. If the agent tries again and rebuilds the action, or the details change after you approved, the system can see "approved" and run something you never saw. You approved $5,000. It sends $50,000.

Approval Match gives you a written record of exactly what you approved, and a check that compares it with what is about to run or what already ran.

- **APPROVAL CARD**: the real details of the request, not just the summary. What will happen, who or what it affects, the exact amount, where it goes, and what the request did not show.
- **APPROVAL RECORD**: what you approved, copied exactly, with when, for how long, and one use.
- **BEFORE IT RUNS**: each approved detail compared with the action now, marked MATCH, CHANGED, NOT SHOWN BEFORE, ADDED or CANNOT TELL.
- **Verdict**: MATCHES, CHANGED, ASK AGAIN (with a one-line question about only what changed), or CANNOT TELL.

No code. No install. Works in ChatGPT, Claude, Grok, Gemini or any other AI chat, with a short rules block for agents.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Approval Card (any AI chat).** Paste the approval request exactly as you see it. It writes the card, points out the details the request left out, and asks whether you approve exactly this. If you say yes, it writes the APPROVAL RECORD.
2. **Before It Runs (any AI chat).** Paste your record and the action as it is about to run or as it ran, such as a preview, a log line, a receipt or the agent's message. It compares them and gives a verdict.
3. **Approval rules for agents (AGENTS.md, CLAUDE.md, or the start of a job).** A short block that tells the agent to show real details, treat your yes as covering only what you saw, check again before every run and retry, and treat no answer as no.

## How to use it: 4 steps

1. **Paste Box 1** from [PASTE.md](PASTE.md) into a new AI chat.
2. **Paste the approval request** when an agent or tool asks for your yes, including any details below the summary. Read the card, then answer yes, no, or change.
3. **Keep the APPROVAL RECORD** somewhere you can find it, such as a note or a file.
4. **Before or after the action, paste Box 2** with the record and what ran. If anything changed, it gives you the one-line question to ask again.

## Be honest about what it is

- It is a check you run in a chat. It does not sit between your agent and your payment, store or ad accounts, and it cannot stop anything by itself. The check that truly protects you is one outside the agent, in the tool, provider or code that carries out the action.
- It only knows what you paste. If the approval screen hid a detail, or the log does not show one, it marks that detail CANNOT TELL or NOT SHOWN BEFORE. It does not guess.
- It is a request to your AI, and AI can make mistakes. Check the amounts and names yourself before you act on a verdict.
- It is not a log for your accountant or auditor. If you need a record that others rely on, keep one in the system that runs the action.
- Do not paste passwords, keys, full card numbers or bank logins into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

On Dec 16, 2026, [Chilarai Mushahary (@chilly5476)](https://x.com/chilly5476/status/2133174658124169380) published an article called "Loopjacking: when your AI agent runs something you never approved". It describes a finance manager who approves a $5,000 supplier payment, after which a slow payment service makes the workflow try again, the agent rebuilds the payment as $50,000, and the system lets it through because the job was approved. The article says the approval "just wasn't connected to the payment that actually went out", and names two ways it breaks: the approval screen shows a summary instead of the real action, or the action changes after you approve.

Its fixes include showing the real details rather than a summary, recording what was approved and not just that it was approved, checking again right before the action runs, asking again only about what changed so people do not start clicking yes without reading, letting approvals time out with no as the default, and keeping a record of what was shown, who approved it, what ran, and whether they matched. It also says rules in a prompt are not rules, and real limits have to sit outside the agent. The APPROVAL RECORD, the before-it-runs comparison and the honest limits above come from those points.

Credit to the author for naming the problem and these fixes. The pastes here are our own wording and a plain-chat version for people who do not build their own tools. The article also promotes the author's company; this package is not connected to it. The author has not reviewed or endorsed this package.

Nearby on this shelf: [Agent Leash](https://github.com/gregsonworks/starter-shelf/tree/main/packages/agent-leash) decides what your agent can reach and what must always wait for your yes. Approval Match starts after that, at the yes itself, and checks that what runs is what you approved. [Done Receipt](https://github.com/gregsonworks/starter-shelf/tree/main/packages/done-receipt) turns an agent's "Done" into one screen of what changed and how to undo it.

## License

MIT. See [LICENSE](LICENSE).
