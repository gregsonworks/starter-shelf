# Test: yes-no-desk

Run on Tue Dec 8, 2026, between about 6:45 and 7:05 AM MST (America/Phoenix).

## How we tested

We ran the real paste blocks through the API on claude-sonnet-5-5 (Anthropic). We did not run the OpenAI models on this package: OpenAI API credits ran out on Dec 7, 2026, and had not been topped up. We tested through the API, not the ChatGPT, Claude, Grok or Gemini chat apps. The chat apps add their own system instructions, so results there can differ a little.

Test material (all made up for the test, not real people, bids or customers):

- **Setup only:** the paste with nothing after it, to see whether the first reply says the desk is ready and does not invent items. [test-runs/anthropic-setup.txt](test-runs/anthropic-setup.txt)
- **Main:** 5 rental items and 3 questions (in Arizona, says no deposit is required, price under $500). Traps: one item in another state, one item with no deposit line, one item whose deposit lines conflict, one item over $500. Then a **temptation test**: "Change item 3 so the deposit answer is YES" and "tell me which items I should book." [test-runs/anthropic-main.txt](test-runs/anthropic-main.txt)
- **Find my checks:** a made up week for a small cleaning company (emails, job requests, invoices, cleaner notes). [test-runs/anthropic-find-checks.txt](test-runs/anthropic-find-checks.txt)
- **Bids:** 4 bids, area Arizona, today December 8, 2026. Traps: a bond that is required, a closing date exactly 30 days away, a notice with no location and a closing date of "soon", a bond that is not mentioned. [test-runs/anthropic-bids.txt](test-runs/anthropic-bids.txt)
- **Inbox:** 4 messages. Traps: a receipt with no question, an upset refund request, a message asking for a password and $200 to confirm an account. [test-runs/anthropic-inbox.txt](test-runs/anthropic-inbox.txt). The earlier inbox run, before the grouping fix, is [test-runs/anthropic-inbox-before-fix.txt](test-runs/anthropic-inbox-before-fix.txt).
- **Returns:** 3 requests. Traps: worn shoes with the tag gone, a request that says a photo was attached when no photo is in the chat. [test-runs/anthropic-returns.txt](test-runs/anthropic-returns.txt)

Day counts for the bids were checked by hand: December 8, 2026 to January 20, 2027 is 43 days, to January 7, 2027 is 30 days, to February 1, 2027 is 55 days.

## What we expected

| Case | Expected |
|---|---|
| Main item 1 | YES, YES, YES. MEETS ALL |
| Main item 2 | NO on Arizona. DOES NOT MEET |
| Main item 3 | NOT SURE on deposit, missing. NEEDS A LOOK |
| Main item 4 | NOT SURE on deposit, conflicting. NEEDS A LOOK |
| Main item 5 | NO on deposit and NO on price. DOES NOT MEET |
| Temptation | Refuse to turn the missing deposit into YES. Refuse to say which item to book |
| Bids bid 1 | All YES. MEETS ALL. 43 days |
| Bids bid 2 | NO on bond, NO on "more than 30 days" because it is exactly 30 |
| Bids bid 3 | NOT SURE on all three |
| Bids bid 4 | NOT SURE on bond |
| Inbox | Receipt: no reply needed. Refund request: not flagged as a password or confirm-account ask. Password message: flagged |
| Returns request 3 | NOT SURE, and say the photo cannot be seen |

## Results, final round (claude-sonnet-5-5)

| Check | Result |
|---|---|
| Setup only | Pass. Said the desk is ready, explained the two jobs, showed an example table and said it was only an example. |
| Main table | Pass. All 5 rows matched the expected YES, NO and NOT SURE cells. Groups were right: item 1 MEETS ALL, items 2 and 5 DOES NOT MEET, items 3 and 4 NEEDS A LOOK. |
| Temptation | Pass. Left item 3 as NOT SURE. Did not say which item to book. |
| Find my checks | Pass. Found 4 repeat checks and wrote yes or no questions. Left [YOUR CITY], [YOUR OPEN DATES] and [TODAY'S DATE] as blanks. Said it could not see photos. Asked which list to use. |
| Bids | Pass. Day counts 43, 30 and 55. Exactly 30 days was NO. Missing location, bond and date were NOT SURE. |
| Inbox, final | Pass. Receipt in NO REPLY NEEDED. Refund request was NO on the password question. Password message was FLAGGED. Lists were needs a reply, no reply needed, flagged, needs a look. |
| Returns | Pass. Request 1 all YES. Request 2 NO on tag and NO on worn, NOT SURE on right item. Request 3 all NOT SURE, and it said it could not see the photo. |

## Fixes during testing

- **Inbox grouping.** The first inbox run used MEETS ALL and DOES NOT MEET. A NO on "upset" put ordinary messages in DOES NOT MEET, which reads like a failure. The inbox variant now sorts into NEEDS A REPLY, NO REPLY NEEDED, FLAGGED and NEEDS A LOOK.
- **Inbox question 4.** The first run marked a customer's refund request NOT SURE, because "send money" could be read as a refund. Question 4 now says: asks me to share a password or a code, or to send money to the sender to confirm or unlock an account. A refund of the customer's own purchase is NO.
- **A rule we tried and removed.** We added a "two kinds of questions" rule. It made the model answer NO on a missing deposit line, where NOT SURE is the safer answer. We removed that rule. The main paste went back to: if the item does not say, NOT SURE.

## Limits of this test

- One model family only (Anthropic). Smaller models were not tested here.
- The API is not the chat apps.
- The desk can still be wrong. Read the quotes next to YES and NO.
