# BrickSub

Plain-English game guides: release dates and times, PC system requirements, editions and prices, platforms,
crossplay and cross-save, demo downloads and FAQs. Checked against official publisher, developer and storefront
pages, with the game version/status and "Last updated" date on every page.

Live: <https://bricksub.com/> (main branch).

## Stack

Hugo (v0.172.3, no theme), plain CSS and a small vanilla JS countdown. No backend, no accounts, no database.
Pushing to `main` builds with `hugo --gc` and publishes `public/` to GitHub Pages (`.github/workflows/hugo.yml`).
Two scheduled data workflows keep the live pages current: `.github/workflows/steam-players.yml` snapshots Steam
player counts hourly into `data/players/<slug>.json`, and `.github/workflows/steam-prices.yml` snapshots regional
prices daily into `data/steam_prices.json`. Commits pushed with the workflow's `GITHUB_TOKEN` do not trigger `push`
workflows, so each one dispatches `hugo.yml` (`workflow_dispatch`) after it commits and the site rebuilds automatically.
Note: CI does **not** pass `--minify` — the AdSense snippets must stay byte-for-byte identical in the output.

```
hugo.toml                     site config (29 game sections + /games/, no taxonomies/RSS)
content/
  _index.md                   homepage metadata
  games/                      release calendar (/games/)
  <game>/                     hub (_index.md) + guides for the 29 Jan–Mar 2027 calendar games
                              (see data/games.json), plus ragnarok-online-3/ covered separately
                              outside the calendar
  about.md privacy.md contact.md
data/
  games.json                  the 29 tracked calendar games (Steam AppID, release dates, prices, platforms)
  players/<slug>.json         hourly Steam player-count snapshots (steam-players.yml)
  steam_prices.json           daily Steam regional prices (steam-prices.yml)
  steam/<slug>.json           Steam store metadata per game
layouts/                      baseof, home cards, section hub, guide single, ad partials, 404
static/assets/css/site.css    brand + layout + ad-slot rules (mobile ad slot min-height 288px)
static/assets/js/countdown.js release countdowns
assets/ads/                   AdSense snippets extracted verbatim from scripts/build_site.py (do not edit)
static/                       ads.txt, robots.txt, CNAME, verification files, consent assets, icons
old-urls.txt                  every URL from the pre-rebuild site + legacy bilingual site (for CF 301s)
scripts/                      fetch_steam.py + fetch_steam_prices.py (Steam data workflows),
                              papermod_ads.py --check and release_intel_gate.py --check (CI gates)
```

## Local build

```bash
hugo --cleanDestinationDir                   # rebuild with Hugo 0.172.3 extended (CI runs --gc --baseURL)
hugo server                                  # preview (use ?noga=1 on local tests)
python3 scripts/papermod_ads.py --check      # verify assets/ads/* still match scripts/build_site.py
python3 scripts/release_intel_gate.py --check   # every kept guide page needs >=3 confirmed facts
```

Use `?noga=1` for automated/local test visits so they do not count as ad traffic.

## Advertising and analytics

Google AdSense (`ca-pub-6092071115962598`, unit `4414926028`) and Google Analytics 4 (`G-6VNXQT4Z4Y`).
Consent Mode v2 defaults: denied in the EEA, UK, Switzerland, Canada, Turkey and Russia; granted elsewhere,
with a Cookie settings switch in the footer. `?noga=1` turns both off for the rest of the day, for testing.
Guide pages carry three content-flow ad slots (below the Short answer box, the in-article `{{< ad >}}`
shortcode and after the article) plus a desktop-only sticky right-rail slot; each hub carries one ad below
the info card and the same desktop rail. The homepage and the about/privacy/contact pages carry none.
Every page keeps a single `window.__dhGa` definition. Hub pages show the game's Steam header image
(`static/images/games/<slug>-header.webp`, 460×215) with an Image source credit, and that image is the
`og:image` / `twitter:image` for the hub and its guides; non-game pages use
`static/images/og-default.png` (1200×630). Every page's HTML `<title>` is ≤ 60 characters
(short `seo_title` front matter; the on-page `<h1>` keeps the full title).
The ad `<head>` snippet and ad-slot markup are read verbatim from `assets/ads/` (see AGENTS.md).

## Old URLs

The rebuild replaces the guides-only site and the older bilingual deals site. `old-urls.txt` in the repo root
lists every old URL (2,031 paths: `/articles/`, `/guides/`, `/category/`, `/tags/`, `/en/`, `/d/` and root
Chinese pages) for Cloudflare 301 redirects. New pages that keep the same path (`/about/`, `/privacy/`) should
not be redirected.
