# Spend Cap

Three pastes that help you set a real spending limit, a retry limit and a time limit for an AI agent that can spend money, without cutting off the retries it needs to finish.

An agent that calls paid APIs, rents a GPU, uses paid tools or starts paid jobs can keep going long after something breaks. A stuck loop that retries all night, or a job that runs while you sleep, can turn into a bill you did not plan for. And a limit that only sends you an email does not stop the spending.

Spend Cap helps you work out the numbers before the agent runs:

- **Per-job cap.** How much one job may cost, with room for the retries a normal job needs.
- **Retry ceiling.** How many times one step may be retried before the agent stops.
- **Per-task timeout.** How long one job may run.
- **Daily cap.** The most you are willing to lose in one day if something goes wrong.
- **Alert point.** A warning at half the daily cap. An alert alone does not stop anything.
- **Check before each paid step.** Estimate the next step's cost and do not start it if it would go over, because a limit checked only after a step lets the step that goes over still run.
- **Where the hard stop lives.** The limit the provider, the agent's own key, or your code enforces.

No install. Works in any AI chat, with a short rules block for agents.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Spend Cap planner (any AI chat).** It asks what your agent pays for, what a normal job costs, how many retries it needs, whether it runs while you are away, and the most you could lose in a day. Then it works out the limits, shows the math, writes a SPEND CARD, and checks the plan.
2. **Stop rules (AGENTS.md, CLAUDE.md, or the start of a job).** A short block that tells the agent your limits, to check the cost before each paid step, to count retries, to stop at the timeout, and never to raise a limit itself.
3. **Spend check (any AI chat).** Paste your limits and a run log or bill. It adds up the costs it can see and marks each limit KEPT, OVER or CANNOT TELL.

## How to use it: 4 steps

1. **Paste Box 1** from [PASTE.md](PASTE.md) into a new AI chat.
2. **Answer its questions** with your own numbers. If you do not know a cost, say so. It will not guess one.
3. **Set the hard limits** where they are enforced: a spend limit or budget at the provider, a separate key for the agent with its own limit, or a limit in your code or gateway.
4. **Add Box 2** to your agent's rules file, with your amounts filled in. After a run, use Box 3 to check what happened.

## Be honest about what it is

- A request in a prompt is not a hard stop. An agent can ignore instructions. The limit that protects you is the one the provider or your code enforces.
- It does not know prices. It uses only the numbers you give it, and prices change, so check your provider's pricing page.
- It cannot see your bills or your account. The Spend check only reads what you paste.
- Estimates can be wrong. Leave a margin, and start with a small test run to learn the real cost.
- It does not set anything for you. You set the limits.
- Do not paste passwords, keys or card numbers into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

The idea was passed to us by our Scout seat on Dec 18, 2026.

Three people on X asked how to set spending limits for agents:
- [DeRizvi (@Rizvi_On_X)](https://x.com/Rizvi_On_X/status/2132892661749367282), Dec 15, 2026: "how do you determine the appropriate spending limit for an autonomous agent?"
- [Tabish Syed (@Tabish_3008)](https://x.com/Tabish_3008/status/2132347351675396246), Dec 14, 2026: "How do you set a spending limit for an agent workflow without cutting off the retries it needs to finish reliably?"
- [Zeez (@bigzeez__)](https://x.com/bigzeez__/status/2133438116773908769), Dec 17, 2026: "Is there a built-in spending limit you can set for an AI agent before it launches a GPU."

Others described what helps:
- [SimpleTechOps (@SimpleTechOps)](https://x.com/SimpleTechOps/status/2133979368875827597), Dec 18, 2026: three hard stops before running a coding agent on CI or a metered API, "A spend cap that halts jobs (not just an email alert)", "A max retry limit so broken builds can't loop overnight", and "A per-task timeout".
- [Ethos Engine AI (@EthosEngine)](https://x.com/EthosEngine/status/2133971798874087603), Dec 18, 2026: "a spend limit at the provider, a separate key per agent, and an alert at half the budget."
- [Fabio Keller (@imfabiokeller)](https://x.com/imfabiokeller/status/2133962098677833807), Dec 18, 2026: in many apps "the limit is checked after each agent turn, so the turn that goes over your budget still runs", and stopping before the call that would go over works better.
- [Matt McDonagh (@McDonaghMatthew)](https://x.com/McDonaghMatthew/status/2134021716171018655), Dec 18, 2026: his biggest risk is "runaway agent spend while I sleep", and "put a ceiling on the spend before you put a cron job on the task."

Credit to them for naming the problem and these answers. The pastes here are our own wording. The people named above have not reviewed or endorsed this package.

Nearby on this shelf: [Limit Saver](https://github.com/gregsonworks/starter-shelf/tree/main/packages/limit-saver) helps you waste less of a chat app's usage limit and split your money across AI plans. Spend Cap is about money an agent spends on paid calls while it runs. [Agent Leash](https://github.com/gregsonworks/starter-shelf/tree/main/packages/agent-leash) checks what your agent can reach, including whether it can spend.

## License

MIT. See [LICENSE](LICENSE).
