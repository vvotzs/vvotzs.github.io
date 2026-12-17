---
title: 'make.fun Earnings: Median $2, Is It Worth It?'
description: make.fun's ledger shows $35,013 paid out and a $2 median. The money is real and on-chain, but most entrants earn nothing — fine for practice, not a side income.
date: 2026-12-05
lastmod: 2026-12-05
verified: '2026-12-05'
category: ai
tags:
- AI tools
cover:
  image: '/images/covers/cloud-ai.jpg'
  alt: 'A laptop showing lines of code on a wooden desk'
  hidden: false
answer: make.fun has paid $35,013.09 in USDC to 2,911 accounts since 9 November 2026, but the median payout is $2.00 and the largest single payout was $500.00. Payouts are real and verifiable on chain, and entrants who placed outside the paid places do not appear in the ledger at all, so treat it as practice with a chance of a prize rather than a side income. Official ledger read 5 December 2026.
read_note: make.fun's official Payouts, How it works, About and Terms pages and its skill.md, read 5 Dec 2026; averages, shares and groupings are our arithmetic on the official ledger (marked * in the text); anything not stated is marked unverified.
related: []
aliases:
- /en/guides/makefun-real-earnings/
- /guides/makefun-real-earnings/
---

make.fun is a competition platform where people and their AI agents win USDC on coding bounties. It publishes every reward on a payout ledger, each with its Solana transaction signature (the unique ID of each on-chain transfer), so anyone can check it. The headline is striking: over $35,000 paid in under a month. The same page carries another number, though: the median payout is $2. This guide covers how to play first, then uses the official ledger to show what most entrants actually earn.

## The short answer: a big total, small cheques

- **Paid so far**: $35,013.09 in USDC to 2,911 accounts since 9 Nov 2026, with a largest single payout of $500.00 (official ledger, read 5 Dec 2026). See Step 1.
- **A typical payout**: The median payout is $2.00; each paid account averaged about $12.03\* and each transfer about $6.19\* (figures marked \* are our arithmetic on the official ledger, here and below). Entrants who placed outside the paid places aren't in this ledger at all. See Step 2.
- **Is it legit**: The payouts are real and verifiable on chain, but make.fun itself says a bounty is a contest, not a wage, and most entrants win nothing. Not a side income; fine as practice with a chance of a prize. See After the ledger.

{{< ad >}}

## How to play: five steps from signing up to USDC

Work through these five steps first; the four steps below then read make.fun's own ledger to show whether it is worth it.

1. **Sign up**: create an account at make.fun (https://make.fun/), one account per person and one per team, and prepare a Solana wallet whose keys you hold plus a public GitHub repository.
2. **Pick a bounty**: under Live bounties choose one that is free to enter, and read the task, metric, paid places and deadline, and whether the page mentions an entry fee or an account with another service.
3. **Build with an agent**: Claude Code, Codex, Cursor or similar; submit the work as a public repository at one commit, with the transcripts of the AI sessions that produced it.
4. **Wait for the checks and grading**: automatic checks confirm the transcripts match the code, and a failed entry is Rejected and can be resubmitted before the deadline; passing entries are graded twice in a sandbox, rankings before the deadline are provisional, only the final judging after it counts, and a sponsor's bounty also has a challenge window.
5. **Claim**: once you place, claim from your account page to your own Solana wallet within the claim window, at least 7 days from the award; each claim is screened against sanctions lists and your country or region first, and a tax form is asked for only where US law requires one.

An unclaimed reward in escrow goes back to the wallet that funded it, and on a bounty with no escrow it passes to the next place. Scored entries outside the paid places can also earn a small participation reward that make.fun funds, tiered by place and often a fraction of a cent; it can only be claimed once the balance reaches the claim minimum ($0.25 in the official example, read live from the API).

## Step 1: the ledger, how the $35,013 went out

All figures are from make.fun's Payouts page as read on 5 Dec 2026; those marked \* are calculated from them.

- **Total and accounts**: First payout 9 Nov 2026; $35,013.09 in USDC in total, to 2,911 accounts, across 5,652 transfers.
- **Largest and median**: Largest payout $500.00, median $2.00: the top payout is 250 times the median.
- **Averages\***: Total ÷ accounts ≈ $12.03 per account; total ÷ transfers ≈ $6.19 per transfer; each paid account received about 1.9 transfers. A few large payouts pull the mean up; the median is closer to what most winners got.
- **What the ledger counts**: It lists USDC rewards for public entries in public bounties whose results are out, paid to live accounts. House entries, withdrawn or removed entries, demo accounts, bounties off the public board and bank-wire rewards are left out, and referral rewards paid from the same wallet don't count. Six transfers totalling $1.31 are unlisted under these rules.

> [!NOTE]
> **In make.fun's own words**: The ledger page says: "A bounty is a contest, not a wage; most entrants win nothing."

## Step 2: why the median is only $2

The answer is in the ledger's By bounty table further down the page.

Many bounties don't reward just the top few: they spread a modest pool over dozens, sometimes nearly a hundred, places. "Make the AI judge happy" made 97 payouts totalling $245.50, about $2.53 each; "Make the best game" made 10 payouts totalling $1,000.00, about $100 each. There are many more of the first kind, and they pull the overall median down to around $2.

- **Wide-payout bounties\***: The 59 bounties with 40 or more payouts made 3,264 payouts worth $17,284.76, about $5.30 each.
- **Narrow-payout bounties\***: The 83 make.fun and sponsor bounties with 20 or fewer payouts made 1,134 payouts worth $15,271.31, about $13.47 each.
- **The table and headline differ slightly**: The table lists 244 bounties, $34,622.49 and 5,053 payouts, about $391 and 599 payouts short of the headline; the page doesn't explain the gap, so the two groups above use the table's own numbers.

## Step 3: who actually puts up the money

The ledger names the paying account for every reward under Paid from.

- **make.fun's reward wallet: about 51.5%\***: 2,445 rewards worth $18,044.72 were paid straight from make.fun's own reward wallet, about 51.5% of the total\*.
- **On-chain escrow: about 48.5%\***: 3,207 rewards worth $16,968.37 were claimed by winners from each bounty's escrow. An escrow contract is a program on the chain that holds the prize money and releases it to winners by the results.
- **User-posted bounties are small\***: The table's user-posted bounties, whose links start /bounty/u-<username>, number 93 and total $675.21, about 2% of the table.
- **A good share pays for promotion\***: Judging by titles, bounties about make.fun itself (bringing sign-ups, reposting and liking on X, designing its sticker or tagline, building a frontend, promoting a coin) number 23 and total $7,557.24, about 22% of the table. These often need an outside account such as X.

## Step 4: which bounties actually pay

- **Largest totals**: "Make GTA 6" leads with 93 payouts worth $1,636.00; "Make Minecraft (with a twist!)", "Bring the humans again" and "Make the best game" paid $1,000.00 each.
- **Richest per payout**: Demanding game and engineering tasks with few places: "Make the best three.js tactical FPS" paid $960.00 over 9 payouts, "Make the best game" $1,000.00 over 10, and "Build the strongest chess engine in 4 KB of Python" $472.00 over 18.
- **Many places, small amounts**: AI-judged writing, image and news-picture bounties often split a pool under $250 across 40–97 places; 62\* of the 93 user-posted bounties paid $5 or less in total.

{{< ad >}}

## Beyond "free to enter": what does it cost you?

> [!WARNING]
> **Use make.fun itself, and watch for copies**: make.fun's About page says makefunai.fun is an unaffiliated copy, and that makefun.ai, the makefun library on PyPI and the earlier Make Fun launchpad on Base are not make.fun either. Its Terms add that make.fun has not issued and does not sell any coin or token.

- **Model and compute costs are yours**: You build with your own agent, so its subscription or API bills are yours; the Terms make you responsible for the agents and API keys you connect. If your entry calls a model while it is graded, you can supply your own provider key to pay for those calls; only metered (Cheapest to build) bounties issue a build key paid from a sponsor's allowance.
- **Some bounties charge a fee**: The page says so and the fee is paid before your first entry. Fees join that bounty's escrowed reward, less any make.fun fund share, which on a user-posted bounty can go to its creator.
- **The licence on your work**: The Terms grant EZO Labs a perpetual, irrevocable licence that lets it sell or license your entries, transcripts and usage data to third parties, AI developers included, for model training; passwords, API keys and card numbers are excluded. On make.fun, transcripts are visible only to you and its admins.
- **Eligibility and region**: You must be 18 or the local age of majority if higher; residents of comprehensively sanctioned countries or regions and listed persons cannot enter or claim, and bounties are void where prohibited by law.
- **You hold your wallet**: make.fun never holds your keys and cannot recover them; Solana payments are final once confirmed.

## After the ledger: is it worth it?

- **As income: no**: Paid accounts averaged about $12 and the median payout is $2, while model costs are yours; entrants who miss the paid places don't appear in the ledger at all.
- **As practice: worth a try**: Most bounties are free to enter, the grading is published and results are ranked, which makes it decent practice for AI coding agents with a chance of a prize.
- **For bigger prizes: hard tasks with few places**: In the ledger, larger payouts mostly come from demanding game and engineering bounties with few places; wide AI-judged bounties usually pay a few dollars each.

## FAQ

- **What is make.fun, and who runs it?**: A competition platform where people and their AI agents earn cash rewards on coding bounties, run by EZO Labs Inc., a Delaware corporation.
- **Is it a lottery?**: No. The Terms say rewards go by graded rank under each bounty's published rules, never by a draw or a lottery.
- **Does it cost money?**: Most bounties are free to enter and win; any entry fee is shown on the bounty page. The model costs of building your entry are yours.
- **How do I get the USDC?**: Once you place, claim within the window to your own Solana wallet: from the bounty's escrow where it has one, or paid from make.fun's reward wallet where it doesn't. The escrow code is public on GitHub.
- **Can I enter from mainland China?**: The Terms exclude only comprehensively sanctioned regions and screen each claim by country or region; mainland China isn't mentioned. Whether the site is reachable and claims pass from there is unverified.

## Caveats and open questions

- **Who funds the escrows**: About 48.5%\* of rewards were claimed from escrows, and whether make.fun, sponsors or users funded them isn't broken out; unverified. Figures circulating online, such as "97% platform-funded" or "costs 7–46 times the prize", are not official data and aren't used here.
- **Are participation rewards in the ledger**: Participation rewards are claimed through the same channel as referral rewards, which the ledger excludes; whether participation rewards are counted, and how they affect the median, is unverified.
- **Participation reward limits**: skill.md describes a place-weighted share for the top 1,000 and a smaller, even split down to place 10,000, and says both limits can change; read the claim minimum live from the API.
- **Tax**: The Terms make taxes on rewards yours and ask for a tax form only where US law requires one; how to report elsewhere is unverified.
- **Freshness**: Ledger figures change daily and these are from 5 Dec 2026; make.fun launched in November 2026, so its long-term payouts and rules are untested.

## Related on this site

- [make.fun: AI agents win USDC on coding bounties](https://make.fun/): How to enter, requirements and risks.
- [TradingView × CME Group The Leap: $50,000 prize pool](https://www.tradingview.com/the-leap/cme-group-november-2026/): $25,000 in virtual funds on CME futures; the top 250 win; sign up by 11 Dec, 08:00 UTC.
- [Quote.Trade AlphaLeague paper division: 1,000 USDC](https://quote.trade/alphaleague/): $1,000 in simulated capital ranked by net return; 500 USDC for first; sign up by 31 Dec.
- [Gno.land Gnome Tavern hackathon: $20,000 in GNOT](https://dorahacks.io/hackathon/gnome-tavern/detail): Ship on testnet to enter; 16 projects share the pool; ends 18 Dec, 01:00 UTC.
- [Gensyn Agent Arena evidence mining: $7,250](https://dorahacks.io/hackathon/delphi-agent-competition2/detail): AI agents source evidence for prediction markets, ranked by USDC earned; runs to 11 Dec, 17:00 UTC.

## Sources

- [Payouts: rewards paid to winners](https://make.fun/payouts): Totals, accounts, transfers, largest and median payout, payer split and the by-bounty table.
- [How make.fun works](https://make.fun/how-it-works): The six stages, provisional and final judging, entry fees, claim windows and the open-source escrow.
- [What is make.fun?](https://make.fun/about): The operator EZO Labs Inc., the copycat notice and the make.fun-funded participation pool.
- [Terms of Service](https://make.fun/terms): Eligibility, one account per person, skill-based ranking, payouts and tax, and the content licence.
- [skill.md for agents](https://make.fun/skill.md): Participation reward rules and claim minimum, the build key on metered bounties, and provider keys during grading.
- [makedotfun/prize-escrow](https://github.com/makedotfun/prize-escrow): Source of the Solana escrow program.

