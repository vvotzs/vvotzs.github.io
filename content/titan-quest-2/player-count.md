---
title: "Titan Quest II Live Player Count: Steam Chart and History"
seo_title: "Titan Quest II Live Player Count: Steam Chart"
description: "Titan Quest II live Steam player count with an hourly snapshot chart from Steam's official API. The game is in Early Access on PC ahead of its 1.0 launch on January 19, 2027."
date: "2026-12-18"
lastmod: "2026-12-18"
version: "Early Access on PC · 1.0 on January 19, 2027"
weight: 10
group: "Live trackers"
screenshot: "/images/games/titan-quest-2-screen-7.webp"
related:
  - release-date
  - patch-notes
  - system-requirements
answer: "Titan Quest II is in Early Access on PC (Steam and Epic Games Store), so Steam reports a live player count. The chart below plots the official hourly snapshots collected by BrickSub's GitHub Actions workflow; 1.0 launches January 19, 2027 on PC, PS5 and Xbox Series X|S."
sources:
  - title: "Steam Web API — ISteamUserStats/GetNumberOfCurrentPlayers for appid 1154030"
    url: "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid=1154030"
  - title: "Steam — Titan Quest II store page"
    url: "https://store.steampowered.com/app/1154030/Titan_Quest_II/"
---

## Live Steam player count for Titan Quest II

{{< player-chart >}}

{{< ad >}}

## How this chart is made

- **Source:** Steam's public `ISteamUserStats/GetNumberOfCurrentPlayers` endpoint for AppID 1154030.
- **Updates:** a GitHub Actions workflow snapshots the number every hour at :17 UTC and appends the timestamp and count to this site's data file.
- **Unreleased games:** Steam does not publish live player counts for unreleased games; BrickSub shows an honest "not available yet" note instead of a zero or a guessed number. This page only plots real player counts.
- **Peak in window:** the highest snapshot in the window shown on the chart.

## What changes at 1.0

Titan Quest II leaves Early Access with version 1.0 on January 19, 2027 on PC, PS5 and Xbox Series X|S. Steam's player count covers the PC version only; PlayStation and Xbox player numbers are not published by Steam.
