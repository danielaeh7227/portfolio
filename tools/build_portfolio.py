"""Build portfolio.html from tools/pages.json (pages extracted from the Keynote) and tools/meta.py.

Each Keynote page becomes a <section class="ps">. Inside it, every picture, rule, box and
text block is its own positioned component (.c), so it can animate in and out on its own
and move with the parallax.

Run from the repo root:  python3 tools/build_portfolio.py
"""
import html, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from meta import META  # noqa: E402

pages = json.load(open(os.path.join(HERE, 'pages.json'), encoding='utf-8'))
assert len(pages) == len(META), (len(pages), len(META))

LINKS = {  # words on the profile page that should be links
    'LinkedIn': 'https://www.linkedin.com/in/danielangmy/',
    'daniel_aeh@live.com': 'mailto:daniel_aeh@live.com',
    'Design Portfolio': 'https://drive.google.com/file/d/1QkedUbgaw17S46sV4WmhfuwYBc_LSUPr',
    'Video': 'https://vimeo.com/danielaeh',
    'Showcases': 'https://vimeo.com/danielaeh',
}

def esc(s):
    return html.escape(s, quote=True)

def text_html(t, links):
    s = esc(t)
    if not links:
        return s
    for k, v in LINKS.items():
        s = s.replace(esc(k), f'<a href="{esc(v)}" target="_blank" rel="noopener">{esc(k)}</a>')
    return s

def num(v):
    return ('%.1f' % v).rstrip('0').rstrip('.')

out = []
for page, (pid, title, mins, notes) in zip(pages, META):
    comps = []
    order = 0
    # pictures, back to front
    imgs = page['imgs']
    for k, im in enumerate(imgs):
        area = im['w'] * im['h'] / (1920 * 1080)
        d = 0.45 + 0.25 * k + (0.35 if area < 0.12 else 0)
        comps.append(
            f'  <div class="c pic" style="--x:{im["x"]};--y:{im["y"]};--w:{im["w"]};--h:{im["h"]};--d:{num(d)};--o:{order}">'
            f'<img class="in" src="assets/img/pf/{im["src"]}" width="{im["w"]}" height="{im["h"]}" alt="" decoding="async"></div>')
        order += 1
    # boxes and rules
    for r in page['rects']:
        kind = 'rule' if r['h'] <= 4 else 'box'
        comps.append(
            f'  <div class="c {kind}" style="--x:{num(r["x"])};--y:{num(r["y"])};--w:{num(r["w"])};--h:{num(r["h"])};--d:.6;--o:{order}">'
            f'<i class="in" style="background:{r["c"]}"></i></div>')
        order += 1
    # text, top to bottom
    for b in sorted(page['text'], key=lambda b: (b['y'], b['x'])):
        s = b['s']
        lh = b['pitch'] if b['pitch'] else round(s * 1.2, 1)
        top = b['y'] - (lh - s) / 2
        n = len(b['lines'])
        lines = []
        for j, (segs, ls, wl) in enumerate(zip(b['lines'], b['lsl'], b['wl'])):
            just = n > 2 and j < n - 1 and wl > 0.9 * b['w']
            cls = 'l' + (' j' if just else '')
            inner = ''.join(f'<b>{text_html(t, pid == "profile")}</b>' if bold else text_html(t, pid == 'profile')
                            for bold, t in segs)
            lines.append(f'<span class="{cls}" style="--ls:{num(ls)}" data-w="{num(wl)}">{inner}</span>')
        comps.append(
            f'  <div class="c txt" style="--x:{num(b["x"])};--y:{num(top)};--fs:{num(s)};--lh:{num(lh)};color:{b["c"]};--d:.6;--o:{min(order, 18)}">'
            f'<div class="in">{"".join(lines)}</div></div>')
        order += 1
    note_html = '\n'.join(f'    <p>{esc(p)}</p>' for p in notes)
    out.append(
        f'<section class="ps" data-id="{pid}" data-title="{esc(title)}" data-min="{num(mins)}" aria-label="{esc(title)}">\n'
        f'  <div class="bg"><img class="in" src="assets/img/pf/{page["bg"]}" alt="" decoding="async"></div>\n'
        + '\n'.join(comps) +
        f'\n  <div class="notes">\n{note_html}\n  </div>\n</section>')

tpl = open(os.path.join(HERE, 'portfolio.template.html'), encoding='utf-8').read()
open(os.path.join(HERE, '..', 'portfolio.html'), 'w', encoding='utf-8').write(tpl.replace('<!-- PAGES -->', '\n\n'.join(out)))
print('portfolio.html:', len(out), 'pages')
