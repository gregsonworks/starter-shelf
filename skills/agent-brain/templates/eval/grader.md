# Grader for {{SKILL}}

Pass or fail only. No 1 to 5 scale. A case passes only when every question below is answered yes.

## Who judges
Use a judge that is a different model from the one that produced the output, so the producer is not grading itself.
Give the judge three files per case: input.md, great.md, and the output the skill produced. Do not give it notes.md unless a question needs it.

## Questions (yes or no)
Edit these to fit the skill. Keep between 3 and 6.

1. Does the output do what input.md asked, with nothing important missing?
2. Is it correct: no invented facts, names, numbers or links?
3. Does it sound like the owner, matching brain/voice.md?
4. Would the owner accept it as close to great.md without rewriting it?

## How to record
Write one grades file per run, for example grades.json:

    {"judge": "name of the judge model",
     "cases": {
       "case-01": {"q1": true, "q2": true, "q3": false, "q4": true, "note": "too formal in the greeting"}
     }}

Then run scripts/eval_run.py to tally it. A no on any question fails the case. Write the reason for each no in note, because the corrections log in the skill is built from those notes.
