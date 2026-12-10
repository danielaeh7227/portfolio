# Daniel Ang · Portfolio review

A one-page portfolio shopfront: an introduction, a flashback of past work, and three case studies (QQ CM Show with Lenses & Effects, WeChat Pay HK with the Malaysia SVF exit, and myBen). Press **N** on the page to show speaker notes for the section in view.

It is a static site served by a Cloudflare Worker, the same setup as a `workers.dev` prototype link, with an optional sign-in.

## Structure

```
portfolio/
├── public/                      # Everything the browser loads
│   ├── index.html               # Page layout and written copy
│   └── assets/
│       ├── css/site.css         # All styles
│       ├── js/content.js        # Flashback entries, gallery images and captions, speaker notes
│       ├── js/site.js           # Renders content.js, gallery viewer, notes panel
│       └── img/
│           ├── work/            # Flashback images, named by year
│           └── cases/
│               ├── qq/          # Case 1 images
│               └── wechat-pay/  # Case 2 images
├── src/worker.js                # Serves /public, with optional sign-in
├── wrangler.jsonc               # Cloudflare Worker config
└── package.json                 # dev and deploy scripts
```

## Where to edit

| To change | Edit |
| --- | --- |
| Headline, About text, case-study copy, UOB principles | `public/index.html` |
| Flashback cards and hero timeline pins | `flashback` in `public/assets/js/content.js` |
| Case galleries (images and captions) | `galleries` in `public/assets/js/content.js` |
| Speaker notes (press N) | `notes` in `public/assets/js/content.js`, keyed by section id |
| Colours, type, spacing | `public/assets/css/site.css` (colour tokens are at the top) |
| Images | Add files under `public/assets/img/` and point to them from `content.js` |

## Run locally

```bash
npm install
npm run dev          # opens on http://localhost:8787
```

For a quick look without Cloudflare: `npx serve public`.

## Deploy to Cloudflare

```bash
npx wrangler login
npm run deploy       # publishes to https://daniel-ang-portfolio.<your-subdomain>.workers.dev
```

## Optional sign-in

Without secrets, the site is open to anyone with the link. To require a username and password, set two secrets (they are never stored in this repo):

```bash
npx wrangler secret put SITE_USER
npx wrangler secret put SITE_PASSWORD
```

Delete both secrets to open the site again.

## Notes

- Images come from the detailed design portfolio (2026).
- myBen is early-stage client work: no client data or screens are shown. Check with Studio20 before naming the client.
