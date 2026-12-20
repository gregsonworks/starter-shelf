# What I Meant

Three pastes that let you keep writing short, rough requests to your AI, while it checks that it understood what you really meant before it starts.

You type "fix this issue" or "make the email better" and the AI does something, just not the thing you had in mind. Writing a long, careful prompt every time fixes that, but it takes the time you wanted the AI to save you. So most people give up and redo the work.

What I Meant puts the checking on the AI's side. You paste one block once, into a chat or into your AI's custom instructions. After that, you write the way you always write. When your request could mean more than one thing, the AI answers with a short card before it does anything:

- **WHAT I HEARD**: your request, in your words.
- **WHAT I THINK YOU MEAN**: its best reading, in one plain sentence.
- **WHAT I WOULD DO**: the steps or the result it plans to give you.
- **WHAT I WOULD NOT TOUCH**: things next to the job it will leave alone.
- **ASSUMING**: the guesses it is making, each one marked GUESS.
- **ONE QUESTION**: only if your answer would change the result. Otherwise "none".

You reply **yes**, **no**, or fix the part it got wrong. If your request was already clear, it skips the card and just does the work.

No code. No install. Works in ChatGPT, Claude, Grok, Gemini or any other AI chat, with a short block for coding agents.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Check What I Meant (any AI chat).** Paste it at the start of a chat. From then on, short or unclear requests get the card first. Clear requests go straight through, so you are not slowed down on every message.
2. **My Usual Way (standing note).** The AI interviews you with a few short questions about what you usually ask for, what "good" looks like to you, and what it should never do without asking. It writes a short note you can paste at the top of future chats or into your AI's custom instructions, so it guesses right more often.
3. **Short request rules for agents (AGENTS.md, CLAUDE.md, custom instructions).** A short block that tells the AI to read a vague request, say what it thinks you mean, ask at most one question, and wait for your yes before it changes anything.

## How to use it: 3 steps

1. **Copy** Box 1 from [PASTE.md](PASTE.md).
2. **Paste it** into a new AI chat.
3. **Write your requests the way you normally do.** When a card comes back, reply yes, no, or correct it.

Want it to remember your usual way of asking? Paste Box 2 in a chat, answer its questions, and keep the note it writes.

Commands you can say: **card** makes it show the card even for a clear request. **just do it** skips the card for this one request. **what I meant off** turns the check off.

## Be honest about what it is

- It is a request to your AI, not a setting. AIs can still misread you, and a long chat can drift. Say **card** to see what it thinks you mean at any time.
- A card is the AI's reading of your words. It is not proof that the work will come out right. Check the result yourself.
- It does not make your requests longer for you to write. It makes the AI ask before it guesses.
- It asks at most one question at a time, so it should not turn into an interview. If it keeps asking, say "just do it" or "stop asking".
- Do not paste passwords, keys or private customer details into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

On Dec 20, 2026, [Ayush Kumar (@ayush_mishra_93)](https://x.com/ayush_mishra_93/status/2134602132989095961) asked: "is there a way to customize my ai like claude code? most of the time i write like fix this issue, and it doesn't get what i really wanted to say. i don't like spending time in making the best prompt and if i have to spend 15 minutes to write prompt, then what's the use of ai?"

In the reply, [Kaya (@jacksunny18)](https://x.com/jacksunny18/status/2134603318244892970) suggested keeping standing context in a rules file and, for vague fixes, having the AI list what it would touch and confirm before editing.

Credit to them for naming the problem and the fix. The pastes here are our own wording and a plain-chat version for anyone, not only coders. Neither of them has reviewed or endorsed this package.

Nearby on this shelf: [Only What I Asked](https://github.com/gregsonworks/starter-shelf/tree/main/packages/only-what-i-asked) keeps an agent from changing more than you approved once the job is understood. What I Meant comes one step earlier: making sure the job is understood at all. [Skill Card](https://github.com/gregsonworks/starter-shelf/tree/main/packages/skill-card) turns a correction you keep making into a card for your next chat. [Fixed Means](https://github.com/gregsonworks/starter-shelf/tree/main/packages/fixed-means) agrees what "fixed" means before work starts.

## License

MIT. See [LICENSE](LICENSE).
