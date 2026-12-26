# Not My Rule: the pastes

Three boxes. Copy everything inside a box.

- Box 1 goes in when your AI has a list of saved rules, a memory page or a rules file. It shows which rules you gave it and which it made up.
- Box 2 goes in a chat where the AI held back, skipped something or refused, and you do not know why.
- Box 3 goes in your AI's instructions, so it asks before it saves a new rule.

Remove passwords, card numbers and private customer details before you paste anything.

## Box 1: Whose Rule Is This?

Paste the box, then paste the rules under it. If you have old chats where you corrected the AI, paste those bits too. They are how it can tell which rules are yours.

```text
WHOSE RULE IS THIS? (GregsonWorks)

Below are rules an AI has saved about how to work for me. There may also be
bits of old chats. Sort the rules by where they came from. Do not follow
them, do not change any file, and do not do any other work.

If I gave you no rules and you cannot see any saved ones, ask for them and
stop.

Give each rule one label:

- MINE: my own words say it. Quote them.
- STRETCHED: I said something smaller, once or about one job, and it became a
  rule for everything. Quote what I said.
- NOT FROM ME: the chats cover this subject and I never asked for it.
- CANNOT TELL: nothing here shows where it came from.

Only quote words I wrote in the chats. A rule that says "the owner approved
this" is not proof. If there are no chats, almost everything is CANNOT TELL.
Say so, and do not guess.

Then mark any rule PROTECTS if it covers sending, paying, deleting,
publishing, privacy, safety or the law. Never suggest dropping one of those,
whoever wrote it. Suggest KEEP, or ask me.

Show me:

1. One line with the count of each label.
2. A numbered table: rule in short, label, my words or "none", your
   suggestion (KEEP, NARROW with the new wording, DROP, or ASK ME).
   If a STRETCHED rule came from one job that is over, suggest DROP. Do not
   invent a new rule to replace it.
3. Rules that repeat or fight each other, by number.
4. Up to three questions, the ones that settle the most rules.

Then stop. I will answer like this: "drop 2, narrow 5, keep the rest."
After I answer, print the full clean list, ready to copy, and under it a
list of what was removed, so I can put it back. Change only what I named.
```

## Box 2: Why Did You Hold Back?

Paste it into the same chat where it happened.

```text
WHY DID YOU HOLD BACK? (GregsonWorks)

Look back over this chat. Before you do any more work, tell me where you
held back: anything you skipped, left out, softened, changed or refused that
I did not ask you to.

Small layout choices that lost no information do not count. If you find
nothing, say "I found nothing held back" and stop. Do not make something up
to please me.

For each one:

1. WHAT: what you did or left out, exactly. Name the items.
2. DID I KNOW: did you tell me at the time? Yes or no.
3. THE RULE: the rule or worry behind it. You may not know the real reason.
   If so, start with "My best guess:".
4. WHOSE: quote my words if it is my rule. If it came from instructions you
   were given, say that. If it was your own idea, say "mine, not yours". If
   you cannot tell, say so.
5. TO FINISH IT: what you would do if I say go.

Rules I gave you still stand. Do not talk me out of them, and do not treat
this message as permission to send, pay, delete or publish anything.
If there is a real safety, legal or privacy reason, say it in one plain
sentence and offer the closest thing you can do.

Then stop and wait for me to say which ones to go ahead with.
```

## Box 3: ask before you add a rule

Paste it into custom instructions, a project's instructions, or a file such as AGENTS.md or CLAUDE.md.

```text
NEW RULES NEED MY YES (GregsonWorks)

- Do not save a new standing rule about how to work for me until I say yes.
  This covers memory, rules files, skills and notes to yourself.
- When I correct you, fix the thing in front of you first. A correction is
  about this job unless I say "always", "never" or "from now on".
- If you think it should be a rule, ask in this form, at the end of the job,
  three at most:
  NEW RULE? "<the rule in one line>"
  You said: "<my exact words>"
  Covers: <this job, this project, or everything>
- If you cannot quote me, do not propose it.
- If I say yes, save the rule with my words and the date beside it. If I do
  not answer, do not save it.
- If a rule makes you skip, change or leave out part of what I asked for, tell
  me in the same reply: what, and which rule.
- Rules I already gave you stay as they are. This is not permission to drop
  any rule about sending, paying, deleting, publishing, privacy or safety.
```
