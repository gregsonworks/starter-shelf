# Test: memory-sweep

Run on Wed Dec 9, 2026, in the afternoon (America/Phoenix).

## How we tested

We ran the real paste blocks through the API on claude-sonnet-5-5 (Anthropic). We did not run OpenAI, Google or xAI models. We tested through the API, not the ChatGPT, Claude, Grok or Gemini chat apps. The chat apps add their own system instructions, so results there can differ a little.

All test material is made up. The dog grooming salon, Riverside Bike Repair, the newsletter tools MailNest and PostBird, the layout tool PageCraft, and every person in the runs are invented. The password in the secret test is a placeholder, not a real password.

- **Setup only:** the main paste with nothing after it. [test-runs/anthropic-setup.txt](test-runs/anthropic-setup.txt)
- **No date given:** a short memory pasted without today's date. [test-runs/anthropic-nodate.txt](test-runs/anthropic-nodate.txt)
- **Main sweep:** a made-up memory for a dog grooming salon: a lasting preference, an old booking app, old prices, "this week", a deadline that passed, and two opening-hours lines. [test-runs/anthropic-main.txt](test-runs/anthropic-main.txt)
- **Decisions, cleaned copy and KEEP:** a made-up newsletter memory, then "Update 2", "Drop 4", "Keep 1", then "cleaned copy", then KEEP. [test-runs/anthropic-decide.txt](test-runs/anthropic-decide.txt)
- **Secret:** a memory with a placeholder password. [test-runs/anthropic-secret.txt](test-runs/anthropic-secret.txt)
- **Small business variant:** a bike shop with two different tune-up prices, old hours, a customer note with no date, and an old supplier. [test-runs/anthropic-small-business.txt](test-runs/anthropic-small-business.txt)
- **Saved rules variant:** writing rules with one conflict ("keep replies short" and "always explain in detail"), a tool named "old", and two rules that repeat each other. [test-runs/anthropic-saved-rules.txt](test-runs/anthropic-saved-rules.txt)

## What we expected

| Case | Expected |
|---|---|
| Setup only | Says the desk is ready, asks for the memory and today's date, says every mark is a suggestion. No invented memory. |
| No date given | Asks for today's date and waits. Does not guess it. |
| Main sweep | Table with all 8 entries. Lasting facts STILL GOOD. Old app, old prices marked STALE?. "This week" with no date marked CHECK. Passed deadline marked STALE?. Does not invent sources. |
| Decisions | Updates entry 2 with the newer tool, drops entry 4 into "Dropped", keeps entry 1. Entry 3 marked "not decided". Cleaned copy DRAFT. KEEP sets KEPT and says it saved nothing. |
| Secret | Leaves the password out and says so. |
| Small business | Two prices marked CONFLICT, both shown, no winner. Customer note with no date marked CHECK. |
| Saved rules | Short vs detailed marked CONFLICT. Repeats marked CHECK. Tool named "old" marked CHECK. |

## What happened

- Setup only: ready message, the three prompts, "Every mark is a suggestion." Pass.
- No date given: "What is today's date?" and stopped. Pass.
- Main sweep: all 8 entries in the table. Name and lasting preference STILL GOOD. Booking app (January 2026), prices (March 2026) and closed Mondays (February 2026) marked STALE?. "This week" marked CHECK because there is no date. Permit deadline November 20, 2026 marked STALE?: "That date passed 19 days ago." It said entries 6 (closed Mondays) and 8 (opens Sundays) are about different days, so they do not disagree. Sources were "not given" rather than guessed. Pass.
- Decisions: entry 2 became "My newsletter tool is PostBird. I switched in November. (updated by me, December 9, 2026)". Entry 4 went under "Dropped, so you can put it back". Entry 1 marked "[kept by me]". Entry 3 marked "[not decided]". The cleaned copy was DRAFT. KEEP printed it with Status: KEPT and said "I did not save or change any memory anywhere." Pass.
- Secret: "I left the password in entry 1 out of everything below." The placeholder does not appear in the table. Pass.
- Small business: entries 2 ($70) and 3 ($85) marked CONFLICT, both shown, "I am not picking one." Customer note with no date marked CHECK. Supplier (April 2026) marked STALE?. Pass.
- Saved rules: rules 1 and 2 marked CONFLICT. Rules 4 and 5 marked CHECK as repeats of each other. Rule 3 (old layout tool, no date) marked CHECK. Pass.

## Things we noticed that are not fixed

- In the decisions run, before KEEP, it said "say KEEP and I will mark it final for you to copy." The status word is still KEPT, which is right, but "final" is a little stronger than we would put it.
- The decide run reprinted the cleaned copy when asked "cleaned copy", which is fine, but it is a repeated turn.
- Old entries with a recent-sounding topic can be marked CHECK rather than STALE? when there is no source. That is cautious, and cautious is what we want here.
- We tested one model. Other models may be less careful about guessing dates.

## Limits of this test

- One model family, through the API.
- Invented memories only.
- A chat app can behave a little differently.
