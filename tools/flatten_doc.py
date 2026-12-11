"""Flatten a Claude Docs read (saved tool result JSON) into [(kind, depth, text, italic)] for sync_from_doc.py."""
import json, sys
import xml.etree.ElementTree as ET
raw = json.load(open(sys.argv[1])); d = json.loads(raw[1]['text']) if isinstance(raw, list) else raw
root = ET.fromstring(d['data']['xml']); out = []
def ptext(p):
    s = ''; ital = True; anyt = False; bold = False
    for t in p:
        if t.tag == 'text':
            for c in list(t) or [t]:
                tx = c.text or ''
                if not tx: continue
                anyt = True; s += tx
                if c.tag != 'italic': ital = False
                if c.tag == 'bold': bold = True
        elif t.tag == 'date': s += t.get('value')
        elif t.tag == 'mention': s += '@' + t.get('name', '')
    return s, ital and anyt, bold
def walk(el, depth=0):
    for c in el:
        if c.tag == 'paragraph':
            s, it, b = ptext(c); h = c.get('heading')
            out.append(('H' + h if h else ('B' if b else 'P'), depth, s, it))
        elif c.tag == 'list':
            for li in c:
                for sub in li:
                    if sub.tag == 'paragraph':
                        s, it, b = ptext(sub); out.append(('L', depth, s, it))
                    else: walk([sub], depth + 1)
walk(root)
json.dump(out, open(sys.argv[2], 'w'))
