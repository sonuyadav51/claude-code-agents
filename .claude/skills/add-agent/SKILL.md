---
name: add-agent
description: Add a new Claude Code subagent to this repo, or rework an existing one, then rebuild the marketplace and test it in a real session. Use when asked to add, create, write or improve a subagent or agent in claude-code-agents.
---

# Add a subagent

1. **Pin down the job.** What work should the main session hand off, when, and what should come back? A good subagent has one job and returns a short, structured result. If an existing agent covers most of it, improve that one.
2. **Pick the group**: review, research, planning, shopify or writing. A new group needs an entry in `GROUPS` in `scripts/build-marketplace.py`.
3. **Write `agents/<group>/<name>.md`** with frontmatter:
   - `name`: the file name.
   - `description`: starts "Use when" or "Use proactively when", then the situations that should trigger it in words the user or Claude would use. Quote it if it contains ": ".
   - `tools`: only what the job needs. Read-only agents get Read, Grep, Glob (and Bash only for read commands).
   - `model`: sonnet by default; haiku for simple lookups; inherit when it must match the caller.
4. **Write the brief**: role in one line, what it never does, the steps, what to do when unsure, and the exact output format (sections or a table). Tell it to report what it could not check and never invent file names or results.
5. **Rebuild and check**: `python3 scripts/build-marketplace.py`, then `python3 scripts/validate.py` must pass.
6. **Test for real**: in a scratch project, install with `/plugin marketplace add <path to this repo>` and `/plugin install <group>-agents@sonuyadav-agents`, then ask for the job without naming the agent. Check it was picked and the output follows the format.
7. **Review**: run the `agent-reviewer` agent on the file and fix what it finds.
8. **Update `README.md`** with the agent, its group and a one-line description.
