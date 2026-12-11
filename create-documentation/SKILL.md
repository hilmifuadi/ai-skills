---
name: create-documentation
description: Write documentation for the project in the current folder (app, web app, CLI, script, library) as ONE self-contained HTML file: a user manual and a maintainer manual with sidebar, search (Ctrl K), dark theme, copy buttons, print and deep links, built from the actual code. Then offers to integrate it into the app (a docs page and menu item for web apps, a docs command or menu entry that opens the browser for CLIs and scripts, a Help menu item for desktop apps) on a branch with a pull request. Use when /create-documentation or @create-documentation is invoked, or when asked to document a project, write a manual, user guide, maintainer or handover docs, in any language (e.g. "bikin dokumentasi", "buatkan manual user dan maintainer", "dokumentasi html", "document this repo", "write the docs for this app"). In chat without a repo, builds the docs from uploaded material.
---

# Create Documentation

Read the project in the current folder and write two manuals in one HTML file: a **user manual** (how to use it) and a **maintainer manual** (how to run, configure, deploy and fix it). The file has a sidebar, one page at a time with a link for every section, search (Ctrl K or /), light and dark themes, copy buttons on code, previous and next links, and prints every page. It works offline and can be shared as a single file.

## Engine

This skill carries its own builder in `engine/` next to this file (Python 3.8+, standard library only). In Claude Code the path is `${CLAUDE_SKILL_DIR}/engine/htmlkit.py`. If that variable is not expanded in your environment, locate the file:

```bash
KIT="${CLAUDE_SKILL_DIR}/engine/htmlkit.py"
[ -f "$KIT" ] || KIT="$(find / -path '*/create-documentation/engine/htmlkit.py' 2>/dev/null | head -1)"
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

Read before writing: `references/docs-syntax.md` (syntax), `references/writing-style.md` (tone and rules), `references/repo-reading.md` (how to read the project, secrets, output paths), `references/integrate.md` (adding the docs to the app). `examples/` has a complete sample.

The build prints warnings: dense slides, missing images, em dashes, hype words, and anything that looks like a secret or internal address. Fix every warning that applies and rebuild until the report is clean, or until the only warnings left are ones you can explain to the person (for example a reference slide that is meant to scroll).

## Workflow

1. **Find the project.** If the current folder is not a project (see `references/repo-reading.md`), ask which folder to document, or switch to chat mode below.
2. **Read the project thoroughly** as `references/repo-reading.md` describes: README and existing docs, manifests, entry points, every route, page, command or window, configuration, data, jobs, deployment, tests. Make a list of features and their paths before writing. For a large project, read the structure first and then each area in turn; do not skip areas.
3. **Decide audiences and language.** Default language: the language the person writes to you in. The user manual is for the people who use the app; the maintainer manual is for developers and operators. If the project is a library, the "user" is a developer using its API.
4. **Write `docs/html/src/documentation.md`** with `references/docs-syntax.md` and `references/writing-style.md`:
   - Front matter: title (project name and "Documentation" or "Dokumentasi"), subtitle, version from the manifest, `updated` (today), `lang`, `accent` (match the app's brand color if it has one).
   - `# User manual` group: getting started, one page per main task or screen, FAQ.
   - `# Maintainer manual` group: architecture (`:::flow` plus a table), development setup, configuration (key, default, meaning; secret values as `(secret)`), build and deploy, operations (logs, backups, jobs, monitoring), troubleshooting, code map.
   - Real commands in code blocks, real screen and menu names, numbered steps for procedures, `:::warn` for steps that can lose data.
   - Reuse screenshots that already exist in the repo (copy them into `docs/html/src/img/`). Do not fabricate screenshots.
   - If a deck already exists at `docs/html/presentation.html` or `docs/html/demo.html`, set `presentation:` to its relative path so the docs link to it.
5. **Build** `python3 "$KIT" docs docs/html/src/documentation.md -o docs/html/documentation.html`, fix warnings, rebuild.
6. **Check**: every feature from your list appears somewhere; commands match the manifests; no secrets or internal addresses (the build warns, and also read `references/repo-reading.md` "Secrets"); search finds the main terms; both groups are present.

If documentation built by this skill already exists, update it instead of starting over: read the existing `documentation.md`, compare with the code (`git log` since the `updated` date helps), change what is outdated, add what is missing, and bump `updated`.

## Offer integration

After the HTML is ready, ask once whether to add it to the app. Pick the wording for the project type:

- Web app: a Documentation page (for example `/docs`) and a menu item.
- CLI or script: a `docs` command or `--docs` flag, or an "Open documentation" entry in its menu, that opens the HTML in the default browser.
- Desktop app: Help > Documentation, opening the HTML in the default browser.

If the person agrees, follow `references/integrate.md`: new branch, smallest change in the project's own style, make sure packaging ships the file, run the build or tests, commit, push and open a pull request. Do not merge.

## Chat mode (claude.ai and other surfaces without a repository)

When there is no project folder (claude.ai chat, or Claude Code started outside a project):

- Ask for the material in one message: files to upload (README, notes, docs, screenshots), links or pasted text, plus the audience and language if they are unclear. Do not invent an app's features.
- This skill needs code execution to run the builder. If you cannot run Python, say so in one line and offer the Markdown source instead, which the person can build later with `python3 htmlkit.py docs SRC.md`.
- Write the Markdown and the HTML into the outputs folder your environment provides (on claude.ai: `/mnt/user-data/outputs/`) so the person can download the HTML. Mention that the file works offline and can be shared as one file.
- Skip the integration question: there is no codebase to change.

In chat, ask for: the README or existing docs, a description or list of features and screens, configuration and deployment notes for the maintainer manual, and screenshots if they have them. Write the manuals from that material only, and list the gaps you noticed so the person can fill them.

## Finish

Report in a few lines, in the person's language:

- The absolute path of the HTML (and of the `.md` source, which they can edit and rebuild with the command you used).
- What is inside (for example "84 slides in 7 parts" or "2 manuals, 14 pages"), and anything you could not verify.
- How to open it: double-click the HTML, or share the file. Ctrl K searches, the moon button switches theme, the printer button prints every page.

Then suggest the next step once: `/create-demo` for a short demo presentation of the app, or `/create-demo-from-docs` for a complete technical deck built from these docs.
