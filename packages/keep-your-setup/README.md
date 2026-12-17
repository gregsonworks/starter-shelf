# Keep Your Setup

Three pastes that save a copy of an AI setup you built (a Gemini Gem, a custom GPT, a Project, or instructions you reuse), so you still have it when the app moves or removes it, and you can check that the new version still works.

People build small helpers inside an AI app: a brand-voice editor, a listing writer, a reply helper for customer emails. The helper is a set of instructions plus, often, files you gave it, such as a style guide, a price list or examples. When the app changes that feature, your instructions usually come across. Some files may not. And a helper that lost its reference file rarely says so. It fills the gap with something that sounds right.

This matters right now. Google's help page says that on Dec 17, 2026, Gems are removed from the Gemini app for personal Google accounts of people 18 or over, after being turned into "skills". It also says some files do not carry over: GitHub files, audio, video, old Office formats (.doc, .xls, .ppt) and archives such as .zip. Each skill holds up to 100 MB of files, and a bigger Gem loses its largest files first ([Google: About the transition from Gems to skills](https://support.google.com/gemini/answer/18560919?hl=en)). OpenAI retired custom GPTs on Dec 11, 2026.

Keep Your Setup gives you a copy you own, in plain text, that you can paste into any AI:

- **Your instructions**, kept in your words.
- **A list of the files it used**, and whether you still have each one.
- **A few test cases**, so you can check that a rebuilt version still does the job.
- **A portable SKILL.md**, the plain skill file format that Gemini and several other AI tools can read.

No code. No install. Works in ChatGPT, Claude, Grok, Gemini or any other AI chat.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Keep Your Setup (save your copy).** Answer up to 4 questions. It writes four parts you can save as files: INSTRUCTIONS.md, REFERENCES.md (each file and whether you still have it), CHECKS.md (test cases), and a portable SKILL.md. It does not invent anything you did not give it, and tells you where a missing piece might still be.
2. **Move Check (compare the new version).** Paste your copy and the new version. It lists what is MISSING, CHANGED or ADDED, which files are gone, and any RISK where the new instructions rely on a file that is missing. Then it gives you a short test plan.
3. **Put It Back (rebuild a lost file).** If a file did not come across, paste its text, or say what you remember. It writes a plain-text replacement. Anything from memory is a DRAFT with guesses marked GUESS.

## How to use it: 4 steps

1. **Copy** Box 1 from [PASTE.md](PASTE.md) into a new chat and answer its questions.
2. **Save** the four parts in one folder on your computer, named after the setup.
3. **Check the new version.** Paste Box 2, then your copy and the new version. Run the test plan in the new version.
4. **Rebuild what is missing** with Box 3, add it back to the new version, and test again.

If your Gems still show up when you open Gemini, download the files inside them first. Google says that after Dec 17, 2026, personal Gems and their files are no longer available in the Gemini app.

## Be honest about what it is

- It cannot get back a file that is gone. If you no longer have it and do not remember it, the best it can do is a draft with gaps marked.
- It is a request to your AI, not a tool that connects to your accounts. You copy and paste.
- The dates and file rules above come from Google's help page as we read it on Dec 17, 2026. Apps change, so check the help page of the app you use.
- Do not paste passwords, keys or private customer details into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

Vishal Sachar (@vsachar) posted an X article on Dec 17, 2026, ["Your Gemini Gems Die Today. Not Every File Moves."](https://x.com/vsachar/status/2133523349225746436) It says the automatic move keeps the instructions and can lose the files, that a model missing its reference file rarely says so, and suggests keeping your own source folder: the instructions as a text file, the reference files in formats every app accepts, and a few real examples of inputs and good answers to check a rebuilt version. When we read the post on Dec 17, 2026, in the morning (America/Phoenix), it showed 2 likes and 163 impressions.

Under that article, [@akaEthanYT](https://x.com/akaEthanYT/status/2133531070536778178) said anyone with serious Gems should check their source documents made it over, [@tnglngji111371](https://x.com/tnglngji111371/status/2133536108252389809) asked whether the files have to be added back by hand, and [@BacklineMatt](https://x.com/BacklineMatt/status/2133546644956221461) said a move like this should list what did not make it.

Credit to them for naming the problem. The pastes here are our own wording. The people named above have not reviewed or endorsed this package.

Nearby on this shelf: [Carry Page](https://github.com/gregsonworks/starter-shelf/tree/main/packages/carry-page) carries your working context between chats. [Skill Card](https://github.com/gregsonworks/starter-shelf/tree/main/packages/skill-card) turns a correction into a reusable card. Keep Your Setup saves a whole setup you already built.

## License

MIT. See [LICENSE](LICENSE).
