import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from notes_casual import NOTES
import html
E=html.escape
def star(cur):
    out=[]
    for k,n in [('S','Situation'),('T','Task'),('A','Action'),('R','Result')]:
        out.append(f'<li{" class=\"on\"" if k==cur else ""}><b>{k}</b>{n}</li>')
    return '<ol class="star">'+''.join(out)+'</ol>'
def wall(grid, imgs):
    if not imgs: return ''
    t=[]
    for src,cap,cls in imgs:
        t.append(f'      <figure class="tile{(" "+cls) if cls else ""}"><img src="{src}" alt="{E(cap)}"><span>{E(cap)}</span></figure>')
    return f'    <div class="wall {grid}">\n'+'\n'.join(t)+'\n    </div>'
def slide(sid,title,mins,label,star_k,h,body,imgs=(),grid='g1',notes=(),kind=''):
    notes=NOTES.get(sid,notes)
    back=wall(grid,imgs)
    col='col wide' if not imgs else 'col'
    st=''
    n='\n'.join(f'    <p>{E(p)}</p>' for p in notes)
    group='qq' if sid.startswith('qq') else 'wcp'
    return f'''<section class="ps{(" "+kind) if kind else ""}" data-group="{group}" data-id="{sid}" data-title="{E(title)}" data-min="{mins}" aria-label="{E(title)}">
  <div class="layer back">
{back}
  </div>
  <div class="layer front">
    <div class="{col}">
      <p class="label">{label}</p>
      <div class="rule"></div>
      {h}
{body}
    </div>
  </div>
  <div class="notes">
{n}
  </div>
</section>'''
def ul(items): return '      <ul>\n'+'\n'.join(f'        <li>{i}</li>' for i in items)+'\n      </ul>'
def stats3(items): return '      <div class="stats grid3">\n'+'\n'.join(f'        <div class="stat"><b>{a}</b><span>{b}</span></div>' for a,b in items)+'\n      </div>'
def statrows(items): return '      <div class="stats rows">\n'+'\n'.join(f'        <div class="stat"><b>{a}</b><span>{b}</span></div>' for a,b in items)+'\n      </div>'
def stats(items): return '      <div class="stats grid2">\n'+'\n'.join(f'        <div class="stat"><b>{a}</b><span>{b}</span></div>' for a,b in items)+'\n      </div>'
Q='assets/img/cases/qq/'; W='assets/img/cases/wechat-pay/'; I='assets/img/intro/'
S=[]
# ---------- Case 1: QQ ----------
S.append(slide('qq','Case 1 · QQ Lenses & Effects with CM Show','0.4','<b>Case 1</b>Tencent QQ · 2019 – 2021',None,
 '<h1>QQ Lenses &amp; Effects with CM Show</h1>',
 '      <p class="lede">AR, computer vision and generative AI in the QQ camera, and a 3D avatar social space.</p>',
 [(I+'p12.jpg','QQ Lenses & Effects',''),(I+'p14.jpg','QQ CM Show','later')],'g2v',
 ["This is my direct-AI case from Tencent.","Pages to show if they ask: Lenses & Effects and CM Show in the Showcases.",
  "Show QQ Lenses & Effects first, then bring in CM Show."]))
S.append(slide('qq-s','Case 1 · The context','0.5','<b>Case 1</b>The context','S',
 '<h2>AR and AI products across the QQ ecosystem.</h2>',
 ul(['Associate Design Director, Social Networking Design','End-to-end design for AR, AI and computer-vision products','QQ Lenses &amp; Effects, 3D virtual avatars and interactive IP experiences']),
 [(I+'p12.jpg','QQ Lenses & Effects',''),(Q+'cm-show-characters.jpg','3D virtual avatars',''),(I+'p16.jpg','Interactive IP characters','left')],'g3',
 ["Before WeChat Pay, I spent several years in the QQ ecosystem. Between 2020 and 2021, as Associate Design Director in Social Networking Design, I led end-to-end design for AR, AI and computer-vision products: QQ Lenses & Effects, 3D virtual avatars and interactive IP experiences.",
  "[Gap to fill: one or two sentences on why users wanted it, for example expressing themselves in a fun way without having to show their real face.]"]))
S.append(slide('qq-t','Case 1 · My role and the AI','0.7','<b>Case 1</b>My role and the AI','T',
 '<h2>Put AI on people’s faces, and keep their trust.</h2>',
 ul(['Computer vision tracked faces and expressions, so effects reacted to what people did','The AI acted on something very personal: a person’s face','Trust had to be designed in, not added later']),
 [(Q+'lenses-robot-ar.jpg','AR scene in the QQ camera',''),(Q+'lenses-text-effect.jpg','Text effect',''),(Q+'lenses-background.jpg','Camera effect',''),(Q+'lenses-beauty.jpg','Face effects',''),(Q+'lenses-doodle.jpg','Doodle','')],'g5',
 ["Computer vision tracked faces and expressions, so effects could react to what users did.",
  "The AI was acting on something very personal: a person's face. So trust had to be designed in, not added later.",
  "[Gap to fill: pick the two decisions that were real, for example: users preview and adjust the AI result before sharing; clear consent for using face data; guardrails against inappropriate output.]"]))
S.append(slide('qq-a2','Case 1 · The pipeline','0.6','<b>Case 1</b>The pipeline','A',
 '<h2>One pipeline from art to engineering.</h2>',
 ul(['30+ designers, technical artists and engineers across Shenzhen, Shanghai and Seoul','Art, technical art and engineering linked in one pipeline','A technical-art role for AI-based generative art and creative shading, beside shaders, simulation, asset management and build tools']),
 [(Q+'cm-show-art-pipeline.jpg','CM Show pipeline','fit')],'g1',
 ["The same team also delivered CM Show, QQ's 3D avatar social space.",
  "With 30+ designers, technical artists and engineers across Shenzhen, Shanghai and Seoul, I set up a pipeline linking art, technical art and engineering.",
  "One technical-art role focused on AI-based generative art and creative shading, alongside others for shaders, simulation, asset management and build tools."]))
S.append(slide('qq-r','Case 1 · The outcome','0.5','<b>Case 1</b>The outcome','R',
 '<h2>Recognised, and used at scale.</h2>',
 stats([('~20M','CM Show monthly users at its peak'),('Apr 2021','PCG Technology Breakthrough Award')])+'\n'+ul(['Faster asset production and shorter update cycles']),
 [(Q+'cm-show-full.jpg','CM Show, about 20M monthly users at peak','')],'g1',
 ["The work won the PCG Technology Breakthrough Award in April 2021.",
  "CM Show peaked at about 20 million monthly users. The pipeline sped up asset production and shortened update cycles.",
  "[Gap to fill: add one usage or engagement figure for Lenses if you're allowed to share it.]"]))
S.append(slide('qq-k','Case 1 · Key outcomes','0.5','<b>Case 1</b>Key outcomes','R',
 '<h2>A team, a pipeline and a business.</h2>',
statrows([('30+','designers, technical artists and front-end engineers across Shenzhen, Shanghai and Seoul'),('1,100+','digital assets delivered'),('¥1.1M','average monthly revenue in CNY from selling custom items')]),
 [(Q+'cm-show-characters.jpg','CM Show characters and assets','')],'g1',
 ["I led a team of 30+ designers, technical artists and front-end engineers across Shenzhen, Shanghai and Seoul.",
  "Together we delivered over 1,100 digital assets.",
  "Selling custom items brought in about 1.1 million yuan in revenue a month on average.",
  "If they ask: the pipeline is what made that volume possible."]))
S.append(slide('qq-l','Case 1 · What I took from it','0.4','<b>Case 1</b>What I took from it',None,
 '<h2 class="big">AI keeps moving fast. A streamlined pipeline is what turns it into output.</h2>',
 '      <p class="lede">From face tracking and early generative effects then to what AI can do today, the lasting lesson is productivity: a pipeline for digital assets that makes things happen fast, and still efficiently.</p>',
 (),'',
 ["AI has evolved incredibly fast, from face tracking and early generative effects then to what it can do today.",
  "What stayed true is how productivity in digital asset creation works: a streamlined pipeline is what lets a team make things happen fast, and still efficiently.",
  "Link to UOB: AI will keep changing, so build the pipeline and the guardrails that let the team ship quickly and safely."]))
# ---------- Case 2: WeChat Pay ----------
def cards(cls, items):
    out=[f'      <div class="{cls}">']
    for k,(tag,t,d) in enumerate(items):
        out.append(f'        <div class="card"><p class="tag">{tag}</p><h3>{t}</h3><p>{d}</p></div>')
    out.append('      </div>')
    return '\n'.join(out)
S.append(slide('wcp','Case 2 · WeChat Pay Hong Kong & Malaysia','0.4','<b>Case 2</b>Tencent FiT · 2021 – 2026',None,
 '<h1>WeChat Pay<br>Hong Kong &amp; Malaysia</h1>',
 '      <p class="lede">Product design and design operations for a cross-border e-wallet, under central-bank rules, with AI at the front, the back and inside the design team.</p>',
 [(W+'cover-green.jpg','WeChat Pay HK e-wallet','')],'g1',
 ["This is the case UOB asked for. Open with the business problem, not the screens.",
  "They are detailed on outcomes: for every part, say what we did and the number it moved."]))
S.append(slide('wcp-ds1','Case 2 · Design system: brand and marketing','0.6','<b>Case 2</b>Design system · Standardised',None,
 '<h2>Two systems: one for the brand and marketing, one for the product.</h2>',
 ul(['To complement the design system, we designed two sets of systems','This one is for branding and marketing communications','Basic, promotional, collaboration, cross-border and animated','My role: defined how the system was structured, and led the team that built and kept it up to date']),
 [(W+'brand-system.jpg','Brand and marketing system: basic, promotional, collaboration, cross-border, animated','fit')],'g1',
 ["To complement the design system, we designed two sets of systems. The first is for branding and marketing communications.",
  "It covers basic, promotional, collaboration, cross-border and animated designs, so a QR stand, a poster and a campaign all speak with one voice.",
  "My role: I defined how the system was structured, and led the team that built it and kept it up to date."]))
S.append(slide('wcp-ds2','Case 2 · Design system: UX','0.6','<b>Case 2</b>Design system · Standardised',None,
 '<h2>A UX design system, from eKYC to promotions.</h2>',
 ul(['System: the basics, such as eKYC','Features: the applications of each function','Operations and thematic promotions: daily and festive promotional design','Design-to-coding time down about 25%','My role: led product design and design operations, working with product and engineering in Shenzhen']),
 [(W+'ux-system.jpg','UX design system: system, features, operations, thematic promotions','fit')],'g1',
 ["And this is our UX design system, from the basic system such as eKYC, to the applications of different functions, and daily and thematic promotional design.",
  "Design-to-coding time dropped by about 25%.",
  "My role: I led product design and design operations, working closely with the product and engineering teams in Shenzhen."]))
S.append(slide('wcp-rp','Case 2 · Brand revamp: red packets','0.6','<b>Case 2</b>Brand revamp · Emotional',None,
 '<h2>Festive moments that make the brand feel close.</h2>',
 ul(['Thematic campaign design, with cultural elements fused into the brand','Red packets every Chinese New Year: around 30 cover designs a year for users to choose from','My role: set the creative direction for each year’s collection and led the designers through it, so every cover still read as WeChat Pay HK']),
 [(W+'red-packets.jpg','Red packet covers in the app','fit')],'g1',
 ["To make the design more emotional, we also did thematic promotional campaign design, with the fusion of cultural elements.",
  "And lots of red packet designs: each year we had around 30 cover designs for users to choose from.",
  "My role: I set the creative direction for each year's collection and led the designers through it, so every cover still read as WeChat Pay HK.",
  "[Gap to fill: any usage figure for the red packet covers, if you can share it.]"]))
S.append(slide('wcp-truck','Case 2 · Brand revamp: Chinese New Year truck','0.6','<b>Case 2</b>Brand revamp · Emotional',None,
 '<h2>The mascot on the street, at New Year.</h2>',
 ul(['A Chinese New Year truck that made the brand fun: the mascot with the New Year Tiger','The design imitates a crouching tiger, with the mascot riding on it','From concept to the full vehicle wrap and its production artwork','My role: led the concept and art direction, and checked the production files with the team before printing']),
 [(W+'cny-truck.jpg','Chinese New Year truck and its wrap artwork','fit')],'g1',
 ["This is the Chinese New Year truck design, making the brand more fun through the mascot and the New Year Tiger, imitating a crouching tiger with the mascot on it.",
  "We took it from concept to the full vehicle wrap and the production artwork.",
  "My role: I led the concept and art direction, and checked the production files with the team before printing."]))
S.append(slide('wcp-ds3','Case 2 · Design system: templates','0.5','<b>Case 2</b>Design system · Standardised',None,
 '<h2>Standardised templates for quick adaptations.</h2>',
 ul(['Templates for coupons and for promotions with partner banks','A new campaign starts from a template, not a blank page','Offers look consistent across merchants and partners','My role: set the template rules, so the team could turn campaigns around quickly']),
 [(W+'templates.jpg','Templates: coupons and partner bank promotions','fit')],'g1',
 ["We also did lots of standardised templates, for quick adaptations: coupons, and promotions with partner banks.",
  "A new campaign starts from a template instead of a blank page, and offers look consistent across merchants and partners.",
  "My role: I set the template rules, so the team could turn campaigns around quickly.",
  "[Gap to fill: how much faster a campaign went out with templates, if you know.]"]))
S.append(slide('wcp-ds4','Case 2 · Design system: Figma archive','0.5','<b>Case 2</b>Design system · Standardised',None,
 '<h2>One design archive in Figma.</h2>',
 ul(['A design archive in Figma, with the library of design components','One place for designers to start from, and for engineers to build from','My role: ran it as part of design operations, so the library stayed current']),
 [(W+'figma-archive.jpg','Design archive and component library in Figma','fit')],'g1',
 ["A design archive in Figma, with the library of design components.",
  "It gave designers one place to start from, and engineers one place to build from.",
  "My role: I ran it as part of design operations, so the library stayed current."]))
S.append(slide('wcp-steps','Case 2 · Design system: fewer steps','0.6','<b>Case 2</b>Design system · Efficient',None,
 '<h2>Fewer steps to take part.</h2>',
 ul(['We reduced the steps of interaction, especially for engagement campaigns','A more efficient UX: people reach the reward with less effort','My role: reviewed the flows with product and cut the steps that didn’t add value']),
 [(W+'steps-before.jpg','Before','fit'),(W+'steps-after.jpg','After','fit')],'ba',
 ["We also reduced the steps of interaction, especially for engagement campaigns, to make the UX more efficient.",
  "My role: I reviewed the flows with product and cut the steps that didn't add value.",
  "[Gap to fill: how many steps you removed, and any lift in participation.]"]))
S.append(slide('wcp-ai','Case 2 · Where AI came in','0.8','<b>Case 2</b>Where AI came in',None,
 '<h2>AI in four places: in front of customers, behind the wallet, in the data and in the design team.</h2>',
 cards('quad',[('Front','Customer service chatbot','General enquiries, answered in the app'),('Back','eKYC with Tencent AI Lab','ID card recognition: <b>87% → 95%</b> accuracy'),('Data','Recommended merchants','An entry-level, data-driven recommendation of where to pay'),('Design','AI design realisation pipeline','<b>−35%</b> man-hours, moved into design thinking and concepts')]),
 (),'',
 ["WeChat Pay HK wasn't an AI-first product, but we used AI in four places.",
  "Front: a customer service chatbot for general enquiries. [Gap to fill: what it handled, how people reached a human, and one number.]",
  "Back: with Tencent AI Lab on eKYC identity card recognition. We provided lots of data to train the model, and accuracy went from 87% to 95%. Every failed scan is a customer who may give up, or a case for manual review.",
  "Data: an entry-level, data-driven recommendation of payment merchants. [Gap to fill: what data it used, and one result.]",
  "Design: an AI design realisation pipeline, Stable Diffusion with ControlNet, on top of the design system and mascot library. The AI generated options, and designers chose, refined and checked them. Man-hours down 35%, and the time went into design thinking and concept creation."]))
S.append(slide('wcp-r','Case 2 · Key outcomes','0.9','<b>Case 2</b>Key outcomes',None,
 '<h2>Key outcomes.</h2>',
 stats([('1.3M+','monthly active users'),('87→95%','eKYC ID recognition accuracy, with Tencent AI Lab'),('−35%','man-hours in design production, through the AI pipeline'),('−25%','design-to-coding time, through the design system'),('+240%','cross-boundary volume within a month'),('SVF exit','Malaysia licence exit, completed successfully with Bank Negara Malaysia')]),
 [(W+'ooh/mall.jpg','WeChat Pay HK campaign · Mall','nocap'),(W+'ooh/dianping.jpg','WeChat Pay HK campaign · Dianping','nocap'),(W+'ooh/atrium.jpg','WeChat Pay HK campaign · Atrium','nocap'),(W+'ooh/flyer.jpg','WeChat Pay HK campaign · Flyer','nocap'),(W+'ooh/street.jpg','WeChat Pay HK campaign · Street','nocap'),(W+'ooh/bus.jpg','WeChat Pay HK campaign · Bus','nocap'),(W+'ooh/market.jpg','WeChat Pay HK campaign · Supermarket','nocap'),(W+'ooh/train.jpg','WeChat Pay HK campaign · MTR train','nocap'),(W+'ooh/station.jpg','WeChat Pay HK campaign · MTR station','nocap')],'g9',
 ["Six numbers to land.", "Over 1.3 million monthly active users. The eKYC accuracy went from 87% to 95%. Man-hours down 35% with the AI design pipeline. Design-to-coding time down 25%. Cross-boundary volume up 240% in a month. And the WeChat Pay Malaysia SVF exit, completed successfully.",
  "On Malaysia: at the end of 2023 I led the design and communications taskforce for WeChat Pay Malaysia's SVF licence exit.",
  "We worked with compliance, legal and Bank Negara Malaysia so that what we told users, and when, matched exactly what the regulator expected. Coming from design and technology, that gave me a real respect for working with regulators.",
  "If they push on any one, say what we did, how we measured it and what I would do differently."]))
body='\n\n'.join(S)
tpl=open('/home/claude/portfolio/intro.html').read()
head=tpl[:tpl.index('<body')]
head=head.replace('<title>Ang Eng Hoo, Daniel · Intro</title>','<title>Ang Eng Hoo, Daniel · Case studies</title>')
import re
head=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Two design case studies by Ang Eng Hoo, Daniel as 16:9 slides, each moving from context and role to what was done and the outcome: QQ Lenses &amp; Effects with CM Show at Tencent, and WeChat Pay Hong Kong and Malaysia. Night theme with large screenshots; N opens speaker notes.">',head)
head=head.replace('<link rel="stylesheet" href="assets/css/intro.css?v=1211m">','<link rel="stylesheet" href="assets/css/intro.css?v=1211m">\n<link rel="stylesheet" href="assets/css/cases.css?v=1211m">')
head=re.sub(r'<!--\n  Intro slides.*?-->','''<!--
  Case studies: context, role, what was done, outcome and lesson, written from the speaker notes.
  Each <section class="ps"> is one slide: .layer.back for the pictures, .layer.front for the text,
  .notes for what to say ([Gap to fill: …] marks a detail only you can add).
  Navigation, animation and the notes window come from showcase.js; styles from intro.css and cases.css.
-->''',head,flags=re.S)
tail=tpl[tpl.index('<nav class="ctrl"'):]
tail=tail.replace('aria-label="Intro controls"','aria-label="Case study controls"')
tail='''<nav class="casetabs" role="tablist" aria-label="Choose a case study">
  <button type="button" role="tab" data-jump="qq" aria-selected="false"><b>Case 1</b>QQ Lenses &amp; CM Show</button>
  <button type="button" role="tab" data-jump="wcp" aria-selected="false"><b>Case 2</b>WeChat Pay HK &amp; MY</button>
</nav>

'''+tail
out=head+'<body class="pf intro night cases" data-prev="intro.html#focus" data-total="18">\n<div class="stage" id="stage">\n\n'+body+'\n\n</div>\n\n'+tail
open('/home/claude/portfolio/cases.html','w').write(out)
print(len(S))
