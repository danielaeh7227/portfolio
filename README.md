# Daniel Ang · Portfolio review

A one-page portfolio shopfront: an introduction, a flashback of past work, and three case studies (QQ CM Show with Lenses & Effects, WeChat Pay HK with the Malaysia SVF exit, and myBen). Press **N** on the page to show speaker notes for the section in view.

It is a static site. It can be served by a Cloudflare Worker (the same setup as a `workers.dev` prototype link, with an optional sign-in) or by GitHub Pages.

## Structure

```
portfolio/
├── index.html                   # The page: layout and written copy
├── assets/
│   ├── css/site.css             # All styles (colour tokens at the top)
│   ├── js/content.js            # Flashback entries, gallery images and captions, speaker notes
│   ├── js/site.js               # Renders content.js, gallery viewer, notes panel
│   └── img/
│       ├── work/                # Flashback images, named by year
│       └── cases/
│           ├── qq/              # Case 1 images
│           └── wechat-pay/      # Case 2 images
├── src/worker.js                # Cloudflare Worker: serves the site, optional sign-in
├── wrangler.jsonc               # Cloudflare Worker config
├── .assetsignore                # Files Cloudflare should not serve
└── package.json                 # dev and deploy scripts
```

All paths are relative, so `index.html` also works opened straight from your computer, on GitHub Pages, or on any static host.

## Where to edit

| To change | Edit |
| --- | --- |
| Headline, About text, case-study copy, UOB principles | `index.html` |
| Flashback cards and hero timeline pins | `flashback` in `assets/js/content.js` |
| Case galleries (images and captions) | `galleries` in `assets/js/content.js` |
| Speaker notes (press N) | `notes` in `assets/js/content.js`, keyed by section id |
| Colours, type, spacing | `assets/css/site.css` (colour tokens are at the top) |
| Images | Add files under `assets/img/` and point to them from `content.js` |

## Run locally

```bash
npm install
npm run dev          # opens on http://localhost:8787
```

For a quick look without Cloudflare, open `index.html` in a browser, or run `npx serve .`.

## Deploy to Cloudflare

```bash
npx wrangler login
npm run deploy       # publishes to https://daniel-ang-portfolio.<your-subdomain>.workers.dev
```

## Or publish with GitHub Pages

In the repo, open Settings → Pages, choose "Deploy from a branch", select `main` and `/ (root)`. GitHub Pages has no sign-in, and on a free plan a Pages site is public even when the repo is private.

## Optional sign-in (Cloudflare only)

Without secrets, the site is open to anyone with the link. To require a username and password, set two secrets (they are never stored in this repo):

```bash
npx wrangler secret put SITE_USER
npx wrangler secret put SITE_PASSWORD
```

Delete both secrets to open the site again.

## Notes

- Images come from the detailed design portfolio (2026).
- myBen is early-stage client work: no client data or screens are shown. Check with Studio20 before naming the client.
