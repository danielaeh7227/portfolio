# Ang Eng Hoo, Daniel · Showcases

A portfolio shopfront that works like a project review site: a home page with tabs of cards, each linking straight into the portfolio, and a speaker notes window for presenting.

- **Home** (`index.html`): hero with the UOB and TMRW logos under the buttons, level with the foot of the cement panel, buttons for Portfolio, Intro and Case studies, then the Work Experiences cards. Card links open the showcases at a specific page.
- **Case studies** (`cases.html`): two cases, each moving from the context and Daniel's role to what was done, the outcome and the lesson: Case 1, QQ Lenses & Effects with CM Show; Case 2, WeChat Pay Hong Kong & Malaysia, following the Keynote's slides 55 to 61 (the two design systems, the red packets and the New Year truck, templates, the Figma archive and fewer steps), all with text on the left and screenshots on the right, then where AI came in and the key outcomes. Keep, maintain and build for UOB TMRW lives in the Q&A notes (N), not on a slide. Tabs at the top switch between the two cases, and the arrows run straight on from Case 1 into Case 2 (sections carry `data-group`, so the counter is per case). Same night theme, layers and notes window as the Intro; speaker notes come from the case-study notes, with `[Gap to fill: …]` where a detail is still yours to add. Link to a slide with `cases.html#qq`, `#wcp`, `#wcp-ai` and so on.
- **Intro** (`intro.html`): seven short slides in a night theme about Daniel's background, written from the opening introduction in the speaker notes, in the same style and with the same two-layer animation and notes window. Edit the text and notes directly in `intro.html`; a tile's crop focus is set with an inline `object-position`; layout is in `assets/css/intro.css`.
- **Showcases** (`showcase.html`): the 50 pages of `danielang_designportfolio_2026.key`, rebuilt for the web. Each page has two layers: the background and pictures behind, the text, label boxes and rules in front. The layers animate in and out one after the other, and the front layer floats over the pictures as the pointer moves (parallax). Motion switches off for people who ask their system for reduced motion.
- **Notes window** (`notes.html`): press **P** on any page, starting from the home page, for speaker notes; press **N** to switch the same window to the interview Q&A (keep · maintain · build for UOB, questions about you, outcome deep-dives, Annie's and Karthik's likely questions, and questions to ask). The Q&A text is in `assets/js/qa.js`. Speaker notes follow you from page to page. It follows the page you are on and shows the notes, suggested time, minutes left, the next page and an elapsed timer. Its arrow keys and buttons move the portfolio too.
- `deck.html` and `portfolio.html` forward to `showcase.html`, so old links such as `deck.html#wcp` still land on the right page.

## Presenting

1. Open `showcase.html` (or click **Portfolio** on the home page).
2. Press **P** (from the home page or any slide); **N** switches to Q&A, **P** back. Drag the notes window to your laptop screen and put the portfolio on the shared screen.
3. Move with **→ / Space** and **←** (or the scroll wheel), from either window. **Home** and **End** jump to the first and last page. **Esc** goes back to the home page.

If the browser blocks pop-ups, **N** shows the notes in a panel at the bottom instead. Allow pop-ups for the site to get the separate window.

Link to any page with its name or number: `showcase.html#wcp`, `showcase.html#cmshow`, `showcase.html#5`. The names are listed in `tools/meta.py`.

## How the portfolio is built

The Keynote was exported to PDF, then split into layers: a background per page, one transparent image per picture (`assets/img/pf/NN/`), and the text, rules and boxes with their positions (`tools/pages.json`). `tools/build_showcase.py` turns that, plus the titles, timings and speaker notes in `tools/meta.py`, into `showcase.html`.

Text is real text, not pictures, set in Bodoni MT like the Keynote (Bodoni Moda from Google Fonts where Bodoni MT isn't installed). The browser fits each line to the width it has in the Keynote, so line breaks match.

The text, line breaks and label box widths come from a PDF exported on a Mac that has Bodoni MT (`python3 tools/extract_text.py that.pdf`). A Mac without the font swaps in Helvetica and reflows the lines.

## Structure

```
portfolio/
├── index.html              Home: hero, tabs, cards
├── intro.html              Intro slides (edit directly)
├── cases.html              Case-study slides (edit directly)
├── showcase.html           The Keynote pages (generated)
├── portfolio.html          Forwards to showcase.html
├── deck.html               Forwards old deck links to showcase.html
├── notes.html              Speaker notes window
├── assets/
│   ├── css/
│   │   ├── base.css        Shared colours, type, buttons
│   │   ├── home.css        Home page
│   │   ├── showcase.css    Page layers, animation, parallax, controls
│   │   ├── intro.css       Intro slide layout
│   │   ├── cases.css       Picture grids for the case studies
│   │   └── notes.css       Speaker notes window
│   ├── js/
│   │   ├── home.js         Home tabs
│   │   ├── nav.js          Keeps links to the site's own pages in the same tab
│   │   ├── showcase.js     Navigation, transitions, parallax, notes link
│   │   └── notes.js        Notes window
│   └── img/
│       ├── brand/          Cement cover, UOB logo, TMRW wordmark
│       ├── intro/          Showcase thumbnails for the Intro slides
│       ├── cases/          Case-study pictures (QQ, WeChat Pay)
│       └── pf/01 … pf/50/  Keynote pages: bg.jpg and pictures i1, i2 …
├── tools/                  Build script, page data, notes (not served)
├── src/worker.js           Cloudflare Worker: serves the site, optional sign-in
├── wrangler.jsonc          Cloudflare config
├── .assetsignore           Files Cloudflare should not serve
└── package.json            dev and deploy scripts
```

## Editing

| To change | Edit, then run `python3 tools/build_showcase.py` |
| --- | --- |
| Speaker notes, page titles, minutes, link names | `tools/meta.py` |
| Text on a page | that page in `tools/pages.json` (`text` → `lines`) |
| Home cards and tabs | `index.html` (no build needed) |
| Colours and type | `assets/css/base.css` (no build needed) |
| Animation and parallax | `assets/css/showcase.css` (no build needed) |

In `showcase.html` each page is a `<section class="ps">` with `<div class="layer back">` and `<div class="layer front">`. Timing and distance of the layer animation are in `assets/css/showcase.css`.

## Run locally

Open `index.html` in a browser. The notes window needs a local server in some browsers:

```bash
npx serve .
```

## Deploy

**Cloudflare Workers** (supports a sign-in):

```bash
npm install
npx wrangler login
npm run deploy
```

To require a username and password, set two secrets. They are never stored in this repo:

```bash
npx wrangler secret put SITE_USER
npx wrangler secret put SITE_PASSWORD
```

**GitHub Pages** (no sign-in): Settings → Pages → Deploy from a branch → `main`, `/ (root)`. On a free plan a Pages site is public even when the repo is private.

## Notes

- Pages and images come from `danielang_designportfolio_2026.key`.
- myBen is early-stage client work: no client data or screens are shown. Check with Studio20 before naming the client.
