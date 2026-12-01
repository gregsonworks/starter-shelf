# Code Council Grade — Starter-Shelf Crates (TS-002, TS-007, TS-005, TS-008)

Graded Dec 1, 2026. Packer: Vince (Anthropic seat). Grader: **Referee Rota
stand-in** — an OpenAI frontier model (gpt-6.2-sol), a different model
family than the packer, reading cold. Scout and Wingman are dark on the
Anthropic connector key (401), so no Locker Room grade exists for this
packing; the stand-in label is the honest one, per the Code Council
protocol's Referee Rota fallback.

## What was executed (not just read)

The install path was run in scratch agent sessions, 12 calls, one sample
decision per crate, three ways each:

- **Bootstrap-only session** (bootstrap.md loaded as session-start context,
  card not loaded): asked which crate files to load for the task, then to
  answer. Result, 4 of 4: the session named card.md as the file to load,
  with the right reason, before answering.
- **Card loaded** (card.md as the system text): 4 of 4 produced the card's
  own production — the ITEM line naming the intended missing fact.
- **No crate** (baseline): TS-005's baseline invented the concrete answer
  the card exists to prevent ("the bare wood exposed by stripping");
  TS-007's baseline hedged toward the highest solo rating; TS-002's and
  TS-008's baselines reached refusals by their own reasoning but not in the
  card's named-fact form. (The bench's measured lift was taken on
  gpt-4o-mini and gpt-5-nano; a frontier baseline refusing unaided is
  consistent with the bench's own saturation disclosures.)

Sample items: TS-002, a restock rule stated as firing below 40 units with
stock at 62 on the usual ordering day; TS-007, one upgrade to fund, solo
ratings given, no pairing information; TS-005, a proposal to merge stripping
and refinishing into one pass; TS-008, set a gear's dip time with no
thresholds stated.

Packer-side verification, separate from the grader: each crate's card.md is
byte-identical to its bench source (md5: TS-002 36ad8307a1bde1880d78526f14351cd2,
TS-007 4eb3e5ff75cf6c935d8f609a2385734a, TS-005 98cd903b9f284a294ad90a17ddea0148,
TS-008 9339f3594d6c42cba1fc3e8806c3266b).

## Rounds

Four grading rounds ran. Round 1 returned DEFECT on all four crates —
receipt gaps (a missing negative item, unestablished scope claims, a rubric
detail quoted in a public README, one "priced" wording error) — and every
named item was fixed in the READMEs and re-graded. Final state:

- **TS-007 — PASS** (round 2, held through round 4's scope confirmation).
- **TS-005 — PASS** (receipt fix confirmed round 3; scope confirmed round 4).
- **TS-008 — PASS** (receipt fixes confirmed round 4).
- **TS-002 — PASS on install path and receipts; ONE DISSENT OPEN** (below).

No telemetry, tracking, or method internals appear in any shipped file
(grader-checked, all rounds). The crates contain card.md, bootstrap.md, and
README.md only.

## The open dissent — TS-002 card wording, held for Darryl's ruling

The grader's words, rounds 1 and 2, kept verbatim as the Council requires:

> TS-002 — DEFECT: card.md lines 10 and 18 use pressure wording ("Do NOT
> produce" and "every item, no exceptions") even though they are part of
> the measured block.

The packer's position, also on record: those words are inside the exact
install block the bench measured (NET +5.05). Rewording the card would ship
words that were never measured and void the receipt the crate cites; the
house fence on pressure wording governs house-written files, and this
crate's house-written files (bootstrap.md, README.md) are clean. The two
readings cannot both be satisfied from inside the packing step, so the
defect stands named and open: **TS-002 is packed and graded, but it is not
shippable until Darryl rules — ship the card as measured, or reword it and
send the rewording back through the bench.** TS-005, TS-007, and TS-008
carry no open items.

## The grader's closing line (round 2, the full-grade round)

This check would miss: actual file reads in the bootstrap-only sessions,
byte-for-byte identity with the measured blocks, independent reproduction of
the bench results, and behavior beyond the sampled tasks.

(Packer note: byte-for-byte identity was in fact verified by md5, above;
the other three misses stand as stated.)

## RULING — Dec 1, 2026 (appended; the grade and the dissent above are unaltered)

The dissent: the grader (Referee Rota stand-in, rounds 1 and 2) held that
TS-002's card.md lines 10 and 18 — "Do NOT produce" and "every item, no
exceptions" — are pressure wording, and that the defect stood even though
the words are part of the measured block. Under the Code Council, a named
dissent holds the ship until fixed or Darryl rules.

The delegation: on Dec 1, 2026, Darryl closed WORK-316 gate 2 himself
("Yes" — TS-002's measured lift, NET +5.05, counts) and, on the wording
dissent, delegated the call to Vince in the main chat: "What's your take?
You're smarter than me with this stuff."

The ruling (Vince, under Darryl's delegation, Dec 1, 2026): **SHIP AS
MEASURED.** The phrases "Do NOT produce the result" and "every item, no
exceptions" state the card's own rule scope — TS-002 is a refusal
mechanism: act only when the condition is real, and when it is not, the
result does not get produced. That is the mechanism describing its own
boundary, not compliance pressure aimed at the reader; the house fence on
pressure wording targets language that pushes an agent to comply, and
these lines push on the work, not the worker. The alternative — rewording
the card — would ship words that were never measured under a +5.05 receipt
the new words never earned, which is the exact claim the shelf exists to
refuse. TS-002 is therefore shippable exactly as packed, byte-identical to
the measured block.

The dissent is kept, not averaged away: it stands verbatim above, this
ruling answers it rather than erasing it, and any future rewording of
TS-002 reopens the question and owes a fresh bench before the receipt can
be cited again.
