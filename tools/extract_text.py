"""Read text blocks and filled boxes/rules from the portfolio PDF into tools/pages.json.

Use the PDF exported on a Mac that has the deck's fonts (Bodoni MT), so the line breaks
and box widths are the real ones:
    python3 tools/extract_text.py path/to/danielang_designportfolio_2026.pdf
"""
import json, os, re, statistics, sys
import pdfplumber

HERE = os.path.dirname(os.path.abspath(__file__))
CJK = re.compile(r'[⺀-鿿豈-﫿＀-￯　-〿]')
PAGE = 1920 * 1080


def col(c):
    c = c or (0,)
    if isinstance(c, (int, float)):
        c = (c,)
    if len(c) == 1:
        c = (c[0],) * 3
    if len(c) == 4:
        C, M, Y, K = c
        c = ((1 - C) * (1 - K), (1 - M) * (1 - K), (1 - Y) * (1 - K))
    return '#%02x%02x%02x' % tuple(max(0, min(255, round(v * 255))) for v in c[:3])


def text_blocks(p):
    chars = [c for c in p.chars if not CJK.search(c['text'])]
    chars.sort(key=lambda c: (round(c['top']), c['x0']))
    runs = []
    for c in chars:
        key = (round(c['top']), round(c['size'], 1), col(c.get('non_stroking_color')))
        r = runs[-1] if runs else None
        if r and r['key'] == key and c['x0'] - r['chars'][-1]['x1'] < c['size'] * 1.5:
            r['chars'].append(c)
        else:
            runs.append({'key': key, 'chars': [c]})
    lines = []
    for r in runs:
        cs = r['chars']
        while cs and cs[0]['text'] == ' ':
            cs = cs[1:]
        while cs and cs[-1]['text'] == ' ':
            cs = cs[:-1]
        if not cs:
            continue
        gaps = [b['x0'] - a['x1'] for a, b in zip(cs, cs[1:])]
        # a line can mix weights (bold label, regular text): keep them as segments
        segs = []
        for c in cs:
            b = 'Bold' in c['fontname']
            if segs and segs[-1][0] == b:
                segs[-1][1] += c['text']
            else:
                segs.append([b, c['text']])
        lines.append({'segs': segs, 'x': round(cs[0]['x0'], 1), 'y': round(cs[0]['top'], 1),
                      'w': round(cs[-1]['x1'] - cs[0]['x0'], 1), 's': round(cs[0]['size'], 1),
                      'c': r['key'][2], 'ls': round(statistics.median(gaps), 2) if gaps else 0})
    blocks = []
    for l in sorted(lines, key=lambda l: (l['y'], l['x'])):
        best = None
        for b in blocks:
            last = b['lines'][-1]
            if (abs(last['x'] - l['x']) < 3 and last['s'] == l['s'] and last['c'] == l['c']
                    and 0 < l['y'] - last['y'] <= l['s'] * 2.3
                    and (len(b['lines']) < 2 or abs((l['y'] - last['y']) - b['pitch']) < 1.5)):
                best = b
                break
        if best:
            best['pitch'] = l['y'] - best['lines'][-1]['y']
            best['lines'].append(l)
        else:
            blocks.append({'lines': [l], 'pitch': 0})
    return [{'x': b['lines'][0]['x'], 'y': b['lines'][0]['y'], 's': b['lines'][0]['s'], 'c': b['lines'][0]['c'],
             'pitch': round(b['pitch'], 2), 'w': max(l['w'] for l in b['lines']),
             'lines': [l['segs'] for l in b['lines']], 'lsl': [l['ls'] for l in b['lines']],
             'wl': [l['w'] for l in b['lines']]} for b in blocks]


def rects(p):
    out = []
    for r in p.rects:
        if not r['fill'] or r['width'] < 20 or r['width'] * r['height'] >= 0.4 * PAGE:
            continue
        out.append({'x': round(r['x0'], 1), 'y': round(r['top'], 1), 'w': round(r['width'], 1),
                    'h': round(r['height'], 1), 'c': col(r.get('non_stroking_color'))})
    return out


if __name__ == '__main__':
    pdf = pdfplumber.open(sys.argv[1])
    path = os.path.join(HERE, 'pages.json')
    pages = json.load(open(path, encoding='utf-8'))
    assert len(pages) == len(pdf.pages)
    for page, p in zip(pages, pdf.pages):
        page['text'] = text_blocks(p)
        # Boxes and rules are lifted out of the background picture, so keep the same set
        # and only take their true size from this PDF.
        new = rects(p)
        for r in page['rects']:
            m = [n for n in new if abs(n['x'] - r['x']) < 1.5 and abs(n['y'] - r['y']) < 1.5 and abs(n['h'] - r['h']) < 1.5]
            if m:
                r['w'] = m[0]['w']
    json.dump(pages, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
    print('updated', path)
