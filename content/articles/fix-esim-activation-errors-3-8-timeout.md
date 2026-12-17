---
title: 'eSIM Activation Errors: 3.8, Timeouts, Full eUICC'
description: 'Read the eSIM error code first: 3.8 means the activation code was refused, 8.1/4.8 a full eUICC, Read timed out a network issue, each mapped to SGP.22.'
date: 2026-12-07
lastmod: 2026-12-07
verified: '2026-12-07'
category: esim
tags:
- eSIM
cover:
  image: '/images/covers/phone-sim-cards.jpg'
  alt: 'A phone with cut-down SIM cards and a memory card beside it'
  hidden: false
answer: 'Read the code first: "Read timed out" or SocketTimeoutException is a network timeout, so switch between Wi-Fi and mobile data and retry rather than reissuing anything. Subject 8.2.6 / Reason 3.8 means the Matching ID in the activation code was refused (check whether it is already installed, then ask the seller to reissue), 8.1 / 4.8 means the eUICC is full and old eSIMs have to go, and an eSIM that installed but shows no signal gets the iPhone airplane-mode, line-toggle, restart and carrier-settings run. Codes mapped to SGP.22 and checked 7 December 2026.'
read_note: GSMA SGP.22 v2.6.1, the Oracle Java docs and Apple, Google and Samsung help pages, read 7 Dec 2026; anything not stated there is marked unverified.
related: []
aliases:
- /en/guides/fix-esim-activation-errors-3-8-timeout/
- /guides/fix-esim-activation-errors-3-8-timeout/
---

The usual ways an eSIM install fails: Download Failed with java.net.SocketTimeoutException: Read timed out after Confirm Profile in an eSIM manager app; Couldn't activate service on a Pixel with Subject Code 8.2.6 and Reason Code 3.8; or an out-of-space error halfway through. Most of these codes come from the GSMA eSIM specification SGP.22. Look the code up first, then decide whether to retry on another network, delete an old eSIM or ask the seller for a new code.

## The short answer: read the code first, then act

- **Network**: Read timed out / SocketTimeoutException is only a read timeout; switch Wi-Fi or mobile data and retry, the code is not the problem. See Step 2.
- **Code refused**: Subject 8.2.6 / Reason 3.8 means the Matching ID in the activation code was refused; check whether it is already installed, then re-check the code or ask the seller to reissue. See Step 3.
- **No room**: 8.1 / 4.8 means the eUICC is out of space; delete expired or unused eSIMs and retry. See Step 4.
- **Installed but no signal**: on iPhone, work through airplane mode, the line toggle, a restart and carrier settings. See Step 5.

{{< ad >}}

## Step 1: look up your code

Subject Code and Reason Code are SGP.22 status codes: the first names what failed, the second why. Each line gives where it sits in the spec (section and table in v2.6.1); codes we could not find in the text are left out.

- **8.2.6 / 3.8**: The MatchingID (the AC\_Token or EventID in the activation code) was refused. Check whether the eSIM is already installed; if not, recheck the code, then ask the seller for a new one. Source: SGP.22 v2.6.1, section 5.6.3, table 43.
- **8.1.1 / 3.8**: The EID does not match the one the SM-DP+ expects, so the code was prepared for another device. Send the seller this phone's EID for a new code. Source: SGP.22 v2.6.1, section 5.6.3, table 43.
- **8.1 / 4.8**: The eUICC does not have enough space for this profile. Delete expired or unused eSIMs and try again. Source: SGP.22 v2.6.1, section 5.6.3, table 43.
- **8.1 / 6.1**: The eUICC signature is invalid (table 43 also covers an invalid serverChallenge). Start the download again; if it repeats, give the seller the error and your EID. Source: SGP.22 v2.6.1, section 5.6.2 table 40 and section 5.6.3 table 43.
- **8.2.7 / 2.2, 3.8, 6.4**: The Confirmation Code is missing, refused, or out of retries. Get the code from the seller; once retries run out, the seller must issue a new order. Source: SGP.22 v2.6.1, section 5.6.2, table 40.
- **8.8.5 / 4.10, 6.4**: The download order has expired, or its retry limit is used up. Only the seller can issue a new one. Source: SGP.22 v2.6.1, section 5.6.3, table 43.
- **8.2.1 / 1.2**: The profile is not associated with this EID or is not in the Installed state. Ask the seller to check the profile. Source: SGP.22 v2.6.1, section 5.6.3, table 43.
- **8.2 / 1.2**: The profile has not yet been released. Wait for the seller to finish the order, or contact them. Source: SGP.22 v2.6.1, section 5.6.3, table 43.
- **8.8.1 / 3.8**: Invalid SM-DP+ address. If you typed it, check it character by character; if it came from a QR code, ask the seller. Source: SGP.22 v2.6.1, section 5.6.1, table 37.
- **8.8.4 / 3.7**: The SM-DP+ has no certificate signed by a GSMA CI that this eUICC supports. Nothing on the phone fixes it; the seller has to. Source: SGP.22 v2.6.1, section 5.6.1, table 37.
- **8.9.1 / 3.8**: Invalid SM-DS address, seen when the phone asks a discovery server for a profile. Contact the seller or carrier. Source: SGP.22 v2.6.1, section 5.8.1, table 48a.
- **SocketTimeoutException**: Read timed out: a network read took too long. Switch to another Wi-Fi network or to mobile data and retry once the connection is steady. Source: Oracle Java SE docs.

## Step 2: Read timed out — retry on another network

This raw exception usually comes from third-party Android apps that write to an eUICC or a removable eSIM card: after Confirm Profile, the screen turns to Download Failed and shows the Java exception as is.

- **What it means**: Oracle's Java docs define SocketTimeoutException as a timeout on a socket read or accept. In the GSMA eSIM architecture, the QR code connects the device to the SM-DP+ (the server that prepares and encrypts the profile) and the LPA passes the profile to the eSIM chip. So the app timed out waiting for data from the SM-DP+.
- **What it is not**: The exception only says a read timed out. It does not say the QR code is invalid or the card is faulty; a refused code has its own status, such as 8.2.6 / 3.8.
- **What to do**: Try another Wi-Fi network, or switch between Wi-Fi and mobile data, and retry once the connection is steady; Apple says an iPhone must be on Wi-Fi or a hotspot to set up an eSIM. If it keeps timing out, ask the seller to confirm the SM-DP+ address is working.

## Step 3: code 8.2.6 / 3.8 — the activation code was refused

In SGP.22, 8.2.6 is Matching ID and 3.8 is Refused. An activation code reads "1$SM-DP+ address$Matching ID", with "LPA:" in front when it is a QR code, and the SM-DP+ only processes Matching IDs it knows. So the phone reached the server, but the server would not accept the code.

1. Check whether it is already installed: Settings > Cellular on iPhone, SIM manager on Samsung, Network & internet > SIMs on Pixel. If the line is there, do not scan again.
2. If you typed the code, check it: the spec allows only upper-case letters, digits and "-" in a Matching ID.
3. Make sure you have not deleted this eSIM before: Apple says an erased eSIM has to be requested again from the carrier.
4. If none of that applies, send the seller a screenshot and your EID and ask for a new activation code.

## Step 4: a full eUICC — delete unused eSIMs and retry

- **In the spec**: SGP.22 has two: 8.1 / 4.8 from the server (the eUICC lacks space for this profile) and installFailedDueToInsufficientMemoryForProfile in the installation result (section 2.5.6).
- **Not quite the same as a count limit**: Samsung says a device can download up to 20 eSIM profiles, but larger profiles leave room for fewer, so chip capacity sets the real number; its Russian site adds 2 to 10 eSIMs depending on the model, with the error "Pamyat zapolnena" (memory full) when space runs out. Apple says an iPhone can hold eight or more eSIMs.
- **What to do**: Delete expired eSIMs or ones you are sure you no longer need, then retry. Apple warns not to erase an eSIM as a troubleshooting step unless the carrier says so, because you would need a new one; so only remove ones you really are done with.
- **Samsung phones sold in mainland China**: Samsung China says Galaxy phones bought in mainland China store at most 2 eSIMs, so one must be deleted before adding a travel eSIM.

## Step 5: iPhone stuck activating — installed but no signal

Apple's order: after each step, open Control Center and see whether the carrier appears in the status bar; if not, move to the next step.

1. Turn Airplane Mode on and off.
2. Settings > Cellular, find the number you are activating, and turn the line off and on.
3. Restart the phone.
4. Settings > General > About, and check the eSIM section for a carrier settings update.
5. If it still fails, contact the carrier or eSIM seller with the exact error and your IMEI or EID; on iOS 18 or later the Apple Support app can run extra diagnostics.

{{< ad >}}

## Other causes: carrier locks, regions and reinstalling

- **Carrier lock**: On iPhone, Settings > General > About shows Carrier Lock; only "No SIM restrictions" means unlocked, and only the original carrier can unlock it. Apple lists the alert "The SIM card inserted in this iPhone does not appear to be supported". A Pixel bought from a carrier can be SIM-locked for up to 2 years; if "SIM card isn't supported" or "Your service can't be activated" shows after unlocking, Google gives steps to refresh the SIM status. Samsung also sends you back to the original carrier.
- **Invalid SIM or No SIM**: Apple: confirm the plan is active and the phone is unlocked, restart and check for a carrier settings update; with an eSIM, contact the carrier.
- **Regional limits**: Apple: an eSIM from a mainland China carrier cannot be used on a device bought outside mainland China, and only some iPhone models support eSIM there. Samsung China: overseas profiles cannot be downloaded in mainland China and vice versa, and installing an overseas eSIM needs location services on.
- **Reinstalling after deleting**: Apple: after erasing an eSIM, get a new one from the carrier; do not erase one as a troubleshooting step.
- **Two more Samsung messages**: Samsung's Russian site also lists "Ispolzuetsya na drugom ustroystve" (in use on another device) and "Istek srok deystviya QR-koda" (QR code expired). Its advice: ask the carrier for a new code if the QR or activation code expired, retry later on an unstable network, and reset mobile network settings; if adding failed in a third-party app, turn the eSIM on in Settings > Connections > SIM manager and wait 1 to 2 minutes without restarting. The wording in other languages is unverified.

## If the QR code will not scan: enter the SM-DP+ address and code

- **Split the code first**: The QR content looks like "LPA:1$SM-DP+ address$activation code": the part between the two $ signs is the SM-DP+ address, the last part the activation code (Matching ID).
- **iPhone**: Settings > Cellular > Add Cellular Plan, tap Enter Details Manually at the bottom, and fill in the SM-DP+ address and activation code; enter the seller's confirmation code if asked.
- **Samsung**: Settings > Connections > SIM manager > Add eSIM > Scan QR code, then Enter activation code and type the seller's code.
- **Pixel**: Google's help page goes as far as Settings > Network & internet > SIMs > Add SIM > Set up an eSIM; it does not name the manual entry option (unverified).

## How to find your EID

The EID identifies the eSIM chip. Sellers ask for it when reissuing a code or checking an 8.1.1 / 3.8 error.

- **iPhone**: Settings > General > About.
- **Pixel**: Settings > About phone > SIM status, then EID; it is also on the box.
- **Samsung**: Settings > About phone > Status information, then EID (the path on Samsung's Russian site; names can vary).

## FAQ

- **What does Reason Code 3.8 mean?**: Under Subject Code 8.2.6 it means the MatchingID — the AC\_Token or EventID in the activation code — was refused. Check whether the eSIM is already installed, then re-check the code.
- **Do I need a new code for Read timed out?**: No, it is a network read timeout. Switch to stable Wi-Fi or mobile data and download again; only suspect the code itself after several failures.
- **How do I free up eUICC space?**: Delete expired or unused eSIMs and retry; the seller can usually reissue a deleted profile. Be sure the line is truly done with — on iPhone deleting frees the slot but restoring needs a fresh scan.

## Caveats and open questions

- **Screen text**: Pixel's "Couldn't activate service" and "Download Failed" in third-party apps are not on Google's help pages; this page only maps the codes to SGP.22. Whether every code a phone shows comes from the SM-DP+ side is unverified.
- **Codes left out**: Pixel's Operation Code 9 / Error Code 10014 appears only in community posts and seller help pages, not on Google's own pages, so it is not listed.
- **The suggested fixes**: SGP.22 defines what codes mean, not what users should do; the first steps above are based on those meanings and the makers' own pages.

## Related on this site

If you have ruled out the network and storage and it still fails, try a public test QR code to tell a phone problem from a code problem. If the eSIM is installed and has signal but shows PDP authentication failure and no data, work through the six checks in the PDP guide.

- [Test eSIM QR codes: check your phone first](/articles/free-test-esim-qr-codes/): BetterRoaming and Maya codes, single-phone steps →
- [eSIM compatible phones and devices 2026](/articles/esim-compatible-phones-devices-list/): Check your model and region first →
- [eSIM PDP authentication failure: six checks](/articles/esim-pdp-authentication-failure/): Signal but no data →

## Sources

- [SGP.22 RSP Technical Specification v2.6.1](https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-22-technical-specification-v2-6-1): Status codes (5.2.6, 5.6.1 table 37, 5.6.2 table 40, 5.6.3 table 43, 5.8.1 table 48a), installation results (2.5.6) and the activation code format (4.1).
- [A guide to eSIM Architectures](https://www.gsma.com/solutions-and-impact/technologies/esim/wp-content/uploads/2024/08/A-guide-to-eSIM-Architectures.pdf): The roles of SM-DP+, LPA and SM-DS in consumer eSIM, and the QR download flow.
- [SocketTimeoutException (Java SE 21)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/net/SocketTimeoutException.html): Definition: a timeout on a socket read or accept.
- [Set up eSIM on iPhone](https://support.apple.com/zh-cn/118669): QR codes, touch and hold, Enter Details Manually, and eight or more eSIMs.
- [If you can't set up an eSIM on your iPhone](https://support.apple.com/en-us/102478): Airplane mode, the line toggle, restarting, carrier settings and what to have ready.
- [How to erase an eSIM](https://support.apple.com/zh-cn/102421): Do not erase an eSIM to troubleshoot; a new one must come from the carrier.
- [How to unlock your iPhone](https://support.apple.com/zh-cn/109316): Where Carrier Lock is shown and the unsupported SIM alert.
- [If you see Invalid SIM or No SIM](https://support.apple.com/zh-cn/108914): Active plan, unlocking, restarting and the carrier.
- [Use eSIM while traveling internationally](https://support.apple.com/zh-cn/118227): The unlock requirement and the limit on mainland China carrier eSIMs.
- [Set up a new eSIM](https://support.google.com/pixelphone/answer/16115470?hl=en): Adding an eSIM from Settings.
- [Use your Pixel phone with any mobile carrier](https://support.google.com/pixelphone/answer/7107188?hl=en): SIM-lock terms, post-unlock alerts and how to refresh the SIM status.
- [Find your IMEI and other Pixel phone ID numbers](https://support.google.com/pixelphone/answer/10402530?hl=en): Where to find the EID.
- [Errors when adding an eSIM (Russian)](https://www.samsung.com/ru/support/mobile-devices/an-error-appears-when-adding-esim-on-samsung-galaxy): Memory full, in use on another device, expired QR code, and where the EID is.
- [What is the maximum number of eSIM profiles](https://www.samsung.com/ae/support/mobile-devices/what-is-the-maximum-number-of-esim-profiles-for-my-galaxy-device/): Up to 20 profiles, limited in practice by chip memory.
- [Galaxy eSIM and supported network carriers](https://www.samsung.com/sg/support/mobile-devices/galaxy-esim-and-supported-network-carriers/): Scanning a QR code and entering a code by hand.
- [Using eSIM on a Galaxy in mainland China](https://www.samsung.com.cn/support/mobile-devices/how-to-use-esim-on-a-samsung-galaxy-device-in-mainland-china/): Two eSIMs at most on mainland models, and where profiles can be downloaded.
- [Why is my Galaxy phone network locked?](https://www.samsung.com/ae/support/mobile-devices/what-to-do-if-galaxy-phone-has-network-lock-issue/): Why phones are locked and getting an unlock code.

