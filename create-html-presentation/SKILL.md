---
name: create-html-presentation
description: Create a presentation as ONE self-contained HTML file (offline, shareable) from a topic, notes, a document or files, with a round front-camera frame, pen with undo, speaker notes and timer, laser, slide overview, optional live demo mode, and slides that may scroll. Use when /create-html-presentation or @create-html-presentation is invoked, or when someone asks for slides, a deck or a presentation in HTML or as a single file, in any language (e.g. "bikin presentasi html", "buatkan slide tentang", "presentasi satu file", "make a presentation about", "HTML slides", "deck from these notes"). Not for documentation of a codebase (use create-documentation) or a product demo of the current app (use create-demo).
---

# Create HTML Presentation

Turn a topic or material into a presentation that is one HTML file: fonts, images, styles and scripts embedded, so it opens offline and can be sent as a single file. The presenter gets a round camera frame (C), a pen (P) with colors, highlighter, undo and clear, speaker notes with a timer (N), a laser (L), an overview of all slides (O), print to PDF (Ctrl+P), and optional demo mode (D) that shows a live web page inside the deck.

## Engine

This skill carries its own builder in `engine/` next to this file (Python 3.8+, standard library only). In Claude Code the path is `${CLAUDE_SKILL_DIR}/engine/htmlkit.py`. If that variable is not expanded in your environment, locate the file:

```bash
KIT="${CLAUDE_SKILL_DIR}/engine/htmlkit.py"
[ -f "$KIT" ] || KIT="$(find / -path '*/create-html-presentation/engine/htmlkit.py' 2>/dev/null | head -1)"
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

Read before writing: `references/deck-syntax.md` (syntax), `references/writing-style.md` (tone and rules). `examples/` has a complete sample.

The build prints warnings: dense slides, missing images, em dashes, hype words, and anything that looks like a secret or internal address. Fix every warning that applies and rebuild until the report is clean, or until the only warnings left are ones you can explain to the person (for example a reference slide that is meant to scroll).

## Workflow

1. **Understand the request.** Topic, purpose (teach, report, propose, pitch), audience, language, rough length, deadline or event name. Take what the person already said; ask one short question only when something essential is missing (usually the audience or the source material). Default language: the language of the request.
2. **Gather material.**
   - Files, links or pasted text from the person come first. Read all of it.
   - If the deck is about the project in the current folder, read it as `references/repo-reading.md` says (and suggest `/create-demo` or `/create-demo-from-docs` if one of those fits better).
   - For a general topic, use what you know and web search when facts can be out of date (prices, versions, statistics, recent events). Cite sources on the slide with `src="..."`. Never invent figures or quotes.
3. **Plan the storyline** before writing slides: 2 to 6 parts (`# Part`), sections where useful (`@section`), one point per slide. A typical deck is 10 to 40 slides; follow the length the person asks for. Show the outline to the person first only if they asked to review it or the topic is ambiguous; otherwise go straight to writing.
4. **Write `<slug>.md`** following `references/deck-syntax.md` and `references/writing-style.md`:
   - Front matter with title, subtitle, kicker, author or team (if known), date, `lang`, a fitting `accent`, `theme` (paper by default; night for dark rooms or if asked).
   - Every slide: a title that states the point, a one-line lede (`>`), a body that uses the right block (list, `:::cols`, `:::cards`, `:::flow`, `:::timeline`, table, image, code), and `Notes:` with what to say.
   - A closing slide (`kind=end`) with the takeaway or next step.
   - Add `demo_url` and `demo="/path"` buttons only when there is a real web page to show.
5. **Build** with `python3 "$KIT" deck <slug>.md -o <slug>.html`, read the warnings, fix, rebuild.
6. **Check** the result yourself: slide count matches the plan, no slide is mostly empty, no warnings left that matter, every image resolves, notes exist on content slides, the language is consistent.

Output location: the current folder, or the folder the person names. Inside a project and about that project: `docs/html/`. Keep the `.md` next to the `.html`.

## Chat mode (claude.ai and other surfaces without a repository)

When there is no project folder (claude.ai chat, or Claude Code started outside a project):

- Ask for the material in one message: files to upload (README, notes, docs, screenshots), links or pasted text, plus the audience and language if they are unclear. Do not invent an app's features.
- This skill needs code execution to run the builder. If you cannot run Python, say so in one line and offer the Markdown source instead, which the person can build later with `python3 htmlkit.py deck SRC.md`.
- Write the Markdown and the HTML into the outputs folder your environment provides (on claude.ai: `/mnt/user-data/outputs/`) so the person can download the HTML. Mention that the file works offline and can be shared as one file.
- Skip the integration question: there is no codebase to change.

## Finish

Report in a few lines, in the person's language:

- The absolute path of the HTML (and of the `.md` source, which they can edit and rebuild with the command you used).
- What is inside (for example "84 slides in 7 parts" or "2 manuals, 14 pages"), and anything you could not verify.
- How to present: open the file in Chrome or Edge, press F for full screen, N for notes, C for the camera, P for the pen, D for demo mode, ? for all keys. The camera works when the file is opened directly, on localhost (`python3 "$KIT" serve file.html`), or over HTTPS.

If the deck is about the project in the current folder and that project is an app, offer once to add it to the app (a Presentation page or menu item). Follow `references/integrate.md` only if the person says yes.
