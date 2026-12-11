---
name: create-demo-from-docs
description: Create a complete technical presentation of the app in the current folder from its documentation, as ONE self-contained HTML file: covers every feature, screen, command, setting and operation (often 60-120 slides), with live demo mode (D), round camera frame, pen, notes and timer, and scrolling slides. First checks whether documentation exists; if not, writes it with the create-documentation workflow (user and maintainer manual in one HTML), then builds the deck from it and links the two. Then offers to integrate it into the app. Use when /create-demo-from-docs or @create-demo-from-docs is invoked, or when asked for a technical, training, onboarding, handover or full walkthrough presentation of this app, or "presentasi dari dokumentasi", "presentasi teknis lengkap", "slide training aplikasi", "deck from the docs", "cover everything". For a short benefit-focused pitch use create-demo.
---

# Create Demo from Docs

Build a thorough technical presentation of the app in this folder, based on its documentation, so that a team can be trained or handed the app with it. It covers everything the documentation covers, one topic per slide, with a live demo button wherever there is a screen to show. If the documentation does not exist yet, write it first. One HTML file, works offline.

## Engine

This skill carries its own builder in `engine/` next to this file (Python 3.8+, standard library only). In Claude Code the path is `${CLAUDE_SKILL_DIR}/engine/htmlkit.py`. If that variable is not expanded in your environment, locate the file:

```bash
KIT="${CLAUDE_SKILL_DIR}/engine/htmlkit.py"
[ -f "$KIT" ] || KIT="$(find / -path '*/create-demo-from-docs/engine/htmlkit.py' 2>/dev/null | head -1)"
python3 "$KIT" --help
```

On Windows use `python` (or `py`) instead of `python3`, and PowerShell `Get-ChildItem -Recurse` if `find` is missing.

Commands:

| Command | What it does |
|---|---|
| `python3 "$KIT" deck SRC.md -o OUT.html` | Build a presentation |
| `python3 "$KIT" docs SRC.md -o OUT.html` | Build a documentation site |
| `python3 "$KIT" serve OUT.html` | Serve on http://127.0.0.1 so the camera works (Claude Code on the person's own machine only) |
| `python3 "$KIT" new deck\|docs PATH.md` | Write a starter file |

Read before writing: `references/deck-syntax.md` (syntax), `references/writing-style.md` (tone and rules), `references/docs-syntax.md` (for writing the docs if needed), `references/repo-reading.md` (reading the project, secrets, output paths), `references/integrate.md`. `examples/` has a complete sample.

The build prints warnings: dense slides, missing images, em dashes, hype words, and anything that looks like a secret or internal address. Fix every warning that applies and rebuild until the report is clean, or until the only warnings left are ones you can explain to the person (for example a reference slide that is meant to scroll).

## Step 1: make sure documentation exists

Look for documentation made by `/create-documentation`: `docs/html/src/documentation.md` with `docs/html/documentation.html` (or the same names in the project's own docs folder; an HTML file with `<meta name="generator" content="html-kit">` also counts).

- **Found:** read `documentation.md`. Check whether it is current: compare its `updated` date with `git log --since=<updated> --oneline`. If the code changed in ways the docs do not cover, tell the person in one line and update the docs first (same rules as below), then continue.
- **Not found:** write the documentation first. If the `create-documentation` skill is installed next to this one (`${CLAUDE_SKILL_DIR}/../create-documentation/SKILL.md`), follow its workflow. Otherwise follow this condensed version: read the project as `references/repo-reading.md` says; write `docs/html/src/documentation.md` per `references/docs-syntax.md` with a `# User manual` group (getting started, one page per task or screen, FAQ) and a `# Maintainer manual` group (architecture, setup, configuration, build and deploy, operations, troubleshooting, code map); build it with `python3 "$KIT" docs docs/html/src/documentation.md -o docs/html/documentation.html`; fix warnings. Tell the person the docs were created as part of this run.
- Other documentation (README, a `docs/` folder of Markdown, a wiki export) is input for writing the html-kit documentation, not a replacement for it.

## Step 2: plan the deck from the docs

The docs are the outline. Use the "Technical deck" rules in `references/writing-style.md`.

- One `# Part` per docs group or major area, `@section` per docs page, one or more slides per docs section. Do not drop features: every page and section of the docs should appear somewhere in the deck. A deck of 60 to 120 slides is normal for an app.
- Typical parts: Overview (purpose, users, architecture), one part per feature area from the user manual, Operations (config, deploy, monitoring, backup, jobs), Troubleshooting, Reference (keys, commands, config tables as `:::datatable`).
- Every slide about a screen gets `demo="/path"`. Set `demo_url` to the local dev URL or the URL the person gives.
- Reuse the docs' screenshots, tables and diagrams. Procedures as numbered lists, warnings as `:::warn`, architecture and data flow as `:::flow`.
- Speaker notes on every slide: what to explain, what to click in the demo, common questions.
- Long reference slides may scroll; prefer splitting where a slide has more than about 8 bullets.

Before verifying the deck against the docs, make a checklist of docs pages and sections; tick each one as the deck covers it.

## Step 3: write, build, check

1. Write `docs/html/src/presentation.md` and build `python3 "$KIT" deck docs/html/src/presentation.md -o docs/html/presentation.html`.
2. Link the two: add `presentation: presentation.html` to the docs front matter and rebuild the docs, so the docs home page has an "Open the presentation" card.
3. Check: the checklist from step 2 is complete; demo paths exist; no secrets or internal addresses; no sales tone; warnings fixed; every slide has notes.

## Offer integration

Ask once whether to add the presentation (and the docs, if they are not integrated yet) to the app: a Presentation page and menu item for web apps (served by the app itself, so D shows the live app inside the slides), or a command or Help menu item that opens the HTML for CLIs and desktop apps. If the person agrees, follow `references/integrate.md` (branch, smallest change, packaging, build, pull request, no merge).

## Chat mode (claude.ai and other surfaces without a repository)

When there is no project folder (claude.ai chat, or Claude Code started outside a project):

- Ask for the material in one message: files to upload (README, notes, docs, screenshots), links or pasted text, plus the audience and language if they are unclear. Do not invent an app's features.
- This skill needs code execution to run the builder. If you cannot run Python, say so in one line and offer the Markdown source instead, which the person can build later with `python3 htmlkit.py deck SRC.md`.
- Write the Markdown and the HTML into the outputs folder your environment provides (on claude.ai: `/mnt/user-data/outputs/`) so the person can download the HTML. Mention that the file works offline and can be shared as one file.
- Skip the integration question: there is no codebase to change.

In chat: ask the person to upload their documentation (any format; an HTML file made by create-documentation is ideal). If they have none, build the documentation first from the material they give (README, feature list, screens, config and deployment notes), exactly as the create-documentation skill does in chat, then build the deck from it. Deliver both files.

## Finish

Report in a few lines, in the person's language:

- The absolute path of the HTML (and of the `.md` source, which they can edit and rebuild with the command you used).
- What is inside (for example "84 slides in 7 parts" or "2 manuals, 14 pages"), and anything you could not verify.
- How to present: open the file in Chrome or Edge, press F for full screen, N for notes, C for the camera, P for the pen, D for demo mode, ? for all keys. The camera works when the file is opened directly, on localhost (`python3 "$KIT" serve file.html`), or over HTTPS.
