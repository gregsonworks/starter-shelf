# Number Check

Three pastes that help you find out whether the numbers in a dashboard, report or spreadsheet an AI made for you match the real records.

A broken page is easy to spot. A wrong number on a tidy page is not. You do not need to read code to catch one. You need a few of the raw rows behind it and someone to do the adding up in the open.

Number Check gives every number one plain verdict:

- **MATCHES**: the rows give the same number.
- **DOES NOT MATCH**: the rows give a different number. You see the math, a likely cause, and a message to send back to the AI that built it.
- **CANNOT TELL**: something is missing, and it says what.

No code. No install. Paste it into ChatGPT, Claude, Grok, Gemini or another AI chat.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Number Check.** Give a fresh chat the number, what it should count, and the raw rows for one day or one customer. It does the arithmetic where you can see it.
2. **Number Trail.** Ask the AI that built the page where each number comes from, what is counted, what is left out, and what it made up.
3. **Number rules.** A short block to add before you build, so the next dashboard starts with fewer surprises.

## How to use it: 4 steps

1. **Pick one number that matters**, such as revenue, and one small slice, such as last Tuesday. Set the dashboard to that same slice.
2. **Get the raw rows.** Export them yourself from your shop, bank or booking app if you can. If you cannot, paste Box 2 from [PASTE.md](PASTE.md) to the AI that built the page and ask it for them. Rows you export yourself are the stronger check.
3. **Paste Box 1 into a new chat**, then the number, what it should count, and the rows. Swap customer names for "Customer 1" and so on.
4. **If it does not match**, copy the "Ask the builder" message back to the AI that built it. After the fix, check again with a different day.

## What it looks for

- Cents shown as dollars, or a currency sign changed without converting the amount.
- One order added twice because it has two items.
- Two real orders treated as one because they cost the same.
- Test, cancelled or refunded items counted by mistake.
- Missing records, and blanks treated as zero.
- Days that start in a different time zone, and part months compared with full ones.
- An average of averages, or a percentage of the wrong total.
- Numbers with nothing behind them.

## A small example

This is from a real test run with a made-up shop, shortened. The dashboard said **Revenue: $19,000.00** for one day.

- Value from the rows: **$110.00**. DOES NOT MATCH.
- The math: orders 101, 102 and 103 came to 3,000 + 3,000 + 5,000 = 11,000 cents.
- Likely cause: two orders had two items each, so their totals were added twice. Then cents were shown as dollars.

The same page said **Items sold: 5**. That one was right, and it said so.

## Be honest about what it is

- It checks the slice you give it. A match on one day does not prove the whole year.
- It cannot see your database, and it cannot know if rows are missing from what you paste.
- AI chats can get arithmetic wrong. The math is shown so you can redo it with a calculator.
- "Likely cause" is a lead, not proof.
- For taxes, payroll or anything you will sign, have a qualified person check it.
- Tested on one model (claude-sonnet-5-5) through the API, with small made-up examples: 8 calls. Not tested in the ChatGPT, Claude, Grok or Gemini apps, on a large file, or on a real business. Box 3 was not tested. See [TEST.md](TEST.md).

## Where the idea comes from

In December 2026, [Deepnote published a benchmark](https://deepnote.com/research/data-apps-benchmark) in which five AI tools built 250 data apps from the records of a made-up company. Deepnote reports that nine apps visibly failed, and that 66 of the 241 working ones (27.4%) had a serious data error. One showed $536,446 as $53.6 million. Those are Deepnote's results, not ours.

People on X added to it:

- [Suraj Sharma (@suraj_sharma14)](https://x.com/suraj_sharma14/status/2135393168690761866) wrote that making a pretty data app is easy now, and "Trusting the numbers inside it is the real problem."
- [Kevin Marulanda J (@thismadeusmile)](https://x.com/thismadeusmile/status/2135651154117755097) and [Tazqen (@tazqen)](https://x.com/tazqen/status/2135650698486264276) worked through the two $30 orders trap: a fix for double counting that also merges two real orders.
- [Dhrumit (@whiteblueskyy)](https://x.com/whiteblueskyy/status/2135369468822114400) suggested asking the AI to write code that does the math, then running it yourself.

The pastes are our own wording. None of them has reviewed or endorsed this package.

Nearby on this shelf: [Second Look](https://github.com/gregsonworks/starter-shelf/tree/main/packages/second-look) checks finished work against rules you wrote first. [Actually Done](https://github.com/gregsonworks/starter-shelf/tree/main/packages/actually-done) checks whether a task really finished. Number Check does one job: is this number right?

## License

MIT. See [LICENSE](LICENSE).
