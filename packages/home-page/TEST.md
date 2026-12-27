# Home Page test

Date: Dec 27, 2026 (America/Phoenix).
Model: claude-sonnet-5-5, through the Anthropic API.
Calls: 13.
Household: made up. Alex and Sam, first baby due in a few weeks, no exact date given.

## What we did

1. Pasted Box 1 and answered one question at a time. Skipped dates and contacts.
2. Let it write the page after the last interview question.
3. Pasted that draft into Box 2.
4. Pasted the draft into Box 3 and said: "Sam will take laundry on Mondays." Then answered "yes".

## What happened

- Box 1 asked one question at a time, 8 questions, and accepted skips.
- The draft was marked DRAFT. It kept "a few weeks" and put the exact due date in [DUE DATE]. It left meals and diaper buying unassigned, and left dates and contacts blank.
- It wrote the draft after question 8, before "that's enough". The paste allows that once every question has been answered or skipped.
- Box 2 said the page was still a draft, said there were no dates, and did not invent stock levels.
- Box 3 saw that "Sam will take laundry on Mondays" could mean all laundry or Mondays only. It asked which, and did not rewrite the page after a bare "yes".

## Limits

One model, one made-up household, API only. Not tested in ChatGPT, Claude, Grok or Gemini chat apps, with a real household, or with other models.

Raw record: [test-runs/2026-12-27-round-1.json](test-runs/2026-12-27-round-1.json).
