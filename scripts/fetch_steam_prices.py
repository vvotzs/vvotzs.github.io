#!/usr/bin/env python3
"""Fetch Steam regional price_overview for all ten tracked games.

The script calls the public Steam store endpoint

    https://store.steampowered.com/api/appdetails?appids=<id>&cc=<cc>&filters=price_overview

for the ten games on BrickSub (Ananta 4814120, Armatus 3660710, Danganronpa 2x2
3751230, Stranger Than Heaven 4260840, TankRat 1637460, Titan Quest II 1154030,
Witchbrook 1846700, Warhammer 40,000: Dark Heresy 3710600, Tropico 7 1853440 and
Fate/EXTRA Record 2155070) in these countries, in order: us, gb, de, in, br, tr,
jp, au, ca.

It writes ``data/steam_prices.json`` and is run once a day by
``.github/workflows/steam-prices.yml``. Unreleased games with no price yet come
back as ``{"success": true, "data": []}``; that is stored honestly as
``available: false`` with null price fields (no invented price). If a request
fails, any earlier value for that country is kept and the script exits non-zero
so the scheduled run reports the problem.

Usage:
    python3 scripts/fetch_steam_prices.py
"""
from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "steam_prices.json"

USER_AGENT = "BrickSubReleaseIntel/1.0 (https://bricksub.com; contact vvotzs@gmail.com)"
API_URL = (
    "https://store.steampowered.com/api/appdetails"
    "?appids={appid}&cc={cc}&filters=price_overview"
)

APPS = [
    {"appid": 4814120, "slug": "ananta", "name": "Ananta", "is_free": True},
    {"appid": 3660710, "slug": "armatus", "name": "Armatus", "is_free": False},
    {"appid": 3751230, "slug": "danganronpa-2x2", "name": "Danganronpa 2x2", "is_free": False},
    {"appid": 4260840, "slug": "stranger-than-heaven", "name": "Stranger Than Heaven", "is_free": False},
    {"appid": 1637460, "slug": "tankrat", "name": "TankRat", "is_free": False},
    {"appid": 1154030, "slug": "titan-quest-2", "name": "Titan Quest II", "is_free": False},
    {"appid": 1846700, "slug": "witchbrook", "name": "Witchbrook", "is_free": False},
    {"appid": 3710600, "slug": "warhammer-40000-dark-heresy", "name": "Warhammer 40,000: Dark Heresy", "is_free": False},
    {"appid": 1853440, "slug": "tropico-7", "name": "Tropico 7", "is_free": False},
    {"appid": 2155070, "slug": "fate-extra-record", "name": "Fate/EXTRA Record", "is_free": False},
]
COUNTRIES = ["us", "gb", "de", "in", "br", "tr", "jp", "au", "ca"]


def utc_now() -> datetime:
    return datetime.now(timezone.utc).replace(microsecond=0)


def load_previous() -> dict:
    if not OUT.exists():
        return {}
    try:
        return json.loads(OUT.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def fetch_region(appid: int, cc: str) -> dict | None:
    """Return the price_overview dict, or None when Steam lists no price yet."""
    url = API_URL.format(appid=appid, cc=cc)
    req = urllib.request.Request(
        url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        if resp.status != 200:
            raise RuntimeError(f"HTTP {resp.status}")
        payload = json.loads(resp.read().decode("utf-8"))
    entry = payload.get(str(appid), {})
    if not entry.get("success"):
        raise RuntimeError(f"success=false for appid {appid} cc={cc}")
    data = entry.get("data")
    # Steam answers {"success": true, "data": []} when the app has no price yet.
    if isinstance(data, list):
        return None
    price = (data or {}).get("price_overview")
    if not price:
        return None
    return {
        "currency": price.get("currency"),
        "initial": price.get("initial"),
        "final": price.get("final"),
        "discount_percent": price.get("discount_percent", 0),
        "initial_formatted": price.get("initial_formatted") or "",
        "final_formatted": price.get("final_formatted") or "",
    }


def main() -> int:
    now = utc_now()
    checked_date = now.strftime("%Y-%m-%d")
    previous = load_previous()
    prev_apps = previous.get("apps", {}) if isinstance(previous, dict) else {}

    result = {
        "updated": checked_date,
        "updated_utc": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "Steam store",
        "countries": COUNTRIES,
        "apps": {},
    }

    errors: list[str] = []
    for app in APPS:
        appid = app["appid"]
        prev_regions = (
            prev_apps.get(str(appid), {}).get("regions", {})
            if isinstance(prev_apps, dict)
            else {}
        )
        regions: dict[str, dict] = {}
        for cc in COUNTRIES:
            price = None
            ok = False
            last_err = ""
            for attempt in range(2):
                try:
                    price = fetch_region(appid, cc)
                    ok = True
                    break
                except (urllib.error.URLError, TimeoutError, OSError, ValueError, RuntimeError) as exc:
                    last_err = str(exc)
                    if attempt == 0:
                        time.sleep(1.5)
            if ok:
                if price is None:
                    regions[cc] = {
                        "available": False,
                        "currency": None,
                        "initial": None,
                        "final": None,
                        "discount_percent": None,
                        "initial_formatted": "",
                        "final_formatted": "",
                        "checked": checked_date,
                    }
                else:
                    regions[cc] = {"available": True, **price, "checked": checked_date}
            elif cc in prev_regions:
                regions[cc] = prev_regions[cc]
                errors.append(f"{app['slug']}/{cc}: kept previous value ({last_err})")
            else:
                regions[cc] = {
                    "available": False,
                    "currency": None,
                    "initial": None,
                    "final": None,
                    "discount_percent": None,
                    "initial_formatted": "",
                    "final_formatted": "",
                    "checked": None,
                    "error": last_err,
                }
                errors.append(f"{app['slug']}/{cc}: {last_err}")
        result["apps"][str(appid)] = {
            "slug": app["slug"],
            "name": app["name"],
            "is_free": app["is_free"],
            "regions": regions,
        }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    priced = sum(
        1
        for a in result["apps"].values()
        for r in a["regions"].values()
        if r.get("available")
    )
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(result['apps'])} apps, {len(COUNTRIES)} countries, {priced} live prices.")
    if errors:
        print("Errors:", file=sys.stderr)
        for e in errors:
            print("  -", e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
