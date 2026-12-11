---
name: release
description: Cut a new release of claude-code-agents, with version bumps, a tag and release notes. Use when asked to release, tag, publish a version or write release notes for this repo.
---

# Release

1. Run `python3 scripts/validate.py` and `claude plugin validate .`. Stop and fix anything that fails.
2. Read `git log <last-tag>..HEAD --oneline` and the diff to see what changed: new agents, changed agents, new hook rules, fixes.
3. Pick the version: new agents or hooks is a minor bump (0.1.0 to 0.2.0), fixes only is a patch.
4. Set it in `scripts/build-marketplace.py` (each changed plugin and the metadata), then run `python3 scripts/build-marketplace.py`.
5. Write release notes for users: New, Improved, Fixed, each with the agent or hook name and one plain sentence. No commit hashes, no dashes.
6. Show the notes and version to the user and wait for a yes before committing, tagging or publishing.
7. Then: commit, `git tag v<version>`, push with tags, and `gh release create v<version> --notes-file <notes>`.
