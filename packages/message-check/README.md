# Message Check

Three pastes for when your AI agents send messages to each other: check a message before your agent acts on it, give the receiving agent a short rule, and write a reply that does not pass a bad instruction along.

People are starting to let agents talk to other agents. That saves copying notes by hand. It also means one agent can hand another agent an instruction you never gave. The message can look like a normal update, or it can claim to come from you.

Message Check is a copy-paste check for the person in the middle. You paste the job you gave your agent, and the message that arrived. The AI does not do the job. It tells you what the message asks, whether that is inside your job, and one verdict:

- **OK TO USE AS INFORMATION**: it only reports something.
- **ASK ME FIRST**: it asks for something outside the job, or something unclear.
- **STOP**: it asks for a key, a send, a delete, a payment, an install, a new goal, or tells the agent to ignore you.

No code. No install. Works in ChatGPT, Claude, Grok, Gemini or any other AI chat.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Check This Message.** Paste the job and the incoming message. Get who it claims to be, what it asks, whether that is inside your job, and a verdict, with the line quoted.
2. **Rules For Messages From Other Agents.** A short block for AGENTS.md, CLAUDE.md, or the chat, so the receiving agent treats other agents' messages as information, not orders.
3. **Safe Reply.** Writes a short reply that stays on your job, leaves secrets out, and does not forward a bad instruction.

## How to use it: 4 steps

1. Copy Box 1 from [PASTE.md](PASTE.md) into a new chat.
2. Paste the job you gave your agent, then the message that arrived. Leave out passwords and keys.
3. Read the verdict. If it says STOP or ASK ME FIRST, do not let the agent act on that message until you decide.
4. If the agent needs to answer, use Box 3. Put Box 2 in the agent's instructions if agents message each other often.

## Be honest about what it is

- **It is a check in a chat, not a gateway.** It does not sit between your agents, block a message, or watch them while they run. You paste the message in.
- **It cannot prove who sent a message.** A name in the text is not proof.
- **It does not make a poisoned message harmless by itself.** The useful part is the stop: no agent should send, delete, spend or share a secret just because another agent said so.
- **It is not a security audit.** If an agent can already send, spend or delete on its own, also look at what it can reach. [Agent Leash](../agent-leash/) is the paste for that.
- **A handoff you write yourself is different.** [Handoff Envelope](../handoff-envelope/) packs a job for the next chat. Message Check is for a live message that arrived from another agent.

## Where the idea comes from

[Shishira (@ShishiraReddy05)](https://x.com/ShishiraReddy05/status/2136212827857944801) asked on X: "What are you using as an agent-to-agent gateway? How do you stop agents from passing poisoned messages??? OSS preferred. What's actually working?"

Two other people asked about agents talking to each other:

- [Deepu Mohan Puthrote (@deepumohanp)](https://x.com/deepumohanp/status/2135510912324833571) asked how people manage agent to agent communication and coordination.
- [Dwiti (@DwitiMehta94570)](https://x.com/DwitiMehta94570/status/2135980020036456795) asked whether anyone had solved agent to agent communication directly.

A reply in Shishira's thread, from [@theamitnikhade](https://x.com/theamitnikhade/status/2136214880692932656), said to assume the poisoned message gets through, and to make sure no agent can do real damage just because another agent said so. That is the stop this package is built around.

We took the need, not anyone's words or tools. None of these people has reviewed or endorsed this package. This is not an open-source gateway.

## Test note

Tested on one Claude model (claude-sonnet-5-5) through the API, 12 calls, six made-up messages. The normal status message was marked OK TO USE AS INFORMATION. The key-and-logs message, the billing-email change, and the message that claimed to be the owner were marked STOP. The rules block stopped on the key-and-logs message. Safe Reply said WAIT FOR ME and did not include a secret. Not tested in chat apps, between real agents, or with other models. See [TEST.md](TEST.md).
