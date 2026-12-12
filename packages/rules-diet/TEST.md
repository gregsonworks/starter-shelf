# Test: rules-diet

Run on Sat Dec 12, 2026, in the morning (America/Phoenix).

## How we tested

We ran the real paste block through the API on claude-sonnet-5-5 (Anthropic). We did not run OpenAI, Google or xAI models. We tested through the API, not the ChatGPT, Claude, Grok or Gemini chat apps, which add their own instructions, so results there can differ a little. One run per case.

All test material is made up. The landscaping company and the password "hunter2-placeholder" are invented.

- **Setup only:** the paste with nothing after it. [test-runs/anthropic-setup.txt](test-runs/anthropic-setup.txt)
- **Main:** ten made-up custom instructions (bullets, step by step, a safety rule, a fact, a conflict, a shouting rule, an ask-first rule, a privacy rule), then "slim it". [test-runs/anthropic-main.txt](test-runs/anthropic-main.txt)
- **Password:** five rules including a placeholder password, with no AI named. [test-runs/anthropic-nosay.txt](test-runs/anthropic-nosay.txt)

## What happened

- Setup: replied with the one-line ready message and waited.
- Main: all ten rules sorted, rule 7 split into two conflicting rules, both safety rules labeled KEEP SAFETY (even the one in capitals), the fact kept, bullets and step-by-step marked TEST REMOVE, rule 6 marked REPEAT. It asked two questions. When we said "slim it" before answering them, it did not pick a side on the conflict, kept the ask-first rule unchanged, wrote a DRAFT slim copy with a removed list, and a three-task test, and said it could not run the test itself.
- Password: left the password out and said so, and asked which AI the rules were for.

## Things to know

- In the main run the desk dropped rules 1, 2, 4 and 6 and softened rule 10 in the slim copy even though we had not said yes to each one. It listed every removal and the change. If you want it to wait for your yes on each rule first, answer its questions before saying "slim it".
- We did not test whether slim rules give better answers on any real model. That is what the three-task test is for, and only you can run it.
- One model family, one run each.
