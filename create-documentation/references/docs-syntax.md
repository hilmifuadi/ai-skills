# Docs syntax (html-kit)

`htmlkit.py docs docs.md -o documentation.html` builds a documentation site in one HTML file: sidebar, one page at a time (hash routing, every section has a link), search (Ctrl K or /), light/dark theme, copy buttons on code, previous/next links, print of all pages, mobile menu.
See `examples/sample-docs.md`.

## Front matter

```yaml
---
title: App name *Manual*
subtitle: One line on what these manuals cover
kicker: Documentation
version: 2.3.0
updated: 2026-12-11
author: Optional
lang: en              # en | id
accent: "#3B6FE0"
theme: auto           # auto (follows the system) | paper | night
presentation: presentation.html   # optional link card to the slide deck (relative path)
---
```

## Structure

| Markdown | Result |
|---|---|
| Text before the first heading | Intro on the home page. |
| `# Group {icon=📘 color=#0E9C88}` | A group (for example "User manual", "Maintainer manual"). Text under it, before the first `##`, is the group's description on the home page. |
| `## Page title {id=custom-id lede="One line under the title"}` | A page. Its address is `#page-id`. |
| `###` / `####` | Sections inside a page: listed in the sidebar and the "On this page" rail, searchable, linkable as `#page-id--section`. |

Groups are optional. Without `#` groups the sidebar lists the pages only.

Body blocks and inline syntax are the same as decks (see deck-syntax.md): callouts, columns, cards, kpis, flow, timeline, details, datatable, images, tables, code.

## Recommended outline for an app

```markdown
# User manual
## Getting started        (requirements, opening the app, signing in)
## <one page per main task or screen>
## FAQ / troubleshooting for users

# Maintainer manual
## Architecture           (:::flow diagram + table of parts)
## Setup for development
## Configuration          (table: key, default, meaning; secrets redacted)
## Build and deploy
## Operations             (logs, backups, monitoring, scheduled jobs)
## Troubleshooting
## Code map               (folders and what lives where)
```

A CLI or script gets the same two groups, with pages for commands and options instead of screens.
