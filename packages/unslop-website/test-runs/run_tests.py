#!/usr/bin/env python3
"""Run with: python3 test-runs/run_tests.py
Starts the real server as a subprocess and talks MCP to it over stdio.
"""
import json
import platform
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SERVER = ROOT / "server.py"


def read(name):
    return (ROOT / "examples" / name).read_text(encoding="utf-8")


class Client:
    def __init__(self, version="2025-11-25", init=True):
        self.p = subprocess.Popen([sys.executable, str(SERVER)], stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.n = 0
        self.init = None
        if init:
            self.init = self.request("initialize", {"protocolVersion": version, "capabilities": {},
                                     "clientInfo": {"name": "unslop-test", "version": "1"}})
            self.send({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def send(self, obj):
        self.p.stdin.write((json.dumps(obj) + "\n").encode())
        self.p.stdin.flush()

    def raw(self, data):
        self.p.stdin.write(data + b"\n")
        self.p.stdin.flush()
        return json.loads(self.p.stdout.readline().decode())

    def request(self, method, params=None):
        self.n += 1
        msg = {"jsonrpc": "2.0", "id": self.n, "method": method}
        if params is not None:
            msg["params"] = params
        self.send(msg)
        line = self.p.stdout.readline()
        if not line:
            raise AssertionError("Server closed without a response")
        out = json.loads(line.decode())
        assert out["jsonrpc"] == "2.0" and out["id"] == self.n, out
        return out

    def call(self, name, args=None, meta=None):
        params = {"name": name, "arguments": args or {}}
        if meta is not None:
            params["_meta"] = meta
        return self.request("tools/call", params)

    def data(self, name, args=None, meta=None):
        out = self.call(name, args, meta)
        assert "result" in out, out
        assert not out["result"].get("isError"), out
        return json.loads(out["result"]["content"][0]["text"])

    def close(self):
        self.p.stdin.close()
        try:
            self.p.wait(timeout=5)
        except subprocess.TimeoutExpired:
            self.p.kill()
            self.p.wait()
        rest = self.p.stdout.read()
        err = self.p.stderr.read()
        self.p.stdout.close()
        self.p.stderr.close()
        return self.p.returncode, rest, err


RECORD = {}


class Tests(unittest.TestCase):
    def setUp(self):
        self.clients = []
        self.c = self.client()

    def client(self, **kw):
        c = Client(**kw)
        self.clients.append(c)
        return c

    def tearDown(self):
        for c in self.clients:
            code, rest, err = c.close()
            self.assertEqual(code, 0)
            self.assertEqual(rest, b"")
            self.assertEqual(err, b"")

    def ids(self, data):
        return {f["id"] for f in data["findings"]}

    def test_01_handshake_and_tools(self):
        self.assertEqual(self.c.init["result"]["protocolVersion"], "2025-11-25")
        tools = self.c.request("tools/list")["result"]["tools"]
        self.assertEqual([t["name"] for t in tools], ["review_page", "compare_pages", "list_checks"])
        self.assertTrue(all(t["annotations"]["readOnlyHint"] for t in tools))
        self.assertEqual(self.c.request("ping")["result"], {})

    def test_02_version_negotiation(self):
        for v in ["2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25"]:
            c = self.client(version=v)
            self.assertEqual(c.init["result"]["protocolVersion"], v)
            out = c.call("list_checks")["result"]
            if v in ["2024-11-05", "2025-03-26"]:
                self.assertNotIn("structuredContent", out)
            else:
                self.assertIn("structuredContent", out)
        c = self.client(version="1900-01-01")
        self.assertEqual(c.init["result"]["protocolVersion"], "2025-11-25")

    def test_03_modern_protocol(self):
        c = self.client(init=False)
        meta = {"io.modelcontextprotocol/protocolVersion": "2026-07-28",
                "io.modelcontextprotocol/clientCapabilities": {}}
        d = c.request("server/discover", {"_meta": meta})["result"]
        self.assertIn("2026-07-28", d["supportedVersions"])
        self.assertEqual(d["resultType"], "complete")
        tools = c.request("tools/list", {"_meta": meta})["result"]
        self.assertEqual(len(tools["tools"]), 3)
        data = c.data("review_page", {"html": read("generic.html")}, meta=meta)
        self.assertIn("generic_copy", self.ids(data))
        bad = dict(meta, **{"io.modelcontextprotocol/protocolVersion": "1900-01-01"})
        self.assertEqual(c.request("tools/list", {"_meta": bad})["error"]["code"], -32022)
        missing = {"io.modelcontextprotocol/protocolVersion": "2026-07-28"}
        self.assertEqual(c.request("tools/list", {"_meta": missing})["error"]["code"], -32602)

    def test_04_generic_page(self):
        d = self.c.data("review_page", {"html": read("generic.html")})
        checks = self.c.data("list_checks")["checks"]
        self.assertEqual(self.ids(d), {c["id"] for c in checks})
        for f in d["findings"]:
            self.assertTrue(f["fix"])
            self.assertTrue(f["evidence"])
            for e in f["evidence"]:
                self.assertGreaterEqual(e["line"], 1)
        headline = next(f for f in d["findings"] if f["id"] == "generic_copy")
        self.assertEqual(headline["evidence"][0]["line"], 20)
        RECORD["generic"] = d

    def test_05_revised_page(self):
        d = self.c.data("review_page", {"html": read("revised.html"), "css": read("kiln.css")})
        self.assertEqual(d["findings"], [])
        self.assertIn("no findings does not mean", d["limits"])
        RECORD["revised"] = d

    def test_06_separate_css(self):
        without = self.c.data("review_page", {"html": read("separate.html")})
        with_css = self.c.data("review_page", {"html": read("separate.html"), "css": read("northwind.css")})
        self.assertEqual(without["findings"], [])
        self.assertTrue(without["notes"])
        self.assertEqual(self.ids(with_css), {"repeated_cards", "centered_layout", "generic_fonts"})
        only = self.c.data("review_page", {"css": ".x { backdrop-filter: blur(8px); }"})
        self.assertEqual(self.ids(only), {"glass_effect"})
        self.assertEqual(only["findings"][0]["evidence"][0]["source"], "css")
        RECORD["separate_without_css"] = without
        RECORD["separate_with_css"] = with_css

    def test_07_jsx(self):
        d = self.c.data("review_page", {"html": read("hero.jsx")})
        self.assertEqual(self.ids(d), {"generic_copy", "vague_actions", "purple_gradient", "glass_effect", "generic_fonts"})
        lines = {f["id"]: f["evidence"][0]["line"] for f in d["findings"]}
        self.assertEqual(lines["purple_gradient"], 3)
        self.assertEqual(lines["generic_copy"], 4)
        RECORD["jsx"] = d

    def test_08_compare(self):
        d = self.c.data("compare_pages", {
            "before": {"html": read("generic.html")},
            "after": {"html": read("revised.html"), "css": read("kiln.css")}})
        self.assertEqual(len(d["no_longer_detected"]), 19)
        self.assertEqual(d["still_detected"], [])
        self.assertEqual(d["newly_detected"], [])
        reverse = self.c.data("compare_pages", {
            "before": {"html": "<p>Unlock your day</p>"},
            "after": {"html": "<p>Unlock your week</p><a href='#'>Menu</a>"}})
        self.assertEqual([x["id"] for x in reverse["still_detected"]], ["generic_copy"])
        self.assertEqual(reverse["newly_detected"], ["dead_links"])
        RECORD["comparison"] = {k: v for k, v in d.items() if k != "after_review"}

    def test_09_ignore_and_brand(self):
        d = self.c.data("review_page", {"html": read("generic.html"), "ignore": ["purple_gradient"],
                                       "brand": "A pottery studio with warm brown colors."})
        self.assertNotIn("purple_gradient", self.ids(d))
        self.assertEqual(d["ignored_checks"], ["purple_gradient"])
        self.assertEqual(d["brand_context"], "A pottery studio with warm brown colors.")

    def test_10_nonvisible_content(self):
        html = """<!-- Lorem ipsum -->
<script>const x = "Unlock seamless lorem ipsum";</script>
<style>/* .x { backdrop-filter: blur(4px); } */</style>
<template><p>Unlock everything</p></template>
<p>We repair bicycles on Saturdays.</p><img src="a.jpg" alt="">"""
        d = self.c.data("review_page", {"html": html})
        self.assertEqual(d["findings"], [])

    def test_11_invalid_inputs(self):
        bad = [{}, {"html": 3}, {"html": " "}, {"html": "<p>x</p>", "ignore": ["unknown"]},
               {"html": "<p>x</p>", "path": "/etc/passwd"}, {"html": "x" * 1_000_001},
               {"html": "<p>x</p>", "brand": 4}]
        for args in bad:
            out = self.c.call("review_page", args)
            self.assertTrue(out["result"]["isError"], args.keys())
        self.assertTrue(self.c.call("compare_pages", {"before": {"html": "<p>x</p>"}})["result"]["isError"])
        self.assertEqual(self.c.call("missing")["error"]["code"], -32602)
        self.assertEqual(self.c.request("ping")["result"], {})

    def test_12_protocol_errors(self):
        self.assertEqual(self.c.raw(b"not json")["error"]["code"], -32700)
        self.assertEqual(self.c.raw(b"[]")["error"]["code"], -32600)
        self.assertEqual(self.c.raw(b'{"jsonrpc":"2.0","id":null,"method":"ping"}')["error"]["code"], -32600)
        self.assertEqual(self.c.request("unknown/method")["error"]["code"], -32601)
        self.assertEqual(self.c.request("tools/list", {"cursor": "bad"})["error"]["code"], -32602)
        c = self.client(init=False)
        self.assertEqual(c.request("tools/list")["error"]["code"], -32600)
        self.assertEqual(self.c.request("ping")["result"], {})

    def test_13_known_blind_spots(self):
        # Deliberately record cases this rule-based tool does not judge well.
        intentional = self.c.data("review_page", {
            "css": ".brand { background: linear-gradient(90deg, purple, blue); }"})
        self.assertIn("purple_gradient", self.ids(intentional))
        weak = self.c.data("review_page", {
            "html": "<section><h2>Welcome to our world</h2><p>We do things differently for you.</p></section>",
            "css": ".parent { background: #fff; } .child { color: #eee; }"})
        self.assertEqual(weak["findings"], [])
        js = self.c.data("review_page", {
            "html": '<div id="root"></div><script>document.getElementById("root").innerHTML="Unlock seamless work";</script>'})
        self.assertEqual(js["findings"], [])
        RECORD["known_blind_spots"] = {
            "intentional_purple_brand": sorted(self.ids(intentional)),
            "vague_copy_without_listed_phrases_and_inherited_low_contrast": sorted(self.ids(weak)),
            "javascript_generated_content": sorted(self.ids(js)),
        }

    def test_14_command_line(self):
        out = subprocess.run([sys.executable, str(SERVER), "--review", str(ROOT / "examples/generic.html")],
                             capture_output=True, text=True, timeout=10)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(json.loads(out.stdout)["finding_count"], 19)
        missing = subprocess.run([sys.executable, str(SERVER), "--review", str(ROOT / "examples/missing.html")],
                                 capture_output=True, text=True, timeout=10)
        self.assertEqual(missing.returncode, 1)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(Tests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if "--save" in sys.argv:
        record = {
            "date": "2026-12-27",
            "python": platform.python_version(),
            "tests_run": result.testsRun,
            "failures": len(result.failures),
            "errors": len(result.errors),
            "successful": result.wasSuccessful(),
            "reports": RECORD,
        }
        (ROOT / "test-runs" / "2026-12-27-stdio.json").write_text(
            json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sys.exit(0 if result.wasSuccessful() else 1)
