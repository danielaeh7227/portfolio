# Daniel Ang · Portfolio review

A portfolio shopfront that works like a project review site: a home page with tabs of cards, each linking straight into a presentation deck, and a speaker notes window for presenting.

- **Home** (`index.html`): hero card with a career timeline, then tabs for About, Case studies and For UOB. Every link opens the deck at a specific slide.
- **Deck** (`deck.html`): 24 slides at 16:9. About runs in order from 2004 to 2026, then three cases (QQ CM Show with Lenses & Effects, WeChat Pay HK with the Malaysia SVF exit, myBen), then the close.
- **Speaker notes** (`notes.html`): press **N** in the deck to open it in its own window. It follows the slide you are on and shows the notes, suggested time, minutes left, the next slide and an elapsed timer. Its arrow keys and buttons move the deck too.

## Presenting

1. Open `deck.html` (or click **Deck** on the home page).
2. Press **N**. Drag the notes window to your laptop screen and put the deck on the shared screen.
3. Move with **→ / Space** and **←**, from either window. **Home** and **End** jump to the first and last slide. **Esc** goes back to the home page.

If the browser blocks pop-ups, **N** shows the notes in a panel at the bottom of the deck instead. Allow pop-ups for the site to get the separate window.

Link to any slide with its name or number: `deck.html#wcp`, `deck.html#y2011`, `deck.html#5`.

## Design

The look follows the printed portfolio: white pages, the cement cover with the embossed D/A, a fine dark-red career timeline with black dots, light Bodoni-style serif with widely spaced English, Chinese labels in black blocks, square images and hairline rules. About slides draw the career timeline along their foot from `data-era` (0 = 2004 to 6 = Present).

## Structure

```
portfolio/
├── index.html              Home: hero, tabs, cards
├── deck.html               All slides, each with its speaker notes
├── notes.html              Speaker notes window
├── assets/
│   ├── css/
│   │   ├── base.css        Shared colours, type, buttons
│   │   ├── home.css        Home page
│   │   ├── deck.css        Slide layouts and deck controls
│   │   └── notes.css       Speaker notes window
│   ├── js/
│   │   ├── home.js         Home tabs
│   │   ├── deck.js         Slide navigation, scaling, notes link
│   │   └── notes.js        Notes window
│   └── img/
│       ├── brand/          Cement backgrounds
│       ├── work/           About images, named by year
│       └── cases/
│           ├── qq/         Case 1 images
│           └── wechat-pay/ Case 2 images
├── src/worker.js           Cloudflare Worker: serves the site, optional sign-in
├── wrangler.jsonc          Cloudflare config
├── .assetsignore           Files Cloudflare should not serve
└── package.json            dev and deploy scripts
```

## Editing

| To change | Edit |
| --- | --- |
| A slide's text or image | Its `<section class="slide">` in `deck.html` |
| Speaker notes | The `<div class="notes">` inside that slide |
| Time per slide | `data-min` on the slide; the notes window adds these up for "min left" |
| Slide order | Move the `<section>`; numbers update automatically |
| A link name | `data-id` on the slide, then the matching `deck.html#...` links in `index.html` |
| Home cards and tabs | `index.html` |
| Colours and type | `assets/css/base.css` |
| Slide layouts | `assets/css/deck.css` |

Slide colour themes: add `dark`, `qq`, `wcp` or `myben` to a slide's class. No class gives a white slide.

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

- Images come from the detailed design portfolio (2026).
- myBen is early-stage client work: no client data or screens are shown. Check with Studio20 before naming the client.
- Text in `[square brackets]` in the speaker notes is a detail still to confirm.
