# Rules Diet

You gave your AI a list of rules a long time ago. The AI got an upgrade. Do the old rules still help, or are they holding the new one back?

Rules Diet is one paste for any AI chat. You paste your own rules (custom instructions, a system prompt, an AGENTS.md file, a "how to talk to me" note). It sorts every rule and tells you which ones are worth trying without. Then it gives you a two-minute test so you decide with your own eyes.

Many rules were patches. "ALWAYS use bullet points." "Think step by step." "Be concise but thorough." They helped an older model. On a newer one they can pin the AI to a stiffer, worse default. Nobody can tell you that for sure about your setup, so this package does not guess. It sorts, then helps you test.

The desk labels each rule:

- **KEEP SAFETY**: about sending, deleting, spending or private information. Never suggested for removal.
- **KEEP FACT**: something the AI cannot know unless you say it (your business, your tools).
- **TEST REMOVE**: a broad style or "how to think" rule that is worth trying without.
- **SHOUTING**: capitals and CRITICAL on a rule that is not about safety.
- **STOPS TOO OFTEN**: makes the AI ask you before work you could check afterwards.
- **REPEAT** and **CONFLICT**: rules that say the same thing, or fight each other.
- **UNCLEAR**: it asks you one question.

You get a **SLIM COPY** (marked DRAFT, with a list of what was removed so you can put it back) and a **three-task test**: run three real jobs with your old rules and with the slim copy in separate fresh chats, and score which needed less editing.

No code. No install. About five minutes.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## How to use it: 4 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in your AI app, paste, press enter. It replies that the desk is ready.
3. **Paste your rules.** Say which AI they were written for and roughly when, if you know.
4. **Decide, then test.** Answer its questions, say "slim it", and run the three-task test. If the slim copy is not at least as good, put rules back one at a time.

## Where the idea comes from

On Dec 11, 2026 a new OpenAI model, GPT-6.3 Astra, launched, and people on X started writing about migrating old rulebooks. The clearest write-up we found is by seeco (@seeconvm): ["GPT-6.3 Astra punishes you for prompting it like 6.2. your old AGENTS.md rules pin it to a worse default."](https://x.com/seeconvm/status/2131728137415282913) That article describes OpenAI's advice, as seeco reports it, to try removing broad formatting and style rules one at a time and compare results on the same tasks, and shows an audit prompt for coding repositories. Related posts on keeping agent rule files short: [0xkvro](https://x.com/0xkvro/status/2131709058394530010).

We took the idea, not anyone's text. This package is plain chat for anyone, not only people with a code repository, works with any AI and any rulebook, and never touches safety rules. We did not read OpenAI's guide ourselves, so this package makes no claim about what it says. seeco and 0xkvro have not reviewed or endorsed this package.

## What it will not do

- It cannot see your AI's settings or change them. You copy the slim version in yourself.
- It cannot run the test for you. Only you can, in your own app.
- It does not promise the slim copy is better. That is what the test is for.

## Tested?

Yes, through the API on made-up rules. See [TEST.md](TEST.md) and the [test-runs](test-runs/) folder. A chat app can behave a little differently.

MIT licensed. See [LICENSE](LICENSE).
