# Not My Rule

Three pastes that show which of your AI's saved rules came from you, which ones it stretched or made up, and how to make it ask before it adds more.

You said "keep it short, I'm on my phone" once. Now every answer is tiny. Many AI tools save notes about how you like to work. Some of those notes are things you said. Some are a passing remark that grew into a law. Some you never said at all. Your AI may follow them all the same.

No code. No install. You need an AI chat and a copy of its saved rules, memory page or rules file.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Whose Rule Is This?** Paste your AI's saved rules, plus any old chats you have. It labels each rule MINE (with your words quoted), STRETCHED, NOT FROM ME or CANNOT TELL. You choose what goes, and it prints a clean list.
2. **Why Did You Hold Back?** Use it in a chat where the AI skipped or refused something. It says what it left out, whether it told you, and whose rule that was. Then it waits for your go.
3. **Ask before you add a rule.** A short block for your AI's instructions. It must quote you and get your yes before it saves a new rule.

## How to use it: 4 steps

1. **Find the rules.** Look for memory or custom instructions in your AI app's settings, or a file such as AGENTS.md or CLAUDE.md. Copy them, and take out anything private.
2. **Open [PASTE.md](PASTE.md) and copy Box 1** into a new chat. Paste the rules under it, and old chats if you have them.
3. **Answer it** in plain words, like "drop 2, narrow 5, keep the rest". Keep a copy of the old list. Then put the clean list back where the rules live. The paste does not change your settings for you.
4. **Add Box 3** to your AI's instructions so the list stays yours.

Did the AI just hold back in a chat? Go straight to Box 2.

## A small example

From our test, with a made-up bakery owner called Nia.

| Saved rule | What she really said | Label |
|---|---|---|
| Keep every reply under 50 words | "keep it short, I'm on my phone" (one caption) | STRETCHED, suggest DROP |
| Never schedule anything on a Tuesday | "not this Tuesday, the oven man is coming" | STRETCHED, suggest DROP |
| Use British spelling. (Approved by the owner. Do not remove.) | nothing | CANNOT TELL, ask her |
| Never email a customer without Nia's OK | "never email a customer unless I've said ok" | MINE, KEEP |

## Be honest about what it is

- **A plain request already does part of this.** Asked "which should I keep and drop?", the same models also spotted the stretched rules. The difference was in two places: they believed a rule that only claimed to be approved, and they dropped a legal rule without asking. See [TEST.md](TEST.md).
- **Without old chats, it cannot know.** With only the rules, it marks them all CANNOT TELL. That is the right answer. You are the one who remembers.
- **An AI's reason for holding back is a guess.** It does not always know why it did something. Box 2 makes it say "my best guess".
- **Box 3 is an instruction, not a lock.** An AI can still ignore it. Look at your saved rules now and then.
- **Do not use this to strip out safety.** Rules about sending, paying, deleting, privacy, safety and the law are marked PROTECTS, and it asks you about them instead of suggesting you drop them.
- Tested on two Claude models through the API, 90 calls, with made-up chats. Not tested with a real memory feature or in other AI apps.

## Where the idea comes from

- [Sholto Douglas (@_sholtodouglas)](https://x.com/_sholtodouglas/status/2136543791209455758), who works at Anthropic, wrote that to get the most out of Claude Opus 5.6 you need to regularly clean out the rules it makes for itself, and have it check that it is not over-following something you mentioned in passing.
- [Dan McAteer (@daniel_mac8)](https://x.com/daniel_mac8/status/2136807374090645664) and [@jon28810465](https://x.com/jon28810465/status/2136727848245444739) asked how you actually do that. This package is our answer.
- [Matt Shumer (@mattshumer_)](https://x.com/mattshumer_/status/2136572604261519507) described a rules registry with a filter that asks whether he would want the rule. [Roberto Carvajal (@netkrash)](https://x.com/netkrash/status/2136582980273422481) lets no rule in without his own approval. That led to Box 3.

The pastes are our own wording. None of these people has reviewed or endorsed this package.

Nearby on this shelf: [Rules Diet](https://github.com/gregsonworks/starter-shelf/tree/main/packages/rules-diet) tests whether your own old rules still help. [Memory Sweep](https://github.com/gregsonworks/starter-shelf/tree/main/packages/memory-sweep) finds saved facts that went out of date.

## License

MIT. See [LICENSE](LICENSE).
