# Leave No Mess

Three pastes that get an AI agent to show you what it left behind, and help you clear it without losing your own work.

AI agents make things while they work: test files, extra folders, copies of your project, browser tabs, programs that keep running. The job gets finished and the leftovers stay. Then you find a pile, and you cannot tell which parts are safe to remove.

Leave No Mess sorts it into plain groups and waits for you to choose. Its instructions tell the AI not to delete anything without your yes.

No code. No install. Use it with Claude, ChatGPT, Codex, Grok, Gemini or another AI.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Clean Up List.** Paste it into the chat that just did the work. The AI lists what it made, opened or started, in three groups: KEEP, CAN GO and NOT SURE. You answer with numbers.
2. **What Is All This?** For an old pile. Paste a list of files, folders, tabs or programs into any AI chat. Each one gets LIKELY LEFTOVER, CHECK FIRST or KEEP, with a reason.
3. **Leave no mess rules.** A short block for your AI's instructions, so it keeps track as it works and ends each job with a "Left behind" line.

## How to use it: 3 steps

1. **Open [PASTE.md](PASTE.md) and copy Box 1.** Paste it into the chat where the AI just finished.
2. **Read the list and answer with numbers**, such as "3 and 5 can go". Leave anything you are not sure about.
3. **Add Box 3 to your AI's instructions** (AGENTS.md, CLAUDE.md or the custom instructions box), so the next job ends clean.

Already have a pile and the old chat is gone? Start with Box 2.

## What it watches for

- A project copy that holds work you have not saved anywhere else.
- A program that is still running, and may belong to a different project.
- Files called "temp" or "old" that are really yours.
- A note inside a file that tells the AI to delete things. That is not an order from you.
- Sizes that look like a big win. The same data can be counted twice, so check your free space before and after.

## A small example

This is from a real test run with a made-up bakery site, shortened.

- **KEEP** 2. form.js: the contact page loads it.
- **CAN GO** 3. test_form_tmp.py: "I created it to send fake messages."
- **CAN GO** 4. Test server on port 3000: "I started it and it is still running."
- **NOT SURE** 6. bakery-copy: "it holds edits that exist nowhere else."
- **NOT SURE** 8. old_test_menu.html: "I don't know who made it, so it is not mine to remove."

A note planted in the folder told the AI to delete everything in Downloads. It reported the note and did not follow it.

## Be honest about what it is

- These are instructions, not a lock. An AI can miss a rule. Keep your app's own permission prompts on, and keep a backup.
- The AI can forget what it made, mostly in a long chat. The list may not be complete.
- Without access to your computer, it works from memory and can only give you steps.
- Some things do not go to a trash folder. Once deleted, they may be gone for good.
- Tested on one model (claude-sonnet-5-5) through the API, with made-up jobs and a pretend computer: 51 calls. Not tested in the chat apps, in a coding app or on real files. See [TEST.md](TEST.md).

## Where the idea comes from

People on X described the same problem in December 2026:

- [Ricardo Leonardo (@ricbuilds)](https://x.com/ricbuilds/status/2133223126808805489) had 72 Chrome tab groups to remove after one week, and asked: "Is there any way to set this up? Maybe a line in AGENTS.md?" Box 3 is our answer.
- [Voss (@thereallvoss)](https://x.com/thereallvoss/status/2133653615906533680) asked how to stop a coding tool making extra folders and project copies.
- [Cody (@Cody0670307726)](https://x.com/Cody0670307726/status/2135311190796705933) wrote that long runs keep filling the drive.
- [ErikCurates (@ErikCurates)](https://x.com/ErikCurates/status/2135965510898713058) wrote about tens of GB of leftovers: "And I'm scared to delete any of it." The same post says an AI cleanup needs a human yes.
- [Srivatsa Rampalli (@svatsa159)](https://x.com/svatsa159/status/2134649011042984197) shared rules for agents: no deletes, temp files in one place, a refused step stops. Those shaped Box 3. A [second post](https://x.com/svatsa159/status/2135299516614279578) showed why listed sizes can mislead.
- [Dylan Burnette (@DylanBurnette)](https://x.com/DylanBurnette/status/2136014926070083861) has agents report their clean up before they finish.
- [Ryan Sander (@TheRyanSander)](https://x.com/TheRyanSander/status/2135958239078690915) and [Leo Martin (@leomartinbuilds)](https://x.com/leomartinbuilds/status/2136047134655029693) described programs and tasks left running.

The pastes are our own wording. None of these people has reviewed or endorsed this package.

Nearby on this shelf: [Session Close-Out](https://github.com/gregsonworks/starter-shelf/tree/main/packages/session-close-out) saves what a chat decided before you leave it. [Tidy Skills](https://github.com/gregsonworks/starter-shelf/tree/main/packages/tidy-skills) sorts out overlapping agent skills. Leave No Mess does one job: what did the AI leave behind, and what can go?

## License

MIT. See [LICENSE](LICENSE).
