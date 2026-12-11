#!/usr/bin/env python3
"""Checks every agent file, the hook scripts and the marketplace. Exits 1 on any problem."""
import pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOLS = {"Read", "Grep", "Glob", "Bash", "Edit", "Write", "MultiEdit", "NotebookEdit", "WebFetch", "WebSearch", "TodoWrite", "Task", "Agent", "Skill"}
MODELS = {"sonnet", "opus", "haiku", "fable", "inherit"}
DASHES = re.compile("[" + "".join(chr(c) for c in (0x2012, 0x2013, 0x2014, 0x2015, 0x2212)) + "]")
problems, count = [], 0

for f in sorted(ROOT.glob("agents/*/*.md")):
    count += 1
    rel = f.relative_to(ROOT)
    text = f.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        problems.append(f"{rel}: missing frontmatter"); continue
    for line in m.group(1).splitlines():
        key, _, val = line.partition(":")
        val = val.strip()
        if ": " in val and not val.startswith(("'", '"')):
            problems.append(f"{rel}: {key} has an unquoted ': ' which breaks YAML; wrap the value in double quotes")
    meta = dict(re.findall(r"^(\w[\w-]*):\s*(.*?)\s*(?:#.*)?$", m.group(1), re.M))
    meta = {k: v.strip('"').strip("'") for k, v in meta.items()}
    if meta.get("name") != f.stem:
        problems.append(f"{rel}: name must be '{f.stem}'")
    if not re.match(r"Use (proactively )?when", meta.get("description", "")):
        problems.append(f"{rel}: description should start with 'Use when' or 'Use proactively when'")
    tools = [t.strip() for t in meta.get("tools", "").split(",") if t.strip()]
    bad = [t for t in tools if t not in TOOLS]
    if not tools or bad:
        problems.append(f"{rel}: tools missing or unknown: {bad or 'none listed'}")
    if meta.get("model", "inherit") not in MODELS:
        problems.append(f"{rel}: model must be one of {sorted(MODELS)}")
    if len(m.group(2).strip().splitlines()) < 15:
        problems.append(f"{rel}: the system prompt looks too short to be a full brief")

for path in ROOT.rglob("*"):
    if path.is_file() and ".git" not in path.parts and path.suffix in {".md", ".json", ".py", ".yml", ".txt"}:
        for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if DASHES.search(line):
                problems.append(f"{path.relative_to(ROOT)}:{i}: em or en dash, use a plain hyphen")

if subprocess.run([sys.executable, str(ROOT / "scripts/build-marketplace.py"), "--check"]).returncode:
    problems.append(".claude-plugin/marketplace.json is out of date")
if subprocess.run([sys.executable, str(ROOT / "tests/test_hooks.py")], capture_output=True).returncode:
    problems.append("hook tests failed: run python3 tests/test_hooks.py")

if problems:
    print("\n".join(problems)); print(f"\n{len(problems)} problem(s)"); sys.exit(1)
print(f"OK: {count} agents valid, hook tests pass, marketplace up to date")
