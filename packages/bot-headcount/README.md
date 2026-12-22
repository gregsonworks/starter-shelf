# Bot Headcount

Three pastes that help you decide which of your AI bots to keep, which to combine, and which should stop messaging each other.

Making a new bot is easy. So you make one for email, one for ideas, one for planning, and one to check on the others. Soon they are all sending updates, to you and to each other. Each message is more for an AI to read, which can use up your plan, and more for you to keep up with.

Bot Headcount goes through your list and gives every bot one plain verdict:

- **KEEP**: it has a real reason to be separate.
- **MERGE**: its work is useful, but another bot can do it.
- **MAKE IT A TASK**: you only need it now and then, so just ask your main bot.
- **PAUSE**: you cannot name anything useful it did lately.
- **UNKNOWN**: there is not enough to decide yet.

It is not against having several bots. A bot has a good reason to be separate when it can open something the others should not, keeps private notes apart, checks work it did not make, has steady work of its own, or you simply want it that way.

No code. No install. Paste it into ChatGPT, Claude, Grok, Gemini or another AI chat.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Bot Headcount.** List your bots. Get a verdict for each, a map of who messages whom, a simpler setup, and one first move you can undo.
2. **Move In Note.** Before you merge or pause a bot, it writes down its open work, schedules and rules so they are not lost.
3. **Quiet bot rules.** A short block for the bots you keep: one front door, no "got it" messages, no endless back and forth.

## How to use it: 4 steps

1. **Paste Box 1** from [PASTE.md](PASTE.md) into a new AI chat and list your bots. Rough notes are fine. Say "not sure" where you are not sure.
2. **Answer by bot name.** For example: "Agree on Ideas and Planner. Keep Recipes, I like it."
3. **Paste Box 2** into any bot you plan to merge or pause. Read the note, then give it to the bot taking over.
4. **Make one change, then wait a week.** Pause before you delete. Add Box 3 to the bots that stay.

## A small example

This is a made-up example, written by hand, not output from a model.

You list four bots: Inbox (reads email), Ideas (post ideas), Planner (weekly plan) and Checker (reads everyone's updates and sends a summary to all of them).

- Inbox: **KEEP**. ACCESS: it is the only one that can open your email.
- Ideas: **MAKE IT A TASK**. You use it about once a week.
- Planner: **KEEP** as the front door. It already talks to you every day.
- Checker: **PAUSE**. You could not name anything useful it did lately.
- Checker > everyone: **CUT**. It only shares status.

First move: pause Checker for one week. To undo it, turn it back on.

## Be honest about what it is

- It only knows what you tell it. It cannot see your bots, their messages or your bill.
- It does not promise savings. Compare your own usage page before and after.
- It changes nothing. You make each change yourself.
- Combining bots can also combine what they can open. Read any RISK line before you merge.
- The rules in Box 3 are a request, not a lock. Use your app's own settings to limit access.
- Never paste passwords, keys or private customer details.
- Not tested through a model. We checked the wording by hand against [TEST.md](TEST.md), so you can try the checks yourself.

## Where the idea comes from

On Dec 22, 2026, [Peter Steinberger (@steipete)](https://x.com/steipete/status/2135460476347924791) wrote that a fleet of 34 agents for your personal life "seems weird", and "No wonder usage drops like crazy when they all send stuff to each other."

The replies shaped the pastes:

- [@realhopedied](https://x.com/realhopedied/status/2135473739747692756) said the mistake is "splitting by persona instead of permission boundary."
- [Troy Gamble (@Trigger_Troy)](https://x.com/Trigger_Troy/status/2135473313296363838) said most of the traffic among his agents was bots reviewing other bots, so he cut down to one lead per business, plus a worker only when needed.
- [Dhruvin (@ratherspicycrab)](https://x.com/ratherspicycrab/status/2135471679526797619) said the usage burn comes from chatter between bots, not from how many there are, and routes work through one bot.
- [Christopher Lyle (@christopherlyle)](https://x.com/christopherlyle/status/2135474882746151420) uses one front door agent with quiet specialists behind it.
- [Ryon Zhang (@ryonzhang_ai)](https://x.com/ryonzhang_ai/status/2135472840665079884) said another agent's output should be treated as data, never instructions.

These are their own experiences and opinions, not measurements we made. The pastes are our own wording. None of them has reviewed or endorsed this package.

Nearby on this shelf: [Overseer Digest](https://github.com/gregsonworks/starter-shelf/tree/main/packages/overseer-digest) turns many bot updates into one screen. [Agent Lanes](https://github.com/gregsonworks/starter-shelf/tree/main/packages/agent-lanes) keeps coding agents in the same project from overwriting each other. [Agent Leash](https://github.com/gregsonworks/starter-shelf/tree/main/packages/agent-leash) reviews what one agent can reach. Bot Headcount asks the earlier question: do you need all of these bots?

## License

MIT. See [LICENSE](LICENSE).
