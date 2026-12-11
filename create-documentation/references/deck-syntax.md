# Deck syntax (html-kit)

A deck is one Markdown file. `htmlkit.py deck deck.md -o out.html` turns it into one self-contained HTML file.
See `examples/sample-deck.md` for every feature on real slides.

## Front matter

```yaml
---
title: Quarterly review, *Q3*      # *italic* renders in the serif accent font on the cover
subtitle: One or two lines under the title
kicker: Team name or event          # small caps line above the title
author: Name
date: 12 Dec 2026
event: Optional third meta item
lang: en                            # en | id (all UI strings switch)
accent: "#0E9C88"                   # main color; parts get colors from a palette after it
theme: paper                        # paper (light) | night (dark)
demo_url: http://localhost:3000     # app to show in demo mode (D). Leave out if none.
demo_path: /                        # first page opened in demo mode
demo: true                          # force demo mode on/off (default: on if demo_url or any @demo)
cover: true                         # generated cover slide
guide: true                         # "how to use this presentation" slide
toc: true                           # contents slide (only when there are 2+ parts)
footer: Short footer text           # default: the title
---
```

Quote values that contain `#` or `:` (for example colors).

## Structure

| Markdown | Result |
|---|---|
| `# Part title {color=#3B6FE0}` | A full-color divider slide. Text under it (before the next `##`) becomes the subtitle. The divider lists its sections, or its slides, as clickable chips. |
| `@section Name #E0663B` | Starts a section inside a part. The section name is the chip on each slide and a group in the overview (O). Color is optional. |
| `## Slide title {attrs}` | A slide. |
| `> lede` right under the title | The lede: one or two sentences under the title. |
| `Notes:` or `Catatan:` line | Everything after it is speaker notes (press N). |

Slide attributes, written at the end of the `##` line:

| Attribute | Meaning |
|---|---|
| `demo="/path"` `demo-label="Text"` | A "See it live" button in the slide header that opens the app at that path in demo mode. |
| `src="https://..."` `src-label="Text"` | A source link in the footer. |
| `kind=cover` / `kind=end` | A big title slide (use `kicker="..."`); body text becomes the subtitle. Use `end` for the closing slide. |
| `kind=statement` | One big sentence. |
| `kind=sm` | Slightly smaller body text for dense reference slides. |
| `color=#hex` | Override this slide's accent. |
| `class=name` | Extra CSS class. |

## Body blocks

Standard: paragraphs, `###`/`####` headings, `-` lists (nested by two spaces), `1.` lists, task lists `- [ ]` / `- [x]`, tables, fenced code with a language, `> quotes`, images on their own line `![alt](path.png "caption"){h=420}`, `---` rule, raw HTML lines.

Inline: `**bold**`, `*italic*`, `` `code` ``, `~~strike~~`, `==highlight==`, `[[Ctrl]]` key caps, `[link](url)`, inline `![icon](x.svg)`.

Directives (`:::name args` ... `:::`, can nest):

```markdown
:::note Optional title        (also: tip, warn, danger)
Text
:::

:::cols 1.2fr 1fr             (column template; default equal columns)
Left column
+++
Right column
:::

:::cards 3
#### Title {icon=⚡ color=#E0663B}
Card text
#### Next card
:::

:::kpis
99.9% | uptime
3 min | to restore
:::

:::flow
Input: subtitle -> Step -> Output
Second row -> of steps
:::

:::timeline
Week 1 | What happens
Week 2 | What happens next
:::

:::details Show more
Hidden until clicked
:::

:::datatable Filter placeholder
| A | B |
|---|---|
| rows | are filterable |
:::

:::statement
One big sentence.
:::
```

Inline demo button anywhere in a body: `@demo /orders Open the orders page`.

## Images

Paths are relative to the deck file. Local images are embedded (base64), so the HTML works offline and can be shared as one file. Keep screenshots under ~1 MB each; the builder warns past 12 MB total. Missing images show a dashed placeholder and a build warning.

## Long slides

Content that does not fit shrinks a little, then scrolls (wheel, arrow keys, or Space). The builder warns about dense slides; prefer splitting. Print (Ctrl+P) lets long slides grow.

## Presenter keys

← → Space · O overview · N notes + timer · C camera · P pen (1-4 colors, H highlighter, Z undo, X clear) · D demo · L laser · F full screen · Ctrl+scroll slide size · Ctrl+P print/PDF.

The camera needs HTTPS, localhost, or a file opened directly. `htmlkit.py serve out.html` serves on 127.0.0.1 so it works. On a plain http address the camera button explains how to allow it in Chrome or Edge.
