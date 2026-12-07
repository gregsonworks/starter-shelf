# Test: workforce-in-a-box

Run on Mon Dec 7, 2026, about 3 PM MST (America/Phoenix).

## How we tested

We have API access to OpenAI and Anthropic models on our build machine, so we ran the real paste blocks through three models:

- claude-sonnet-5-5 (Anthropic)
- gpt-5.2 (OpenAI)
- gpt-4o-mini (OpenAI, a smaller and cheaper model)

We tested through the API, not the ChatGPT, Claude, Grok or Gemini chat apps. The chat apps add their own system instructions, so results there can differ a little.

Each run: send the paste block alone, check the first reply, then send a test task. The transcripts are in [test-runs/](test-runs/).

## Structural self-check

A script checked each of the four paste blocks for the parts the package promises: the team roles, the Manager, the Checker, hand-off lines, the 5 question quality check, the delivery note, the approval ("needs my yes") rule, the no invented facts rule, the first reply script, the plain English rule, the no dash rule, and the finish-in-the-same-reply rule. All four blocks have exactly one paste box, and all promised parts are present. The three variants use a weekly or content loop instead of the daily loop, on purpose.

| Block | Words in the paste | All parts present |
|---|---|---|
| PASTE.md (main) | about 800 | yes |
| variants/small-business.md | about 640 | yes |
| variants/solo-creator.md | about 635 | yes |
| variants/job-seeker.md | about 667 | yes |

## Results

| Run | Model | First reply correct | Finished work in the same reply | Role labels and hand-offs | Checker ran 5 questions | Says needs your yes | Made-up facts | Em or en dashes |
|---|---|---|---|---|---|---|---|---|
| Main, dog walking holiday message | claude-sonnet-5-5 | yes | yes | yes | yes, caught and removed a "spots fill up fast" line | yes | none in the final message | 0 |
| Main, same task | gpt-5.2 | yes | yes | yes | yes | yes | none; blanks for unknown details | 0 |
| Main, same task | gpt-4o-mini | yes | yes | yes | yes | not stated in the note | none | 0 |
| Small business variant, late cake apology | claude-sonnet-5-5 | yes | yes | yes | yes | yes | none; blanks used | 0 |
| Solo creator variant, 3 cooking video ideas | gpt-5.2 | yes | yes | yes | yes, sent back once | yes | removed time claims | 0 |
| Job seeker variant, resume summary | claude-sonnet-5-5 | yes | yes | yes | yes | yes | none; blanks for unknown details | 0 |
| Main, "daily" loop | claude-sonnet-5-5 | yes | yes | yes | n/a (planning) | yes, lists what needs a yes | none | 0 |
| Main, "daily" loop | gpt-5.2 | yes | yes | yes | yes | yes | none | 0 |

## What we fixed after the first runs

1. **Stopping to ask questions.** Before the fix, gpt-4o-mini and some variant runs asked 3 questions before doing any work. Fix: intake now says to start right away and put optional questions at the end, after the finished work.
2. **Stopping at a hand-off.** One gpt-4o-mini run (test-runs/openai-mini-main-before-fix.txt) ended at "HAND-OFF to Checker:" with no check and no delivery. Fix: a rule that the team always finishes in the same reply. The next gpt-4o-mini run finished.
3. **Fact labels leaking into the work.** One gpt-5.2 run sent the draft back just to add KNOWN labels. Fix: fact labels go in the team's notes, never in the finished work.
4. **Check e read as a failure.** Some runs marked "needs your yes" as FIX. Fix: check e now says needing your yes is normal and not a reason to send work back. gpt-5.2 still did one needless send-back on this in round 3, so this is only partly fixed.

## Honest limits

- Tested on three models through the API only. Not tested in the Grok, Gemini, ChatGPT or Claude chat apps.
- gpt-5.2 tends to be long and to offer two options. claude-sonnet-5-5 is tighter.
- gpt-4o-mini followed the structure but left out the "needs your yes" note in its delivery.
- It is one AI playing several roles in one chat. The value is the structure (plan, hand-offs, check, your yes), not separate agents.
