# Optional interoperability test with the official Python MCP SDK, mcp 2.4.1.
import asyncio
import json
import sys
from importlib.metadata import version
from pathlib import Path

from mcp import Client, StdioServerParameters

ROOT = Path(__file__).resolve().parents[1]


async def run(mode):
    params = StdioServerParameters(command=sys.executable, args=[str(ROOT / "server.py")])
    async with Client(params, mode=mode) as client:
        tools = await client.list_tools()
        html = (ROOT / "examples/generic.html").read_text(encoding="utf-8")
        result = await client.call_tool("review_page", {"html": html})
        data = json.loads(result.content[0].text)
        assert data["finding_count"] == 19, data
        return {
            "mode": mode,
            "protocol_version": str(getattr(client, "protocol_version", "not exposed")),
            "tools": [t.name for t in tools.tools],
            "generic_finding_count": data["finding_count"],
        }


async def main():
    out = {"client": "mcp (Python) " + version("mcp"), "runs": []}
    for mode in ["auto", "2026-07-28", "legacy"]:
        out["runs"].append(await run(mode))
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
