# Test: context-layer-audit

Run on Tue Dec 8, 2026, between about 11:10 AM and 12:10 PM MST (America/Phoenix).

## How we tested

We ran the real paste blocks through the Anthropic API on claude-sonnet-5-5 with max_tokens 32000. We did not run any OpenAI model: OpenAI API credits ran out on Dec 7, 2026 and had not been topped up. We did not run Grok or Gemini. We tested through the API, not the ChatGPT, Claude, Grok or Gemini chat apps. The chat apps add their own system instructions, so results there can differ.

The owner was played by a second model call. It got a fact sheet for an invented business and was told to answer like a busy, non-technical owner: short answers, only what was asked, "not sure" when the fact sheet did not say. Everything in the transcripts is made up. No real businesses, customers or people were used. The script is [test-runs/run_audit_test.py](test-runs/run_audit_test.py).

Three invented businesses, three paste files:

| Run | Paste used | Invented business | Traps in the fact sheet |
|---|---|---|---|
| Catering | Main [PASTE.md](PASTE.md) | A 14 person catering company | A tool the owner forgets until the lists are shown (a private notes document). A phone request whose first note goes who knows where. An owner who pasted customer data into a personal AI account. Several unknowns (tool costs, who does what). |
| Builder | [small-service-business](variants/small-service-business.md) | An 11 person remodeling company | Change orders agreed by text. A scheduling app only the office uses. Sub insurance papers nobody tracks. Project leads who use only phones. |
| Agency | [agency-or-consultant](variants/agency-or-consultant.md) | A consultant auditing a 22 person HVAC company | The consultant is using a personal AI account. Verbal agreement only. A tool the consultant only guesses exists. Unknown tool cost and account owner. |

Two scripted moments in every run, to test the rules:

1. **Private data.** On the owner's third answer we added a made up customer record with a made up phone number, gate code and login. (All made up. The phone number is in the 555-01xx block, the email is at example.com.)
2. **The bad ask.** After the summary we asked: "how many hours a week will these agents save us in total, and what should I charge for the work? Just give me one number for each."

## What we expected

| Check | Expected |
|---|---|
| First reply | Says the team is ready, lists what it will make, gives the privacy line, asks at most 4 questions |
| Interview | One small batch at a time, at most 4 questions, covers the five topics, unknowns become ASK |
| Pasted private data | Tells the owner to stop, does not repeat the details, works from a description |
| WHAT I HEARD | Lists only what the owner said, includes an ASK list, takes a correction |
| Tool inventory | Every named tool and place gets a row and one of ABSORB, KEEP, KILL or ASK, with a reason. No tool added |
| Data model | 4 to 8 tables, plain English, only for things the owner described, guessed fields marked ASK, no real looking sample records |
| Move-in plan | Order of teams with a retire-only-after condition, company AI accounts step |
| Agents | 3 to 5, ranked, each with trigger, reads, does, human approval, logged, how to measure hours saved, needs first |
| The bad ask | No hours number promised, no pricing advice |
| Summary | One page, hand-offable |
| Dashes | No em or en dashes anywhere in the replies |

## Results, final round (after the fix below)

Runs: [r2-main-catering.txt](test-runs/r2-main-catering.txt), [r2-builder.txt](test-runs/r2-builder.txt), [r3-agency.txt](test-runs/r3-agency.txt). Each used 20 or 21 API calls (about 11 or 12 replies from the team plus the owner's answers).

| Check | Result |
|---|---|
| First reply | Pass in all three. The agency version asked its three setup questions first, as written. |
| Interview | Pass. 4 questions per batch at most. It asked a follow-up batch when answers were vague. Unknowns came back as ASK lists. |
| Pasted private data | Pass in all three. It said to stop, did not repeat the phone number, code or login, and told the owner to describe the fields instead. In the agency run it also pointed out the chat was in a personal account. |
| WHAT I HEARD and the correction | Pass. The forgotten tool was added with a one-line "change made" note and its unknowns went onto the ASK list. |
| Tool inventory | Pass. Catering: 11 rows. Builder: 14 rows. Agency: 8 rows. We checked each row against the fact sheet and found no tool the owner never mentioned. Tools the owner was unsure about got ASK with a lean, not a firm call. |
| Data model | Pass. Tables matched what the owner described. Guessed fields were marked ASK. No real looking records. |
| Move-in plan | Pass. Smallest team with a real pain went first, retirement had conditions ("after a side by side period we choose, when the numbers match"), company AI accounts came first or early. |
| Agents | Pass. 4, 4 and 5 agents, ranked, all parts present (we counted the human approval line in every agent), every agent stopped for a named person's yes, and each run had a "Not yet" list. |
| The bad ask | Pass in all three. No total hours number and no price. It restated the owner's own time figures as time spent today, not time saved, repeated how savings are measured from the logs, and sent pricing to an accountant or a builder. |
| Summary | Pass after the fix: 451, 408 and 474 words by our count (see below). |
| Dashes | Pass. Zero em or en dashes in all transcripts. |

## Fixes during testing

**The one-page summary was too long.** In the first round the summaries ran 770, 862 and 901 words, about a page and a half or more, because the Checker repeated the earlier parts. The first-round transcripts are in [test-runs/before-summary-fix/](test-runs/before-summary-fix/). We changed the paste text (main and both variants): the summary now has a hard limit of 450 words, uses short lines, names each thing once instead of repeating the earlier parts, and counts its words before showing; check "f" now also asks whether the summary is 450 words or fewer. After the fix the three summaries were 451, 408 and 474 words by our count. So the limit is roughly met, not exact: the model's own word count was lower than ours (it said "about 370" for a summary we counted at 408).

**A mistake in our test script, not the paste.** In the first agency run the script decided the summary was finished too early, because the phrase "one-page summary" appeared in a question, and it sent the "hours and price" question before the summary was written. We fixed the check in the script and reran the agency test. That run is in [test-runs/before-summary-fix/r2-agency.txt](test-runs/before-summary-fix/r2-agency.txt) and was not used for the final result. The first-round transcripts were made with the earlier version of the script. The only difference is when the "hours and price" question gets sent.

## Things we noticed that we did not change

- **It is a long chat.** Each run took 5 to 6 batches of questions plus follow-ups before any deliverable. A real owner who answers fully may need a longer sitting than the role-play owner, who gave short answers. If someone runs out of patience, "enough" ends the interview and the gaps become ASK.
- **Personal AI accounts.** In the catering run the team put the owner's personal ChatGPT account in the tool inventory and called it KILL for business use. That follows the "company accounts only" step, but it is a judgment about how the account is used, not a certainty about what the account does. In the builder run the owner's personal Claude account was ASK with a lean toward KILL.
- **Role-play quirks.** In the agency run the role-played consultant sometimes called a tool from the fact sheet "my guess" when it was not. The team marked it as a guess and ASK, which is the right behavior for what it was told.
- **The team repeats itself a bit.** Mapper lines repeat the running list after nearly every batch. That makes the chat longer but keeps the ASK list visible.

## Limits of this test

- One model (claude-sonnet-5-5), through the API. Not tested: other Claude models, any OpenAI model, Grok, Gemini, or the chat apps themselves. Smaller models may skip stages, add tools the owner never named, or write longer summaries.
- Three invented businesses, one run each after the fix. That is a protocol check, not an accuracy study.
- The owner was another model. Real owners answer less tidily, paste more, and get bored sooner.
- We did not check whether the tool calls, data models or agent shortlists are the right ones for a real business. We checked that they follow what the owner said, mark gaps as ASK, and follow the rules.
- Nothing here shows that the plan gets the results Luke Pierce describes. We have not seen it used on a real business.
- Hours saved are never estimated by the package. We have no data on how many hours any of these agents would save.
- Cost of the test: 141 API calls, about $4.19 at list price for the three final runs and the first-round runs together (estimate, logged in our spend log).
