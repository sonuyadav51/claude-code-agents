---
name: add-hook
description: Add a new rule to the safety or format hooks in this repo, with tests for what it blocks and what it must allow. Use when asked to block a command, protect a file, catch a secret pattern or add a new hook in claude-code-agents.
---

# Add a hook rule

1. **Write the case down first**: the exact command or edit to block, and two or three look-alikes that must still be allowed (for example, block `git push --force` but allow `git push --force-with-lease`).
2. **Add tests first** in `tests/test_hooks.py`: one block case and the allow cases, in the same style as the existing ones. Run `python3 tests/test_hooks.py` and see the new block case fail.
3. **Change the hook** in `hooks/safety/` or `hooks/quality/`: standard library only, read the JSON from stdin, exit 2 with a plain reason on stderr to block, exit 0 otherwise. Safety hooks fail closed: keep the `_hook_failed` excepthook at the top so any crash or bad input exits 2 and blocks (exit 1 would let the call through). Quality hooks may fail open. New safety hooks get the fail-closed tests too.
4. **Block message**: say what was blocked, why, and what to do instead, in one or two plain sentences.
5. **Run** `python3 tests/test_hooks.py` until everything passes, then `python3 scripts/validate.py`.
6. **A new hook file** (not just a rule) needs a `cmd(...)` entry in `scripts/build-marketplace.py`, then `python3 scripts/build-marketplace.py`, and a line in `hooks/<folder>/settings-snippet.json` and the README.
7. **Try it live**: this repo runs its own safety hooks, so ask Claude Code here to do the blocked thing and confirm it is stopped with your message.
