#!/usr/bin/env python3
"""PostToolUse hook for Edit, Write and MultiEdit: formats the changed file with the formatter the
project already has. It never installs anything and never blocks: if no formatter is set up, it
does nothing.

  .js .jsx .ts .tsx .css .scss .json .md .astro .vue .svelte  -> Prettier (local node_modules/.bin/prettier)
  .php   -> Laravel Pint (vendor/bin/pint) or PHP-CS-Fixer (vendor/bin/php-cs-fixer)
  .py    -> ruff format, or black
  .go    -> gofmt
  .rs    -> rustfmt
"""
import json, os, shutil, subprocess, sys

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)
path = (data.get("tool_input") or {}).get("file_path", "")
if not path or not os.path.isfile(path):
    sys.exit(0)

def find_up(start, rel):
    d = os.path.dirname(os.path.abspath(start))
    while True:
        p = os.path.join(d, rel)
        if os.path.exists(p):
            return p
        parent = os.path.dirname(d)
        if parent == d:
            return None
        d = parent

ext = os.path.splitext(path)[1].lower()
cmd = None
if ext in {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".css", ".scss", ".json", ".md", ".astro", ".vue", ".svelte", ".html"}:
    p = find_up(path, "node_modules/.bin/prettier")
    if p:
        cmd = [p, "--write", "--log-level", "warn", path]
elif ext == ".php":
    p = find_up(path, "vendor/bin/pint") or find_up(path, "vendor/bin/php-cs-fixer")
    if p:
        cmd = [p, path] if p.endswith("pint") else [p, "fix", path, "--quiet"]
elif ext == ".py":
    if shutil.which("ruff"):
        cmd = ["ruff", "format", "--quiet", path]
    elif shutil.which("black"):
        cmd = ["black", "--quiet", path]
elif ext == ".go" and shutil.which("gofmt"):
    cmd = ["gofmt", "-w", path]
elif ext == ".rs" and shutil.which("rustfmt"):
    cmd = ["rustfmt", path]

if cmd:
    try:
        subprocess.run(cmd, capture_output=True, timeout=30)
    except Exception:
        pass
sys.exit(0)
