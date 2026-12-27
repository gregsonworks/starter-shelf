// Optional interoperability test. Requires @modelcontextprotocol/sdk 1.32.3.
// Set NODE_PATH is not used by ES modules; run a copy beside the installed SDK,
// or pass the SDK directory as the first argument.
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { dirname, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const root = process.env.UNSLOP_ROOT || resolve(here, "..");
const sdk = process.argv[2];
const req = createRequire(sdk ? resolve(sdk, "package.json") : import.meta.url);
async function load(name) {
  if (sdk) return import(pathToFileURL(resolve(sdk, "node_modules/@modelcontextprotocol/sdk/dist/esm", name)).href);
  return import(pathToFileURL(req.resolve("@modelcontextprotocol/sdk/" + name)).href);
}
const { Client } = await load("client/index.js");
const { StdioClientTransport } = await load("client/stdio.js");
const transport = new StdioClientTransport({ command: "python3", args: [resolve(root, "server.py")] });
const client = new Client({ name: "official-sdk-test", version: "1.0.0" });
await client.connect(transport);
const server = client.getServerVersion();
const listed = await client.listTools();
const read = name => readFileSync(resolve(root, "examples", name), "utf8");
const generic = await client.callTool({ name: "review_page", arguments: { html: read("generic.html") } });
const comparison = await client.callTool({ name: "compare_pages", arguments: {
  before: { html: read("generic.html") },
  after: { html: read("revised.html"), css: read("kiln.css") }
}});
const checks = await client.callTool({ name: "list_checks", arguments: {} });
const invalid = await client.callTool({ name: "review_page", arguments: {} });
if (generic.structuredContent.finding_count !== 19) throw new Error("Unexpected generic result");
if (comparison.structuredContent.after_review.finding_count !== 0) throw new Error("Unexpected comparison result");
if (!invalid.isError) throw new Error("Invalid input was not rejected");
console.log(JSON.stringify({
  client: "@modelcontextprotocol/sdk",
  server,
  tools: listed.tools.map(t => t.name),
  generic_finding_count: generic.structuredContent.finding_count,
  comparison_after_finding_count: comparison.structuredContent.after_review.finding_count,
  checks: checks.structuredContent.checks.length,
  invalid_input_rejected: invalid.isError
}, null, 2));
await client.close();
