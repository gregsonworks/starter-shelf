# Pin Card

Three pastes that save the rules, limits and decisions from a long chat on a short card you keep, so you can see what a summary dropped and put it back.

A long chat does not stay whole. When it gets long, the AI app shortens the earlier part into a summary so the chat can go on. Coding agents do the same thing, often called "compaction". A summary keeps the gist. It can quietly drop a rule you gave an hour ago, like "do not send anything without asking me" or "never touch the pricing page". And the AI usually does not tell you it lost it. The work can still look fine while a limit is gone.

Pin Card gives you a copy of the things that must survive, in plain text that lives outside the chat:

- **Limits**: things you said not to do, or to ask you about first.
- **Decisions**: choices you already made.
- **Corrections**: times you told the AI it got something wrong.
- **Still open**: questions waiting for you, and work not finished.

No code. No install. Works in ChatGPT, Claude, Grok, Gemini or any other AI chat, with a short block for coding agents.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Pin Card (save what must survive).** Paste it into a long chat, ideally before it gets summarized or before you start a new chat. It writes a PIN CARD from the conversation: goal, limits, decisions, corrections, still open, next step. It keeps your words for limits and does not invent anything.
2. **Check After a Summary (see what was dropped).** Paste your pin card after a summary, or in a new chat. It marks each item KEPT, CHANGED, DROPPED or CANNOT TELL, checks limits first, and writes back anything that was lost, word for word.
3. **Coding agent block.** A short set of rules for CLAUDE.md or AGENTS.md: keep a PIN.md, update it before a compaction and at the end of a session, read it after, and report each limit as KEPT or MISSING.

## How to use it: 4 steps

1. **Save the card.** When a chat has been going a while, paste Box 1. Copy the card it writes and keep it somewhere you own, like a notes file.
2. **Update it** when you add a rule or change a decision. Say "update the pin card".
3. **Check after a summary.** If the chat shows it was summarized, or you move to a new chat, paste Box 2 and your card.
4. **Put it back.** If anything is marked DROPPED or CHANGED, the AI writes those items back from your card.

For a coding agent, paste Box 3 into its rules file once.

## Be honest about what it is

- It cannot stop an app from summarizing a chat, and it cannot change how an app summarizes.
- It only knows what is in the conversation or what you paste. If part of the chat is missing, the card can miss a rule.
- The check is the AI reading its own conversation. It can be wrong. If a limit matters a lot, like not sending, deleting or spending, also use the app's own settings or permissions where it has them.
- It is a request to your AI, not a tool that connects to your accounts. You copy and paste.
- Do not paste passwords, keys or private customer details into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

On Dec 17, 2026, [David Paluy (@dpaluy)](https://x.com/dpaluy/status/2133591226813186084) posted "Production AI #1: Compact at 40%, not 90%". Near the end it says: before every compact, tell the agent to write decisions, constraints and permission limits to a file, and after it, ask what it remembers about them. Do not judge by whether the output sounds good. When we read it on Dec 17, 2026, in the afternoon (America/Phoenix), it showed 2 likes, 1 bookmark and 178 impressions.

In the replies, [Cwyn (@xCwynW)](https://x.com/xCwynW/status/2133600892754497797) said that writing decisions and permission limits to a file before each compact matters more than the exact threshold, because limits are the easiest thing for a summary to drop and the agent will not say it lost them. David agreed that permission limits are the first thing a summary quietly drops.

Others said the same thing in their own words that day:
- [Kybr (@kybr_dev)](https://x.com/kybr_dev/status/2133595631595950552): compaction drops the instructions the agent was following, so put the checklist somewhere the agent re-reads.
- [Aniket (@Aniket_exe)](https://x.com/Aniket_exe/status/2133615474948866349): a coding agent can compact and silently drop a constraint given an hour earlier.
- [Novlyx](https://x.com/Novlyx/status/2133630439411622086): a rule given in chat ("do not push before I reviewed") can be lost if compaction removes the message that stated it, so move rules like that into settings.
- Earlier, on Dec 14, 2026, [Stumpy Team (@StumpyTeamDev)](https://x.com/StumpyTeamDev/status/2132568930023587888) explained that compaction can skip earlier instructions, and that a rule typed only in the conversation is just more history to summarize.

Credit to them for naming the problem. The pastes here are our own wording and a plain-chat version for people who do not use coding agents. The people named above have not reviewed or endorsed this package.

Nearby on this shelf: [Carry Page](https://github.com/gregsonworks/starter-shelf/tree/main/packages/carry-page) carries your working context to a new chat on purpose. [Limit Saver](https://github.com/gregsonworks/starter-shelf/tree/main/packages/limit-saver) writes a resume card when you hit a usage limit. Pin Card is for the summary that happens inside a chat without you choosing it, and it checks what the summary dropped.

## License

MIT. See [LICENSE](LICENSE).
