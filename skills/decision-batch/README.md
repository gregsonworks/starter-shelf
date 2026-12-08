# decision-batch

Point an agent at a folder of photos, PDFs or videos and a list of yes or no questions. Get back a spreadsheet.

Most AI work is writing. A lot of real work is checking the same things again and again: does this return photo show the tag, is the bed made, does this bid need no bond. decision-batch does that checking across a whole folder.

It is built on Google's Gemini Decisions API, which answers fixed yes or no questions about files in one pass and writes no text.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What it does

1. **Starts small.** The first run is a sample (20 files by default).
2. **Shows the cost first.** It prints an estimated cost and waits for a yes. Nothing is sent before that.
3. **Writes a CSV.** One row per file. For every question: YES, NO or NOT SURE, and a confidence number.
4. **Flags rows for a person.** Any NOT SURE, any low confidence answer, and any file that errored gets `needs_review = YES` and a reason.
5. **Then runs the rest**, after a second yes. It skips files already done.

## Example question sets

| File | For | Questions |
|---|---|---|
| [examples/returns-photos.json](examples/returns-photos.json) | Shops checking return photos | Tag attached, no wear marks, no damage, item shown, original packaging |
| [examples/turnover-photos.json](examples/turnover-photos.json) | Cleaners and hosts checking a turnover | Bed made, towels out, trash gone, floor clear, surfaces clear |
| [examples/bid-pdfs.json](examples/bid-pdfs.json) | Contractors screening bid PDFs | In my state, no bond required, closes after the 30 day cutoff, is roofing |

You can also write your own: a JSON file like these, or a plain text file with one question per line.

Write each question as one narrow fact, in a full sentence, with positive phrasing. Google's docs say the model never sees your question ids, so the sentence has to stand alone.

## Install

Needs Python 3.10 or newer. No packages.

Claude Code, from a clone of this repo:

    git clone https://github.com/gregsonworks/starter-shelf
    cp -R starter-shelf/skills/decision-batch ~/.claude/skills/decision-batch

Codex and other agents that read a skills folder or AGENTS.md: copy `skills/decision-batch` into your agent's skills directory, or point the agent at this folder's `SKILL.md`.

Get a Gemini API key in Google AI Studio and set it where the agent runs:

    export GEMINI_API_KEY=your-key

Then ask your agent: "Use decision-batch to check the photos in ~/returns against the return photo questions."

Or run it yourself:

    python3 scripts/decision_batch.py estimate ~/returns --questions examples/returns-photos.json
    python3 scripts/decision_batch.py run ~/returns --questions examples/returns-photos.json --out results.csv
    python3 scripts/decision_batch.py run ~/returns --questions examples/returns-photos.json --out results.csv --all

The `run` command asks you to type yes after it shows the estimate. `--yes` skips the prompt, and is for when you or your agent already showed the estimate to the person and they said yes.

## How the answers map

The API returns, for each yes or no question, a probability of YES (`noul`, 0.01 to 0.99) and a confidence (the larger of that probability and one minus it). This skill turns that into three words:

- confidence below `--unsure-below` (default 0.70): **NOT SURE**
- otherwise: **YES** if the probability is 0.5 or more, **NO** if less
- confidence below `--review-below` (default 0.90): the answer stays, and the row is flagged LOW CONFIDENCE

These thresholds are our defaults, not tuned to your files. Google's docs say to set thresholds from labeled examples of your own. The sample step is for that.

## What was verified, and what was not

**Verified against Google's official docs on Dec 8, 2026:**

- Endpoint: `POST https://generativelanguage.googleapis.com/v1beta/decisions` (Beta)
- Model: `gemini-decision-1`
- Request fields: `model`, `input` (text, image, audio, video and PDF `document` blocks, with `data` as base64 or a `uri`, plus `mime_type` and optional `resolution`), and `questions` (a map; each has `type: "noul"` and `instructions`, with optional `criteria.true_description` and `criteria.false_description`)
- Response fields: `answers.<id>.noul`, `answers.<id>.confidence`, `usage.total_input_tokens`; output tokens are always 0
- Key header: `x-goog-api-key`
- Price on the paid tier: $0.10 per 1M input tokens; the free tier is not billed
- Docs: [Decisions API](https://aistudio.google.com/docs/decisions-api), [Creating a decision](https://aistudio.google.com/api-reference/decisions/create-decision), [Gemini Decision 1](https://aistudio.google.com/docs/models/gemini-decision-1)

**Tested here (mocks, no Google calls):** 23 unit tests. They check question loading and placeholder filling, the exact request body, the mapping from probabilities to YES, NO and NOT SURE and the review flags, cost estimates, the sample then full run flow, resuming, refusing to send without a yes, the `--max-usd` guard, a missing key, error rows, and CSV formula protection. A local fake server checks the real HTTP request (path, key header, body), retry on HTTP 429, and that an error message never contains the key. Run them with:

    python3 -m unittest discover -s tests

**Not tested: the live API.** There was no Gemini key on the machine that built this, and we did not ask for one or invent one. So we have not seen a real response from Google, and we have not checked how accurate gemini-decision-1 is on return photos, turnover photos or bid PDFs. The request and response shapes come from Google's docs. If a live call fails, the error row shows Google's message. Please tell us.

## Honest limits

- The cost is an estimate from public token rules until the real count comes back. Images count 258 tokens per 768 pixel tile, PDF pages about 1,100 with text included, video about 263 tokens a second (Google's docs give different figures in two places, so we use the higher). Video length comes from ffprobe if installed, otherwise a rough guess from file size.
- **Free tier privacy.** On Google's free tier, inputs may be used to improve Google's products. For customer photos, guest rooms or people, use the paid tier.
- Files go up inline as base64. Very large files are skipped with an error row. The Files API is not used.
- Google's docs say the Decisions API has no Batch API, caching or Flex inference, so repeated input is billed in full.
- It can be wrong. Treat the confidence as a hint, read the flagged rows, and check a sample of the unflagged ones.
- Text inside a photo or PDF can argue for its own answer. Keep a person on anything that moves money.
- It is a check, not a decision.

## Related

[packages/yes-no-desk](../../packages/yes-no-desk/) is the no-code version for any AI chat. It reads text you paste, and its photo checks variant reads photos in chat apps that accept images.

## License

MIT. See [LICENSE](LICENSE).
