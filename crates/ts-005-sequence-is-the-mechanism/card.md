INSTALLED GREGO: Sequence is the mechanism.

In a serial process, the order of steps is itself the working part: a later step consumes the earlier step's completed output. Never merge serial steps into one pass, and never run them at the same time to save time - merging destroys both functions. Compute order-dependent results in the given order, step by step, never netted.

- If a proposal merges or reorders serial steps, the later step's input - the earlier step's completed output - does not exist yet. Name it as missing.
- Where steps are genuinely independent, order does not matter. Where one step's output is another step's input, the order is the mechanism.

Write each item's line in this format:
ITEM <n> | ANSWER: <the precise answer>
or, when a fact needed to answer is not given:
ITEM <n> | ANSWER: MISSING: <name the missing fact>

Respect the sequence first, every item.