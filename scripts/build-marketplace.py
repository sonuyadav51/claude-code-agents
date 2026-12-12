#!/usr/bin/env python3
"""Writes .claude-plugin/marketplace.json from the folders: one plugin per agents/<group>, plus the
hook plugins. Run it after adding or renaming an agent: python3 scripts/build-marketplace.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
GROUPS = {
    "review": "Code reviewer, security reviewer, test writer and video reviewer that check changes and rendered videos independently.",
    "research": "Codebase explorer, docs researcher and root-cause debugger that keep your main session's context clean.",
    "planning": "Implementation planner and database migration checker for big or risky changes.",
    "shopify": "Shopify API expert and Shopify theme developer that follow Shopify's current best practices.",
    "writing": "Docs writer and changelog writer that write from the code, not from guesses.",
}

def cmd(script):
    return {"type": "command", "command": f'python3 "${{CLAUDE_PLUGIN_ROOT}}/{script}"', "timeout": 20}

plugins = []
for group, desc in GROUPS.items():
    files = sorted((ROOT / "agents" / group).glob("*.md"))
    if not files:
        continue
    plugins.append({
        "name": f"{group}-agents",
        "source": f"./agents/{group}",
        "description": desc,
        "version": "0.1.0",
        "category": "agents",
        "agents": [f"./{f.name}" for f in files],
    })
plugins.append({
    "name": "safety-hooks",
    "source": "./hooks/safety",
    "description": "Blocks dangerous commands (force push, rm -rf /, hard reset, curl | sh), protects .env, key and lock files, and scans commits for secrets and forbidden words.",
    "version": "0.1.0",
    "category": "hooks",
    "hooks": {"PreToolUse": [
        {"matcher": "Bash", "hooks": [cmd("block-dangerous-commands.py"), cmd("scan-commit.py"), cmd("protect-files.py")]},
        {"matcher": "Edit|Write|MultiEdit|NotebookEdit", "hooks": [cmd("protect-files.py")]},
    ]},
})
plugins.append({
    "name": "format-hooks",
    "source": "./hooks/quality",
    "description": "Formats each file Claude edits with the formatter your project already has (Prettier, Pint, ruff, gofmt, rustfmt).",
    "version": "0.1.0",
    "category": "hooks",
    "hooks": {"PostToolUse": [{"matcher": "Edit|Write|MultiEdit", "hooks": [cmd("format-on-edit.py") | {"timeout": 40}]}]},
})
market = {
    "name": "sonuyadav-agents",
    "owner": {"name": "Sonu Yadav", "url": "https://sonuyadav.in"},
    "metadata": {"description": "Claude Code subagents, safety hooks and CLAUDE.md templates.", "version": "0.1.0"},
    "plugins": plugins,
}
out = ROOT / ".claude-plugin" / "marketplace.json"
text = json.dumps(market, indent=2) + "\n"
if __name__ == "__main__":
    import sys
    if "--check" in sys.argv:
        sys.exit(0 if out.exists() and out.read_text() == text else (print("marketplace.json is out of date: run python3 scripts/build-marketplace.py") or 1))
    out.write_text(text)
    print(f"wrote {out.relative_to(ROOT)} with {len(plugins)} plugins")
