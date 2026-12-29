#!/usr/bin/env python3
"""Release-intel page gate — only pages with >= 3 confirmed facts are published.

Station-owner rule (2026-12-18): a topic gets its own page only when there is
real, confirmed information. Pages whose main content is "Not yet announced"
are not generated; the topic moves into that game's hub FAQ as one line.

Hard rules, applied before the fact count:
  * single-player games (no online / multiplayer) get no /crossplay/ page;
  * unreleased games without official patch notes get no /patch-notes/ page;
  * games whose preload date has not been announced get no /preload/ page;
  * unreleased games without real Steam player data (API result 42) get no
    /player-count/ page;
  * a free game with no official redeem codes gets no /codes/ page;
  * a new /crossplay/ page is skipped when the legacy /platforms-crossplay/
    page (already submitted to Search Console) covers crossplay for that game.

Fact gate: CONFIRMED_FACTS[slug][page] lists the concrete, confirmed items the
page would contain. Fewer than 3 -> the standalone page is skipped and the
matching FAQ_LINES item is written into the game hub's FAQ section.

Usage:
  python3 scripts/release_intel_gate.py            # apply decisions to content/
  python3 scripts/release_intel_gate.py --check    # verify + print manifest (CI build log)
  python3 scripts/release_intel_gate.py --list     # print manifest only
"""
from __future__ import annotations

import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
PLAYERS = ROOT / "data" / "players"

# SEO meta hard gate on Hugo build output (public/**/*.html), measured after
# HTML entity decoding and whitespace collapsing.
TITLE_MAX = 60
DESC_MAX = 155
_TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)
_META_RE = re.compile(r"<meta\b[^>]*>", re.I)
_REFRESH_RE = re.compile(r"<meta\b[^>]*http-equiv\s*=\s*[\"']?refresh\b", re.I)
_ATTR_RE = re.compile(r"([a-zA-Z_:][-a-zA-Z0-9_:.]*)\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s>]+))")
# Not SEO content pages: the 404 template (and static files with no <head>,
# such as the Search Console verification file).
_SEO_SKIP = {"public/404.html"}

# Candidate topic pages evaluated for every game. Other existing pages
# (faq, platforms-crossplay, demo-*) are legacy URLs kept as they are.
TOPIC_PAGES = ["release-date", "system-requirements", "editions", "preload",
               "game-pass", "crossplay", "patch-notes", "player-count"]
EXTRA_PAGES = {"ananta": ["codes"], "tankrat": ["demo"]}

# Per-game hard-rule inputs (checked against official sources on 2026-12-18).
# live Steam player data is read from data/players/<slug>.json (count != null).
GAMES = {
    "armatus": {
        "single_player": True,
        "official_patch_notes": False,
        "preload_announced": False,
        "official_codes": None,
        "legacy_platforms_page": False,
    },
    "danganronpa-2x2": {
        "single_player": True,
        "official_patch_notes": False,
        "preload_announced": False,
        "official_codes": None,
        "legacy_platforms_page": False,
    },
    "fate-extra-record": {
        "single_player": True,
        "official_patch_notes": False,
        "preload_announced": False,
        "official_codes": None,
        "legacy_platforms_page": False,
    },
    "stranger-than-heaven": {
        "single_player": True,
        "official_patch_notes": False,
        "preload_announced": False,
        "official_codes": None,
        "legacy_platforms_page": True,
    },
    "ananta": {
        "single_player": False,
        "official_patch_notes": False,
        "preload_announced": False,
        "official_codes": 0,
        "legacy_platforms_page": True,
    },
    "tankrat": {
        "single_player": True,
        "official_patch_notes": False,
        "preload_announced": False,
        "official_codes": None,
        "legacy_platforms_page": False,
    },
    "titan-quest-2": {
        "single_player": False,
        "official_patch_notes": True,
        "preload_announced": False,
        "official_codes": None,
        "legacy_platforms_page": True,
    },
    "tropico-7": {
        "single_player": True,
        "official_patch_notes": False,
        "preload_announced": False,
        "official_codes": None,
        "legacy_platforms_page": False,
    },
    "warhammer-40000-dark-heresy": {
        "single_player": False,
        "official_patch_notes": False,
        "preload_announced": False,
        "official_codes": None,
        "legacy_platforms_page": False,
    },
    "witchbrook": {
        "single_player": False,
        "official_patch_notes": False,
        "preload_announced": False,
        "official_codes": None,
        "legacy_platforms_page": False,
    },
}

# Confirmed fact inventory per game and page (each entry = one confirmed item
# the page actually states, verified against official sources Dec 18, 2026).
FACTS: dict[str, dict[str, list[str]]] = {
    "armatus": {
        "release-date": [
            "Launches Thursday, January 7, 2027 on all platforms",
            "US PlayStation Store lists a PS5 unlock at 17:00 UTC",
            "Regional unlock times for 7 time zones",
            "Platforms: PC (Steam, Epic, Microsoft Store), PS5, Xbox Series X|S, Switch 2",
            "No separate global unlock hour announced for Steam, Xbox or Switch 2",
        ],
        "system-requirements": [
            "Minimum OS: Windows 10/11; recommended: Windows 11",
            "Minimum CPU: Intel Core i5-8400 or AMD Ryzen 5 2600",
            "Recommended CPU: Intel Core i5-12600K or AMD Ryzen 5 5600X",
            "Memory: 16 GB minimum / 32 GB recommended",
            "Storage: 60 GB available space",
            "DirectX 12; 1080p Low 30+ fps minimum, 1080p High 60+ fps recommended",
        ],
        "editions": [
            "$29.99 digital across all platforms (PS5, Xbox Series X|S, Switch 2, Steam, Epic, Microsoft Store)",
            "Physical PS5, Xbox Series X|S and Switch 2 editions launch January 7, 2027",
            "Switch 2 physical release is on a game cartridge, not a key card",
            "No Deluxe or Collector's Edition announced; regional prices not finalised everywhere",
        ],
        "game-pass": [
            "Xbox Series X|S day-one Xbox Game Pass (launches January 7, 2027)",
            "Launch date January 7, 2027 on Xbox Series X|S",
            "PS5 version sold separately at $29.99 digital; no PS Plus catalog release",
        ],
        "preload": [
            "Steam lists 60 GB of storage space",
        ],
        "crossplay": [],
        "patch-notes": [],
        "player-count": [],
    },
    "danganronpa-2x2": {
        "release-date": [
            "Launches Thursday, January 14, 2027",
            "US PlayStation Store lists 08:00 UTC; US Microsoft Store lists 05:00 UTC",
            "Steam lists January 13, 2027 (date only), explained in the page",
            "Regional unlock times for 7 time zones",
            "Platforms: PC (Steam, Epic), PS5, Xbox Series X|S, Switch, Switch 2",
        ],
        "system-requirements": [
            "Steam minimum and recommended PC specs table",
            "Storage: 30 GB (40 GB with the Digital Deluxe Edition contents app)",
            "Steam recommends an SSD",
        ],
        "editions": [
            "$59.99 Standard Edition",
            "$79.99 Digital Deluxe Edition with the Digital Deluxe App",
            "$139.99 physical Psycho Tropical Vacation Package",
            "Jabberwock Souvenir Set pre-purchase bonus until January 14, 2027 at 3:00 UTC",
        ],
        "preload": [
            "Steam lists 30 GB (40 GB with Digital Deluxe contents app) of storage",
        ],
        "game-pass": [],
        "crossplay": [],
        "patch-notes": [],
        "player-count": [],
    },
    "fate-extra-record": {
        "release-date": [
            "Launches Thursday, January 28, 2027",
            "US PlayStation Store lists 05:00 UTC; UK PlayStation Store lists 00:00 UTC",
            "Regional unlock times for 7 time zones",
            "Platforms: PC (Steam), PS5, PS4, Switch, Switch 2",
            "Free demo launched December 18, 2026; save carries over on the same platform",
        ],
        "system-requirements": [
            "Steam minimum and recommended PC specs table",
            "Storage: 31 GB available space",
            "Steam lists DirectX 12 requirements",
        ],
        "editions": [
            "$59.99 digital Standard Edition",
            "$79.99 Digital Deluxe Edition (BGM pack, three outfit sets, digital soundtrack and art book)",
            "Physical Standard $59.99 and Limited Edition $89.99 via XSEED Games / Marvelous Europe",
            "Steam pre-order bonus: Tsukumihara Academy Uniform outfit",
        ],
        "preload": [
            "Steam lists 31 GB of storage",
        ],
        "game-pass": [],
        "crossplay": [],
        "patch-notes": [],
        "player-count": [],
    },
    "stranger-than-heaven": {
        "release-date": [
            "Launches Friday, January 15, 2027",
            "US PlayStation Store and Steam list a 05:00 UTC unlock",
            "Regional unlock times for 7 time zones",
            "Platforms: PS5, Xbox Series X|S, Xbox on PC, Xbox Cloud Gaming, Game Pass, Steam",
            "Prologue Demo out now on PS5 and Xbox Series X|S; PC demo arrives at launch",
        ],
        "system-requirements": [
            "Minimum: Windows 11 64-bit, Intel Core i5-8400 or AMD Ryzen 5 2500X, 10 GB RAM",
            "Minimum GPU: NVIDIA RTX 2060 6GB or AMD RX 5600 XT 6GB",
            "Recommended tier listed on Steam (1080p High, 60 FPS)",
            "Storage listed on Steam",
        ],
        "editions": [
            "$69.99 Standard Edition",
            "$89.99 Deluxe Edition",
            "Limited physical Collector's Edition with vinyl record, SteelBook and collectibles",
            "Pre-order bonus: Dosu: Kagekiri",
        ],
        "game-pass": [
            "Day-one Xbox Game Pass on Xbox Series X|S (January 15, 2027)",
            "PC Game Pass on Xbox on PC",
            "Xbox Cloud Gaming supported",
            "Xbox Play Anywhere title",
            "No PS Plus catalog release; Standard $69.99 / Deluxe $89.99",
        ],
        "preload": [
            "Steam lists 65 GB of storage",
        ],
        "crossplay": [],
        "patch-notes": [],
        "player-count": [],
    },
    "ananta": {
        "release-date": [
            "Launches Friday, January 15, 2027 at 02:00 UTC",
            "Free to play on PC (Steam and NetEase client), PS5, iOS and Android",
            "Regional release times for 7 time zones",
            "Pre-registration open with milestone rewards",
            "PS5 Pre-Order Supply Pack $9.99 / £10.00",
        ],
        "system-requirements": [
            "Global Steam listing: Windows 10/11 64-bit only; processor and graphics marked TBD",
            "NetEase's Chinese TapTap listing gives minimum and recommended PC specs",
            "TapTap storage: 40 GB minimum, 100 GB recommended (Chinese client, not confirmed for global)",
        ],
        "editions": [
            "Free to play on PC, PS5, iOS and Android",
            "$9.99 US / £10.00 UK PS5 Pre-Order Supply Pack with listed items",
            "Free pre-registration milestone rewards",
            "Optional in-game purchases; no early access",
        ],
        "preload": [
            "Chinese PC client (TapTap listing): 40 GB minimum, 100 GB recommended",
            "Global Steam storage figure not yet announced",
        ],
        "game-pass": [],
        "crossplay": [
            "Steam categories include Cross-Platform Multiplayer, Online Co-op and Multi-player",
        ],
        "patch-notes": [],
        "player-count": [],
        "codes": [],
    },
    "tankrat": {
        "release-date": [
            "Launches Friday, January 15, 2027",
            "US PlayStation Store lists 05:00 UTC; Steam lists the date only",
            "Regional unlock times for 7 time zones",
            "Platforms: PC (Steam, Epic Games Store) and PS5",
            "Free Steam demo released December 10, 2026",
        ],
        "system-requirements": [
            "Minimum OS: Windows 10; recommended: Windows 11",
            "Minimum CPU: Intel Core i7-8700K or AMD Ryzen 5 2700X",
            "Minimum GPU: NVIDIA GeForce GTX 1070 Ti / Intel Arc A750 / AMD Radeon RX 5700 XT",
            "Memory: 8 GB minimum / 12 GB recommended",
            "Storage: 45 GB available space",
        ],
        "editions": [],
        "preload": [
            "Steam lists 45 GB for the full game (27 GB for the demo)",
        ],
        "game-pass": [],
        "crossplay": [],
        "patch-notes": [],
        "player-count": [],
        "demo": [
            "Free Steam demo released December 10, 2026, alongside the cast reveal trailer (Alex Jordan as Whitaker, Neil Newbon as Cyril)",
            "Demo covers the first level, The Grid; Steam (Windows) only so far, no Epic Games Store or PS5 demo announced",
            "Demo patch 0.0.90638 (December 18, 2026): stability/crash and collision fixes, HUD readability, DLSS 310.9.16 / FSR 4.1.2 / XeSS 3.0.2",
            "Demo patch 0.0.90705 (December 19, 2026): outdated-driver pop-up, blurry Photo Mode shots as a Shell, tutorial battery outlines",
            "Kepler Interactive announced 500,000 Steam wishlists on December 21, 2026",
            "Full game launches January 15, 2027 on PS5 and PC (Steam, Epic Games Store); demo save transfer not yet announced",
        ],
    },
    "titan-quest-2": {
        "release-date": [
            "Version 1.0 launches Tuesday, January 19, 2027",
            "PC is in Early Access now on Steam and Epic Games Store",
            "Console pre-orders include 96 hours of advance access from January 15, 2027",
            "Platforms: PC (Steam, Epic Games Store), PS5, Xbox Series X|S",
            "Console Standard $59.99 / Ultimate $79.99",
        ],
        "system-requirements": [
            "Minimum: Windows 10/11 64-bit, Intel Core i5-8600K or AMD Ryzen 5 2600X",
            "Memory: 16 GB RAM minimum",
            "Minimum GPU with 8 GB VRAM listed on Steam",
            "Recommended PC requirements listed on Steam",
            "Storage requirement listed on Steam (SSD required)",
        ],
        "editions": [
            "PC Early Access $39.99/€39.99 (34% off at $26.39 in the Steam Winter Sale); 1.0 price $49.99/€49.99",
            "Console Standard $59.99/€59.99 with 96 hours advance access and Cosmic Turtle Companion",
            "Console Ultimate $79.99/€79.99 includes the original Titan Quest plus Ragnarök and Atlantis",
            "Collector's Edition $149.99/€149.99/£129.99 with Nemesis statue, banner, artbook and soundtrack CD",
            "Chelonaki companion free for Early Access buyers before January 19, 2027",
        ],
        "preload": [
            "Steam lists 50 GB storage (SSD required)",
            "PC Early Access is live now",
            "Console pre-order advance access starts January 15, 2027 at 14:00 UTC",
        ],
        "game-pass": [
            "PS5 store marks PS Plus required for online play",
            "PS5 supports up to 4 online players",
        ],
        "crossplay": [
            "PC Early Access has online co-op with a lobby browser (added November 25, 2026)",
            "Co-op up to four players online (PS Store: up to 4 online players with PS Plus)",
        ],
        "patch-notes": [
            "December 17, 2026 — Titan Quest II 1.0 Deep Dive",
            "December 1, 2026 — free Chelonaki turtle companion for Early Access buyers",
            "November 26, 2026 — Multiplayer Lobbies hotfix (build 0.7.2-public.147497)",
            "November 25, 2026 — Early Access Feature Update: 29 epic armors, lobby browser, mastery search",
            "November 5, 2026 — Hero Monsters and Buff Shrines Hotfix 1",
            "October 29, 2026 — Hero Monsters and Buff Shrines feature update",
        ],
        "player-count": [
            "Latest Steam snapshot: 327 players online (2026-12-18 05:17 UTC)",
            "Six hourly snapshots recorded (310 to 330)",
            "Peak in window: 330 players",
            "Low in window: 310 players",
            "Official Steam GetNumberOfCurrentPlayers endpoint for AppID 1154030",
        ],
    },
    "tropico-7": {
        "release-date": [
            "Launches Thursday, January 28, 2027",
            "US PlayStation Store and Xbox store list a 14:00 UTC unlock; Steam lists date only",
            "Regional unlock times for 7 time zones",
            "Platforms: PC (Steam, Epic), Xbox on PC, Xbox Series X|S, PS5, Switch 2",
            "Xbox Game Pass Ultimate and PC Game Pass on day one",
        ],
        "system-requirements": [
            "Minimum and recommended OS listed on Steam",
            "Minimum and recommended CPU listed on Steam",
            "Memory: 8 GB minimum listed on Steam",
            "Graphics requirements listed on Steam",
            "Storage: 40 GB available space",
        ],
        "editions": [
            "Standard Edition $54.99 / €54.99 / £49.99 with 10% pre-order discount",
            "Deluxe Edition $69.99 / €69.99 / £59.99 with 48-hour advance access from January 26, 2027",
            "Deluxe Edition physical retail at $69.99 / €69.99 / £59.99 on January 28, 2027",
            "Special Edition announced for Nintendo Switch 2",
            "Every pre-order includes the Supervillain Outfit",
        ],
        "preload": [
            "Steam lists 40 GB of storage",
            "Deluxe pre-orders get 48 hours of advance access from January 26, 2027",
        ],
        "game-pass": [
            "Xbox Game Pass Ultimate and PC Game Pass on day one (January 28, 2027)",
            "PS5 Standard Edition $54.99 list with 10% PS Plus member pre-order discount",
            "No PS Plus catalog release announced",
            "Also on PC (Steam, Epic), Xbox on PC, Xbox Series X|S, PS5 and Switch 2 on January 28, 2027",
        ],
        "crossplay": [],
        "patch-notes": [],
        "player-count": [],
    },
    "warhammer-40000-dark-heresy": {
        "release-date": [
            "Launches Thursday, January 28, 2027",
            "Platforms: PC (Steam, GOG, Epic Games Store), PS5, Xbox Series X|S; Switch 2 later",
            "No launch hour announced; regional times all show date only",
            "Boxed PS5 and Switch 2 editions dated April 30, 2027",
            "Founder's Packs on sale on Owlcat's official site until early January 2027",
        ],
        "system-requirements": [
            "Minimum OS: Windows 10; recommended: Windows 10",
            "Minimum CPU: Intel Core i5-7600 or AMD Ryzen 5 1600; recommended i5-12600 or Ryzen 5 5600",
            "Memory: 8 GB minimum / 16 GB recommended",
            "Minimum GPU: GTX 1060 or RX 580; recommended RTX 3060 Ti or RX 6700 XT",
            "Storage: 100 GB available space",
        ],
        "editions": [
            "Core Digital Pack $39.99",
            "Premium Digital Pack $49.99",
            "Developers Digital Pack $79",
            "Collector's Edition $289",
            "Boxed PS5 edition $59.99 / £49.99 / €59.99 and boxed Switch 2 edition $69.99 / £59.99 / €69.99, both April 30, 2027",
        ],
        "preload": [
            "Steam lists 100 GB of storage",
        ],
        "game-pass": [
            "Founder's Pack buyers choose a PC, PS5 or Xbox Series X|S digital key at release",
            "Closed beta is PC only",
        ],
        "crossplay": [
            "Steam categories list Online Co-op",
            "Owlcat's site says play solo or team up with a friend in co-op",
        ],
        "patch-notes": [],
        "player-count": [],
    },
    "witchbrook": {
        "release-date": [
            "Launches Thursday, January 28, 2027",
            "US PlayStation Store shows 12:00 UTC in a date-only listing (unconfirmed hour)",
            "Regional times from the PS Store listing",
            "Platforms: PC (Steam, Microsoft Store), PS5, Xbox One, Xbox Series X|S, Switch, Switch 2",
            "Chucklefish confirmed the game has gone gold in December 2026",
        ],
        "system-requirements": [
            "Minimum OS: Windows 10+, 64-bit only; DirectX 11",
            "Minimum CPU: quad-core CPU; 8 GB RAM",
            "Minimum GPU: DX11 compatible card with at least 4 GB VRAM",
            "Storage: 2 GB available space",
        ],
        "editions": [
            "$24.99 US digital launch price",
            "Physical Standard Edition and Collector's Edition planned a little while after the digital release",
            "Pre-orders not open yet (wishlist only on Steam, PlayStation and Xbox)",
        ],
        "preload": [
            "Steam lists 2 GB of storage",
        ],
        "game-pass": [
            "Xbox Game Pass day one (January 28, 2027)",
            "Xbox Play Anywhere title with Xbox cloud saves",
            "PS5 version $24.99; no PS Plus catalog release announced",
            "PS Plus required for online co-op on PS5 (online-play requirement)",
        ],
        "crossplay": [
            "Online co-op for up to four players",
            "Stores list one player per system plus online play",
            "Xbox store lists Xbox cross-platform multiplayer within the Xbox ecosystem (Xbox One / Series / Xbox on PC)",
        ],
        "patch-notes": [],
        "player-count": [],
    },
}

# Hub FAQ items for every skipped topic (one sentence each). The "topic" key
# ties each line to the skipped standalone page it replaces.
FAQ_LINES: dict[str, list[dict[str, str]]] = {
    "armatus": [
        {"topic": "preload", "q": "Can I preload Armatus?",
         "a": "Preload has not been announced for any platform; Steam lists a 60 GB storage requirement."},
        {"topic": "crossplay", "q": "Does Armatus have crossplay?",
         "a": "No — Armatus is a single-player game with no multiplayer or co-op mode, and no cross-save has been announced."},
        {"topic": "patch-notes", "q": "Are there Armatus patch notes?",
         "a": "Not yet — Armatus launches January 7, 2027, so there are no post-launch patch notes."},
        {"topic": "player-count", "q": "How many people are playing Armatus on Steam?",
         "a": "No live player count yet — the game has not launched, and Steam does not publish live player counts for unreleased games; the chart starts after release."},
    ],
    "danganronpa-2x2": [
        {"topic": "preload", "q": "Can I preload Danganronpa 2x2?",
         "a": "Preload has not been announced for any platform; Steam lists 30 GB of storage (40 GB with the Digital Deluxe contents app)."},
        {"topic": "game-pass", "q": "Is Danganronpa 2x2 on Xbox Game Pass or PS Plus?",
         "a": "No — no Xbox Game Pass or PS Plus catalog release has been announced, and the game is offline single-player."},
        {"topic": "crossplay", "q": "Does Danganronpa 2x2 have crossplay?",
         "a": "No — Danganronpa 2x2 is a single-player game with no multiplayer or co-op mode, and no cross-save has been announced."},
        {"topic": "patch-notes", "q": "Are there Danganronpa 2x2 patch notes?",
         "a": "Not yet — the game launches January 14, 2027, so there are no post-launch patch notes."},
        {"topic": "player-count", "q": "How many people are playing Danganronpa 2x2 on Steam?",
         "a": "No live player count yet — the game has not launched, and Steam does not publish live player counts for unreleased games."},
    ],
    "fate-extra-record": [
        {"topic": "preload", "q": "Can I preload Fate/EXTRA Record?",
         "a": "Preload has not been announced for any platform; Steam lists 31 GB of storage."},
        {"topic": "game-pass", "q": "Is Fate/EXTRA Record on Xbox Game Pass or PS Plus?",
         "a": "No — no Xbox Game Pass or PS Plus catalog release has been announced, and the game is single-player with offline play."},
        {"topic": "crossplay", "q": "Does Fate/EXTRA Record have crossplay?",
         "a": "No — Fate/EXTRA Record is a single-player game with no multiplayer or co-op mode, and no cross-save has been announced."},
        {"topic": "patch-notes", "q": "Are there Fate/EXTRA Record patch notes?",
         "a": "Not yet — the game launches January 28, 2027, so there are no post-launch patch notes."},
        {"topic": "player-count", "q": "How many people are playing Fate/EXTRA Record on Steam?",
         "a": "No live player count yet — the game has not launched, and Steam does not publish live player counts for unreleased games."},
    ],
    "stranger-than-heaven": [
        {"topic": "preload", "q": "Can I preload Stranger Than Heaven?",
         "a": "Preload has not been announced for any platform; Steam lists 65 GB of storage."},
        {"topic": "crossplay", "q": "Does Stranger Than Heaven have crossplay?",
         "a": "No — it is a single-player game with no multiplayer or co-op mode, and cross-save details are in the platforms, crossplay and cross-save guide."},
        {"topic": "patch-notes", "q": "Are there Stranger Than Heaven patch notes?",
         "a": "Not yet — the game launches January 15, 2027, so there are no post-launch patch notes."},
        {"topic": "player-count", "q": "How many people are playing Stranger Than Heaven on Steam?",
         "a": "No live player count yet — the game has not launched, and Steam does not publish live player counts for unreleased games."},
    ],
    "ananta": [
        {"topic": "preload", "q": "Can I preload Ananta?",
         "a": "Preload has not been announced; NetEase's Chinese TapTap listing mentions 40 GB minimum and 100 GB recommended, while the global Steam storage figure is not yet announced."},
        {"topic": "game-pass", "q": "Is Ananta on Xbox Game Pass or PS Plus?",
         "a": "No — Ananta is free to play on PC, PS5, iOS and Android, there is no Xbox version, and no Game Pass or PS Plus catalog release has been announced."},
        {"topic": "crossplay", "q": "Does Ananta have crossplay?",
         "a": "Steam lists Cross-Platform Multiplayer and Online Co-op, but NetEase has not detailed which platforms share play and cross-save has not been announced; see the platforms, crossplay and cross-save guide."},
        {"topic": "patch-notes", "q": "Are there Ananta patch notes?",
         "a": "Not yet — Ananta launches January 15, 2027, and its official Updates feed has no posts."},
        {"topic": "player-count", "q": "How many people are playing Ananta on Steam?",
         "a": "No live player count yet — the game has not launched, and Steam does not publish live player counts for unreleased games."},
        {"topic": "codes", "q": "Are there Ananta redeem codes?",
         "a": "No official Ananta redeem codes have been published on @Ananta_EN, Discord or anantagame.com as of December 18, 2026; pre-registration milestone rewards are not codes."},
    ],
    "tankrat": [
        {"topic": "editions", "q": "How much does TankRat cost and what editions are there?",
         "a": "Price and editions have not been announced and pre-orders are not open; a free Steam demo released December 10, 2026."},
        {"topic": "preload", "q": "Can I preload TankRat?",
         "a": "Preload has not been announced for any platform; Steam lists 45 GB of storage for the full game."},
        {"topic": "game-pass", "q": "Is TankRat on Xbox Game Pass or PS Plus?",
         "a": "No — no Xbox Game Pass or PS Plus release has been announced, and TankRat launches only on PC and PS5."},
        {"topic": "crossplay", "q": "Does TankRat have crossplay?",
         "a": "No — TankRat is a single-player game with no multiplayer or co-op mode, and no cross-save has been announced."},
        {"topic": "patch-notes", "q": "Are there TankRat patch notes?",
         "a": "Not yet — the game launches January 15, 2027, so there are no post-launch patch notes."},
        {"topic": "player-count", "q": "How many people are playing TankRat on Steam?",
         "a": "No live player count yet — the game has not launched, and Steam does not publish live player counts for unreleased games."},
    ],
    "titan-quest-2": [
        {"topic": "preload", "q": "Can I preload Titan Quest II 1.0?",
         "a": "Preload for the 1.0 release has not been announced; PC Early Access is live now and Steam lists 50 GB with an SSD required."},
        {"topic": "game-pass", "q": "Is Titan Quest II on Xbox Game Pass or PS Plus?",
         "a": "No — no Xbox Game Pass or PS Plus catalog release has been announced, and on PS5 a PS Plus subscription is required for the 4-player online co-op."},
        {"topic": "crossplay", "q": "Does Titan Quest II have crossplay?",
         "a": "Crossplay and cross-save between PC, PS5 and Xbox Series X|S have not been announced; PC Early Access has 4-player online co-op, as covered in the platforms, crossplay and cross-save guide."},
    ],
    "tropico-7": [
        {"topic": "preload", "q": "Can I preload Tropico 7?",
         "a": "Preload has not been announced for any platform; Steam lists 40 GB of storage, and Deluxe pre-orders get 48 hours of advance access from January 26, 2027."},
        {"topic": "crossplay", "q": "Does Tropico 7 have crossplay?",
         "a": "No — Tropico 7 is a single-player city-builder with no multiplayer or co-op mode, and no cross-save has been announced."},
        {"topic": "patch-notes", "q": "Are there Tropico 7 patch notes?",
         "a": "Not yet — the game launches January 28, 2027, so there are no post-launch patch notes."},
        {"topic": "player-count", "q": "How many people are playing Tropico 7 on Steam?",
         "a": "No live player count yet — the game has not launched, and Steam does not publish live player counts for unreleased games."},
    ],
    "warhammer-40000-dark-heresy": [
        {"topic": "preload", "q": "Can I preload Warhammer 40,000: Dark Heresy?",
         "a": "Preload has not been announced for any platform; Steam lists 100 GB of storage."},
        {"topic": "game-pass", "q": "Is Dark Heresy on Xbox Game Pass or PS Plus?",
         "a": "No — no Xbox Game Pass or PS Plus catalog release has been announced; Founder's Pack buyers choose a PC, PS5 or Xbox digital key at release."},
        {"topic": "crossplay", "q": "Does Dark Heresy have crossplay?",
         "a": "No crossplay has been announced — PC has online co-op (Steam lists Online Co-op and Owlcat says you can team up with a friend), console stores list single-player only, and no cross-save has been announced."},
        {"topic": "patch-notes", "q": "Are there Dark Heresy patch notes?",
         "a": "Not yet — the game launches January 28, 2027, so there are no post-launch patch notes."},
        {"topic": "player-count", "q": "How many people are playing Dark Heresy on Steam?",
         "a": "No live player count yet — the game has not launched, and Steam does not publish live player counts for unreleased games."},
    ],
    "witchbrook": [
        {"topic": "preload", "q": "Can I preload Witchbrook?",
         "a": "Preload has not been announced for any platform; Steam lists 2 GB of storage."},
        {"topic": "patch-notes", "q": "Are there Witchbrook patch notes?",
         "a": "Not yet — the game launches January 28, 2027, so there are no post-launch patch notes."},
        {"topic": "player-count", "q": "How many people are playing Witchbrook on Steam?",
         "a": "No live player count yet — the game has not launched, and Steam does not publish live player counts for unreleased games."},
    ],
}


def has_live_player_data(slug: str) -> bool:
    p = PLAYERS / f"{slug}.json"
    if not p.exists():
        return False
    try:
        return json.loads(p.read_text(encoding="utf-8")).get("count") is not None
    except Exception:
        return False


def evaluate(slug: str):
    """Return (kept: list[(page, facts)], skipped: list[(page, reason)])."""
    cfg = GAMES[slug]
    live_data = has_live_player_data(slug)
    pages = TOPIC_PAGES + EXTRA_PAGES.get(slug, [])
    kept, skipped = [], []
    for page in pages:
        facts = FACTS[slug].get(page, [])
        if page == "crossplay" and cfg["single_player"]:
            skipped.append((page, "硬规则: 单人游戏不做 crossplay 页", len(facts)))
            continue
        if page == "patch-notes" and not cfg["official_patch_notes"]:
            skipped.append((page, "硬规则: 未发售且无官方补丁，不做 patch-notes 页", len(facts)))
            continue
        if page == "preload" and not cfg["preload_announced"]:
            skipped.append((page, "硬规则: 预载时间未公布，不做 preload 页", len(facts)))
            continue
        if page == "player-count" and not live_data:
            skipped.append((page, "硬规则: 无真实在线人数（Steam result 42，count=null）", len(facts)))
            continue
        if page == "codes" and not cfg["official_codes"]:
            skipped.append((page, "硬规则: 0 个官方可用兑换码，不做 codes 页", len(facts)))
            continue
        if page == "crossplay" and cfg["legacy_platforms_page"]:
            skipped.append((page, "已有旧 URL platforms-crossplay 覆盖 crossplay", len(facts)))
            continue
        if len(facts) < 3:
            skipped.append((page, f"已确认事实 {len(facts)} 条 < 3 → 并入 Hub FAQ", len(facts)))
            continue
        kept.append((page, len(facts)))
    # Every skipped topic must have exactly one hub FAQ line, and vice versa.
    faq_topics = [x["topic"] for x in FAQ_LINES[slug]]
    skip_topics = [p for p, _, _ in skipped]
    if sorted(faq_topics) != sorted(skip_topics):
        raise SystemExit(f"[{slug}] FAQ topics {sorted(faq_topics)} != skipped pages {sorted(skip_topics)}")
    return kept, skipped


def print_manifest() -> dict:
    manifest = {}
    print("== Release-intel page gate · 每款游戏保留页 vs 跳过并入 FAQ 页 ==")
    total_kept = total_skipped = 0
    for slug in GAMES:
        kept, skipped = evaluate(slug)
        total_kept += len(kept)
        total_skipped += len(skipped)
        kept_s = ", ".join(f"{p}({n})" for p, n in kept)
        skipped_s = ", ".join(f"{p}[{why}]" for p, why, _ in skipped)
        print(f"[{slug}] 保留页 KEPT ({len(kept)}): {kept_s or '—'}")
        print(f"[{slug}] 跳过并入 FAQ SKIPPED→FAQ ({len(skipped)}): {skipped_s or '—'}")
        manifest[slug] = {"kept": [p for p, _ in kept], "skipped": [p for p, _, _ in skipped]}
    print(f"== 合计：保留独立主题页 {total_kept} 个，跳过并入 FAQ {total_skipped} 个 ==")
    return manifest


def split_front_matter(text: str):
    if not text.startswith("---\n"):
        raise ValueError("no front matter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("unterminated front matter")
    return text[4:end], text[end + 5:]


def faq_block(items: list[dict[str, str]]) -> str:
    out = ["faq:"]
    for it in items:
        out.append(f"  - q: {json.dumps(it['q'], ensure_ascii=False)}")
        out.append(f"    a: {json.dumps(it['a'], ensure_ascii=False)}")
    return "\n".join(out)


def set_hub_faq(slug: str, items: list[dict[str, str]]) -> None:
    f = CONTENT / slug / "_index.md"
    text = f.read_text(encoding="utf-8")
    front, body = split_front_matter(text)
    lines = front.splitlines()
    # drop an existing faq: block (top-level key plus its indented lines)
    out, skipping = [], False
    for line in lines:
        if line.startswith("faq:"):
            skipping = True
            continue
        if skipping:
            if line.startswith(" ") or line.startswith("\t") or line == "":
                continue
            skipping = False
        out.append(line)
    out.append(faq_block(items))
    f.write_text("---\n" + "\n".join(out) + "\n---\n" + body, encoding="utf-8")


def clean_related(slug: str, kept_pages: list[str]) -> None:
    """Drop related entries that no longer exist; top up to 3 from kept pages."""
    d = CONTENT / slug
    allowed = set(kept_pages)
    files = sorted(d.glob("*.md"))
    weights = {}
    bodies = {}
    for f in files:
        if f.name == "_index.md":
            continue
        t = f.read_text(encoding="utf-8")
        front, body = split_front_matter(t)
        m = re.search(r"^weight:\s*(\d+)", front, re.M)
        weights[f.stem] = int(m.group(1)) if m else 999
        bodies[f.stem] = (front, body)
    # always-kept legacy pages (faq, platforms-crossplay, demo-*) are allowed too
    allowed |= {f.stem for f in files if f.stem not in FACTS[slug] and f.stem != "_index"}
    for stem, (front, body) in bodies.items():
        if stem not in allowed:
            continue  # this page is being deleted
        lines = front.splitlines()
        rel, i = [], 0
        while i < len(lines):
            if lines[i].startswith("related:"):
                i += 1
                while i < len(lines) and lines[i].startswith("  - "):
                    rel.append(lines[i][4:].strip())
                    i += 1
                continue
            i += 1
        new_rel = [r for r in rel if r in allowed and r != stem]
        for cand in sorted(allowed - {stem}, key=lambda s: weights.get(s, 999)):
            if len(new_rel) >= 3:
                break
            if cand not in new_rel:
                new_rel.append(cand)
        new_rel = new_rel[:3]
        # rebuild front without old related block, then insert new one before answer:
        out, i = [], 0
        while i < len(lines):
            if lines[i].startswith("related:"):
                i += 1
                while i < len(lines) and lines[i].startswith("  - "):
                    i += 1
                continue
            out.append(lines[i])
            i += 1
        if new_rel:
            idx = next((k for k, l in enumerate(out) if l.startswith("answer:")), len(out))
            block = ["related:"] + [f"  - {r}" for r in new_rel]
            out[idx:idx] = block
        (d / f"{stem}.md").write_text("---\n" + "\n".join(out) + "\n---\n" + body, encoding="utf-8")


def apply():
    for slug in GAMES:
        kept, skipped = evaluate(slug)
        kept_pages = [p for p, _ in kept]
        for page, _, _ in skipped:
            f = CONTENT / slug / f"{page}.md"
            if f.exists():
                f.unlink()
        set_hub_faq(slug, FAQ_LINES[slug])
        clean_related(slug, kept_pages)
    print_manifest()
    print("Applied: skipped pages removed, hub FAQ written, related lists cleaned.")


def _meta_attrs(tag: str) -> dict[str, str]:
    attrs: dict[str, str] = {}
    for m in _ATTR_RE.finditer(tag):
        val = next(g for g in m.groups()[1:] if g is not None)
        attrs.setdefault(m.group(1).lower(), html.unescape(val))
    return attrs


def check_seo_meta(public_dir: Path | None = None) -> list[str]:
    """Gate on Hugo build output: <title> <= 60, description <= 155, non-empty, unique.

    Reads public/ when present; in CI the gate step runs before the workflow's
    build, so if public/ is missing it builds once into a temp dir with hugo.
    Skips redirect/alias pages (meta http-equiv="refresh"), 404.html, and static
    files without a <head> (Search Console verification).
    """
    public = public_dir or (ROOT / "public")
    if not public.is_dir():
        hugo = shutil.which("hugo")
        if not hugo:
            return ["public/ missing — run `hugo --cleanDestinationDir` before --check"]
        print("SEO meta gate: public/ missing — building to a temp dir with hugo")
        with tempfile.TemporaryDirectory(prefix="bricksub-seo-") as tmp:
            try:
                subprocess.run(
                    [hugo, "--destination", tmp, "--baseURL", "https://bricksub.com/"],
                    cwd=ROOT, check=True, stdout=subprocess.DEVNULL,
                )
            except subprocess.CalledProcessError as exc:
                return [f"hugo build for SEO meta gate failed (exit {exc.returncode})"]
            return _check_seo_meta_dir(Path(tmp))
    return _check_seo_meta_dir(public)


def _check_seo_meta_dir(public: Path) -> list[str]:
    problems: list[str] = []
    titles: dict[str, list[str]] = {}
    descs: dict[str, list[str]] = {}
    checked = skipped = 0
    for path in sorted(public.rglob("*.html")):
        rel = "public/" + path.relative_to(public).as_posix()
        text = path.read_text(encoding="utf-8", errors="replace")
        if _REFRESH_RE.search(text) or rel in _SEO_SKIP or "<head" not in text.lower():
            skipped += 1
            continue
        checked += 1

        m = _TITLE_RE.search(text)
        title = re.sub(r"\s+", " ", html.unescape(m.group(1))).strip() if m else ""
        if not title:
            problems.append(f"{rel}: <title> is empty or missing")
        else:
            titles.setdefault(title, []).append(rel)
            if len(title) > TITLE_MAX:
                problems.append(
                    f"{rel}: <title> is {len(title)} chars (max {TITLE_MAX}): {title!r}"
                )

        desc = ""
        for tag in _META_RE.findall(text):
            attrs = _meta_attrs(tag)
            if attrs.get("name", "").lower() == "description":
                desc = re.sub(r"\s+", " ", attrs.get("content", "")).strip()
                break
        if not desc:
            problems.append(f"{rel}: <meta name=\"description\"> is empty or missing")
        else:
            descs.setdefault(desc, []).append(rel)
            if len(desc) > DESC_MAX:
                problems.append(
                    f"{rel}: <meta description> is {len(desc)} chars (max {DESC_MAX}): {desc!r}"
                )

    for page_title, paths in titles.items():
        if len(paths) > 1:
            problems.append(
                f"duplicate <title> on {len(paths)} pages ({len(page_title)} chars): "
                f"{page_title!r} -> {', '.join(paths)}"
            )
    for desc_text, paths in descs.items():
        if len(paths) > 1:
            problems.append(
                f"duplicate <meta description> on {len(paths)} pages ({len(desc_text)} chars): "
                f"{desc_text!r} -> {', '.join(paths)}"
            )

    print(
        f"SEO meta gate: checked {checked} pages (skipped {skipped} redirect/404/non-template); "
        f"<title> <= {TITLE_MAX}, description <= {DESC_MAX}, non-empty, unique."
    )
    return problems


def check() -> int:
    manifest = print_manifest()
    problems = []
    for slug in GAMES:
        kept = manifest[slug]["kept"]
        skipped = manifest[slug]["skipped"]
        for p in kept:
            if not (CONTENT / slug / f"{p}.md").exists():
                problems.append(f"{slug}/{p}: kept page missing")
        for p in skipped:
            if (CONTENT / slug / f"{p}.md").exists():
                problems.append(f"{slug}/{p}: skipped page still exists")
        hub = (CONTENT / slug / "_index.md").read_text(encoding="utf-8")
        front, _ = split_front_matter(hub)
        if "faq:" not in front:
            problems.append(f"{slug}: hub FAQ missing")
        for it in FAQ_LINES[slug]:
            if json.dumps(it["q"], ensure_ascii=False) not in front:
                problems.append(f"{slug}: hub FAQ missing question {it['q']!r}")
        # primary pages (non-topic, always kept) must exist
        for legacy in ("_index.md",):
            if not (CONTENT / slug / legacy).exists():
                problems.append(f"{slug}: missing {legacy}")
    # legacy pages on main must be present
    for p in ("content/about.md", "content/privacy.md", "content/contact.md",
              "content/games/_index.md"):
        if not (ROOT / p).exists():
            problems.append(f"missing {p}")
    problems.extend(check_seo_meta())
    if problems:
        print("GATE FAILED:")
        for p in problems:
            print("  -", p)
        return 1
    print("OK: every kept page has >= 3 confirmed facts or a legacy URL; skipped topics are in hub FAQ; SEO meta gate passed.")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--apply" in args:
        apply()
    elif "--check" in args:
        sys.exit(check())
    else:
        print_manifest()
