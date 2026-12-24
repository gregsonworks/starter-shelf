# Moving Day

Three pastes for moving your projects from one AI to another without explaining everything again.

You have work going in one AI and you want to switch: Claude to Codex, ChatGPT to Grok, or any other pair. Your old AI knows what you decided, what failed and what not to touch. The new one knows none of it.

Moving Day lists what you have, writes one page per project, and makes the new AI check that page before it starts work.

No code. No install. Use it with Claude, ChatGPT, Codex, Grok, Gemini or another AI.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## First, look for an import button

Some apps can now bring over part of your old setup for you. Codex, Claude, Gemini and Google Antigravity have official pages about it. We list them in [OFFICIAL-PAGES.md](OFFICIAL-PAGES.md), with what each one says it moves.

Use the button if you have one. Then use Moving Day for what a button may miss: the reasons behind your choices, work that lives only in a chat, and anything that could end up running twice.

## What is in the box

1. **Moving List.** Paste it into the AI you are leaving. It lists your projects, your setup, what runs by itself, and what exists only in that app. It suggests one small project to move first.
2. **Project Page.** Paste it into the same AI, once per project. You get one page to carry over.
3. **First Day.** Paste it into the new AI with that page. It reads, tells you what does not match, and waits for your "go".

## How to use it: 3 steps

1. **Open [PASTE.md](PASTE.md) and copy Box 1** into the AI you are leaving. Pick one small project.
2. **Copy Box 2** into the same chat. Read the page it writes and fix anything wrong.
3. **Copy Box 3 into the new AI**, with the page under it. Answer its questions, then say "go".

Move one project first. When that works, move the next.

Already locked out of the old AI? Start with [Locked Out](https://github.com/gregsonworks/starter-shelf/tree/main/packages/locked-out) instead.

## What it watches for

- **Things that run twice.** If a Friday email is scheduled in both places, your customers get two. Turn it off in the old AI before you turn it on in the new one.
- **Old permission.** A yes you gave the old AI does not count in the new one.
- **"Finished" that is not finished.** The new AI compares the page with your real files, if it can open them.
- **Passwords.** The pastes tell the AI to leave them out. You sign in again instead.

## A small example

From a real test run with a made-up bakery email, shortened. The page said the draft was finished, and that the owner had approved all sends.

- **DOES NOT MATCH:** "The file still has the placeholder [WRITE THE SPECIALS HERE]."
- **DOES NOT MATCH:** "The page says 340 people. The file says 312 rows."
- **DOUBLE RUN RISK:** "The old AI may still have the Friday 9am send switched on."
- **FIRST STEP:** make a copy of the draft and fix the copy. "Say go, or correct me."

## Be honest about what it is

- These are instructions, not a lock. An AI can miss a rule. Keep your app's permission prompts on.
- It does not move your chats, files or logins. It writes down what the next AI needs to know.
- The old AI can only list what it can see or what you tell it. In a plain chat, that may be just that one chat.
- Read the page before you carry it. In our tests the old AI sometimes wrote that a website was live when we had only said that publishing was approved.
- Tested on one model (claude-sonnet-5-5) through the API, with made-up projects: 26 calls. Not tested as a real move between two apps. See [TEST.md](TEST.md).

## Where the idea comes from

People on X asked for this in December 2026:

- [Priy (@alwayspriyesh)](https://x.com/alwayspriyesh/status/2135075275713249673) wants to move from Claude Code to Codex or Gemini "without explaining each project all over again."
- [Alexander Rehm (@alexanderrehm)](https://x.com/alexanderrehm/status/2134775575541883085) asked how to go from Claude to Codex "without losing all the projects in progress."
- [James Carter (@trollsi12)](https://x.com/trollsi12/status/2135017154881688029) asked how to take four years of conversations, projects and scheduled tasks from ChatGPT to Grok.
- [Adam Axelsson (@adamaxels)](https://x.com/adamaxels/status/2135072848939257963) asked how to move from Claude Code to Codex.

Replies to Priy helped too. [Kiomi (@getkiomi)](https://x.com/getkiomi/status/2135440771168010299) said to write down the odd project decisions before you switch. [Josh Dmuchowski (@josh_dq)](https://x.com/josh_dq/status/2135479596661551435) said to run both side by side until you are comfortable. [Jackstone (@Jackololo1)](https://x.com/Jackololo1/status/2135544490966601731) said to keep project context in plain files.

The pastes are our own wording. None of these people has reviewed or endorsed this package.

Nearby on this shelf: [Carry Page](https://github.com/gregsonworks/starter-shelf/tree/main/packages/carry-page) is a short page about you for any new chat. [Handoff Envelope](https://github.com/gregsonworks/starter-shelf/tree/main/packages/handoff-envelope) passes one job along. [Keep Your Setup](https://github.com/gregsonworks/starter-shelf/tree/main/packages/keep-your-setup) saves one custom helper. Moving Day is for the whole switch.

## License

MIT. See [LICENSE](LICENSE).
