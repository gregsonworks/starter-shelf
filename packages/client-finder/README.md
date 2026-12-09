# Client Finder

One paste that gives you a small desk for finding customers: it writes your ideal customer profile, tells you where those buyers can be found and what to type to find real ones, drafts short personalized first emails from facts you paste, and writes a 2 step follow-up plan. A Checker strips anything invented, spammy or missing the basic email rules. You do the searching. You do the sending. The AI drafts.

You paste one block of text into ChatGPT, Claude, Grok, Gemini or any other AI chat. Then you do the jobs in order, or just the one you need:

- **Profile.** Paste your website text, or describe your business. You get an ideal customer profile and a search plan: where to look, 8 phrases to type, and what to write down for each real prospect.
- **Emails.** Paste real prospects, each with one fact you actually saw and the page where you saw it. You get one short email per prospect, marked DRAFT, NOT SENT.
- **Follow-ups.** You get 2 follow-up drafts per prospect and a small table of send days, with a stop rule.
- **Check my own email.** Paste an email you wrote. The Checker shows what it would change and why.

No code. No install. No account. About one minute to set up.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What it will not do

- It will not invent customers, companies, people or email addresses. It cannot look anyone up. If it names an example, it is a type, such as "a dental office with two locations", not a name.
- It will not guess an email address. It only uses addresses you paste.
- It will not make up a fact about a prospect, or a result, number or promise about you. If you ask it to, it says no and offers the honest version.
- It will not send anything. You read each draft and send it yourself.
- It will not write an email without your real name, a mailing address and an opt-out line.

## The desk

- **Desk**: the only role that talks to you. Asks short questions and hands you the drafts.
- **Profiler**: writes the ideal customer profile and the search plan.
- **Writer**: writes the first emails and follow-ups.
- **Checker**: before you see any email, checks it with 6 questions: facts from what you pasted, claims from your own text, a true subject line, your name and address and opt-out, only an address you pasted, no hype style.

It is one AI playing these roles in one chat, not separate AIs.

## How to use it: 3 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in your AI app, paste, and press enter. It replies that the desk is ready.
3. **Work through it.** Paste your website text. Use the search phrases yourself and write down a few real prospects, each with one fact and the page you saw it on. Paste them in, give your name, mailing address and opt-out line, and read the drafts. Say "follow-ups" for the 2 step plan. Send each email yourself.

Commands any time: "profile", "emails", "follow-ups", "check this", "start over".

## What it looks like

This example is made up, to show the shape. North Fork Books and Priya Nair are not real.

You paste: "North Fork Books. Bookkeeping for small restaurants and cafes. We do the monthly books, sales tax filings and payroll reports... Flat monthly fee. Owner-run places with 1 to 3 locations in Oregon."

You get a profile, then a search plan with phrases such as "family owned restaurant [city] Oregon" and "second location now open restaurant Oregon". You search, find a cafe, and paste: "Priya Nair, owner, Salt & Ladle Cafe. I saw on their About page that they opened a second location in Salem this fall." You get:

```text
DRAFT, NOT SENT
To: (the address you pasted)
Subject: Bookkeeping for Salt & Ladle Cafe

Hi Priya,

I saw on your site that Salt & Ladle Cafe opened a second location in Salem this fall. I run North Fork Books, and we do the monthly books and payroll reports for owner-run restaurants and cafes in Oregon, so owners can stop doing them on Sunday nights. We charge a flat monthly fee. Would you be open to a 15 minute call, or a short reply, to see if this would help?

Dana Reyes
North Fork Books
400 Example Street, Suite 2, Portland, OR 97200
Reply STOP and I will not email you again.

Checker: PASS. The fact comes from your note. Address and opt-out line are the ones you gave.
```

Every fact in that email came from what the person pasted. The full test run is in [test-runs/anthropic-flow.txt](test-runs/anthropic-flow.txt).

## Pick your version

| Version | Best for | Extra | File |
|---|---|---|---|
| Main | Any business that sells to businesses | The four jobs above | [PASTE.md](PASTE.md) |
| Local service business | A plumber, cleaner, landscaper, accountant, or anyone serving one area | Place comes first. Leans on maps, local directories and the chamber of commerce. Suggests businesses and property managers, not private people | [variants/local-service-business.md](variants/local-service-business.md) |
| Freelancer or consultant | A writer, designer, developer, coach or consultant | Profile names the job title that buys, not a person. The first email leads with one thing you saw on their public work | [variants/freelancer.md](variants/freelancer.md) |

Use one version per chat.

## Where the idea comes from

This package was inspired by an X post from Alex Cherny (@fxthysq) that promotes Explee (explee.com), which describes itself as "Your 24/7 Outreach Agent": "AI finds your ideal customers, writes personalized emails, and handles follow-ups". The post read: "Explee agents as your sales managers. site in, they go get clients. $30 free". We read it on Dec 9, 2026. It is a paid product ad.

We have not used Explee and cannot say how well it works. This package is our free plain-chat version of the drafting part of that idea. It is not a copy of Explee, it is not affiliated with Explee or Alex Cherny, and neither has reviewed or endorsed it. It does less on purpose: it does not find real people for you, and it does not send. You do those two steps, so you stay in charge of who gets contacted and what goes out under your name.

## Honest limits

- It cannot search the web or look up real people. You find prospects yourself and paste what you find. If an AI app has its own web search turned on, still check every fact before you paste it.
- The Checker is the same AI checking its own drafts. It catches a lot, not everything. Read every email before you send it.
- Email rules: we built in the basic United States rules for commercial email (the CAN-SPAM Act): a true sender and subject line, a physical mailing address, and an easy opt-out that you honor. Other countries, and some kinds of recipients, have stricter rules. This is not legal advice. You are responsible for what you send and for honoring opt-outs.
- A well written email does not mean anyone replies. We did not measure replies, and we make no promise about results.
- Do not paste anything private about a prospect, and keep passwords and payment details out of the chat. Anything you paste goes to that AI company under their terms.
- We tested it through the API on one model, claude-sonnet-5-5, with invented businesses and prospects. We did not test it on OpenAI, Google or xAI models, or inside the ChatGPT, Claude, Grok or Gemini apps. The apps add their own instructions, so results there can differ a little.

## Test

See [TEST.md](TEST.md) for how we checked it.

## License

MIT. See [LICENSE](LICENSE). Free to use, copy, change and share.
