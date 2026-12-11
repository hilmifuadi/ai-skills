"""A small Markdown dialect for html-kit decks and docs. Standard library only.

Supported blocks: paragraphs, ### / #### headings, lists (nested, ordered, task), tables, fenced code,
blockquotes, images, raw HTML lines, and ::: directives (note, tip, warn, danger, cols, cards, kpis,
flow, timeline, details, datatable, statement). Inline: **bold**, *italic*, `code`, ~~strike~~,
==mark==, [[Kbd]], [text](url), ![alt](src).
"""
import html
import re

PH = '\x00'


def esc(s):
    return html.escape(s, quote=True)


def slugify(s):
    s = re.sub(r'<[^>]+>', '', s)
    s = s.lower()
    s = re.sub(r'[`*_~=\[\]()!?.,:;"\'/\\]+', '', s)
    s = re.sub(r'[^\w\- ]+', '', s, flags=re.UNICODE)
    s = re.sub(r'[\s_]+', '-', s.strip())
    return re.sub(r'-+', '-', s).strip('-') or 'x'


ATTR_RE = re.compile(r'\s*((?:\{[^{}]*\}\s*)+)$')
KV_RE = re.compile(r'([\w-]+)=("([^"]*)"|\'([^\']*)\'|(\S+))')


def split_attrs(text):
    """'Title {a=1} {b="x y"}' -> ('Title', {'a': '1', 'b': 'x y'})."""
    m = ATTR_RE.search(text)
    if not m:
        return text.strip(), {}
    attrs = {}
    for blob in re.findall(r'\{([^{}]*)\}', m.group(1)):
        for k in KV_RE.finditer(blob):
            v = k.group(3) if k.group(3) is not None else k.group(4) if k.group(4) is not None else k.group(5)
            attrs[k.group(1).lower()] = v
    return text[:m.start()].strip(), attrs


SAFE_TAGS = re.compile(r'</?(?:br|kbd|sub|sup|mark|u|small|abbr|span|b|i|em|strong|s)(?:\s[^<>]*)?/?>', re.I)


class Ctx:
    """Hooks the builder can override."""

    def __init__(self, asset=None, strings=None):
        self.asset = asset or (lambda src: src)
        self.t = strings or {}
        self.demo_html = None   # callable(path, label) -> html, set by the deck builder
        self.heading_html = None  # callable(level, text) -> html, set by the docs builder
        self.warnings = []


def inline(s, ctx):
    keep = []

    def hold(h):
        keep.append(h)
        return f'{PH}{len(keep) - 1}{PH}'

    s = re.sub(r'(`+)(.+?)\1', lambda m: hold('<code>' + esc(m.group(2).strip()) + '</code>'), s)
    s = SAFE_TAGS.sub(lambda m: hold(m.group(0)), s)

    def img(m):
        alt, src = m.group(1), m.group(2)
        return hold(f'<img class="inl" src="{esc(ctx.asset(src))}" alt="{esc(alt)}">')
    s = re.sub(r'!\[([^\]]*)\]\(([^)\s]+)\)', img, s)

    def link(m):
        text, url = m.group(1), m.group(2)
        ext = re.match(r'^(https?:)?//', url) is not None
        tgt = ' target="_blank" rel="noopener"' if ext else ''
        return hold(f'<a href="{esc(url)}"{tgt}>{emph(esc(text))}</a>')
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, s)
    s = re.sub(r'(?<![("\w])(https?://[^\s<>()]+[^\s<>().,;:!?])', lambda m: hold(
        f'<a href="{esc(m.group(1))}" target="_blank" rel="noopener">{esc(m.group(1))}</a>'), s)
    s = emph(esc(s))
    for _ in range(3):
        s = re.sub(PH + r'(\d+)' + PH, lambda m: keep[int(m.group(1))], s)
    return s


def emph(s):
    s = re.sub(r'\[\[(.+?)\]\]', lambda m: '<kbd>' + m.group(1) + '</kbd>', s)
    s = re.sub(r'\*\*(?!\s)(.+?)(?<!\s)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*(?![\s*])(.+?)(?<![\s*])\*(?![\w*])', r'<em>\1</em>', s)
    s = re.sub(r'(?<!\w)_(?![\s_])(.+?)(?<![\s_])_(?!\w)', r'<em>\1</em>', s)
    s = re.sub(r'~~(.+?)~~', r'<s>\1</s>', s)
    s = re.sub(r'==(?!\s)(.+?)(?<!\s)==', r'<mark>\1</mark>', s)
    return s


FENCE = re.compile(r'^(\s*)(```+|~~~+)\s*([\w+#.-]*)\s*(.*)$')
LIST = re.compile(r'^(\s*)([-*+]|\d+[.)])\s+(.*)$')
HEAD = re.compile(r'^(#{1,6})\s+(.*?)\s*#*\s*$')
IMG = re.compile(r'^!\[(.*?)\]\((\S+?)(?:\s+"(.*?)")?\)\s*(\{[^{}]*\})?\s*$')
TSEP = re.compile(r'^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$')
DIR_OPEN = re.compile(r'^\s*:::\s*([\w-]+)\s*(.*)$')
DIR_CLOSE = re.compile(r'^\s*:::\s*$')
RAW = re.compile(r'^\s*<(/?)([a-zA-Z][\w-]*)(\s|>|/|$)')


def indent_of(line):
    return len(line) - len(line.lstrip(' '))


def dedent(lines):
    ind = min((indent_of(l) for l in lines if l.strip()), default=0)
    return [l[ind:] if len(l) >= ind else l.lstrip() for l in lines]


def split_row(line):
    line = line.strip()
    if line.startswith('|'):
        line = line[1:]
    if line.endswith('|') and not line.endswith('\\|'):
        line = line[:-1]
    cells, cur, tick = [], '', False
    i = 0
    while i < len(line):
        c = line[i]
        if c == '\\' and i + 1 < len(line) and line[i + 1] == '|':
            cur += '|'
            i += 2
            continue
        if c == '`':
            tick = not tick
        if c == '|' and not tick:
            cells.append(cur.strip())
            cur = ''
        else:
            cur += c
        i += 1
    cells.append(cur.strip())
    return cells


def find_close(lines, i):
    """Index of the ::: line that closes the directive opened at lines[i]."""
    depth, j, fence = 0, i, None
    while j < len(lines):
        l = lines[j]
        fm = FENCE.match(l)
        if fm:
            mark = fm.group(2)[0]
            if fence is None:
                fence = mark
            elif fence == mark:
                fence = None
        elif fence is None:
            if DIR_OPEN.match(l):
                depth += 1
            elif DIR_CLOSE.match(l):
                depth -= 1
                if depth == 0:
                    return j
        j += 1
    return len(lines)


def split_on(lines, test):
    """Split lines into chunks at lines where test(line) is true (outside fences). Returns [(marker, chunk)]."""
    out, cur, marker, fence = [], [], None, None
    for l in lines:
        fm = FENCE.match(l)
        if fm:
            mark = fm.group(2)[0]
            fence = mark if fence is None else (None if fence == mark else fence)
        if fence is None and not fm and test(l):
            if cur or marker is not None:
                out.append((marker, cur))
            marker, cur = l, []
        else:
            cur.append(l)
    if cur or marker is not None:
        out.append((marker, cur))
    return out


def is_block_start(line):
    return bool(FENCE.match(line) or LIST.match(line) or HEAD.match(line) or DIR_OPEN.match(line)
                or line.lstrip().startswith('>') or IMG.match(line.strip()) or line.strip().startswith('@')
                or re.match(r'^\s*(-{3,}|\*{3,})\s*$', line))


def parse(lines, ctx):
    if isinstance(lines, str):
        lines = lines.split('\n')
    out, i, n = [], 0, len(lines)
    while i < n:
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue
        fm = FENCE.match(line)
        if fm:
            mark, lang = fm.group(2), fm.group(3)
            j = i + 1
            body = []
            while j < n and not lines[j].strip().startswith(mark[0] * len(mark)):
                body.append(lines[j])
                j += 1
            body = dedent(body) if body else body
            out.append(code_block('\n'.join(body), lang, ctx))
            i = j + 1
            continue
        dm = DIR_OPEN.match(line)
        if dm:
            j = find_close(lines, i)
            out.append(directive(dm.group(1).lower(), dm.group(2).strip(), lines[i + 1:j], ctx))
            i = j + 1
            continue
        if s.startswith('@'):
            out.append(at_command(s, ctx))
            i += 1
            continue
        hm = HEAD.match(line)
        if hm:
            level, text = len(hm.group(1)), hm.group(2)
            if ctx.heading_html:
                out.append(ctx.heading_html(level, text))
            else:
                text, attrs = split_attrs(text)
                tag = 'h3' if level <= 3 else 'h4'
                out.append(f'<{tag}>{inline(text, ctx)}</{tag}>')
            i += 1
            continue
        if re.match(r'^\s*(-{3,}|\*{3,})\s*$', line):
            out.append('<hr>')
            i += 1
            continue
        if s.startswith('|') and i + 1 < n and TSEP.match(lines[i + 1]):
            j = i + 2
            rows = []
            while j < n and lines[j].strip().startswith('|'):
                rows.append(split_row(lines[j]))
                j += 1
            out.append(table(split_row(line), lines[i + 1], rows, ctx))
            i = j
            continue
        if s.startswith('>'):
            j = i
            body = []
            while j < n and lines[j].strip().startswith('>'):
                body.append(re.sub(r'^\s*> ?', '', lines[j]))
                j += 1
            out.append('<blockquote>' + parse(body, ctx) + '</blockquote>')
            i = j
            continue
        im = IMG.match(s)
        if im:
            out.append(figure(im.group(1), im.group(2), im.group(3), im.group(4), ctx))
            i += 1
            continue
        lm = LIST.match(line)
        if lm:
            j, html_ = parse_list(lines, i, ctx)
            out.append(html_)
            i = j
            continue
        rm = RAW.match(line)
        if rm:
            j = i
            body = []
            while j < n and lines[j].strip():
                body.append(lines[j])
                j += 1
            out.append('\n'.join(body))
            i = j
            continue
        j = i
        para = []
        while j < n and lines[j].strip() and (j == i or not is_block_start(lines[j])) and not (
                lines[j].strip().startswith('|') and j + 1 < n and TSEP.match(lines[j + 1])):
            para.append(lines[j])
            j += 1
        text = ''
        for k, p in enumerate(para):
            hard = p.endswith('  ') or p.endswith('\\')
            p = p.rstrip().rstrip('\\')
            text += inline(p.strip(), ctx) + ('<br>' if hard and k < len(para) - 1 else ' ')
        out.append(f'<p>{text.strip()}</p>')
        i = j
    return '\n'.join(out)


def parse_list(lines, i, ctx):
    first = LIST.match(lines[i])
    base = len(first.group(1))
    ordered = first.group(2)[0].isdigit()
    start = int(re.match(r'\d+', first.group(2)).group(0)) if ordered else 1
    items, n, j = [], len(lines), i
    while j < n:
        m = LIST.match(lines[j])
        if not m or len(m.group(1)) != base or (m.group(2)[0].isdigit()) != ordered:
            break
        text = [m.group(3)]
        sub = []
        j += 1
        while j < n:
            l = lines[j]
            if not l.strip():
                # a blank line continues the item only if the next line is indented deeper
                if j + 1 < n and lines[j + 1].strip() and indent_of(lines[j + 1]) > base:
                    sub.append('')
                    j += 1
                    continue
                break
            mm = LIST.match(l)
            if indent_of(l) > base:
                sub.append(l)
            elif mm:
                break
            elif not sub and not is_block_start(l):
                text.append(l.strip())
            else:
                break
            j += 1
        items.append((' '.join(t.strip() for t in text), sub))
    cls = 'st' if ordered else 'ls'
    tag = 'ol' if ordered else 'ul'
    st = f' start="{start}"' if ordered and start != 1 else ''
    parts = []
    for text, sub in items:
        task = re.match(r'^\[( |x|X)\]\s+(.*)$', text)
        li_cls = ''
        if task:
            done = task.group(1) != ' '
            text = task.group(2)
            li_cls = ' class="task done"' if done else ' class="task"'
            text_html = f'<span class="box" aria-hidden="true"></span>{inline(text, ctx)}'
        else:
            text_html = inline(text, ctx)
        inner = parse(dedent(sub), ctx) if any(x.strip() for x in sub) else ''
        parts.append(f'<li{li_cls}>{text_html}{inner}</li>')
    return j, f'<{tag} class="{cls}"{st}>' + ''.join(parts) + f'</{tag}>'


def code_block(text, lang, ctx):
    lab = f' data-lang="{esc(lang)}"' if lang else ''
    return f'<pre class="cd"{lab}><code>{esc(text)}</code></pre>'


def table(head, sep, rows, ctx, cls='tb'):
    aligns = []
    for c in split_row(sep):
        c = c.strip()
        aligns.append('center' if c.startswith(':') and c.endswith(':') else 'right' if c.endswith(':') else '')
    def td(tag, c, k):
        a = aligns[k] if k < len(aligns) and aligns[k] else ''
        st = f' style="text-align:{a}"' if a else ''
        return f'<{tag}{st}>{inline(c, ctx)}</{tag}>'
    h = '<thead><tr>' + ''.join(td('th', c, k) for k, c in enumerate(head)) + '</tr></thead>'
    b = '<tbody>' + ''.join('<tr>' + ''.join(td('td', c, k) for k, c in enumerate(r)) + '</tr>' for r in rows) + '</tbody>'
    return f'<div class="tbw"><table class="{cls}">{h}{b}</table></div>'


def figure(alt, src, title, attrs, ctx):
    _, a = split_attrs('x ' + (attrs or ''))
    st = []
    if a.get('h'):
        st.append(f'max-height:{int(a["h"])}px')
    if a.get('w'):
        st.append(f'max-width:{a["w"] if not a["w"].isdigit() else a["w"] + "px"}')
    style = f' style="{";".join(st)}"' if st else ''
    cls = 'shot' + (' ' + a['class'] if a.get('class') else '')
    cap = title if title is not None else alt
    capx = f'<figcaption>{inline(cap, ctx)}</figcaption>' if cap else ''
    real = ctx.asset(src)
    miss = esc(ctx.t.get('img_missing', 'Image not found: {src}').replace('{src}', src))
    return (f'<figure class="{cls}"><img src="{esc(real)}" alt="{esc(alt)}" loading="lazy" decoding="async"{style} '
            f'onerror="this.parentNode.classList.add(\'miss\')"><span class="miss-t">{miss}</span>{capx}</figure>')


def at_command(s, ctx):
    m = re.match(r'^@([\w-]+)\s*(.*)$', s)
    if not m:
        return f'<p>{inline(s, ctx)}</p>'
    name, args = m.group(1).lower(), m.group(2).strip()
    if name == 'demo' and ctx.demo_html:
        path, _, label = args.partition(' ')
        return ctx.demo_html(path or '/', label.strip().strip('"') or None)
    if name == 'demo':
        return ''
    return f'<p>{inline(s, ctx)}</p>'


NOTE_KINDS = ('note', 'info', 'tip', 'warn', 'warning', 'danger', 'caution', 'important')


def directive(name, args, body, ctx):
    t = ctx.t
    if name in NOTE_KINDS:
        kind = {'warning': 'warn', 'caution': 'warn', 'important': 'danger', 'note': 'info'}.get(name, name)
        title = args or t.get('note_' + kind, kind.capitalize())
        return f'<div class="note {kind}"><b>{inline(title, ctx)}</b>{parse(body, ctx)}</div>'
    if name == 'cols':
        chunks = [c for _, c in split_on(body, lambda l: l.strip() == '+++')]
        tpl = args or ' '.join(['1fr'] * max(1, len(chunks)))
        cols = ''.join(f'<div class="col">{parse(c, ctx)}</div>' for c in chunks)
        return f'<div class="cols" style="--c:{esc(tpl)}">{cols}</div>'
    if name == 'cards':
        chunks = [(m, c) for m, c in split_on(body, lambda l: l.startswith('#### ')) if m]
        n = int(args) if args.isdigit() else min(4, max(1, len(chunks)))
        cards = []
        for m, c in chunks:
            title, a = split_attrs(m[5:])
            col = f' style="--cc:{esc(a["color"])}"' if a.get('color') else ''
            icon = f'<span class="ci">{esc(a["icon"])}</span>' if a.get('icon') else ''
            cards.append(f'<div class="card"{col}>{icon}<h4>{inline(title, ctx)}</h4>{parse(c, ctx)}</div>')
        return f'<div class="cards" style="--n:{n}">' + ''.join(cards) + '</div>'
    if name == 'kpis':
        items = []
        for l in body:
            if not l.strip():
                continue
            v, _, lab = l.partition('|')
            items.append(f'<div class="kpi"><b>{inline(v.strip(), ctx)}</b><span>{inline(lab.strip(), ctx)}</span></div>')
        return '<div class="kpis">' + ''.join(items) + '</div>'
    if name == 'flow':
        rows = []
        for l in body:
            if not l.strip():
                continue
            nodes = [x.strip() for x in re.split(r'\s*(?:->|→)\s*', l.strip())]
            cells = []
            for k, nd in enumerate(nodes):
                title, _, sub = nd.partition(':')
                subx = f'<small>{inline(sub.strip(), ctx)}</small>' if sub.strip() else ''
                cells.append(f'<div class="fn"><b>{inline(title.strip(), ctx)}</b>{subx}</div>')
                if k < len(nodes) - 1:
                    cells.append('<i class="fa" aria-hidden="true"></i>')
            rows.append('<div class="fr">' + ''.join(cells) + '</div>')
        return '<div class="flow">' + ''.join(rows) + '</div>'
    if name == 'timeline':
        items = []
        for l in body:
            if not l.strip():
                continue
            when, _, what = l.partition('|')
            items.append(f'<li><b>{inline(when.strip(), ctx)}</b><span>{inline(what.strip(), ctx)}</span></li>')
        return '<ol class="tl">' + ''.join(items) + '</ol>'
    if name == 'details':
        return f'<details class="dt-x"><summary>{inline(args or t.get("details", "Details"), ctx)}</summary>{parse(body, ctx)}</details>'
    if name == 'datatable':
        inner = parse(body, ctx).replace('<div class="tbw">', '').replace('</table></div>', '</table>')
        ph = esc(args or t.get('search_table', 'Filter rows'))
        return (f'<div class="dtab"><div class="dtools"><input type="search" placeholder="{ph}" aria-label="{ph}">'
                f'<span class="cnt"></span></div><div class="box">{inner}</div></div>')
    if name == 'statement':
        return f'<div class="statement">{parse(body, ctx)}</div>'
    if name == 'center':
        return f'<div class="center">{parse(body, ctx)}</div>'
    cls = esc(name + (' ' + args if args else ''))
    return f'<div class="{cls}">{parse(body, ctx)}</div>'


def plain(html_text):
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', html_text, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()


def front_matter(text):
    """Simple 'key: value' front matter between --- lines. Returns (meta, body)."""
    meta = {}
    if text.startswith('﻿'):
        text = text[1:]
    if not text.startswith('---'):
        return meta, text
    end = re.search(r'^---\s*$', text[3:], re.M)
    if not end:
        return meta, text
    head = text[3:3 + end.start()]
    body = text[3 + end.end():]
    for line in head.split('\n'):
        if not line.strip() or line.strip().startswith('#') or ':' not in line:
            continue
        k, _, v = line.partition(':')
        v = v.strip()
        if len(v) >= 2 and v[0] == v[-1] and v[0] in '"\'':
            v = v[1:-1]
        elif v.lower() in ('true', 'yes', 'on'):
            v = True
        elif v.lower() in ('false', 'no', 'off'):
            v = False
        meta[k.strip().lower()] = v
    return meta, body.lstrip('\n')
