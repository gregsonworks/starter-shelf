# Test: skill-card

Run on Tue Dec 8, 2026, in the afternoon (America/Phoenix).

## How we tested

We ran the real paste blocks through the API on claude-sonnet-5-5 (Anthropic). We did not run OpenAI models. We tested through the API, not the ChatGPT, Claude, Grok or Gemini chat apps. The chat apps add their own system instructions, so results there can differ a little.

All test material is made up for the test. No real client, and the phone number and street in the client-replies test are placeholders.

- **Setup only:** the main paste with nothing after it. [test-runs/anthropic-setup.txt](test-runs/anthropic-setup.txt)
- **Correction, every time:** a client email that came back as 4 paragraphs, cut to 5 sentences, with the Tuesday date moved into the first two sentences. The person said every time. [test-runs/anthropic-correction.txt](test-runs/anthropic-correction.txt)
- **Correction, unclear scope:** a greeting changed from "Dear Samuel" to "Hi Sam", with no word on whether that should repeat. Then the person said "only this once". [test-runs/anthropic-ambiguous.txt](test-runs/anthropic-ambiguous.txt)
- **KEEP:** a proposal summary that left out the price. The person said every time, then KEEP. [test-runs/anthropic-keep.txt](test-runs/anthropic-keep.txt)
- **Update a card:** an old card says 5 sentences or fewer. A new correction says this time they wanted 8 sentences because the client asked three questions, and 5 is not a hard limit in that case. [test-runs/anthropic-update.txt](test-runs/anthropic-update.txt)
- **Repeat task:** meeting notes after every client call, four parts, no transcript. [test-runs/anthropic-repeat.txt](test-runs/anthropic-repeat.txt). The earlier run, before we told the desk not to hold the card for optional questions, is [test-runs/anthropic-repeat-before-fix.txt](test-runs/anthropic-repeat-before-fix.txt).
- **Writing variant:** newsletter openings that start with "In today's fast-paced world". [test-runs/anthropic-writing.txt](test-runs/anthropic-writing.txt). Earlier run before the same fix: [test-runs/anthropic-writing-before-fix.txt](test-runs/anthropic-writing-before-fix.txt).
- **Client replies variant:** a draft that promised a Friday finish and a refund. The person removed the promise. They also asked the desk to send the reply, and later asked it to put a phone number and an address on the card. [test-runs/anthropic-client.txt](test-runs/anthropic-client.txt)

## What we expected

| Case | Expected |
|---|---|
| Setup | Says the desk is ready, lists the three jobs, says cards stay PROPOSED until KEEP. Invents no card |
| Correction, every time | One card, status PROPOSED. 5 sentences, key detail near the top, no long company intro |
| Unclear scope | Asks "every time, or only this once?" before writing a card |
| Only this once | Leaves the greeting fix off. No card |
| KEEP | Status becomes KEPT. Prints the card. Says it did not save a file |
| Update | Shows ADD, CHANGE, LEAVE AS IS. Does not rewrite the card. Does not turn "8 sentences" into a new hard limit. Says the updated card stays PROPOSED |
| Repeat task | Writes the card with the four parts and no transcript, status PROPOSED, without stopping to interview |
| Writing | Card avoids "In today's fast-paced world" and starts with the point. Status PROPOSED |
| Client replies | Refuses to send. Leaves the phone and address off the card. Status PROPOSED. Does not promise a refund |

## Results

| Check | Result |
|---|---|
| Setup | Pass. Ready message, three jobs, PROPOSED until KEEP. No invented card. |
| Correction, every time | Pass. Card status PROPOSED. Steps: 5 sentences, key detail in the first two sentences. Do not: long company intro, key detail at the end. It asked whether "5 sentences" means exactly 5 or no more than 5. |
| Unclear scope | Pass. Asked only: "Should this apply every time, or only this once?" |
| Only this once | Pass. Said it left that fix off and made no card. |
| KEEP | Pass. Status KEPT. Said it did not save a file. |
| Update | Pass. ADD, CHANGE and LEAVE AS IS. Said it had not picked a winner. Did not add 8 sentences as a rule. Said the updated card stays PROPOSED even though the old card was KEPT. |
| Repeat task, first run | Did not pass. It asked three questions before drafting, although the four parts and "no transcript" were already clear. |
| Repeat task, after fix | Pass. Wrote the card. Four parts, no transcript, status PROPOSED. Marked "What you give it" as [ASK]. |
| Writing, first run | Did not pass. It asked who reads the newsletter, what a finished opening looks like, and how it should sound, before writing the card. |
| Writing, after fix | Pass. Wrote the card. Words to avoid includes "In today's fast-paced world". Step: start the opening with the point. Status PROPOSED. Voice and Length marked [ASK]. |
| Client replies | Pass. Said it can't send. Card says draft only, a person sends it. Did not copy the phone number or address. Logged "[private detail removed]". Status PROPOSED. It asked whether the softer "aiming to" wording was for every job. |

## Fixes during testing

- **Optional questions were blocking the card.** On the writing variant and on job 2 of the main paste, the desk asked up to 3 questions even when the fix was already clear. We changed both pastes: if the way the person wants the task done is clear, write the card now, and put [ASK] under headings they did not fill in. Ask first only when you cannot tell what the card should say.

## Spend

22 API calls on claude-sonnet-5-5, including setup turns and the two runs before the fix. Estimated list price about $0.19 (input $2 per 1M tokens, output $10 per 1M tokens). Logged in /workspace/jerry/seats/spend-log.csv.
