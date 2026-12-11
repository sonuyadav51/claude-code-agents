#!/usr/bin/env python3
"""PostToolUse hook: after Claude edits an agent, hook, test, script or doc in this repo, run
scripts/validate.py (agent files, dashes, marketplace, hook tests) and send problems back (exit 2)."""
import json, os, subprocess, sys

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)
path = (data.get("tool_input") or {}).get("file_path", "")
if not path or not path.endswith((".md", ".py", ".json")):
    sys.exit(0)
root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
r = subprocess.run([sys.executable, os.path.join(root, "scripts", "validate.py")], capture_output=True, text=True, timeout=90)
if r.returncode != 0:
    print("validate.py found problems after your edit:\n" + "\n".join(r.stdout.strip().splitlines()[:20]), file=sys.stderr)
    sys.exit(2)
sys.exit(0)
