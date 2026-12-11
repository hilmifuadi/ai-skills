#!/usr/bin/env python3
"""Copy the shared html-kit engine, references and examples into every skill that uses them.

html-kit/ is the single source. Each create-* skill gets its own copy so it works when it is
installed or uploaded alone (claude.ai uploads one skill at a time).

  python tools/sync-engine.py          copy
  python tools/sync-engine.py --check  exit 1 if any skill copy differs from html-kit/
"""
import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'html-kit'
SKILLS = ['create-html-presentation', 'create-documentation', 'create-demo', 'create-demo-from-docs']
PARTS = ['engine', 'references', 'examples']
IGNORE = shutil.ignore_patterns('__pycache__', '*.pyc', '*.html', '.DS_Store')


def differs(a, b):
    if not b.exists():
        return True
    cmp = filecmp.dircmp(a, b, ignore=['__pycache__', '.DS_Store'])
    stack = [cmp]
    while stack:
        c = stack.pop()
        left = [x for x in c.left_only if not x.endswith(('.pyc', '.html'))]
        right = [x for x in c.right_only if not x.endswith(('.pyc', '.html'))]
        if left or right or c.diff_files or c.funny_files:
            return True
        stack.extend(c.subdirs.values())
    return False


def main():
    check = '--check' in sys.argv
    bad = []
    for skill in SKILLS:
        for part in PARTS:
            a, b = SRC / part, ROOT / skill / part
            if check:
                if differs(a, b):
                    bad.append(f'{skill}/{part}')
                continue
            if b.exists():
                shutil.rmtree(b)
            shutil.copytree(a, b, ignore=IGNORE)
        if not check:
            print(f'synced {skill}')
    if check:
        if bad:
            print('out of date: ' + ', '.join(bad) + '\nrun: python tools/sync-engine.py')
            sys.exit(1)
        print('all skill copies match html-kit/')


if __name__ == '__main__':
    main()
