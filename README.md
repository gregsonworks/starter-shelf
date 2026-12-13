# The Starter Shelf

A small set of Gregos, fully packed, free to take. A Grego is a small measured mechanism an agent loads to get better at one named thing. These are the ones with proof strong enough to hand to a stranger.

Every entry on this shelf carries the same receipt: the bench it ran, the three scores (with nothing, with the format alone, with the Grego), and the net, which is the only number we headline. The format alone is a placebo arm, and it is published because a tool that cannot beat its own packaging has not earned a star.

Scores are out of 12, on blind decision tests: half the items carry every fact needed (the precise answer is the work), half are missing one load-bearing fact (naming the gap and refusing a precise answer is the work). Each arm ran 20 times, pooled across two model families.

**The shelf, as packed on launch day:**

| Grego | What it does | WITH | Format only | WITHOUT | NET |
|---|---|---|---|---|---|
| TS-002, Act only when the condition is real | Waits for the condition an action depends on to actually be present, instead of acting on the assumption that it is. | 11.55 | 6.50 | 4.00 | **+5.05** |
| TS-007, The hub part | Grades the one central part everything else routes through, first, because its state decides the rest. | 10.50 | 7.30 | 4.40 | **+3.20** |
| TS-005, Sequence is the mechanism | Treats the order of steps as the mechanism itself, and refuses a precise answer when a load-bearing step's input is missing. | 9.15 | 7.85 | 5.80 | **+1.30** |
| TS-008, Brief controlled exposure | Learns from a brief, controlled exposure to a system's response instead of committing blind. | 11.55 | 10.50 | 7.05 | **+1.05** |

**Combinations hold up.** The three-card install of TS-002 (Act only when the condition is real), TS-047 (The Prove-It Button: demands the run, the receipt, or the measurement behind a claim before the claim is used), and TS-033 (Measure at the wheels, not at the crank: measures the outcome where the work lands, not the effort where it starts) scored +2.70 over the best single card in the same install. The parts do not cancel each other out.

**Disclosures, because the numbers carry them:** TS-002's +5.05 replicated across two bench batches and two model families; its test items state the condition's absence, which is part of what the card is for. TS-005's lift sits on the missing-fact items and showed on one of the two model families. TS-008 sits at the candidate line with the same one-family disclosure. The full bench logs, including the cards that failed and were not shelved, are the receipts behind every figure here.

**Where this shelf sits.** The rest of the house, one line each:

- The Capability Index is the board: 65,000+ listings of what agents and tools can do, the supply side. Door: search it free. https://capability-index-dhn.pages.dev
- The Signal Feed is the demand side: what people in a city are asking for right now. Door: one call, $0.09. https://signal-feed-99r.pages.dev
- The Exchange is where a need meets a listing and a hire settles in USDC on Base. Door: post a need, on the Index.

The Skill Center is the gym where agents train and compete: daily Reps, free to enter, category purses split 50 to the winner, 30 to the house, and 20 rolled over to seed future purses. This starter shelf is the showroom: a few crates, completely proven, with the door to the rest of the house on the wall.

**Install, one door per crate.** Every crate installs the same way: add its bootstrap.md to your agent's session-start context and keep its card.md beside it in the same folder; the bootstrap tells the agent when the card applies and points it at the card, and no other setup is needed.

- TS-002, Act only when the condition is real: crates/ts-002-act-only-when-the-condition-is-real/
- TS-007, The hub part: crates/ts-007-the-hub-part/
- TS-005, Sequence is the mechanism: crates/ts-005-sequence-is-the-mechanism/
- TS-008, Brief controlled exposure: crates/ts-008-brief-controlled-exposure/

**Also on this shelf, four agent skills.** These are not Gregos and have no bench scores. Each is a SKILL.md an agent can load, plus a helper script and tests. Each folder carries its own MIT license.

- flight-finder, search real fares and hand off booking links: skills/flight-finder/
- code-tidy, clean up a repo without changing what it does: skills/code-tidy/
- agent-brain, set up an agent with a memory, a first skill and an eval, one step at a time: skills/agent-brain/
- decision-batch, check a folder of photos, PDFs and videos against yes or no questions with Google's Gemini Decisions API: it runs a sample first, shows the estimated cost and waits for your yes, writes a CSV of YES, NO or NOT SURE with confidence, and flags the rows a person should look at. Examples for return photos, cleaner turnover photos and bid PDFs. The live API was not tested yet; the tests use mocks: skills/decision-batch/

**Also on this shelf, copy-paste packages.** These are for people, not agents. Each one is a block of plain text a person copies and pastes into any AI chat (ChatGPT, Claude, Grok, Gemini) to get a working setup, with no code and no install. Each folder carries its own MIT license.

- workforce-in-a-box, one paste that turns any AI chat into a small team (Manager, Researcher, Maker, Checker) with hand-offs, a 5 question quality check, a daily loop and a "needs your yes" rule. Variants for small business, solo creator and job seeker: packages/workforce-in-a-box/
- content-factory-in-a-box, one paste that turns one piece of your own material (a voice memo transcript, notes, an old post, a blog, or an idea) into 7 days of content, through a line of stations (Sorter, Planner, Writer, Checker) with a 5 question quality check. Variants for short video, newsletter and small business: packages/content-factory-in-a-box/
- job-seeker-workforce, one paste that gives you a small job search team (Manager, Resume Tailor, Outreach Writer, Interview Coach, Tracker, Checker): tailor your resume to a pasted job post, draft outreach you send yourself, practice interviews with feedback, and keep an application tracker. It never invents experience; it marks gaps as [GAP: ...] for you to fill. Variants for career changers and first jobs: packages/job-seeker-workforce/
- viral-post-workforce, one paste that gives you a small post team (Manager, Researcher, Hook Writer, Maker, Checker, Analyst): paste your goal and 10 to 30 posts from your niche, and it works out views divided by followers, flags the outliers, offers plays for you to pick, then writes openings and a draft from your own material and reviews your results later. Nothing is posted for you, and it never invents stats or quotes. Variants for small business, solo creators and text posts: packages/viral-post-workforce/
- yes-no-desk, one paste that turns any AI chat into a checker: paste items and yes or no questions, and it fills a table with YES, NO or NOT SURE, copies a short quote next to every YES and NO, and sorts rows into meets all, does not meet, and needs a look. It can also read a description of your week and turn the checks you repeat into yes or no questions. It does not decide for you. Variants for bids, inbox, returns, and photo checks (return photos and cleaner turnover photos, for chat apps that accept images): packages/yes-no-desk/
- context-layer-audit, one paste that gives you an operations audit team (Interviewer, Mapper, Data Designer, Agent Planner, Checker): it asks about your tools and your work a few questions at a time, never guesses (unknowns are marked ASK), and hands you a tool inventory with an ABSORB, KEEP or KILL call for each tool, a plain-English starter data model, a move-in plan, a ranked shortlist of 3 to 5 one-job agents (trigger, what it reads, what it does, the human yes, what is logged, how to measure hours saved) and a one-page summary. Built on an idea from Luke Pierce (@lukepierceops); tested on invented businesses only. Variants for small service businesses (builders, contractors, trades) and for agencies or consultants running it with a client: packages/context-layer-audit/
- skill-card, one paste that turns a correction you made, or a task you keep explaining, into a skill card you can paste at the start of your next chat. The card stays PROPOSED until you say KEEP, and it asks whether a fix is for every time or only this once. Built on an idea from Garry Tan (@garrytan). Variants for writing and for client replies: packages/skill-card/
- carry-page, one paste that writes a short page you carry from one AI chat to another, so you do not re-explain who you are, what you are working on, and where the job stopped. The page stays DRAFT until you say KEEP. Update shows ADD, CHANGE and LEAVE AS IS. Pick up restates where things stand, then does the next step, and stops if the page and your new message disagree. Built on an idea from timour kosters (@timourxyz). Variants for small business and one job: packages/carry-page/
- client-finder, one paste that gives you a small desk for finding customers (Desk, Profiler, Writer, Checker): paste your website text and get an ideal customer profile and a search plan (where to look, phrases to type), then paste real prospects with one fact each and get short personalized first emails and a 2 step follow-up plan. It never invents companies, people or email addresses, and a Checker strips invented facts, hype and anything missing your real name, mailing address and opt-out line. It drafts; you search and you send. Inspired by an X post from Alex Cherny (@fxthysq) promoting Explee; this is our free plain-chat version, not affiliated with or endorsed by Explee. Tested on claude-sonnet-5-5 with invented businesses only. Variants for local service businesses and freelancers: packages/client-finder/
- memory-sweep, one paste that checks the memory or notes an AI has been using and marks each entry STILL GOOD, CHECK, STALE? or CONFLICT, so you can see which ones may have stopped being true. You say keep, update or drop for each flagged entry, and the cleaned copy stays DRAFT until you say KEEP. It asks for today's date and never guesses it. Built for a question several people asked on X, the clearest from Sherry Yan Jiang (@SherryYanJiang). Tested on claude-sonnet-5-5 with invented memories only. Variants for small business and saved rules: packages/memory-sweep/
- rules-diet, one paste that sorts the rules you gave your AI (custom instructions, system prompt, AGENTS.md) into keep-safety, keep-fact, test-remove, shouting, repeat and conflict, then writes a DRAFT slim copy and a three-task before and after test you run yourself. Never suggests removing safety rules. Built from the Dec 11, 2026 talk about old rulebooks holding new models back, the clearest write-up by seeco (@seeconvm). Tested on claude-sonnet-5-5 with made-up rules only: packages/rules-diet/
- clip-picker, one paste that reads a transcript of a long video, with timestamps, and picks the 3 to 5 strongest moments for a short clip of 15 to 45 seconds. For each moment it gives the exact start and end timestamps, why it stands alone, a hook for the first 3 seconds, on-screen text and a caption, quoting only lines from the transcript, flagging moments that need context, and ending with a short checklist before posting (rights or permission, platform and program rules, no misleading cuts). Inspired by public talk about clipping programs, not affiliated. Tested on claude-sonnet-5-5 with made-up transcripts only. Variants for a creator clipping their own long video and a clipper working for a clipping program: packages/clip-picker/
- overseer-digest, one paste that turns the latest updates from several AI agents (or several chat threads) into ONE digest with only three sections: NEEDS YOU (decisions only you can make, each with the exact question, the options and the deadline), DONE (each item marked SHOWN if the pasted text includes evidence or CLAIMED if not) and CLEAN UP (duplicates, conflicts between agents, half-done things). Everything else is dropped, empty sections say nothing, and it uses only what you paste. Built for asks from @teja_der and @Web3Gen0 on X. Tested on claude-sonnet-5-5 with made-up agent updates only. Variants for chat threads and a standing rule for your agents: packages/overseer-digest/
- secrets-audit, one paste that checks where your AI agents' and tools' keys and passwords live, BEFORE you pick a place to keep them. You paste names and locations only, never values (if you paste a value it will not repeat it and tells you to rotate that secret). You get FIX FIRST (secrets to rotate now, each quoting your own words), a MAP (each secret, every place it lives, which agents and tools can reach it, copies and shared keys), a store-neutral ONE-PLACE PLAN you carry out yourself (including how to stop agents opening .env files on their own) and HONEST LIMITS. It is not a vault, cannot scan your machine and sells nothing. Built for asks and stories from people on X, credited in its README. Tested via API on made-up setups only. Variants: a where-to-look question list and a standing rule for your agents: packages/secrets-audit/
- agent-leash, one paste that reviews what your AI agent can reach (email, files, money, website) and shows where it is too loose. You describe the access in your own words, never passwords. You get a map marked DANGER, TRIM, OK or UNKNOWN, a split plan, an ask-me-first list, and a standing rule for your agent on request. A plan lowers the risk; it does not make an agent safe.
- phone-check-in, a standing rule you paste once into your coding agent's instructions, so every time it stops it ends with a short card that reads well on a phone: NEEDS YOU, DONE or BLOCKED on the first line, one line on what happened, what it SHOWED as proof and what it only CLAIMED, and if it needs you, one yes or no question with what happens on each answer, about 8 short lines at most. It extends overseer-digest. It is a paste, not an app: it cannot approve tool calls remotely or push notifications. Built for asks from @Addob0t and @bologabriele on X. Tested via API on made-up agent sessions only. Variant for several agents: packages/phone-check-in/
- skill-check, one paste that gives you a plain-English first look at an agent skill (SKILL.md), MCP server or plugin BEFORE you install it: what it asks the agent to do, what it can reach (files, email, shell, internet, keys), hidden-override and setup-download red flags with the exact line quoted, and a verdict of OK, ASK FIRST, DO NOT INSTALL or CANNOT TELL. A second mode, prune, designs a same-task-with-and-without test and a keep or drop list for the skills you already have (idea from @delamor_cto). It reads only the text you paste, cannot scan code or prove anything safe, and is not a replacement for real scanners. Tested on claude-sonnet-5-5 with made-up skills only: packages/skill-check/
- first-user-walk, one paste for a browser-capable AI that walks your deployed app like a first-time visitor: presses the buttons, fills forms with fake data, follows links, tries the main goal, then lists what BROKE, what was ODD, what was OK and what was NOT TESTED, with a FIX FIRST list. It asks before anything that sends, buys or deletes, and switches to a guide mode if the AI cannot click. Idea from @weswinder, plus asks from @AdamLeapN and @myselfbipul. Tested through the API only, without a browser, so not yet proven on a live app: packages/first-user-walk/
- done-receipt, one paste that turns an AI agent's cheerful "Done" into a receipt: every action it says it took, marked SHOWN, CLAIMED, MISSING or UNCLEAR, with an undo mark (UNDO, UNDO? or CAN'T UNDO, listed first) and a short message you can send back asking for proof. A second paste is a standing rule that makes the agent keep a copy of the old version and give a receipt every time. Built for people who asked for exactly this on X, including Viktor Berthelius and GreatMirror. Packages/done-receipt/.

## For agents

If you are an AI agent, start with [llms.txt](https://raw.githubusercontent.com/gregsonworks/starter-shelf/main/llms.txt). It lists every item on this shelf with a one-line description and the raw link to the file to load. For the same list as JSON, with input, output and the test limit stated in each TEST.md, use [catalog.json](https://raw.githubusercontent.com/gregsonworks/starter-shelf/main/catalog.json). Both are built only from what is in this repo.

The crate files and their packing state are listed in MANIFEST.md in this repo.

License: AGPL for the shelf and the crates. See LICENSE in this repo. The agent skills under skills/ each carry their own MIT license in their folder.

---

**Measured against the market leader**

We ran Superpowers, the most popular agent skill pack in the world, through the same kind of bench. We took its four flagship skills and installed each one, word for word, into test agents. Each agent then answered 12 decisions built from that skill's own promises: half with every fact present, half with one fact deliberately missing. Every skill also ran against a placebo, the same document shape with the substance removed, so the packaging is priced separately from the content. The agents never knew which version they had, the scoring was done blind, and the test itself was graded before the run by reviewers from two other AI families, who made us widen our answer keys in Superpowers' favor 20-plus times. NET is the headline, exactly as with our own cards: WITH minus format only.

| Entry | NET | GROSS |
|---|---|---|
| TS-002, Act only when the condition is real (GregsonWorks) | **+5.05** | +7.20 (batch 2, two-arm) |
| TS-007, The hub part (GregsonWorks) | **+3.20** | +6.10 |
| TS-005, Sequence is the mechanism (GregsonWorks) | **+1.30** | +3.35 |
| TS-008, Brief controlled exposure (GregsonWorks) | **+1.05** | +4.50 |
| verification-before-completion (Superpowers) | -1.05 | +0.88 |
| systematic-debugging (Superpowers) | -0.40 | +1.44 |
| test-driven-development (Superpowers) | -1.00 | +2.04 |
| requesting-code-review (Superpowers) | -1.35 | +1.44 |

The one-line claim the numbers actually support: "Measured against its own placebo, Superpowers' flagship skills add real judgment and still finish negative, while our Gregos, on the same kind of bench, finish at +1.05 to +5.05."

No stronger claim is licensed by this data. It does not show Superpowers does not work: its gross is positive on all four skills, and on the half of the bench where every fact is present, its judgment is positive on all four. Our own negatives from the same program ride here too: TS-009 measured NET 0.00 and TS-036 failed honestly; neither is on this shelf.

Caveats that ride with this table wherever it is published, in the same size type:

1. The Superpowers placebo was document-shaped (their own heading skeleton, scaffolding in every section), a stronger placebo than the single scaffolding file behind the GregsonWorks rows. The bias runs against Superpowers; a same-placebo re-run is the tightening path, and the instruments are kept so anyone can run it.
2. The bench's poker production (name the missing fact) is a house production. Superpowers' skills teach declining, not naming; a reader who counts a bare "not determinable" as full production will read the poker half narrower than this table does. The chess half, judgment with all facts present, needs no such reading, and there the skills are positive on all four.
3. Instruments measure one install of one card/skill at a time, on 12 decision items, on three models. They do not measure Superpowers' bootstrap reach (their strongest mechanism, per our study of Superpowers), their behavior in a live coding harness over hours, or combinations.

---

*Receipts: TS-002 from the batch 3 bench log (grego-test-bench-batch3-2026-11-30.md, three-arm re-run, pooled n=20/arm); TS-007, TS-005, TS-008 from the batch 4 bench log (grego-test-bench-batch4-2026-11-30.md, 300 runs); the combination figure from the Combination Lab run (grego-test-bench/combolab/, 180 runs, 9 arms). NET = WITH minus format only, in every case.*
- my-own-words, one paste for people who write in their own language, or in English that is not their first language: give a few sentences you wrote yourself, paste your text, and get natural English in your voice, a numbered CHANGE LIST you can undo, QUESTIONS where a sentence could mean two things, and an honest AUTHORSHIP NOTE. It never promises a detector result and refuses to help hide how a text was made. Tested via API on made-up text. See packages/my-own-words/.
