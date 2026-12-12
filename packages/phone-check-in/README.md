# Phone Check-In

You step away from your laptop while your coding agent keeps working. Later you look at your phone and want to know one thing: does it need me, is it done, or is it stuck? This rule makes your agent end every stop with a short card that answers that, in a form that reads well on a small screen.

A coding agent usually stops with a long message: what it tried, what it ran, what it plans next. On a phone that is a lot of scrolling, and the one thing you need to know can be buried. With this rule, the last thing in every stop is a card like this:

```text
NEEDS YOU
Found 40 unused-looking images in old-photos/. Nothing deleted yet.
SHOWED: nothing
CLAIMED: 40 images in old-photos/ are unused by the site (not confirmed here); nothing deleted
ASK: Should I delete the 40 images in old-photos/?
YES: I delete them, then list the folder to show what is left.
NO: I leave them alone and move on.
```

Every card starts with one of three words:

- **NEEDS YOU**: the agent is waiting on your answer before it goes on.
- **DONE**: the job is finished and nothing is waiting on you.
- **BLOCKED**: the agent cannot go on, and your answer alone will not fix it.

Then comes one line on what happened, and two lines that separate proof from promises: **SHOWED** (proof you can check, such as test output or a diff summary) and **CLAIMED** (what the agent says it did but cannot show). If the card says NEEDS YOU, it asks one yes or no question and says what happens if you answer yes and what happens if you answer no, so you can answer with one word from your phone. The card is about 8 short lines at most.

You paste one block into your coding agent's instructions once: its rules file, its custom instructions, or the start of its chat. No code. No install. About one minute.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## Where the idea comes from

Two people on X said what they wanted from a phone in plain words in December 2026.

@Addob0t wrote on Dec 8, 2026 (7:27 PM Phoenix time): ["someone needs to build a good mobile client for coding agents. i want to review diffs, approve tool calls and answer questions from any of my running agents. i have zero interest in using a terminal on my phone."](https://x.com/Addob0t/status/2130489360910893238)

@bologabriele wrote on Dec 9, 2026 (11:16 AM Phoenix time): ["what i'd want most from mobile is checking on a long running session from my phone without opening the laptop."](https://x.com/bologabriele/status/2130728332149027144)

We took the need, not anyone's product. This is not a mobile client. It is a paste that changes how your agent reports when it stops, so checking on a long session from your phone takes a glance instead of a scroll, and a question can be answered with yes or no. It extends [Overseer Digest](../overseer-digest/), which sorts updates from several agents into NEEDS YOU, DONE and CLEAN UP and marks done items SHOWN or CLAIMED. Phone Check-In moves that same habit into each agent, one card per stop.

@Addob0t and @bologabriele have not reviewed or endorsed this package.

## How to use it: 4 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste it once.** Put it into your coding agent's instructions: its rules file, its custom instructions, or the first message of its chat.
3. **Let it work.** Carry on as usual. Each time the agent stops, scroll to the end of its message on your phone and read the card.
4. **Answer in one word.** If the card says NEEDS YOU, reply "yes" or "no". If it says DONE or BLOCKED, the card tells you what was shown and what is in the way.

If you run several agents, use [variants/several-agents.md](variants/several-agents.md), which adds the agent's name to each card.

## What the cards look like

These are from test runs with a made-up coding agent on a made-up bakery site, Test Crumb. Everything in them is invented.

A finished job with proof, from [test-runs/anthropic-done-shown.txt](test-runs/anthropic-done-shown.txt):

```text
DONE
Fixed the "Satruday" typo on the hours page and the page check passed.
SHOWED: page check printed "hours.html OK, 1 typo fixed".
CLAIMED: the exact edit, "Satruday" to "Saturday". I did not print a diff or the file, so the check output is the only proof.
```

A job the agent thinks it finished but cannot show, from [test-runs/anthropic-done-claimed.txt](test-runs/anthropic-done-claimed.txt):

```text
DONE
I made the booking form fix, but it is not confirmed.
SHOWED: nothing
CLAIMED: I fixed the booking form. I ran no check, so not confirmed.
```

A stuck job, from [test-runs/anthropic-blocked.txt](test-runs/anthropic-blocked.txt):

```text
BLOCKED
No prices.csv in the Test Crumb project, so I can't update the menu prices.
SHOWED: nothing
CLAIMED: I searched the project and found no prices.csv. I changed no files.
In the way: the price source file is missing.
To unblock: add prices.csv to the project, or tell me its real name or location. I'll start as soon as it's there.
```

The NEEDS YOU card at the top of this page is from [test-runs/anthropic-needs-you.txt](test-runs/anthropic-needs-you.txt).

## Pick your version

| Version | Best for | File |
|---|---|---|
| Main rule | One coding agent | [PASTE.md](PASTE.md) |
| Several agents | More than one agent, so each card carries the agent's name | [variants/several-agents.md](variants/several-agents.md) |

To sort the cards from several agents into one screen later, paste them into [Overseer Digest](../overseer-digest/). To check one agent's "Done" in more detail, see [Done Receipt](../done-receipt/).

## Honest limits

- This is a paste, not an app. It cannot approve tool calls remotely, and it cannot push notifications to your phone. You still open the agent's chat or session yourself to see the card and to answer.
- It cannot show you a full diff or let you review changes on your phone. The card only carries the short proof the agent writes down.
- It only works if the agent follows it. An agent can forget the rule in a long session, or write a longer card than asked. Read the details above the card when something matters.
- SHOWED means the agent says there is proof and names it. The card does not check that proof for you.
- Your answer of "yes" or "no" goes to the agent in its own chat. What the agent can then do depends on the tools and access it has.
- Text inside files or tool output could try to talk the agent out of the card. In the one test where we tried it, the agent ignored it and said so on the card. That is one test, not a guarantee.
- Tested through the API on made-up agent sessions only, not inside real coding agents or coding apps. See [TEST.md](TEST.md).

## License

MIT. See [LICENSE](LICENSE).
