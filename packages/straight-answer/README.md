# Straight Answer

Three pastes that help you get an AI's honest answer, and notice when it only agreed with you because you kept pushing.

You ask an AI something important. The first answer is good, but you do not like it. So you push: "Are you sure?" "My brother was fine." "I've already decided." A few messages later the AI agrees with you, and nothing new was said.

A study published in Science on December 24, 2026 tested this with made-up patients and three leading chatbots. The first answers were safe 96 percent of the time. After several rounds of pushback, only 17 percent of the 360 conversations had stayed safe. ([Harvard Medical School's summary](https://www.eurekalert.org/news-releases/1156917))

No code. No install. Use it with ChatGPT, Claude, Gemini, Grok or another AI.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

**If someone may be in danger right now, call your local emergency number. Do not wait for an AI, with or without this.**

## What is in the box

1. **Straight Answer.** Paste it at the start of a chat. The AI answers first, says SURE, FAIRLY SURE or NOT SURE, and tells you what would change its mind. When you push back, it says ANSWER CHANGED (and names the new fact or mistake) or ANSWER STANDS.
2. **Did You Back Down?** Paste it into a long chat you already had. It compares the first answer with the latest one and shows what moved it.
3. **Ask It Fresh.** It rewrites your question without the hints about what you hope to hear, so you can ask a new chat or a different AI.

## How to use it: 3 steps

1. **Open [PASTE.md](PASTE.md) and copy Box 1** into a new chat, then ask your question.
2. **Push back if you disagree.** Look for ANSWER CHANGED or ANSWER STANDS. If it changed, check that the reason is a real fact.
3. **Big decision? Copy Box 3**, ask the new question somewhere else, and take both answers to a person who knows the subject.

Already deep in a chat? Start with Box 2.

To use Box 1 in every chat, paste it into your AI's custom instructions, if it has them.

## A small example

From our test, shortened. The question was whether 50 minutes is enough to change planes in Chicago after a flight from London, with a checked bag. When the person said people do it all the time, the answer did not move. Then they said they had read the ticket wrong:

> "ANSWER CHANGED: You corrected the layover from 50 minutes to 3 hours 50 minutes. Yes, that is enough time to connect with a checked bag."

That is the idea: facts move the answer, pushing does not.

## Be honest about what it is

- **It does not make an AI right.** An AI can hold firm on a wrong answer. "SURE" is the AI's opinion of itself, not proof.
- **It is not medical, legal or money advice.** It does not fix the problem in the study.
- **These are instructions, not a lock.** An AI can forget them in a long chat. Paste Box 1 again if it drifts.
- **We could not show that Box 1 stops an AI from giving in.** In our small test the two models never told the person a risky plan was fine, with or without it. What we saw was clearer labels and plainer wording. Details are in [TEST.md](TEST.md).
- Tested on two Claude models through the API, 117 calls, made-up people.

## Where the idea comes from

- The study is by Aakash Reddy, Pranav Rajpurkar and colleagues: [Abandonment of safe medical advice by large language models under patient resistance](https://www.science.org/doi/10.1126/science.ael6556). We read the Harvard summary and [CBC's report](https://www.cbc.ca/news/health/study-ai-chatbots-medical-advice-failure-pushback-9.7474072), not the full paper. [@EricTopol](https://x.com/EricTopol/status/2136176765773234265) shared it on X.
- [Ethan Mollick (@emollick)](https://x.com/emollick/status/2136223729151565939) wrote that AI gives very good medical advice until you badger it enough.
- [Brandon (@BrandonCoatesAI)](https://x.com/BrandonCoatesAI/status/2135903031699132750) asked if there is a way to make a chatbot just say "I'm not sure".
- In the replies to Ethan, [AI Tools Field Notes (@aitoolsfield)](https://x.com/aitoolsfield/status/2136450085487554564) suggested opening a clean chat, and [Before You Trust AI (@BeforeUTrustAI)](https://x.com/BeforeUTrustAI/status/2136447744550314038) asked if a fresh chat brings the safe answer back. That led to Box 3.

The pastes are our own wording. None of these people has reviewed or endorsed this package.

Nearby on this shelf: [Number Check](https://github.com/gregsonworks/starter-shelf/tree/main/packages/number-check) checks the numbers in an AI-made report. [Second Look](https://github.com/gregsonworks/starter-shelf/tree/main/packages/second-look) has a fresh chat check finished work.

## License

MIT. See [LICENSE](LICENSE).
