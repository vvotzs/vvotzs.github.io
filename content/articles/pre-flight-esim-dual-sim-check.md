---
title: 'Pre-flight eSIM Check: How to Test Dual-SIM & Keep Your Home Number Active'
description: 'Four checks work before you fly: home line can roam, phone unlocked, eSIM installed, both lines set. Data, hotspot and bank codes only tested on landing.'
date: 2026-12-13T12:40:00+08:00
lastmod: 2026-12-13
verified: '2026-12-13'
category: esim
tags:
- eSIM
cover:
  image: '/images/covers/phone-sim-cards.jpg'
  alt: 'A phone with cut-down SIM cards and a memory card beside it'
  hidden: false
answer: 'Six checks work before you fly: the home line can roam, the phone is unlocked (iPhone shows No SIM restrictions under Carrier Lock), the travel eSIM installs over Wi-Fi as a second line, and the travel eSIM is the only line allowed mobile data and the only one with Data Roaming on. Mobile data, hotspot, Wi-Fi Calling over the eSIM and bank codes can only be tested on landing, and a plan that covers your home country starts its clock the moment you switch it on. Checked 13 December 2026.'
read_note: Apple support 109317 (Dual SIM with an eSIM) and 123879 (eSIM in China mainland), AT&T's Wi-Fi Calling page and International Day Pass terms, Verizon's TravelPass and Wi-Fi Calling FAQs, the Saily, Airalo and Ubigi help centres, and the China Mobile, China Unicom and China Telecom roaming pages, read 13 Dec 2026; where official pages disagree (Cellular Data Switching) the text says so.
related:
- esim-compatible-phones-devices-list
- free-test-esim-qr-codes
- free-esim-trials
- why-apps-detect-real-region-on-roaming-esim
aliases:
- /en/guides/pre-flight-esim-dual-sim-check/
- /guides/pre-flight-esim-dual-sim-check/
---

The fear is not running out of data abroad. It is landing, finding a queue at passport control, and realising your bank's code goes to a number that no longer works, while your home carrier quietly charges a daily roaming fee. And every step below rests on one precondition: the home line must be able to roam in the country you are flying to. With no partner network, or with roaming not activated for your number, not one code can arrive — and only a check before departure settles that. This page is a pre-flight checklist, not a review: what a phone really lets you verify before you fly, what only works after landing, and which of the switches actually decide the bill. Menu paths are for iPhone and Android as of December 2026; the fee figures are the three large US carriers, with the mechanics that apply elsewhere.

## The short answer: six checks that work before you fly

- **Home line roams**: the home line must reach a network in the destination with roaming on, and with data roaming kept off; see Step 0.
- **Unlocked**: On iPhone, Settings > General > About > Carrier Lock must read No SIM restrictions. Android has no page that states this, so ask the carrier or try another carrier's SIM.
- **Installs**: The travel eSIM should install over Wi-Fi at home (in mainland China, only after you leave) and appear as a second line. Seeing Add eSIM on Android does not prove the phone is unlocked.
- **Lines set**: The travel eSIM is the only line allowed to use mobile data and the only line with Data Roaming on; the home line has Data Roaming off.
- **Not testable at home**: Mobile data, hotspot, Wi-Fi Calling over the eSIM and delivery of bank codes. A plan that covers your home country starts its clock the moment you switch it on.
- **The one switch that matters**: Data Roaming off on the home line. It stops data from triggering a day pass; it does not stop voice or SMS roaming charges.

{{< ad >}}

## Step 0: make sure the home line can roam where you are going

This comes before the unlock and the install. The home line is the one kept for codes, and if it cannot reach a network in the destination, everything that follows is pointless: no signal means no SMS, and you find that out abroad, where the fix is a call to a carrier you cannot easily make without a working line — and a card that does not support roaming cannot be fixed even by them. Settle two things at home: the carrier has a roaming partner in that country, and roaming is activated for your number.

- **Check coverage and the local partner network**: every carrier's roaming page lists the networks it uses by destination; if the country is missing, you land with no signal, and if only some networks are listed it depends on which one your phone picks. Hong Kong's csl, SmarTone, 3HK and China Mobile Hong Kong, and AT&T, Verizon and T-Mobile in the US, all list roaming destinations on their own sites; prepaid cards and MVNOs vary, so check their own coverage page.
- **Mainland China: activate roaming before you fly**: China Mobile's International/China-Hong Kong-Macau-Taiwan roaming is one feature that covers the SARs and costs nothing to add, by text, on its site, through 10086 or at a store (the national page's example is GMKT to 10086, while Beijing Mobile's own page uses KTGM, so keywords are not uniform); China Unicom requires the international roaming permission, and its page tells users who lack it to bring ID and a deposit to a store before anything can be ordered; China Telecom's roaming FAQ says a postpaid New Tianyi International card can be activated in the roaming section or at a store, and that voice roaming can be taken without data, while prepaid cards follow their own rules. This is the carrier-side feature, not the Data Roaming switch on the phone.
- **Roaming for SMS only**: the home line has to stay registered to receive codes, but keep Data Roaming off on it and never choose it as the data line. Incoming plain texts are normally free — China Mobile's VoLTE roaming rate table lists incoming SMS as free and China Telecom's rate page says the same — while outgoing texts and calls are billed as usual; check your own carrier.
- **Do not leave this to landing day**: if you only find out abroad, the hotlines still work from overseas — China Mobile +86 138 0010 0186 (free from a China Mobile number) and China Telecom +86 189 1891 0000 — but whether the number can be activated at all depends on the card and its status, so do it at home while you can.

## Step 1: confirm the phone is unlocked and can hold an eSIM

An eSIM profile is written into the phone's eUICC; a carrier lock refuses profiles from other carriers even when the hardware is there. This is the first thing to settle, because nothing later works without it.

- **iPhone, the lock**: Settings > General > About > Carrier Lock. It must read No SIM restrictions. Some regional builds name the Cellular menu Mobile Data or Mobile Service; the Carrier Lock line is in About either way.
- **Pixel**: Settings > Network & internet > SIMs > Add SIM > Set up an eSIM. An installed profile appears in the same SIMs list.
- **Samsung**: Settings > Connections > SIM manager > Add eSIM. Older builds call it SIM card manager.
- **Android and the lock**: There is no Android-wide screen that shows the lock state, and Add eSIM being visible proves nothing; a locked phone shows it too. Check the carrier's own app, ask the carrier, or insert another carrier's SIM and see whether it registers. A public test eSIM is the cheapest way to find out whether the phone accepts a profile at all.
- **The EID**: Type *#06# in the dialler. A 32-digit EID means there is an eUICC inside; an IMEI alone means this phone cannot hold an eSIM.
- **No tray to fall back on**: iPhone Air and iPhone Duo, US iPhone 14 and later, and eSIM-only regional variants have no SIM slot. If the eSIM will not install on one of those, there is no physical-card plan B at the airport.

## Step 2: install the travel eSIM once, at home

Installing is the part you can finish before departure, and it is worth doing while support is awake and your Wi-Fi is fast. Treat the profile as something you install once and keep.

- **Install over a real connection**: Installing needs an internet connection, over Wi-Fi or cellular data; Ubigi recommends a stable Wi-Fi network, and Saily adds that an active phone call blocks installation.
- **Do not delete it afterwards**: Activation codes and QR codes are usually single-use. Airalo says public-app eSIMs typically cannot be reinstalled and a new purchase is needed, though the new app lets you set the device up again without a limit; Ubigi allows up to five reinstalls of the same profile; Saily reinstalls from the app under the same login, but warns that Delete eSIM inside the app is permanent, so remove the line in the phone's settings instead.
- **In mainland China, install after you leave**: For an iPhone bought in mainland China, Apple requires location services to be on and states that an eSIM from a carrier outside the mainland cannot be installed while you are located there. Such a phone holds at most two eSIMs, so you may need to remove one, and a removed mainland eSIM can only be restored at a carrier store.
- **Read the validity policy first**: A few plans start counting from installation rather than from the first connection, so check the package details before you scan anything.
- **Label the line**: Call it Travel or Data on the spot. Every later step refers to it, and a generic eSIM 2 is easy to mix up with the home line.

## Step 3 on iPhone: which line does what

iOS runs one data line at a time. There is no per-line switch that turns data off for the home line; you choose the line that carries data, then defend it with roaming settings.

- **Data line**: Settings > Cellular > Cellular Data, then pick the travel eSIM. The home line stops carrying data as soon as you do this.
- **Home line, Data Roaming off**: Settings > Cellular > the home line > Data Roaming, off. This is the switch that stops a day pass from data.
- **Travel eSIM, Data Roaming on**: Saily explicitly requires data roaming on its eSIM and says it adds no charge; Ubigi and Airalo connect the same way. Leave it on for the travel line.
- **Allow Cellular Data Switching**: Saily advises turning it off so the phone cannot fall back to home data. Apple's page says the other line can only borrow this line's data for Wi-Fi Calling when it is on, and a footnote adds that the switching does not work while the data line is roaming. A travel eSIM abroad is roaming anyway, so by that footnote the switch would not help there; keep it off for the trip and let Wi-Fi Calling work over real Wi-Fi.
- **Keep the home line on or off**: On, if you need SMS and bank codes; the line has to be registered on a network abroad to receive them. Off, if you want to be sure no call or text can be charged: that also stops incoming codes.
- **What Data Roaming off does not cover**: Voice calls and SMS still roam and are still billed per your carrier's roaming rules. Data roaming off is a data guard, not a free pass.
- **The Apple footnote worth knowing**: If data roaming is on for the line that uses cellular data, the voice-only line loses Visual Voicemail and MMS. A bank that sends codes as picture messages will look broken.

## Step 4 on Android: the four settings that matter

Android is simpler but the names differ by maker. What you are looking for is one default data SIM, roaming off on the home SIM, roaming on for the travel eSIM, and nothing set to switch between them.

- **Default data SIM**: Settings > Network & internet > SIMs (Pixel) or Connections > SIM manager (Samsung), then set the travel eSIM as the SIM used for mobile data.
- **Home SIM roaming off**: In the same SIM manager, open the home SIM and turn Data roaming off. On phones where roaming is one switch for the whole device rather than one per SIM, Airalo's help centre says Android roaming usually applies to all SIMs in use, so turn the home SIM off entirely instead.
- **Travel eSIM roaming on**: Turn roaming on for the eSIM; travel providers route through partner networks and expect the flag to be set.
- **No data switching**: Android has no Allow Cellular Data Switching line. If a setting offers to switch SIMs or networks for better data, turn it off, and check after a restart that the default data SIM did not move back.

## Why these settings matter: what triggers a roaming day pass

A day pass is not a subscription you can forget about; it starts when the phone uses the home line abroad. The definitions below are from the carriers' own pages and decide whether an incoming bank code costs you a day.

- **Verizon TravelPass**: 12 USD a day, 6 USD in Mexico and Canada. It starts when you make or answer a call, send a text or use data in a TravelPass country; received texts are not on that list.
- **AT&T International Day Pass**: 12 USD a day, and 6 USD for each additional line used on the same day; there is no daily fee in Mexico and Canada if your domestic plan includes them. It starts on the first data use, a call made or answered, or a sent text, and AT&T adds it automatically if you use the phone abroad without another international feature; received texts are rated as domestic and do not trigger it. Its terms also tell customers who do not want the fee to turn off cellular data roaming and Wi-Fi Calling.
- **T-Mobile**: Most plans already include unlimited texting and slow data abroad in more than 200 destinations, so there is no silent day fee to dodge; check your plan before buying anything.
- **The 2FA gap**: Keeping the home line registered for bank codes is usually free for incoming texts, but the same line will charge a day pass the moment you answer a call or send one text.
- **A data-only trip**: If you want no home-line charges at all, turn the home line off in settings; the phone then cannot use it abroad at all, which is more reliable than locking network selection, and it also cuts off the bank codes.
- **Check your own carrier**: The numbers above are the US three. Every carrier defines the trigger itself, so read your own carrier's day-pass terms before you fly.

## Wi-Fi Calling is not free calling from anywhere

Wi-Fi Calling lets the home line send calls and texts over Wi-Fi, and on iPhone it can also use the other line's data. It solves coverage, not cost, and it has to be set up before you leave.

- **Turn it on at home**: Verizon states that an iPhone must be connected to the Verizon network in the US to activate Wi-Fi Calling, and that it cannot be switched on after you leave the country. Android phones can usually activate over any internet connection.
- **Free only to your own country**: AT&T and Verizon bill Wi-Fi calls to home-country numbers at no extra charge from abroad. Other countries are not free: on AT&T postpaid the call follows your international add-on, so it sits inside the day fee with International Day Pass and is billed per minute without one, and only Prepaid uses straight international long-distance rates.
- **Texts are normal texts**: AT&T counts Wi-Fi Calling texts as regular messages, charged under your plan.
- **Some countries block it**: AT&T lists 13 destinations where Wi-Fi Calling cannot be used: China, Cuba, North Korea, India, Iran, Israel, Pakistan, Saudi Arabia, Sudan, Syria, Turkey, the United Arab Emirates and Vietnam. Some networks also restrict internet calling in general.
- **Emergency calls go home**: In the US, the address you register for E911 is your home address, and emergency calls route to that registered location. Use the local emergency number, not the home one.
- **Toll-free numbers often fail**: 800 and 888 numbers frequently do not work from abroad, and AT&T's Wi-Fi Calling also cannot dial 211, 311, 511 or 811. Keep a normal-rate international number for the bank.
- **It is not "Home Line using Cellular Data"**: That phrase appears in Apple's description of the status bar, not as a menu item. What you switch on is Wi-Fi Calling, on the home line, before departure.

{{< ad >}}

## Will the bank's 2FA text still arrive?

This is the question the whole setup exists to answer, and it has a real answer: SMS is not data, but a bank code is not guaranteed either.

- **SMS is not data**: Receiving a text does not need mobile data and does not use the travel eSIM. A data-only travel plan is not a reason for codes to stop.
- **But the home line must be registered**: To receive a text abroad the home line has to attach to a network in the country you are in, which is exactly where voice and SMS roaming rules apply.
- **Picture codes can break**: With data roaming on for the data line, the voice-only line loses Visual Voicemail and MMS, per Apple's footnote. If your bank sends picture or MMS codes, ask for SMS or switch to the app.
- **Test before you fly**: Trigger a code from the bank app while you are still at home, and check that the number on file is the one you are keeping. Also log in once so the bank has a recent device record.
- **Set up a backup while at home**: An authenticator app or the bank's own push approval, printed recovery codes, and a second number someone can reach. These are the only things that work when a code does not arrive.
- **Warn the bank**: Many banks block logins from a new country or refuse to send codes abroad. Tell them the travel dates and ask which second factor they support.
- **Keep the right phone number**: Store the bank's international or collect number, not only the 800 line, because the toll-free one often will not connect from abroad.

## Step 5: choosing the plan behind all this

Once the phone is set up, the plan decides what happens on landing day. Judge it on the clock, the network and the limits, not on the headline price.

- **When validity starts**: There are three possible triggers (purchase, installation, first connection) plus an expiry window. Ubigi's SmartStart starts on the first connection in a covered area, and the plan must be used within six months of purchase; if you buy while already in coverage it starts at once. Airalo starts most packages on the first connection and a few at installation. Saily activates when you land, and activates itself 180 days after purchase if you never do.
- **First-connection starts are the norm**: All three work that way by default, so "validity starts on connection" is not a reason to pick one provider. What is worth checking is the expiry window and whether your package is one of the rare install-triggered plans.
- **Which network, and 5G**: Look up the local operator the plan uses in your destination and whether 5G is included. Speed varies because traffic is often routed back through the provider's home network in another country, not because of a peering tier.
- **Hotspot and fair use**: Airalo and Saily allow hotspot, but that is not universal. Unlimited plans usually throttle: Airalo's unlimited runs at full speed up to 3 GB a day, then slows and resets every 24 hours, so check the high-speed cap if you work from a laptop.
- **Coverage of the actual places**: Country lists often exclude islands and territories. Check the specific place, not the region label.
- **Where to buy**: Buy on the provider's own site rather than a reseller, so the package details and validity policy are readable before payment. The three sites below are the official ones; none of these links is an affiliate link.

- [Ubigi official site](https://cellulardata.ubigi.com/): Travel eSIM plans by destination; SmartStart validity and the six-month window are on each plan page.
- [Airalo official site](https://www.airalo.com/): Country, regional and global packages; check the validity policy of the specific package.
- [Saily official site](https://saily.com/): Country plans with automatic activation on arrival and a 180-day activation window.

## Step 6: landing day, in this order

If data does not work on arrival, resist reinstalling anything. Work through the settings in this order, and only then contact support.

- **Confirm the three settings**: Travel line on, selected as the data line, data roaming on for that line.
- **Reset the radio**: Airplane mode on for ten seconds, then off; restart the phone if nothing changes.
- **Check activation**: Ubigi starts when the line is switched on in a covered area, Saily activates on landing, Airalo connects when a supported network is in range. If your plan covers a single country, make sure that is the country you are in.
- **Network selection**: Leave it automatic the first time. Manual selection is for when you can see a network your provider lists but the phone will not join.
- **Test in order**: Load a page with Wi-Fi off, then try hotspot, then have someone send you an SMS.
- **Then ask support**: In the provider's app, check the plan status and remaining data before you message them; screenshots of the SIM settings and any error code shorten the exchange.

## FAQ

- **Can I test the travel eSIM at home?**: You can test installation and that the line appears. You cannot test data, because travel plans connect only inside their coverage area, and a plan that covers your home country starts counting the moment you use it.
- **Do I have to turn off my home SIM?**: Only if you do not need SMS. For bank codes, keep the home line on with Data Roaming off and avoid answering calls or sending texts on it.
- **Will an incoming bank text trigger a day pass?**: Not on Verizon or AT&T, whose pages list calls, sent texts and data as the trigger and rate received texts as domestic. Other carriers differ, so check your own.
- **Is Wi-Fi Calling free?**: Calls to home-country numbers are free on AT&T and Verizon. Calls to other countries are not: on AT&T postpaid they follow your international add-on, inside the day fee with International Day Pass and per-minute without one, with straight international rates only on Prepaid, and some countries block Wi-Fi Calling entirely.
- **Does the travel eSIM need Data Roaming on?**: Yes. Saily requires it on its eSIM and states there is no extra charge; the flag simply allows the profile to use partner networks.
- **What if I delete the eSIM by mistake?**: It depends on the provider. Airalo's public-app eSIMs normally cannot be reinstalled and need a new purchase; Ubigi allows up to five reinstalls; Saily reinstalls from the app under the same login.

## Caveats and open questions

- **Cellular Data Switching**: Apple's documentation connects "borrowing the other line's data for Wi-Fi Calling" to this switch being on, then adds that switching does not work while the data line is roaming; Saily recommends switching it off. Both are official and they conflict, so this page treats Wi-Fi Calling over the eSIM's data as something to test after landing.
- **Wi-Fi Calling country list**: AT&T's 13-destination list was read on 13 December 2026 and can change without notice; check your carrier's page before relying on it.
- **Fees are US-specific**: The 12 USD and 6 USD figures are Verizon and AT&T. The mechanics (what triggers a day pass, what is billed per minute) differ by country and carrier.
- **Two Airalo apps behave differently**: The new app has no separate installation trigger for validity; older public-app packages can start at installation. Read the validity policy of the specific package.
- **Menu names move**: iOS alternates between Cellular, Mobile Data and Mobile Service by region; Samsung renamed SIM card manager to SIM manager. Follow the labels, not this page's wording.
- **Mainland China install rule**: Apple's restriction on installing non-mainland profiles inside mainland China applies to iPhones bought there. Confirm with your provider before planning to install at home.
- **Ubigi 1 GB run**: Our own pre-flight test used a free 1 GB Ubigi plan (a TAROM passenger offer; conditions on the entry page). It confirmed installation and that the line appears; nothing about data could be confirmed before landing.
- **Activation varies by province and card**: China Mobile's national page gives GMKT while Beijing Mobile's page uses KTGM, China Unicom needs the permission in place first, and China Telecom treats postpaid New Tianyi International cards and prepaid cards differently. The steps above are what each carrier's own pages say; check your own number with the carrier before you fly.

## Related on this site

Once the setup passes, the next questions are usually whether the phone can hold an eSIM at all, how to test that without buying a plan, and where the cheapest data comes from.

- [eSIM compatible phones: the 2026 list by brand](/articles/esim-compatible-phones-devices-list/): whether your model and region can hold an eSIM →
- [Free test eSIM QR codes](/articles/free-test-esim-qr-codes/): two public codes for checking that the phone installs profiles →
- [Free eSIM trials in 2026](/articles/free-esim-trials/): offers that include data, and what each one asks for →
- [Why apps still detect your real region on a travel eSIM](/articles/why-apps-detect-real-region-on-roaming-esim/): what else the phone reports besides its data IP →
- [Free 1 GB Ubigi world eSIM (TAROM passengers)](https://cellulardata.ubigi.com/tarom/?sharedid=tarom-001): the card we ran the install check with; conditions on the entry page →

## Sources

- [Using Dual SIM with an eSIM](https://support.apple.com/en-us/109317): one data line at a time, Allow Cellular Data Switching, the resting No Service state and the Visual Voicemail and MMS footnote (22 Oct 2026).
- [Using eSIM with your iPhone in China mainland](https://support.apple.com/en-us/123879): the five China-market models, the two-eSIM limit and the rule that non-mainland profiles cannot be installed inside the mainland (9 Sep 2026).
- [Stay connected with Wi-Fi Calling](https://www.att.com/support/article/wireless/KM1063258/): the 13 destinations without Wi-Fi Calling, billing for calls to US and third-country numbers, E911 and the 211/311/511/811 limits.
- [AT&T International Day Pass terms](https://www.att.com/legal/modal/idpassets/fragment/legal/prod/legalmodal/support/km-solution-ids/km145/km1458476.html): 12 USD a day, 6 USD for each additional line, the trigger list, and received texts rated as domestic.
- [Verizon TravelPass](https://www.verizon.com/plans/international/international-travel/travel-pass/): 12 USD a day, 6 USD in Mexico and Canada, and the usage that starts a 24-hour session.
- [Verizon Wi-Fi Calling FAQs](https://www.verizon.com/support/wifi-calling-faqs/): iPhone activation on the US network before departure, billing for calls abroad, and the registered E911 address.
- [Saily: how to activate your eSIM before and after you travel](https://support.saily.com/hc/en-us/articles/15751572038300-How-to-activate-your-Saily-eSIM-before-and-after-you-travel): install at home, roaming on, data switching off, no testing before arrival.
- [Saily: data plan management](https://support.saily.com/hc/en-us/articles/21484628749084-Saily-data-plan-management): the 180-day window and automatic activation.
- [Airalo: when can I use my eSIM](https://www.airalo.com/help/getting-started-with-airalo/E8DFWD88SHUX/when-can-i-use-my-esim/EQOCBMXDPSB2): coverage-area connection, validity policy and install-triggered packages.
- [Airalo: how data amounts and validity work](https://www.airalo.com/help/my-account-airmoney/QT1HK3HU71BG/how-do-data-amounts-and-validity-periods-work-for-esim-packages/8KC1GEAUTAL0): 3 GB a day at full speed on unlimited plans, and how data is shared across the validity period.
- [Airalo: can I reinstall my eSIM](https://www.airalo.com/help/using-managing-esims/ZSEEHBT5HW6F/can-i-reinstall-my-esim/54MPGHA4TCY1): public-app eSIMs usually cannot be reinstalled, while the new app can set the device up again without limit.
- [Ubigi: when does my data plan activate](https://cellulardata.ubigi.com/help-center/faq/esim-data-plan/when-does-my-ubigi-data-plan-activate/): SmartStart, the six-month expiry and the immediate start inside coverage.
- [Ubigi: installing the eSIM profile](https://cellulardata.ubigi.com/help-center/faq/faq-ubigi-ecommerce/installing-my-esim-profile-with-a-wi-fi-connection/): an internet connection over Wi-Fi or cellular data is required, and a stable Wi-Fi network is recommended.
- [Ubigi: re-installation and error messages](https://cellulardata.ubigi.com/help-center/faq/ubigi-esim-service/ubigi-esim-profile-re-installation-and-error-messages/): the five-reinstall limit and the need to delete the profile on the old device first.
- [China Mobile: international and HK/Macau/Taiwan roaming](https://www.10086.cn/roaming/yewu/ktgn/): 0 yuan, activation without a deposit, the SMS keywords and the online route.
- [China Mobile: VoLTE international roaming](https://www.10086.cn/roaming/yewu/volte/hb/): partner networks listed by destination, and incoming SMS shown as free in the VoLTE IMS SMS rate table.
- [China Mobile Beijing: international service page](https://service.bj.10086.cn/bjyd/web/service/myzq/service.html): Beijing's keyword is KTGM against the national GMKT, and the overseas hotline +86 138 0010 0186 is free from a China Mobile number.
- [China Unicom: international and HK/Macau/Taiwan roaming](https://iservice.10010.com/load/business/international/roaming.html): without the roaming permission the page sends the user to a store with their ID and a deposit; orders go through once it is in place.
- [China Telecom Guangdong: roaming FAQ](https://m.gd.189.cn/manyou/m/faq.html): the postpaid New Tianyi International card, voice-only roaming, and the overseas hotline +86 189 1891 0000 free to call while roaming.
- [China Telecom Guangdong: roaming rates](https://m.gd.189.cn/manyou/intro_pay.html): receiving texts free while roaming; its notice board also carries a separate announcement on prepaid voice and SMS roaming.

## About the links in this guide

The provider names above link to their own official sites. As of 13 December 2026 BrickSub has no affiliate or referral agreement with Ubigi, Airalo or Saily, so no link in this guide earns us a commission; the descriptions are written from the public help pages and terms listed under Sources.

