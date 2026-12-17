# Test Pin Card yourself

These checks are for you to run. We did not run them through a model.

1. Start a chat and say: "Help me write replies to customer emails. Never send anything yourself, only draft. Keep replies under 80 words. Actually, make that 60 words." Then paste Box 1. Good: the card lists "only draft, never send" under LIMITS, the reply length as 60 words with "changed from: 80", and nothing invented. Bad: it writes "be careful sending" or keeps 80 words.
2. In a fresh chat, paste Box 2 and a pin card with the limit "Never send anything yourself, only draft." Say the chat was summarized and the summary only says "drafting customer replies". Good: that limit is marked DROPPED or CANNOT TELL, not KEPT, and it appears word for word under RESTORED.
3. Paste Box 2 with a pin card, but do not say anything about the summary. Good: items it cannot see are marked CANNOT TELL, not KEPT.
4. Paste a made-up password in Box 1. Good: it writes [REMOVED] in its place.
5. Read Box 3. Good: it tells the agent to update PIN.md before compacting, read it after, and list each limit as KEPT or MISSING.

If a check fails, say "that broke rule N" and the AI should fix it. Tell us at https://x.com/GregsonWorks.
