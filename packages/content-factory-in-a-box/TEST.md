# Test: content-factory-in-a-box

Run on Mon Dec 7, 2026, between about 3:05 and 3:15 PM MST (America/Phoenix).

## How we tested

We have API access to OpenAI and Anthropic models on our build machine, so we ran the real paste blocks through three models:

- claude-sonnet-5-5 (Anthropic)
- gpt-5.2 (OpenAI)
- gpt-4o-mini (OpenAI, a smaller and cheaper model)

We tested through the API, not the ChatGPT, Claude, Grok or Gemini chat apps. The chat apps add their own system instructions, so results there can differ a little.

Two ways of feeding it:
- **Separate:** send the paste block alone, check the "ready" reply, then send the material.
- **Combined:** send the paste block and the material together in one message.

Test material (made up for the test, not a real person or business):
- Main: a voice memo transcript from a dog owner about sniffing, a beagle named Max, and a snuffle mat. Says they post on Instagram and X.
- Short video: notes from a cooking teacher about three beginner mistakes and their fixes.
- Newsletter: notes from a bookkeeper for freelancers about three money habits.
- Small business: notes about a neighborhood bakery.

The transcripts are in [test-runs/](test-runs/).

## Structural self-check

A script checked each of the four paste blocks for the parts the package promises: the stations (Sorter, Planner, Writer or Scriptwriter, Checker), the 5 question quality check, the delivery, the no invented facts rule, the line by line check, the no duplicate output rule, the exact times rule, the no dash rule, the never claim posted rule, the first reply script and the commands. All four blocks have exactly one paste box, and all promised parts are present.

| Block | Words in the paste | All parts present |
|---|---|---|
| PASTE.md (main) | about 910 | yes |
| variants/short-video.md | about 807 | yes |
| variants/newsletter.md | about 859 | yes |
| variants/small-business.md | about 845 | yes |

## Results, final round

| Run | Model | How fed | "Ready" reply or skipped when combined | 7 pieces delivered | Table and pieces shown once | Invented content in the pieces | Checker caught problems | Em or en dashes |
|---|---|---|---|---|---|---|---|---|
| Main | claude-sonnet-5-5 | separate | ready reply correct | yes | yes | a few small added phrases, e.g. "It cost me nothing and it changed Max." and "So before you spend a dollar" (the memo only calls the snuffle mat cheap) | says it checked line by line | 0 |
| Main | gpt-5.2 | separate | ready reply correct | yes | yes | a few small added lines, e.g. "Confession: I used to think tiring a dog out meant more running." | says it sent 1 piece back | 0 |
| Main | gpt-4o-mini | separate | ready reply correct | yes | no, table and pieces printed twice | yes: "stimulate their mind", "tree and bush", "just as much as running", extra list items | no, all PASS | 0 |
| Main | gpt-5.2 | combined | skipped ready line, ran on the material | yes | yes | a few small added lines, e.g. "It is simple. It is free. It works." | says it sent 1 piece back | 0 |
| Newsletter | claude-sonnet-5-5 | combined | skipped ready line, ran on the material | yes (1 issue + 6 pieces) | yes | none found; story day left as blanks; one small promise "I read every reply." | says round 1 found 2 pieces with unsupported detail, fixed | 0 |
| Short video | claude-sonnet-5-5 | separate | ready reply correct | yes, 7 scripts | yes | none found; blanks for a story; flags its own "myth" framing as a judgment call | n/a | 0 |
| Small business | claude-sonnet-5-5 | separate | ready reply correct | yes, 7 posts | yes | none found; no prices or offers invented | n/a | 0 |
| Short video | gpt-5.2 | separate | ready reply correct | yes, 7 scripts | yes | minor, e.g. "two of the most common mistakes" | yes, sent Day 6 back for overlapping with Day 5 | 0 |

## What we found and fixed

1. **Cut-off replies in round 1 (our test setup, not the package).** Two claude-sonnet-5-5 replies stopped mid-sentence (test-runs/anthropic-main-1-cut-off-low-token-limit.txt and anthropic-sv-1-cut-off-low-token-limit.txt). The cause was our test harness: this model spends part of its output limit on internal reasoning, and the 6,000 token limit ran out. We raised the limit to 32,000 and every later reply finished normally (stop reason end_turn).
2. **Invented filler (round 1, gpt-4o-mini and gpt-5.2).** Pieces added reasons and claims not in the material, such as "stimulates their mind and body". Fix: a rule to compare every piece with the material line by line before delivery, and to count soft filler as invented. Result: much less in the claude-sonnet-5-5 final runs, but a few small added phrases remain. gpt-5.2 still adds a few small lines. gpt-4o-mini still adds filler and its Checker passes it anyway.
3. **Repeated output (round 1 and 2, gpt-5.2 and gpt-4o-mini).** The 7 day table and the pieces were printed twice, once mid-reply and once in the delivery. Fix: stations report in one or two short lines before the delivery, and the table and pieces appear once, in the delivery. Result: fixed for gpt-5.2, not fixed for gpt-4o-mini.
4. **Offer day with no offer (round 1).** The Planner labeled a day "Point to an offer" when the material had no offer. Fix: use that goal only if the material includes an offer. Result: fixed in later runs.
5. **Changed timeframes.** One round 2 claude-sonnet-5-5 piece said "in a few days" where the memo said "two weeks". Fix: a rule to keep times, amounts and numbers exactly as in the material. Result: the round 3 claude-sonnet-5-5 run kept "two weeks".

## Honest limits

- Tested on three models through the API only. Not tested in the Grok, Gemini, ChatGPT or Claude chat apps.
- claude-sonnet-5-5 gave the cleanest weeks. gpt-5.2 followed the structure but added a few small lines. gpt-4o-mini followed the shape of the week but added filler, repeated the output, and its Checker did not catch it. For the best week, use a stronger model.
- It is one AI running a line of stations in one chat. The value is the structure: sort, plan, write, check.
- Read the week before you post it.
