#!/usr/bin/env python3
"""code-tidy helper: read only repo scan, plus a test baseline and verify.

Nothing here edits your code. `scan` reports tidy candidates with a confidence
level. `baseline` and `verify` run the project's own tests before and after so
the agent can prove it changed no behavior.

    python3 scripts/tidy_scan.py scan [PATH] [--json]
    python3 scripts/tidy_scan.py baseline [PATH] [--cmd "pytest -q"]
    python3 scripts/tidy_scan.py verify [PATH]

Standard library only. Python 3.9+.
"""
import argparse
import ast
import collections
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import time

SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "env", "dist", "build", "out", "target",
             "__pycache__", ".next", ".cache", ".tox", ".mypy_cache", ".ruff_cache", "coverage",
             ".idea", ".vscode", "vendor"}
TEXT_EXT = {".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".go", ".rs", ".md", ".json", ".toml",
            ".cfg", ".ini", ".yml", ".yaml", ".txt", ".html", ".css", ".sh"}
JS_EXT = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs"}
JUNK_NAMES = re.compile(r"(\.bak|\.orig|\.rej|\.tmp|\.swp|~)$|(^|[ _-])copy( \(\d+\))?(\.|$)|\(\d+\)\.", re.I)
JUNK_TRACKED = {".DS_Store", "Thumbs.db"}


# ------------------------------------------------------------------ files

def list_files(root):
    """Tracked files if this is a git repo, else a directory walk."""
    try:
        out = subprocess.run(["git", "-C", root, "ls-files", "-z", "-c", "-o", "--exclude-standard"], capture_output=True, timeout=30)
        if out.returncode == 0 and out.stdout:
            files = [f for f in out.stdout.decode("utf-8", "replace").split("\0") if f]
            return [f for f in files if not set(f.split("/")[:-1]) & SKIP_DIRS and os.path.isfile(os.path.join(root, f))], True
    except Exception:
        pass
    files = []
    for d, dirs, names in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for n in names:
            files.append(os.path.relpath(os.path.join(d, n), root))
    return files, False


def read(root, rel):
    try:
        with open(os.path.join(root, rel), encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


# ------------------------------------------------------------------ tooling

def detect_tooling(root, files):
    fs = set(files)
    base = {os.path.basename(f) for f in files}
    pyproject = read(root, "pyproject.toml") if "pyproject.toml" in fs else ""
    pkg = {}
    if "package.json" in fs:
        try:
            pkg = json.loads(read(root, "package.json"))
        except ValueError:
            pkg = {}
    scripts = pkg.get("scripts", {}) if isinstance(pkg, dict) else {}
    deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})} if pkg else {}
    t = {"formatters": [], "linters": [], "tests": [], "languages": []}
    exts = collections.Counter(os.path.splitext(f)[1] for f in files)
    for ext, lang in ((".py", "python"), (".ts", "typescript"), (".tsx", "typescript"), (".js", "javascript"),
                      (".go", "go"), (".rs", "rust")):
        if exts[ext] and lang not in t["languages"]:
            t["languages"].append(lang)
    # python
    if "ruff.toml" in base or ".ruff.toml" in base or "[tool.ruff" in pyproject:
        t["linters"].append("ruff check .")
        t["formatters"].append("ruff format .")
    if "[tool.black" in pyproject:
        t["formatters"].append("black .")
    if "[tool.isort" in pyproject or ".isort.cfg" in base:
        t["formatters"].append("isort .")
    if ".flake8" in base or "flake8" in read(root, "setup.cfg") or "flake8" in read(root, "tox.ini"):
        t["linters"].append("flake8")
    # js
    if any(b.startswith((".eslintrc", "eslint.config")) for b in base) or "eslint" in deps:
        t["linters"].append("npx eslint .")
    if any(b.startswith((".prettierrc", "prettier.config")) for b in base) or "prettier" in deps:
        t["formatters"].append("npx prettier --write .")
    if "biome.json" in base or "biome.jsonc" in base:
        t["formatters"].append("npx biome format --write .")
        t["linters"].append("npx biome lint .")
    for k in ("lint", "format", "fmt"):
        if k in scripts:
            (t["linters"] if k == "lint" else t["formatters"]).append(f"npm run {k}")
    # go, rust
    if "go.mod" in fs:
        t["formatters"].append("gofmt -l .")
        t["linters"].append("go vet ./...")
    if "Cargo.toml" in fs or any(f.endswith("/Cargo.toml") for f in files):
        t["formatters"].append("cargo fmt")
        t["linters"].append("cargo clippy")
    # tests
    test_cmd = None
    if "test" in scripts and "no test specified" not in scripts["test"]:
        test_cmd = "npm test --silent"
    elif "pytest.ini" in base or "[tool.pytest" in pyproject or any(
            re.match(r"(tests?/)?(test_.*|.*_test)\.py$", f) for f in files):
        py_tests = " ".join(read(root, f) for f in files if f.endswith(".py") and re.search(r"(^|/)(tests?/|test_)", f))
        if _has_module("pytest") or "import pytest" in py_tests or "[tool.pytest" in pyproject or "unittest.TestCase" not in py_tests:
            test_cmd = "python3 -m pytest -q"
        elif any(f.startswith("tests/") for f in files):
            test_cmd = "python3 -m unittest discover -s tests"
        else:
            test_cmd = "python3 -m unittest discover"
    elif "go.mod" in fs:
        test_cmd = "go test ./..."
    elif "Cargo.toml" in fs or any(f.endswith("/Cargo.toml") for f in files):
        test_cmd = "cargo test"
    elif "tests.py" in base:
        test_cmd = "python3 tests.py"
    elif "Makefile" in fs and re.search(r"^test:", read(root, "Makefile"), re.M):
        test_cmd = "make test"
    t["tests"] = [test_cmd] if test_cmd else []
    return t


def _has_module(name):
    import importlib.util
    return importlib.util.find_spec(name) is not None


# ------------------------------------------------------------------ python checks

def py_unused_imports(root, rel, src):
    if os.path.basename(rel) == "__init__.py":
        return []
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return []
    lines = src.splitlines()
    exported = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "__all__" for t in n.targets):
            try:
                exported |= set(ast.literal_eval(n.value))
            except Exception:
                pass
    imports = []
    for n in tree.body:  # module level only; function level imports are often deliberate
        if isinstance(n, ast.Import):
            for a in n.names:
                imports.append(((a.asname or a.name).split(".")[0], n.lineno, n.end_lineno))
        elif isinstance(n, ast.ImportFrom) and n.module != "__future__":
            for a in n.names:
                if a.name != "*":
                    imports.append((a.asname or a.name, n.lineno, n.end_lineno))
    import_lines = set()
    for _, a, b in imports:
        import_lines.update(range(a, b + 1))
    rest = "\n".join(l for i, l in enumerate(lines, 1) if i not in import_lines)
    found = []
    for name, ln, _ in imports:
        if name in exported or "noqa" in lines[ln - 1]:
            continue
        if not re.search(r"(?<![\w.])" + re.escape(name) + r"\b", rest) and not re.search(r"\b" + re.escape(name) + r"\b", rest):
            found.append({"file": rel, "line": ln, "name": name})
    return found


def py_defs(rel, src):
    """Top level function and class names, skipping decorated, dunder, test and main."""
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return [], []
    defs, dups = [], []
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            name = n.name
            is_test_class = isinstance(n, ast.ClassDef) and (
                name.startswith("Test") or any(getattr(b, "attr", getattr(b, "id", "")).endswith("TestCase") for b in n.bases))
            if n.decorator_list or name.startswith("__") or name.startswith("test") or name == "main" or is_test_class:
                pass
            else:
                defs.append({"file": rel, "line": n.lineno, "name": name,
                             "kind": "class" if isinstance(n, ast.ClassDef) else "function"})
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and len(n.body) >= 3:
            body = n.body[1:] if (isinstance(n.body[0], ast.Expr) and isinstance(getattr(n.body[0], "value", None), ast.Constant)
                                  and isinstance(n.body[0].value.value, str)) else n.body
            if len(body) >= 3 or sum(len(ast.dump(b)) for b in body) > 400:
                dump = ast.dump(ast.Module(body=body, type_ignores=[]), include_attributes=False)
                argnames = [a.arg for a in n.args.args]
                dups.append({"file": rel, "line": n.lineno, "name": n.name,
                             "hash": hashlib.sha1((str(argnames) + dump).encode()).hexdigest(),
                             "stmts": len(body)})
    return defs, dups


# ------------------------------------------------------------------ js checks

JS_IMPORT = re.compile(r"^\s*import\s+(?:(?P<def>[\w$]+)\s*,?\s*)?(?:\*\s+as\s+(?P<ns>[\w$]+)|\{(?P<named>[^}]*)\})?\s*from\s+['\"][^'\"]+['\"]", re.M)


def js_unused_imports(rel, src):
    found = []
    spans = []
    for m in JS_IMPORT.finditer(src):
        spans.append((m.start(), m.end()))
    rest = src
    for a, b in reversed(spans):
        rest = rest[:a] + " " * (b - a) + rest[b:]
    for m in JS_IMPORT.finditer(src):
        names = []
        if m.group("def"):
            names.append(m.group("def"))
        if m.group("ns"):
            names.append(m.group("ns"))
        if m.group("named"):
            for part in m.group("named").split(","):
                part = part.strip()
                if not part:
                    continue
                part = re.sub(r"^type\s+", "", part)
                names.append(part.split(" as ")[-1].strip())
        line = src.count("\n", 0, m.start()) + 1
        for n in names:
            if n == "React" and (rel.endswith((".jsx", ".tsx")) or re.search(r"</?[A-Za-z]", rest)):
                continue  # JSX uses React implicitly in the classic runtime
            if n and not re.search(r"(?<![\w$])" + re.escape(n) + r"(?![\w$])", rest):
                found.append({"file": rel, "line": line, "name": n})
    return found


def _match_brace(s, i):
    depth = 0
    for j in range(i, len(s)):
        c = s[j]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return j
    return -1


JS_FUNC = re.compile(r"(?:function\s+([\w$]+)\s*\([^)]*\)\s*\{)|(?:(?:const|let)\s+([\w$]+)\s*=\s*(?:async\s*)?\([^)]*\)\s*=>\s*\{)")


def js_dups(rel, src):
    out = []
    for m in JS_FUNC.finditer(src):
        brace = src.index("{", m.end() - 1)
        end = _match_brace(src, brace)
        if end < 0:
            continue
        body = src[brace + 1:end]
        body = re.sub(r"//[^\n]*", "", body)
        norm = re.sub(r"\s+", " ", body).strip()
        if body.count("\n") >= 3 and len(norm) > 60:
            out.append({"file": rel, "line": src.count("\n", 0, m.start()) + 1, "name": m.group(1) or m.group(2),
                        "hash": hashlib.sha1(norm.encode()).hexdigest(), "stmts": body.count("\n")})
    return out


# ------------------------------------------------------------------ layout

def style(name):
    stem = os.path.splitext(name)[0]
    if "-" in stem:
        return "kebab"
    if "_" in stem:
        return "snake"
    if re.search(r"[a-z][A-Z]", stem):
        return "camel"
    if stem[:1].isupper():
        return "pascal"
    return "plain"


def layout_checks(root, files, tracked):
    out = {"root_files": [], "crowded_dirs": [], "mixed_naming": [], "junk_names": [], "tracked_junk": [],
           "big_files": [], "deep_paths": [], "grab_bag_dirs": []}
    root_files = [f for f in files if "/" not in f]
    if len(root_files) > 15:
        out["root_files"] = [f"{len(root_files)} files at the repo root"]
    per_dir = collections.defaultdict(list)
    for f in files:
        per_dir[os.path.dirname(f)].append(os.path.basename(f))
    for d, names in per_dir.items():
        if d and len(names) > 40:
            out["crowded_dirs"].append({"dir": d, "files": len(names)})
        code = [n for n in names if os.path.splitext(n)[1] in (".py", ".js", ".ts", ".tsx", ".jsx", ".go", ".rs")]
        styles = collections.Counter(style(n) for n in code if style(n) != "plain")
        if len(code) >= 4 and len(styles) > 1 and min(styles.values()) >= 2:
            out["mixed_naming"].append({"dir": d or ".", "styles": dict(styles)})
        if os.path.basename(d) in ("utils", "helpers", "misc", "common", "lib", "stuff", "shared") and len(names) > 15:
            out["grab_bag_dirs"].append({"dir": d, "files": len(names)})
    for f in files:
        base = os.path.basename(f)
        if JUNK_NAMES.search(base):
            out["junk_names"].append(f)
        if base in JUNK_TRACKED or "__pycache__/" in f or f.endswith(".pyc"):
            out["tracked_junk"].append(f)
        if f.count("/") > 6:
            out["deep_paths"].append(f)
        if os.path.splitext(f)[1] in (".py", ".js", ".ts", ".tsx", ".jsx", ".go", ".rs"):
            n = read(root, f).count("\n") + 1
            if n > 600:
                out["big_files"].append({"file": f, "lines": n})
    out["big_files"].sort(key=lambda x: -x["lines"])
    return out


# ------------------------------------------------------------------ scan

def scan(root):
    files, tracked = list_files(root)
    tools = detect_tooling(root, files)
    texts = {f: read(root, f) for f in files if os.path.splitext(f)[1] in TEXT_EXT and os.path.getsize(os.path.join(root, f)) < 2_000_000}
    unused, defs, dup_py, dup_js = [], [], [], []
    for f, src in texts.items():
        ext = os.path.splitext(f)[1]
        if ext == ".py":
            unused += py_unused_imports(root, f, src)
            d, dp = py_defs(f, src)
            defs += d
            dup_py += dp
        elif ext in JS_EXT:
            unused += js_unused_imports(f, src)
            dup_js += js_dups(f, src)
    # dead code candidates: defined once, named nowhere else in the repo
    corpus = "\n".join(texts.values())
    dead = []
    for d in defs:
        hits = len(re.findall(r"(?<![\w.])" + re.escape(d["name"]) + r"\b|\." + re.escape(d["name"]) + r"\b", corpus))
        if hits <= 1:
            dead.append({**d, "confidence": "medium" if not d["name"].startswith("_") else "high"})
    groups = collections.defaultdict(list)
    for item in dup_py + dup_js:
        groups[item["hash"]].append(item)
    dups = [[{k: v for k, v in i.items() if k != "hash"} for i in g] for g in groups.values()
            if len({(i["file"], i["line"]) for i in g}) > 1]
    todo = sum(len(re.findall(r"\b(TODO|FIXME|HACK|XXX)\b", t)) for f, t in texts.items() if os.path.splitext(f)[1] in {".py", ".js", ".ts", ".tsx", ".go", ".rs"})
    return {
        "root": os.path.abspath(root),
        "git": tracked,
        "files": len(files),
        "tooling": tools,
        "unused_imports": unused,
        "dead_code_candidates": dead,
        "duplicate_helpers": dups,
        "layout": layout_checks(root, files, tracked),
        "todo_markers": todo,
    }


def render(r):
    L = []
    t = r["tooling"]
    L.append(f"code-tidy scan of {r['root']}")
    L.append(f"{r['files']} files, languages: {', '.join(t['languages']) or 'unknown'}, git: {'yes' if r['git'] else 'no'}")
    L.append("")
    L.append("Project tooling found (run these yourself, they are the project's own rules):")
    L.append(f"  formatters: {', '.join(t['formatters']) or 'none found'}")
    L.append(f"  linters:    {', '.join(t['linters']) or 'none found'}")
    L.append(f"  tests:      {', '.join(t['tests']) or 'none detected (ask the user how tests run)'}")
    L.append("")
    L.append(f"Unused imports ({len(r['unused_imports'])}), high confidence. Check for side-effect imports before removing:")
    for u in r["unused_imports"][:40]:
        L.append(f"  {u['file']}:{u['line']}  {u['name']}")
    L.append(f"\nDead code candidates ({len(r['dead_code_candidates'])}), named nowhere else in the repo. Verify before deleting: public API, plugins, reflection and entry points can hide use:")
    for d in r["dead_code_candidates"][:40]:
        L.append(f"  {d['file']}:{d['line']}  {d['kind']} {d['name']}  ({d['confidence']})")
    L.append(f"\nDuplicate helpers ({len(r['duplicate_helpers'])} groups), identical bodies:")
    for g in r["duplicate_helpers"][:20]:
        L.append("  " + "  ==  ".join(f"{i['file']}:{i['line']} {i['name']}" for i in g))
    lay = r["layout"]
    L.append("\nLayout:")
    shown = False
    for key, label in (("root_files", "crowded root"), ("crowded_dirs", "crowded dirs (over 40 files)"),
                       ("grab_bag_dirs", "grab bag dirs"), ("mixed_naming", "mixed file naming"),
                       ("junk_names", "junk looking names"), ("tracked_junk", "tracked junk files"),
                       ("big_files", "files over 600 lines"), ("deep_paths", "paths deeper than 6")):
        if lay[key]:
            shown = True
            L.append(f"  {label}: {json.dumps(lay[key][:10])}")
    if not shown:
        L.append("  nothing flagged")
    L.append(f"\nTODO/FIXME markers: {r['todo_markers']}")
    return "\n".join(L)


# ------------------------------------------------------------------ baseline / verify

def state_path(root):
    gitdir = os.path.join(root, ".git")
    d = os.path.join(gitdir, "code-tidy") if os.path.isdir(gitdir) else os.path.join(os.path.expanduser("~"), ".cache", "code-tidy", hashlib.sha1(os.path.abspath(root).encode()).hexdigest()[:12])
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, "baseline.json")


def run_tests(root, cmd, timeout):
    t0 = time.time()
    try:
        p = subprocess.run(shlex.split(cmd), cwd=root, capture_output=True, text=True, timeout=timeout)
        out = (p.stdout + "\n" + p.stderr).strip()
        return {"cmd": cmd, "exit": p.returncode, "seconds": round(time.time() - t0, 1), "tail": "\n".join(out.splitlines()[-8:])}
    except subprocess.TimeoutExpired:
        return {"cmd": cmd, "exit": -1, "seconds": timeout, "tail": f"timed out after {timeout}s"}
    except FileNotFoundError as e:
        return {"cmd": cmd, "exit": -2, "seconds": 0, "tail": f"command not found: {e}"}


def cmd_baseline(root, cmd, timeout):
    if not cmd:
        files, _ = list_files(root)
        found = detect_tooling(root, files)["tests"]
        if not found:
            print("No test command detected. Pass one with --cmd, or tell the user there is no safety net.")
            return 2
        cmd = found[0]
    res = run_tests(root, cmd, timeout)
    with open(state_path(root), "w") as f:
        json.dump(res, f, indent=2)
    print(f"baseline: `{res['cmd']}` exit {res['exit']} in {res['seconds']}s")
    print(res["tail"])
    if res["exit"] != 0:
        print("\nTests were already failing or errored before any change. Report that to the user; do not tidy blind.")
    return 0 if res["exit"] == 0 else 1


def cmd_verify(root, timeout):
    p = state_path(root)
    if not os.path.exists(p):
        print("No baseline recorded. Run `baseline` first.")
        return 2
    base = json.load(open(p))
    now = run_tests(root, base["cmd"], timeout)
    print(f"before: exit {base['exit']}   after: exit {now['exit']}   ({now['seconds']}s)")
    print(now["tail"])
    if base["exit"] == 0 and now["exit"] != 0:
        print("\nREGRESSION: tests passed before and fail now. Revert the last commit and investigate.")
        return 1
    if base["exit"] != 0 and now["exit"] == 0:
        print("\nTests went from failing to passing. Say so plainly; do not claim credit for a behavior change you did not intend.")
    elif base["exit"] != 0:
        print("\nTests were failing before and still fail. Compare the output tails above and confirm they are the same failures.")
    else:
        print("\nOK: same result as baseline.")
    return 0 if now["exit"] == base["exit"] or now["exit"] == 0 else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="action", required=True)
    s = sub.add_parser("scan")
    s.add_argument("path", nargs="?", default=".")
    s.add_argument("--json", action="store_true")
    b = sub.add_parser("baseline")
    b.add_argument("path", nargs="?", default=".")
    b.add_argument("--cmd", dest="test_cmd")
    b.add_argument("--timeout", type=int, default=900)
    v = sub.add_parser("verify")
    v.add_argument("path", nargs="?", default=".")
    v.add_argument("--timeout", type=int, default=900)
    a = ap.parse_args(argv)
    root = os.path.abspath(a.path)
    if not os.path.isdir(root):
        print(f"not a directory: {root}", file=sys.stderr)
        return 2
    if a.action == "scan":
        r = scan(root)
        print(json.dumps(r, indent=2) if a.json else render(r))
        return 0
    if a.action == "baseline":
        return cmd_baseline(root, a.test_cmd, a.timeout)
    return cmd_verify(root, a.timeout)


if __name__ == "__main__":
    sys.exit(main())
