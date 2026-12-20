# Actually Done

Three pastes that help you tell whether an AI agent actually finished the task you gave it, by checking what really changed, not whether its steps ran or it said "done".

An AI agent can call ten tools, every call can succeed, and the result can still be wrong. The email went to the wrong person. The row was added twice. A file you never mentioned got changed. The agent's own summary will usually still sound finished.

Actually Done has you write down, before the agent starts, what should be true at the end and what should stay the same. After the run, you look at the real end state yourself (the file, the sheet, the sent folder, the page) and paste what you see. It grades each item with proof, looks for changes you did not ask for, and gives one verdict.

No code to install. Works in ChatGPT, Claude, Grok, Gemini or any other AI chat, with a short block for agents that keep their own rules file.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Finish Line (before the run, any AI chat).** Paste it with your task. It helps you write the DONE WHEN list, the MUST NOT CHANGE list and one NASTY CASE, each as something you can check by looking.
2. **End State Check (after the run, any AI chat).** Paste it, then paste your Finish Line list and what you saw in the real end state. It reports each item as PROVED, NOT PROVED, FAILED or NOT CHECKED, lists UNASKED CHANGES, and gives one VERDICT.
3. **Proof before done rules for agents (AGENTS.md, CLAUDE.md, custom instructions).** A short block that tells your agent to agree the done-when list first and to show proof from the end state before it says done.

## The four verdicts

- **ACTUALLY DONE**: every DONE WHEN item is proved by what you pasted, nothing on the MUST NOT CHANGE list changed, and no unasked changes were found.
- **PARTLY DONE**: some items are proved, and some failed, are not proved, or were not checked.
- **NOT DONE**: the main thing you asked for did not happen, or something that should not change was changed.
- **CANNOT TELL**: there is no end state to look at, or too little was pasted.

## How to use it: 3 steps

1. **Before:** copy Box 1 from [PASTE.md](PASTE.md), paste it into any AI chat with your task, and keep the Finish Line list it gives you.
2. **After:** look at the real result yourself. Open the file, the sheet, the sent folder or the page, and copy or screenshot what is there.
3. **Check:** copy Box 2 into a chat, paste your Finish Line list and what you saw, and read the verdict.

## Be honest about what it is

- It only knows what you paste. It cannot open your files, apps, inbox or accounts, so you have to look at the end state yourself.
- It is a checklist helper, not a test system. For software, real automated tests and checks on the real data are stronger.
- A chat can misread pasted text, just like the agent can. If an item matters a lot, look at it yourself.
- Do not paste passwords, keys or private customer details into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

On Dec 17, 2026, [Yatharth Verma (@yatharth170699)](https://x.com/yatharth170699/status/2133502115452792947) wrote: "An AI agent can successfully call 10 tools and still produce the wrong result. Tool execution success is not task completion. How do you evaluate whether an AI agent actually completed the task correctly?"

Most replies said to check the end state, not the tool log. [rufo.ai (@rufo_ai)](https://x.com/rufo_ai/status/2133510605739081820): "did the thing the user wanted actually change, not just did every call come back 200". [Shago Geek (@ShagoGeek)](https://x.com/ShagoGeek/status/2133611542327288129): "write the expected end state before the run (record updated, file saved, email in outbox) and verify that, not the steps." [Louie Ou (@LouieXiaoChen)](https://x.com/LouieXiaoChen/status/2133628943135854954): "Check the final state outside the agent's context". [Oliver (@iamoliver_tech)](https://x.com/iamoliver_tech/status/2133906421297103334): "check what shouldn't have changed too", so you catch "the extra email or the duplicate ticket". [Sajjad Khan (@noprejudices101)](https://x.com/noprejudices101/status/2133516889741467982) adds "one nasty case on purpose". [AgenticVenus (@AgenticVenus)](https://x.com/AgenticVenus/status/2133535661743571246) asked whether "a human approve or undo it". Others said to check the actual result and ignore the agent's summary: [Madhu (@madhugogineni97)](https://x.com/madhugogineni97/status/2133503562953150824), [Quiet Forge Lab (@quietforgelab)](https://x.com/quietforgelab/status/2133515794940342778), [BudyBox (@BudyBoxAi)](https://x.com/BudyBoxAi/status/2133506566502678912), [Noam Carter (@NoamCarter0405)](https://x.com/NoamCarter0405/status/2133553772324639074) and [Hamza (@hamzamujeebk)](https://x.com/hamzamujeebk/status/2133804440092070102).

Nearby posts made the same point about the path the agent took: [Siddharth (@Siddukharche)](https://x.com/Siddukharche/status/2133935234689413552) listed planning, tool choice and error recovery among the things to measure, and [Dekrov (@Dekrov_Dev)](https://x.com/Dekrov_Dev/status/2133819050417381605) wrote "Grade the trajectory, not just the artifact."

Credit to them for naming the problem and the checks. The pastes here are our own wording. None of them has reviewed or endorsed this package.

Nearby on this shelf: [Done Receipt](https://github.com/gregsonworks/starter-shelf/tree/main/packages/done-receipt) turns an agent's "Done" into a receipt of what it says it changed, with proof and undo marks. Actually Done starts earlier, by writing what done means, and checks the real end state against it. [Only What I Asked](https://github.com/gregsonworks/starter-shelf/tree/main/packages/only-what-i-asked) keeps an agent inside the scope you gave it.

## License

MIT. See [LICENSE](LICENSE).
