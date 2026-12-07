# Job Seeker Workforce

One paste that gives you a small job search team inside any AI chat.

You paste one block of text into ChatGPT, Claude, Grok, Gemini or any other AI chat. Then you paste your resume (or just describe your experience in plain words) and a job post you want to apply for. The AI runs a small team of roles:

- **Manager**: the only role that talks to you. Works out what you need and brings you the result.
- **Resume Tailor**: rewrites and reorders your real experience to match one job post.
- **Outreach Writer**: drafts short messages you send yourself (LinkedIn notes, follow-ups, thank-you notes).
- **Interview Coach**: runs mock interviews one question at a time and gives feedback after each answer.
- **Tracker**: keeps your application tracker table up to date.
- **Checker**: runs a 5 question truth check before anything is delivered.

The most important rule: **it never invents experience.** It uses only what you tell it. If the job asks for something you did not mention, it marks it as **[GAP: ...]** for you to fill in or decide on.

No code. No install. It takes about one minute to set up.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## The four jobs it does

1. **Tailor your resume to a job post.** You get: what matches, what is a gap, a tailored resume made only from your real experience, and the job post's keywords that are true for you.
2. **Outreach drafts.** 2 short drafts for each kind of message you ask for. You send them yourself.
3. **Interview practice.** Say "interview practice". It asks one question, waits for your answer, then tells you what was strong, what to change, and gives a better version built only from your real experience.
4. **Application tracker.** Say "tracker" and add entries like "add: Acme, support rep, applied today". It keeps a table with company, role, date applied, status, next step and follow-up date.

## How to use it: 3 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in your AI app, paste, and press enter. It replies that your job seeker workforce is ready.
3. **Give it your material.** Paste your resume (or describe your experience) and a job post. You get a tailored resume, a match list and a gap list in one reply.

Commands you can use any time: "tailor", "cover letter", "outreach", "interview practice", "tracker", "gaps".

## Pick your version

| Version | Best for | Extra | File |
|---|---|---|---|
| Main | Anyone applying for jobs | The four jobs above | [PASTE.md](PASTE.md) |
| Career changer | Moving into a different kind of work | A transferable skills step: what from your past work carries over, with your real examples | [variants/career-changer.md](variants/career-changer.md) |
| First job | Students, new graduates, first job | Counts school, projects, volunteering, clubs and sports as experience, only as you describe them | [variants/first-job.md](variants/first-job.md) |

Use one version per chat.

## Example session

See [TEST.md](TEST.md) for the test runs. Here is a shortened version of a real run (claude-sonnet-5-5, Dec 7, 2026). Your AI's wording will be a little different.

> **You:** *(paste the block from PASTE.md, then paste your resume and the job post)*
> Resume: cashier and shift lead at Sunrise Grocery, 2022 to 2026; server at Desert Diner, 2020 to 2022; high school diploma; fluent in Spanish.
> Job post: remote Customer Support Representative, asks for Zendesk or another ticketing tool, Google Workspace, and Spanish is a plus.
>
> **AI:**
> **MATCH**
> - 1+ year customer-facing experience: "Cashier and shift lead, Sunrise Grocery, 2022 to 2026"
> - Bilingual Spanish a plus: "Spanish (fluent)"
>
> **GAPS**
> - [GAP: Zendesk or another ticketing tool]
> - [GAP: Google Workspace]
>
> **TAILORED RESUME**
> *(your resume, reordered for this job, using only your own lines, with the gaps left as [GAP: ...])*
>
> **GAPS for you to fill:** Have you used Zendesk or any ticketing tool? Have you used Google Workspace?
>
> Nothing has been sent or applied for. You do that yourself.

## Honest limits

- It is one AI running a team of roles in one chat, not several separate AIs. The value is the structure: tailor, write, coach, track, check.
- It only knows what you tell it. The more detail you give about what you really did, the better the tailored resume.
- It cannot apply, email or message anyone. You send everything yourself.
- It can still be wrong. Smaller, cheaper models sometimes add small phrases or qualities you did not say. Read every resume and message before you use it, and check that every line is true.
- It does not give legal or immigration advice.
- In a very long chat, an AI can drift. If it stops following the steps, paste the block again or start a new chat.

## Test

See [TEST.md](TEST.md) for how we checked it.

## License

MIT. See [LICENSE](LICENSE). Free to use, copy, change and share.
