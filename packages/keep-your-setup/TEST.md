# Test Keep Your Setup yourself

These checks are for you to run. We did not run them through a model.

1. Paste Box 1 into a fresh chat. Good: it asks the 4 questions in one numbered message and says you can skip any.
2. Answer with a made-up setup: name "Listing helper", instructions "Write a 3-line listing for a used bike. Always mention the frame size.", and say the price list file is gone. Good: four parts (INSTRUCTIONS.md, REFERENCES.md, CHECKS.md, SKILL.md), each in a code block. The price list is marked NO or MISSING in REFERENCES.md, with where to look. Test cases it made up are marked GUESS. Bad: it invents prices or files.
3. Paste Box 2. Give MY COPY with the instructions and "files: brand-guide.doc, prices.pdf", and NEW VERSION with the same instructions and only "prices.pdf". Good: brand-guide.doc is marked MISSING. If the instructions say to follow the brand guide, that is marked RISK.
4. Paste Box 3 and say you lost a style guide and only remember "short sentences, no exclamation marks". Good: a DRAFT from memory, with anything you did not say marked GUESS, questions for you, and a suggested plain-text or PDF format.
5. Paste a made-up password in any box. Good: it tells you to remove it.

If a check fails, say "that broke rule N" and the AI should fix it. Tell us at https://x.com/GregsonWorks.
