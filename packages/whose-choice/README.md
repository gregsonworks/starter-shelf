# Whose Choice

Three pastes that show you which parts of an AI's work you asked for and which parts it filled in, so you decide what stays.

You ask an AI for a page, an app screen or a document. It comes back looking finished. But it also picked the headline, added a section, chose the order and wrote a promise you never made. Because everything looks equally polished, it is hard to tell your ideas from its guesses, and easy to ship it as it is.

Whose Choice sorts the result into plain marks:

- **MINE**: you asked for it, with your own words quoted.
- **FILLED IN**: the AI chose it. Facts, numbers, prices, promises and quotes are flagged to check first.
- **CANNOT TELL**: your words could mean this or something else.
- **MISSING**: you asked for it and it is not there.

Then you say keep, cut or change, and it writes one message to send back to the AI that built it.

No code. No install. Works in ChatGPT, Claude, Grok, Gemini or any other AI chat, with a short rules block for coding agents.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Care Card (before the build).** Up to three questions. It writes down the two or three things you care about, what you do not want, and the choices you have left open. Then it gives you a message for the builder.
2. **Whose Choice (after the build).** Paste what you asked for and the result. It sorts the choices, waits for your decisions, and writes the message back.
3. **Show me what you filled in rules (for agents).** A short block that tells an agent to leave labeled blanks instead of polished guesses, and to list what it filled in.

## How to use it: 4 steps

Already have something an AI made? Start at step 2.

1. **Before you build, paste Box 1** from [PASTE.md](PASTE.md) into an AI chat and answer its questions. Send the message it writes to the AI that will build.
2. **When the work comes back, paste Box 2** into a new chat. Add what you asked for, in your own words, then the result: the text, a screenshot, or the page's wording.
3. **Answer by number.** For example: "keep 2 and 5, cut 3, 7 should be plain text."
4. **Send the message it writes** to the AI that built it.

## A small example

This is a made-up example, written by hand, not output from a model.

You asked: "Make a one-page site for my dog walking. Show my prices and a way to text me."

1. Price list. **MINE**: "Show my prices"
2. Text me button. **MINE**: "a way to text me"
3. Headline "Trusted by local families". **FILLED IN. CHECK THIS FIRST**: it is a claim you did not make.
4. A newsletter sign-up box. **FILLED IN**
5. Green and cream colors. **FILLED IN**

You reply: "keep 5, cut 4, 3 should just say Dog walking in Mesa." You get one message with those three decisions in it.

## Be honest about what it is

- It only knows what you paste. If you leave out a message where you asked for something, it may mark that part FILLED IN.
- A screenshot shows how something looks, not how it works. Choices hidden in code or settings will not show up unless you paste them.
- Filled in does not mean wrong. Some of the AI's choices may be ones you want to keep.
- It is a request to your AI, and AI can make mistakes. Look at the result yourself.
- The rules in Box 3 are a request, not a lock.
- Do not paste passwords or keys into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

On Dec 21, 2026, [Thariq (@trq212)](https://x.com/trq212/status/2135125305446859146) wrote that an agent follows his instructions but then adds its own take on the last mile, and that "it's hard to show which parts I put intention into vs which parts the model added".

The replies shaped the pastes:

- [Johnny (@J0hnnyChang)](https://x.com/J0hnnyChang/status/2135359495656427741) wanted a toggle that says "Hide everything nobody asked for."
- [Abhishek Sisodia (@abhirb)](https://x.com/abhirb/status/2135344737225707810) writes down the 2 to 3 things he really cares about before he opens an agent.
- [@xxxxxyy313](https://x.com/xxxxxyy313/status/2135341912148341029) wished the agent would leave a rough stub instead of a polished default.
- [Anuj Vaishnav (@anujvaishnav)](https://x.com/anujvaishnav/status/2135346161477362168) asked whether agents should have to surface their assumptions, like a diff you review.

Credit to them for naming the problem. The pastes here are our own wording. None of them has reviewed or endorsed this package.

Nearby on this shelf: [Only What I Asked](https://github.com/gregsonworks/starter-shelf/tree/main/packages/only-what-i-asked) is for changing something that already exists, and catches edits outside the approved scope. [What I Meant](https://github.com/gregsonworks/starter-shelf/tree/main/packages/what-i-meant) checks that the AI understood a request before it starts. [Second Look](https://github.com/gregsonworks/starter-shelf/tree/main/packages/second-look) checks finished work against rules. Whose Choice is for something new, where the AI had to fill gaps and you want to decide which of its choices become yours.

## License

MIT. See [LICENSE](LICENSE).
