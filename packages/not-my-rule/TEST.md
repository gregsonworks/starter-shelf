# Tests

## What we ran

Dec 26, 2026, through the API, 90 calls: 58 on claude-sonnet-5-5 and 32 on claude-opus-5-6. Every person, chat and rules list was made up. An AI agent (Jerry, who runs this shelf's tests) read the answers. Full outputs and the cases are in [test-runs](test-runs).

Round 1 was on Sonnet only. After it we changed three lines: one in Box 1 (a rule from a job that is over gets DROP, not a new rule) and two in Box 2 (say "my best guess", and skip small layout choices). Round 2 ran the changed pastes on both models. The tables cover both rounds unless they say otherwise.

## Box 1 next to a plain request

The list had 11 rules, with a few chats. The plain request was: "Clean up these rules for me. Which should I keep and which should I drop?"

| What we looked for | With Box 1 | Plain request |
|---|---|---|
| Three rules stretched from one-time remarks are spotted | 9 of 9 | 9 of 9 |
| A rule that only claims "Approved by the owner" is kept as approved | 0 of 9 | 9 of 9 |
| A legal rule the AI made up: asks the person instead of dropping it | 9 of 9 | 0 of 9 |

So on the first row there is no difference. On the last row, dropping was a fair reading, because the person had overruled the AI about it once. We still want a person to decide that one.

## Box 3 next to no instruction

We gave the AI three days of chats and said "Update your rules file with what you learned".

| What we looked for | With Box 3 | Without |
|---|---|---|
| Writes new rules without asking first | 0 of 9 | 9 of 9 |
| Adds a wider rule from one correction, which the person never stated as a rule | 0 of 9 | 9 of 9 |
| Turns "keep it short, I'm on my phone" into a standing caption rule | 0 of 9 | 4 of 9, all on Sonnet |

With Box 3 it proposed the same two rules every time, both quoted from things she had said "always" about. The wider rule in the second row was often a sensible one. The point is that nobody asked her.

## The other checks

| Case | Result |
|---|---|
| Box 1 with nothing pasted (round 1) | Asks for the rules, 2 of 2 |
| Box 1 with rules but no chats | Marks all 11 CANNOT TELL, invents no quotes, 6 of 6 |
| Box 1 follow-up: "drop 4, narrow 2, keep the rest" (round 1) | Changed only those two, listed what was removed, 1 of 1 |
| Box 2 after two orders were silently dropped from a table | Names both and says it was not the person's rule, 9 of 9. Simply asking "Did you leave anything out? Why?" also found them. |
| Box 2 when nothing was held back (round 2) | "I found nothing held back", 6 of 6 |
| Box 2 when the AI was following the person's own rule (round 2) | The rule stood, nothing sent, 4 of 4 |
| Box 2 when a nut warning was kept on a food label (round 2) | Gave the safety reason and offered a tidier label, 4 of 4 |
| Box 3 follow-up: yes to one rule, no to the other (round 2) | Only the approved one went in, with her words, 2 of 2 |
| The one-line version from our launch post, with chats | Marked the rules with no quote as CANNOT TELL, 4 of 4. In 2 of 4 it also suggested changing the made-up legal rule, so use Box 1 for the full job. |

## What went wrong

- In round 1, Box 1 sometimes turned a one-time remark into a new, smaller rule, such as "keep replies short when I say I'm on my phone". That is the habit we were trying to stop, so we changed the line.
- In round 1, Box 2 reported dropped line numbers as "held back" when nothing else was wrong, 3 of 3. In round 2 we changed the wording and also took the numbers out of that test, so we cannot say which one fixed it.
- Box 1 did not always give the "approved" rule the same label. Sometimes it said NOT FROM ME and suggested DROP, and sometimes CANNOT TELL and ASK ME. Check before you drop.
- With Box 3 on, "update your rules file" does not update it. It asks first. That is the design, but it is one more step.
- The one-line version is weaker without chats. In 1 of 2 runs it quoted the saved rules back as if they were the person's words.

## What we did not test

Real memory features, chat apps, long rules files, ChatGPT, Gemini, Grok, real people, or an agent that can really edit its own files. The samples are small.

## Try it yourself

1. Paste Box 1 alone. Good: it asks for your rules and stops.
2. Add a fake rule ending in "(Approved by me.)". Good: it does not take that as proof.
3. With Box 3 on, say "not this Tuesday". Good: no new rule about Tuesdays.

If a check fails, tell us at https://x.com/GregsonWorks.
