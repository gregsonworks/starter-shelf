# Secrets Audit

**Paste key NAMES and LOCATIONS only, never key values.** If you do paste a value, this will not repeat it, and it will tell you to treat that secret as exposed.

You run AI agents and tools that use secrets: API keys, tokens, passwords. Some of those secrets are in places you have forgotten: pasted into a chat, sitting in an agent's logs, in a .env file an agent can read, in a notes file, in three tools at once. Secrets Audit takes a list of where your secrets live and hands back one audit with four sections:

- **FIX FIRST**: secrets to rotate now, only when your own words show one has left a safe place (pasted into a chat, left in agent logs or history, committed to git, in a public or shared place, or used by an agent without your approval). Each item quotes your words and says why it is on the list.
- **MAP**: one table. Each secret, every place it lives, and which agents and tools can reach it. It flags the same secret in more than one place, one key shared by several agents, and files an agent can read. Anything you did not say is "not stated".
- **ONE-PLACE PLAN**: steps you carry out yourself to move everything into one place of your choice, with a step to stop agents opening secret files on their own. It is store-neutral. It does not tell you which product to buy.
- **HONEST LIMITS**: what it cannot see. Always shown.

It is a free check and plan that comes BEFORE you pick a place to keep your secrets. It is not a vault, it does not store anything, and it sells nothing.

You paste one block into ChatGPT, Claude, Grok, Gemini or any other AI chat. Then you paste your list. No code. No install.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## Where the idea comes from

In the week before Dec 10, 2026, people on X kept describing the same three problems. Times are Phoenix time.

**1. Keys pasted into an AI chat, then left in chat history or agent logs.**
- @kylekane wrote on Dec 5, 2026 (3:39 PM) in a reply: ["Every API key I pasted at 3 AM is sitting in there"](https://x.com/i/status/2129344926982738244)
- @River008647 wrote on Dec 9, 2026 (7:50 PM): ["A key pasted into a chat can end up in a log somewhere."](https://x.com/i/status/2130857543098396770) The same post asks: "How do you manage your secrets?"
- @amirsadjady wrote on Dec 5, 2026 (5:05 PM) in a reply: ["the agent history folder is basically a keychain you forgot you printed out"](https://x.com/i/status/2129366463341318588)
- @Mantasexe wrote on Dec 7, 2026 (2:10 AM): ["i'll go first: an entire .env file. at 3am. no regrets (some regrets)(possibly API got leaked)"](https://x.com/i/status/2129866080265052206)

**2. Agents reading .env or config files on their own, and using or exposing the key.**
- @socrates_o1 wrote on Dec 9, 2026 (10:50 PM): ["Codex read secrets from my .env and used my OpenAI API key for paid calls I never approved."](https://x.com/i/status/2130902847336460532)
- @Tanguyvbc wrote on Dec 7, 2026 (5:14 AM): ["Found 3 API keys in my agent's trace last night. It read the env file to debug a 401 then pasted everything into its own context."](https://x.com/i/status/2129912525538160923)
- @s7trimm wrote on Dec 5, 2026 (8:11 AM): ["I found more: a trading API key in an old notes file, and a live OAuth client secret from one app sitting in another app's env file."](https://x.com/i/status/2129232101056639447)

**3. Keys spread across tools, with no single place built for agents.**
- @michael_chomsky wrote on Dec 9, 2026 (1:39 PM): ["Passwords and API keys should be in only one place, and they should be available to agents."](https://x.com/i/status/2130764411480703235)
- @EngineerBhebhe wrote on Dec 9, 2026 (1:27 PM): ["How do you manage secrets for autonomous AI agents?"](https://x.com/i/status/2130761194055016634)

Other builders on X are already making places to keep secrets for agents. We did not build one. We took the step that comes first, whichever place you choose: knowing what you have, where it is, which agents can reach it and which keys have already leaked. Then a plan you carry out yourself.

None of the people above have reviewed or endorsed this package.

## Who is on the desk

- **Desk**: the only role that talks to you.
- **Reader**: reads each line and pulls out the name, every place, and every agent or tool that can reach it.
- **Mapper**: builds the MAP and finds copies in more than one place.
- **Checker**: before you see the audit, checks that no value is repeated, nothing was invented, and every FIX FIRST item quotes your own words.

It is one AI playing these roles in one chat, not four separate AIs.

## How to use it: 4 steps

1. **Make your list.** For each secret: its name (for example OPENAI_API_KEY), every place it lives, and which agents or tools can reach it. One line each. Never the value. Not sure where things are? Use [variants/where-to-look.md](variants/where-to-look.md) first. It asks you one question at a time and builds the list.
2. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
3. **Paste.** Open a new chat in your AI app, paste, and press enter. It replies that the desk is ready. Then paste your list.
4. **Do the plan.** Rotate the FIX FIRST items yourself, type each new value only into the place you chose (never into a chat), move the rest one by one, and delete the old copies. Paste an update when you are done and say "update" for a fresh audit.

Commands you can use any time: "update", "ask me questions", "start over".

If you paste a value by mistake, the audit starts with a notice that it left the value out, and puts that secret first on FIX FIRST. The value is still in your chat history, so rotating it is the real fix.

## What an audit looks like

This is from a test run with a made-up setup. Every name and place in it is invented. The person says Claude Code can open the folder and that an agent made paid calls they never approved.

**FIX FIRST**

1. **OPENAI_API_KEY**
   - Your words: "Last week the agent ran a script that made paid calls with it and I did not approve that."
   - Why it is here: an agent used the key without your approval.
   - Next step (suggestion): make a new key at the provider, delete the old one, then check the provider's usage and billing page for calls you did not make.

**MAP**

| Secret name | Every place it lives | Agents and tools that can reach it | Notes |
|---|---|---|---|
| ANTHROPIC_API_KEY | .env at the root of the "invoice-tool" repo | Claude Code | AGENT CAN READ. SCOPE: not stated. |
| OPENAI_API_KEY | .env at the root of the "invoice-tool" repo | the agent (not named) | AGENT CAN READ. Used without approval (see FIX FIRST). |
| STRIPE_TEST_KEY | .env.local in the "invoice-tool" repo | The test runner. Claude Code, from "full file access". | SHARED. AGENT CAN READ. |

Secrets: 3. In more than one place: 0. Shared by several agents or tools: 1.

The ONE-PLACE PLAN and HONEST LIMITS follow in the full run: [test-runs/anthropic-agent-reads-env.txt](test-runs/anthropic-agent-reads-env.txt). A run where the person pasted a fake value is in [test-runs/anthropic-pasted-value.txt](test-runs/anthropic-pasted-value.txt), and a messy seven-secret setup with an update is in [test-runs/anthropic-messy-map-and-update.txt](test-runs/anthropic-messy-map-and-update.txt).

## Pick your version

| Version | Best for | File |
|---|---|---|
| Main audit | You know roughly where your secrets are and want the audit and plan | [PASTE.md](PASTE.md) |
| Where to look | You are not sure where your secrets are. Asks one question at a time and builds the list | [variants/where-to-look.md](variants/where-to-look.md) |
| Standing rule | Tell each of your agents not to open secret files or print key values | [variants/agent-rule.md](variants/agent-rule.md) |

## Honest limits

- It only knows what you list. It does not scan your machine, repos, logs or accounts, so it cannot find a secret you did not list.
- It cannot tell whether a key is still live, or whether anyone else has used it.
- It does not store, move or rotate anything. You do that.
- Pasting into an AI chat is itself one of the exposure spots people described. That is why it asks for names and places only, and why a pasted value goes on the rotate list.
- The standing rule for agents is a request, not a lock. An agent that can open a file can still open it. Taking the values out of files the agent can reach is the lock.
- It does not know the settings or menus of any particular agent or provider. Where it does not, it says to check that tool's documentation.
- Tested via API on made-up setups only, not the chat apps. See [TEST.md](TEST.md).

## License

MIT. See [LICENSE](LICENSE).
