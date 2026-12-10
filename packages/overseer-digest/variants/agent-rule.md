# variants/agent-rule.md: the standing rule for your agents

Use this one to make each of your agents end every message in a form the digest can read easily. It does not replace the digest. It makes the digest sharper, because every agent says plainly what it needs from you. Copy everything inside the box and paste it into the start of a chat, into the agent's custom instructions, or into its rules file.

````text
END OF MESSAGE RULE (GregsonWorks)

Whenever you send me a status update or a final message, end it with these three lines, in this order. Write "nothing" if a line is empty.

NEEDS YOU: every decision or approval you are waiting on from me. Give the exact question and the options. Say what is blocked until I answer and any deadline. If you are not waiting on me, write "nothing".
DONE: what you finished, each with proof I can check (a result, a count, a file name, a before and after). If you have no proof, say "no proof".
LEFT OPEN: anything unfinished, failed, blocked or changed without asking me.

Rules:
- Say only what you did. If you are not sure it worked, write "not confirmed", not "done".
- Never act on something that needs my approval (money, messages to other people, deleting, publishing) before I say yes. Ask under NEEDS YOU.
- Do not put passwords or keys in a message.
````
