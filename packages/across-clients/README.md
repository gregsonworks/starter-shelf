# Across Clients

Three pastes that help you check whether the same MCP server works in each AI app you care about, including the case where one app expects a sign-in and another expects none.

MCP is a way to plug a tool into an AI app. The AI app is the client. People often try a server in one client, see it work, and assume it will work everywhere. Then a second client fails review, or connects and shows the model something different.

A common version of that: the server is changed to require a sign-in (OAuth), but the package, the setup notes, or the other client still act as if there is no sign-in. Same server. Different assumptions.

Across Clients has you write down, before you test, which clients matter and what each one is supposed to assume about sign-in. Then you try the same server in each client yourself and paste what happened. It builds a small table and gives one verdict. It does not connect to any client for you.

No code to install. Works in ChatGPT, Claude, Grok, Gemini or any other AI chat. There is also a short block for a coding agent that keeps a rules file.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Client Card (before you test, any AI chat).** Paste it with the server and the clients you care about. It writes one row per client: what sign-in that client is supposed to use, what the setup notes say, and what you will try.
2. **Across Clients Check (after you try them, any AI chat).** Paste your Client Card and what you saw in each client. It marks each client, flags a sign-in mismatch, and gives one verdict.
3. **Same server rules for agents (AGENTS.md, CLAUDE.md, custom instructions).** A short block that tells a coding agent not to call a server "working" from one client, and to check sign-in assumptions in each client you named.

## The four verdicts

- **SAME IN EACH CLIENT**: every client you named was tried, and each one connected and behaved the way its row said it should.
- **DIFFERS BY CLIENT**: at least one client worked and another failed, or one client showed the model something different, and the difference is not only a sign-in mismatch.
- **AUTH MISMATCH**: a client, the package, or the setup notes expected no sign-in while the server requires one, or the reverse.
- **CANNOT TELL**: a client you named was not tried, or too little was pasted to judge.

If both a sign-in mismatch and another difference show up, the verdict is AUTH MISMATCH, and the other difference is listed under DIFFERS.

## How to use it: 3 steps

1. **Before:** copy Box 1 from [PASTE.md](PASTE.md), paste it into any AI chat, and name the server and the clients. Keep the Client Card.
2. **Try:** open the same server in each client yourself. Note whether it connected, whether it asked you to sign in, and what the model was shown or what error you saw. Do not paste tokens, keys or passwords.
3. **Check:** copy Box 2 into a chat, paste the Client Card and your notes, and read the verdict.

## Be honest about what it is

- It only knows what you paste. It cannot open your AI apps, run your server, or see a review.
- It is a checklist helper, not a test runner and not a security review. Passing it does not mean a client or a reviewer will accept the server.
- Clients change. A result from today can be wrong after an update.
- Do not paste passwords, access tokens, client secrets or private customer details into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

On Dec 18, 2026, [Manideep Gouraram (@Manideep2608)](https://x.com/Manideep2608/status/2133933880520671373) wrote: "Client support is where I keep getting caught. My MCP server worked in one client, then broke in another review after I moved it to OAuth only and the package still expected no auth. Same server, different assumptions. How do you test MCP apps across clients?"

On Dec 14, 2026, [Prathmesh Patel (@PrathmeshPatel_)](https://x.com/PrathmeshPatel_/status/2132379485127249975) wrote that MCP tool responses can be confusing, and that what actually gets shown to the model, and how many tokens it costs, varies a lot by client.

Credit to them for naming the problem. The pastes here are our own wording. Neither of them has reviewed or endorsed this package.

Nearby on this shelf: [Skill Check](https://github.com/gregsonworks/starter-shelf/tree/main/packages/skill-check) gives a first look at a skill, MCP server or plugin before you install it. Across Clients starts after that, when the same server has to work in more than one client.

## License

MIT. See [LICENSE](LICENSE).
