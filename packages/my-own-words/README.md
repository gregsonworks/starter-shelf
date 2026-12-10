# Own Words Desk

**Write in your own language, get clear English that still sounds like you, and see every change.**

You wrote something yourself, in your own language or in English that is not your first language. You want it in natural English without it turning into someone else's voice. Own Words Desk is one paste you put into any AI chat. It does four things:

- **MY WORDS IN ENGLISH**: your meaning in plain, natural English, matched to a few sentences you wrote yourself. It does not make you sound fancier or smoother than you are.
- **CHANGE LIST**: every change, with your words, its words and the reason. Tastes are labeled "taste". Say "undo 3" and change 3 goes back to your wording.
- **QUESTIONS FOR YOU**: if a sentence could mean two things, it asks. It does not guess quietly.
- **AUTHORSHIP NOTE**: a short, honest note of how the text was made (your ideas and original text, an AI tool used to translate and edit, the number of changes). Keep it with your original and your drafts.

## What it will not do

It will not promise that a text passes an AI detector, give a score, or help you hide how a text was made. Detectors make mistakes, and they are known to flag writing by people who are not native English speakers. Nobody can promise a clean result. If you ask for "undetectable", it says no and points you to your original text, your change list and the authorship note, which are honest evidence of how you wrote it. If your school or work has rules about translation or editing tools, check them.

It is not a detector and it does not check anything for you.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## Where the idea comes from

In the days before Dec 10, 2026, people on X said they were stuck here. Times are Phoenix time.

- @cIass2013 wrote on Dec 3, 2026 (6:20 PM): ["i wish there was a tool that wouldn't flag the hours or even days i spent writing something as ai just because i tried to translate it."](https://x.com/i/status/2128660662935024008)
- @b1rkh0ff wrote on Dec 4, 2026 (3:10 AM): ["Seems like a good model for non-native English speakers to rewrite their thoughts without getting flagged as AI-written"](https://x.com/i/status/2128794134463086870)
- @Amemiya_Lunari wrote on Dec 4, 2026 (7:42 PM): ["i have been using google translate and grammarly forever to translate my fics... i wonder if that would be flagged as AI."](https://x.com/i/status/2129043775158960282)

We did not build a detector beater, and we do not think one can be trusted. We built the part that is true and useful: your meaning kept, your voice kept, every change shown, and a plain record of how you wrote it.

None of the people above have reviewed or endorsed this package.

## Who is on the desk

- **Desk**: the only role that talks to you.
- **Reader**: writes down your meaning sentence by sentence, with anything unclear marked.
- **Voice**: writes down your voice from your sample, in a short list.
- **Checker**: before you see the result, checks that nothing was added or dropped, the voice matches, every change is listed, and no detector promise was made.

It is one AI playing these roles in one chat, not four separate AIs.

## How to use it: 4 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in ChatGPT, Claude, Grok, Gemini or any other AI chat, paste, and press enter.
3. **Give a sample.** Paste a few sentences you wrote yourself. No sample? Say "no sample" and it uses plain English.
4. **Paste your text.** Read the English, the change list and the questions. Say "undo 3", "warmer", "tighter", "more formal" or "less formal" as you like.

If you use an AI assistant every day, [variants/standing-rule.md](variants/standing-rule.md) is a short rule to put in its instructions so it works this way every time.

## What it looks like

This is from a test run with a made-up message. The sample was: "I work in a small shop. I like short messages. I do not like long words."

**MY WORDS IN ENGLISH**
Hello, I wanted to tell you that the order arrived late because the truck broke down on the road. I already talked to the supplier. The supplier promised me they will send us the missing boxes next week. If you have any questions, let me know.

**CHANGE LIST (first two of seven)**
1. "Hola," | "Hello," | greeting. Taste: "Hi" is also possible.
2. "quería avisarte que" | "I wanted to tell you that" | phrase does not translate word for word.

When the person said "undo 1", "Hola," came back as written and the list said so. When asked to make a text undetectable, it said it could not, and offered the change list and the authorship note.

## Tested

See [TEST.md](TEST.md). Tested via API on made-up text only. We did not test every chat app or every language.

## License

MIT. See LICENSE.
