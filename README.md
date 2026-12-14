# Claude Code agents, hooks and templates

[![Claude Code ready](https://img.shields.io/badge/Claude%20Code-ready-F0B43C?labelColor=1A2233)](#claude-code-ready)

Ready-to-use [Claude Code](https://docs.claude.com/en/docs/claude-code) subagents, safety hooks and CLAUDE.md templates for real projects.

- **12 subagents** that take work off your main session: independent code and security review, test writing, codebase search, docs research, root-cause debugging, planning, migration checks, Shopify API and theme work, docs and changelogs.
- **Safety hooks** that stop the things you never want an AI agent to do: force pushes, `rm -rf /`, editing `.env` or lock files (also through shell redirects), and committing secrets.
- **CLAUDE.md templates** for Laravel, Next.js and Shopify apps, plus a short generic one.

Companion to [claude-code-skills](https://github.com/sonuyadav51/claude-code-skills). Browse both at [sonuyadav.in/skills](https://sonuyadav.in/skills/).

## Install

Inside Claude Code, add the marketplace once, then install what you want:

```
/plugin marketplace add sonuyadav51/claude-code-agents
/plugin install review-agents@sonuyadav-agents
/plugin install safety-hooks@sonuyadav-agents
```

| Plugin | What you get | Context cost |
|---|---|---|
| `review-agents` | code-reviewer, security-reviewer, ai-agent-reviewer, test-writer, video-reviewer | about 325 tokens |
| `research-agents` | codebase-explorer, docs-researcher, root-cause-debugger | about 235 tokens |
| `planning-agents` | implementation-planner, db-migration-checker | about 140 tokens |
| `shopify-agents` | shopify-api-expert, shopify-theme-developer | about 185 tokens |
| `writing-agents` | docs-writer, changelog-writer | about 145 tokens |
| `safety-hooks` | block dangerous commands, protect secret and lock files, scan commits | none (hooks run outside the model) |
| `format-hooks` | format each edited file with your project's formatter | none |

Only each agent's short description sits in context. The full instructions load when the agent runs, in its own context window.

## Using the agents

Ask in plain words and Claude Code delegates when it fits: "get an independent review of my changes", "find every place we call the payments API", "plan this migration before we start". You can also name one: "use the code-reviewer agent".

Agents return a short, structured result to your main session, so a 30-file search comes back as 10 lines instead of filling your context.

### Review (`review-agents`)

| Agent | Use it when | Model |
|---|---|---|
| [`code-reviewer`](agents/review/code-reviewer.md) | Use proactively when a diff, branch or pull request is ready for an independent review before merge. | sonnet |
| [`ai-agent-reviewer`](agents/review/ai-agent-reviewer.md) | Use proactively when code that runs an LLM agent, chatbot, tool-calling loop or AI automation is about to ship, or when the user asks "is my agent safe for production?". | sonnet |
| [`security-reviewer`](agents/review/security-reviewer.md) | Use proactively when a change touches auth, user input, webhooks, file handling, outbound requests, secrets, payments or dependencies. | sonnet |
| [`test-writer`](agents/review/test-writer.md) | Use when a change needs tests written or extended. | sonnet |
| [`video-reviewer`](agents/review/video-reviewer.md) | Use proactively when a video has been rendered, before it is shown or uploaded. Checks every scene, safe areas, timing, length and loudness. | sonnet |

### Research (`research-agents`)

| Agent | Use it when | Model |
|---|---|---|
| [`codebase-explorer`](agents/research/codebase-explorer.md) | Use when a question about the codebase needs a wide search across many files, such as where X is defined, how a request or job flows through Y, or every caller of Z. | haiku |
| [`docs-researcher`](agents/research/docs-researcher.md) | Use when a technical question needs an answer from official documentation or the web, such as API behaviour, limits, config options, version changes or deprecations. | sonnet |
| [`root-cause-debugger`](agents/research/root-cause-debugger.md) | Use when a bug, failing test, error or wrong behaviour needs its real cause found, not just the symptom patched. | sonnet |

### Planning (`planning-agents`)

| Agent | Use it when | Model |
|---|---|---|
| [`db-migration-checker`](agents/planning/db-migration-checker.md) | Use proactively when a branch adds or changes database migrations, or before deploying schema changes. | sonnet |
| [`implementation-planner`](agents/planning/implementation-planner.md) | Use proactively when a change touches several files, a data model, a public API or a deploy step, before any code is written. | inherit |

### Shopify (`shopify-agents`)

| Agent | Use it when | Model |
|---|---|---|
| [`shopify-api-expert`](agents/shopify/shopify-api-expert.md) | Use when a task involves the Shopify Admin GraphQL API, webhooks, app billing, OAuth or session tokens, access scopes or app configuration (shopify.app.toml). | sonnet |
| [`shopify-theme-developer`](agents/shopify/shopify-theme-developer.md) | Use when building or changing a Shopify storefront feature: a theme app extension (app block or app embed) for an app, or Liquid sections, blocks and snippets for a merchant theme. | sonnet |

### Writing (`writing-agents`)

| Agent | Use it when | Model |
|---|---|---|
| [`changelog-writer`](agents/writing/changelog-writer.md) | Use when preparing a release, a CHANGELOG entry or "what's new" notes from a git range (tags, branches or commit hashes). | haiku |
| [`docs-writer`](agents/writing/docs-writer.md) | Use when a README or developer doc is missing, out of date, or after a change to setup, config or public behaviour. | sonnet |

## Safety hooks

| Hook | Blocks |
|---|---|
| `block-dangerous-commands` | `rm -rf` on `/`, `~` or `.`; force pushes; pushing straight to main/master; `git reset --hard`; `git clean -f`; `curl ... \| sh`; disk wipes; `DROP`/`TRUNCATE`; `chmod -R 777 /` |
| `protect-files` | Edits to `.env`, keys and certificates, lock files and `.git/`, through the edit tools and through shell writes (`>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `truncate`) |
| `scan-commit` | `git commit` when staged changes contain AWS, GitHub, Slack, Stripe, OpenAI or Anthropic keys, private keys, `.env` files, or any word listed in `.claude/forbidden-words.txt` |

They fail closed: if a safety hook crashes or cannot read its input, it blocks the call (exit 2) instead of letting it run. Claude Code only blocks on exit 2, so a hook that crashes with any other exit code would quietly allow the command.

Options:
- Allow calls when a safety hook itself fails (not recommended): set `CLAUDE_HOOKS_FAIL_OPEN=1`.
- Solo project that pushes straight to main: set `CLAUDE_ALLOW_PUSH_MAIN=1`.
- Protect more files: `CLAUDE_PROTECT_EXTRA="*.tfvars,config/prod/*"`.
- Keep private names out of a public repo: list them, one per line, in `.claude/forbidden-words.txt`.
- Run one blocked command on purpose: type it yourself with `ALLOW_DANGEROUS=1` in front.

Prefer settings over plugins? Copy `hooks/safety/settings-snippet.json` into `.claude/settings.json` and fix the paths.

## CLAUDE.md templates

Copy one into your repo as `CLAUDE.md` and fill in the blanks: [`generic`](templates/claude-md/generic.md), [`laravel`](templates/claude-md/laravel.md), [`nextjs`](templates/claude-md/nextjs.md), [`shopify-app`](templates/claude-md/shopify-app.md). Keep it short: every line is loaded into every session. There is also an example [`settings.json`](templates/settings.example.json) with safe permissions.

## Tested

- `python3 tests/test_hooks.py` runs every hook against 57 real commands and file paths, plus broken input to check the safety hooks fail closed.
- `python3 scripts/validate.py` checks every agent file, the hook tests and that the marketplace is up to date. CI runs it on every push.
- The hooks and agents were also tried in live Claude Code sessions: a force push and a `.env` write were blocked, and a review request was handed to `code-reviewer`, which found the real bug.

## Claude Code ready

Want to add an agent or a hook rule? Open the repo in Claude Code and ask in plain words: "add a subagent that reviews SQL queries", "block git clean -fdx", "cut a release". Everything Claude needs is in the repo:

- `CLAUDE.md`: the commands, where things live and the rules for agents and hooks.
- Skills: `add-agent`, `add-hook` (tests first) and `release`.
- Agent: `agent-reviewer` checks agent files and hooks against the rules.
- Hooks: this repo runs its own safety hooks on itself, and runs `scripts/validate.py` (agent files, marketplace, hook tests) after every edit.

## Contributing

Pull requests are welcome. After adding or renaming an agent, run `python3 scripts/build-marketplace.py`, then `python3 scripts/validate.py`.

## License

MIT. Made by [Sonu Yadav](https://sonuyadav.in).
