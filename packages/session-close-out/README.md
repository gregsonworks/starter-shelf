# Session Close-Out

Three pastes that end a chat or coding session with a short note you keep, so you can tidy your list of sessions, start fresh when a session wears out, and pick the work back up without losing decisions.

People who use AI chats and coding agents every day end up with a long list of sessions. Some are finished, some are half done, and some have names that say nothing. It is hard to tell which ones to keep, which to archive, and whether deleting one would lose a decision. On top of that, a long session slowly gets worse: the agent starts apologizing, fixes a fix it made earlier, or forgets what it changed. Starting fresh helps, but only if what mattered comes with you.

Session Close-Out gives you a short note at the end of a session, kept outside the chat:

- **SESSION NAME**: a name you can find later, with the project, what it was for, and the date.
- **DONE, NOT DONE, DECISIONS, LIMITS AND CORRECTIONS, TRIED AND FAILED**: what happened, in plain words.
- **NEXT STEP** and a **RESUME LINE**: how to pick the work back up in a new session.
- **SUGGESTED STATE**: KEEP OPEN, START FRESH, ARCHIVE, or DELETE CANDIDATE, with a reason. You decide.

No code. No install. Works in ChatGPT, Claude, Grok, Gemini or any other AI chat, with a short block for coding agents.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Close-Out (in the session you are leaving).** Paste it at the end of a chat or coding session. It writes the CLOSE-OUT note from the conversation, lists any signs the session was wearing out, suggests a state, and writes a resume line for a new session.
2. **Session Sort (tidy a list of sessions).** Paste your list of sessions, such as the names in your sidebar, plus any close-out notes. It suggests a name and a state for each one, points out duplicates, and lists the sessions to close out before you archive or delete anything.
3. **Close-out rules for coding agents (AGENTS.md, CLAUDE.md, or the start of a session).** A short block that tells the agent to write a close-out when you say so or when the session is wearing out, to save it where you can find it, never to delete or archive sessions itself, and to read the last close-out when a new session starts.

## How to use it: 4 steps

1. **Close out.** When you finish a session, leave it for later, or notice it wearing out, paste Box 1. Copy the note somewhere you own, like a notes file or a CLOSE-OUTS.md next to your work.
2. **Follow the suggested state.** If it says START FRESH, open a new session and paste the resume line with the note. If it says ARCHIVE, leave it or archive it in your tool. If it says DELETE CANDIDATE, check it yourself before deleting.
3. **Tidy the list.** When your list of sessions gets messy, paste Box 2 with the session names and your close-out notes.
4. **For a coding agent,** paste Box 3 into its rules file once. Then "close out" is enough to get the note.

Not a coder? The same steps work for any AI chat. "Sessions" are just your saved chats.

## Be honest about what it is

- It does not organize your app for you. It cannot rename, archive or delete sessions in your sidebar. It writes a note and suggestions, and you make the changes in your tool, if your tool allows them.
- It only knows what is in the conversation or what you paste. If part of the session is missing, the note can miss a decision.
- The suggested state is a suggestion. Deleting a session may remove the chance to resume it, so check a DELETE CANDIDATE yourself first.
- It is a request to your AI, and AI can make mistakes. Glance at the note before you rely on it.
- Do not paste passwords, keys or private customer details into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

On Dec 17, 2026, [Ellison (@elliejhuang)](https://x.com/elliejhuang/status/2133741226318831819) posted: "my claude code sidebar is such a headache to look at rn 😅 does anyone have a good organization tactic here? are you deleting chats when they're done?" In the replies, [Kaya (@jacksunny18)](https://x.com/jacksunny18/status/2133815740629475647) wrote: "I never delete them ... archiving keeps resume intact."

On Dec 12, 2026, [Dextro (@loading_X__)](https://x.com/loading_X__/status/2131914259173130293) asked: "How do you know it's time to start a new session in your coding agent? Mine: when it starts apologising. What's your sign?" Replies named other signs. [Chakit (@arorachakit)](https://x.com/arorachakit/status/2131950331408040346): "when it starts fixing the fix it made ten minutes ago". [ℤen (@atzenn)](https://x.com/atzenn/status/2132110120620617977): "when it stops citing the actual files and starts summarising from memory". [Xindi Wang (@xindi_w)](https://x.com/xindi_w/status/2132268282270921075): "when it rereads a file it edited two turns ago and asks what changed." [Vishal Paliwal (@iamvishal16_ios)](https://x.com/iamvishal16_ios/status/2131950391747363231): "when it starts restating the task without advancing it." [Aakash (@aakashH242)](https://x.com/aakashH242/status/2131943750935142491) wrote that when starting fresh, "I'd bring over the decision, the evidence and the next check so it can pick up where we left off."

Credit to them for naming the problem and the signs. The pastes here are our own wording and a plain-chat version for people who do not read code. None of them has reviewed or endorsed this package.

Nearby on this shelf: [Pin Card](https://github.com/gregsonworks/starter-shelf/tree/main/packages/pin-card) saves the rules, limits and decisions from a long chat so you can see what a summary dropped. [Handoff Envelope](https://github.com/gregsonworks/starter-shelf/tree/main/packages/handoff-envelope) packs a half-finished job for a different AI or tool. [Why Log](https://github.com/gregsonworks/starter-shelf/tree/main/packages/why-log) keeps the reasons behind decisions in a file you own. Session Close-Out is about ending and sorting sessions: a note per session, a suggested state, and a tidy list.

## License

MIT. See [LICENSE](LICENSE).
