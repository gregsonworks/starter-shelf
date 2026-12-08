# Skill Card

One paste that turns a correction you made, or a task you keep explaining, into a skill card you can paste into your next chat.

You fix the same thing again and again. The email is too long. The reply promises a date you did not agree to. The summary skips the price. Next chat, you explain it again.

Skill Card catches that fix once and writes it down as a short card. The card stays marked **PROPOSED** until you say **KEEP**. A fix you meant for one time does not become a rule for every time.

You paste one block of text into ChatGPT, Claude, Grok, Gemini or any other AI chat. Then you do one of three things:

- **Card from a correction.** Paste what you asked for, what you got, and what you changed.
- **Card from a task you repeat.** Describe the task and how you want it done.
- **Update a card.** Paste an old card and a new correction. It shows what it would add, what it would change, and what it would leave as is. It does not rewrite the card until you pick.

No code. No install. About one minute to set up.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## Where the idea comes from

This package is built on an idea from Garry Tan (@garrytan). On Dec 8, 2026 he posted that his favorite word to his agents is "skillify": if he wants an agent to do something better, it remembers that in its skill file and does it that way from then on. He called this in-context learning, and said a plain user of AI can use it far more. Post: [x.com/garrytan/status/2130360804856004849](https://x.com/garrytan/status/2130360804856004849). When we read it on Dec 8, 2026, in the afternoon (America/Phoenix), it showed 158 likes and 108 bookmarks.

We took the idea, not his words. The paste, the card layout and the review step are ours.

A reply under that post warned that a one-off correction can quietly become a permanent rule. That is why every card here starts as PROPOSED, and why the desk asks whether a fix is for every time or only this once.

Garry Tan has not reviewed or endorsed this package.

This is the plain-chat version. It does not install a skill file into an agent. You copy the card and paste it yourself.

## Who is on the desk

- **Desk**: the only role that talks to you. Asks whether a fix is for every time or only this once, and brings you the card.
- **Card Writer**: writes the card from what you pasted, in your words where it can.
- **Checker**: before you see the card, checks that nothing was invented, that the status is right, and that a one-time fix was left off.

It is one AI playing these roles in one chat, not three separate AIs.

## How to use it: 3 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in your AI app, paste, and press enter. It replies that the desk is ready.
3. **Give it a fix.** Paste a correction, or describe a task you keep explaining. When the card looks right, say **KEEP**. Copy the card it prints, and paste that card at the start of your next chat.

Commands you can use any time: "make a card", "update this card", "every time", "only this once", "KEEP", "start over".

## What a card looks like

This example is made up, to show the shape.

```text
SKILL CARD: Client email length
Status: PROPOSED

When to use:
When I ask for a client email.

What you give it:
My notes, and who the email is for.

Steps:
1. Write the email in 5 sentences or fewer.
2. Put the ask in the first two sentences.

Checks before handing back:
- [ ] Is it 5 sentences or fewer?
- [ ] Is the ask near the top?

Do not:
- Do not add a paragraph of background.

Corrections log:
- (date not given) I cut a 4 paragraph draft down to 5 sentences.
```

## Pick your version

| Version | Best for | Extra | File |
|---|---|---|---|
| Main | Any task you keep explaining or correcting | The card shape above | [PASTE.md](PASTE.md) |
| Writing | Emails, posts and newsletters you keep fixing | Adds Voice, Length, and Words to avoid | [variants/writing.md](variants/writing.md) |
| Client replies | Replies to clients or customers | Adds what must be true before you hand the draft over. Drafts only. It does not send | [variants/client-replies.md](variants/client-replies.md) |

Use one version per chat.

If you want a full memory folder, a first skill and an eval set up by an agent that can run scripts, see the [agent-brain skill](../../skills/agent-brain/). Skill Card is the smaller step: one card, from one fix, in a plain chat.

## Honest limits

- It only knows what you paste. It cannot see your other chats or your files.
- It does not save the card anywhere. When you say KEEP, it prints the card. You copy it and keep it.
- It can still add a step you did not mean. Read the card before you say KEEP.
- A card helps the next chat follow your fix. It does not train the model, and a long chat can still drift.
- We tested it through the API, not inside the ChatGPT, Claude, Grok or Gemini apps. Those apps add their own instructions, so results there can differ a little.

## Test

See [TEST.md](TEST.md) for how we checked it.

## License

MIT. See [LICENSE](LICENSE). Free to use, copy, change and share.
