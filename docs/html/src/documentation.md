---
title: ai-skills *html-kit*
subtitle: Four skills that turn a topic, your notes, or a code repository into presentations and documentation you can share as one HTML file.
kicker: Documentation
version: 1.0.0
updated: 2026-12-11
lang: en
accent: "#0E9C88"
theme: auto
presentation: presentation.html
---

This is the manual for the html-kit skills in the ai-skills repository. The **user manual** shows how to install and use the four skills in Claude Code and on claude.ai. The **maintainer manual** explains the shared engine, the Markdown syntax, and how to change and release the skills. This page itself was built by the engine it documents.

# User manual {icon=📘 color=#0E9C88}

Install the skills, then ask for a presentation or documentation in plain words.

## Install {lede="Two ways in: Claude Code on your computer, or claude.ai in the browser."}

### Claude Code

Copy the skill folders into your personal skills folder.

```bash
git clone https://github.com/hilmifuadi/ai-skills.git
cp -r ai-skills/create-html-presentation ai-skills/create-documentation ai-skills/create-demo ai-skills/create-demo-from-docs ~/.claude/skills/
```

On Windows (PowerShell):

```powershell
git clone https://github.com/hilmifuadi/ai-skills.git
Copy-Item -Recurse ai-skills\create-* $env:USERPROFILE\.claude\skills\
```

Restart Claude Code or start a new session. Type `/create` and the four skills appear in the menu.

:::tip Python
The builder needs Python 3.8 or newer. Nothing else: no packages, no Node, no internet.
:::

### claude.ai

1. Download the zips from the [`dist/`](https://github.com/hilmifuadi/ai-skills/tree/main/dist) folder.
2. Open **Settings**, then **Capabilities**, and make sure **Code execution** is on.
3. Under **Skills**, choose **Upload skill** and pick one zip. Repeat for each skill you want.

Each zip contains its own copy of the engine, so any skill works on its own.

## Which skill to use

| You want | Use | Needs a project folder |
|---|---|:-:|
| Slides about any topic, from notes or files | `/create-html-presentation` | no |
| A user manual and maintainer manual for an app or script | `/create-documentation` | yes (or upload material in chat) |
| A short demo of your app for management, users or a client | `/create-demo` | yes |
| A complete technical walkthrough for training or handover | `/create-demo-from-docs` | yes |

You can also just describe what you want ("make slides about...", "document this repo"). The skills trigger on Indonesian and English phrasing.

## Presentations

### Ask for one

Give the topic, the audience and the purpose. Attach material if you have it.

> Make a 20-slide presentation about password safety for non-technical staff, in English.

The skill writes `<title>.md` and builds `<title>.html` next to it. To change something, ask Claude, or edit the `.md` and run the build command it printed.

### Present

Open the HTML in Chrome or Edge.

:::datatable Filter keys
| Key | Action |
|---|---|
| ← → Space | previous / next slide (Space also scrolls a long slide) |
| O | overview of all slides |
| N | speaker notes, next slide, timer |
| C | round camera frame |
| P | pen; 1 2 3 4 colors, H highlighter, Z undo, X clear |
| D | demo mode (shows the app inside the slides) |
| L | laser pointer |
| F | full screen |
| Ctrl + scroll | slide size |
| Ctrl P | print or save all slides as PDF |
| ? | all keys |
:::

### The camera

Browsers allow the camera only on HTTPS, on localhost, or for a file opened directly from disk. If you open the deck from a plain `http://` address, the camera button shows how to allow that address in Chrome or Edge.

To serve a deck on localhost:

```bash
python3 ~/.claude/skills/create-html-presentation/engine/htmlkit.py serve my-deck.html
```

## Documentation

Run `/create-documentation` inside the project. The skill reads the code (routes, commands, config, deployment, tests) and writes:

- `docs/html/src/documentation.md`, the source you can edit
- `docs/html/documentation.html`, the file you share

The HTML has a sidebar, search (Ctrl K or /), light and dark themes, copy buttons on code, a link for every section, and a print button that prints every page.

Run the skill again later to update the docs: it compares the docs with what changed in the code.

## Demo presentations

### Short demo

`/create-demo` makes 15 to 30 slides about what the app does for people. Each feature slide has a **See it live** button that opens that screen of the app in demo mode.

### Full technical deck

`/create-demo-from-docs` first checks for documentation made by `/create-documentation`. If there is none, it writes it. Then it turns every docs page and section into slides, often 60 to 120, and links the deck and the docs to each other.

### How demo mode shows your app

| Where the deck is opened | What D does |
|---|---|
| From the app's own address (after integration) | The live app appears inside the slides |
| As a file, or from another address | Three choices: a floating camera window over the app, open the app in a new tab, or try to show it inside the slides |

You can change the app address on the demo screen. It is remembered per deck.

## Add it to your app

After building, the project skills ask whether to add the file to the app. If you say yes, Claude works on a new branch and opens a pull request. Nothing is merged without you.

| Project | What gets added |
|---|---|
| Web app | A page such as `/docs` or `/presentation`, and a menu item |
| CLI or script | A `docs` command or `--docs` flag, or a menu entry, that opens the HTML in your browser |
| Desktop app | Help, then Documentation, opening the HTML in your browser |

## FAQ

### Can I send the HTML to someone without Claude?

Yes. Everything is inside the file, including fonts and images. It opens offline in any modern browser.

### Can I edit the slides by hand?

Yes. Edit the `.md` file and rebuild with `python3 <skill>/engine/htmlkit.py deck file.md -o file.html`. The syntax is in the maintainer manual.

### Does it work in chat without a repository?

Yes. Upload your material (README, notes, screenshots) and the skill builds the HTML from it. It skips the integration step because there is no codebase.

### The camera does not turn on

Check that the page is on HTTPS, localhost, or opened as a file, and that the browser has camera permission for it. Another app using the camera also blocks it.

# Maintainer manual {icon=🛠️ color=#E0663B}

How the engine works, the Markdown syntax, and how to change and release the skills.

## Repository layout

```text
html-kit/                  shared source (not a skill on its own)
  engine/                  htmlkit.py, mdlite.py, CSS, JS, strings, fonts
  references/              syntax, writing style, repo reading, integration
  examples/                sample-deck.md, sample-docs.md
create-html-presentation/  SKILL.md + synced copy of html-kit
create-documentation/      SKILL.md + synced copy of html-kit
create-demo/               SKILL.md + synced copy of html-kit
create-demo-from-docs/     SKILL.md + synced copy of html-kit
tools/sync-engine.py       copies html-kit into each skill
tools/build-zips.py        builds dist/*.zip for claude.ai
dist/                      upload-ready zips
docs/html/                 this documentation and the presentation
```

:::warn Edit html-kit, not the copies
Change files in `html-kit/` only, then run `python3 tools/sync-engine.py`. The copies inside each skill are overwritten on every sync.
:::

## Architecture

:::flow
deck.md or docs.md -> mdlite.py: Markdown to HTML -> htmlkit.py: slides, pages, search index -> One HTML file: CSS, JS, fonts, images inside
:::

| File | Role |
|---|---|
| `mdlite.py` | Small Markdown dialect: blocks, inline formatting, `:::` directives, front matter |
| `htmlkit.py` | CLI. Builds decks and docs, embeds assets and fonts, checks style and secrets, serves files |
| `deck.css`, `deck.js`, `deck_chrome.html` | Presentation look and presenter tools |
| `docs.css`, `docs.js` | Documentation layout, routing, search |
| `strings.json` | Interface text in English and Indonesian |
| `fonts/` | Space Grotesk, Inter, JetBrains Mono, Instrument Serif (SIL OFL 1.1) |

## Builder commands

```bash
python3 html-kit/engine/htmlkit.py deck  SRC.md -o OUT.html [--open]
python3 html-kit/engine/htmlkit.py docs  SRC.md -o OUT.html [--open]
python3 html-kit/engine/htmlkit.py serve OUT.html [--port 8765]
python3 html-kit/engine/htmlkit.py new   deck|docs PATH.md
```

Every build prints a short report: what was built, the size, and warnings.

| Warning | Meaning |
|---|---|
| dense slide | Over about 1,100 characters, 12 list items, 14 table rows or 24 code lines. The slide will scroll. |
| image not found | A relative image path does not exist. A placeholder is shown. |
| loads from the internet | A remote image will not show offline. |
| em dash, hype words | Style rules from `writing-style.md`. |
| looks like a secret | Passwords, tokens, keys, URLs with passwords, private IP addresses. |

## Deck syntax

### Front matter

| Key | Meaning |
|---|---|
| `title`, `subtitle`, `kicker` | Cover text. `*italic*` in the title uses the serif font. |
| `author`, `date`, `event` | Cover meta line |
| `lang` | `en` or `id` for all interface text |
| `accent` | Main color; parts get the next palette colors |
| `theme` | `paper` or `night` |
| `demo_url`, `demo_path`, `demo` | Demo mode settings |
| `cover`, `guide`, `toc` | Turn generated slides on or off |

### Structure

- `# Part {color=#hex}` makes a divider slide with clickable section chips.
- `@section Name #hex` starts a section: the chip on each slide and a group in the overview.
- `## Title {demo="/path" src="url" kind=end}` makes a slide.
- The first `>` quote is the lede. A `Notes:` line starts speaker notes.

### Blocks

`:::note`, `:::tip`, `:::warn`, `:::danger`, `:::cols` with `+++`, `:::cards` with `####`, `:::kpis`, `:::flow`, `:::timeline`, `:::details`, `:::datatable`, `:::statement`, plus tables, code, images and task lists. See `html-kit/references/deck-syntax.md` and the sample deck for everything.

## Docs syntax

- `# Group {icon= color=}` groups pages (for example User manual, Maintainer manual).
- `## Page {id= lede=}` is a page with address `#page-id`.
- `###` and `####` are sections: in the sidebar, the "On this page" rail and search, with addresses like `#page-id--section`.
- `presentation:` in the front matter adds a link card to a deck.

## Changing the engine

1. Edit files in `html-kit/engine/`.
2. Rebuild both samples and check the report:

```bash
python3 html-kit/engine/htmlkit.py deck html-kit/examples/sample-deck.md -o /tmp/deck.html
python3 html-kit/engine/htmlkit.py docs html-kit/examples/sample-docs.md -o /tmp/docs.html
```

3. Open both files and try the keys (deck) and search, theme and print (docs).
4. Add new interface text to both `en` and `id` in `strings.json`.
5. Sync and rebuild the zips:

```bash
python3 tools/sync-engine.py
python3 tools/sync-engine.py --check
python3 tools/build-zips.py
```

6. Rebuild this documentation and the presentation in `docs/html/`.

## Release

1. Bump `version` in `docs/html/src/documentation.md`.
2. Run the three commands from the previous page.
3. Commit the skill folders, `html-kit/`, `dist/` and `docs/html/` together, so the zips always match the source.

## Troubleshooting

### A skill cannot find the engine

The SKILL.md uses `${CLAUDE_SKILL_DIR}/engine/htmlkit.py`, with a `find` fallback. Check that the skill folder contains `engine/htmlkit.py`; if not, run the sync script and reinstall.

### Fonts look different

The fonts are embedded as base64. If a build shows system fonts, check that `engine/fonts/` has the four `.woff2` files.

### A slide is cut off

It should scroll. If it does not, check for a custom `class=` that sets `overflow`, and look at the build warnings for that slide.
