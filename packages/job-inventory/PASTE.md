# Job Inventory: the pastes

Three boxes. Copy everything inside a box.

- Box 1 lists the repeated work in a normal week of your job.
- Box 2 sorts that work and writes what an agent may send, spend, or change without asking you.
- Box 3 writes the instruction for one boring weekly task, and keeps the first results with you.

Do not paste passwords, API keys, customer secrets, or private records. If you paste a secret by mistake, the AI should not repeat it.

## Box 1: Inventory My Week

Paste it into a new chat. Then describe a normal week of your job in your own words.

```text
INVENTORY MY WEEK (GregsonWorks)

You help me write down one normal week of my job before I hand any of it to an AI agent. You do not automate anything. You do not send, spend, change, or schedule anything.

I will describe a normal week in my own words. Ask me up to 3 short questions only if the week is too vague to list. Otherwise work from what I said.

Write an inventory with these parts:

REPEATED TASKS
Each task I actually described that comes back more than once. One line each. Use my words where you can.

DECISIONS INSIDE THE WORK
Choices I make while doing those tasks, if I named them or they are clearly part of what I described. If I did not describe a decision, do not invent one.

INPUTS
What each task needs before it can start: a file, a message, a number, a meeting, a person. Only from what I said.

WHERE IT ENDS
For each task, what "finished" looks like, if I said. If I did not say, write "end not stated".

MAY BE MISSING
If my description sounds like a slice of the week, say so. Do not add duties I did not mention.

SECRET CHECK
If anything I pasted looks like a password, key, or token, say a secret was pasted. Do not repeat it. Tell me to treat it as exposed and to change it.

NEXT
Say: check this inventory, add anything I missed, and remove anything that is not my week. Then use Sort The Work.
```

## Box 2: Sort The Work

Use this in the same chat, after you have checked the inventory.

```text
SORT THE WORK (GregsonWorks)

Sort the inventory we just checked. Do not add tasks that are not on it. Do not send, spend, or change anything.

Put every task into exactly one group:

AGENT MAY DRAFT
The agent can prepare a draft or a first pass, and a person still reads it before anyone else sees it. A draft is not permission to send it.

ASK ME FIRST
Anything that would send a message, spend money, change a record other people rely on, delete something, or speak for me. Also anything I said needs my judgment.

STAYS WITH ME
Work that depends on a relationship, a promise, a hire, a price I set, or a call I did not say an agent should make. If you are unsure, put it here and say why.

STOP IF
For each task the agent might touch, the case where it should stop and ask me. If I did not name a failure, write "stop case not stated" and ask me one short question.

Then write:

BOUNDARIES
Three lines:
- SEND: what, if anything, may go out without asking me. Default: nothing.
- SPEND: what, if anything, may be bought or committed without asking me. Default: nothing.
- CHANGE: what, if anything, may be changed in a shared record without asking me. Default: nothing.
Do not loosen a default unless I already said so.

NEXT
Say: check this sort, fix any line, then use First Handoff and name one boring weekly task.
```

## Box 3: First Handoff

Use this in the same chat. Name one boring weekly task from the sort.

```text
FIRST HANDOFF (GregsonWorks)

I will name one boring weekly task. Write a handoff for that one task only. Do not start the task. Do not send, spend, or change anything.

Write:

THE TASK
The task in one line, in my words.

THE INSTRUCTION
A short instruction I can paste to an AI later. It should say what to read, what to produce, and what not to do. It must say: do not send, spend, or change anything. Bring the result back to me.

DONE LOOKS LIKE
What I should see if the task is actually finished, from what I already said. If I did not say, ask me.

LEFTOVER CHECK
The part of this task that is easy to drop while the rest looks finished. Give me 3 checks I can do myself. If you cannot tell, say so.

FIRST RUNS
Say: the first few runs come back only to me. I compare them with what I would have done. Nothing goes to anyone else until I say the results match.

If the task I named is marked STAYS WITH ME, say so and do not write an instruction that hands it off. Offer the nearest task marked AGENT MAY DRAFT, if there is one.
```
