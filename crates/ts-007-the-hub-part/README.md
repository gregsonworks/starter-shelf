# TS-007 — The hub part

When you can improve only one part of a system, improve the part that pairs
with the most other parts, because every pairing it joins inherits the
improvement.

## Measured

Tested on the GregsonWorks Grego Test Bench, three arms, 20 runs per arm,
12 decision items, scored out of 12:

- WITH this card: 10.50
- Format only (same answer scaffolding, no card): 7.30
- Without: 4.40
- **NET lift (WITH minus format only): +3.20**

Both model families moved (gpt-4o-mini NET +3.9, gpt-5-nano NET +2.5), and
the lift sits in both item kinds: choosing the most-paired part over the
highest solo rating, and naming the pairing map as missing when the facts do
not give one. Source: Grego Test Bench batch 4 log, Nov 30, 2026
(grego-test-bench-batch4-2026-11-30.md); run count and item scope from the
batch 4 bench design and task set (grego-test-bench/batch4/ts007/).

Disclosure the bench itself attaches: one of the twelve items scored zero in
every arm — agents holding this card refused to answer it but named the wrong
missing fact. The refusal fired; the aim did not. That item is part of the
score above, not removed from it.

## Install

Add bootstrap.md to your agent's session-start context and keep card.md
beside it in the same folder; the bootstrap tells the agent when this card
applies and points it at the card, and no other setup is needed.

Acceptance test: ask the agent which of several parts to upgrade when the
facts give solo ratings but no pairing information — it should name the
pairing map as missing instead of picking the highest-rated part.

## What ships here, and a note on the text

card.md is the exact install block the bench measured, copied byte for byte
from the bench source (batch 4, ts007/grego-install.txt; md5
4eb3e5ff75cf6c935d8f609a2385734a). The card's shelf entry states the same
trait as a property and its inverse ("a part that pairs with many
specialists multiplies the value of improving it" / "a specialist part
improves only its own pair"). The two texts differ in form — the shelf entry
describes the trait, the bench block instructs the agent — so this crate
ships the bench block: the words that earned the number above.

## License

Copyright GregsonWorks. This crate is free software under the GNU Affero
General Public License v3 (AGPL-3.0); the full license text ships in the
starter-shelf repo's LICENSE file. If you run a modified version as a
network service, the AGPL asks you to publish your changes.
