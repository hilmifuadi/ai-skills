# Reading a project

Use this when a skill runs inside a code repository (Claude Code). In claude.ai chat there is no repository: ask the person for material instead (see each skill's "Chat mode").

## Detect a project

A folder is a project if it has any of: `.git`, `package.json`, `pyproject.toml`, `requirements.txt`, `setup.py`, `*.csproj`/`*.sln`, `go.mod`, `Cargo.toml`, `pom.xml`/`build.gradle`, `composer.json`, `Gemfile`, `Makefile`, a `src/` folder, or shell/PowerShell scripts that are clearly a tool.

## What to read, in order

1. `README*`, `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING*`, `CHANGELOG*`, `docs/` (existing docs are input, not truth).
2. The manifest(s) above: name, version, scripts/commands, dependencies (tells you the stack).
3. Entry points: `main`/`Program.cs`/`app.py`/`index.ts`/`cmd/`, the router or page list (web), the argument parser (CLI), the menu/window definitions (desktop).
4. Every feature area: one pass per route/page/command/window. Note what it does, inputs, outputs, permissions, and the URL path (for `demo="/path"`).
5. Configuration: env files (`.env.example`, `appsettings*.json`, `config/*`), with keys and defaults. Never copy secret values.
6. Data: database schema/migrations/models, scheduled jobs, queues, external integrations.
7. Operations: Dockerfile, compose, CI workflows, deploy scripts, service files, logging, backups.
8. Tests: they show intended behavior and edge cases.
9. Screenshots or images already in the repo (`docs/`, `assets/`, `screenshots/`) that can be reused.

Use `git log --oneline -30` to see what changed recently and what the team calls things.

For a big repo, read broadly first (tree, manifests, routes), then go deep per feature. Prefer reading over guessing; when something cannot be determined from the code, say so in the output or ask.

## Secrets and private data

Never put these in a deck or docs, even if they are in the repo: passwords, tokens, API keys, private keys, connection strings with credentials, cookie secrets, internal IP addresses and internal hostnames, real customer or employee data. Write `(secret)` or a placeholder like `https://your-server` instead. Before finishing, search the generated Markdown for patterns such as `password`, `secret`, `token`, `key=`, `BEGIN `, `://*:*@`, and private IP ranges (`10.`, `172.16-31.`, `192.168.`), and fix anything found. If the person explicitly wants a real internal address in an internal-only doc, ask first.

`demo_url`: use `http://localhost:<port>` from the project's dev config, or a URL the person gives. Do not guess production URLs.

## Output locations

| Skill | Inside a project | Outside a project / chat |
|---|---|---|
| create-documentation | `docs/html/documentation.html` (source `docs/html/src/documentation.md`) | `./documentation.html` |
| create-demo | `docs/html/demo.html` (source `docs/html/src/demo.md`) | `./demo.html` |
| create-demo-from-docs | `docs/html/presentation.html` (source `docs/html/src/presentation.md`) | `./presentation.html` |
| create-html-presentation | `./<slug>.html` next to its `.md` (or `docs/html/` if the deck is about the project) | `./<slug>.html` |

If the project already has a docs folder convention (for example `wwwroot/docs`, `public/docs`, `site/`), follow it and say so. Keep the `.md` source next to the output so the person can edit and rebuild. Always tell the person the absolute paths of the files you wrote.

Images: copy screenshots you reference into `docs/html/src/img/` (or reference them in place with a relative path); the builder embeds them.
