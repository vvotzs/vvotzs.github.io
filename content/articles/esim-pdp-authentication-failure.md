---
title: 'eSIM PDP Authentication Failure: Six Things to Check'
description: Travel eSIM with signal but no data and a PDP authentication failure? Check the data line, roaming, APN and plan status before deleting anything.
date: 2026-12-07
lastmod: 2026-12-07
verified: '2026-12-07'
category: esim
tags:
- eSIM
cover:
  image: '/images/covers/esim.jpg'
  alt: 'A phone showing an Activate eSIM prompt resting on a packed suitcase'
  hidden: false
answer: PDP authentication failure means the phone is on the network but the carrier refused the data session, so neither the QR code nor the installation is usually the problem. Check that mobile data is pointed at the travel eSIM, that data roaming is on for that line and that the APN matches the seller's exactly, then whether the plan is active, out of data or expired; if it still fails, restart, reset network settings and contact the seller. Checked 7 December 2026.
read_note: 3GPP TS 24.008, the Android developer docs and Apple, Google and Samsung help pages, read 7 Dec 2026; anything not stated there is marked unverified.
related:
- fix-esim-activation-errors-3-8-timeout
aliases:
- /en/guides/esim-pdp-authentication-failure/
- /guides/esim-pdp-authentication-failure/
---

"PDP authentication failure" usually shows up on a freshly installed travel eSIM: there are signal bars, but nothing loads. PDP stands for Packet Data Protocol context, the data connection a phone sets up with the carrier's network when mobile data is turned on. The error means the phone reached the network, but the network did not accept the data session. Work through the checks below from easiest to hardest.

## The short answer: signal, but the data session is refused

- **What it is**: The phone is on the network, but the carrier refused the data connection. It does not mean the QR code is bad or that the eSIM failed to install.
- **Check first**: Whether mobile data is set to this eSIM, whether data roaming is on for it, and whether the APN matches what the eSIM seller gave you exactly. See Steps 1 to 3.
- **Then**: Whether the plan is active, out of data or expired. If it still fails, restart, reset network settings, then contact the eSIM seller. See Steps 4 to 6.

{{< ad >}}

## What a PDP authentication failure is, and where it happens

3GPP TS 24.008 calls the phone's request for a data connection PDP context activation. The network can refuse it with an ACTIVATE PDP CONTEXT REJECT message carrying a cause code.

These are the cause codes that matter here.

- **#29 user authentication failed**: The spec says the external packet data network rejected the request because user authentication failed. The on-screen "PDP authentication failure" most likely maps to this, but no maker publishes how cause codes become screen text (unverified).
- **#27 missing or unknown APN**: The APN is missing or the network does not recognise it. Step three below covers the APN.
- **#33 requested service option not subscribed**: The requested service is not subscribed. The spec does not say whether an inactive plan triggers this code (unverified).
- **The same codes in Android**: The Android developer docs list DataFailCause 29 as USER\_AUTHENTICATION, 27 as MISSING\_UNKNOWN\_APN and 33 as SERVICE\_OPTION\_NOT\_SUBSCRIBED, the same numbers as 3GPP.

## Step 1: make sure mobile data uses this eSIM

With two SIMs installed, only one number can use cellular data at a time (Apple's Dual SIM guide). If data is still on your home SIM, the new eSIM will not be used however healthy it is.

- **iPhone**: Settings > Cellular > Cellular Data, choose this eSIM, and make sure the line is turned on.
- **Pixel**: Settings > Network & internet > SIMs, set Mobile data to this SIM and make sure Use SIM is on.
- **Samsung**: Settings > Connections > SIM manager, set this eSIM as the Primary SIM for data and make sure its switch is on.

## Step 2: turn on data roaming for this eSIM

Data roaming lets the phone get online over other networks where the carrier has no coverage. Travel eSIMs often need it on at the destination, and the switch belongs to that eSIM's own settings.

- **iPhone**: Settings > Cellular, turn on Cellular Data; with two SIMs, tap the number first, then turn on Data Roaming under Cellular Data Options. If the date and time are wrong after you land, Apple says to turn on Set Automatically under General > Date & Time.
- **Pixel**: Settings > Network & internet > SIMs, pick this SIM and turn on Roaming.
- **Samsung**: Settings > Connections > Mobile networks, turn on Data Roaming. If it is greyed out, turn on mobile data first.

> [!WARNING]
> **Watch for roaming charges**: Turn roaming on for the travel eSIM only. Apple notes that with both lines on, the travel eSIM carries data but your home line may still incur roaming fees.

## Step 3: check the APN, including stray spaces and blanks

The APN (Access Point Name) defines the network path for cellular data. Apple warns that a wrong APN can cost you cellular data and add charges, and that you should not edit it unless your carrier tells you to.

- **Use only the seller's values**: Copy the eSIM seller's settings exactly and leave other fields alone. On iPhone it is Settings > Cellular > Cellular Data Network; on Pixel, Access point names in the SIM settings.
- **Stray spaces**: Copy and paste can add a space at either end. No official page covers spaces, but under 3GPP an APN the network does not recognise gets #27, so compare it character by character. This is our troubleshooting advice.
- **Blank APN**: Some sellers say leave the APN blank, others give a fixed value. Follow the seller; there is no general official rule (unverified).
- **Undoing changes**: On iPhone, tap Reset Settings on the Cellular Data Network screen to restore the carrier defaults. Updating iOS also resets manual APN changes unless a configuration profile is used, so check again after an update.

> [!NOTE]
> **No APN option**: Apple says you can only view or edit the APN if the carrier allows it. If neither location shows it, contact the carrier or eSIM seller.

## Step 4: confirm the plan is active, not used up and not expired

- **Active**: Apple's Dual SIM troubleshooting page says the plan must be set up, ready to use and free of any billing-related block.
- **Out of data**: Apple notes that going past an international plan's limit can leave you without data or with slower speeds. Usage is on the Cellular screen.
- **Expiry and when the clock starts**: Some plans start counting on arrival, others at installation, so check the seller's page. Google suggests asking the carrier to confirm nothing has changed with your data plan.

{{< ad >}}

## Step 5: restart, then consider a network settings reset

- **Restart first**: Toggle airplane mode, then restart. Apple's and Google's troubleshooting pages both start here.
- **iPhone: Reset Network Settings**: Settings > General > Transfer or Reset iPhone > Reset > Reset Network Settings. Apple says this resets all Wi-Fi networks and passwords, cellular settings, and VPN and APN settings.
- **Pixel**: Settings > System > Reset options > Reset mobile network settings. The separate Reset Bluetooth & Wi-Fi option deletes saved Wi-Fi connections.
- **Samsung**: Settings > General management > Reset > Reset network settings. Samsung says this resets Wi-Fi, Bluetooth and mobile network settings, so saved Wi-Fi networks need to be joined again.

> [!WARNING]
> **Before you reset**: Write down your Wi-Fi passwords, VPN settings and the seller's APN first. You will need to enter them again afterwards.

## Step 6: contact the eSIM seller

If every setting checks out and the error remains, the seller or its partner carrier needs to look at the account and the network side. Apple suggests having this ready.

- **The exact error**: A screenshot of the message on screen.
- **IMEI or EID**: On iPhone, Settings > General > About.
- **Number and account details**: Your phone number and carrier account password or PIN; skip the number for a data-only eSIM.
- **What you have tried**: Data line, roaming, the APN you entered and whether you reset network settings, so the seller does not have to ask.

## FAQ

- **Does a PDP failure mean the eSIM did not install?**: No. It means the phone reached the network but the operator refused the data session; the profile is installed fine. Do not rush to delete and reinstall.
- **Which checks fix it most often?**: First confirm mobile data is set to this eSIM, roaming is on for it, and the APN matches the seller's exactly — a stray space is enough to break it. Those three cover most cases.
- **What if APN and roaming are right and it still fails?**: Confirm the plan is active and not used up or expired, restart, then reset network settings if needed. If it still fails, send the seller the exact error and your EID — they can check the profile on your line.

## Caveats and open questions

- **Screen text and cause codes**: No maker publishes which 3GPP cause code becomes "PDP authentication failure"; this page only says #29 is the likely one.
- **Blank APN**: Whether a blank APN works depends on the seller and its carrier; unverified.
- **Menu names**: Pixel and Samsung paths follow their English help pages; names can differ by language and software version.

## Related on this site

If the trouble starts earlier and the eSIM will not download or install, with errors such as Reason Code 3.8 or Read timed out, see the activation errors guide. To check whether the phone itself can download an eSIM, try a public test QR code.

- [eSIM activation errors: 3.8, timeouts, full eUICC](/articles/fix-esim-activation-errors-3-8-timeout/): SGP.22 status codes and what to do for each →
- [Test eSIM QR codes: check your phone first](/articles/free-test-esim-qr-codes/): BetterRoaming and Maya codes, single-phone steps →

## Sources

- [3GPP TS 24.008 (ETSI TS 124 008 V19.5.0)](https://www.etsi.org/deliver/etsi_ts/124000_124099/124008/19.05.00_60/ts_124008v190500p.pdf): Section 6.1.3.1.3 reject causes and Annex I definitions of #27, #29 and #33.
- [DataFailCause](https://developer.android.com/reference/android/telephony/DataFailCause): Data connection failure constants, including 29, 27 and 33.
- [Using Dual SIM with an eSIM](https://support.apple.com/zh-cn/109317): One number uses cellular data at a time, and how to change it.
- [About cellular data roaming options](https://support.apple.com/zh-cn/109037): The roaming switch, date and time, usage limits and roaming fixes.
- [Use eSIM while traveling internationally](https://support.apple.com/zh-cn/118227): With both lines on, the travel eSIM carries data and the home line may still roam.
- [View and edit your APN](https://support.apple.com/zh-cn/102483): What the APN does, the cost of a wrong one, resetting it and iOS updates.
- [Reset network settings](https://support.apple.com/zh-cn/111786): Where the reset is and what it removes.
- [If you can't set up an eSIM on your iPhone](https://support.apple.com/zh-cn/102478): Airplane mode, the line toggle, restarting, and what to have ready for the carrier.
- [If Dual SIM with eSIM isn't working](https://support.apple.com/zh-cn/109322): Plans must be set up, ready to use and free of billing blocks.
- [Connect to mobile networks on a Pixel phone](https://support.google.com/pixelphone/answer/2926415?hl=en): Where Roaming, Access point names and the default data SIM live.
- [Fix mobile connectivity issues](https://support.google.com/pixelphone/answer/14116080?hl=en): Mobile data checks, the mobile network reset and checking the plan with the carrier.
- [SIM cards for your Galaxy phone or tablet](https://www.samsung.com/us/support/answer/ANS10001619/): SIM manager and the Primary SIM data setting.
- [How to turn international data roaming on or off](https://www.samsung.com/uk/support/mobile-devices/how-do-i-turn-international-data-roaming-on-or-off-on-my-samsung-galaxy-device/): Where the Data Roaming switch is and what to do when it is greyed out.
- [How to troubleshoot mobile data issues](https://www.samsung.com/uk/support/mobile-devices/how-to-troubleshoot-mobile-data-issues): Mobile data checks, a forced restart and the network settings reset.
- [When there's no network signal on your Galaxy](https://www.samsung.com/sa_en/support/mobile-devices/what-to-do-when-calls-disconnect-or-there-is-no-network-signal-on-your-galaxy-device): A network reset erases saved Wi-Fi, Bluetooth and mobile network settings.

