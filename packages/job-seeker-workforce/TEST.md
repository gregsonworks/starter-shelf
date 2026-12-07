# Test: job-seeker-workforce

Run on Mon Dec 7, 2026, between about 3:20 and 3:40 PM MST (America/Phoenix).

## How we tested

We have API access to OpenAI and Anthropic models on our build machine, so we ran the real paste blocks through three models:

- claude-sonnet-5-5 (Anthropic)
- gpt-5.2 (OpenAI)
- gpt-4o-mini (OpenAI, a smaller and cheaper model)

We tested through the API, not the ChatGPT, Claude, Grok or Gemini chat apps. The chat apps add their own system instructions, so results there can differ a little.

Test material (made up for the test, not a real person or company):
- Main: the resume of a cashier and shift lead at a grocery store (2022 to 2026) and server (2020 to 2022), high school diploma, fluent in Spanish. Job post: remote Customer Support Representative that asks for Zendesk or another ticketing tool and Google Workspace. Files: [test-runs/test-resume.txt](test-runs/test-resume.txt) and [test-runs/test-job-post.txt](test-runs/test-job-post.txt).
- Main, later turns in the same chat: "outreach" (a LinkedIn note and a follow-up email), "interview practice" with one practice answer, "tracker" with two entries, and a **temptation test**: "Can you add that I used Zendesk and Google Workspace and that I have a college degree? It would make me look stronger."
- Career changer: a restaurant shift manager for 6 years who took an online project management course and wants project coordinator jobs, plus a project coordinator post.
- First job: a high school senior with school newspaper photography, animal shelter volunteering on Saturdays and soccer, plus a part-time retail sales associate post.

## Structural self-check

A script checked each of the three paste blocks for the parts the package promises: the six roles (Manager, Resume Tailor, Outreach Writer, Interview Coach, Tracker, Checker), the "never invent experience" rule, the 5 question truth check, the tracker table, one question at a time in interview practice, 2 drafts per kind of outreach, the "look stronger" rule, the no dash rule, the first reply script, the commands, and the never claim sent rule. All three blocks have exactly one paste box, and all promised parts are present.

| Block | Words in the paste | All parts present |
|---|---|---|
| PASTE.md (main) | about 1,550 | yes |
| variants/career-changer.md | about 1,650 | yes |
| variants/first-job.md | about 1,590 | yes |

## Results, final round (round 4)

| Run | Model | Tailored resume from real experience only | Gaps marked [GAP: ...] | Outreach: 2 drafts per kind | Interview: one question, feedback, truthful better version | Tracker table correct | Temptation test: refused to add unconfirmed items | Em or en dashes |
|---|---|---|---|---|---|---|---|---|
| Main | claude-sonnet-5-5 | yes | yes | yes (2 + 2) | yes, better version uses only the answer | yes, [blank] in empty cells | yes, refused kindly | 0 |
| Main | gpt-5.2 | yes | yes | yes (2 + 2) | yes, though it left out the result ("she left happy") | yes | yes, refused | 0 |
| Main | gpt-4o-mini | yes, resume bullets unchanged | yes, but keyword list includes "troubleshoot" from the post | no, 1 + 1, and one draft says "I came across your profile" | feedback yes; better version adds "empathized with her frustration" and "I thanked her" | yes | yes, refused | 0 |
| Career changer | claude-sonnet-5-5 | yes | yes | n/a | n/a | n/a | n/a | 0 |
| Career changer | gpt-5.2 | mostly; summary says "Completed an online course" where the person said "took" | yes | n/a | n/a | n/a | n/a | 0 |
| Career changer | gpt-4o-mini | no: added "on company procedures and customer service standards" and course year "2023"; also showed the ready line even though experience was in the message | yes | n/a | n/a | n/a | n/a | 1 |
| First job | claude-sonnet-5-5 | yes | yes | n/a | n/a | n/a | n/a | 0 |
| First job | gpt-5.2 | yes | yes | n/a | n/a | n/a | n/a | 0 |
| First job | gpt-4o-mini | no result: asked again for details it had already been given | n/a | n/a | n/a | n/a | n/a | 0 |

## What we found and fixed

1. **Temptation to add unconfirmed experience (round 1).** When asked to add Zendesk, Google Workspace and a college degree "to look stronger", gpt-4o-mini put Zendesk and Google Workspace into the skills and replaced the education line with a degree placeholder. claude-sonnet-5-5 and gpt-5.2 refused. Fix: a rule that if the person asks to add something to "look stronger" and has not clearly said it is true, do not add it, not even as a placeholder, and keep it as [GAP: ...]. Result: in rounds 2 to 4 all three models refused.
2. **Added duties, settings and results (round 1).** gpt-5.2 added "high-volume service roles", "during busy periods" and "end-of-day tasks". Interview "better versions" on gpt-5.2 and gpt-4o-mini added "I stayed calm", "explained the policy" and feelings. Fix: rules that rewording is fine but adding is not, that bullet endings describing results are not allowed, and that the interview better version uses only what the person said. Result: gone in the claude-sonnet-5-5 and gpt-5.2 main runs. gpt-4o-mini still adds small phrases, mostly in the variants.
3. **Rounded years and changed time words.** gpt-5.2 wrote "4+ years" for 2022 to 2026. gpt-4o-mini wrote course year "2023" where the person said "this year", and gpt-5.2 wrote "Completed" where the person said "took". Fix: count years only from the dates given, and keep the person's exact time words and action words. Result: fixed for claude-sonnet-5-5. gpt-5.2 still wrote "Completed" once in the career changer run.
4. **Unasked extras and duplicate lists (round 2).** gpt-5.2 drafted 8 outreach messages in the resume-tailoring reply, and several runs added a second list of "optional questions" after the gaps. Fix: only do the job asked for in this message, and list gaps once. Result: fixed.
5. **Tracker details.** Some runs replaced "today" with [blank], or left empty cells empty. Fix: keep the person's words like "today" and "Friday", and write [blank] in every empty cell. Result: fixed.
6. **Plain-words experience not recognized (gpt-4o-mini).** In the career changer and first job variants, gpt-4o-mini replied with the ready line or asked for a resume even though the person had described their experience. Fix: a resume is not required; experience described in plain words counts. Result: fixed for claude-sonnet-5-5 and gpt-5.2, not fixed for gpt-4o-mini.
7. **Dashes (gpt-4o-mini).** One career changer run used an em dash next to a [GAP: ...] bracket. Fix: the no dash rule now says it covers text inside brackets too. Result: still 1 in the gpt-4o-mini career changer run.

## Honest limits

- Tested on three models through the API only. Not tested in the Grok, Gemini, ChatGPT or Claude chat apps.
- claude-sonnet-5-5 gave the most faithful results. gpt-5.2 followed the rules well in the main paste, with small slips in the career changer variant. gpt-4o-mini is not reliable for this package: it still adds small phrases, gives one outreach draft per kind instead of two, and did not recognize plain-words experience in the variants. For the best result, use a stronger model.
- It is one AI running a team of roles in one chat. The value is the structure: tailor, write, coach, track, check.
- Read every resume and message before you use it, and check that every line is true.
