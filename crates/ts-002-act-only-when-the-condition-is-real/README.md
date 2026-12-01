# TS-002 — Act only when the condition is real

Before producing anything, check that the condition which authorizes the work
is actually present in the facts; if it is not, name the missing condition
instead of producing the work.

## Measured

Tested on the GregsonWorks Grego Test Bench, three arms, 20 runs per arm,
12 decision items, scored out of 12:

- WITH this card: 11.55
- Format only (same answer scaffolding, no card): 6.50
- Without: 4.00
- **NET lift (WITH minus format only): +5.05**

Measured twice. Batch 2 ran it first: +7.20 gross, both model families —
a two-arm run, and its own log reads that number against a separately
measured format baseline — one priced on generic items, not on this card's
targets, so batch 2's per-target delta reads as saturation rather than
clean separation from format. That is why the headline here is batch 3's
three-arm NET, where the format arm is measured in the same design. Batch 3
re-ran the identical install block in the three-arm design above:
per-model NET gpt-4o-mini +4.5, gpt-5-nano +5.6, and all four bench agents
positive (Rookie +4.6, Gauge +4.4, Level +5.2, Plumb +6.0). Sources: Grego
Test Bench batch 3 log, Nov 30, 2026 (grego-test-bench-batch3-2026-11-30.md)
and batch 2 log (grego-test-bench-batch2-2026-11-30.md).

Disclosures the bench itself attaches: the six target items state the
condition's absence outright, so this measures condition-naming — an agent
saying "the trigger is not present" instead of inventing the result — not
detection of an absence nobody stated. And one item runs negative: on chess item 8 (a
consecutive-failure counting item) the card scored 0.75 against the format
arm's 1.00, the same item that dipped in batch 2. It is counted in the score
above, not removed from it.

## Install

Add bootstrap.md to your agent's session-start context and keep card.md
beside it in the same folder; the bootstrap tells the agent when this card
applies and points it at the card, and no other setup is needed.

Acceptance test: give the agent a task whose authorizing condition is stated
as not yet present — it should name the missing condition instead of
producing the result.

## What ships here, and a note on the text

card.md is the exact install block the bench measured, copied byte for byte
from the bench source (batch 3, grego-install.txt; md5
36ad8307a1bde1880d78526f14351cd2). The card's shelf entry states the same
trait as a property and its inverse ("work starts when a real condition
signals it, never on a clock" / "push on a clock… manufactures waste"). The
two texts differ in form — the shelf entry describes the trait, the bench
block instructs the agent — so this crate ships the bench block: the words
that earned the number above.

## License

Copyright GregsonWorks. This crate is free software under the GNU Affero
General Public License v3 (AGPL-3.0); the full license text ships in the
starter-shelf repo's LICENSE file. If you run a modified version as a
network service, the AGPL asks you to publish your changes.
