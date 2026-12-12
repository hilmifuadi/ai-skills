#!/usr/bin/env python3
"""html-kit: build single-file HTML presentations and documentation from Markdown.

Standard library only (Python 3.8+).

  python htmlkit.py deck  SRC.md [-o OUT.html]   presentation with camera, pen, demo mode, notes
  python htmlkit.py docs  SRC.md [-o OUT.html]   documentation site in one file (search, dark theme)
  python htmlkit.py serve FILE.html [--port N]   serve on http://127.0.0.1 so the camera works
  python htmlkit.py new   deck|docs PATH.md      write a starter file to edit

The output has no external dependencies: fonts, images, CSS and JS are embedded.
"""
import argparse
import base64
import hashlib
import json
import mimetypes
import os
import re
import sys
import webbrowser
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import mdlite as md  # noqa: E402

PALETTE = ['#0E9C88', '#3B6FE0', '#E0663B', '#8B5CF6', '#D99A00', '#E0457B', '#1F9D55', '#0EA5E9']
FONTS = [
    ('Space Grotesk', 'space-grotesk.woff2', '300 700', 'normal'),
    ('Inter', 'inter.woff2', '100 900', 'normal'),
    ('JetBrains Mono', 'jetbrains-mono.woff2', '100 800', 'normal'),
    ('Instrument Serif', 'instrument-serif-italic.woff2', '400', 'italic'),
]
NOTES_RE = re.compile(r'^\s*(?:notes|catatan|speaker notes|catatan pembicara)\s*:\s*(.*)$', re.I)
COLOR_RE = re.compile(r'^#(?:[0-9a-fA-F]{3}){1,2}$')
SVG_PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4M10.5 8l3.5 2-3.5 2z"/></svg>'
SVG_EXT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5H5V6h5"/></svg>'


# ---------------------------------------------------------------- shared helpers

def read(name):
    return (HERE / name).read_text(encoding='utf-8')


def strings(lang):
    data = json.loads(read('strings.json'))
    base = dict(data['en'])
    base.update(data.get(lang, {}))
    return base


def font_css():
    out = ['/* Fonts: Space Grotesk, Inter, JetBrains Mono, Instrument Serif. Copyright their project authors. SIL Open Font License 1.1, https://openfontlicense.org */']
    for fam, f, w, style in FONTS:
        p = HERE / 'fonts' / f
        if not p.exists():
            continue
        b64 = base64.b64encode(p.read_bytes()).decode()
        out.append(f'@font-face{{font-family:"{fam}";src:url(data:font/woff2;base64,{b64}) format("woff2");'
                   f'font-weight:{w};font-style:{style};font-display:swap}}')
    return '\n'.join(out)


def js_json(obj):
    return json.dumps(obj, ensure_ascii=False).replace('</', '<\\/')


def color(v, default):
    v = (v or '').strip()
    return v if COLOR_RE.match(v) else default


class Assets:
    """Embeds local images as data URIs, relative to the source file."""

    def __init__(self, root, warnings, limit_mb=12):
        self.root, self.warnings, self.cache, self.total, self.limit = root, warnings, {}, 0, limit_mb * 1024 * 1024
        self.remote = set()

    def __call__(self, src):
        if src in self.cache:
            return self.cache[src]
        if re.match(r'^(data:|https?:|//|#|mailto:)', src):
            if re.match(r'^(https?:|//)', src) and src not in self.remote:
                self.remote.add(src)
                self.warnings.append(f'image loads from the internet, so it will not show offline: {src}')
            self.cache[src] = src
            return src
        p = (self.root / src.split('?')[0].split('#')[0]).resolve()
        if not p.is_file():
            self.warnings.append(f'image not found: {src}')
            self.cache[src] = src
            return src
        data = p.read_bytes()
        self.total += len(data)
        if self.total > self.limit:
            self.warnings.append(f'embedded images are over {self.limit // 1048576} MB; the file will be heavy ({src})')
        mime = mimetypes.guess_type(p.name)[0] or 'application/octet-stream'
        if p.suffix.lower() == '.svg':
            mime = 'image/svg+xml'
        uri = f'data:{mime};base64,{base64.b64encode(data).decode()}'
        self.cache[src] = uri
        return uri


def fill(template, T):
    def rep(m):
        v = T.get(m.group(1), m.group(1))
        return v if isinstance(v, str) else m.group(1)
    return re.sub(r'\{\{t:([\w]+)\}\}', rep, template)


def deck_id(meta, title):
    seed = str(meta.get('id') or title)
    return md.slugify(seed)[:40] + '-' + hashlib.sha1(seed.encode()).hexdigest()[:6]


def split_outside_fences(lines):
    """Yield (line, in_fence) pairs."""
    fence = None
    for l in lines:
        fm = md.FENCE.match(l)
        if fm:
            mark = fm.group(2)[0]
            fence = mark if fence is None else (None if fence == mark else fence)
            yield l, True
            continue
        yield l, fence is not None


BANNED = ['revolutionary', 'revolutionize', 'seamless', 'seamlessly', 'game-changer', 'game changer', 'cutting-edge', 'unlock',
          'empower', 'leverage', 'elevate', 'delve', 'robust', 'synergy', 'next-level', 'effortless', 'supercharge',
          'fast-paced world', 'revolusioner', 'mulus', 'memberdayakan', 'era digital', 'tak tertandingi', 'solusi terbaik']
SECRET_RES = [
    (re.compile(r'(?i)\b(password|passwd|pwd|secret|token|api[_-]?key|client[_-]?secret)\b\s*[:=]\s*["\']?(?!\(?secret\)?|<|\$\{|\*|x{3,}|your|example|changeme)[^\s"\'`|]{6,}'), 'a value that looks like a secret'),
    (re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----'), 'a private key'),
    (re.compile(r'\b[a-z][\w+.-]*://[^\s:/@]+:[^\s@/]+@'), 'a URL with a password in it'),
    (re.compile(r'\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b'), 'an internal IP address'),
    (re.compile(r'\b(?:ghp|gho|github_pat|sk|xox[abpr])[-_][A-Za-z0-9_-]{16,}'), 'an access token'),
]


def lint(text, warnings):
    """Style and safety checks on the Markdown source. Warnings only; the build still succeeds."""
    body = re.sub(r'```.*?```', lambda m: '' if not any(r.search(m.group(0)) for r, _ in SECRET_RES) else m.group(0), text, flags=re.S)
    if '\u2014' in text:
        n = text.count('\u2014')
        warnings.append(f'{n} em dash(es) found; use a comma, colon or period instead')
    low = body.lower()
    hits = sorted({w for w in BANNED if re.search(r'(?<![\w-])' + re.escape(w) + r'(?![\w-])', low)})
    if hits:
        warnings.append('hype words found: ' + ', '.join(hits) + '. Say concretely what it does instead.')
    for rx, what in SECRET_RES:
        for m in rx.finditer(text):
            line = text.count('\n', 0, m.start()) + 1
            warnings.append(f'line {line}: {what}: "{m.group(0)[:40]}". Remove it or replace with a placeholder unless the person approved it.')


# ---------------------------------------------------------------- deck

class Slide:
    def __init__(self, title, attrs):
        self.title, self.attrs, self.lines = title, attrs, []
        self.kind = attrs.get('kind', '')
        self.sec = None
        self.part = None


def parse_deck(body):
    """Split markdown into parts, sections and slides."""
    items = []  # ('part', title, attrs, lines) | ('section', name, color) | ('slide', Slide)
    cur = None
    for line, fenced in split_outside_fences(body.split('\n')):
        if not fenced:
            m = re.match(r'^(#{1,2})\s+(.*?)\s*$', line)
            sm = re.match(r'^@section\s+(.+?)\s*(#[0-9a-fA-F]{3,6})?\s*$', line.strip())
            if m:
                title, attrs = md.split_attrs(m.group(2))
                if m.group(1) == '#':
                    cur = ['part', title, attrs, []]
                    items.append(cur)
                else:
                    s = Slide(title, attrs)
                    items.append(['slide', s])
                    cur = s
                continue
            if sm:
                items.append(['section', sm.group(1).strip(), sm.group(2)])
                cur = None
                continue
        if isinstance(cur, Slide):
            cur.lines.append(line)
        elif isinstance(cur, list):
            cur[3].append(line)
    return items


def split_slide_body(lines):
    """-> (lede_lines, body_lines, notes_lines)."""
    notes, body = [], []
    in_notes = False
    for line, fenced in split_outside_fences(lines):
        if not fenced and not in_notes:
            m = NOTES_RE.match(line)
            if m:
                in_notes = True
                if m.group(1).strip():
                    notes.append(m.group(1))
                continue
        (notes if in_notes else body).append(line)
    lede = []
    k = 0
    while k < len(body) and not body[k].strip():
        k += 1
    if k < len(body) and body[k].lstrip().startswith('>'):
        while k < len(body) and body[k].lstrip().startswith('>'):
            lede.append(re.sub(r'^\s*> ?', '', body[k]))
            k += 1
        body = body[k:]
    return lede, body, notes


def density(slide_html, title, n, warnings):
    if 'class="dtab"' in slide_html:
        return
    txt = md.plain(slide_html)
    li = slide_html.count('<li')
    rows = slide_html.count('<tr')
    code = sum(c.count('\n') + 1 for c in re.findall(r'<pre class="cd"[^>]*><code>(.*?)</code></pre>', slide_html, re.S))
    why = []
    if len(txt) > 1100:
        why.append(f'{len(txt)} characters')
    if li > 12:
        why.append(f'{li} list items')
    if rows > 14:
        why.append(f'{rows} table rows')
    if code > 24:
        why.append(f'{code} code lines')
    if why:
        warnings.append(f'slide {n} "{md.plain(title)}" is dense ({", ".join(why)}); it will scroll. Consider splitting it.')


def build_deck(src, out=None):
    src = Path(src).resolve()
    text = src.read_text(encoding='utf-8')
    meta, body = md.front_matter(text)
    lang = str(meta.get('lang', 'en')).lower()
    T = strings(lang)
    warnings = []
    lint(text, warnings)
    assets = Assets(src.parent, warnings)
    ctx = md.Ctx(asset=assets, strings=T)
    title = str(meta.get('title') or src.stem.replace('-', ' ').title())
    title_plain = md.plain(md.inline(title, ctx))
    accent = color(str(meta.get('accent', '')), PALETTE[0])
    demo_url = str(meta.get('demo_url') or '').strip()
    used_demo = [False]

    def demo_html(path, label):
        used_demo[0] = True
        lab = md.inline(label, ctx) if label else T['live']
        return (f'<button class="go" type="button" data-demo="{md.esc(path)}">{SVG_PLAY}<span>{lab}</span>'
                f'<small>{md.esc(path)}</small></button>')
    ctx.demo_html = demo_html

    items = parse_deck(body)
    # resolve sections, colors and parts
    palette = [accent] + [c for c in PALETTE if c.lower() != accent.lower()]
    pal_i = [0]

    def next_color():
        c = palette[pal_i[0] % len(palette)]
        pal_i[0] += 1
        return c

    sections = []   # dicts: name, color, part, first
    parts = []      # dicts: title, color, attrs, lines, first, sections
    slides = []     # final list of dicts: kind, html, title, sec(index)
    cur_sec, cur_part = None, None

    def new_section(name, col, part):
        sec = {'name': name, 'color': col, 'part': part, 'first': None, 'count': 0}
        sections.append(sec)
        if part is not None:
            parts[part]['sections'].append(len(sections) - 1)
        return len(sections) - 1

    content = []  # ('part', idx) | ('slide', Slide)
    for it in items:
        if it[0] == 'part':
            _, ptitle, pattrs, plines = it
            col = color(pattrs.get('color', ''), '') or next_color()
            parts.append({'title': ptitle, 'color': col, 'attrs': pattrs, 'lines': plines, 'first': None, 'sections': []})
            cur_part = len(parts) - 1
            cur_sec = new_section(ptitle, col, cur_part)
            sections[cur_sec]['implicit'] = True
            content.append(('part', cur_part))
        elif it[0] == 'section':
            col = color(it[2] or '', '') or (parts[cur_part]['color'] if cur_part is not None and not any(
                not sections[s].get('implicit') for s in parts[cur_part]['sections']) else next_color())
            cur_sec = new_section(it[1], col, cur_part)
        else:
            s = it[1]
            if cur_sec is None:
                cur_sec = new_section(title_plain, accent, None)
                sections[cur_sec]['implicit'] = True
            s.sec, s.part = cur_sec, cur_part
            content.append(('slide', s))

    # drop implicit part sections that got replaced by explicit ones before any slide
    for p in parts:
        p['sections'] = [i for i in p['sections'] if not (sections[i].get('implicit') and not any(
            c[0] == 'slide' and c[1].sec == i for c in content))] or p['sections'][:1]

    opening = {'name': T['opening'], 'color': accent, 'part': None, 'first': 0, 'count': 0}
    out_slides = []

    def add(kind, html_, title_, sec_name, sec_color, sec_key, notes='', extra_cls=''):
        out_slides.append({'kind': kind, 'html': html_, 'title': md.plain(md.inline(title_, ctx)), 'raw': title_, 'secname': sec_name,
                           'acc': sec_color, 'seckey': sec_key, 'notes': notes, 'cls': extra_cls})

    total_placeholder = '\x00TOTAL\x00'

    def footer(n_placeholder, src_attr=None, src_label=None, light=False):
        srcx = ''
        if src_attr:
            lab = md.inline(src_label, ctx) if src_label else T['source']
            srcx = (f'<a class="src" href="{md.esc(src_attr)}" target="_blank" rel="noopener">{SVG_EXT}<span>{lab}</span></a>')
        foot = md.esc(str(meta.get('footer') or title_plain))
        return f'<div class="ft"><span>{foot}</span>{srcx}<span class="pg">{n_placeholder}</span></div>'

    # cover
    if meta.get('cover', True) is not False:
        kick = md.inline(str(meta.get('kicker', '')), ctx)
        sub = md.parse(str(meta.get('subtitle', '')), ctx) if meta.get('subtitle') else ''
        bits = [md.inline(str(meta[k]), ctx) for k in ('author', 'date', 'event') if meta.get(k)]
        metax = ''.join(f'<span>{b}</span>' for b in bits)
        h = (f'<div class="paper" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="wrap">'
             f'{f"<div class=k>{kick}</div>" if kick else ""}<h1>{md.inline(title, ctx)}</h1>'
             f'{f"<div class=sub>{sub}</div>" if sub else ""}{f"<div class=meta>{metax}</div>" if metax else ""}</div>')
        add('cover', h, title, T['opening'], accent, 'open', md.parse(str(meta.get('cover_notes', '')), ctx), 'cover')

    guide_at = len(out_slides) if meta.get('guide', True) is not False else None
    toc_at = None
    if meta.get('toc', True) is not False:
        groups = parts if parts else [s for s in sections if s['count'] >= 0]
        if len(groups) >= 2:
            toc_at = len(out_slides) + (1 if guide_at is not None else 0)

    reserved = (1 if guide_at is not None else 0) + (1 if toc_at is not None else 0)
    base_index = len(out_slides) + reserved

    # first pass: assign numbers so dividers/TOC can link
    n = base_index
    for kind, obj in content:
        if kind == 'part':
            parts[obj]['first'] = n
        else:
            sec = sections[obj.sec]
            if sec['first'] is None:
                sec['first'] = n
            sec['count'] += 1
        n += 1
    for p in parts:
        if p['first'] is None:
            p['first'] = base_index

    # guide
    if guide_at is not None:
        demo_on_guess = bool(demo_url) or meta.get('demo') is True or ('@demo' in body) or ('demo=' in body)
        nav = ''.join(f'<li>{md.inline(x, ctx)}</li>' for x in T['guide_nav_items'])
        tools = ''.join(f'<li>{md.inline(x, ctx)}</li>' for x in T['guide_tools_items'])
        if demo_on_guess:
            tools += f'<li>{md.inline(T["guide_demo"], ctx)}</li>'
        h = (f'<div class="cols" style="--c:1fr 1fr"><div class="col"><h3>{T["guide_nav"]}</h3><ul class="ls">{nav}</ul></div>'
             f'<div class="col"><h3>{T["guide_tools"]}</h3><ul class="ls">{tools}</ul></div></div>'
             f'<div class="note info"><b>{T["camera"]}</b><p>{md.inline(T["guide_cam_note"], ctx)}</p></div>')
        add('std', h, T['guide_title'], T['opening'], accent, 'open', '', 'sm')
        out_slides[-1]['eyebrow'] = T['opening']

    # toc
    if toc_at is not None:
        groups = []
        if parts:
            for k, p in enumerate(parts):
                rows = []
                secs = [sections[i] for i in p['sections'] if sections[i]['count']]
                if len(secs) > 1:
                    rows = [(s['name'], s['first'], s['color']) for s in secs]
                else:
                    sl = [o for kind, o in content if kind == 'slide' and o.part == k][:6]
                    num = p['first'] + 1
                    nums = {id(o): i for i, (kd, o) in enumerate(content)}
                    rows = [(o.title, base_index + nums[id(o)], p['color']) for o in sl]
                count = sum(1 for kind, o in content if kind == 'slide' and o.part == k) + 1
                groups.append((p['title'], p['first'], p['color'], count, rows))
        else:
            for s in sections:
                if s['count']:
                    groups.append((s['name'], s['first'], s['color'], s['count'], []))
        cols = 3 if len(groups) >= 5 else 2
        gh = []
        for gt, first, col, count, rows in groups:
            r = ''.join(f'<a class="row" href="#slide-{num + 1}" style="--c:{c}"><i></i><em>{md.inline(nm, ctx)}</em>'
                        f'<span>{num + 1}</span></a>' for nm, num, c in rows)
            gh.append(f'<div><h3 style="color:{col}"><a href="#slide-{first + 1}">{md.inline(gt, ctx)}</a>'
                      f'<span>{count} {T["slides"]}</span></h3>{r}</div>')
        h = f'<div class="toc" style="--tc:{cols}">' + ''.join(gh) + '</div>'
        add('std', h, T['contents'], T['opening'], accent, 'open', '')
        out_slides[-1]['eyebrow'] = T['opening']

    # content
    for kind, obj in content:
        if kind == 'part':
            p = parts[obj]
            k = obj
            sub_lines = [l for l in p['lines']]
            sub = md.parse(sub_lines, ctx) if any(l.strip() for l in sub_lines) else ''
            secs = [sections[i] for i in p['sections'] if sections[i]['count']]
            if len(secs) > 1:
                chips = ''.join(f'<a href="#slide-{s["first"] + 1}">{md.inline(s["name"], ctx)} <span>{s["count"]}</span></a>' for s in secs)
            else:
                nums = {id(o): i for i, (kd, o) in enumerate(content)}
                sl = [o for kd, o in content if kd == 'slide' and o.part == k]
                chips = ''.join(f'<a href="#slide-{base_index + nums[id(o)] + 1}">{md.inline(o.title, ctx)}</a>' for o in sl[:8])
            label = f'{T["part"]} {obj + 1}'
            h = (f'<div class="wrap"><div class="k">{label}</div><h1>{md.inline(p["title"], ctx)}</h1>'
                 f'{f"<div class=sub>{sub}</div>" if sub else ""}{f"<div class=secs>{chips}</div>" if chips else ""}</div>')
            add('div', h, p['title'], p['title'], p['color'], f's{p["sections"][0]}' if p['sections'] else f'p{obj}', '', 'div')
            continue
        s = obj
        sec = sections[s.sec]
        lede_l, body_l, notes_l = split_slide_body(s.lines)
        notes = md.parse(notes_l, ctx) if any(l.strip() for l in notes_l) else ''
        a = s.attrs
        if s.kind in ('cover', 'end'):
            sub = md.parse(lede_l + [''] + body_l, ctx) if any(l.strip() for l in lede_l + body_l) else ''
            kick = md.inline(a.get('kicker', ''), ctx)
            h = (f'<div class="paper" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="wrap">'
                 f'{f"<div class=k>{kick}</div>" if kick else ""}<h1>{md.inline(s.title, ctx)}</h1>'
                 f'{f"<div class=sub>{sub}</div>" if sub else ""}</div>')
            add(s.kind, h, s.title, sec['name'], color(a.get('color', ''), sec['color']), f's{s.sec}', notes, s.kind)
            continue
        lede = f'<div class="lede">{md.parse(lede_l, ctx)}</div>' if any(l.strip() for l in lede_l) else ''
        bodyh = md.parse(body_l, ctx)
        if s.kind == 'statement':
            bodyh = f'<div class="statement">{bodyh}</div>'
        extra = []
        if a.get('demo'):
            extra.append(demo_html(a['demo'], a.get('demo-label')))
        item = {'lede': lede, 'body': bodyh, 'extra': ''.join(extra), 'src': a.get('src'), 'srclabel': a.get('src-label')}
        cls = ' '.join(x for x in [('statement-slide' if s.kind == 'statement' else ''), ('sm' if s.kind == 'sm' else ''), a.get('class', '')] if x)
        add('std', item, s.title, sec['name'], color(a.get('color', ''), sec['color']), f's{s.sec}', notes, cls)
        out_slides[-1]['part'] = parts[s.part]['title'] if s.part is not None else ''

    demo_on = bool(demo_url) or used_demo[0] or meta.get('demo') is True
    if meta.get('demo') is False:
        demo_on = False

    # render
    total = len(out_slides)
    html_slides = []
    for i, sl in enumerate(out_slides):
        n = i + 1
        pg = f'{n} / {total}'
        cls = ('slide ' + sl['cls']).strip()
        attrs = (f'class="{md.esc(cls)}" id="slide-{n}" data-acc="{sl["acc"]}" data-title="{md.esc(sl["title"])}" '
                 f'data-sec="{sl["seckey"]}" data-secname="{md.esc(md.plain(sl["secname"]))}" style="--acc:{sl["acc"]}" '
                 f'aria-roledescription="slide" aria-label="{n} / {total}"')
        notes = f'<aside class="sn">{sl["notes"]}</aside>' if sl['notes'] else ''
        if sl['kind'] in ('cover', 'end', 'div'):
            ft = footer(pg) if sl['kind'] == 'div' else ''
            html_slides.append(f'<section {attrs}>{sl["html"]}{ft}{notes}</section>')
            continue
        if isinstance(sl['html'], dict):
            it = sl['html']
            lede, bodyh, extra, srca, srcl = it['lede'], it['body'], it['extra'], it['src'], it['srclabel']
        else:
            lede, bodyh, extra, srca, srcl = '', sl['html'], '', None, None
        chip = md.inline(sl['secname'], ctx)
        part = sl.get('part', '')
        partx = f'<span>{md.inline(part, ctx)}</span>' if part and md.plain(part) != md.plain(sl['secname']) else ''
        eb = f'<div class="eb"><span class="chip">{chip}</span>{partx}{extra}</div>'
        hd = f'<div class="hd">{eb}<h2 class="t">{md.inline(out_title(sl), ctx)}</h2>{lede}</div>'
        bd = f'<div class="bd"><div class="in">{bodyh}</div></div>' if bodyh.strip() else '<div class="bd"><div class="in"></div></div>'
        more = f'<div class="more">{T["scroll_more"]}</div>'
        density(bodyh, sl['title'], n, warnings)
        html_slides.append(f'<section {attrs}>{hd}{bd}{more}{footer(pg, srca, srcl)}{notes}</section>')

    cfg = {'id': deck_id(meta, title_plain), 'title': title_plain, 'demo': demo_url, 'demoPath': str(meta.get('demo_path') or '/'),
           'demoOn': demo_on, 'home': meta.get('home', None),
           'T': {k: v for k, v in T.items() if isinstance(v, str)}}
    chrome = fill(read('deck_chrome.tpl'), T)
    theme = 'night' if str(meta.get('theme', '')).lower() in ('night', 'dark') else 'paper'
    page = f'''<!doctype html>
<html lang="{md.esc(lang)}" data-theme="{theme}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="generator" content="html-kit">
<title>{md.esc(title_plain)}</title>
<style>
{font_css()}
{read('deck.css')}
:root{{--acc:{accent}}}
</style>
</head>
<body>
<div id="prog"></div>
<main id="stage" aria-live="polite">
{chr(10).join(html_slides)}
</main>
{chrome}
<script id="hk-cfg" type="application/json">{js_json(cfg)}</script>
<script>
{read('deck.js')}
</script>
</body>
</html>
'''
    out = Path(out).resolve() if out else src.with_suffix('.html')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding='utf-8')
    return report('deck', out, f'{total} slides', warnings)


def out_title(sl):
    return sl.get('raw') or sl['title']


# ---------------------------------------------------------------- docs

def parse_docs(body):
    """-> (intro_lines, groups). groups: [{'title','attrs','desc','pages':[{'title','attrs','lines'}]}]"""
    intro, groups = [], []
    cur_g, cur_p = None, None
    for line, fenced in split_outside_fences(body.split('\n')):
        if not fenced:
            m = re.match(r'^(#{1,2})\s+(.*?)\s*$', line)
            if m:
                title, attrs = md.split_attrs(m.group(2))
                if m.group(1) == '#':
                    cur_g = {'title': title, 'attrs': attrs, 'desc': [], 'pages': []}
                    groups.append(cur_g)
                    cur_p = None
                else:
                    if cur_g is None:
                        cur_g = {'title': '', 'attrs': {}, 'desc': [], 'pages': []}
                        groups.append(cur_g)
                    cur_p = {'title': title, 'attrs': attrs, 'lines': []}
                    cur_g['pages'].append(cur_p)
                continue
        if cur_p is not None:
            cur_p['lines'].append(line)
        elif cur_g is not None:
            cur_g['desc'].append(line)
        else:
            intro.append(line)
    return intro, groups


def build_docs(src, out=None):
    src = Path(src).resolve()
    text = src.read_text(encoding='utf-8')
    meta, body = md.front_matter(text)
    lang = str(meta.get('lang', 'en')).lower()
    T = strings(lang)
    warnings = []
    lint(text, warnings)
    ctx = md.Ctx(asset=Assets(src.parent, warnings), strings=T)
    title = str(meta.get('title') or src.stem.replace('-', ' ').title())
    title_plain = md.plain(md.inline(title, ctx))
    accent = color(str(meta.get('accent', '')), PALETTE[0])
    intro, groups = parse_docs(body)
    used = {'home'}

    def uid(base):
        b = md.slugify(base)[:60] or 'page'
        u, k = b, 2
        while u in used:
            u, k = f'{b}-{k}', k + 1
        used.add(u)
        return u

    pages = []  # flat list
    index = []
    for gi, g in enumerate(groups):
        g['color'] = color(g['attrs'].get('color', ''), PALETTE[gi % len(PALETTE)] if gi else accent)
        g['id'] = uid('g-' + (g['title'] or 'docs'))
        for p in g['pages']:
            p['id'] = uid(p['attrs'].get('id') or p['title'])
            p['group'] = g
            pages.append(p)

    if not pages:
        warnings.append('no pages found: use "## Page title" headings (optionally grouped under "# Group").')

    for p in pages:
        secs = []
        sec_used = set()

        def heading_html(level, text, p=p, secs=secs, sec_used=sec_used):
            t, a = md.split_attrs(text)
            base = a.get('id') or md.slugify(md.plain(md.inline(t, ctx)))
            sid, k = base, 2
            while sid in sec_used:
                sid, k = f'{base}-{k}', k + 1
            sec_used.add(sid)
            full = f'{p["id"]}--{sid}'
            tag = {3: 'h2', 4: 'h3'}.get(level, 'h4' if level > 4 else 'h2')
            inner = md.inline(t, ctx)
            if tag in ('h2', 'h3'):
                secs.append((tag, full, md.plain(inner)))
            return (f'<{tag} id="{full}" class="sec">{inner}<a class="hl" href="#{full}" '
                    f'aria-label="{md.esc(T["docs_copy_link"])}" title="{md.esc(T["docs_copy_link"])}">#</a></{tag}>')
        ctx.heading_html = heading_html
        p['html'] = md.parse(p['lines'], ctx)
        ctx.heading_html = None
        p['secs'] = secs
        # search entries: page intro + each section
        chunks = re.split(r'(?=<h[234] id="[^"]+" class="sec">)', p['html'])
        for ch in chunks:
            hm = re.match(r'<h[234] id="([^"]+)" class="sec">(.*?)<a class="hl"[^>]*>#</a></h[234]>', ch, re.S)
            if hm:
                sid, st = hm.group(1), md.plain(hm.group(2))
                body_txt = md.plain(ch[hm.end():])
            else:
                sid, st, body_txt = p['id'], md.plain(md.inline(p['title'], ctx)), md.plain(ch)
            index.append({'h': sid, 't': st, 'p': md.plain(md.inline(p['title'], ctx)),
                          'g': md.plain(md.inline(p['group']['title'], ctx)) if p['group']['title'] else '',
                          'x': body_txt[:1200]})

    # sidebar
    side = [f'<a class="nl home" href="#home" data-p="home"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11l9-7 9 7M5 10v10h5v-6h4v6h5V10"/></svg>{T["docs_home"]}</a>']
    for g in groups:
        links = ''.join(f'<li><a class="nl" href="#{p["id"]}" data-p="{p["id"]}">{md.inline(p["title"], ctx)}</a><ul class="subs"></ul></li>' for p in g['pages'])
        head = f'<h6 style="--gc:{g["color"]}"><i></i>{md.inline(g["title"], ctx)}</h6>' if g['title'] else ''
        side.append(f'<div class="grp">{head}<ul>{links}</ul></div>')

    # pages
    arts = []
    order = [('home', title_plain)] + [(p['id'], md.plain(md.inline(p['title'], ctx))) for p in pages]
    for k, p in enumerate(pages):
        prev_ = order[k]
        next_ = order[k + 2] if k + 2 < len(order) else None
        nav = (f'<nav class="pn"><a class="prev" href="#{prev_[0]}"><small>{T["docs_prev"]}</small><b>{md.esc(prev_[1])}</b></a>'
               + (f'<a class="next" href="#{next_[0]}"><small>{T["docs_next"]}</small><b>{md.esc(next_[1])}</b></a>' if next_ else '<span></span>')
               + '</nav>')
        crumb = f'<div class="crumb" style="--gc:{p["group"]["color"]}"><i></i>{md.inline(p["group"]["title"], ctx)}</div>' if p['group']['title'] else ''
        lede_html = ''
        if p['attrs'].get('lede'):
            lede_html = f'<p class="plede">{md.inline(p["attrs"]["lede"], ctx)}</p>'
        arts.append(f'<article class="page" id="{p["id"]}" data-title="{md.esc(order[k + 1][1])}" hidden>{crumb}'
                    f'<h1 class="pt">{md.inline(p["title"], ctx)}</h1>{lede_html}<div class="prose">{p["html"]}</div>{nav}</article>')

    # home
    first = pages[0]['id'] if pages else 'home'
    metabits = []
    if meta.get('version'):
        metabits.append(f'<span>{T["docs_version"]} <b>{md.esc(str(meta["version"]))}</b></span>')
    if meta.get('updated'):
        metabits.append(f'<span>{T["docs_updated"]} <b>{md.esc(str(meta["updated"]))}</b></span>')
    if meta.get('author'):
        metabits.append(f'<span>{md.inline(str(meta["author"]), ctx)}</span>')
    metabits.append(f'<span><b>{len(pages)}</b> {T["docs_pages"]}</span>')
    deck = str(meta.get('presentation') or '').strip()
    deckcard = ''
    if deck:
        deckcard = (f'<a class="deckcard" href="{md.esc(deck)}" target="_blank" rel="noopener"><span class="di">{SVG_PLAY}</span>'
                    f'<span><b>{T["docs_open_deck"]}</b><small>{T["docs_deck_sub"]}</small></span>{SVG_EXT}</a>')
    cards = []
    for g in groups:
        if not g['pages']:
            continue
        desc = md.parse(g['desc'], ctx) if any(l.strip() for l in g['desc']) else ''
        lis = ''.join(f'<li><a href="#{p["id"]}">{md.inline(p["title"], ctx)}</a></li>' for p in g['pages'][:7])
        more = f'<li class="mm">+{len(g["pages"]) - 7}</li>' if len(g['pages']) > 7 else ''
        icon = f'<span class="gi">{md.esc(g["attrs"]["icon"])}</span>' if g['attrs'].get('icon') else '<span class="gi dot"></span>'
        gt = md.inline(g['title'], ctx) if g['title'] else title_plain
        cards.append(f'<div class="gcard" style="--gc:{g["color"]}">{icon}<h3><a href="#{g["pages"][0]["id"]}">{gt}</a></h3>'
                     f'<div class="gd">{desc}</div><ul>{lis}{more}</ul></div>')
    kick = md.inline(str(meta.get('kicker', '')), ctx)
    sub = md.inline(str(meta.get('subtitle', '')), ctx)
    intro_html = md.parse(intro, ctx) if any(l.strip() for l in intro) else ''
    home = (f'<article class="page home" id="home" data-title="{md.esc(title_plain)}" hidden><header class="hero">'
            f'{f"<div class=hk>{kick}</div>" if kick else ""}<h1>{md.inline(title, ctx)}</h1>'
            f'{f"<p class=hs>{sub}</p>" if sub else ""}<div class="hm">{"".join(metabits)}</div>'
            f'<div class="hc"><a class="btn pri" href="#{first}">{T["docs_start"]}</a>'
            f'<button class="btn" type="button" data-search>{T["docs_search"]} <kbd>Ctrl K</kbd></button></div></header>'
            f'{deckcard}{f"<div class=prose>{intro_html}</div>" if intro_html else ""}<div class="gcards">{"".join(cards)}</div></article>')

    cfg = {'id': deck_id(meta, title_plain), 'title': title_plain, 'theme': str(meta.get('theme', 'auto')).lower(),
           'T': {k: v for k, v in T.items() if isinstance(v, str) and (k.startswith('docs_') or k in ('copy', 'copied', 'rows_of', 'press_ctrl_c'))}}
    theme_attr = 'night' if cfg['theme'] in ('night', 'dark') else 'paper'
    deck_btn = (f'<a class="ib" href="{md.esc(deck)}" target="_blank" rel="noopener" title="{T["docs_open_deck"]}" aria-label="{T["docs_open_deck"]}">{SVG_PLAY}</a>' if deck else '')
    page = f'''<!doctype html>
<html lang="{md.esc(lang)}" data-theme="{theme_attr}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="generator" content="html-kit">
<title>{md.esc(title_plain)}</title>
<script>try{{var t=localStorage.getItem('hk.{cfg["id"]}.theme');var d=document.documentElement;if(t)d.dataset.theme=t;else if('{cfg["theme"]}'==='auto'&&matchMedia('(prefers-color-scheme: dark)').matches)d.dataset.theme='night'}}catch(e){{}}</script>
<style>
{font_css()}
{read('docs.css')}
:root{{--acc:{accent}}}
</style>
</head>
<body>
<a class="skip" href="#main">{T["docs_top"]}</a>
<header class="top">
  <button class="ib menu" type="button" aria-label="{T["docs_menu"]}" aria-expanded="false"><svg viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  <a class="brand" href="#home"><i></i><span>{md.esc(title_plain)}</span>{f"<small>{md.esc(str(meta['version']))}</small>" if meta.get('version') else ""}</a>
  <button class="sbtn" type="button" data-search><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><span>{T["docs_search"]}</span><kbd>Ctrl K</kbd></button>
  <span class="sp"></span>
  {deck_btn}
  <button class="ib" type="button" id="theme" aria-label="{T["docs_theme"]}" title="{T["docs_theme"]}"><svg viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg></button>
  <button class="ib" type="button" id="print" aria-label="{T["docs_print"]}" title="{T["docs_print"]}"><svg viewBox="0 0 24 24"><path d="M7 9V3h10v6M7 17H4v-7h16v7h-3M7 14h10v7H7z"/></svg></button>
</header>
<div class="layout">
  <nav class="side" aria-label="{T["docs_pages"]}">{"".join(side)}</nav>
  <main id="main" tabindex="-1">{home}{"".join(arts)}<footer class="foot">{md.esc(title_plain)}{f" &middot; {T['docs_version']} {md.esc(str(meta['version']))}" if meta.get('version') else ""}{f" &middot; {T['docs_updated']} {md.esc(str(meta['updated']))}" if meta.get('updated') else ""}</footer></main>
  <aside class="rail" aria-label="{T["docs_onpage"]}"><h6>{T["docs_onpage"]}</h6><nav id="toc"></nav><a class="totop" href="#">{T["docs_top"]} &uarr;</a></aside>
</div>
<div class="scrim"></div>
<div class="pal" role="dialog" aria-modal="true" aria-label="{T["docs_search"]}" hidden><div class="pbox">
  <div class="pin"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input type="search" id="q" placeholder="{T["docs_search_ph"]}" autocomplete="off" spellcheck="false"><kbd>Esc</kbd></div>
  <ul id="res" role="listbox"></ul>
</div></div>
<div id="toast" role="status"></div>
<script id="hk-cfg" type="application/json">{js_json(cfg)}</script>
<script id="hk-idx" type="application/json">{js_json(index)}</script>
<script>
{read('docs.js')}
</script>
</body>
</html>
'''
    out = Path(out).resolve() if out else src.with_suffix('.html')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding='utf-8')
    secs = sum(len(p['secs']) for p in pages)
    return report('docs', out, f'{len(pages)} pages, {secs} sections, {len(groups)} groups', warnings)


# ---------------------------------------------------------------- cli

def report(kind, out, summary, warnings):
    size = out.stat().st_size
    print(f'built {kind}: {out}')
    print(f'  {summary}, {size / 1024:.0f} KB')
    seen = set()
    for w in warnings:
        if w not in seen:
            seen.add(w)
            print(f'  warning: {w}')
    if not warnings:
        print('  no warnings')
    return out


def serve(path, port):
    import functools
    import http.server
    import socketserver
    p = Path(path).resolve()
    if not p.exists():
        sys.exit(f'not found: {p}')
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(p.parent))

    class Quiet(handler.func):
        def log_message(self, *a):
            pass
    socketserver.TCPServer.allow_reuse_address = True
    for k in range(20):
        try:
            httpd = socketserver.TCPServer(('127.0.0.1', port + k), functools.partial(Quiet, directory=str(p.parent)))
            break
        except OSError:
            continue
    else:
        sys.exit('no free port')
    url = f'http://127.0.0.1:{httpd.server_address[1]}/{p.name}'
    print(f'serving {p}\n  open {url}\n  (localhost counts as a secure origin, so the camera works). Ctrl+C to stop.')
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass


def new(kind, path):
    srcs = {'deck': 'sample-deck.md', 'docs': 'sample-docs.md'}
    ex = None
    for base in (HERE.parent / 'examples', HERE.parent / 'references' / 'examples'):
        if (base / srcs[kind]).exists():
            ex = base / srcs[kind]
            break
    p = Path(path).resolve()
    if p.exists():
        sys.exit(f'already exists: {p}')
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(ex.read_text(encoding='utf-8') if ex else f'---\ntitle: New {kind}\nlang: en\n---\n\n## First page\n\nWrite here.\n', encoding='utf-8')
    print(f'created {p}')


def main(argv=None):
    ap = argparse.ArgumentParser(prog='htmlkit', description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    for k in ('deck', 'docs'):
        s = sub.add_parser(k)
        s.add_argument('src')
        s.add_argument('-o', '--out')
        s.add_argument('--open', action='store_true', help='open the result in the default browser')
    s = sub.add_parser('serve')
    s.add_argument('file')
    s.add_argument('--port', type=int, default=8765)
    s = sub.add_parser('new')
    s.add_argument('kind', choices=['deck', 'docs'])
    s.add_argument('path')
    a = ap.parse_args(argv)
    if a.cmd in ('deck', 'docs'):
        out = (build_deck if a.cmd == 'deck' else build_docs)(a.src, a.out)
        if a.open:
            webbrowser.open(out.as_uri())
    elif a.cmd == 'serve':
        serve(a.file, a.port)
    elif a.cmd == 'new':
        new(a.kind, a.path)


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except Exception:
            pass
    main()
