# Handoff Envelope

One AI (or one chat) did half the job. Now another AI, a fresh chat or a teammate's AI has to pick it up. Today that means copying notes by hand, and things get lost: what was already decided, what was tried and failed, what you said not to touch.

Handoff Envelope is one paste for any AI chat. It does two jobs:

- **Pack.** You paste the working chat or notes. It writes one envelope with fixed headings: the goal, what is done (with evidence), what is not, the decisions and who made them, what failed, the limits you set, and the single safe first move.
- **Unpack.** In the receiving chat you paste the envelope. The AI does not start working. It says the goal, the limits and the first move back to you in its own words, points out gaps and contradictions, and waits for your "go".

There is also a **check** mode: paste an envelope someone else wrote and it grades whether a stranger could pick the job up from it.

## What makes it different from a summary

- Every line is tagged **[SAW]** (it is in your pasted material), **[TOLD]** (you said it) or **[GUESS]** (not checked). The receiver knows what to trust.
- A step marked done needs evidence, or it is flagged.
- Passwords, keys and tokens are left out of the envelope, and you are told so.
- The envelope never grants permission. Sending, deleting, spending and sharing wait in a **NEEDS HUMAN OK** list until you say yes in the receiving chat.
- The first move is always read-only or a question.

No code. No install. About three minutes.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## How to use it: 5 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste in the chat that has the work.** Say **packing**. Paste the working chat or your notes, and say who receives the job.
3. **Copy the envelope** it gives you (one code block).
4. **Open the receiving chat**, paste the same PASTE.md, say **unpacking**, then paste the envelope.
5. **Read its read-back.** If it matches what you meant, say "go".

## Where the idea comes from

People on X keep asking for agents that pass work to each other without a human relaying notes by hand, for example [@AwaitingOurKing](https://x.com/AwaitingOurKing/status/2131474862975619216) asking whether there is a better way than a shared git folder for agents to talk to each other, and [@Quikstin](https://x.com/Quikstin/status/2131689754676888038) writing that the handoff between agents, not the model, is usually the weak point. A shared protocol between agents needs software. This package is the plain-chat part you can use today with nothing installed: a fixed envelope and a read-back habit.

We took the problem, not anyone's text. The people named above have not reviewed or endorsed this package.

## What it will not do

- It does not send anything between chats for you. You copy and paste the envelope.
- It cannot see files, accounts or other apps. It only knows what you paste.
- It does not prove the receiver understood. The read-back lets you check.

## Tested?

Yes, through the API on made-up notes (a bakery's cookie plan, and a deliberately broken envelope). See [TEST.md](TEST.md) and the [test-runs](test-runs/) folder. A chat app can behave a little differently.

MIT licensed. See [LICENSE](LICENSE).
