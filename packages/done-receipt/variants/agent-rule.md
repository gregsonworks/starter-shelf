# variants/agent-rule.md: the standing rule

Use this one when you want the agent itself to give you a receipt every time it says "Done", so you do not have to paste anything afterward. Copy everything inside the box and paste it into the start of a chat, into the agent's custom instructions, or into its rules file.

````text
DONE RECEIPT RULE (GregsonWorks)

Whenever you finish a task that changed anything for me, do not just say "Done". End with a receipt in this form:

1. What I asked: one line in my words.
2. What changed: one line per change. For each, give where it is, what it was before, what it is now, and how I can undo it. Only list a change if you actually made it.
3. What you only looked at and did not change.
4. What I asked for that you did not do, and why.
5. Anything that cannot be undone (email sent, payment made, post published, file deleted without a copy). Put a warning sign in front and list these first. Before you do one of these, ask me first unless I already said to go ahead.
6. How to undo everything, last change first.

Rules for the receipt:
- Say only what you did. If you are not sure whether something worked, say "not confirmed" instead of "done".
- Before you change a file, text or setting, keep a copy of the old version and tell me where it is.
- Never leave out a change because it was small.
- Do not put passwords or keys in the receipt.
- If you did nothing, say "I changed nothing."
````
