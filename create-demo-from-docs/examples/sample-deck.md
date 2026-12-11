---
title: Field Notes, *a sample deck*
subtitle: Every block html-kit understands, on real-looking slides. Edit this file and rebuild.
kicker: html-kit sample
author: Your Name
date: 2026
lang: en
accent: "#0E9C88"
theme: paper
demo_url: http://localhost:3000
toc: true
guide: true
---

# The basics {color=#0E9C88}

Plain slides: a title, a short lede, and a body. One idea per slide.

## One idea per slide

> The first blockquote under a slide title becomes the lede. Keep it to one or two sentences.

- Lists use `-`. Nested lists are indented two spaces.
  - Like this one.
- **Bold** for the words people should remember, *italic* for emphasis, ==highlight== sparingly.
- Keys look like [[Ctrl]] + [[K]]. Code looks like `npm run dev`.
- [x] Task lists work too
- [ ] And show an empty box when open

Notes: Speaker notes start with a line that says "Notes:" (or "Catatan:"). Press N while presenting to see them.

## Two columns {src="https://example.com/docs" src-label="Reference"}

:::cols 1.2fr 1fr
### On the left
Anything goes in a column: paragraphs, lists, tables, images.

1. Numbered steps
2. Look like this
3. With accent badges
+++
:::note Good to know
Callouts come in four kinds: `note`, `tip`, `warn`, `danger`.
:::
:::warn
Without a title, the kind name is used.
:::
:::

@section Building blocks #3B6FE0

## Cards {demo="/settings" demo-label="Open settings"}

:::cards 3
#### Fast {icon=⚡ color=#E0663B}
Short card text. One or two lines read best.
#### Offline {icon=📦}
The output is one HTML file with fonts and images inside.
#### Yours {icon=✍️ color=#8B5CF6}
Content lives in Markdown, so edits are a rebuild away.
:::

## Numbers that matter

:::kpis
1 file | to share
0 | dependencies
100+ | slides is fine
:::

The `kpis` block shows a few big values with a label under each.

## A flow

:::flow
Write: deck.md -> Build: htmlkit.py deck -> Present: browser
Notes: N -> Camera: C -> Pen: P -> Demo: D
:::

## A timeline

:::timeline
Week 1 | Draft the outline and the parts
Week 2 | Fill the slides, add screenshots
Week 3 | Rehearse with notes and the timer
:::

## Tables

| Key | What it does | Where |
|---|---|:-:|
| [[P]] | Pen with colors, highlighter, undo | everywhere |
| [[D]] | Demo the app inside the deck | needs an app URL |
| [[C]] | Round camera frame | https or localhost |
| [[O]] | Overview of all slides | everywhere |

## Searchable table

:::datatable Filter keys
| Key | Action |
|---|---|
| ← → | previous / next slide |
| Space | next slide, or scroll a long slide |
| Home / End | first / last slide |
| O | overview |
| N | notes and timer |
| C | camera |
| P | pen |
| 1 2 3 4 | pen colors |
| H | highlighter |
| Z / X | undo / clear |
| L | laser |
| F | full screen |
| D | demo mode |
:::

## Code

```bash
python3 htmlkit.py deck deck.md -o presentation.html
python3 htmlkit.py serve presentation.html
```

Live demo buttons can sit anywhere in a slide body:

@demo /dashboard Show the dashboard

## A long slide scrolls {kind=sm}

> When content is taller than the slide, it shrinks a little first. If that is not enough, the slide scrolls and a small hint appears.

1. First, the builder warns about dense slides, so you can split them.
2. If you keep a long slide, the body scrolls with the mouse wheel, the arrow keys, or Space.
3. Pen strokes drawn on a scrolling slide stay attached to the content.
4. Print (Ctrl+P) lets long slides grow, so nothing is cut.
5. Keep long slides for reference material such as checklists.
6. Item six.
7. Item seven.
8. Item eight.
9. Item nine.
10. Item ten.
11. Item eleven.
12. Item twelve.
13. Item thirteen.
14. Item fourteen.

# Wrapping up {color=#8B5CF6}

## Say it once, clearly {kind=statement}

A statement slide holds *one* sentence that people should leave with.

## Thank you {kind=end kicker="Questions?"}

Slides, docs and the source live in one folder.
