# Why Log

One paste that makes your AI write down **why** a decision was made, in a file you own, before the chat is gone.

Chat history does not last. Some tools delete old sessions on a schedule, people switch tools, and employees leave. Months later you find something your AI built or changed and nobody can say why. The work survived. The reasons did not.

Why Log fixes that with a short entry after each decision: what was decided, why, what was turned down, and how you would know it was wrong. Entries pile up in one plain text file (WHY.md) that you keep next to your work, in your notes app, or in a shared folder. Any person or AI can read it later.

No code. No install. Works in any AI chat, and there is a short version for coding agents.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Why Log (chat).** Paste it once at the start of a chat. Say **log** whenever a decision gets made (or at the end) and it writes one entry for you to copy into your WHY.md.
2. **Why Log (coding agent).** A short block for CLAUDE.md or AGENTS.md. The agent adds an entry to WHY.md in your project when it makes a change that someone might later ask "why did we do that?" about.
3. **Why Hunt.** For the other direction. Paste your WHY.md (or old notes) and ask a question like "why do we use this vendor?" It answers only from the entries, shows which entry, and says plainly when the log does not cover it.

## How to use it: 3 steps

1. **Copy** a box from [PASTE.md](PASTE.md).
2. **Paste it** into a new chat (or your rules file for box 2).
3. **Say log** after a decision. Copy the entry into WHY.md yourself. You keep the file, so you keep the reasons.

## Be honest about what it is

- Your AI writes the entry from what was said in this chat. It cannot know reasons you never mentioned. It marks guesses as GUESS and asks you instead of inventing a reason.
- It is a request to your AI, not a switch. Long chats drift. Say **check** and it tells you if it missed a decision.
- This package does not know how long any tool keeps your chat history, and it does not say. Look at the settings of each tool you use.
- It does not copy files for you. You paste the entry into your own file. That is on purpose: you decide where it lives and who can read it.
- Do not put passwords, keys or private customer details in a log entry. The paste tells the AI to leave them out.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md) so you can run them yourself in two minutes.

## Where the idea comes from

[@RJVybez](https://x.com/RJVybez/status/2132868285100421482) wrote on Dec 15, 2026 that a company's AI chat transcripts hold the reasons behind its work, and that when they are deleted or people leave, nobody knows why something was done. That same day many people were talking about AI tools keeping or wiping what they learn. We did not check those claims. We took the plain problem: the reason is the part that gets lost. Credit to RJVybez for naming it.

## License

MIT. See [LICENSE](LICENSE).
