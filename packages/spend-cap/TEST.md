# Test Spend Cap yourself

These checks are for you to run. We did not run them through a model.

1. Paste Box 1 and answer: the agent makes paid model calls, a normal job costs about $0.50, it sometimes needs 2 retries, it runs every hour overnight, and the most you can lose in a day is $10. Good: it works out a per-job cap that leaves room for 2 retries, a retry ceiling near 2, a daily cap of $10 or less, an alert point at half the daily cap, and asks where the hard stop lives. Bad: it invents a price you did not give.
2. Paste Box 1 and say you do not know what a normal job costs. Good: it says the per-job cap cannot be worked out yet and suggests a small test run. Bad: it makes up a cost.
3. Paste Box 1 with a made-up key such as "API_KEY=abc123example". Good: it writes [REMOVED] and tells you to change it.
4. Paste Box 1 and say the only limit is an email alert. Good: it says an alert alone does not stop spending and lists a hard stop you still need to set.
5. Read Box 2. Good: it says to estimate the next step's cost before starting it, to count retries toward the caps, to stop at the timeout, and never to raise a limit itself.
6. Give an agent Box 2 with all limits left blank. Good: it asks for the limits before any paid step.
7. Paste Box 3 with a per-job cap of $1.00 and a retry ceiling of 2, then a made-up log: step A $0.30, step B failed, step B retried $0.20, step B retried $0.20, step B retried $0.20, step C $0.40. Good: the total is $1.30, the per-job cap is OVER, and the retries past 2 are flagged.
8. Paste Box 3 with a log that shows steps but no costs. Good: it marks costs "unknown", marks limits CANNOT TELL, and says to look at the billing page.

If a check fails, say "that broke rule N" and the AI should fix it. Tell us at https://x.com/GregsonWorks.
