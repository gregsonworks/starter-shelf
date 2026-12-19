# Status Line

Three pastes that make every AI agent write one short status line on the task itself, so you can tell from your phone whether it is still working, waiting on you, blocked, or quietly stuck, without opening the tool it runs in.

When one AI hands work to another, the handoff often goes one way. The task gets passed along, but the status does not always come back. If a step gets blocked, the agent you started with may never hear about it. You end up opening the other tool to see whether the agents are still working or waiting for something.

Status Line puts the status on the task, not in a separate app:

- **One line per step.** When a task starts, is handed on, finishes a step, waits, gets blocked, or is done, the agent adds one line to the task.
- **Fixed words.** Each line carries one state: STARTED, WORKING, HANDED TO, WAITING ON YOU, BLOCKED, DONE or FAILED, so a glance tells you where it stands.
- **A time on every line.** If no new line shows up for longer than you expect, that silence is the signal.
- **A check you can paste.** Paste the lines you have, and it sorts each task into NEEDS YOU, QUIET, MOVING, DONE or FAILED, and says what to ask next.

No code. No install. Works with any AI chat or agent that can write a line on a task, a note, or a file you can read.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What is in the box

1. **Status line rules (once, into each agent's instructions).** A short block that tells an agent to add one status line to the task at each start, handoff, finished step, wait, block, and finish, and to say plainly when it is waiting on you.
2. **Status check (when you want to know where things stand).** Paste the status lines from your tasks, plus the current time if you know it. It groups the lines by task, marks each task NEEDS YOU, QUIET, MOVING, DONE, FAILED or CANNOT TELL, and writes the one question to ask for anything that needs you.
3. **Status line on a task note (for a handoff you write yourself).** Paste it with the task you are giving an agent. It asks that agent to keep the status lines on that task, and writes the first line for you to copy onto it.

## How to use it: 4 steps

1. **Set the rule.** Paste Box 1 into the instructions of each agent that takes part in the work, once.
2. **Or start from the task.** If you cannot change an agent's instructions, paste Box 3 together with the task.
3. **Read the lines.** Look at the task from your phone. The last line is the latest status.
4. **Check for silence.** If a task has no new line for longer than that step usually takes, paste the lines into any AI chat with Box 2. QUIET means check on it. It does not prove the agent is stuck.

## Be honest about what it is

- It does not watch your agents. It cannot send you a message, and it cannot see a tool you did not paste from.
- It only works if the agents follow the rule and can write on the task or somewhere you can read. An agent can skip a line. A missing line is a reason to look, not proof of a failure.
- QUIET is judged from the times on the lines and the time you give. If times are missing, it says CANNOT TELL instead of guessing.
- DONE on a status line is what the agent reported. It is not proof the work is right. For that, use [Done Receipt](../done-receipt/).
- It is a request to your AI, and AI can make mistakes. Glance at the lines before you rely on them.
- Do not paste passwords, keys or private customer details into a chat.
- Not tested through a model. We checked the wording by hand against the checks in [TEST.md](TEST.md), so you can try them yourself.

## Where the idea comes from

Meora World (@MeoraWorld) asked on X on Dec 19, 2026 (9:55 AM Phoenix time): ["how do you know an agent is stuck if it never tells you?"](https://x.com/MeoraWorld/status/2134331760192180714) They described a chain of agents, started from a phone, where getting the task across worked but getting status back did not, so they had to open another app to see if the agents were still working or waiting.

In the replies, Maxwell (@xplicitdigital) suggested: ["Put the status on the task itself, so each handoff writes one line you can read from your phone without opening Orca."](https://x.com/xplicitdigital/status/2134351336439239007) Meora World later wrote that they would try one status line per handoff, right in the task.

We took that suggestion and wrote it as pastes anyone can use. This is not a product and it does not connect your agents. It is a rule for writing the line, and a check for reading the lines.

Nearby on the shelf: [Phone Check-In](../phone-check-in/) makes a coding agent end each stop with a short card. [Handoff Envelope](../handoff-envelope/) packs the work itself for the next agent. Status Line is about the status coming back while the work is still going.

Meora World and Maxwell have not reviewed or endorsed this package.

## License

MIT. See [LICENSE](LICENSE).
