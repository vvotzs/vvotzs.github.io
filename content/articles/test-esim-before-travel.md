---
title: 'How to Test an eSIM Before Travel: 5 Checks'
description: 'Five things a phone lets you check before you fly: the model, the install, the line setup, bank codes and a Wi-Fi call. Data waits for landing.'
date: 2026-12-13T18:55:00+08:00
lastmod: 2026-12-13
verified: '2026-12-13'
category: esim
tags:
- eSIM
cover:
  image: '/images/covers/esim.jpg'
  alt: 'A phone showing an Activate eSIM prompt resting on a packed suitcase'
  hidden: false
answer: 'Five checks finish at home: *#06# for a 32-digit EID, the carrier lock on iPhone, whether your regional model has eSIM at all, whether the travel eSIM installs over Wi-Fi as a second line, and that the home line keeps data roaming off while the travel eSIM carries data. You can also trigger one bank code and place an Airplane-mode-plus-Wi-Fi call to prove Wi-Fi Calling works. Data, hotspot, speed and how apps see you wait for landing; checked 13 December 2026.'
read_note: Apple support 109317, 118569 and 123879, Airalo's help centre (coverage, validity policy, APN), Saily's activation and APN articles, and Ubigi's install and activation pages, read 13 Dec 2026; day-pass triggers and Wi-Fi Calling country lists are covered in our pre-flight dual-SIM guide, not repeated here.
related:
- pre-flight-esim-dual-sim-check
- free-esim-trials
- free-test-esim-qr-codes
- esim-compatible-phones-devices-list
- why-apps-detect-real-region-on-roaming-esim
aliases:
- /en/guides/test-esim-before-travel/
- /guides/test-esim-before-travel/
---

Testing a travel eSIM before you fly goes wrong in one predictable way: people install it, see no data, and decide the plan is broken. Installing is the part you can finish at home; the connection is not. This page goes through what a phone can really verify before departure, what only works after landing, and the order to do it in.

## The short answer: five checks you can finish at home

- **Testable, the hardware**: *#06# for a 32-digit EID, the carrier lock on iPhone, and whether your regional model has an eSIM at all — see Step 1.
- **Testable, the install**: over Wi-Fi the travel eSIM should appear as a second line you can switch on and choose for data — see Step 2.
- **Testable, the line setup**: which line carries data, roaming off on the home line, and where the APN and roaming switches live — see Step 3.
- **Testable, the codes**: make the travel eSIM the data line, then trigger one bank code and watch it reach the home line — see Step 4.
- **Testable, Wi-Fi Calling**: switch it on, then place a call with Airplane mode plus Wi-Fi; a connected call proves the switch and the account — see Step 5.
- **Not testable**: data, hotspot, speed, Wi-Fi Calling from abroad and how apps see you. All of that waits for landing.

{{< ad >}}

## Step 1: check that this phone can hold an eSIM

This step costs nothing and takes five minutes, and everything else rests on it: a locked or incompatible phone refuses a perfectly good plan.

- **Look for an eUICC**: Type \*#06# in the dialler. A 32-digit EID means there is eSIM hardware inside; IMEI and MEID alone mean this phone cannot hold a profile. A few Android builds hide the EID from that code, so the EID line in Settings is the tie-breaker.
- **iPhone, the lock**: Settings > General > About > Carrier Lock must read No SIM restrictions. A locked phone refuses another carrier's profile even when the EID is there.
- **Android has no lock screen**: Seeing Add eSIM proves nothing, because locked phones show it too. Ask the carrier, check its own app, or insert another carrier's SIM and see whether it registers.
- **The regional build decides it**: iPhone 17 and 18 models bought in the US, US Virgin Islands, Canada, Mexico, Japan, Guam and six Gulf states have no SIM tray, and in mainland China only the iPhone 18 Pro, 18 Pro Max, Duo, 17e and Air support eSIM. The model name is not the answer; the market is.
- **How many lines fit**: iPhone 13 and later run two eSIMs at once, with or without a tray, so a home eSIM plus a travel eSIM is fine. A mainland-China iPhone holds at most two eSIMs, and a deleted mainland eSIM can only be restored at a carrier store.
- **No tray means no plan B**: iPhone Air, Duo and US iPhone 14 and later have no SIM slot, so if the profile will not install there is no physical-card rescue at the airport.

## Step 2: install the travel eSIM and recognise a finished install

Installing is the only part you can finish completely before departure, so do it while the Wi-Fi is fast and support is awake. Success is not "no error message": it is a line that exists in settings and can be switched on.

- **Read the validity policy first**: most packages start counting at the first connection, but a rare few start at installation — those begin burning the moment you scan.
- **Install over a real connection**: installing needs internet, over Wi-Fi or cellular data; Ubigi recommends a stable Wi-Fi network, and Saily adds that an active call blocks the install.
- **Give it a few minutes**: Airalo says activation can take a few minutes and asks you not to leave the screen, and Saily adds that installation takes up to four minutes and may finish in the background after an error, so look in the SIM settings before retrying — installing the same eSIM twice is what causes the error.
- **What success looks like**: a second line appears, can be switched on, labelled, and chosen as the data line; with no coverage it reads No Service or Searching, which is the normal resting state rather than a broken profile.
- **Do not delete it afterwards**: codes are usually single-use. Public Airalo eSIMs generally cannot be reinstalled, Ubigi allows five reinstalls, and Saily's in-app Delete eSIM is permanent, so remove the line in the phone's settings instead.
- **Phones bought in mainland China**: a non-mainland profile cannot be installed while you are located in the mainland; it installs abroad, with location services on, so make sure there is a working connection at the airport.

## Step 3: place both lines, and know where the switches are

The install only proves the phone accepted a profile. Line placement decides the bill and the signal. iPhone and Android word it differently but you are looking for the same four things: a default data line, roaming off on the home line, roaming on for the travel line, and the APN.

- **iPhone, choose the data line**: Settings > Cellular > Cellular Data, then pick the travel eSIM. The home line stops carrying data the moment you do.
- **Home line, Data Roaming off**: Settings > Cellular > the home line > Data Roaming, off. This is the switch that stops data from triggering a day pass.
- **Travel eSIM, Data Roaming on**: Saily requires roaming on its eSIM and says it adds no charge; Airalo and Ubigi connect through partner networks the same way.
- **Android, default data SIM**: Settings > Network & internet > SIMs (Pixel) or Connections > SIM manager (Samsung), then set the travel eSIM as the SIM used for mobile data.
- **Where the APN lives**: iPhone: Settings > Cellular > the travel line > Cellular Data Network. Android: Mobile networks > Access Point Names. New Airalo sets it automatically with globalapn as a fallback, Saily’s APN is wbdata (normally automatic, filled by hand only when data will not connect), and if that page does not exist at all the provider has already pushed the setting.
- **Turn data switching off for now**: Saily recommends it so the phone cannot fall back to home data; Apple's page and its own footnote disagree about what the switch does (see Caveats).
- **Label the line on the spot**: call it Travel or Data, because every later step refers to it and a generic eSIM 2 is easy to confuse with the home line.

## Step 4: the home number and the bank code, as far as home can check

Codes are the most valuable item on the list and the easiest to misread: SMS is not data, so moving the data line to the travel eSIM does not disturb incoming texts — but whether a code arrives abroad is only known abroad.

- **SMS is not data**: receiving a text needs no mobile data and does not touch the travel eSIM's allowance; a data-only plan is not a reason for codes to stop.
- **Test it the moment the data line moves**: trigger one bank code from the app after switching data to the travel eSIM, and confirm it still lands on the home line. This is what catches a wrongly placed line.
- **Confirm the number on file**: the bank must have the number on the card you are carrying; change it now if you have moved or cancelled a line.
- **The half that waits for landing**: abroad the home line must attach to a local network before a text can arrive, and the backup set (authenticator, the bank's push approval, printed recovery codes, a second number) plus the MMS footnote are laid out in our pre-flight dual-SIM guide, so set those up from there.

## Step 5: Wi-Fi Calling is one test you can really run at home

Wi-Fi Calling is one of the few things you can genuinely test before flying: switch it on at home, then place a call with Airplane mode plus Wi-Fi. It solves coverage, not cost, and it has to be enabled before you leave.

- **Turn it on before departure**: Verizon states that an iPhone must be connected to the Verizon network in the US to activate Wi-Fi Calling, and that it cannot be switched on after you leave; Android phones usually activate over any connection.
- **How to test it**: Airplane mode on, Wi-Fi on, call a family member or your own second number. If it will not connect, the carrier side is not provisioned yet.
- **Billing and country limits**: calls to home-country numbers are free, calls to other countries follow each carrier's international plan, and some countries block Wi-Fi Calling outright — the figures, the day-pass triggers and the 13-destination list live in our pre-flight dual-SIM guide, not repeated here.

{{< ad >}}

## What cannot be tested: data, hotspot, speed, and how apps see you

This is where pre-flight searches usually go wrong: a finished install is not a working connection, and the providers say so themselves.

- **Data**: Airalo states that an eSIM only works inside its coverage area and that installing before you are there will not give you a connection even with every setting done; Saily states plainly that you cannot test its eSIM before you arrive.
- **A plan that covers your home country starts the clock**: regional and global packages that include where you live connect at home and start counting validity immediately.
- **Hotspot**: it needs data first, so it is a landing-day test; while you are reading, check that the package allows hotspot at all, because not every provider does.
- **Speed, 5G and signal**: these come from the partner network on the ground and cannot be judged in advance.
- **How apps see you**: besides the data IP, the phone still reports the country code inside the SIM, its system language and time zone, and GPS, so banks and streaming apps may still recognise where you are; we cover that separately on this site.
- **Whether the APN needs a manual entry**: only a real connection shows whether the automatic setup took.

## Trying real data at home: count the cost first

Someone always wants to buy a small package and "just test it". That instinct costs money: a travel plan's value sits in the days after landing, and testing at home may burn its only validity window.

- **Plans that start at installation**: a minority begin counting the moment the profile is installed, so the test is the usage.
- **Plans that cover home**: these connect at home and start counting straight away.
- **A free allowance is the cheaper test**: a 1 GB trial is enough to run the whole setup once and throw away.
- **To check the phone alone, install one public test profile**: it proves the phone accepts an eSIM, and you delete it afterwards so it does not occupy a slot.
- **Delete test lines before you fly**: a leftover test line is exactly what gets mixed up with the real plan on landing day.

## Landing day, in this order

When you land, walk through this before reinstalling anything.

1. **Check three switches**: the travel line is on, it is the data line, and data roaming is on for it.
2. **Turn Wi-Fi off**: load a page. If data works, everything else is detail.
3. **If there is no data**: Airplane mode on for ten seconds, then off; restart the phone; check the APN again.
4. **Test the rest**: try hotspot, then have somebody send an SMS to the home line.
5. **Then support**: check the plan status and remaining data in the provider's app, and send screenshots of the SIM settings with the message.

## FAQ

- **Can I test the data before I fly?**: No. Travel plans connect only inside their coverage area, which both Airalo and Saily state, and a plan that covers home starts counting the moment you use it.
- **Is a finished install enough?**: Half of it. It proves the phone accepts the profile; data, hotspot and the APN are only known after landing.
- **Does installing start the clock?**: Usually not — most packages start at the first connection — but a few start at installation, so read the validity policy of that package first.
- **Should I switch the home line off?**: Not if you need codes. Keep it on with data roaming off, and avoid answering calls or sending texts on it.
- **Do codes still arrive after I move the data line?**: Yes. SMS is not data, and the home line still receives normally at home; abroad it depends on the home line attaching to a local network.
- **Does a test eSIM take up a slot?**: Yes, until you delete it, and a mainland-China iPhone holds two eSIMs at most.

## Caveats and open questions

- **The providers' wording moves**: the Airalo and Saily help pages were read on 13 December 2026; providers change rules without notice.
- **No Service does not mean a broken install**: with no coverage the line reads No Service as a normal resting state; the real failure is a line that never appears in settings.
- **Mainland China is still opening up**: Apple's 9 September 2026 page lists five models, three carriers and a store visit; that scope can widen.
- **Day passes and Wi-Fi Calling country lists are elsewhere**: the US carrier figures live in our pre-flight dual-SIM guide; re-check them if you change carrier.
- **Menu paths vary by build**: they follow current iPhone, Pixel and Samsung builds, and firmware labels differ by region, so follow the label on the screen.
- **APN values change**: globalapn and wbdata are those two providers' values today; if they differ, the in-app installation instructions win.

## Sources

- [When can I use my eSIM?](https://www.airalo.com/help/getting-started-with-airalo/E8DFWD88SHUX/when-can-i-use-my-esim/EQOCBMXDPSB2): coverage-area connection, and the two validity triggers.
- [How do I change my APN settings?](https://www.airalo.com/help/getting-started-with-airalo/E8DFWD88SHUX/how-do-i-change-my-apn-settings/O0V0KFU5QNJM): automatic APN, the globalapn fallback, and the iOS and Android paths.
- [How to activate your Saily eSIM](https://support.saily.com/hc/en-us/articles/15751572038300-How-to-activate-your-Saily-eSIM-before-and-after-you-travel): the statement that the eSIM cannot be tested before arrival, the wbdata APN, and installing with the line switched off.
- [Saily: reinstalling your eSIM](https://support.saily.com/hc/en-us/articles/12822203571100-How-to-reinstall-your-Saily-eSIM-on-the-same-or-a-new-phone): installation can take up to four minutes, may finish in the background even if you see an error, and an active call blocks the installation.
- [Saily: data plan management](https://support.saily.com/hc/en-us/articles/21484628749084-Saily-data-plan-management): the 180-day activation window and automatic activation.
- [Using Dual SIM with an eSIM](https://support.apple.com/en-us/109317): one data line at a time, Allow Cellular Data Switching, the No Service resting state.
- [Learn which type SIM your iPhone or iPad uses](https://support.apple.com/en-us/118569): eSIM-only markets, and the mainland and Hong Kong dual nano-SIM models.
- [Using eSIM with your iPhone in China mainland](https://support.apple.com/en-us/123879): the five models, the rule that non-mainland profiles cannot be installed inside the mainland, and the two-eSIM limit.
- [Ubigi: installing the eSIM profile](https://cellulardata.ubigi.com/help-center/faq/faq-ubigi-ecommerce/installing-my-esim-profile-with-a-wi-fi-connection/): an internet connection over Wi-Fi or cellular data is required, and a stable Wi-Fi network is recommended.
- [Ubigi: when does my data plan activate](https://cellulardata.ubigi.com/help-center/faq/esim-data-plan/when-does-my-ubigi-data-plan-activate/): SmartStart, the six-month window, and the immediate start inside coverage.
- [Verizon Wi-Fi Calling FAQs](https://www.verizon.com/support/wifi-calling-faqs/): the iPhone has to be on the US network to activate Wi-Fi Calling, and it cannot be enabled after leaving.
- [Get a SIM or eSIM and add it to your Pixel](https://support.google.com/pixelphone/answer/7086887?hl=en): the Pixel path to adding an eSIM.

