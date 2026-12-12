#!/usr/bin/env python3
"""Build one upload-ready zip per skill in dist/ (for claude.ai: Settings > Capabilities > Skills > Upload).

Each zip holds the skill folder at its root, e.g. create-demo/SKILL.md. Timestamps are fixed so a
rebuild without changes gives identical files.

  python tools/build-zips.py
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ['create-html-presentation', 'create-documentation', 'create-demo', 'create-demo-from-docs', 'compare-pc', 'compare-hp']
SKIP = ('__pycache__', '.DS_Store')


def main():
    dist = ROOT / 'dist'
    dist.mkdir(exist_ok=True)
    for skill in SKILLS:
        d = ROOT / skill
        if not (d / 'SKILL.md').exists():
            continue
        out = dist / f'{skill}.zip'
        files = sorted((p for p in d.rglob('*') if p.is_file() and not any(s in p.parts for s in SKIP)
                       and not p.name.endswith(('.pyc', '.html'))), key=lambda p: p.as_posix())  # same order on every OS
        with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for p in files:
                info = zipfile.ZipInfo(str(p.relative_to(ROOT)).replace('\\', '/'), date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = (0o755 if p.suffix == '.py' else 0o644) << 16
                z.writestr(info, p.read_bytes())
        print(f'{out.relative_to(ROOT)}  {len(files)} files, {out.stat().st_size / 1024:.0f} KB')


if __name__ == '__main__':
    sys.exit(main())
