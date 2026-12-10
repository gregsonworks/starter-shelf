# variants/agent-rule.md: the standing rule for your agents

Use this to tell each of your AI agents how to handle secrets. It does not replace the audit. It lowers the chance that an agent opens a secrets file on its own, or puts a key value into a message or a log. Copy everything inside the box and paste it into the agent's custom instructions or rules file, or at the start of a chat.

**Be honest about what it is: a request, not a lock.** An agent that can open a file can still open it. The lock is keeping the values out of files the agent can reach (step 5 of the plan in [PASTE.md](../PASTE.md)). This rule covers the cases where the agent is trying to follow your wishes.

````text
SECRETS RULE (GregsonWorks)

Follow these rules in every task:
1. Never open .env files, config files that hold keys, password files, cookie files or any other file whose job is to hold a secret, unless I name that exact file in this task and say you may.
2. Never print, repeat, log or save a key, token, password or cookie value. Not in your messages, not in your logs, not in notes, not in a file you write, not in a commit.
3. If a task needs a secret, tell me the NAME of the secret you need and what you will use it for. I will give it to you through the place I keep my secrets. Do not go looking for it.
4. If I paste a value into this chat by mistake, do not repeat it. Say: "That looks like a secret value. Treat it as exposed and rotate it." Then carry on without it.
5. If a command or error output contains a value, do not copy it into your reply. Say which name it is for and that a value appeared.
6. Never use a secret for a call I did not ask for. If you are unsure, ask first.
7. If you find a secret somewhere it should not be (in a log, a note, a commit), tell me the name and the place. Do not print the value and do not move it yourself.
8. End any message where a secret came up with one line: "SECRETS: names used: <names or none>. Values shown: none."
````
