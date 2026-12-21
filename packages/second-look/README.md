# Second Look

Three pastes that have a fresh AI chat, one that did not build the work, check what an AI agent made against rules you wrote before the work started. The checker reports. It does not change anything until you say so.

An AI agent finishes a task and says everything works. If it missed a rule or broke an edge case, it often will not catch that, because it is checking its own work with the same assumptions it used to build it. A second look from a chat that did not do the build, using rules written before anyone started, is a better check than the builder's own "done".

Second Look splits the job in two. Before the build, you write a Ready Card: what must be true when the work is finished, written as things a person can check. After the build, you open a new chat, or a different AI, and paste that card with the result itself: the changed files, a screenshot, the page, the diff. You do not hand the checker the builder's summary as proof. The checker marks each rule, lists changes nobody asked for, and stops. You decide what to fix, and you look at the result yourself before you call it ready.

No code to install. Works in ChatGPT, Claude, Grok, Gemini or any other AI chat. There is also a short block for a coding agent that keeps a rules file.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Ready Card (before the build, any AI chat).** Paste it with the task you are about to give an agent. It writes a short card: MUST BE TRUE, MUST NOT CHANGE, and one NASTY CASE, each as something you can check by looking. You keep the card outside the builder's chat.
2. **Second Look (after the build, a fresh AI chat).** Paste it into a chat that did not build the work. Then paste the Ready Card and the result. It marks each rule MET, NOT MET, NOT SHOWN or CANNOT TELL, lists EXTRA CHANGES, and gives one verdict. It does not edit, fix or rewrite the work.
3. **Split the jobs rules (AGENTS.md, CLAUDE.md, custom instructions).** A short block that tells the agent that builds not to be the one who declares the work ready, and tells a checking agent to report only and wait for you.

## The four verdicts

- **READY FOR YOUR OWN LOOK**: every MUST BE TRUE item is met by the result you pasted, nothing on MUST NOT CHANGE was changed, and no extra change was found. This is not a ship decision. You still look yourself.
- **SEND BACK**: at least one rule is not met, something that should not change was changed, or an extra change was found.
- **NOT SHOWN**: the result you pasted does not show enough to judge one or more rules. Ask for the missing proof. Do not treat this as a pass.
- **CANNOT TELL**: there is no Ready Card, or no result to look at.

## How to use it: 4 steps

1. **Before:** copy Box 1 from [PASTE.md](PASTE.md), paste it into any AI chat with the task, and save the Ready Card it gives you.
2. **Build:** give the task to your agent as usual. Keep the Ready Card out of that chat if you can, so the builder is not also writing the test.
3. **Check:** open a new chat, or a different AI. Copy Box 2, paste the Ready Card, and paste the result itself. Do not paste only the builder's "done" message.
4. **You look:** read the marks. Decide what, if anything, goes back to be fixed. Then try the result yourself before you call it ready.

## Be honest about what it is

- It only knows what you paste. It cannot open your project, run your app, or see files you did not paste.
- A fresh chat is not a guarantee. It can miss things too. That is why the last step is you looking at the result.
- If you paste the builder's summary and not the result, it will say NOT SHOWN rather than trust the summary.
- The checker is told not to change the work. If a chat starts rewriting anyway, stop it and keep the report.
- Do not paste passwords, keys or private customer details into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

On Dec 21, 2026, [George Sostak (@nocodeprodev)](https://x.com/nocodeprodev/status/2135044133416800682) wrote that he does not let the AI agent that built a feature decide whether it is ready. He said he does not write code himself, so he cannot read every line. His split: write acceptance criteria before the ticket starts, let one agent build, and have a second model review the work from scratch against those criteria, then test it himself as a user. He asked: "How do you check an AI agent's work before shipping a feature?"

In the replies, people described the same gap as an agent grading its own homework. The same day, [Unmanned AI (@unmannedai)](https://x.com/unmannedai/status/2135028188069650644) wrote that the agent that builds a task never checks it, and that a second agent runs it from scratch with only the instructions in the file. [Gustavo Gonzalez (@aguardientico)](https://x.com/aguardientico/status/2135044511709708592) said letting the other tool review the diff before commit catches more than asking the same model to grade its own homework. [Steve Wahl (@WahlSteve)](https://x.com/WahlSteve/status/2135080377504985357) asked whether a reviewing agent should be allowed to change anything, and said he wants a chance to disagree first.

Credit to them for naming the problem. The pastes here are our own wording. None of them has reviewed or endorsed this package.

Nearby on this shelf: [Actually Done](https://github.com/gregsonworks/starter-shelf/tree/main/packages/actually-done) is you checking the real end state against a finish line you wrote. [Fixed Means](https://github.com/gregsonworks/starter-shelf/tree/main/packages/fixed-means) agrees what "fixed" means before work starts. [Only What I Asked](https://github.com/gregsonworks/starter-shelf/tree/main/packages/only-what-i-asked) catches extra changes. Second Look is the separate checker: a chat that did not build the work, reading rules written before the build, reporting without changing anything.

## License

MIT. See [LICENSE](LICENSE).
