# First-User Walk

You shipped a change to your app. The tests passed. But did anyone walk through it like a brand new visitor and press every button?

First-User Walk is one paste for an AI that can browse the web. You give it the address of your app. It pretends to be a first-time visitor, looks at what is on the page, presses what it finds, fills forms with fake data, follows each link once, then tries the one thing a new person came to do. It sends back a plain list of what broke, what was odd, what worked, and what it did **not** test.

No code. No install. A few minutes after each release.

## What you get back

- **BROKE:** dead buttons, errors, dead links, forms that lose your data, dead ends. Each row says what it did, what it expected, what happened, the page address, and a screenshot (or the words on screen when it cannot take one).
- **ODD:** confusing words, buttons that do something other than their label, slow or silent steps.
- **OK:** what it tried that worked, so you know what was covered.
- **NOT TESTED:** everything it could not or should not do, and why.
- **THE GOAL:** could a new person do the main thing, and where they would give up.
- **FIX FIRST:** the top three fixes, each one sentence you can hand to your builder.

## How to use it: 5 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste in a fresh chat** with an AI that can open pages and click (a browser agent). If yours cannot, the paste switches to a guide mode where you do the clicking.
3. **Say walk** and give the address of your app. Tell it in one line what a new person should be able to do.
4. **Let it go.** It asks before anything that sends, buys or deletes, and uses fake test data only.
5. **Read FIX FIRST** and send it to whoever builds the app. Run it again after the fix.

## Be honest about what it is

- It is one visitor on one device, driven by an AI. It is not a full test, and it does not replace one.
- It will not log in as you, pay, send real messages, or try to break in. Anything behind a login or a payment is marked NOT TESTED.
- Its screenshots depend on your AI. Some chats cannot take them, and then it quotes what was on screen.
- AI browsers sometimes miss a button or misread a page. Treat a BROKE row as "go and look", not as proof.
- Only use it on apps you own or have permission to test.

## Where the idea comes from

[@weswinder](https://x.com/weswinder/status/2131161841472815605) asked for an agent that clicks through your deployed app like a first-time user, tries every button and form, and sends a list of everything that broke. [@AdamLeapN](https://x.com/AdamLeapN/status/2130782784931426407) asked for the same after every merge, with a screenshot, not just a claim it worked. [@myselfbipul](https://x.com/myselfbipul/status/2131426284064629207) asked for a tool that explores after each release. Paid tools for this exist and are the right answer for teams who want it automatic. This is the free paste version for people who just want a first look.

We took the problem and the report shape (what broke, with proof), not anyone's text. The people named above have not reviewed or endorsed this package.

## What it will not do

- It will not run on a schedule or watch your deploys by itself. You run it.
- It will not replace automated tests.
- It will not test anything that needs your real account, card or inbox.
- It will not prove your app is bug free.

## Tested?

Yes, through the API, on a made-up page description only, because the test chat had no browser. That checks that it follows the report shape, refuses to invent results, marks things NOT TESTED honestly, and switches to guide mode. It has **not** been run on a live app with a real browser agent. See [TEST.md](TEST.md) and [test-runs](test-runs/). A real browser agent may behave differently.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

MIT licensed. See [LICENSE](LICENSE).
