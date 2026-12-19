# Webhook Replay

Three pastes that help a coding agent work from what a service actually sends to your app, instead of guessing, and check that repeated or tampered webhook deliveries are handled safely.

A webhook is a message a service, such as a payment provider, sends to your app when something happens, like a payment going through. When you ask a coding agent to connect your app to such a service, the agent often writes the receiving code from the docs or from memory. If the real message looks different, or arrives more than once, things break quietly: a subscription does not unlock, or a customer gets three welcome emails.

Developers answering this on X kept coming back to the same setup: receive the service's test webhooks on your own computer, save each one exactly as it arrived, give the saved copies to the agent, and replay them in tests.

Webhook Replay turns that setup into pastes:

- **Plan before building.** The agent asks what you have, and plans how to capture real deliveries instead of inventing their shape.
- **Keep the raw message.** Signature checks need the body exactly as it arrived, so the plan saves each delivery before anything parses it.
- **Replay and tamper checks.** The same delivery sent three times should change things once. A body with one byte changed should be rejected.
- **Clean saved copies.** Secrets and personal details are removed before a saved delivery is kept or shared.

No code in the package. No install. Works with any AI chat or coding agent.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Webhook plan (before the agent builds the handler).** The agent asks which service and events matter, whether you can receive test webhooks locally, and what you have saved. It plans how to capture deliveries and lists the checks: real shape, replay, changed body, missing or wrong signature, out of order, and not trusting a success page.
2. **Saved delivery check (when you have saved deliveries).** Paste saved deliveries, handler code, or test results. It lists what each delivery contains, points out repeats, marks handler safeguards FOUND, MISSING or CANNOT TELL, and marks each test PASSED, FAILED or NOT RUN.
3. **Webhook rules for the coding agent (once, into AGENTS.md or CLAUDE.md).** A short block so the agent keeps working from saved deliveries, checks signatures, handles repeats safely, and reports NOT RUN for tests it skipped.

## How to use it: 4 steps

1. **Plan.** Paste Box 1 into your coding agent's chat and answer its questions.
2. **Capture.** Receive a few test webhooks on your computer, using the service's test mode, its command line tool, or a tunnel. Save each one raw, then remove secrets.
3. **Check.** Paste the saved deliveries, and later the code and test results, into Box 2.
4. **Keep the habit.** Paste Box 3 into the project's agent rules once.

## Be honest about what it is

- It does not receive, send or replay webhooks. Your app, the service's tools, and your tests do that. These pastes plan and review that work.
- It reads what you paste. If you paste only docs, it cannot know what the service really sends.
- A passed local test is not proof that production works. Do one end to end run against the service's sandbox before you rely on it.
- Removing secrets is your step too. Check saved files before you commit or share them.
- It is a request to your AI, and AI can make mistakes. Read the plan and the results before you act on them.
- Do not paste live keys, signing secrets or customer details into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

Razu (@Razumasu) asked on X on Dec 16, 2026 (7:01 PM Phoenix time): ["When you get a coding agent to integrate a web application with a service that sends webhooks, how do you let the agent know what actually came back from the service? Do you give it access to a test environment somewhere or do you have the whole thing running locally?"](https://x.com/Razumasu/status/2133382042674942335)

In the replies, developers described saving real deliveries for the agent:
- Kaya (@jacksunny18): ["Tunnel to localhost and append each raw webhook (headers + body) to a log file the agent greps. Signature checks need the unparsed bytes, so the captured payload is the spec; replaying one beats shared staging access."](https://x.com/jacksunny18/status/2133601175920599184)
- Emrah Hizarci (@ehizarci): ["I forward the provider's webhooks to localhost with their CLI or a tunnel, and the handler writes every raw payload to a file before parsing. The agent reads those files, and the good ones become test fixtures, so it stops needing the live service."](https://x.com/ehizarci/status/2133413204927594985)
- ni ba ba (@2025Null): ["I keep a few real payloads as fixtures too. Then I replay the same payload twice and check a duplicate doesn't get applied again, and I change one byte of the body to confirm the signature check rejects it."](https://x.com/2025Null/status/2133404836271985145)
- Alex (@Alex7647276771) and Arnold Okoye (@jahcoins3) also suggested saving real payloads as fixtures, with one end to end sandbox run before merging.

Two later posts pointed at the same weak spots. Yeonwoo (@yeonwoo_cutie) [warned against unlocking paid features on the success redirect page instead of a verified webhook](https://x.com/yeonwoo_cutie/status/2134141171353969004). Jeet (@jeetvanii) [suggested a regression test: send the same webhook 3 times and check the user got 1 welcome email](https://x.com/jeetvanii/status/2134277101163585779).

We wrote those answers up as pastes anyone can use. This is not a product and it does not connect to any service.

Nearby on the shelf: [Done Receipt](../done-receipt/) checks proof that work is finished. [Only What I Asked](../only-what-i-asked/) catches changes an agent made beyond the task.

The people named above have not reviewed or endorsed this package.

## License

MIT. See [LICENSE](LICENSE).
