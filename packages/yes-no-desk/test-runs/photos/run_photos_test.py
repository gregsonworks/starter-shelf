"""Runs the photos paste block through the Anthropic API (claude-sonnet-5-5, max_tokens 32000) with simple test images.
Usage: python3 run_photos_test.py PASTE_VARIANT.md out.json   (needs ANTHROPIC_API_KEY in the environment)"""
import base64, json, os, re, sys, urllib.request

MODEL = "claude-sonnet-5-5"
HERE = os.path.dirname(os.path.abspath(__file__))
paste = re.search(r"````text\n(.*?)\n````", open(sys.argv[1]).read(), re.S).group(1)

def img(name):
    return {"type": "image", "source": {"type": "base64", "media_type": "image/png",
            "data": base64.b64encode(open(os.path.join(HERE, name), "rb").read()).decode()}}

def call(messages):
    body = {"model": MODEL, "max_tokens": 32000, "messages": messages}
    req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=json.dumps(body).encode(),
        headers={"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01", "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(req, timeout=300))
    return "".join(b.get("text", "") for b in d["content"]), {"model": d.get("model"), "stop": d.get("stop_reason"), "usage": d.get("usage")}

CONVOS = {
  "returns": [
    [{"type": "text", "text": paste}],
    [{"type": "text", "text": "returns. I sell shirts. The customer ordered a blue shirt. Photo 1 and photo 2 are two separate return requests. Run the check."}, img("return-1-tag-clean.png"), img("return-2-stain-hole.png")],
  ],
  "turnover": [
    [{"type": "text", "text": paste}],
    [{"type": "text", "text": "turnover. Photo 1 and photo 2 are from two different rooms. Run the check."}, img("turnover-1-bed-made-trash-bag.png"), img("turnover-2-unmade-with-sign.png")],
  ],
}
which = sys.argv[3] if len(sys.argv) > 3 else None
log = {}
for name, turns in CONVOS.items():
    if which and name != which:
        continue
    messages, rows = [], []
    for t in turns:
        messages.append({"role": "user", "content": t})
        reply, meta = call(messages)
        messages.append({"role": "assistant", "content": reply})
        rows.append({"user": [b["text"][:300] if b["type"] == "text" else "[image]" for b in t], "assistant": reply, "meta": meta})
    log[name] = rows
json.dump(log, open(sys.argv[2], "w"), indent=1)
for name, rows in log.items():
    print("=== %s ===" % name)
    for r in rows:
        print("USER:", " ".join(r["user"])[:200]); print("AI (%s):" % r["meta"]); print(r["assistant"]); print("-" * 60)
