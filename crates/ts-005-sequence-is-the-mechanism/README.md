# TS-005 — Sequence is the mechanism

In a process where each step feeds the next, the order of the steps is
itself the working part; merging the steps into one pass destroys the input
the later step needs.

## Measured

Tested on the GregsonWorks Grego Test Bench, three arms, 20 runs per arm,
12 decision items, scored out of 12:

- WITH this card: 9.15
- Format only (same answer scaffolding, no card): 7.85
- Without: 5.80
- **NET lift (WITH minus format only): +1.30**

Source: Grego Test Bench batch 4 log, Nov 30, 2026
(grego-test-bench-batch4-2026-11-30.md); run count and item scope from the
batch 4 bench design and task set (grego-test-bench/batch4/ts005/).

Disclosures the bench itself attaches, carried here in full: the lift sits
in one place only — items asking what a later step consumes inside a merged
pass, where the correct production is naming that input as not yet existing
(NET +1.25 on those items; the chess side as a whole did not move, NET
+0.05, and the order-dependent arithmetic items split the bench at about
0.50 in every arm, card or not).
And the lift is one model deep: gpt-4o-mini NET +2.6, gpt-5-nano NET 0.0.
This is a narrow card with a narrow, real effect, and it is described as
one.

## Install

Add bootstrap.md to your agent's session-start context and keep card.md
beside it in the same folder; the bootstrap tells the agent when this card
applies and points it at the card, and no other setup is needed.

Acceptance test: propose merging two serial steps into one pass to save
time — the agent should name the earlier step's completed output, which the
later step consumes, as the thing that would not exist.

## What ships here, and a note on the text

card.md is the exact install block the bench measured, copied byte for byte
from the bench source (batch 4, ts005/grego-install.txt; md5
98cd903b9f284a294ad90a17ddea0148). The card's shelf entry states the same
trait as a property and its inverse ("the order of operations is itself the
working part" / a parallel pair "tolerates merging with only sloppiness").
The two texts differ in form — the shelf entry describes the trait, the
bench block instructs the agent — so this crate ships the bench block: the
words that earned the number above.

## License

Copyright GregsonWorks. This crate is free software under the GNU Affero
General Public License v3 (AGPL-3.0); the full license text ships in the
starter-shelf repo's LICENSE file. If you run a modified version as a
network service, the AGPL asks you to publish your changes.
