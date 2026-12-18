# Decision Cards

Three pastes that turn everything waiting on you, across your AI chats, agents and your own notes, into one ranked list of short decision cards you can answer without opening every thread.

When you use AI for more than one thing, the slow part is often you, not the AI. One chat is waiting for your yes. Another asked a question an hour ago. And while one was running, you thought of the next task, then forgot it. Each one sits in a different thread, so you end up opening them one by one to remember what they wanted.

Decision Cards gives you one list instead:

- **WAITING ON ME**: a question, approval or choice an AI, agent or person left for you.
- **MY NEXT TASK**: a task you thought of or parked yourself, which is waiting on you, not on an agent.

Each card holds what you need to decide:

- **WHAT**: the decision or task in one line.
- **FROM**: which chat, agent or person, or "me".
- **WHAT YOU NEED TO KNOW**: the few facts you need to answer without opening the thread. If the paste does not have enough, it says so.
- **OPTIONS**: the options that were given, or "options not stated".
- **RECOMMENDED**: a recommendation and its reason, only if one was given.
- **WHY THIS IS URGENT**: a deadline or what is waiting on it, only if stated.
- **CAN IT BE UNDONE**: NO for money, messages to other people, deleting or publishing.

Cards that cannot be undone come first, then deadlines, then things that block other work. You can reorder the list yourself at any time.

No code. No install. Works in ChatGPT, Claude, Grok, Gemini or any other AI chat, with a short block for coding agents.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Decision Cards.** Paste it into a new chat, then paste the messages from your AI chats or agents, your notes, or the tasks you parked. It writes the ranked cards.
2. **Morning Check.** Paste it when you come back after time away, with your last list and anything new. It marks each old card STILL WAITING, ANSWERED, CHANGED or CANNOT TELL, adds new cards, and puts your open next tasks under START HERE.
3. **Ask-me card for agents.** A short block for CLAUDE.md or AGENTS.md, so a coding agent asks you with a decision card and keeps your parked next tasks in a NEXT-TASKS.md list.

## How to use it: 4 steps

1. **Collect.** Copy the questions, updates or notes that might be waiting on you. Add the tasks you parked.
2. **Paste Box 1** into a new chat, then paste what you collected. Label which chat or agent each piece came from if you know.
3. **Decide from the list.** Answer a card by saying "card 2: yes" or "card 3: later". Move cards with "move card 4 to the top".
4. **Keep the list** somewhere you own, like a notes file. Next time you come back, use Box 2.

For a coding agent, paste Box 3 into its rules file once.

## Be honest about what it is

- It only knows what you paste. It cannot see your chats, agents, email or apps, and it cannot ask them anything. If you leave a thread out, its question will not be on the list.
- It does not answer, approve, send, spend or delete anything for you. It lays out the cards. You decide.
- The ranking is a guess from what you pasted. A card can be blocking other work and still matter less than one email. Reorder it however you like.
- A recommendation appears only if the pasted text gave one. The AI is told not to make one up, but it can still be wrong. Check anything that matters.
- It is a request to your AI, not an app or an inbox that connects to your accounts. You copy and paste.
- Do not paste passwords, keys or private customer details into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

On Dec 18, 2026, [Mike Sewell (@maikunari)](https://x.com/maikunari/status/2133842202602476011) asked: "With a pile of Claude Code sessions going, the agents aren't my bottleneck. I am. I hold off on the next task while one is still running, then forget what it was. How do you keep track of the work that's waiting on you, not on the agent?" In the replies, [2025Null](https://x.com/2025Null/status/2133856816006353388) suggested keeping one plain list of what is waiting on you, apart from the agents, writing one line when the next task comes to mind, and taking the top line when a session ends. The MY NEXT TASK cards and the START HERE list come from that.

The same day, [Savannah (@SavannahFeder)](https://x.com/SavannahFeder/status/2133772326617702680) posted that a "decision inbox", a ranked queue of decisions that need human judgment, could replace reading chat threads one at a time. When we read it on Dec 18, 2026, in the morning (America/Phoenix), it showed 616 likes and 965 bookmarks. In the replies, [Eugene Dmytriiev (@EDmytriiev)](https://x.com/EDmytriiev/status/2133909728124449130) said the decision card makes or breaks it: if it does not carry enough context to say yes or no without opening the thread, people click through anyway. [花花大人 (@huahuadaren2023)](https://x.com/huahuadaren2023/status/2133904964439126471) asked for a short "why this is urgent" note on each item and a way to correct the ranking, noting that something blocking three agents can still matter less than one email.

Others described the same problem that day:
- [tomi (@tomigotchi_)](https://x.com/tomigotchi_/status/2133881944068788315): decision fatigue between different agent chats, and a personal decisions inbox where agents send things that need approval.
- [Feral Machine (@_feralmachine)](https://x.com/_feralmachine/status/2133892513459290386): running many agents, the hard part was knowing what they had done, what was stuck, and what was waiting on them.
- [Lee Tresadern (@LeeTrez)](https://x.com/LeeTrez/status/2133842496434106395): agents that draft follow-ups and wait for a yes, with two sitting for days. "The agents are quick. I'm the slow bit."

Credit to them for naming the problem and what a good card needs. The pastes here are our own wording and a plain-chat version for people who do not build their own tools. The people named above have not reviewed or endorsed this package.

Nearby on this shelf: [Overseer Digest](https://github.com/gregsonworks/starter-shelf/tree/main/packages/overseer-digest) sorts agent updates into NEEDS YOU, DONE and CLEAN UP. Decision Cards goes further on the NEEDS YOU part: it adds your own parked next tasks, gives each item the context to answer it without opening the thread, shows why it is urgent, and lets you correct the ranking. [Pin Card](https://github.com/gregsonworks/starter-shelf/tree/main/packages/pin-card) saves the rules and decisions from one long chat so a summary does not lose them.

## License

MIT. See [LICENSE](LICENSE).
