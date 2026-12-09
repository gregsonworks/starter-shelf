# Carry Page

One paste that writes a short page you carry from one AI chat to another, so you do not re-explain who you are, what you are working on, and where the job stopped.

You start something in one chat. Then you open a new chat, or a different AI, and you explain it all again. The next chat does not know the decisions you already made, or where you stopped.

Carry Page writes that down as one page. You copy the page. You paste it at the start of the next chat. That chat reads the page first.

The page stays marked **DRAFT** until you say **KEEP**. You check it before you carry it.

You paste one block of text into ChatGPT, Claude, Grok, Gemini or any other AI chat. Then you do one of three things:

- **Make a page.** Tell it who you are and what you are working on, or paste notes you already have.
- **Update a page.** Paste an old carry page and what changed. It shows what it would add, what it would change, and what it would leave as is. It does not rewrite the page until you pick.
- **Pick up from a page.** Paste a carry page and the task you want to continue. It restates where things stand, then does the next step. It does not redo work the page says is done.

No code. No install. No Obsidian folder. About one minute to set up.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## Where the idea comes from

This package is built on an idea from timour kosters (@timourxyz). On Dec 8, 2026 he published an X article, ["How to Run Every Frontier AI Off One Shared Brain (ChatGPT + Dots, Claude Code, Gemini 4 Neon, Grok)"](https://x.com/timourxyz/status/2130449347229921725). He keeps one plain set of notes that every AI can read, so trying a new model does not mean explaining his work again. The notes live outside any one lab's chat history. When we read the post on Dec 9, 2026, in the morning (America/Phoenix), it showed 113 likes and 185 bookmarks.

We took the idea, not his words. His setup is a local Obsidian vault, with folders, a shared rules file and Git as the undo button. This package is the plain-chat version. It does not install a vault. It writes one page in the chat, and you copy that page yourself.

A smaller pattern in the same window is the handoff note: before a session ends, write down what done means, where it stopped, what failed, and the next step. Posts: [Rish (@rishflips)](https://x.com/rishflips/status/2130580488758907081) and [vibekaizen](https://x.com/vibekaizen/status/2130414621416645067). The one-job variant is our plain-chat version of that note.

timour kosters, Rish and vibekaizen have not reviewed or endorsed this package.

## Who is on the desk

- **Desk**: the only role that talks to you. Asks short questions, and brings you the page.
- **Page Writer**: writes the page from what you said, in your words where it can.
- **Checker**: before you see the page, checks that nothing was invented, that secrets were left off, and that the status is right.

It is one AI playing these roles in one chat, not three separate AIs.

## How to use it: 3 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in your AI app, paste, and press enter. It replies that the desk is ready.
3. **Tell it where you are.** Say who you are and what you are working on, or paste notes. When the page looks right, say **KEEP**. Copy the page it prints. Paste that page at the start of your next chat, in this AI or another one.

Commands you can use any time: "make a page", "update this page", "continue", "KEEP", "start over".

## What a page looks like

This example is made up, to show the shape.

```text
CARRY PAGE
Status: DRAFT
Last updated: (date not given)

Who I am:
I run a small bakery. I write the weekly customer email myself.

Working on now:
The December pre-order email.

Where the current job stopped:
- Done means: a draft I can send, with the pickup dates and the price.
- Stopped at: the opening is written. The pickup dates are not in yet.
- Next step: add the two pickup dates I already chose.

Decisions already made:
- (date not given) Pickup is Saturday only. No Sunday pickup.

Open threads:
- Whether to mention the new cake flavor. Not decided.

How I want you to write:
Short sentences. No sales words.

Rules for the next chat:
- Use this page. Do not ask me to repeat what is already here.
- Do not send, post, pay or delete anything without my yes.
- If something here conflicts with what I say now, ask me.
```

## Pick your version

| Version | Best for | Extra | File |
|---|---|---|---|
| Main | Carrying who you are, your current work and where a job stopped | The page shape above | [PASTE.md](PASTE.md) |
| Small business | A business owner moving between chats | Adds Customers and offers, and What is waiting on me | [variants/small-business.md](variants/small-business.md) |
| One job | One piece of work that stopped in the middle | A five line handoff note: done means, where it stopped, what was decided, what failed, next step | [variants/one-job.md](variants/one-job.md) |

Use one version per chat.

If you want an agent that can run scripts to set up a memory folder, a first skill and an eval, see the [agent-brain skill](../../skills/agent-brain/). Carry Page is the smaller step: one page, in a plain chat, that you copy yourself.

If you want a reusable rule from one correction, see [Skill Card](../skill-card/). A skill card is how you want a kind of task done. A carry page is where things stand right now.

## Honest limits

- It only knows what you paste or tell it. It cannot see your other chats or your files.
- It does not save the page anywhere. When you say KEEP, it prints the page. You copy it and keep it.
- It can still add a line you did not say. Read the page before you say KEEP.
- A page helps the next chat start from where you stopped. It does not train the model, and a long chat can still drift.
- Keep passwords, keys and payment details off the page. Anything you paste into an AI chat goes to that company under their terms.
- We tested it through the API, not inside the ChatGPT, Claude, Grok or Gemini apps. Those apps add their own instructions, so results there can differ a little.

## Test

See [TEST.md](TEST.md) for how we checked it.

## License

MIT. See [LICENSE](LICENSE). Free to use, copy, change and share.
