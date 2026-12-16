---
title: 'eSIM Privacy: Why Apps Block Sign-ups & Detect Region'
description: A new eSIM changes one signal. Your phone still reports SIM country, time zone, language, Wi-Fi and card country, which is why some sign-ups get flagged.
date: 2026-12-08
lastmod: 2026-12-08
verified: '2026-12-08'
category: esim
tags:
- eSIM
cover:
  image: '/images/covers/esim.jpg'
  alt: 'A phone showing an Activate eSIM prompt resting on a packed suitcase'
  hidden: false
answer: 'A travel eSIM changes the exit IP and nothing else: the phone still reports the card''s MCC on Android, the SIM country, language, time zone, location, Wi-Fi scans and the app store and card country, which is why some sign-ups get flagged. The two hardest to hide are the MCC inside the card and the exit IP that roaming hands back to the home operator''s country. What helps is knowing what is visible and switching off permissions you never needed to give; checked 8 December 2026.'
read_note: ITU-T E.212, 3GPP TS 23.003, Android and Apple developer docs (including the iOS 16.4 release notes), GSMA IR.88, a USENIX Security 2025 paper, Taiwan's CFCT survey of October 2026, TikTok's Help Center and privacy policy, read 8 Dec 2026; anything not stated there is marked unverified.
related:
- esim-compatible-phones-devices-list
- free-esim-trials
aliases:
- /en/guides/why-apps-detect-real-region-on-roaming-esim/
- /guides/why-apps-detect-real-region-on-roaming-esim/
---

You paid more than local data would cost, installed a travel eSIM, and then Oracle Cloud Free Tier replied that it could not verify you. That is not just bad luck. The eSIM changed one signal, the exit IP, while the phone kept reporting a dozen others: the country code inside the SIM, the system language, the time zone, nearby Wi-Fi, the country where the card's home network sits. This page goes through what a phone hands over, and what you can actually control.

## The short answer: you changed one IP, the phone reports a set of identities

- **It is not about a sloppy setup**: A different eSIM, a different exit IP and no location permission still leave several layers in place.
- **A travel eSIM never sold you a new identity**: It changes the exit IP. The MCC in the card, the language and the time zone stay where they were. You bought data, not another country's identity.
- **The phone talks by itself**: SIM country code, language, time zone, location, Wi-Fi scan results, app store and card country are all readable.
- **The two hardest to hide**: On Android, the MCC inside the card (iPhone apps can no longer read it), and the exit IP that roaming hands back to the home network operator's country.
- **What helps**: Knowing what is visible, and switching off permissions you never needed to give.

{{< ad >}}

## Layer by layer: what the phone actually hands over

Picture a phone holding up a dozen signs at once, and only one of them says where you are.

- **The card**: MCC and MNC, the country and network the subscription belongs to.
- **The network**: The exit IP, and the DNS resolver that looked up the domain.
- **The system**: Language, time zone, device model, even installed fonts.
- **Location**: GPS when granted, plus cell towers and nearby Wi-Fi access points.
- **Account and money**: App store country, the country of the payment card, the sign-up phone number.

None of this is a leak. These are the details systems are built to provide to apps, which is exactly why they are hard to leave behind.

## Layer one: the three digits inside the card

An IMSI is three parts: a three-digit MCC, a two- or three-digit MNC, and the subscriber number (3GPP TS 23.003). The MCC says which country the subscription belongs to.

Two SIMs is where the joke writes itself: you set the travel eSIM for data, feel untouchable, and the mainland card is still sitting in the other slot with 460 written on it. On Android an app can query any subscription it likes, so which card it reads is its own choice; on iPhone, apps built with the 16.4 SDK or later get no MCC at all.

- **Common codes**: 460 mainland China, 454 Hong Kong, 440 and 441 Japan, 450 Korea, 234 and 235 the United Kingdom, 310 to 316 the United States, 525 Singapore (ITU list).
- **An eSIM is the same**: A virtual profile still carries an IMSI, and its home network is read from MCC plus MNC, so a "Japan eSIM" is not necessarily issued in Japan.
- **Over seventy percent are not local**: In October 2026 Taiwan's CFCT had 172 travel eSIMs measured on Android, reading the home network (HPLMN) from the IMSI; 72.1% were not in the advertised destination, and the Korea and mainland China groups had none. The same survey counts 40.7% by corporate group as belonging to overseas units of China's three state carriers. That is a different question, who runs the card's network, and the two figures are not interchangeable; neither should be quoted alone. This reads the home network, not the exit IP.
- **Android**: `getSimOperator()` returns the SIM's MCC and MNC; it needs the SIM to be ready and asks for no extra permission.
- **One exception**: The USENIX paper notes that some travel eSIMs switch IMSI when moving between regions to reach local networks, so on a card that does this the MCC `getSimOperator()` returns is not necessarily fixed.
- **What stays out of reach**: The IMSI itself (`getSubscriberId()`) has needed a privileged permission since Android 10, so an ordinary app gets the country, not the subscriber identity.
- **iOS: no reading at all**: Apple's iOS & iPadOS 16.4 Release Notes state that `CTCarrier` returns static values for apps built with the iOS 16.4 SDK or later (76283818). What decides this is the SDK the app was built with, not the OS version on the phone. The value is a placeholder: MCC and MNC 65535, carrierName and isoCountryCode "--", the same on both lines of a dual-SIM phone. Apps built with an older SDK still read a real value.
- **Dual SIM**: iOS offers carrier information per line, but after the 16.4 SDK both lines return the placeholder values above; Android can query a chosen subscription, and whether an app looks is its own choice.

> [!NOTE]
> **A new eSIM is not a new phone**: The profile changes; the other card in the tray and the system settings around it do not.

## Layer two: which country the traffic leaves from

Roaming does not turn into a local network once you land. GSMA's explainer says the visited network carries your data over international transit back to your home network, and the home network connects you to the internet.

- **Two models**: Home-routed roaming (HRR), where traffic returns to the home gateway, and local breakout (LBO), where it leaves from the visited country.
- **What HRR produces**: An exit IP where the home network operator sits, not the brand's own country. In the USENIX Security 2025 study of 25 providers, 14 had exit IPs geolocated in the US, where the tests ran; the rest sat in China, Poland, the UK, Denmark and elsewhere, mostly at third-party operators such as Webbing and Transatel.
- **One example**: That study saw an Irish-brand eSIM exit through a China Mobile address, while a US carrier's eSIM gave a US address, which is where its home network is.
- **LBO is the rarer one**: The same paper calls local breakout less common among travel eSIM providers, because it needs dedicated partnerships with local operators. Most travel eSIMs are cards issued elsewhere that roam, with traffic returning to the provider's gateway.
- **A rough test**: If the plan only works with Data Roaming switched on, it most likely uses a roaming architecture rather than a local operator (CFCT's own rule of thumb).
- **A shared exit**: Mobile networks rely on carrier-grade NAT (the shared block in RFC 6598), so one public address serves many subscribers. A risk engine sees a crowded address, not your home broadband.

So a "foreign" IP can sit with the home network operator while you stand somewhere else. Two facts, neither of them where you are.

The product page says "a foreign IP, the world at your fingertips"; what arrives is home routing plus a shared exit: the exit is elsewhere, the identity is not.

## Layer three: language, time zone, location and Wi-Fi

- **Language and time zone**: Apps get both from the system, and TikTok's privacy policy lists time zone settings among the data it collects. A European IP with a UTC+8 clock is a contradiction that needs no permission at all.
- **Location**: Precise position needs your permission, but cell towers and Wi-Fi access points can also place a device; Google's Geolocation API works from exactly those two inputs.
- **The Wi-Fi door has closed**: Android needs fine location for scan results, and iOS needs precise location plus an entitlement for the current network's name and BSSID.
- **The bit that stings**: Turning GPS off feels thorough, and then, on Android, a Wi-Fi scan hands over the routers around you, which is arguably more personal than a city name. iPhone gives third-party apps no scan results at all.

## Layer four: money and accounts

- **The card's country**: Payment APIs give the merchant the country of the card (the country field on a Stripe card object), whatever the IP says.
- **App store country**: Your Apple Account country or Google Play country is a separate setting with its own rules.
- **The sign-up number**: The country code of the phone number used at sign-up stays on the account.
- **Regulated services**: Banks and similar providers check identity documents and the country that issued them under their own rules, which they do not publish in detail.

## What happens when the signals disagree

No platform publishes its rules, so treat the following as familiar situations rather than documented triggers.

- **WhatsApp**: A verification code that never arrives, or a sign-up called unusual, on a number and a device that disagree about the country.
- **Facebook**: A new account restricted within minutes and asked for verification.
- **Oracle Cloud Free Tier**: A sign-up that ends at "unable to verify", after the card and the connection were both changed.
- **Overseas bank onboarding**: An application paused for a manual review it never explains.
- **AI subscriptions**: A plan that reports it is not available in your country, while the IP says otherwise.

The common thread is a mismatch between the device's profile and the account's country, not one single value.

{{< ad >}}

## A 30-second check: how transparent you look right now

Turn off Wi-Fi, use only this eSIM for data, then open these in order. All are free web tools, and their results are for reference only.

1. cloudflare.com/cdn-cgi/trace: The lightest page. loc= is the country, colo= the data centre that served you.
2. ipinfo.io/json: Read country, city and org (the ASN) to see which operator the exit belongs to.
3. dnscheck.tools: See which resolver looked up the domain, and whether it sits in the same country as the IP.

> [!NOTE]
> **Disagreeing results are normal**: The exit IP, the resolver and the locale sit on different layers, and any layer left behind makes the profile inconsistent.

## Which signals you can control

Controlling exposure is not the same as disguising it. The goal here is fewer unnecessary signals, not a different country on your profile.

- **Location permission**: Give precise location only to apps that need it, and check the list now and then.
- **Wi-Fi scanning**: On Android a scanning switch sits beyond the Wi-Fi toggle; review it with the location permission. On iPhone third-party apps get no nearby scan results, so the location permission is the control.
- **Account details**: The country on your app store, bank and carrier accounts is worth knowing, because each is checked on its own.
- **Before buying a card**: Look at the home network, not the product name, and expect data roaming to be required.
- **What stays out of reach**: The MCC on Android, a home-routed exit, and how a platform weighs any of this.

## Buying a travel eSIM without getting burned

A cheap eSIM is not automatically a scam, but the deals that sound too good usually are. Five things to check before you pay, or scan.

- **Buy where you can verify it**: The operator's own site or a known platform. Our deal criteria are the same: an official, checkable offer, still live, with the price written plainly.
- **"Lifetime data" and "unlimited, never expires"**: Almost always fiction. Data costs money; long plans either throttle, or change their terms later.
- **QR codes from strangers**: An activation code is the credential. Installing someone else's code attaches your device to their plan, so never scan a code you did not buy.
- **Prices far below the official channel**: Resellers at half price usually recover the difference elsewhere.
- **Read the code before you install**: Check the operator, the SM-DP+ address and the plan name against the seller's page first.

- eSIM activation code to QR code: Generate a scannable code from an LPA string in the browser, with nothing uploaded →

## Case: why TikTok looks at the SIM card's region

- **In 2020**: After TikTok left Hong Kong, reporters wrote that it restricted access by SIM card and IP (Fortune, SCMP); the company has never published the rule.
- **The official line**: TikTok says it estimates approximate location from SIM card region, IP address and device system settings, and keeps estimating with Location Services off. The account region is set at sign-up from the SIM card's region or the IP address, and can be changed later if the conditions are met: you are in that country and active there, you meet its minimum age, any earnings are settled, and the app is the latest version. After one change it may not offer another.
- **Technical evidence**: A 2024 study of India's app blocks found TikTok calling the SIM country API and sending a country parameter only when an Indian SIM was installed; on dual-SIM phones it read the primary SIM.
- **What the studies tested**: A Hong Kong SIM in 2020 and an Indian SIM in 2024; none of the material tested a mainland China SIM.
- **Do not overread it**: TikTok publishes no blocking rule, and the same card can behave differently across accounts and app versions.

## FAQ

- **I switched to a foreign eSIM and still got flagged. Why?**: Because the sign-up sees more than the IP: the SIM's country code, the other SIM in a dual-SIM phone, the system language and time zone, and location where permitted.
- **Can an app really see the other SIM in my phone?**: Not on iPhone: apps built with the iOS 16.4 SDK or later get the same placeholder values on both lines. On Android the system APIs expose carrier information per subscription, but whether an app uses them is its own choice, and one measurement found apps reading only the primary SIM.
- **If I turn off GPS, does an app lose my city?**: Not necessarily. Cell towers and Wi-Fi access points can place a device without GPS, if the app holds location permission.
- **Is a "Japan eSIM" always issued by a Japanese operator?**: No. Most travel eSIMs are issued elsewhere and roam; read the home network rather than the product name.
- **Can I switch all of this off?**: No. Some of it is part of how mobile networks work. What you can switch off is the permission-based layer, plus the details you choose to put on an account.
- **Is a travel eSIM useless then?**: Not at all. For data abroad it is convenient and often cheaper. It changes your exit IP, not who the phone says you are; treat the marketing as marketing.

## Caveats and open questions

- **Weighting is unpublished**: No platform says how much each signal counts, so the ordering here is ours.
- **MCC on iOS**: The 16.4 release notes say `CTCarrier` returns static values for apps built with that SDK or later; the exact placeholders (MCC and MNC 65535, carrierName and isoCountryCode "--") come from developer testing, and both lines of a dual-SIM phone return the same.
- **Vendor builds**: The no-permission claim for `getSimOperator()` follows the AOSP source; individual manufacturer builds were not tested.
- **Third-party tools**: The check pages above are independent services, and their readings are indicative, not official.
- **Rules and law**: Platform terms and local law apply to how a connection is used; presenting a false region can breach them.

## Related on this site

- [2026 eSIM-compatible phones and devices](/articles/esim-compatible-phones-devices-list/): Check the model and the region variant before buying →
- [2026 free eSIM roundup](/articles/free-esim-trials/): What each free plan gives, what it costs you and where it works →
- eSIM activation code to QR code: Turn an LPA string into a scannable code in the browser →
- [Google AI not available: three region settings](/articles/google-ai-region-not-available/): Location, terms country and Play country are separate →

## Sources

- [who.1ms.dog](https://who.1ms.dog/): A page that probes your exit IP, DNS and fingerprints, 136 checks with Shanghai and Tokyo vantage points; a reference link only, not a tool recommendation.
- [ITU-T E.212 (06/2024)](https://www.itu.int/rec/dologin_pub.asp?id=T-REC-E.212-202406-I%21%21PDF-E&lang=e&type=items): The IMSI, MCC and MNC definitions, and the 90x non-geographic range.
- [ITU Operational Bulletin 1280, Annex E.212B](https://www.itu.int/dms_pub/itu-t/opb/sp/T-SP-E.212B-2023-PDF-E.pdf): The MNC list, including China Mobile on 460 00.
- [ITU Operational Bulletin 953, Annex E.212A](https://www.itu.int/dms_pub/itu-t/opb/sp/T-SP-E.212A-2010-PDF-E.pdf): The MCC list, with 460 for China and 454 for Hong Kong.
- [3GPP TS 23.003 V19.5.0](https://www.etsi.org/deliver/etsi_ts/123000_123099/123003/19.05.00_60/ts_123003v190500p.pdf): Section 2.2, the composition of the IMSI.
- [TelephonyManager](https://developer.android.com/reference/android/telephony/TelephonyManager): The class reference and its per-subscription method.
- [AOSP TelephonyManager.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/telephony/java/android/telephony/TelephonyManager.java): getSimOperator() needs no permission; getSubscriberId() requires a privileged one.
- [Best practices for unique identifiers](https://developer.android.com/training/articles/user-data-ids): Android 10's limits on non-resettable identifiers.
- [Request permission to access nearby Wi-Fi devices](https://developer.android.com/develop/connectivity/wifi/wifi-permissions): Scan results still need fine location.
- [iOS & iPadOS 16.4 Release Notes](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-16_4-release-notes): Core Telephony deprecations: CTCarrier returns static values for apps built with the iOS 16.4 SDK or later (76283818).
- [serviceSubscriberCellularProviders](https://developer.apple.com/documentation/coretelephony/cttelephonynetworkinfo/servicesubscribercellularproviders): Carrier information per service, deprecated from iOS 16.
- [CNCopyCurrentNetworkInfo](https://developer.apple.com/documentation/systemconfiguration/cncopycurrentnetworkinfo): Precise location and the Wi-Fi entitlement are required for SSID and BSSID.
- [Change your Apple Account country or region](https://support.apple.com/en-us/118283): A local payment method and other conditions.
- [GSMA IR.88 LTE and EPC Roaming Guidelines (v21.0, June 2020)](https://www.gsma.com/newsroom/wp-content/uploads/IR.88-v21.0.pdf): Home-routed and local-breakout architectures; v21.0 is not the current release.
- [Mobile SMS and Data Roaming Explained (GSMA, 2008)](https://www.gsma.com/about-us/wp-content/uploads/2012/03/smsdataroamingexplained.pdf): Data goes back to the home network, which connects the user to the internet.
- [eSIMplicity or eSIMplification? (USENIX Security 2025)](https://www.usenix.org/system/files/usenixsecurity25-motallebighomi.pdf): 25 providers measured in the US; Table 1 lists every exit IP, its geolocation and its operator; local breakout is called less common; MaxMind and IPinfo can disagree on one address.
- [MaxMind: geolocation accuracy](https://support.maxmind.com/knowledge-base/articles/maxmind-geolocation-accuracy): 99.8% at country level, never enough to identify a person.
- [RFC 6598](https://www.rfc-editor.org/rfc/rfc6598.html): Shared address space for carrier-grade NAT.
- [Geolocation API overview](https://developers.google.com/maps/documentation/geolocation/overview): Location from cell towers and Wi-Fi access points.
- [TikTok: Account region](https://www.tiktok.com/support/faq_detail?id=7543896418571033093): The region is set at sign-up from the SIM card's region or IP address, and a later change has conditions.
- [Location information on TikTok](https://www.tiktok.com/support/faq_detail?id=7543897457726593542): SIM card region, IP and device settings are used even with Location Services off.
- [TikTok US Privacy Policy](https://www.tiktok.com/legal/page/us/privacy-policy/en): Time zone settings and mobile carrier among the data collected.
- [Fortune, 13 July 2020](https://fortune.com/2020/07/13/tiktok-ban-workaround/): TikTok restricted Hong Kong users by SIM card and IP (cited as reporting/research).
- [SCMP/Abacus, 11 July 2020](https://www.scmp.com/abacus/tech/article/3092574/tiktok-has-officially-pulled-out-hong-kong-you-can-still-use-it-if-you): The blocks were based on IP address and SIM card (cited as reporting/research).
- [Out in the Open: On the Implementation of Mobile App Filtering in India (PAM 2024)](https://www.devashishgosain.com/assets/files/On_app_filtering_in_India_PAM_24_Camera_Ready.pdf): TikTok calls the SIM country API; on dual-SIM phones it reads the primary SIM (cited as reporting/research).
- [CFCT, 6 October 2026](https://www.consumers.org.tw/product-detail-4144281.html): The official survey: the HPLMN method, 172 samples, and the separate 72.1% (network location) and 40.7% (corporate group) criteria.
- [CNA, 6 October 2026](https://www.cna.com.tw/news/ahel/202610060203.aspx): The CFCT survey of 172 travel eSIMs and its method.
- [LTN, 6 October 2026](https://news.ltn.com.tw/news/life/breakingnews/5597401): 27.9% of samples had a home network in the advertised country.
- [UDN, 6 October 2026](https://udn.com/news/story/7266/9798153): 118 seller pages named a different operator from the lab result.
- [ETtoday, 6 October 2026](https://www.ettoday.net/news/20261006/3250123.htm): Korea and mainland China had no sample with a local home network.
- [PTS News, 6 October 2026](https://news.pts.org.tw/article/830140): 40.7% belonged to overseas units of China's three state carriers.
- [CNA, 28 June 2026](https://www.cna.com.tw/news/ahel/202606280020.aspx): Taiwan's security agency's five precautions for buying eSIMs, from reputable platforms to keeping the QR code private.
- [Stripe: the Card object](https://docs.stripe.com/api/cards/object): The card's country field.
- [Cloudflare Trace](https://www.cloudflare.com/cdn-cgi/trace): ip, loc and colo for the current connection.
- [IPinfo](https://ipinfo.io/json): Country, city and ASN for the current IP.
- [dnscheck.tools](https://dnscheck.tools/): Which resolvers looked up the request.

