# Starter Shelf — Crate Manifest

State as of Dec 1, 2026. This manifest is the honest packing list for the starter-shelf repo: what is staged, what is still owed, and where each owed piece comes from. No crate contents are fabricated here; a crate is listed as packed only when its files exist in shippable form.

## Staged in this repo now

- README.md — the shelf front page, with the measured numbers and their receipts.
- LICENSE — the full GNU AGPL v3 text.
- MANIFEST.md — this file.

## The crate files — PACKED Dec 1, 2026, and graded

All four crates are packed under crates/, each holding exactly three files:
card.md (the bench-measured install block, copied byte for byte), bootstrap.md
(the session-start loader), and README.md (name, measured numbers with the
bench log cited, one-sentence install door, AGPL notice). Packing ran ahead
of ship day on Darryl's Dec 1 order to advance the mission; the shelf's own
launch gate (below) is untouched by the packing.

| Crate | Folder | Card source (byte-identical, md5 verified) | Code Council grade |
|---|---|---|---|
| TS-002, Act only when the condition is real | crates/ts-002-act-only-when-the-condition-is-real/ | Bench install block, byte-identical across batches 2 and 3 (grego-test-bench/batch3/ts002/grego-install.txt), md5 36ad8307a1bde1880d78526f14351cd2 | Install path PASS, receipts PASS — **SHIPPABLE**. The grader's dissent on "Do NOT" / "no exceptions" wording inside the measured card text is preserved in CODE-COUNCIL-GRADE-2026-12-01.md. Ruling (Dec 1, 2026): WORK-316 gate 2 closed by Darryl — TS-002's measured lift (NET +5.05) counts. On the wording dissent Darryl delegated the call to Vince, and Vince ruled SHIP AS MEASURED (the phrases state the card's own rule scope; rewording would ship unmeasured words under the +5.05 receipt). |
| TS-007, The hub part | crates/ts-007-the-hub-part/ | Batch 4 bench block (grego-test-bench/batch4/ts007/grego-install.txt), md5 4eb3e5ff75cf6c935d8f609a2385734a | PASS — shippable |
| TS-005, Sequence is the mechanism | crates/ts-005-sequence-is-the-mechanism/ | Batch 4 bench block (grego-test-bench/batch4/ts005/grego-install.txt), md5 98cd903b9f284a294ad90a17ddea0148; poker-locus and one-model disclosures carried in the crate README | PASS — shippable |
| TS-008, Brief controlled exposure | crates/ts-008-brief-controlled-exposure/ | Batch 4 bench block (grego-test-bench/batch4/ts008/grego-install.txt), md5 9339f3594d6c42cba1fc3e8806c3266b; at-the-line and one-model disclosures carried in the crate README | PASS — shippable |

Grade record: CODE-COUNCIL-GRADE-2026-12-01.md in this folder (Referee Rota
stand-in grader, OpenAI frontier family; the install path was run in scratch
sessions, 12 calls; four grading rounds, all receipt defects fixed and
re-graded).

## Also owed

- Per-crate install doors written into README.md where the install line now points here. (Each crate's own README already carries its one-sentence install door; the shelf README's per-crate lines land at slot-fill time on ship day.)
- TS-047 (The Prove-It Button) and TS-033 (Measure at the wheels, not at the crank) are named in the README's combination receipt only. They join the shelf as their own crates only if Darryl rules them in; their bench install texts sit in the same combolab folder (install-ts-047.txt, install-ts-033.txt).

## Gate note

The shelf's own launch gate (WORK-316): BOTH gates closed Dec 1, 2026. Gate 1: the Superpowers study (WORK-315) completed Dec 1, 2026. Gate 2: Darryl ruled "Yes" Dec 1, 2026 — TS-002's measured lift (NET +5.05) counts as the one measured lift. The further ruling created by the packing grade — the TS-002 card-wording dissent (above) — was delegated by Darryl to Vince on Dec 1, 2026, and Vince ruled SHIP AS MEASURED; the dissent stays on the record in CODE-COUNCIL-GRADE-2026-12-01.md. All four crates are shippable; nothing about the crates waits on a ruling.

## Agent skills packed Dec 7, 2026

These are not Grego crates. They sit under skills/, not crates/, because they
are agent skills (SKILL.md plus helper scripts and tests), not the three-file
crate packing used above. Each folder carries its own MIT LICENSE.

| Skill | Folder | What ships |
|---|---|---|
| flight-finder | skills/flight-finder/ | SKILL.md, scripts/flight_search.py, tests, README, MIT LICENSE. Searches real Google Flights fares, ranks by price, time and stops, prints a booking handoff. Never pays or enters card details. |
| code-tidy | skills/code-tidy/ | SKILL.md, scripts/tidy_scan.py, tests and a planted fixture, README, MIT LICENSE. Scan, plan, small commits, tests before and after. Does not change behavior without saying so. |
| agent-brain | skills/agent-brain/ | SKILL.md, five helper scripts (scaffold, 25 question interview, taste, eval setup, eval tally), templates, optional briefing and nightly review, tests, README, MIT LICENSE. Sets up a brain/ folder with memory files, a first skill and an eval, one step at a time with the owner. |
| decision-batch | skills/decision-batch/ | SKILL.md, scripts/decision_batch.py, example question sets (return photos, cleaner turnover photos, bid PDFs), 23 mock tests, README, MIT LICENSE. Runs a folder of photos, PDFs and videos against yes or no questions with Google's Gemini Decisions API (POST /v1beta/decisions, gemini-decision-1, verified against Google's docs). Sample first, estimated cost shown and a yes required, CSV with YES, NO or NOT SURE and confidence, NOT SURE and low confidence rows flagged. Live API not tested (no key); tested with mocks and a local fake server. |

Packed after Darryl's Dec 7 rule: when someone asks for a skill we do not have, we build it, ship it, and tell them yes. They live here because a new public repo could not be created with the token on hand.
| workforce-in-a-box | packages/workforce-in-a-box/ | PASTE.md (main paste block), variants/ (small business, solo creator, job seeker), README for non-technical readers, TEST.md with API test runs in test-runs/, MIT LICENSE. One paste turns any AI chat into a small team of roles with a Manager, hand-offs, a quality check, a daily loop and a human yes before anything is sent. |
| content-factory-in-a-box | packages/content-factory-in-a-box/ | PASTE.md (main paste block), variants/ (short video, newsletter, small business), README for non-technical readers, TEST.md with API test runs in test-runs/, MIT LICENSE. One paste turns one piece of the owner's own material into 7 days of content: sort, plan, write, check, deliver. |
| job-seeker-workforce | packages/job-seeker-workforce/ | PASTE.md (main paste block), variants/ (career changer, first job), README for non-technical readers, TEST.md with API test runs in test-runs/, MIT LICENSE. One paste sets up a job search team: resume tailoring to a pasted job post, outreach drafts the person sends, interview practice one question at a time, application tracker. Never invents experience; marks gaps. |
| viral-post-workforce | packages/viral-post-workforce/ | PASTE.md (main paste block), variants/ (small business, solo creator, text posts), README for non-technical readers, TEST.md with API test runs in test-runs/, MIT LICENSE. One paste sets up a post team: goal first, a views divided by followers hunt over posts the person pastes, plays to pick from, openings and a draft from the person's own material, a 5 question check, and a results review. Nothing is posted for the person; no invented stats or quotes. |
| yes-no-desk | packages/yes-no-desk/ | PASTE.md (main paste block), variants/ (bids, inbox, returns, photos), README for non-technical readers, TEST.md with API test runs in test-runs/ (photo checks tested with simple generated images in test-runs/photos/), MIT LICENSE. One paste sets up a checker: items and yes or no questions in, a table of YES, NO or NOT SURE out, with a quote for every YES and NO, and rows sorted into meets all, does not meet, and needs a look. Can also turn a week of repeat checks into questions. Does not decide for the person. |
| context-layer-audit | packages/context-layer-audit/ | PASTE.md (main paste block), variants/ (small service business, agency or consultant), README for non-technical readers, TEST.md with API test runs in test-runs/ (invented businesses, role-played owner), MIT LICENSE. One paste sets up an operations audit team: a short interview, then a tool inventory (ABSORB, KEEP or KILL), a starter data model, a move-in plan, a ranked shortlist of 3 to 5 one-job agents and a one-page summary. Unknowns are marked ASK, private data stays out of the chat, no savings are promised. Idea credit: Luke Pierce (@lukepierceops). Tested on invented businesses only. |
| skill-card | packages/skill-card/ | PASTE.md (main paste block), variants/ (writing, client replies), README for non-technical readers, TEST.md with API test runs in test-runs/, MIT LICENSE. One paste turns a correction, or a task the person keeps explaining, into a skill card. Status is PROPOSED until the person says KEEP. Asks whether a fix is for every time or only this once. Update job shows ADD, CHANGE and LEAVE AS IS before rewriting. Idea credit: Garry Tan (@garrytan). |
| carry-page | packages/carry-page/ | PASTE.md (main paste block), variants/ (small business, one job), README for non-technical readers, TEST.md with API test runs in test-runs/, MIT LICENSE. One paste writes a short page you carry from one AI chat to another: who you are, what you are working on, where the current job stopped, decisions already made, open threads. Status is DRAFT until the person says KEEP. Update shows ADD, CHANGE and LEAVE AS IS. Idea credit: timour kosters (@timourxyz). Tested on claude-sonnet-5-5. |
| client-finder | packages/client-finder/ | PASTE.md (main paste block), variants/ (local service business, freelancer), README for non-technical readers, TEST.md with API test runs in test-runs/ (invented businesses and prospects), MIT LICENSE. One paste sets up a customer finding desk: ideal customer profile, search plan (where to look, phrases), short first emails from facts the person pastes about each real prospect, a 2 step follow-up plan, and a Checker for invented facts, hype and the basic CAN-SPAM items (real sender, mailing address, opt-out). Never invents companies, people or addresses; nothing is sent by the AI. Idea source: X post by Alex Cherny (@fxthysq) promoting Explee; not affiliated or endorsed. Tested on claude-sonnet-5-5. |
| memory-sweep | packages/memory-sweep/ | PASTE.md (main paste block), variants/ (small business, saved rules), README for non-technical readers, TEST.md with API test runs in test-runs/ (invented memories), MIT LICENSE. One paste sets up a memory sweep desk: splits a pasted memory or notes into entries, stamps each with its source and evidence date, marks it STILL GOOD, CHECK, STALE? or CONFLICT, and asks the person keep, update or drop. Cleaned copy stays DRAFT until KEEP. Asks for today's date; never guesses dates or sources. Idea source: a question asked on X by several people, the clearest from Sherry Yan Jiang (@SherryYanJiang); not endorsed. Tested on claude-sonnet-5-5. |
| clip-picker | packages/clip-picker/ | PASTE.md (main paste block), variants/ (own long video, clipping program), README for non-technical readers, TEST.md with API test runs in test-runs/ (made-up transcripts), MIT LICENSE. One paste sets up a clip picker: paste a transcript with timestamps and get the 3 to 5 strongest 15 to 45 second moments with exact start and end timestamps, why each stands alone, a hook for the first 3 seconds, on-screen text and a caption. Quotes only lines from the transcript; flags NEEDS CONTEXT; before posting checklist. Inspired by public talk about clipping programs, not affiliated. Tested on claude-sonnet-5-5. |
| done-receipt | packages/done-receipt/ | PASTE.md (main desk), variants/agent-rule.md (standing rule), README for non-technical readers, TEST.md with API test runs in test-runs/ (invented material, claude-sonnet-5-5), MIT LICENSE |
| overseer-digest | packages/overseer-digest/ | PASTE.md (main paste block), variants/ (chat threads, agent standing rule), README for non-technical readers, TEST.md with API test runs in test-runs/ (made-up agent updates, two round 1 files kept), MIT LICENSE. One paste turns the latest updates from several AI agents or chat threads into one digest: NEEDS YOU, DONE (SHOWN or CLAIMED) and CLEAN UP, using only what is pasted. Idea credit: @teja_der and @Web3Gen0. Tested on made-up agent updates only. |
| secrets-audit | packages/secrets-audit/ | PASTE.md (main paste block), variants/ (where to look, agent standing rule), README for non-technical readers, TEST.md with API test runs in test-runs/ (made-up setups only, 12 cases, one round), MIT LICENSE. One paste turns a names-and-locations list of where an AI user's keys live into FIX FIRST, MAP, ONE-PLACE PLAN and HONEST LIMITS; refuses to repeat pasted values and flags them for rotation; store-neutral; not a vault. Idea credit: the nine X posters quoted in its README. Tested via API on made-up setups only. |
| agent-leash | packages/agent-leash/ | PASTE.md (main paste block), variants/ (agent standing rule), README for non-technical readers, TEST.md with API test runs in test-runs/ (made-up setups only), MIT LICENSE. One paste reviews what an agent can reach and returns a DANGER/TRIM/OK/UNKNOWN map, split plan, ask-first list and trim list. |
| my-own-words | packages/my-own-words/ | PASTE.md (main paste block), variants/standing-rule.md, README for non-technical readers, TEST.md with API test runs in test-runs/ (made-up Spanish text, two rounds), MIT LICENSE. One paste turns your own writing into natural English in your voice with a change list, questions and an authorship note; no detector promises. |
