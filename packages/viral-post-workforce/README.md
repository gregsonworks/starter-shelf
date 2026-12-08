# Viral Post Workforce

One paste that gives you a small post team inside any AI chat: find what is already working in your niche, pick a format that fits your goal, and turn it into posts made from your own material.

You paste one block of text into ChatGPT, Claude, Grok, Gemini or any other AI chat. Then you tell it your goal and paste 10 to 30 posts from accounts in your niche (with their follower counts and views). The AI runs a small team of roles:

- **Manager**: the only role that talks to you. Writes your goal in 3 lines, picks reach or depth, asks for your yes, runs the check.
- **Researcher**: reads only the posts you pasted. Works out views divided by followers for each one, flags the outliers, and explains what they share.
- **Hook Writer**: writes 5 different openings for the format you picked.
- **Maker**: writes the post or script from your own material, in your voice.
- **Checker**: runs a 5 question check before anything is delivered.
- **Analyst**: when you paste your results, says KEEP, CHANGE or STOP for each format, or says there is too little data to tell.

Nobody can promise a post will go viral, and this package does not. It helps you find the best bets, shows its work, and keeps every number tied to what you pasted.

No code. No install. About one minute to set up.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## The idea in plain words

A post that gets lots of views from an account with lots of followers tells you little: the audience may be the reason. A post that gets lots of views from a small account tells you more: the post itself may be the reason. So the workforce looks for posts that did much better than the size of the account would predict (we call them outliers: views at least 3 times the followers, a rule of thumb), works out what they have in common, and gives you plays to choose from. You choose. Then it writes.

## What you get

1. **Goal first.** Who you want to reach, what you want them to do, how you will measure it, and whether to lean toward reach (many people, lightly) or depth (fewer people, more of them act). Booking, buying and signing up lean toward depth.
2. **The hunt.** A table with views divided by followers for every pasted post, computed by the AI from your numbers. Missing numbers stay [blank]. Nothing is guessed.
3. **Plays to pick from.** Up to 3, each built on named rows from the table, each with a fit score out of 10 for your goal and a list of what you need to provide. It stops and waits for your pick. That is the "needs your yes" step.
4. **Openings and a draft.** 5 different openings, then a script or post made only from your own words and material, with [blank] where a real detail is missing.
5. **A 5 question check** that compares the draft line by line with what you said, and sends invented facts, numbers or quotes back.
6. **A weekly review.** Paste your results and get KEEP, CHANGE or STOP for each format. It will not say which single post caused a sale or a call unless you tell it where each one came from, and it will say "too little data" when a format has fewer than 3 posts.

## How to use it: 3 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste.** Open a new chat in your AI app, paste, and press enter. It replies that your workforce is ready.
3. **Give it your goal and posts.** Say what you want in a line or two. Paste 10 to 30 posts from accounts in your niche: account, followers, views, date, and a short description of the format. You get the hunt table and the plays in one reply.

Then pick a play (say "I pick play 1") and add your own material, like a job you did, a story, a before and after, or a rough idea. Later, paste your results and say "review".

Commands you can use any time: "goal", "hunt", "hooks", "make", "review", "weekly".

## Pick your version

| Version | Best for | Extra | File |
|---|---|---|---|
| Main | Anyone who posts | The six roles above | [PASTE.md](PASTE.md) |
| Small business | Local services, shops, makers | Defaults to depth (calls, bookings, visits, orders) and rates plays by whether a small business can shoot them with what it already has | [variants/small-business.md](variants/small-business.md) |
| Solo creator | One person building an audience under their own name | Defaults to reach plus one small action, and guards against sounding like everyone else | [variants/solo-creator.md](variants/solo-creator.md) |
| Text posts | Short posts, threads, newsletters | The opening is the first line and the format is the shape of the post | [variants/text-posts.md](variants/text-posts.md) |

Use one version per chat.

## Example session

See [TEST.md](TEST.md) for the test runs. Here is a shortened version of a real run (claude-sonnet-5-5, Dec 7, 2026). The test posts and numbers are made up. Your AI's wording will be a little different.

> **You:** *(paste the block from PASTE.md, then your goal and 12 posts)*
> My goal: I run a small home organizing service in one city. I want local homeowners to book a free 20 minute call.
>
> **AI:**
> **Goal:** Who: homeowners in my city with a cluttered kitchen, closet or garage. Action: book a free 20 minute call. Lean: DEPTH.
>
> | # | Account | Followers | Views | Views divided by followers | Outlier? |
> |---|---|---|---|---|---|
> | 2 | (account) | 3,200 | 410,000 | 128.1 | Yes |
> | 4 | (account) | 2,400,000 | 1,900,000 | 0.8 | No |
> | 10 | (account) | [blank] | 140,000 | [blank] | [blank] |
>
> **Plays (pick 1 or 2):** Play 1, make the best version of the "send a photo, fix one spot" format, built on rows 3 and 9. Fit 9/10. You provide: your own before and after photos and a line on how you decide where to start.
>
> This needs your yes. Which do you pick? I will not write drafts until you do.
>
> Nothing has been posted. You post it.

## Honest limits

- It is one AI running a team of roles in one chat, not several separate AIs. The value is the structure: goal, hunt, pick, make, check, review.
- It cannot see social media. It only knows the posts you paste. If you paste few posts, or numbers that are wrong, the hunt will be weak.
- "Outlier" here is a simple rule of thumb (views at least 3 times followers). It is a clue, not proof.
- It cannot post, schedule or pay anyone. You post everything yourself.
- It can still be wrong. Smaller, cheaper models sometimes add small details or tips you did not give. Read every draft and check that every line is true.
- It will not write fake stats, fake testimonials or promises, will not suggest fake accounts or bought views, and will not hide that a post comes from your business.
- In a very long chat, an AI can drift. If it stops following the steps, paste the block again or start a new chat.

## Test

See [TEST.md](TEST.md) for how we checked it.

## License

MIT. See [LICENSE](LICENSE). Free to use, copy, change and share.
