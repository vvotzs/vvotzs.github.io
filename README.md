# BrickSub

Hand-checked guides to the things people get stuck on: eSIM setup and troubleshooting, cloud free tiers,
AI credits and limits, banking problems, and software giveaways. Every amount, step and deadline is traced
to the brand's own page, with the date it was checked.

Live: <https://bricksub.com/>

## Stack

Hugo + [PaperMod](https://github.com/adityatelange/hugo-PaperMod). No backend, no accounts, no database.
Pushing to `main` builds with `hugo --minify` and publishes to GitHub Pages (`.github/workflows/hugo.yml`).

```
hugo.toml                 site config
content/guides/*.md       the guides (page URL: /guides/<slug>/)
content/about.md          /about/  ·  privacy.md  /privacy/  ·  disclosure.md  /disclosure/
layouts/                  template overrides (head, single page, callouts, ad slot)
assets/css/extended/      brand tokens, ad slot, guide components
assets/ads/               AdSense snippet, extracted verbatim from scripts/build_site.py
static/                   ads.txt, robots.txt, CNAME, verification files, images, tool assets
```

## Local build

```bash
hugo server            # preview
hugo --minify          # build to public/
```

`python3 scripts/papermod_ads.py --check` verifies that the AdSense snippet in `assets/ads/` still matches
`scripts/build_site.py`, which is where the advertising code is maintained. The site must never hand-edit it.

## Advertising and analytics

Google AdSense (`ca-pub-6092071115962598`, unit `4414926028`) and Google Analytics 4 (`G-6VNXQT4Z4Y`).
Consent Mode v2 defaults: denied in the EEA, UK, Switzerland, Canada, Turkey and Russia; granted elsewhere,
with a Cookie settings switch in the footer. `?noga=1` turns both off for the rest of the day, for testing.

## History

The site started in December 2026 as a bilingual deals directory built by a Python generator
(`scripts/build_site.py` and friends, kept in the repo unused). On 16 December 2026 it was rebuilt as a
guides-only site on Hugo; `scripts/papermod_migrate.py` holds the conversion.
