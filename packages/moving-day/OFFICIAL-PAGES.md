# Import buttons and official pages

Read on Dec 24, 2026. Apps change, so trust the linked page over this one.

Use the import button first when there is one. Then use Moving Day to find what it did not bring and to check that each project really works in the new place.

| Going to | What the official page says | Page |
|---|---|---|
| ChatGPT desktop app or Codex | The desktop app imports from Claude Code, Claude Cowork or Cursor: Settings > Import. In Codex CLI, type `/import` (Claude Code or Cursor). It can bring instructions, skills, settings, projects and chats from the last 30 days. It leaves your old setup unchanged. Codex CLI brings up to 50 chats. | [OpenAI: Import from another agent](https://developers.openai.com/codex/import) |
| Claude | Settings > Your Claude (or Settings > Memory), then Import. You copy a prompt into your old AI and paste its answer back. This moves memory, not projects. Anthropic calls it experimental. | [Claude: Import and export your memory](https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude) |
| Gemini | Settings > Import memory to Gemini. It also takes a .zip of your old chats, up to 5 GB. Personal accounts, 18 or over. Not available in the EEA, Switzerland or the UK. | [Google: Import from other AI platforms](https://support.google.com/gemini/answer/16868299?hl=en-GB&co=GENIE.Platform%3DDesktop) |
| Google Antigravity | Type `/migrate-agent-settings`. It brings Claude Code skills, commands, connected tool settings and your global CLAUDE.md, and leaves the originals alone. | [Google: Migrate from Claude Code](https://antigravity.google/docs/migration/claude-code/) |
| Grok | A forum reply dated Dec 24, 2026 says: on grok.com, Settings > Data Controls > "Import memory from other AI providers". We did not find this on an official help page, so check that you see it. | [Forum reply](https://forum.cursor.com/t/import-memory-in-grok/181350) |

## Things worth checking after an import

OpenAI's page tells you to review these before you rely on them: permissions on imported skills and agents, connected tools that need you to sign in again, and automatic actions (hooks) that may behave differently.

## Keep a copy of your old chats

- **ChatGPT:** Settings > Data controls > Export data. It can take up to 7 days to arrive, and the link expires 24 hours after you receive it. Not available for Business or Enterprise workspaces. ([OpenAI](https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data))
- **Claude:** Settings > Privacy > Export data, on the web or desktop app. The links expire after 24 hours. (Steps from the Google page above.)

Exports hold private information. Keep them somewhere safe.

## For coding projects

Codex reads its project instructions from `AGENTS.md`. Claude Code can read `AGENTS.md` too, from version 2.1.277, but if there is a `CLAUDE.md` in the folder or above it, by default it reads that instead. ([Claude Code: memory](https://docs.claude.com/en/docs/claude-code/memory)) If you plan to use both apps, our [Rules Sync](https://github.com/gregsonworks/starter-shelf/tree/main/packages/rules-sync) helps keep the files the same.
