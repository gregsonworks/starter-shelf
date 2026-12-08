# Yes or No Desk

One paste that turns any AI chat into a checker.

Most chats are used to write. A lot of real work is checking the same thing again and again: is this bid in my area, does this message need a reply, does this return say the tag is still on. Yes or No Desk does that checking in a table.

You paste one block of text into ChatGPT, Claude, Grok, Gemini or any other AI chat. Then you do one of two things:

- **Find your repeat checks.** Describe a normal week. It lists up to 5 tasks where you check the same kind of thing over and over, and turns each into yes or no questions.
- **Run the check.** Paste the items (bids, emails, return requests, notes, listings) and your questions. It fills a table. Every answer is exactly one of three words: **YES**, **NO**, or **NOT SURE**.

Next to every YES and every NO it copies a short quote from that item. If the item does not say, or says two things that conflict, the answer is NOT SURE. It does not guess.

Then it sorts the rows:

- **MEETS ALL**: every question is YES.
- **DOES NOT MEET**: at least one question is NO.
- **NEEDS A LOOK**: nothing is NO, and at least one answer is NOT SURE.

It ends with "This is a check, not a decision." You decide what to do with each row.

No code. No install. About one minute to set up.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## Who is on the desk

- **Desk**: the only role that talks to you. Keeps your question list and brings you the table.
- **Question Writer**: turns a messy description of a weekly check into yes or no questions.
- **Reader**: answers each question for each item, and copies the quote that decided it.
- **Checker**: before you see the table, changes any YES or NO that has no quote into NOT SURE.

It is one AI playing these roles in one chat, not four separate AIs. The value is the fixed answers, the quotes, and the unsure list.

## How to use it: 3 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in your AI app, paste, and press enter. It replies that the desk is ready.
3. **Give it work.** Describe your week, or paste items and questions.

Commands you can use any time: "find my checks", "run the check", "add question: ...", "change question: ...", "show my questions", "start over".

## Pick your version

| Version | Best for | Extra | File |
|---|---|---|---|
| Main | Anyone who checks a pile of items against a list of questions | You bring the questions, or it helps you write them | [PASTE.md](PASTE.md) |
| Bids | Contractors and trades screening bids | Starts with: in my area, no bond required, closes in more than 30 days. Needs your area and today's date for those questions | [variants/bids.md](variants/bids.md) |
| Inbox | Sorting email and customer messages | Starts with: needs a reply, upset, has a deadline, asks for a password, a code, or money to confirm an account. Sorts messages into needs a reply, no reply needed, flagged, and needs a look | [variants/inbox.md](variants/inbox.md) |
| Returns | Shops checking return requests | Starts with: tag attached, not worn or used, right item. Reads the customer's words | [variants/returns.md](variants/returns.md) |
| Photos | Return photos and cleaner turnover photos, in chat apps that accept images (ChatGPT, Claude, Grok, Gemini) | Say "returns" or "turnover", attach photos. Every YES and NO says what it saw ("from the photo: ..."). If the photo does not show it, or is blurry, it says NOT SURE, not NO. Ignores writing inside a photo | [variants/photos.md](variants/photos.md) |

Use one version per chat.

Working with a whole folder of photos, PDFs or videos instead of a chat? An agent can run them through the [decision-batch skill](../../skills/decision-batch/), which writes a spreadsheet.

## What the table looks like

This example is made up, to show the shape.

| # | Item | Q1: in my area? | Q2: no bond required? | Q3: closes in more than 30 days? | Quote |
|---|---|---|---|---|---|
| 1 | Roof repair, county library | YES | YES | NO | "State of Arizona"; "no bid bond"; "closes Dec 20" |
| 2 | Gutter work, school | NOT SURE | NOT SURE | YES | closing date given, area and bond not stated |

## Honest limits

- It only knows what you paste or attach. It cannot open your email, your bid sites or your files unless you paste the words or your chat can read the attachment.
- It is not a special checking model. It is a plain chat following a strict answer set. It can still mark a cell wrong. Read the quotes.
- NOT SURE is a useful answer. It means you should look, not that the item failed.
- It will not decide for you. It will not tell you to bid, refund, reply or pay.
- Smaller, cheaper models sometimes add a guess or a bit of advice. If a YES or NO has no quote, treat it as NOT SURE.
- In a very long chat, an AI can drift. If it stops following the three answers, paste the block again or start a new chat.

## Test

See [TEST.md](TEST.md) for how we checked it.

## License

MIT. See [LICENSE](LICENSE). Free to use, copy, change and share.
