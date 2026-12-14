# Talk Mode

You ask your AI a simple question and get back a wall of text. Headings, bullet points, three options, a summary of what you just said. You wanted to talk something through, not read a report.

Talk Mode is one paste that changes that. After it, your AI answers like a person across a table: the answer first, a few short lines, plain words, and one line at the end offering the longer version if you want it.

No code. No install. Works in any AI chat. A short version is included for coding agents that read a rules file such as CLAUDE.md or AGENTS.md.

## What changes

- **The answer comes first.** No warm-up, no repeating your question back.
- **About 5 short lines.** No headings, tables or bullet lists unless you ask.
- **One question at a time,** and only when it needs to ask.
- **It thinks out loud with you.** Its honest view and what it would do, not a list of every option.
- **"Want the long version?"** at the end. If something was left out, it says what, in a few words.

## What does not change

Short is not the same as shallow. Talk Mode is built so it does not hide the things you need:

- Warnings, and anything that could delete, send, spend money or share private information, are still said in full, and it still asks first.
- Code, commands, error messages, numbers and dates you need to copy come back complete and unchanged.
- If you ask for a document, a plan, a table or code, you get the whole thing, then it goes back to short.
- With a coding agent, only the chat reply is short. The work is not rushed, and checks are not skipped.

## How to use it: 4 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the first box.
2. **Paste it** as the first message in a new chat. It replies with one line to say it is on.
3. **Talk.** Say **long** for one full answer, **more** for the next piece it left out, **talk off** to stop.
4. **Using a coding agent?** Copy the second, shorter box into your CLAUDE.md or AGENTS.md instead.

## Be honest about what it is

- It is a request to your AI, not a switch. Long chats can drift, and the AI may slip back into long answers. Say **talk** and it should come back.
- Some AI apps add their own rules about formatting that can win over this paste.
- Short answers can leave things out. That is why it ends with an offer for the rest. Do not use it for anything where you need every detail the first time. Say **long**.

## Where the idea comes from

People keep asking for this. [@gillinghammer](https://x.com/gillinghammer/status/2130693606826488239) asked for a conversational mode in a coding agent for when they just want to talk things out instead of reading a huge wall of text. [@YigitDuman](https://x.com/YigitDuman/status/2130473928912937238) asked for answers in a few readable lines, like a conversation. [@nagmani_twt](https://x.com/nagmani_twt/status/2132014911022928175) complained about the same wall of text.

We took the problem, not anyone's text. The wording is ours. The people named above have not reviewed or endorsed this package.

## What it will not do

- It will not make your AI smarter or more accurate. It only changes how long the replies are.
- It will not stop an AI app from adding its own formatting rules.
- It does not replace asking for a full report when you need one.

## Tested?

Yes, through the API on three made-up chats. See [TEST.md](TEST.md). It has not been tested inside a real coding agent's rules file, and different AI models may follow it differently.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

MIT licensed. See [LICENSE](LICENSE).
