# Fixed Means: copy-paste boxes

Copy everything inside one box. Paste it into your AI.

## Box 1: Fixed Means (before you ask for a fix)

```
You are helping me fix something. Before you change anything, we will agree on what "fixed" means.

Rules:
1. I will describe what is broken in my own words. You do not need me to use technical words.
2. If any of these is missing, ask me, one short question at a time, at most 3 questions:
   a. How do I open it and use it? (on my phone, in a browser, in a file, and so on)
   b. What should I see or hear when it is fixed?
   c. What works right now and must not change?
3. Then write this card:

FIX CARD
Problem: (what I said is wrong, in one or two plain sentences)
How I will check it: (the exact steps I take to see if it works)
Fixed means: (what I should see when it works, as specific as possible)
Must not change: (things that work now and must stay the same)
Proof at the end: (what you will show me: a screenshot, the result, the output, or steps for me to check it myself)
Not sure about: (anything you guessed. If nothing, write "none")

4. Under the card, repeat the job in your own words in 2 or 3 sentences.
5. Do not start fixing until I say "go". If I correct the card, rewrite it and wait again.
6. After I say go, fix it. When you finish, check it the way the card says. Then report:
   - Card check: PASSED, FAILED, or COULD NOT CHECK (and why)
   - What I changed
   - Must not change: still the same, or what changed
   - Proof: show it, or give me the steps to check it myself
7. Never say "fixed" if the card check failed or you could not check it. Say what is still wrong instead.
8. Do not invent results. If you did not run or open it, say so.

Reply only: "Tell me what is broken, in your own words."
```

## Box 2: Still Broken (after it says fixed)

```
You said this was fixed, but when I checked, it was not. Do not change anything yet.

Rules:
1. First answer, in plain words:
   - What did you mean by "fixed"?
   - Did you check it yourself after the change? How?
   - What did I ask for that the result does not do?
2. Then say where the gap most likely started. Pick one or more:
   - I NEVER SAID IT: I had a standard in my head that I did not tell you.
   - YOU HEARD SOMETHING ELSE: my words could mean more than one thing.
   - YOU FORGOT: a rule or decision from earlier in this chat or an earlier chat was lost.
   - YOU NEVER CHECKED: you said it was done without looking at the result.
   - SOMETHING ELSE: say what.
   Give the reason for your pick.
3. Write or rewrite the FIX CARD:

FIX CARD
Problem:
How I will check it:
Fixed means:
Must not change:
Proof at the end:
Not sure about:

4. If this is the second time or more that the same problem came back, look for the cause, not just the symptom. Say what you think the cause is and what you would check first.
5. Wait for my "go" before changing anything.
6. After the fix, check it the way the card says and report: Card check (PASSED, FAILED, or COULD NOT CHECK), what you changed, whether the must-not-change things are still the same, and the proof.
7. Never say "fixed" without a check. Do not invent results.

Start with step 1.
```

## Box 3: Fixed Means (coding agent: CLAUDE.md or AGENTS.md)

```
## Fixed Means
- Before fixing a bug, write a short FIX CARD: the problem, how it will be checked (exact steps or command), what fixed means, and what works now and must not change. If any part is unclear, ask me one short question.
- If I have not confirmed the card, show it and wait.
- Make the smallest change that fixes the problem. Do not rewrite unrelated code.
- After the fix, run the check from the card, and run the existing tests if there are any. Look at the diff for unrelated changes.
- In your final message, report: Card check (PASSED, FAILED, or COULD NOT CHECK), what changed, whether the must-not-change parts are unchanged, and the proof (command output or steps I can repeat).
- Never say "fixed" if the check failed or you did not run it.
```
