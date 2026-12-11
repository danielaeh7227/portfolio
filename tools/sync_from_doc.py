"""Copy the speaker notes and Q&A from the Speaker Notes doc (flattened to /tmp/docflat.json) into the site."""
import json, re, html, sys
flat = json.load(open(sys.argv[1] if len(sys.argv) > 1 else '/tmp/docflat.json'))
def sent(s):
    s = s.strip()
    return s if re.search(r'[.!?…]$|\]$', s) else s + '.'
# split the doc into H2/H3 sections, each a list of (label, [bullets])
secs = []
for t, d, s, it in flat:
    if t in ('H2', 'H3'): secs.append({'h': s.strip(), 'lvl': t, 'tip': None, 'items': []})
    elif not secs: continue
    elif t == 'B': secs[-1]['items'].append([s.strip(), []])
    elif t == 'L' and secs[-1]['items']: secs[-1]['items'][-1][1].append(s.strip())
    elif t == 'P' and not secs[-1]['items']: secs[-1]['tip'] = s.strip()
get = lambda name: next(x for x in secs if x['h'].startswith(name))
# 1. Intro slides
intro_ids = ['hello', 'foundation', 'agency', 'tencent', 'wechat-pay', 'now', 'focus']
op = get('Opening introduction')['items']
assert len(op) == 7, len(op)
s = open('intro.html').read()
for sid, (_, bl) in zip(intro_ids, op):
    m = re.search(r'(data-id="' + sid + r'".*?<div class="notes">)(.*?)(</div>)', s, re.S)
    body = '\n' + '\n'.join(f'    <p>{html.escape(sent(b), quote=False)}</p>' for b in bl) + '\n  '
    s = s[:m.start(2)] + body + s[m.end(2):]
open('intro.html', 'w').write(s)
# 2. Case studies
qq = ['qq', 'qq-s', 'qq-t', 'qq-a2', 'qq-r', 'qq-k', 'qq-l']
wcp = ['wcp', 'wcp-ds1', 'wcp-ds2', 'wcp-rp', 'wcp-truck', 'wcp-ds3', 'wcp-ds4', 'wcp-steps', 'wcp-ai', 'wcp-r']
c1, c2 = get('Case study 1')['items'], get('Case study 2')['items']
assert len(c1) == 7 and len(c2) == 10, (len(c1), len(c2))
notes = {sid: [sent(b) for b in bl] for sid, (_, bl) in list(zip(qq, c1)) + list(zip(wcp, c2))}
open('tools/notes_casual.py', 'w').write('# Speaker notes for the case studies, synced from the Speaker Notes doc. Edit, then run tools/build_cases.py.\nNOTES = ' + json.dumps(notes, ensure_ascii=False, indent=1) + '\n')
# 3. Q&A
names = [('My design vision', None), ('What to keep', 'From UOB’s point of view: keep, maintain, build'), ('About you', None), ('Detail on the outcomes', None),
         ('Annie', None), ('Karthik', None), ('Questions to ask', 'Questions to ask them')]
qa = []
for key, title in names:
    x = get(key)
    items = []
    for q, bl in x['items']:
        q = q.rstrip('.') if not q.endswith('?') else q
        items.append({'q': q, 'a': ' '.join(sent(b) for b in bl)})
    sec = {'h': title or x['h'], 'items': items}
    if x['tip']: sec['tip'] = x['tip']
    qa.append(sec)
p = 'assets/js/qa.js'; s = open(p).read()
i = s.index('window.DA_QA = ['); j = s.index('];', i) + 2
s = s[:i] + 'window.DA_QA = ' + json.dumps(qa, ensure_ascii=False, indent=1) + ';' + s[j:]
open(p, 'w').write(s)
print('intro', len(op), 'cases', len(c1), len(c2), 'qa', [len(x['items']) for x in qa])
