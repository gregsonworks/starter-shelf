# Overseer Digest

You run several AI agents, or follow several chat threads. This gives you one screen: what needs you, what is done, and what to clean up. Everything else is dropped.

Each agent writes you a status update. Read five of them and your day is gone. Overseer Digest takes all the updates you paste and hands back one digest with three sections:

- **NEEDS YOU**: only decisions and approvals that only you can make. Each one has the exact question in the agent's own words, the options the agent gave, and the deadline if there is one. Things that can't be taken back (money, messages to other people, deleting, publishing) come first.
- **DONE**: what finished. Every item is marked **SHOWN** (the pasted text includes evidence you can check) or **CLAIMED** (the agent says so and nothing pasted proves it).
- **CLEAN UP**: loose ends. Duplicates (two agents did the same job), conflicts (two updates disagree, both quoted, no winner picked), things left half-done or failed, and anything changed without asking.

If a section is empty it says "nothing". Routine progress, thank-yous and plans on track are dropped, and the digest tells you how many it dropped. You can say "show dropped" to check that nothing important was lost.

You paste one block into ChatGPT, Claude, Grok, Gemini or any other AI chat. Then you paste the latest update from each agent. No code. No install. About one minute.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## Where the idea comes from

Two people on X asked for this in plain words in December 2026.

@teja_der wrote on Dec 9, 2026 (12:42 AM Phoenix time): ["I'd pay for one daily digest: only what needs my decision."](https://x.com/i/status/2130568802085790119) When we read the post on Dec 10, 2026, it showed 36 impressions and 1 like.

@Web3Gen0 wrote on Dec 6, 2026 (5:33 AM Phoenix time), in a reply: ["someone please build an agent that handles all my other agents"](https://x.com/i/status/2129554755513163795)

We took the need, not anyone's product. A chat can't talk to your agents or see what they did, so this is not an agent that manages other agents. It reads what you paste and sorts it, and you stay the one who decides. The standing rule (second paste) asks each of your agents to end its messages with a plain NEEDS YOU, DONE and LEFT OPEN, so the digest has less guessing to do.

@teja_der and @Web3Gen0 have not reviewed or endorsed this package.

## Who is on the desk

- **Desk**: the only role that talks to you.
- **Reader**: reads every update and pulls out each separate point: a question, a finished thing, a problem, a progress note.
- **Sorter**: puts each point in one section, or drops it.
- **Checker**: before you see the digest, checks that nothing was invented, nothing that needs you was dropped, and nothing is marked SHOWN without proof.

It is one AI playing these roles in one chat, not four separate AIs.

## How to use it: 4 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in your AI app, paste, and press enter. It replies that the desk is ready.
3. **Paste your updates.** Paste the latest message from each agent, one after another, with the agent's name above each one if you know it.
4. **Decide.** Answer the NEEDS YOU items with your agents. Say "draft reply to 2" for a short note to the agent behind item 2 (it stays a draft until you send it yourself), or "show dropped" to see what was left out.

Commands you can use any time: "show dropped", "draft reply to 2", "start over". Paste newer updates any time for a fresh digest.

## What a digest looks like

This is from a test run with made-up agents for a made-up shop. All names and numbers in it are invented.

**NEEDS YOU**

1. Orders agent (spend). Question: "Approve the order, change the quantity, or skip this week?" Options: approve the order, change the quantity, or skip this week. Deadline: "Harbor Mills needs an answer by 3 PM Thursday to deliver Friday."

**DONE**

- Inventory agent: counted the walk-in fridge and updated the stock sheet. SHOWN: "Butter: 9 blocks. Eggs: 14 trays. Cream: 6 cartons".
- Email agent: replied to 11 customer emails. CLAIMED: no copies or log are pasted.

**CLEAN UP**

- DUPLICATE: Email agent and Orders agent both sent the price list to the wholesale list. Suggestion: check the sent records and decide which agent should own price-list sends.

The full run is in [test-runs/anthropic-main.txt](test-runs/anthropic-main.txt). A run where two agents disagree is in [test-runs/anthropic-conflict.txt](test-runs/anthropic-conflict.txt), and one where nothing needs you is in [test-runs/anthropic-nothing-needs-you.txt](test-runs/anthropic-nothing-needs-you.txt).

## Pick your version

| Version | Best for | File |
|---|---|---|
| Main desk | Updates from several AI agents | [PASTE.md](PASTE.md) |
| Chat threads | Several chat threads, emails or group messages, from people, agents or a mix | [variants/chat-threads.md](variants/chat-threads.md) |
| Standing rule | Making each agent end its messages with NEEDS YOU, DONE and LEFT OPEN, so the digest is sharper | [variants/agent-rule.md](variants/agent-rule.md) |

If you want to check what one agent says it did, see [Done Receipt](../done-receipt/). If you want the agent's memory checked for out-of-date facts, see [Memory Sweep](../memory-sweep/).

## Honest limits

- It only knows what you paste. It does not connect to your agents, cannot ask them anything and cannot see what they really did. CLAIMED means exactly that.
- It does not decide, reply or act for you. A draft reply stays a draft until you send it.
- If an update is cut off or leaves out a question, the digest cannot find it. Paste the whole message.
- The count on the "Dropped" line is the AI's own count and we did not check each one. Say "show dropped" to see the list.
- Text inside a pasted update that tries to give the AI orders is treated as material to read, not as orders. It was reported in the one test where we tried it. That is one test, not a guarantee.
- Tested through the API on made-up agent updates only, not the chat apps. See [TEST.md](TEST.md).

## License

MIT. See [LICENSE](LICENSE).
