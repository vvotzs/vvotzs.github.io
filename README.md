# BrickSub

Plain-English game guides: release dates and times, PC system requirements, editions and prices, platforms,
crossplay and cross-save, demo downloads and FAQs. Checked against official publisher, developer and storefront
pages, with the game version/status and "Last updated" date on every page.

Live: <https://bricksub.com/> (main branch — this rebuild lives on `rebuild-game-guides-20261218` until approved).

## Stack

Hugo (v0.172.3, no theme), plain CSS and a small vanilla JS countdown. No backend, no accounts, no database.
Pushing to `main` builds with `hugo --gc` and publishes `public/` to GitHub Pages (`.github/workflows/hugo.yml`).
Note: CI does **not** pass `--minify` — the AdSense snippets must stay byte-for-byte identical in the output.

```
hugo.toml                     site config (3 game sections, no taxonomies/RSS)
content/
  _index.md                   homepage metadata
  stranger-than-heaven/       hub (_index.md) + 8 guides (Prologue Demo + launch guides)
  ananta/                     hub + 5 guides
  titan-quest-2/              hub + 5 guides
  about.md privacy.md contact.md
layouts/                      baseof, home cards, section hub, guide single, ad partials, 404
static/assets/css/site.css    brand + layout + ad-slot rules (mobile ad slot min-height 288px)
static/assets/js/countdown.js release countdowns
assets/ads/                   AdSense snippets extracted verbatim from scripts/build_site.py (do not edit)
static/                       ads.txt, robots.txt, CNAME, verification files, consent assets, icons
old-urls.txt                  every URL from the pre-rebuild site + legacy bilingual site (for CF 301s)
```

## Local build

```bash
/workspace/bin/hugo --cleanDestinationDir    # build to public/
hugo server                                  # preview (use ?noga=1 on local tests)
python3 scripts/papermod_ads.py --check      # verify assets/ads/* still match scripts/build_site.py
```

Use `?noga=1` for automated/local test visits so they do not count as ad traffic.

## Advertising and analytics

Google AdSense (`ca-pub-6092071115962598`, unit `4414926028`) and Google Analytics 4 (`G-6VNXQT4Z4Y`).
Consent Mode v2 defaults: denied in the EEA, UK, Switzerland, Canada, Turkey and Russia; granted elsewhere,
with a Cookie settings switch in the footer. `?noga=1` turns both off for the rest of the day, for testing.
Guide pages carry three content-flow ad slots (below the Short answer box, the in-article `{{< ad >}}`
shortcode and after the article) plus a desktop-only sticky right-rail slot; each hub carries one ad below
the info card and the same desktop rail. The homepage and the about/privacy/contact pages carry none.
Every page keeps a single `window.__dhGa` definition. Hub pages show the game's official key art
(`static/images/<game>-key-art.webp`, ≤100KB) with an Image source credit, and that image is the
`og:image` / `twitter:image` for the hub and its guides. Every page's HTML `<title>` is ≤ 60 characters
(short `seo_title` front matter; the on-page `<h1>` keeps the full title).
The ad `<head>` snippet and ad-slot markup are read verbatim from `assets/ads/` (see AGENTS.md).

## Old URLs

The rebuild replaces the guides-only site and the older bilingual deals site. `old-urls.txt` in the repo root
lists every old URL (2,031 paths: `/articles/`, `/guides/`, `/category/`, `/tags/`, `/en/`, `/d/` and root
Chinese pages) for Cloudflare 301 redirects. New pages that keep the same path (`/about/`, `/privacy/`) should
not be redirected.
