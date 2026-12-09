# Memory Sweep

One paste that checks the memory or notes an AI has been using, and tells you which entries may have stopped being true. You decide keep, update or drop for each one.

An AI assistant remembers things you told it weeks or months ago. Some of those are still true. Some are not: a price changed, a tool was replaced, a deadline passed, a project moved on. The assistant keeps using the old entry as if it were current.

Memory Sweep goes through the memory one entry at a time. For each entry it writes down where it came from and when that evidence is from, and marks it:

- **STILL GOOD**: recent enough for this kind of fact, or a fact that does not go stale (your name, a lasting preference).
- **CHECK**: no date, no source, or it depends on something that may have changed.
- **STALE?**: the evidence is older than this kind of fact usually stays true.
- **CONFLICT**: two entries disagree with each other. It shows both and does not pick a winner.

Every mark is a suggestion. Nothing is removed or changed until you say so. The cleaned copy stays **DRAFT** until you say **KEEP**.

You paste one block of text into ChatGPT, Claude, Grok, Gemini or any other AI chat. Then you paste the memory or notes, and tell it today's date. It needs today's date to judge age, and it asks for it if you forget.

No code. No install. About one minute to set up.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## Where the idea comes from

This package answers a question several people asked on X in early December 2026: how do you tell when a stored memory has stopped being true?

The clearest public ask is from Sherry Yan Jiang (@SherryYanJiang). On Dec 9, 2026 she wrote: ["lots of people say persistent agents get worse after ~a month due stale memory, forgotten context, etc. any experts building things to solve for this problem??"](https://x.com/SherryYanJiang/status/2130648910276534769) When we read the post on Dec 9, 2026, in the afternoon (America/Phoenix), it showed 99 likes and 63 bookmarks.

Others asked the same kind of question in replies, including [frankie (@VibeCoderFrank)](https://x.com/VibeCoderFrank/status/2129154250202853577) ("how long before something gets flagged in your setup?"), [Ved Bhanushali](https://x.com/Vedbhanushxli/status/2130658540750565574) ("how does it handle invalidation when code changes?"), and [posts from @AicadeGalaxy](https://x.com/AicadeGalaxy/status/2129028762067210300) and [@paulopierrondi](https://x.com/paulopierrondi/status/2128174763814404415). Our Scout seat counted 6 distinct people asking.

We took the question, not anyone's product. Most replies under that post point to memory products or note-file habits. Memory Sweep is a plain-chat check: you paste the memory, it marks what may be out of date, and you decide.

Sherry Yan Jiang and the others named here have not reviewed or endorsed this package.

## Who is on the desk

- **Desk**: the only role that talks to you. Asks short questions and brings you the sweep.
- **Sorter**: splits what you pasted into single entries, one fact or rule per entry.
- **Stamper**: for each entry, writes where it came from and when that evidence is from, using only what you gave it.
- **Checker**: before you see the sweep, checks that nothing was invented, no entry was dropped, and no dates were guessed.

It is one AI playing these roles in one chat, not four separate AIs.

## How to use it: 4 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in your AI app, paste, and press enter. It replies that the desk is ready.
3. **Paste your memory and today's date.** Copy the memory or notes your AI uses (saved memories, custom instructions, a notes page) and paste it in, with today's date. You get a table with a mark on each entry.
4. **Decide.** For each flagged entry, say "keep 3", "drop 5" or "update 2: (the newer fact)". Say "cleaned copy" to see the result, then **KEEP** when it looks right. Copy it and put it where you keep your notes.

Commands you can use any time: "sweep", "keep 3", "drop 5", "update 2: (new fact)", "cleaned copy", "KEEP", "start over".

## What a sweep looks like

This is from a test run with made-up notes. The dog grooming salon, the booking app and the prices are invented.

| # | Entry (my words) | Source | Date of evidence | Timescale used | Mark | Why |
|---|---|---|---|---|---|---|
| 1 | My name is Rosa and I run a small dog grooming salon. | not given | not given | no short clock | STILL GOOD | A name and what you do do not go stale quickly |
| 3 | My booking app is PawCal. | not given | January 2026 | a few months | STALE? | About 11 months old, a tool may have changed |
| 5 | This week I'm working on the holiday gift card promo. | not given | not given | days to a few weeks | CHECK | No date, so I can't tell which week "this week" was |
| 7 | Deadline for the city permit renewal: November 20, 2026. | not given | not given (the deadline itself is November 20, 2026) | check if the date has passed | STALE? | That date passed 19 days ago |

The timescales are suggestions. You can give it your own for any entry. The full test run is in [test-runs/anthropic-main.txt](test-runs/anthropic-main.txt).

## Pick your version

| Version | Best for | Extra | File |
|---|---|---|---|
| Main | Any memory, notes or saved facts | The four marks above | [PASTE.md](PASTE.md) |
| Small business | A business owner checking prices, offers, hours, services, staff, suppliers and regular customers | A price or offer older than a few months is marked CHECK, and a customer entry with no date is marked CHECK | [variants/small-business.md](variants/small-business.md) |
| Saved rules | Custom instructions or a skill file that has piled up | Looks for rules that pull against each other, and rules that repeat each other | [variants/saved-rules.md](variants/saved-rules.md) |

Use one version per chat.

If you want one page you carry from chat to chat, see [Carry Page](../carry-page/). If you want to turn one correction into a reusable rule, see [Skill Card](../skill-card/). Memory Sweep is the check you run on what is already saved.

## Honest limits

- It only knows what you paste or tell it. It cannot see your AI's saved memory, your files or the real world, so it cannot know whether an entry is actually still true. It tells you which ones to check.
- A STALE? mark does not mean the entry is false. It means the evidence is old enough to be worth a look.
- The timescales are rough suggestions, not rules.
- It does not save or change any memory. When you say KEEP, it prints the cleaned copy. You copy it and put it where you keep it.
- It can still misread an entry. Read the sweep before you decide.
- Keep passwords, keys and payment details out of what you paste. If you paste one, it leaves it out of what it writes, but anything you paste into an AI chat goes to that company under their terms.
- We tested it through the API, not inside the ChatGPT, Claude, Grok or Gemini apps. Those apps add their own instructions, so results there can differ a little.

## Test

See [TEST.md](TEST.md) for how we checked it.

## License

MIT. See [LICENSE](LICENSE). Free to use, copy, change and share.
