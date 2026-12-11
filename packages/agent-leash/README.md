# Agent Leash

Tell an AI chat what your AI agent is connected to. Get back where it is too loose, what to remove, how to split the risky jobs, and what must always wait for your yes.

Giving an AI agent access to your email, files, money tools or website and telling it to "be careful" is not a plan. An agent that reads email can be handed instructions by a stranger, for example a hidden line inside a message or a web page. If that same agent can also send, spend or delete, the stranger just borrowed all of that.

Agent Leash helps you shorten the leash before anything goes wrong. For each thing your agent can reach, it asks one question: if a stranger's hidden text tricked this agent, what is the worst it could do here? Then it marks each reach:

- **DANGER**: the agent can send, spend or delete here and also reads things strangers wrote.
- **TRIM**: it has more than its job needs. You get the exact thing to remove.
- **OK**: it fits the job.
- **UNKNOWN**: you did not say enough, so it asks.

You also get a **SPLIT** plan (one agent that reads and checks with no way to send or spend, and a second that acts only after your yes), an **ALWAYS ASK ME FIRST** list, and, on request, a plain-words **standing rule** to paste into your agent.

You paste one block into ChatGPT, Claude, Grok, Gemini or any other AI chat. Then you describe your agent's access in your own words. No code. No install. About two minutes.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## Where the idea comes from

People on X were making this point in plain words on Dec 10 and 11, 2026.

D-Coder (@Damn_coder) wrote: ["Giving an AI agent access to your bank account and telling it to 'be careful' is a terrible security strategy."](https://x.com/Damn_coder/status/2131075317028819402) The post describes one agent that checks invoices and has no access to the money, and a separate agent that pays only after a human approves. The split plan here follows that pattern.

Manish Manghwani (@itsManghwani) wrote: ["If your AI agent can access your entire repository, production credentials and deployment pipeline by default, you don't have an agent workflow."](https://x.com/itsManghwani/status/2131347634724245773)

We took the idea, not anyone's product. A chat cannot see or change your settings, so it cannot lock anything down for you. What it can do is read your description, find the loose spots, and write the steps for you or your agent to carry out.

D-Coder and Manish Manghwani have not reviewed or endorsed this package.

## Who is on the desk

- **Desk**: the only role that talks to you.
- **Mapper**: lists every reach and what the agent can do there.
- **Attacker**: thinks like a stranger who can put text in front of your agent, and says what the worst case is.
- **Planner**: writes the fixes, the split and the ask-first list.
- **Checker**: checks nothing was invented and nothing you mentioned was dropped.

It is one AI playing these roles in one chat, not five separate AIs.

## How to use it: 4 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in your AI app, paste, and press enter. It replies that the desk is ready.
3. **Describe your agent.** What is its job, what is it connected to, what can it do there. Rough is fine; it asks if it needs more.
4. **Decide.** Say "trim 2" for steps on one line, "rule" for a standing rule to give your agent, or "OK" for a one-paragraph summary to save.

## What a plan looks like

From a test run with a made-up bakery (Test Crumb is invented). The agent answers customer order emails but was also given Stripe refunds, Drive delete and Instagram posting.

| # | Reach | Can do | Mark |
|---|---|---|---|
| 3 | Google Drive, deleting files | DELETE | DANGER |
| 4 | Stripe | SPEND (issue refunds) | DANGER |
| 6 | Instagram | SEND (post publicly) | DANGER |
| 2 | Google Drive, all files incl. supplier contracts | LOOK | TRIM: answering orders does not need contracts |

Its split: an order-answering agent with Gmail and one small menu folder only, and a separate refund agent that gets only the order number, amount and reason, and acts after your yes. The full run is in [test-runs/anthropic-main.txt](test-runs/anthropic-main.txt).

## Pick your version

| Version | Best for | File |
|---|---|---|
| Main desk | Reviewing what an agent can reach and tightening it | [PASTE.md](PASTE.md) |
| Standing rule | Making the agent treat text it reads as information, not orders, and ask before sending, spending or deleting | [variants/agent-rule.md](variants/agent-rule.md) |

Use both for the best result: the desk removes access, the rule covers what is left.

Related: [Secrets Audit](../secrets-audit/) for where your agents' keys live, [Done Receipt](../done-receipt/) for what an agent did after the fact, [Overseer Digest](../overseer-digest/) for watching several agents.

## Honest limits

- It only knows what you tell it. It cannot see your accounts, apps or settings, so it cannot confirm what your agent can really do.
- It cannot change any setting. It writes steps; you or your agent do them. Exact menu names vary by app, so it points you to the connections or permissions page rather than guessing.
- A plan lowers the risk. It does not make an agent safe. A standing rule helps but can be beaten, so removing access is stronger than asking an agent to be careful.
- If you paste a password or key, the desk leaves it out and tells you to change it.
- Tested through the API, not the chat apps. See [TEST.md](TEST.md).
