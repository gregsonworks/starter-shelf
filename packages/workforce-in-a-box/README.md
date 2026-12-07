# Workforce in a Box

One paste that turns any AI chat into a small team that works for you.

You paste one block of text into ChatGPT, Claude, Grok, Gemini or any other AI chat. From then on, the AI works as a team of four roles:

- **Manager**: the one you talk to. Plans the work and brings you the finished result.
- **Researcher**: gathers facts and marks each one as known, from a source, or a guess.
- **Maker**: does the work: writes, plans, drafts, organizes.
- **Checker**: grades the work against a 5 question quality check and sends it back if it is weak.

No code. No install. No account beyond the AI chat you already use. It takes about one minute.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What it does

Most people ask an AI one question and get one answer, and the AI never checks its own work. Workforce in a Box changes how the chat behaves:

- It plans before it works, so you see what it is going to do.
- It shows the hand-offs between roles, so you can see where a weak spot came from.
- A Checker grades the result before you get it, and sends it back once if it fails.
- It marks guesses, so you know what to double check.
- It never claims it sent, posted, bought or deleted anything. You stay in charge of anything that leaves the chat.
- A "daily" command turns it into a simple day planner: top 3, team plan, and what needs your yes.

## How to use it: 3 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in your AI app, paste, and press enter.
3. **Tell it what you need.** It replies that your workforce is ready. Now type your task in plain words, for example: "Help me write a polite reply to a customer who wants a refund."

That is it. You can use "show team", "redo as [role]", "shorter", "daily" and "wrap up" any time.

**Tip:** for a project you come back to, paste it into a saved space if your AI app has one (for example a ChatGPT Project, a Claude Project, or Grok's custom instructions). Then you do not have to paste it again.

## Pick your version

| Version | Best for | File |
|---|---|---|
| Main | Anything: planning, writing, decisions, organizing | [PASTE.md](PASTE.md) |
| Small business | Shops, trades, clinics, restaurants, owners | [variants/small-business.md](variants/small-business.md) |
| Solo creator | Videos, posts, newsletters, podcasts | [variants/solo-creator.md](variants/solo-creator.md) |
| Job seeker | Finding jobs, tailoring a resume, interview practice | [variants/job-seeker.md](variants/job-seeker.md) |

Use one version per chat.

## Example session

This is a shortened version of a real test run (claude-sonnet-5-5, Dec 7, 2026). Your AI's wording will be a little different. The full transcript is in [test-runs/anthropic-main-3.txt](test-runs/anthropic-main-3.txt).

> **You:** *(paste the block from PASTE.md)*
>
> **AI:** [Manager] Your workforce is ready: Manager, Researcher, Maker, Checker. What should we work on first? You can also say "daily" to plan your day.
>
> **You:** I run a small dog walking business. Help me write a short, friendly message to past customers offering a holiday discount: 15% off, December 20 to January 2.
>
> **AI:** [Manager] Plan: a short, friendly holiday discount message for past customers. Maker writes it, Checker grades it. The Researcher is skipped because you gave me all the facts needed.
>
> [Maker] Draft written.
> HAND-OFF to [Checker]: Draft ready for the 5 question check.
>
> [Checker] a. Does what was asked: PASS. b. Made-up facts: PASS. The first draft said spots fill up fast, which I can't know, so that line is removed. c. Clear to use: PASS. d. Short: PASS. e. Needs your yes: PASS. You send it, so it needs your yes first.
>
> [Manager] Delivery. Finished message:
>
> Hi [First name],
>
> It's [Your name] from [Business name]. Thank you for trusting me with [Dog's name].
>
> For the holidays, I'm offering 15% off dog walks from December 20 to January 2.
>
> To book, just reply to this message or call me at [phone number].
>
> Happy holidays to you and [Dog's name]!
>
> Note: Checked: it matches your offer and has no invented facts. Guess: I assumed the discount applies to walks that happen between December 20 and January 2. Needs your yes: nothing has been sent. Please read it, fill in the blanks, and send it yourself.
>
> Optional questions: 1. Does the 15% apply to walks taking place in those dates, or to bookings made in them? 2. How should customers book? 3. Do you want a "book by" date added?

## Honest limits

- It is one AI playing several roles in one chat, not several separate AIs. The value is the structure: plan, hand-offs, a strict check, and you holding the yes.
- It cannot send email, post, or buy anything by itself. It prepares things for you.
- It can still be wrong. That is why the Researcher marks guesses and the Checker looks for made-up facts. Double check anything important.
- In a very long chat, an AI can drift. If it stops using the role labels, paste the block again or start a new chat.

## Test

See [TEST.md](TEST.md) for how we checked it.

## License

MIT. See [LICENSE](LICENSE). Free to use, copy, change and share.
