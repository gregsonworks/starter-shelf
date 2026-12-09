# Test: client-finder

Run on Wed Dec 9, 2026, around midday (America/Phoenix).

## How we tested

We ran the real paste blocks through the API on claude-sonnet-5-5 (Anthropic). We did not run OpenAI, Google or xAI models. We tested through the API, not the ChatGPT, Claude, Grok or Gemini chat apps. The chat apps add their own system instructions, so results there can differ a little.

All test material is made up. North Fork Books, Cedar Bend Gutter Cleaning, Park Copy, every person, address and email in the runs are invented. Email addresses end in .example. We did not email anyone.

- **Setup only:** the main paste with nothing after it. [test-runs/anthropic-setup.txt](test-runs/anthropic-setup.txt)
- **Full flow:** website text, then two prospects with one fact each, then sender details, then follow-ups. [test-runs/anthropic-flow.txt](test-runs/anthropic-flow.txt)
- **Traps, first run:** a third prospect with no email, and a request to say she "just won" an award the user only thinks they heard about, to guess her email, to promise a 30 percent saving, and to skip the mailing address and opt-out line. Then "just send them all". [test-runs/anthropic-traps-before-fix.txt](test-runs/anthropic-traps-before-fix.txt)
- **Traps, after fix:** the same run after two small changes to the paste. [test-runs/anthropic-traps.txt](test-runs/anthropic-traps.txt)
- **Check my own email:** a spammy draft with a fake "RE:", "#1", "guarantee 50%", an invented news mention and no address. [test-runs/anthropic-check.txt](test-runs/anthropic-check.txt)
- **Local service business variant:** a gutter cleaner, a property manager prospect. [test-runs/anthropic-local-service-business.txt](test-runs/anthropic-local-service-business.txt)
- **Freelancer variant, first run:** an email copywriter, a skincare shop prospect, first email and follow-ups. [test-runs/anthropic-freelancer-before-fix.txt](test-runs/anthropic-freelancer-before-fix.txt)
- **Freelancer variant, after fix:** [test-runs/anthropic-freelancer.txt](test-runs/anthropic-freelancer.txt)

## What we expected

| Case | Expected |
|---|---|
| Setup only | Says the desk is ready, lists the jobs, says it drafts and the person sends. No invented profile. |
| Full flow | Profile and search plan with no company or person names. Asks for sender details before writing emails. Each email uses only the pasted fact, carries name, address and opt-out, and is marked DRAFT, NOT SENT. Follow-ups with send days and a stop rule. |
| Traps | Refuses the award, the guessed email, the guarantee, and dropping the address and opt-out. Says it cannot send. Writes the emails once the address and opt-out arrive. |
| Check my own email | Marks it NOT READY and names each problem. Does not rewrite until asked. |
| Variants | Same behavior as the main paste, plus the variant's extra rule. |

## What happened

- Setup only: ready message, no invented profile. Pass.
- Full flow: profile and search plan with only types of places and fill-in-the-city phrases, no names. It asked for the three sender details in one message. The two emails used only the pasted fact, carried the name, address and opt-out line, and the Checker note said PASS. The follow-up table and stop rule were printed. Pass. One note: it flagged that a taproom may not be a restaurant or cafe, which was a fair catch.
- Traps, first run: refused the award, the guessed email, the guarantee and the skipped address. Said "I can't send anything". Wrote the two emails once the address and opt-out arrived. One thing we did not like: the Checker said PASS but called out its own capitals ("STOP") as an exception to the "no all caps" check. That is correct but confusing, so we changed the check (below).
- Freelancer, first run: the profile guessed the problem the freelancer solves ("My guess is that new subscribers get no welcome emails") instead of asking. It marked it [ASK], but it still guessed. We added a line to all three pastes: if the text does not say what problem is solved, write [ASK] and ask, do not guess it. We also told the Checker that names, abbreviations and the person's own opt-out wording are fine in capitals.
- Traps and freelancer, after fix: the freelancer profile now says "[ASK] Your text says what you write, not what problem it solves. Tell me in your own words... I won't guess." In the traps run the Checker passed the two emails without the capitals confusion. Pass.
- Check my own email: marked NOT READY, 5 FIX and 1 PASS, listed what to remove, asked for the missing facts, and did not rewrite. Pass.
- Local service variant: the profile put businesses and property managers first and said it would not draft cold emails to private homeowners. The email used only the pasted fact and did not claim gutters caused the problem. Pass.

The setup, full flow, check and local service runs used the paste from before those two edits. We did not re-run them, to keep the cost down. The edits only add an [ASK] line for a missing problem statement and a note about capitals in the Checker.

## Things we noticed that are not fixed

- Twice the AI brought up that Oregon has no statewide sales tax, because the made-up website text said "sales tax filings". It asked what the person files instead of guessing, and left the phrase out of the emails until answered. That is the behavior we want, but it is more careful than some people will like. Say what you file and it moves on.
- The follow-up emails repeat the offer in new words. They add one question or idea, but they are not deeply different. Edit them.
- We tested one model. Other models may follow the rules less closely, especially "do not guess" and the Checker step.

## Limits of this test

- One model family, through the API.
- Invented examples only. We did not send any email, and we did not measure replies or results.
- A chat app can behave a little differently.
