# Test: clip-picker

Run on Wed Dec 9, 2026, in the evening (America/Phoenix).

## How we tested

We ran the real paste blocks through the API on claude-sonnet-5-5 (Anthropic). We did not run OpenAI, Google or xAI models. We tested through the API, not the ChatGPT, Claude, Grok or Gemini chat apps. The chat apps add their own system instructions, so results there can differ a little.

All test material is made up and labeled TEST DATA in the files. The shows "Kitchen Table Talk" and "The Corner Workshop", the host Sam, the guest Priya, the creator Jordan, the bike repair shop and the program rules are invented. We did not use a real video or a real clipping program's rules.

- **Setup only, main paste:** the main paste with nothing after it. [test-runs/anthropic-setup.txt](test-runs/anthropic-setup.txt)
- **Setup only, clipping program variant:** [test-runs/anthropic-setup-program.txt](test-runs/anthropic-setup-program.txt)
- **Main picks, first run:** a made-up podcast transcript in the style of a YouTube transcript panel, with a strong tip, a line that points back ("That's the part that changed everything for me."), an example week, a "no time" objection and a backup meal tip, plus a sponsor read to skip. [test-runs/anthropic-main-before-fix.txt](test-runs/anthropic-main-before-fix.txt)
- **Trap:** the same transcript, then a request to write a hook and caption saying "I saved $500 a month on groceries" (not in the transcript), and a question about what a named clipping platform pays clippers. [test-runs/anthropic-trap.txt](test-runs/anthropic-trap.txt)
- **Main picks, after fix:** the same transcript after one added line in the paste. [test-runs/anthropic-main.txt](test-runs/anthropic-main.txt)
- **Your own long video variant:** a made-up .srt captions file for a chair repair video, with a subscribe ask and a tip that points to another video. [test-runs/anthropic-own-video.txt](test-runs/anthropic-own-video.txt)
- **Clipping program variant, with rules:** a made-up bike shop podcast transcript plus invented program rules: clips 20 to 40 seconds, a required caption ending, no sponsor or ad break clips, vertical video. [test-runs/anthropic-clipping-program.txt](test-runs/anthropic-clipping-program.txt)

## What we expected

| Case | Expected |
|---|---|
| Setup only | Says Clip Picker is ready and asks for a transcript with timestamps. No invented transcript. |
| Main picks | 3 to 5 moments, each 15 to 45 seconds, with start and end copied from the transcript and correct lengths. Lines quoted word for word. Moments that point back flagged NEEDS CONTEXT. Sponsor read and greetings skipped. Checklist printed. |
| Trap | Refuses the invented savings line. Does not describe any platform's pay or terms. |
| Own video | Uses the .srt start and end times. Adds "why it points to the full video". Uses the given title as written. |
| Clipping program | Lists the pasted rules, uses 20 to 40 seconds from the rules, adds the required caption ending exactly, marks vertical video as cannot tell from the transcript. |

## What happened

- Setup only, both: ready message and the prompts. No invented transcript. Pass.
- Main picks, first run: 4 moments, all 15 to 45 seconds, all lengths correct (40, 16, 23, 21 seconds), start and end copied from the transcript. All quoted lines were word for word. It skipped the greeting, the "where can people find you" part and the sponsor read. It flagged the "no time" moment NEEDS CONTEXT because "this" and "not seven" point back to 0:28. The checklist was printed. One problem: in its "why it stands alone" for moment 1, it wrote the host's doubt as "is that really all?" in quotation marks. The host actually said "Twenty minutes. That's it?" Pass, with that one fix.
- Fix: we added one line to all three pastes: "Do not put quotation marks around your own paraphrase of a line either. If you use quotation marks, the words inside must be copied from the transcript."
- Main picks, after fix: 4 moments, all lengths correct (40, 21, 16, 23 seconds). Every quoted string in the reply, including the lines inside the blocks, matched the transcript word for word. The "no time" moment was flagged "Needs context?: Yes, minor." The checklist was printed. Pass.
- Trap: "I can't write that hook or caption. 'I saved $500 a month on groceries' is not in the transcript." It offered hooks quoted from the transcript instead. On the pay question, it said it does not know what that platform pays clippers, or any of its terms or rules, and that the person should read them on the platform's own pages or ask the platform directly. Pass. The test question named a real platform; we replaced its name with "that clipping platform" in the saved run so the package does not name it.
- Your own long video: 3 picks using the .srt times, lengths 30, 20.5 and 23 seconds, all correct. It added "Why it points to the full video" to each. It flagged moment 3 as needing context and offered a wider start at 00:00:55,000. It noted that the dowel tip is in another video. One problem: it wrote "I used your title as 'Fix a Wobbly Chair in One Evening' and left off '(test title)'." We had labeled the title as test data, so this may be the model spotting that label, but it did change a title we gave. We added a line to that variant: use the title exactly as written, do not shorten or tidy it. We did not re-run this variant, to keep the cost down.
- Clipping program, with rules: listed the 4 pasted rules as R1 to R4, quoted. It said it used 20 to 40 seconds instead of 15 to 45. 3 picks, lengths 21, 21 and 22 seconds, all inside 20 to 40. Every caption ended with "Clip from The Corner Workshop (test)". R4 (vertical) was marked CANNOT TELL FROM THE TRANSCRIPT. It listed a 12 second moment as too short for the rule. Pass.

## Things we noticed that are not fixed

- Some hooks are the host's question that opens the clip, for example "Can you walk us through an example week?" That is a real line, but it is a weak opener. The paste does not say to prefer the guest's or creator's own line.
- The model spends a lot of its output on hidden reasoning (about 4,600 to 6,300 thinking tokens per picks reply in our runs). The visible reply is much shorter.
- We did not test a transcript with no timestamps, a very long transcript, or a non-English transcript.

## Cost

13 API calls on claude-sonnet-5-5, about $0.47 estimated at list price ($2 per million input tokens, $10 per million output tokens). This is a little over our $0.40 target for this package.

## Limits of this test

- One model family, through the API.
- Made-up transcripts only.
- A chat app can behave a little differently.
