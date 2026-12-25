# Show It Once

Three pastes that turn one recording of you doing a job into a short guide your AI can use again.

Writing instructions is hard. Showing someone is easy. So record yourself doing the job once and talk while you do it. These pastes turn your words into a one-page guide with your steps, your taste and the places where the AI must stop and ask you.

No code. No install. You need a recording app you already have and an AI chat. If your AI cannot open a video, use the transcript, which is the words you said, as text.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **What To Say.** Use it before you record. It gives you a small card for your job: what to name out loud, where to say why, and what to hide first.
2. **Write My Guide.** Give it the recording or transcript. It writes the guide, shows where each step came from, and lists what it could not work out as questions.
3. **Update My Guide.** Use it when something changes. It shows what is new and what clashes with your old guide, and waits for you to choose. You keep one short guide, not a pile of videos.

## How to use it: 3 steps

1. **Open [PASTE.md](PASTE.md) and copy Box 1** into an AI chat. Name the job. Then record yourself doing it.
2. **Copy Box 2** into a chat with your recording or transcript. Answer its questions.
3. **Copy only the guide** into a new chat with one small real example. If the result is off, fix the guide with Box 3.

Already have a recording? Start with Box 2.

## A small example

From our test, with a made-up design studio. The person said:

> "Then I copy last month's invoice. No wait, not last month's, sorry, I use the blank template, the one called Invoice Blank."

> "Then I hit send."

The guide said:

> "2. Start each invoice from the blank template called "Invoice Blank". Do not copy last month's invoice."

> "9. Send. This step: stop and ask me first."

And where the person only said "I check it against that", the guide did not guess. It asked what "that" was.

## Be honest about what it is

- **A plain request already does much of this.** We also asked the same model to just "turn this transcript into instructions". It kept the correction, left out the password and asked good questions too. What our paste added is in [TEST.md](TEST.md): mainly the stop before sending, a source for each step, and fewer rules nobody said.
- **A transcript has no picture.** Anything you only pointed at is lost. That is why Box 1 asks you to say names out loud.
- **"Stop and ask" is an instruction, not a lock.** If an AI can really send or pay, also limit that in the app's own settings.
- **Hide private things before you record.** The pastes tell the AI not to repeat a password, but it would still be in your recording.
- **Someone else's video?** Learn from it for your own work. Do not pass their work off as yours.
- Tested on one model (claude-sonnet-5-5) through the API, 42 calls, with written transcripts of made-up jobs. We did not test real video.

## Where the idea comes from

- [Riley Brown (@rileybrown)](https://x.com/rileybrown/status/2136527574574461122) wrote that he no longer writes skills for his agent. He sends it Loom videos, and sometimes talks through a YouTube edit he likes, scene by scene.
- In the replies, [@trumpetisawesom](https://x.com/trumpetisawesom/status/2136560541032214905) asked how to stop the instructions getting too long with each new video. That led to Box 3.
- [Scott Polen (@spolen23)](https://x.com/spolen23/status/2136550622329450515) wanted a file he can open and fix, not a 10 minute video to rewatch. [@zhl2091844](https://x.com/zhl2091844/status/2136548477949899057) suggested turning each video into a reusable checklist. That led to Box 2.

The pastes are our own wording. None of these people has reviewed or endorsed this package.

Nearby on this shelf: [Skill Card](https://github.com/gregsonworks/starter-shelf/tree/main/packages/skill-card) starts from a correction you typed. [Clip Picker](https://github.com/gregsonworks/starter-shelf/tree/main/packages/clip-picker) finds the best moments in a long video.

## License

MIT. See [LICENSE](LICENSE).
