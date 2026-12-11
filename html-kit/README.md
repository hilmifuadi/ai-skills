# html-kit

Shared source for the `create-html-presentation`, `create-documentation`, `create-demo` and `create-demo-from-docs` skills. This folder is not a skill by itself.

- `engine/` builder (`htmlkit.py`), Markdown dialect (`mdlite.py`), styles, scripts, interface strings, fonts (SIL OFL 1.1, see `engine/fonts/OFL.txt`)
- `references/` syntax, writing style, how to read a repo, how to integrate the output into an app
- `examples/` a sample deck and sample docs that use every feature

Edit files here, then copy them into every skill and rebuild the claude.ai zips:

```bash
python3 tools/sync-engine.py
python3 tools/sync-engine.py --check
python3 tools/build-zips.py
```

Full maintainer notes: `docs/html/documentation.html` (Maintainer manual).
