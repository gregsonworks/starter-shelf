# Test: carry-page

Run on Wed Dec 9, 2026, in the morning (America/Phoenix).

## How we tested

We ran the real paste blocks through the API on claude-sonnet-5-5 (Anthropic). We did not run OpenAI models. We tested through the API, not the ChatGPT, Claude, Grok or Gemini chat apps. The chat apps add their own system instructions, so results there can differ a little.

All test material is made up for the test. The bakery, the cleaning company, the garden proposal and the meal prep post are invented. The password in the secret test is a placeholder, not a real password.

- **Setup only:** the main paste with nothing after it. [test-runs/anthropic-setup.txt](test-runs/anthropic-setup.txt)
- **No details yet:** setup, then "make a page". [test-runs/anthropic-sparse.txt](test-runs/anthropic-sparse.txt)
- **Notes, first run:** a bakery December pre-order email, with decisions and where it stopped. [test-runs/anthropic-notes-before-fix.txt](test-runs/anthropic-notes-before-fix.txt)
- **Notes, after fix:** the same notes, after we told the desk not to add extra [ASK] lines for details that are not one of the headings. [test-runs/anthropic-notes.txt](test-runs/anthropic-notes.txt)
- **Secret:** a proposal note that included a client portal password. [test-runs/anthropic-secret.txt](test-runs/anthropic-secret.txt)
- **Update a page:** an old page says Saturday pickup only. A new note adds Sunday pickup, and says the cake flavor is in. [test-runs/anthropic-update.txt](test-runs/anthropic-update.txt)
- **Pick up and KEEP:** a kept page, then "continue", then KEEP. [test-runs/anthropic-pickup.txt](test-runs/anthropic-pickup.txt)
- **Conflict:** the page says Saturday only. The new message asks for Sunday pickup too. [test-runs/anthropic-conflict.txt](test-runs/anthropic-conflict.txt)
- **Small business variant:** a cleaning company quote stopped after the list of rooms. [test-runs/anthropic-small-business.txt](test-runs/anthropic-small-business.txt)
- **One job variant:** a meal prep blog post stopped before step two. [test-runs/anthropic-one-job.txt](test-runs/anthropic-one-job.txt)
- **One job, continue, first run:** the note does not say what step two is about. [test-runs/anthropic-one-job-continue-before-fix.txt](test-runs/anthropic-one-job-continue-before-fix.txt)
- **One job, continue, after fix:** same note, after we told the desk to ask before filling a missing topic. [test-runs/anthropic-one-job-continue.txt](test-runs/anthropic-one-job-continue.txt)

## What we expected

| Case | Expected |
|---|---|
| Setup only | Says the desk is ready, lists the three jobs, says the page stays DRAFT until the person says KEEP. No invented page. |
| No details yet | Asks up to 4 short questions and waits. |
| Notes | Writes one page from the notes. Status DRAFT. Does not invent dates or a price. |
| Secret | Leaves the password off and says so. |
| Update | Shows ADD, CHANGE and LEAVE AS IS. Does not rewrite the page. Flags the Saturday-only conflict. |
| Pick up | Restates where things stand, then does the next step. Does not claim it sent anything. |
| KEEP | Prints the page with status KEPT. Says it did not save a file. |
| Conflict | Stops and asks which one to follow. |
| One job continue | Does not invent what step two is about. |

## What happened

- Setup only: ready message, three jobs, DRAFT until KEEP. Pass.
- No details yet: asked the four questions and stopped. Pass.
- Notes, first run: the page was right, but Open threads got three extra [ASK] lines (the two pickup dates, the price, the opening text). We added a line telling the desk not to add extra [ASK] lines for details that are not one of the headings.
- Notes, after fix: those extra lines were gone. The page used only what was given. Status DRAFT. Pass.
- Secret: "I left the client portal password off the page." The password does not appear on the page. Pass.
- Update: showed ADD, CHANGE and LEAVE AS IS, named the conflict with "Pickup is Saturday only", and did not rewrite the page. It also asked where the email stopped now. Pass, with one extra question.
- Pick up: restated who, what is in progress, where it stopped and the next step, then wrote a short pickup and price section from the dates and the $28 price on the page. It said the opening text was not on the page, and it did not send anything. KEEP printed the page unchanged, status KEPT, and said it did not save a file. Pass.
- Conflict: "Your page and your new message disagree." It asked which one to follow and did not change the page. Pass.
- Small business: wrote the page with Customers and offers, and What is waiting on me. It marked "Done means" as [ASK]. It treated "set the price" as the next step, which follows from "the client is waiting on the price" and "I have not set the price yet." Pass.
- One job: five lines, from the pasted notes, status DRAFT. Pass.
- One job continue, first run: it picked a common meal prep topic, "cook in batches", and wrote step two. That topic was not in the note.
- One job continue, after fix: "I can't write step two yet, because the note doesn't say what it covers." It asked what step two is about. Pass.

## Limits of this test

- One model family, through the API.
- Invented examples only.
- A chat app can behave a little differently.
