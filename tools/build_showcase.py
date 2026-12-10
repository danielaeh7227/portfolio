"""Build showcase.html from tools/pages.json (pages extracted from the Keynote) and tools/meta.py.

Each Keynote page becomes a <section class="ps"> with two layers that animate in and out
as wholes: .back (page background and pictures) and .front (text, label boxes and rules),
which floats over the pictures and moves more with the parallax.

Run from the repo root:  python3 tools/build_showcase.py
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
    'Video Showcases': 'https://vimeo.com/danielaeh',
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
    back, front = [], []
    # Back layer: the page background and every picture
    back.append(f'    <img class="bg" src="assets/img/pf/{page["bg"]}" alt="" decoding="async">')
    for im in page['imgs']:
        back.append(
            f'    <img class="c pic" style="--x:{im["x"]};--y:{im["y"]};--w:{im["w"]};--h:{im["h"]}" '
            f'src="assets/img/pf/{im["src"]}" width="{im["w"]}" height="{im["h"]}" alt="" decoding="async">')
    # Front layer: label boxes, rules and text
    for r in page['rects']:
        kind = 'rule' if r['h'] <= 4 else 'box'
        front.append(
            f'    <i class="c {kind}" style="--x:{num(r["x"])};--y:{num(r["y"])};--w:{num(r["w"])};--h:{num(r["h"])};background:{r["c"]}"></i>')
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
        front.append(
            f'    <div class="c txt" style="--x:{num(b["x"])};--y:{num(top)};--fs:{num(s)};--lh:{num(lh)};color:{b["c"]}">'
            f'{"".join(lines)}</div>')
    note_html = '\n'.join(f'    <p>{esc(p)}</p>' for p in notes)
    out.append(
        f'<section class="ps" data-id="{pid}" data-title="{esc(title)}" data-min="{num(mins)}" aria-label="{esc(title)}">\n'
        f'  <div class="layer back">\n' + '\n'.join(back) + '\n  </div>\n'
        f'  <div class="layer front">\n' + '\n'.join(front) + '\n  </div>\n'
        f'  <div class="notes">\n{note_html}\n  </div>\n</section>')

tpl = open(os.path.join(HERE, 'showcase.template.html'), encoding='utf-8').read()
open(os.path.join(HERE, '..', 'showcase.html'), 'w', encoding='utf-8').write(tpl.replace('<!-- PAGES -->', '\n\n'.join(out)))
print('showcase.html:', len(out), 'pages')
