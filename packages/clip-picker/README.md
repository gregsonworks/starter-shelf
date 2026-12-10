# Clip Picker

One paste that reads a transcript of a long video, with timestamps, and picks the 3 to 5 strongest moments for a short clip of 15 to 45 seconds. For each moment it gives you the exact start and end timestamps, why it stands alone, a hook for the first 3 seconds, on-screen text and a caption. It only quotes lines from your transcript. You choose the moments, you cut the clips, and you decide what gets posted.

Long videos are full of good short moments, but finding them by scrubbing through the video takes time. If you have the transcript with timestamps (YouTube's transcript panel, or a captions file such as .srt or .vtt), you can paste it into any AI chat with this paste and get a short list of moments to look at first.

You paste one block of text into ChatGPT, Claude, Grok, Gemini or any other AI chat. Then you paste the transcript with timestamps. It replies with the picks and a short checklist to go through before you post.

No code. No install. About one minute to set up.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What you get for each moment

- **Start and end**: timestamps copied from your transcript, and the length in seconds.
- **Lines in the clip**: the transcript lines inside the clip, quoted word for word.
- **Why it stands alone**: one or two plain sentences.
- **Needs context?**: a flag when the moment depends on something said earlier or later, with what is missing and a wider start or end if one fits within 45 seconds.
- **Hook for the first 3 seconds**: a line from the clip, quoted exactly, that can open it.
- **On-screen text**: 3 to 8 words. If it is not the speaker's words, it is labeled "written for the clip, not a quote".
- **Caption**: 1 or 2 short sentences for the post, with no invented numbers.

After the picks it prints a short checklist:

1. **Rights**: do you have the rights to clip this video, or the permission of the clipping program you are working for?
2. **Rules**: have you read the rules of each platform you will post on, and of any clipping program you are working for?
3. **Fair cut**: does the cut change what the speaker meant?

## Who is on the desk

- **Desk**: the only role that talks to you. Asks short questions and brings you the picks.
- **Picker**: reads the transcript and finds candidate moments.
- **Quoter**: copies the exact lines and timestamps for each pick.
- **Checker**: before you see the picks, checks every quote, timestamp, length and claim against the transcript.

It is one AI playing these roles in one chat, not four separate AIs.

## How to use it: 4 steps

1. **Get the transcript with timestamps.** On YouTube, open the video, click "...more" under the video, then "Show transcript". Copy the transcript with its timestamps. A captions file (.srt or .vtt) works too.
2. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
3. **Paste.** Open a new chat in your AI app, paste, and press enter. It replies that Clip Picker is ready.
4. **Paste the transcript.** You get 3 to 5 picks. Say "more" for other moments, "shorter 2" or "longer 2" to adjust one, or "caption 3" for more caption options.

Commands you can use any time: "pick", "more", "shorter 2", "longer 2", "caption 3", "checklist", "start over".

## What a pick looks like

This is from a test run with a made-up podcast transcript. The show, the host and the guest are invented.

```text
Moment 3
- Start: 1:39
- End: 1:55
- Length: 1:39 to 1:55 = 16 seconds
- Lines in the clip, quoted exactly:
  "[1:39] Sam: And what if the plan falls apart in the middle of the week?"
  "[1:43] Priya: I keep one backup meal that takes ten minutes. For me, that's pasta and a jar of sauce."
  "[1:50] Priya: A backup meal is not a failure. It's part of the plan."
- Why it stands alone: It has a question, a practical answer and a short closing line you can remember.
- Needs context?: No.
- Hook for the first 3 seconds: "And what if the plan falls apart in the middle of the week?"
- On-screen text: "A backup meal is not a failure."
- Caption: Priya keeps one backup meal that takes ten minutes. Hers is pasta and a jar of sauce.
```

The full test run is in [test-runs/anthropic-main.txt](test-runs/anthropic-main.txt).

## Pick your version

| Version | Best for | Extra | File |
|---|---|---|---|
| Main | Any long video with a transcript | The picks and checklist above | [PASTE.md](PASTE.md) |
| Your own long video | A creator clipping their own podcast, tutorial, livestream or talk | Looks for moments that make a stranger curious about the full video, and reminds you to check music, guests and footage made by other people | [variants/own-video.md](variants/own-video.md) |
| Clipping for a program | A clipper working for a clipping program or campaign | If you paste the program's own rules, it checks each pick against them, quoting the rule it used. If you do not, it says it does not know them | [variants/clipping-program.md](variants/clipping-program.md) |

Use one version per chat.

## Optional check of the finished clip

Once you have cut a clip, [ClipGate](https://github.com/gregsonworks/clipgate) is an optional technical check of the finished video file. Its README says it "watches a finished video render the way a viewer would and grades it against what was ordered: every asset present, every clip playing, nothing silently broken." It is a separate tool that you install (Python and ffmpeg), it is licensed AGPL, and it does not pick moments, check rights or judge whether a cut is misleading. Clip Picker does not need it.

## Where the idea comes from

Inspired by public talk about clipping programs, not affiliated. We make no claim about any clipping program's terms, pay or rules. Clip Picker is our free plain-chat version of the first step: finding the moments worth clipping.

## Honest limits

- It only reads the transcript you paste. It does not watch the video, so it cannot see what is on screen, who is speaking if the transcript does not say, or how something was said.
- Timestamps are only as good as the transcript. If the transcript marks time every 30 seconds, the start and end can only be as exact as those marks. It does not make up times between timestamps.
- Auto-generated transcripts can have wrong words. Check the quoted lines against the video before you use them.
- "Strongest" is a judgment. Another person, or another AI, may pick different moments.
- It does not cut, edit or post video. You do that yourself.
- It does not know your rights, or any platform's or clipping program's rules. The checklist reminds you to check them. It is not legal advice.
- It can still misquote or misjudge. Read the picks before you use them.
- We tested it through the API on one model (claude-sonnet-5-5), not inside the ChatGPT, Claude, Grok or Gemini apps. Those apps add their own instructions, so results there can differ a little. All test transcripts were made up.

## Test

See [TEST.md](TEST.md) for how we checked it.

## License

MIT. See [LICENSE](LICENSE). Free to use, copy, change and share.
