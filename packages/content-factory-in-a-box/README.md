# Content Factory in a Box

One paste that turns one piece of your own material into a week of content.

You paste one block of text into ChatGPT, Claude, Grok, Gemini or any other AI chat. Then you paste something you already have: a voice memo transcript, rough notes, an old post, a blog, a talk, or just an idea. The AI runs it through a small line of stations:

- **Sorter**: pulls out the usable parts of your material: the main point, supporting points, stories and good lines.
- **Planner**: picks 7 different angles, one for each day, and gives each day a format.
- **Writer**: writes all 7 pieces in full, in your voice.
- **Checker**: grades every piece against a 5 question quality check and sends weak pieces back once.

You get a 7 day table and 7 finished pieces, ready for you to review and post yourself.

No code. No install. It takes about one minute to set up.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## Why it works this way

The hard part of posting every day is not writing. It is coming up with something to say, again and again. Content Factory in a Box starts from material you already made, so the ideas are yours. The Checker makes sure the week does not repeat itself and that the AI does not add facts, stories or numbers you never said.

## How to use it: 3 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in your AI app, paste, and press enter. It replies that your content factory is ready.
3. **Feed it.** Paste one piece of your own material. You get 7 days of content in one reply.

That is it. You can use "redo day 3", "shorter", "more like me" and "new week" any time.

**Tip:** if you record voice memos, most phones can turn them into text. Paste that text in as your material.

## Pick your version

| Version | Best for | What the week looks like | File |
|---|---|---|---|
| Main | Any kind of post | 7 pieces, one per day, mixed formats | [PASTE.md](PASTE.md) |
| Short video | TikTok, Reels, Shorts | 7 short video scripts: hook, what to say, what to show, caption | [variants/short-video.md](variants/short-video.md) |
| Newsletter | Newsletters and email to readers | 1 main issue plus 6 supporting pieces | [variants/newsletter.md](variants/newsletter.md) |
| Small business | Shops, cafes, salons, trades | 7 posts with a healthy mix, at most 2 offer posts, each with a photo or video idea | [variants/small-business.md](variants/small-business.md) |

Use one version per chat.

## Example session

This is a shortened version of a real test run (claude-sonnet-5-5, Dec 7, 2026). Your AI's wording will be a little different. The full transcript is in [test-runs/anthropic-main-3.txt](test-runs/anthropic-main-3.txt).

> **You:** *(paste the block from PASTE.md)*
>
> **AI:** [Sorter] Your content factory is ready. Paste one piece of your own material (a voice memo transcript, notes, an old post, a blog, or just an idea) and I will turn it into 7 days of content.
>
> **You:** Here is a transcript of a voice memo I recorded this morning: "So the thing I keep telling new dog owners is stop buying the expensive puzzle toys first. What actually tires a dog out is sniffing. Ten minutes of letting your dog sniff the grass on a walk does more than a long run. I learned this the hard way with my beagle, Max. We did an hour at the dog park every day and he still chewed the couch. Then a trainer told me to slow the walks down and let him sniff every tree. Two weeks later, calmer dog, no more couch. Also, feed one meal in a snuffle mat. Cheap, easy, and it buys you twenty quiet minutes." I post on Instagram and X. Make my week of content.
>
> **AI:**
> [Sorter] Main point: sniffing, not puzzle toys, is what tires a dog out. Found 4 supporting points, 1 story (Max the beagle) and 2 quotable lines.
> [Planner] 7 different angles planned across Instagram and X. No offer in your material, so no offer day.
> [Writer] 7 pieces written.
> [Checker] Compared every piece with your memo line by line. Nothing invented. Details I didn't have are left as [blanks].
>
> **YOUR WEEK**
>
> | Day | Angle | Format | Goal |
> |---|---|---|---|
> | 1 | Stop buying expensive puzzle toys first | Instagram Reel script | Teach |
> | 2 | Max and the couch: the full story | X thread | Tell a story |
> | 3 | Ten minutes of sniffing beats a long run | Instagram carousel | Teach |
> | 4 | The snuffle mat meal: twenty quiet minutes | X post | Teach |
> | 5 | Slow the walk down, sniff every tree | Instagram photo post | Teach |
> | 6 | An hour at the dog park was not the answer | X post | Start a conversation |
> | 7 | Try it for two weeks | Instagram post | Start a conversation |
>
> **DAY 1: Instagram Reel script**
> **On screen (first 2 seconds):** New dog? Don't buy the expensive puzzle toy yet.
> **Say to camera:** I keep telling new dog owners the same thing. Stop buying the expensive puzzle toys first. What actually tires a dog out is sniffing. Ten minutes of letting your dog sniff the grass on a walk does more than a long run. So before you spend a dollar, slow the walk down. Let them sniff.
>
> *(Days 2 to 7 follow, each written in full.)*
>
> **NOTE**
> **What was checked:** All 5 questions came back PASS. Times and amounts are exactly as you said them: ten minutes, an hour, two weeks, twenty quiet minutes.
> Nothing has been posted. You post it.

## Honest limits

- It is one AI running a line of stations in one chat, not several separate AIs. The value is the structure: sort, plan, write, check.
- It only knows what you give it. If your material is thin, the week will be thin. Give it more detail for a better week.
- It cannot post or schedule anything. You review and post.
- It can still be wrong. The Checker looks for invented facts, but read the week before you post it.
- In a very long chat, an AI can drift. If it stops following the steps, paste the block again or start a new chat.

## Test

See [TEST.md](TEST.md) for how we checked it.

## License

MIT. See [LICENSE](LICENSE). Free to use, copy, change and share.
