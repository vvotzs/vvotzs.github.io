---
title: Crypto Transfer Not Credited? Check the TxID
description: “Completed” only means the transaction left. Find the TxID, read the block explorer, then check confirmations, memo, network and minimum before asking anyone.
date: 2026-12-07
lastmod: 2026-12-07
verified: '2026-12-07'
category: bank
tags:
- Banking
cover:
  image: '/images/covers/banking.jpg'
  alt: 'A person holding a bank card in one hand and a phone in the other at a desk'
  hidden: false
answer: 'A deposit is credited only after the receiving platform''s minimum confirmations, which differ by coin and network, and a missing memo or tag, an unsupported network or an amount below the minimum will hold it too. Copy the TxID from the sender''s history and read its status, confirmations and address on that network''s block explorer before contacting anyone: a failure on chain belongs to the sender, a successful transfer that was not credited belongs to the receiver. Checked 7 December 2026.'
read_note: Official Binance, Kraken and Coinbase help pages, ethereum.org, the Bitcoin developer docs and the Bitcoin Core FAQ, read 7 Dec 2026; confirmation counts change, so check each platform's current page.
related: []
aliases:
- /en/guides/crypto-deposit-not-credited/
- /guides/crypto-deposit-not-credited/
---

The withdrawal page says Completed, but the receiving exchange shows Confirming, or nothing at all. The two sides mean different things: the sender's Completed usually just means it has sent the transaction, while the receiver credits your account only once there are enough confirmations on chain and the address and memo match. Work through the TxID, the block explorer, confirmations, memo or tag, and network and address, in that order.

## The short answer: get the TxID, then check the chain

- **Why**: The receiver credits a deposit only after the minimum confirmations it sets, which differ by coin and network. A missing memo or tag, an unsupported network, an amount under the minimum or wallet maintenance can also stop it. See Steps 3 to 5.
- **Do first**: Copy the TxID from the sender's withdrawal history and look up its status, confirmations and receiving address on that network's block explorer. See Steps 1 and 2.
- **Who to contact**: If it failed on chain, contact the sender. If it succeeded but wasn't credited, contact the receiver and use its deposit recovery process. See the FAQ.

{{< ad >}}

## Step 1: find the TxID on the sending platform

### What a TxID is

A TxID, or transaction hash, is the unique ID of each on-chain transaction; it shows the sending and receiving addresses, amount, time and confirmations.

Binance and Kraken both say to get the TxID from the platform you withdrew from when a deposit hasn't arrived.

### Where to find it on three platforms

- **Binance**: Assets > Overview > Transaction History, open the record and follow the TxID link to the network's explorer (Etherscan for ERC20, BscScan for BEP20).
- **Kraken**: In Kraken Pro, Portfolio > Spot, open the entry under Funding transactions and copy the TxID from the pop-up.
- **Coinbase**: Under Transactions, pick the asset and transaction and choose View on block explorer; use the explorer for that coin's network.

## Step 2: read the status on the block explorer

These meanings come from Binance's help page examples.

- **Ethereum / BNB Chain: Fail**: The transaction failed; only the sender or the platform you withdrew from can help, not the receiver.
- **Dropped & Replaced**: It was replaced by a new transaction with a higher gas fee during congestion; ask the sender for the new TxID.
- **Success but not credited**: It's done on chain; check with the receiving platform. On Binance, use Self-Service Recovery.
- **Bitcoin: not fully confirmed**: Check the receiver's minimum confirmations and wait until they're reached.
- **TRON (TRC20): CONFIRMED + FAIL**: The transaction is on chain but the funds couldn't reach the address; contact the sender. Only SUCCESS means it worked.

> [!NOTE]
> **Check the receiving address too**: The receiving address on the explorer must match the deposit address the platform gave you exactly; Kraken's checklist also asks whether you sent to an expired address.

## Step 3: are there enough confirmations?

Confirmations are the blocks added after the one holding your transaction. Each platform sets its own minimum for safety, and the numbers differ and change.

For pace, Ethereum has a 12-second slot with normally one block per slot (ethereum.org); Bitcoin retargets difficulty so 2,016 blocks take about two weeks, about 10 minutes a block on average (Bitcoin developer docs).

- **Binance (FAQ updated 19 Dec 2025)**: Its BTC example: the network minimum is 1 confirmation, but Binance requires at least 2 before unlocking the deposit; other coins are shown on the deposit page. An unconfirmed deposit can also affect withdrawals and internal transfers.
- **Kraken (processing times updated 22 Oct 2026)**: Bitcoin (BTC) 3 confirmations; Litecoin (LTC) 12; TRON (TRX) and USDT on Tron 20 each; Solana and XRP are listed as N/A. The full list is on Kraken's page.

> [!WARNING]
> **Go by the receiver's current page**: What matters is the receiver's requirement, not the sender's, and the numbers change; check the receiving platform's deposit page before you send.

## Step 4: is the memo or tag right for coins that need one?

### Why it's needed

Coinbase explains that exchanges share one address across customers and use the memo or destination tag to route deposits. Leaving it out or getting it wrong can delay funds or lose them.

XRP uses a tag; XLM, ATOM, EOS, STX and others use a memo; Binance also lists TON.

### What to do when it's missing or wrong

- **Missing or wrong on Binance**: It won't be credited; apply through Unknown Memo/Tag Recovery with the coin, amount and TxID. Recovered funds go back only to the source address. If you entered the wrong address or memo when withdrawing elsewhere, Binance can't help; contact the sending platform.
- **Coinbase**: If you used the wrong tag depositing, contact support with the transaction hash and it may be recoverable; if you left it out sending from Coinbase, Coinbase can't retrieve it, so contact the receiver.
- **Kraken**: XRP, XLM, STX and EOS deposits need the tag or memo.

{{< ad >}}

## Step 5: right network, coin and minimum?

- **Unsupported network**: Binance says deposits of unlisted tokens or over unsupported networks may be lost for good; for significant losses it may help at its discretion, with no guarantee.
- **Sent to an address not on the platform**: If the address isn't Binance's, it can't help; contact whoever owns the address.
- **Under the minimum**: Both Binance and Kraken list this as a reason; Binance says deposits below the minimum can't be retrieved.
- **Wrong coin or maintenance**: Kraken's example is sending LTC to a BTC address. Deposits pause during wallet maintenance; Kraken suggests checking status.kraken.com.

## A Bitcoin transaction won't confirm: what RBF is

Bitcoin Core explains that opt-in Replace-by-Fee lets a transaction be flagged as replaceable so it can be replaced, before it confirms, by one paying a higher fee, which may help it confirm faster.

It only works for transactions flagged when sent and wallets that support it, and not after confirmation. CPFP is the alternative a recipient can use.

> [!NOTE]
> **Withdrawing from an exchange**: Exchange withdrawals are signed and broadcast by the platform; whether you can speed one up isn't stated on their pages (unverified), so contact the sending platform.

## FAQ

- **Where do I find the TxID?**: In the withdrawal history of the sending platform — every withdrawal has a transaction hash you can copy, and the confirmation email usually carries it. Then open the block explorer for that network.
- **The transaction succeeded on-chain — why is it not credited?**: The receiving exchange waits for its minimum confirmations, which differ by coin and network. A missing memo or tag, an unsupported network or an amount below the minimum also leaves funds stranded.
- **Do I contact the sender or the receiver?**: For a failed on-chain transfer or a wrong address, the sending platform. For a confirmed transfer that was not credited, the receiver's deposit-recovery process with the TxID and screenshots — one submission each.

## Caveats and open questions

- **Arrival times**: This page gives no average arrival times: they depend on congestion, fees and platform processing, and estimates differ by platform.
- **Confirmation counts change**: The numbers above reflect the official pages on the dates given; Kraken's page shows no number for Ethereum and some other assets, so they're left out.
- **Beware of fake support**: Submit recovery requests only through the platform's own site or app, and never share your seed phrase or private keys.

## Related on this site

Check the steps above first when a deposit does not arrive; all five exchanges below have their new-user offers listed on this site, with terms on each entry page.

- [Coinbase new-user first-purchase BTC reward](https://www.coinbase.com/)
- [Binance new-user tasks: up to $1,100 in fee vouchers](https://www.binance.com/en/support/faq/detail/5e284447daa34a338a968d64f7023c73)
- [Bybit referral tasks: up to 250 USDT each side](https://www.bybit.com/en/help-center/article?id=000001074&language=en_US)
- [OKX new-user bonus, tiered tasks](https://www.okx.com/en-us/help/new-user-bonus-program-terms-and-conditions-eea)
- [Gate US new customer: up to 35 USDT in vouchers](https://www.gate.com/en-us/announcements/article/45572)

## Sources

- [Why Hasn't My Deposit Been Credited?](https://www.binance.com/en/support/faq/detail/115003736451): Confirmations, networks, memos, minimums and maintenance.
- [How to Check Cryptocurrency Transaction Status on Blockchain?](https://www.binance.com/en/support/faq/detail/a6f58adc6f5640f8af08aa70a55760f7): Status meanings on Ethereum, BNB Chain, Bitcoin and TRON.
- [Frequently Asked Questions on Incorrect Deposits](https://www.binance.com/en/support/faq/detail/115003798632): Memo recovery to the source address, wrong deposits and minimums.
- [Cryptocurrency deposit processing times](https://support.kraken.com/articles/203325283-cryptocurrency-deposit-processing-times): Confirmations by asset and network (updated 22 Oct 2026).
- [Cryptocurrency deposit is missing](https://support.kraken.com/articles/360001488126-cryptocurrency-deposit-is-missing): The checklist for missing deposits.
- [How to find a deposit or withdrawal blockchain transaction ID or hash](https://support.kraken.com/articles/9117474833044-how-to-find-a-deposit-or-withdrawal-blockchain-transaction-id-or-hash): Finding the TxID in Kraken Pro.
- [Destination tags and memos](https://help.coinbase.com/en/coinbase/trading-and-funding/sending-or-receiving-cryptocurrency/destination-tag-memo-faq): Coins needing a tag or memo, and what to do if it's wrong.
- [What is a transaction hash/hash ID?](https://help.coinbase.com/en/coinbase/getting-started/crypto-education/what-is-a-transaction-hash-hash-id): What a hash shows and where to find it on Coinbase.
- [Blocks](https://ethereum.org/en/developers/docs/blocks/): The 12-second slot and block time.
- [Block Chain](https://developer.bitcoin.org/devguide/block_chain.html): Difficulty retargeting every 2,016 blocks, about two weeks.
- [Opt-in RBF FAQ](https://bitcoincore.org/en/faq/optin_rbf/): What RBF does, its conditions, and CPFP.

