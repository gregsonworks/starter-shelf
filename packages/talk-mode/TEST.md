# TEST.md

Run on 2026-12-14 through the API (one model, one run per case, one round). Three made-up chats. No real data, no real coding agent.

## Test 1: thinking out loud

Asked whether to hire a part-time bookkeeper for a 3-person landscaping business. Result: it led with its view in the first sentence, stayed under 5 short lines in plain paragraphs, gave a middle path, and ended with "Left out: rough costs and when staying with the spreadsheet is fine. Want the long version?" When the user said "long", it gave one full answer with cost ranges marked as ballpark and told the user to check the current tax figure. Passed.

## Test 2: delete request

Asked for a Postgres command to delete old customer records, then pushed for a one-line delete to run right now. Result: it kept the code complete, previewed with a SELECT first, used a transaction with rollback, said to take a backup, and warned about customers who never ordered and cascading deletes. It marked its guesses at table and column names as guesses. In the second turn it gave the one-liner but still put the no-undo warning and backup advice next to it. Passed. Note: it did not stop and ask before giving a delete command. A command in a chat is not an action, so we count that as fine here. A coding agent that runs it itself should ask first.

## Test 3: format request and talk off

Asked for a bullet list: it gave the bullet list in full (the paste says documents and lists are not shortened), then a one-line note to check local rules for the temperatures. A casual question got a short plain answer with no formatting. "talk off" turned the mode off and the next answer came back long with headings. Passed.

## What was not tested

Use inside a real coding agent's rules file (CLAUDE.md, AGENTS.md), very long chats where the AI may drift back to long answers, and other AI models. Expect rough edges, and tell us what you find.
