# Done Receipt

When your AI agent says "Done", this gives you one screen: exactly what changed, how sure we are of each item, and how to undo it.

AI agents often finish with a cheerful "Done! Everything looks great." That tells you almost nothing. Did it change the two things you asked for, or five? Did it touch the page you told it to leave alone? Did it send something to your customers? Can you get the old version back?

Done Receipt takes what the agent said and turns it into a receipt. Every action gets a mark:

- **SHOWN**: what you pasted includes proof, such as before and after text or a list of files.
- **CLAIMED**: the agent says it did it, but nothing pasted proves it.
- **MISSING**: you asked for it, and the agent never said it did it or why not.
- **UNCLEAR**: the agent's words could mean more than one thing. The desk tells you both readings.

Each change also gets an undo mark: **UNDO** (a way back is in what you pasted), **UNDO?** (a way back probably exists, such as version history, but it is not confirmed) or **CAN'T UNDO** (email sent, payment made, post published, file deleted with no copy). The things that can't be undone are listed first, with a warning sign.

You paste one block into ChatGPT, Claude, Grok, Gemini or any other AI chat. Then you paste what your agent said. No code. No install. About one minute.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## Where the idea comes from

Two people on X described this need in plain words in early December 2026.

Viktor Berthelius (@berthelius) wrote on Dec 7, 2026: ["A software feature I would pay for: after an AI agent says 'Done', show me exactly what changed. One screen. With an undo button."](https://x.com/berthelius/status/2129879531062198331)

GreatMirror (@Great_Mirror) wrote on Dec 5, 2026: ["I'd pay for an AI agent that could answer 'What did you change while I was out?' ..."](https://x.com/Great_Mirror/status/2129425599546446234)

We took the need, not anyone's product. A chat can't see your files, so it can't undo anything for you. What it can do is read what the agent told you, mark what is proven and what is only claimed, and write the undo steps. The second paste (the standing rule) asks the agent itself to keep a copy of what it changes, so the undo steps are real.

Viktor Berthelius and GreatMirror have not reviewed or endorsed this package.

## Who is on the desk

- **Desk**: the only role that talks to you. Asks short questions and brings you the receipt.
- **Reader**: pulls out every action the agent says it took, one per line.
- **Matcher**: compares those actions with what you asked for, and flags what you asked for that the agent never mentioned.
- **Checker**: before you see the receipt, checks that nothing was invented and nothing is marked SHOWN without proof.

It is one AI playing these roles in one chat, not four separate AIs.

## How to use it: 4 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in your AI app, paste, and press enter. It replies that the desk is ready.
3. **Paste what your agent said.** Add what you asked it to do if you have it, and any list or log it gave you. You get the receipt.
4. **Decide.** Say "undo 3" for the steps to reverse one action, "undo all" for everything, or "ask agent" for a short message you can send back to your agent asking for proof of every CLAIMED and MISSING line. Say "OK" when you accept the receipt.

Commands you can use any time: "OK", "undo 3", "undo all", "ask agent", "start over".

## What a receipt looks like

This is from a test run with a made-up job. Rosa's Grooming and everything in it are invented.

| # | What changed | Where | Before | After | Mark | Undo |
|---|---|---|---|---|---|---|
| 1 | Email sent to your customer list (you did not ask for this) | not in what you pasted | n/a | not in what you pasted | CLAIMED | CAN'T UNDO |
| 2 | Opening hours typo fixed | hours.html | "Satruday" | "Saturday" | CLAIMED | UNDO? look for version history |
| 5 | "Tidied a few other things" | not in what you pasted | not in what you pasted | not in what you pasted | UNCLEAR: harmless clean-up, or changes to pages you never asked about, possibly the booking page | UNDO? can't plan a way back yet |

The full run is in [test-runs/anthropic-main.txt](test-runs/anthropic-main.txt).

## Pick your version

| Version | Best for | File |
|---|---|---|
| Main desk | Checking what an agent did after the fact | [PASTE.md](PASTE.md) |
| Standing rule | Making the agent give a receipt every time, and keep a copy of the old version before it changes anything | [variants/agent-rule.md](variants/agent-rule.md) |

Use the desk and the rule together for the best result: the rule makes the agent save the old version, and the desk checks what it says.

If you want the agent's notes checked for out-of-date facts, see [Memory Sweep](../memory-sweep/). For turning one correction into a reusable rule, see [Skill Card](../skill-card/).

## Honest limits

- It only knows what you paste. It cannot see your files, accounts or apps, so it cannot confirm the agent really did anything. CLAIMED means exactly that.
- It cannot undo anything. It writes steps; you or your agent do them.
- A cheerful agent that tells you nothing specific gets a receipt that says so. That is the point.
- If you paste a password or key, the desk leaves it out of the receipt and tells you to change it.
- Tested through the API, not the chat apps. See [TEST.md](TEST.md).

## License

MIT. See [LICENSE](LICENSE).
