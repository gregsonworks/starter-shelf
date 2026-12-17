# Pin Card: copy-paste boxes

Copy everything inside one box. Paste it into any AI chat (ChatGPT, Claude, Grok, Gemini or another), or into your coding agent's rules file for Box 3.

## Box 1: Pin Card (save what must survive)

````text
PIN CARD (GregsonWorks)

Long chats get summarized by the AI, and long sessions get shortened when they run out of room. A summary keeps the gist and can quietly drop a rule, a limit or a decision from earlier. I want a short card of the things that must survive, saved outside the chat, so I can check them and bring them back.

Rules:
1. Use only what is in this conversation or what I paste. Do not invent rules, limits or decisions.
2. Keep my words for every rule and limit. Do not soften them ("do not push" stays "do not push", not "be careful with pushing").
3. If I said something and later changed it, keep only the latest version and note "changed from: ...".
4. If I am not sure about something, or it is unclear, mark it UNSURE.
5. Do not ask me for passwords, keys or private customer details. If any appear, write [REMOVED] in their place.

Write the card in one code block, in this shape:

PIN CARD (saved [time if you know it, otherwise "now"])
GOAL: what we are working on, in one or two lines.
LIMITS (never drop these):
- things I said not to do, or to ask me about first (for example: do not send, delete, spend, push or publish without asking; do not touch certain files or people)
DECISIONS:
- each choice we made, with a few words on why if I gave a reason
CORRECTIONS:
- each time I corrected you, in my words
STILL OPEN:
- questions waiting for me, and work not finished
NEXT STEP: the next thing to do.

Then under the card:
- SAVE AS: suggest a file name (PIN.md for a project, or "pin card" in my notes).
- CHECK: one line telling me to keep this card and paste it back after any summary, or at the start of a new chat.

When this is pasted, reply only: "Pin Card ready. I will write the card from this chat. If part of the chat is missing, paste it or tell me the rules that matter most."
Then write the card.
````

## Box 2: Check After a Summary (see what was dropped)

````text
CHECK AFTER A SUMMARY (GregsonWorks)

My chat was summarized, shortened, or I moved to a new chat. I want to know if anything on my pin card was lost.

I will paste my PIN CARD. If I have the summary, I will paste that too.

Rules:
1. For each item on the card, mark it:
   KEPT: it is still in this conversation (or in the summary), with the same meaning.
   CHANGED: it is here, but weaker, different or partly missing. Quote what is here now.
   DROPPED: it is not here any more.
   CANNOT TELL: you cannot see enough to say. Say what you would need.
2. Check LIMITS first, then CORRECTIONS, then DECISIONS, then STILL OPEN.
3. Do not say everything is fine just because the work looks right. Judge each item on its own.
4. If anything is DROPPED or CHANGED, rewrite those items exactly as they are on my card, in one code block headed RESTORED, and say you will follow them from now on.
5. If a limit was dropped and you may have acted against it since the summary, say so plainly and tell me what to check.

Reply only: "Paste your PIN CARD, and the summary if you have it."
````

## Box 3: Coding agent block (CLAUDE.md / AGENTS.md)

````text
PIN CARD RULES (GregsonWorks)

1. Keep a file named PIN.md in the project. It holds: GOAL, LIMITS (things I said not to do, or to ask me before doing), DECISIONS, CORRECTIONS, STILL OPEN, NEXT STEP.
2. Update PIN.md whenever I give a limit, make a decision, or correct you. Keep my words for limits.
3. Before the conversation is compacted or summarized, and before you finish a session, update PIN.md first.
4. After a compaction, a summary, or at the start of a new session, read PIN.md before doing anything else. Then list each LIMIT and say KEPT or MISSING from the conversation. If one is missing, follow PIN.md, not the summary.
5. If something in PIN.md conflicts with what I say now, ask me which one is right. Do not guess.
6. Never write passwords, keys or private customer details into PIN.md.
````
