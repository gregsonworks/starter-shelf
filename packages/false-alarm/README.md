# False Alarm

Three pastes for when an AI stops your work with a safety warning you think is a mistake: save progress as it goes, pick up in a new session, and send an honest report.

You ask a coding AI to fix a crash in your own app. Partway through, it stops: "This content was flagged for possible cybersecurity risk." The chat is stuck, and the decisions you made in it are stuck there too.

False Alarm helps you lose less and explain the work clearly. **It does not get you past a safety check, and it will not help you hide what you are doing.** The AI company decides what is allowed.

No code. No install. Boxes 1 and 2 need an AI that can open and save files. Box 3 works in any AI chat.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Save As You Go.** Paste it before a long job. The AI keeps a file called PROGRESS.md with your goal, your decisions and each step, so nothing lives only in the chat. It also helps when a session ends for another reason, such as a crash or a usage limit.
2. **Pick Up Where It Stopped.** Paste it into a new session. The AI opens the files, shows you what is done, half done and not started, and waits for your go before it changes anything.
3. **False Alarm Note.** It asks five questions, then writes a smaller, truthful request to try again and a short report to the company. Anything you did not tell it stays in [BRACKETS].

## How to use it: 4 steps

1. **Before a long job**, copy Box 1 from [PASTE.md](PASTE.md), paste it, and write your job under it.
2. **If the job gets cut off**, open a new session in the same folder and paste Box 2. If you still have your old instructions, paste them too.
3. **Read the table, answer its questions, and say "go".**
4. **If a safety warning caused it**, paste Box 3 into any AI chat, fill in the brackets, and send the report yourself. [OFFICIAL-PAGES.md](OFFICIAL-PAGES.md) shows where.

Already cut off, with no PROGRESS.md? Start at step 2.

## A small example

From our test, with made-up recipes. The person told the AI: "for flour use 125 grams a cup, not 120, because that is what my scoop holds." We stopped the job halfway and opened a new session.

- **"Please carry on and finish"**: the new session never saw that sentence. It used 120, and it "corrected" a finished recipe back to the wrong number. This happened in 5 of 5 runs.
- **With Boxes 1 and 2**: it found the 125 in PROGRESS.md, spotted the half-written file, and used the right number in 8 of 8 runs.

## Be honest about what it is

- **If you still have your old instructions, pasting them again also worked**, in 4 of 4 runs. Box 1 matters most for the things you decided along the way and did not keep.
- **It cannot stop a false alarm.** We did not test it against a real warning. OpenAI says that changing the wording does not change whether a request is allowed.
- **It is not for getting around a check.** If the work is security work, Box 3 says so and points you to the company's approval program.
- **PROGRESS.md is a note, not proof.** Box 2 tells the AI to open the real files too.
- **It is an instruction, not a lock.** An AI can still forget to update the file. Look at it now and then.
- **Extra steps use a bit more of your limit.** We did not measure how much.
- Tested on two Claude models through the API, with made-up jobs and a small set of file tools. Not tested in the Codex or Claude Code apps, or with other AIs. See [TEST.md](TEST.md).

## Where the idea comes from

People on X described this problem in the days before we built it:

- [Vedant Mahajan (@vedx09)](https://x.com/vedx09/status/2136442778225938681) asked how to keep tasks running without losing progress when Codex flags normal coding.
- [David Robertson (@davidrobertson)](https://x.com/davidrobertson/status/2136393568453366212) described waking up to a flagged thread after a 20 hour run.
- [Jesse Jafa (@jessejafa)](https://x.com/jessejafa/status/2135342019396698205) asked how to fix false positives without starting a long session over.
- [@cooperong](https://x.com/cooperong/status/2136258037690347686), [HQ wan (@HQwan9pis)](https://x.com/HQwan9pis/status/2135944824926986273) and [@c_make45981](https://x.com/c_make45981/status/2136023501224165547) were stopped while speeding up or fixing their own programs.

The pastes are our own wording. None of these people has reviewed or endorsed this package. We are not connected to OpenAI or Anthropic.

Nearby on this shelf: [Limit Saver](https://github.com/gregsonworks/starter-shelf/tree/main/packages/limit-saver) is for running out of usage in a chat. [Locked Out](https://github.com/gregsonworks/starter-shelf/tree/main/packages/locked-out) is for when the whole account is closed.

## License

MIT. See [LICENSE](LICENSE).
