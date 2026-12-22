#!/usr/bin/env python3
"""Fetch Steam store data, header art and live player counts for BrickSub's release-intel games.

The game list (slug, appid, name) lives in ``data/games.json``. Console-only
games listed with ``"appid": null`` have no Steam store page and are skipped.

What this script writes
-----------------------
* ``data/steam/<slug>.json``   - a trimmed snapshot of Steam's ``appdetails`` response:
  release date, price overview, publisher/developer, genres, platforms and the
  minimum/recommended PC requirements (as plain lists).
* ``static/images/games/<slug>-header.webp`` - the official Steam header image,
  converted to WebP and kept under 100 KB.
* ``data/players/<slug>.json`` - the latest live player count from Steam's
  ``GetNumberOfCurrentPlayers`` API plus a rolling history of snapshots
  (timestamp + count) used by the inline SVG chart on ``/<game>/player-count/``.
  Unreleased games have no Steam player stats yet; the API answers HTTP 404 with
  ``{"response":{"result":42}}``. That response is recorded as-is
  (``count: null``, ``result: 42``, ``http_status: 404``) and never turned into
  a made-up zero.

Usage
-----
    python3 scripts/fetch_steam.py                  # store snapshots + images + player counts
    python3 scripts/fetch_steam.py --players-only   # hourly GitHub Action: player counts only
    python3 scripts/fetch_steam.py --players-only --appid 1154030   # one game (debug)

No third-party HTTP library is needed. Pillow is only imported when header
images are refreshed (``--players-only`` does not need it).
"""
from __future__ import annotations

import argparse
import io
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAMES_FILE = ROOT / "data" / "games.json"
STEAM_DIR = ROOT / "data" / "steam"
PLAYERS_DIR = ROOT / "data" / "players"
IMAGES_DIR = ROOT / "static" / "images" / "games"

USER_AGENT = "BrickSubReleaseIntel/1.0 (https://bricksub.com; contact vvotzs@gmail.com)"
APP_DETAILS_URL = "https://store.steampowered.com/api/appdetails?appids={appid}&cc=us&l=en"
PLAYER_COUNT_URL = (
    "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid={appid}"
)
MAX_HISTORY = 720  # 30 days at one snapshot per hour
MAX_IMAGE_BYTES = 100 * 1024


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def load_games() -> list[dict]:
    payload = json.loads(GAMES_FILE.read_text(encoding="utf-8"))
    games = payload["games"] if isinstance(payload, dict) else payload
    return games


def steam_appid(game: dict) -> int | None:
    """Return the game's Steam AppID, or None for console-only entries."""
    raw = game.get("appid")
    if raw is None or raw == "":
        return None
    try:
        return int(raw)
    except (TypeError, ValueError):
        return None


def http_get(url: str, timeout: int = 30) -> tuple[int, bytes]:
    """Return (status code, body). HTTP errors are returned, not raised, so the
    player-count API's 404/result 42 response can be recorded honestly."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()


def fetch_appdetails(appid: int) -> dict:
    status, body = http_get(APP_DETAILS_URL.format(appid=appid))
    if status != 200:
        raise RuntimeError(f"appdetails HTTP {status} for appid {appid}")
    payload = json.loads(body.decode("utf-8"))
    entry = payload.get(str(appid), {})
    if not entry.get("success") or "data" not in entry:
        raise RuntimeError(f"appdetails returned success=false for appid {appid}")
    return entry["data"]


def trim_appdetails(data: dict, fetched_at: str) -> dict:
    """Keep the fields the site and its fact-checking need; drop marketing HTML blobs."""
    pc = data.get("pc_requirements") or {}
    return {
        "fetched_at": fetched_at,
        "appid": data.get("steam_appid"),
        "name": data.get("name"),
        "type": data.get("type"),
        "is_free": data.get("is_free"),
        "release_date": data.get("release_date"),
        "coming_soon": data.get("coming_soon"),
        "price_overview": data.get("price_overview"),
        "publishers": data.get("publishers"),
        "developers": data.get("developers"),
        "genres": [g.get("description") for g in data.get("genres", [])],
        "categories": [c.get("description") for c in data.get("categories", [])],
        "platforms": data.get("platforms"),
        "website": data.get("website"),
        "header_image_url": data.get("header_image"),
        "header_image": f"/images/games/{{slug}}-header.webp",
        "pc_requirements": {
            "minimum": pc.get("minimum"),
            "recommended": pc.get("recommended"),
        },
        "short_description": data.get("short_description"),
    }


def convert_header_to_webp(image_bytes: bytes, dest: Path) -> int:
    """Convert Steam's header image to WebP and keep it under 100 KB."""
    from PIL import Image

    img = Image.open(io.BytesIO(image_bytes))
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    img.load()

    for quality in (86, 80, 74, 68, 62, 56, 50, 44, 38, 32):
        buf = io.BytesIO()
        img.save(buf, format="WEBP", quality=quality, method=6)
        data = buf.getvalue()
        if len(data) <= MAX_IMAGE_BYTES:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            return len(data)
    raise RuntimeError(f"could not compress {dest.name} below {MAX_IMAGE_BYTES} bytes")


def update_game_assets(game: dict, fetched_at: str, skip_images: bool = False) -> dict:
    slug = game["slug"]
    appid = steam_appid(game)
    if appid is None:
        raise RuntimeError(f"{slug} has no Steam AppID")

    data = fetch_appdetails(appid)
    snapshot = trim_appdetails(data, fetched_at)
    snapshot["header_image"] = f"/images/games/{slug}-header.webp"
    STEAM_DIR.mkdir(parents=True, exist_ok=True)
    (STEAM_DIR / f"{slug}.json").write_text(
        json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    image_info = {"skipped": skip_images}
    if not skip_images:
        header_url = data.get("header_image")
        status, body = http_get(header_url, timeout=45)
        if status != 200:
            raise RuntimeError(f"header image HTTP {status} for {slug}: {header_url}")
        dest = IMAGES_DIR / f"{slug}-header.webp"
        size = convert_header_to_webp(body, dest)
        image_info = {"path": f"/images/games/{slug}-header.webp", "bytes": size}

    return {
        "slug": slug,
        "appid": appid,
        "name": data.get("name"),
        "release_date": (data.get("release_date") or {}).get("date"),
        "header_image": image_info,
    }


def update_players(game: dict, fetched_at: str) -> dict:
    slug = game["slug"]
    appid = steam_appid(game)
    if appid is None:
        raise RuntimeError(f"{slug} has no Steam AppID")
    path = PLAYERS_DIR / f"{slug}.json"
    PLAYERS_DIR.mkdir(parents=True, exist_ok=True)
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        state = {"slug": slug, "appid": appid, "name": game.get("name"), "history": []}
    state["history"] = state.get("history") or []

    status, body = http_get(PLAYER_COUNT_URL.format(appid=appid))
    try:
        payload = json.loads(body.decode("utf-8")) if body else {}
    except json.JSONDecodeError:
        payload = {}
    response = payload.get("response") or {}
    result = response.get("result")
    count = response.get("player_count")

    state["slug"] = slug
    state["appid"] = appid
    state["name"] = game.get("name")
    state["updated_at"] = fetched_at
    state["http_status"] = status
    state["result"] = result

    if status == 200 and result == 1 and isinstance(count, int):
        state["count"] = count
        state["status"] = "ok"
        state["note"] = None
        # Avoid duplicate snapshots inside the same timestamp second.
        if not state["history"] or state["history"][-1].get("t") != fetched_at:
            state["history"].append({"t": fetched_at, "count": count})
            state["history"] = state["history"][-MAX_HISTORY:]
    else:
        # Unreleased games answer HTTP 404 with {"response":{"result":42}}.
        state["count"] = None
        state["status"] = "unavailable"
        if result == 42 or status == 404:
            state["note"] = (
                "Steam GetNumberOfCurrentPlayers returned HTTP 404 with result 42: "
                "the game has not released yet, so Steam has no player stats to report."
            )
        else:
            state["note"] = (
                f"Steam GetNumberOfCurrentPlayers returned HTTP {status} result {result!r}."
            )

    path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return state


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--players-only",
        action="store_true",
        help="Only refresh data/players/*.json (used by the hourly GitHub Action).",
    )
    parser.add_argument(
        "--skip-images",
        action="store_true",
        help="Refresh Steam snapshots without downloading header images.",
    )
    parser.add_argument("--appid", type=int, default=None, help="Limit the run to one Steam AppID.")
    args = parser.parse_args()

    all_games = load_games()
    games = []
    for g in all_games:
        if steam_appid(g) is None:
            print(f"[steam] {g.get('slug')}: skipped (no Steam AppID)")
            continue
        games.append(g)
    if args.appid:
        games = [g for g in games if steam_appid(g) == args.appid]
        if not games:
            print(f"No game with appid {args.appid} in {GAMES_FILE}", file=sys.stderr)
            return 2

    fetched_at = utc_now_iso()
    results = []
    for game in games:
        if not args.players_only:
            asset = update_game_assets(game, fetched_at, skip_images=args.skip_images)
            print(
                f"[steam] {game['slug']}: {asset['release_date']} · header "
                f"{asset['header_image'].get('bytes', 'skipped')}"
            )
        state = update_players(game, fetched_at)
        if state["status"] == "ok":
            print(f"[players] {game['slug']}: {state['count']} online ({fetched_at})")
        else:
            print(f"[players] {game['slug']}: unavailable (HTTP {state['http_status']}, result {state['result']})")
        results.append(state)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
