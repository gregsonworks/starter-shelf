# Unslop Website

A small, local MCP server that reviews a website's HTML and CSS for common generic patterns and suggests concrete fixes. MCP is a standard way for an AI app to connect to a tool.

You ask an AI to build a website. It comes back with a purple gradient, a row of identical rounded cards, and a headline about unlocking seamless productivity. Unslop Website points to those patterns in your code and tells your AI what to change.

This is a real MCP server: [server.py](server.py). It uses fixed rules, runs on your computer, and needs only Python 3.9 or later. No extra Python packages, account or API key.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What it checks

The checks cover generic marketing copy, placeholder content, vague buttons, trust claims that need checking, purple and blue gradients, gradient text, frosted glass, glows, repeated cards, centered layouts, default fonts, emoji icons, and some basic accessibility and page structure problems. Ask your AI to call `list_checks` to see all of them.

It offers three tools:

1. **review_page.** Give it HTML, CSS, or both. It returns each finding with the source line, the matching text and a suggested fix.
2. **compare_pages.** Give it the original and revised source. It shows which findings are no longer detected, which remain and which are new.
3. **list_checks.** Lists every check and its ID.

## Set it up

### 1. Download the server

Install [Python](https://www.python.org/downloads/) if you do not have it.

On Mac or Linux, open Terminal and run:

```sh
mkdir -p ~/unslop-website
curl -fsSL https://raw.githubusercontent.com/gregsonworks/starter-shelf/main/packages/unslop-website/server.py -o ~/unslop-website/server.py
python3 ~/unslop-website/server.py --setup
```

On Windows, open PowerShell and run:

```powershell
New-Item -ItemType Directory -Force "$HOME\unslop-website"
Invoke-WebRequest https://raw.githubusercontent.com/gregsonworks/starter-shelf/main/packages/unslop-website/server.py -OutFile "$HOME\unslop-website\server.py"
py -3 "$HOME\unslop-website\server.py" --setup
```

The last command prints a configuration with the correct paths for your computer. It does not change any settings.

### 2. Connect your AI app

**Claude Desktop:** Open Settings, then Developer, then Edit Config. Paste the printed configuration. If the file already has `mcpServers`, add only the `unslop-website` entry inside it. Restart Claude Desktop. See the [MCP guide for local servers](https://modelcontextprotocol.io/docs/develop/connect-local-servers).

**Cursor:** Paste the same configuration into `.cursor/mcp.json` in your project, or `~/.cursor/mcp.json` for all projects. Keep any servers already listed. See [Cursor's MCP documentation](https://cursor.com/docs/mcp).

**Claude Code:** On Mac or Linux, run:

```sh
claude mcp add unslop-website -- python3 "$HOME/unslop-website/server.py"
```

See [Claude Code's MCP guide](https://code.claude.com/docs/en/mcp-quickstart).

The configuration looks like this. Use the paths printed on your own computer:

```json
{
  "mcpServers": {
    "unslop-website": {
      "command": "/usr/bin/python3",
      "args": ["/Users/you/unslop-website/server.py"]
    }
  }
}
```

### 3. Ask for a review

```text
Use Unslop Website to review my page. Read its HTML and CSS files and pass
their contents to review_page. Explain the findings in plain language.
Do not change anything until I choose which fixes to make.
```

Your AI app reads the files and passes their contents to the server. The server itself does not open files, visit websites or edit anything.

## Try it without an AI app

Download the [examples](examples/) folder as well, or use your own HTML file:

```sh
python3 server.py --review examples/generic.html
python3 server.py --review examples/revised.html --css examples/kiln.css
```

If your AI app cannot connect to MCP servers, [PASTE.md](PASTE.md) has a separate copy-paste review prompt. That prompt is not an MCP server.

## Keep choices that are yours

Some brands really do use purple, centered text or rounded cards. Tell your AI which findings to keep. It can pass those check IDs in `ignore`. You can also pass a short description of your business in `brand`; the server returns that description as context for your AI, but it does not change the checks.

## Be honest about what it is

- **It reads source code, not the finished picture.** It does not render pages, run JavaScript or download linked stylesheets. Include separate CSS yourself.
- **It is not an AI detector.** People and AI can both make these choices. It only finds patterns.
- **It suggests; it does not redesign.** Your AI or you make the changes. The server does not enforce approval, so check what your AI app is allowed to do.
- **React and other component code get a partial review.** Simple JSX classes and inline styles are read on a best-effort basis. Rendered HTML works better.
- **Contrast checks are limited.** It checks only some colors declared together, using the 4.5:1 normal-text threshold from [WCAG 2.2](https://www.w3.org/TR/WCAG22/#contrast-minimum). It is not a full accessibility audit.
- **Privacy.** The server makes no network requests and saves nothing. The AI app you use may still send the page content to its own model provider. Remove secrets and private information first.
- **Tested on made-up pages.** See [TEST.md](TEST.md).

## Where the idea comes from

[@sui_shogi](https://x.com/sui_shogi/status/2137095792955666854) asked on X on Dec 27, 2026 (America/Phoenix), in reply to @SriNath693's "Day 32/50: unslopping every vibecoded section": "is there an MCP that we can adopt to unslop AI generated websites?"

We built this in response to that question. @sui_shogi and @SriNath693 have not reviewed or endorsed this package.

## Test note

On Dec 27, 2026, 14 of 14 automated test groups passed through the MCP stdio connection. The official JavaScript and Python MCP clients also connected and reviewed a made-up page. The pages were written for this test. Not tested inside Claude Desktop, Cursor or Claude Code, on Windows, or on a real website. See [TEST.md](TEST.md).

## License

MIT. See [LICENSE](LICENSE).
