---
title: Sample App *Manual*
subtitle: A user manual and a maintainer manual in one HTML file. Search with Ctrl K.
kicker: Documentation
version: 1.0.0
updated: 2026-12-11
lang: en
accent: "#3B6FE0"
theme: auto
presentation: presentation.html
---

This text, before the first heading, appears on the home page under the cards' title. Use it for a two-line summary of what the app is and who these manuals are for.

# User manual {icon=📘 color=#0E9C88}

For people who use the app every day.

## Getting started {lede="What you need and how to open the app for the first time."}

### Requirements

- A modern browser (Chrome, Edge, Firefox, Safari).
- An account. Ask your admin if you do not have one.

### Signing in

1. Open the app address your team uses.
2. Enter your user name and password.
3. Press **Sign in**.

:::tip
Bookmark the address. You will use it often.
:::

## Daily tasks

### Creating an item

Press **New**, fill the form, then **Save**. Required fields are marked with a star.

### Finding an item

Use the search box at the top, or press [[Ctrl]] + [[K]].

:::datatable Filter shortcuts
| Shortcut | Action |
|---|---|
| Ctrl K | search |
| N | new item |
| E | edit |
| Del | delete (asks first) |
:::

## FAQ

### I forgot my password

Use **Forgot password** on the sign-in page, or ask your admin.

### The page is blank

Reload with [[Ctrl]] + [[Shift]] + [[R]]. If it stays blank, send the time and a screenshot to your admin.

# Maintainer manual {icon=🛠️ color=#E0663B}

For people who run, deploy and fix the app.

## Architecture

:::flow
Browser -> Web app: port 3000 -> API -> Database
:::

| Part | Tech | Where |
|---|---|---|
| Web | Node 20 | `web/` |
| API | Python 3.12 | `api/` |
| DB | PostgreSQL 16 | managed |

## Configuration

Settings come from environment variables. Values shown here are defaults; secrets are never written in the docs.

| Key | Default | Meaning |
|---|---|---|
| `PORT` | `3000` | HTTP port |
| `DATABASE_URL` | *(secret)* | connection string |
| `LOG_LEVEL` | `info` | `debug`, `info`, `warn` |

## Deploy

```bash
git pull
npm ci
npm run build
systemctl restart sample-app
```

:::warn Before you deploy
Back up the database first. The migration step cannot be undone.
:::

## Troubleshooting

### The service does not start

1. Check the logs: `journalctl -u sample-app -n 100`.
2. Check that `PORT` is free.
3. Check the database is reachable.
