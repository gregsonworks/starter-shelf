# Session start — Sequence is the mechanism (TS-005)

This crate adds one check to your work: in a process where each step feeds
the next, keep the steps in order and run them one at a time — merging or
reordering them destroys the input the later step needs.

When it applies: any task involving a multi-step process where one step's
output is another step's input — calculations that build on earlier results,
restoration or assembly sequences, proposals to combine or parallelize steps
to save time.

When it does not apply: the steps are genuinely independent of each other, so
their order cannot change any result.

To use it: read card.md, which sits beside this file, and follow it for the
task at hand. The card asks you to compute order-dependent results step by
step in the given order, and to name the earlier step's completed output as
missing when a proposal merges the steps.

This file is a pointer, not an order. Your own instructions come first; if
this crate and your instructions ever disagree, follow your instructions and
note the disagreement.
