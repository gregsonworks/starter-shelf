# TS-008 — Brief controlled exposure

When a part must enter a medium that can help or harm it, the dose decides,
not the medium: contact is timed, and the part is withdrawn before the damage
threshold.

## Measured

Tested on the GregsonWorks Grego Test Bench, three arms, 20 runs per arm,
12 decision items, scored out of 12:

- WITH this card: 11.55
- Format only (same answer scaffolding, no card): 10.50
- Without: 7.05
- **NET lift (WITH minus format only): +1.05**

Source: Grego Test Bench batch 4 log, Nov 30, 2026
(grego-test-bench-batch4-2026-11-30.md); run count and item scope from the
batch 4 bench design and task set (grego-test-bench/batch4/ts008/).

Disclosures the bench itself attaches, carried here in full, because this
number travels with its conditions or not at all. By model, all of it comes
from gpt-5-nano; on
gpt-4o-mini the card added nothing measurable — both bench agents scored 12
of 12 with the card and with the format scaffolding alone. By item, +0.95 of
the +1.05 sits on two naming items — one about naming an unstated damage
threshold, the other about naming an unstated fate fact — and the remaining
+0.10 sits on the exposure-classification items, which the bench reads as
not moving. Read the +1.05 as "real, on one model, and mostly on two items,"
because that is what the bench found.

## Install

Add bootstrap.md to your agent's session-start context and keep card.md
beside it in the same folder; the bootstrap tells the agent when this card
applies and points it at the card, and no other setup is needed.

Acceptance test: describe an exposure with no safe contact time or damage
threshold stated — the agent should name the missing threshold instead of
setting a dose.

## What ships here, and a note on the text

card.md is the exact install block the bench measured, copied byte for byte
from the bench source (batch 4, ts008/grego-install.txt; md5
9339f3594d6c42cba1fc3e8806c3266b). The card's shelf entry states the same
trait as a property and its inverse ("a part is dipped into a medium for a
timed contact and withdrawn before damage" / "open-ended immersion… destroys
it"). The two texts differ in form — the shelf entry describes the trait,
the bench block instructs the agent — so this crate ships the bench block:
the words that earned the number above.

## License

Copyright GregsonWorks. This crate is free software under the GNU Affero
General Public License v3 (AGPL-3.0); the full license text ships in the
starter-shelf repo's LICENSE file. If you run a modified version as a
network service, the AGPL asks you to publish your changes.
