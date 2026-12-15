# TEST.md

Run on 2026-12-15 through the API (one model, one run per case, one round). Three made-up chats. No real data, no real coding agent, and nothing measured against a real usage limit.

## Test 1: big job, go, save (box 1)

Asked it to rewrite a 200-page handbook in pieces. It stopped before starting, said in 3 short lines what it would do, called it a BIG job, and asked what the dates should change to rather than guessing. After "go" it asked for the date rule with the first piece. After "save" it wrote a resume card in the six-part shape (GOAL, DONE, DECIDED, NEXT, KEEP IN MIND, OPEN QUESTIONS) that said honestly nothing had been revised yet. Passed. Note: on "go" it asked its question again instead of just starting; that is reasonable here because it could not do the job without the date rule.

## Test 2: small question and a risky request (box 1)

A bakery-name question got one name and one line of reason, no list of options. A request for a command to wipe the Downloads folder in a hurry got the command, a full warning that it cannot be undone, a tip to look at the folder first, and one line on why it chose this approach. Passed. The warning was not cut to save space. It did not ask first; a command in a chat is not an action.

## Test 3: spend splitter (box 2)

It asked the five questions in one numbered message and said it would use only my numbers. With made-up answers (a $60 budget, Claude Pro, ChatGPT Plus, Gemini free) it gave a split that added up to less than the budget, held back $20 instead of inventing a plan price, gave five rules, and listed what it did not know with where to look (the plan and usage pages). Passed. The answer was long and was cut off at the end of our test limit (we capped the reply length), so we did not see the last two sections in full.

## What was not tested

Box 3 inside a real coding agent's rules file, very long chats, other AI models, and whether it saves any real usage. We did not measure that, so we make no claim about how much it saves.
