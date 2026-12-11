---
name: create-demo
description: Create a short, persuasive demo presentation of the app in the current folder as ONE self-contained HTML file: benefit-first slides with live demo mode (press D to show the running app inside the slides, with camera and pen still working), plus round camera frame, pen, notes and timer. Less technical, focused on what each feature does for people. Then offers to integrate it into the app (a presentation page and menu item, or a menu entry that opens it). Use when /create-demo or @create-demo is invoked, or when asked for a product demo, pitch, showcase, sales or stakeholder presentation of this app, in any language (e.g. "bikin presentasi demo aplikasi", "presentasi untuk jualan app ini", "demo ke user/atasan", "make a demo deck for this app", "pitch deck for our tool"). For a complete technical walkthrough use create-demo-from-docs instead.
---

# Create Demo

Make a presentation that shows what the app in this folder does for the people who will use it, and lets the presenter switch to the live app at any moment (D) without leaving the deck. Short, concrete, benefit first, light on internals. One HTML file, works offline.

## Engine

This skill carries its own builder in `engine/` next to this file (Python 3.8+, standard library only). In Claude Code the path is `${CLAUDE_SKILL_DIR}/engine/htmlkit.py`. If that variable is not expanded in your environment, locate the file:

```bash
KIT="${CLAUDE_SKILL_DIR}/engine/htmlkit.py"
[ -f "$KIT" ] || KIT="$(find / -path '*/create-demo/engine/htmlkit.py' 2>/dev/null | head -1)"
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

Read before writing: `references/deck-syntax.md` (syntax), `references/writing-style.md` (tone and rules), `references/repo-reading.md` (reading the project, secrets, output paths), `references/integrate.md` (adding the deck to the app). `examples/` has a complete sample.

The build prints warnings: dense slides, missing images, em dashes, hype words, and anything that looks like a secret or internal address. Fix every warning that applies and rebuild until the report is clean, or until the only warnings left are ones you can explain to the person (for example a reference slide that is meant to scroll).

## Workflow

1. **Find the app.** The current folder should be the app's repository (see `references/repo-reading.md`). If it is not, ask for the folder, or switch to chat mode below.
2. **Read the app** with a product eye: README, existing docs (`docs/html/src/documentation.md` from `/create-documentation` is the best input if it exists), the routes or screens, and what each one lets a person do. Note the URL path of every screen for the demo buttons. Find the problem the app solves and who has it.
3. **Ask at most one question** if needed: who the audience is (management, end users, a client) and the app URL for the live demo. Default `demo_url`: the local dev URL from the project config (for example `http://localhost:5173`). Use a production URL only if the person gives it.
4. **Plan 15 to 30 slides** following the "Demo / sales deck" rules in `references/writing-style.md`:
   - Opening part: the problem today, in the audience's words; what the app changes (one statement slide).
   - One part per main job the app does, each slide = one benefit, shown through the feature that delivers it, with `demo="/path"` so the presenter can jump to that screen. Use screenshots from the repo when they exist.
   - At most one simple "how it works" slide (`:::flow`, no code).
   - Closing part: what it takes to start (access, rollout steps, contact) and a `kind=end` slide.
   - Speaker notes on every slide, including what to click during the demo.
5. **Write `docs/html/src/demo.md`** with `demo_url` set, `lang`, the app's brand `accent`, and build: `python3 "$KIT" deck docs/html/src/demo.md -o docs/html/demo.html`. Fix warnings, rebuild.
6. **Check**: every demo path exists in the app's routes; no internals, code or config tables; no invented numbers, customers or testimonials; no hype words; every slide has notes.

Demo mode behavior, to explain to the person: when the deck is opened from the app's own address (after integration), D shows the app inside the slides. When it is opened as a file or from another address, D shows three choices: a floating camera window over the app (Chrome or Edge), opening the app in a new tab, or trying to show it inside the slides (works if the app allows framing). The presenter can change the app address on that screen.

## Offer integration

After the HTML is ready, ask once whether to add it to the app. For a web app this is the most useful option: a Presentation page (for example `/presentation` or `/demo`) served by the app itself, so demo mode shows the live app inside the slides. For a CLI or desktop app: a menu entry or command that opens the HTML in the browser. If the person agrees, follow `references/integrate.md` (branch, smallest change, packaging, build, pull request, no merge).

## Chat mode (claude.ai and other surfaces without a repository)

When there is no project folder (claude.ai chat, or Claude Code started outside a project):

- Ask for the material in one message: files to upload (README, notes, docs, screenshots), links or pasted text, plus the audience and language if they are unclear. Do not invent an app's features.
- This skill needs code execution to run the builder. If you cannot run Python, say so in one line and offer the Markdown source instead, which the person can build later with `python3 htmlkit.py deck SRC.md`.
- Write the Markdown and the HTML into the outputs folder your environment provides (on claude.ai: `/mnt/user-data/outputs/`) so the person can download the HTML. Mention that the file works offline and can be shared as one file.
- Skip the integration question: there is no codebase to change.

In chat, ask for: what the app does and for whom, its main screens or features (screenshots help a lot), and the app URL for demo mode if it is reachable from the presenter's browser.

## Finish

Report in a few lines, in the person's language:

- The absolute path of the HTML (and of the `.md` source, which they can edit and rebuild with the command you used).
- What is inside (for example "84 slides in 7 parts" or "2 manuals, 14 pages"), and anything you could not verify.
- How to present: open the file in Chrome or Edge, press F for full screen, N for notes, C for the camera, P for the pen, D for demo mode, ? for all keys. The camera works when the file is opened directly, on localhost (`python3 "$KIT" serve file.html`), or over HTTPS.
