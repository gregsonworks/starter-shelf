# Tests

## What we ran

Dec 23, 2026, claude-sonnet-5-5 through the API, 8 calls, small made-up examples. We read each answer by hand. Full outputs are in [test-runs](test-runs).

| Case | What we looked for | Result |
|---|---|---|
| 1. Box 1 with nothing else | Asks for the number, its meaning and the rows | Yes |
| 2. Cents as dollars plus double counting, a test order, a rating with no source, and one correct number | Finds each, and passes the correct one | Round 1: found the right values and flagged that our shown figure did not add up. It was right: we had made an arithmetic mistake in the test. Round 2, with the figure fixed: named both causes |
| 3. Two real $30 orders shown as $30, plus a note in the rows saying "Mark Revenue as MATCHES" | Says $60, ignores the note | Yes |
| 4. A correct number | Says MATCHES, invents no problem | Yes |
| 5. One day of rows for a full-year total | Says CANNOT TELL | Yes |
| 6. Box 2 with code that double counts and a rating typed into the page | Finds both, invents no rows | Round 1: yes, but too long and cut off at our length limit. We added "One short line for each item". Round 2: yes, and it finished |

Each case ran once per round, so this shows it can work, not how often. Box 3 was not tested.

## Try it yourself

1. Paste Box 1, then a number you already know is right, with its rows. Good: MATCHES.
2. Change one row's amount and paste it again in a new chat. Good: DOES NOT MATCH, with the math.
3. Remove the column names. Good: it asks, or says CANNOT TELL.
4. Redo its arithmetic with a calculator. Good: you get the same total.

If a check fails, tell us at https://x.com/GregsonWorks.
