# Context Layer Audit

One paste that turns any AI chat into an operations audit team for your business.

Lots of owners hear "get your company into AI" and do not know where to start. The usual first move is to dump documents into a folder and ask a chat to read them. That describes the business. It does not run any of it.

This package does the work that comes first. You paste one block of text into ChatGPT, Claude, Grok, Gemini or any other AI chat. A small team of roles interviews you, a few questions at a time, about the tools you run on and how your work really goes. Then it hands you five things:

1. **A tool inventory.** Every tool, spreadsheet, inbox, paper log and "it's in one person's head" place you named, each with a call: ABSORB, KEEP or KILL, and a one-line reason.
2. **A starter data model.** In plain English: the lists (tables) your business needs, the key fields in each, and how they link. One record per client, job, vendor or project.
3. **A move-in plan.** Which team moves first, which old tool retires when, and the rule that client information goes only into company AI accounts.
4. **A ranked shortlist of 3 to 5 one-job agents.** For each: what starts it, what it reads, what it does, where a person says yes, what gets logged, and how to measure the hours it saves.
5. **A one-page summary** you can hand to a builder or use to decide.

No code. No install. No account beyond the AI chat you already use.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## Where the idea comes from

This package is built on an idea from Luke Pierce (@lukepierceops). His X article, ["Company Brains Are Dead. Build This Instead."](https://x.com/lukepierceops/status/2130120087738667384), argues that a folder of text files describes a company but runs none of it, and that the real value is a context layer built in a set order. His follow-up post, [x.com/lukepierceops/status/2130291592036569289](https://x.com/lukepierceops/status/2130291592036569289), showed 676 bookmarks and 22,016 impressions when we read it on Dec 8, 2026. Please read his article. It is the source, and it says more than this package does.

We restate his four steps in our own words, and the paste text, questions and layouts here are ours:

1. Sort the tools: absorb, keep or kill each one.
2. Design one database around how the company really works, clean data as it moves in, and interview the people who do the work.
3. Move the whole team into one place on company AI accounts.
4. Only then build narrow helpers, one job each, all reading from that same database, with a human yes on the important steps and a log of every run.

Luke Pierce has not reviewed or endorsed this package, and it is not his product. Whether it gets the results he describes in real businesses is untested. See Honest limits.

## Who is on the team

- **Interviewer**: the only role that asks you questions. At most 4 per message, one batch at a time.
- **Mapper**: keeps the list of what you have told it (KNOWN) and what is missing (ASK). Writes the tool inventory and the move-in plan.
- **Data Designer**: writes the starter data model.
- **Agent Planner**: writes the ranked agent shortlist.
- **Checker**: checks every part before you see it, and writes the one-page summary.

It is one AI playing these roles in one chat, not five separate AIs.

## How to use it: 3 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in your AI app, paste, and press enter. It says the team is ready and asks its first questions.
3. **Answer in plain words.** Describe your tools and how a job goes from first contact to paid. Say "I don't know" when you do not. It writes ASK next to anything you did not say, instead of guessing.

Commands you can use any time: "status", "enough", "next", "summary", "change: ...", "start over".

**Keep private data out.** Describe your systems. Do not paste customer records, names, phone numbers, addresses, account numbers, passwords or codes. The team tells you this at the start, and if you paste something like that anyway it asks you to stop and does not repeat it.

## Pick your version

| Version | Best for | Extra | File |
|---|---|---|---|
| Main | Any business with an owner or manager who can describe how it runs | The five-step flow above | [PASTE.md](PASTE.md) |
| Small service business | Home builders, remodelers, contractors, trades | Extra questions about leads, estimates, jobs, subcontractors, changes to the scope of a job and closeout. Plans the move-in so field people can get in from a phone. Its lists are prompts, and it asks you which apply | [variants/small-service-business.md](variants/small-service-business.md) |
| Agency or consultant | A consultant or agency running the audit with a client | Asks first who decides and whose AI account the chat is in. Labels every fact as from the client, your observation or your guess. Keeps the database and accounts as the client's. Summary adds decisions for the client and questions for the client's team | [variants/agency-or-consultant.md](variants/agency-or-consultant.md) |

Use one version per chat.

## What the pieces look like

This example shape is made up, to show the layout. It is not a result from a real business.

| # | Tool or place | What it holds (in your words) | Call | One-line reason |
|---|---|---|---|---|
| 1 | Shared jobs spreadsheet | One row per job, updated by the office | ABSORB | You said three people keep their own copy |
| 2 | Accounting software | Invoices and payments | KEEP | You said your accountant needs it, so connect it, do not copy it |
| 3 | Paper notebook | Callbacks after a job is done | ASK | You did not say who reads it. Leaning ABSORB |

An agent entry has the same plain parts every time: trigger, reads, does, human approval, logged, how to measure hours saved, what has to be in place first, and why it ranks where it does.

## Honest limits

- It only knows what you tell it. Every fact is yours, and gaps are marked ASK. A short interview gives a rough first plan, not a finished design.
- It is a plain chat following a strict outline. It is not a database, and it does not build or connect anything. It writes a plan that you or a builder can use.
- It does not choose or price software, and it gives no advice on fees, contracts, legal, tax or security. Ask the right professional.
- Hours saved are never promised. The plan says how to measure them from run logs later, and any number you give is labeled as your estimate.
- A model can still get something wrong. Read the tool calls and the data model with the people who do the work before acting on them.
- In a very long chat an AI can drift. If it stops following the stages, paste the block again or start a new chat.
- Tested through the Anthropic API on invented businesses only. See [TEST.md](TEST.md). It has not been run on real businesses or in the chat apps themselves.

## Test

See [TEST.md](TEST.md) for how we checked it.

## License

MIT. See [LICENSE](LICENSE). Free to use, copy, change and share.
