---
title: 'eSIM QR Code Generator: SM-DP+ Address or LPA to QR'
description: 'Your seller sent an activation code but no QR code. Paste the LPA string and get a scannable eSIM QR code in your browser: one or 30 at once, caption optional, PNG download.'
date: 2026-12-08
lastmod: 2026-12-08
verified: '2026-12-08'
category: esim
tags:
- eSIM
answer: 'Paste the line of text the seller sent and this page picks the activation code out of it and turns it into a scannable eSIM QR code in your browser: one code or 30 at once, caption and valid-until optional, PNG download. Nothing is uploaded and there is no sign-up, because the site is static and the conversion runs on your phone with no network needed. Free and account-free; checked 8 December 2026.'
read_note: Activation-code format checked against GSMA SGP.22 v2.6.1 section 4.1 and the manual-entry steps against Apple and Samsung support pages, read 8 December 2026. The tool itself runs in the browser and never uploads a code.
related:
- esim-compatible-phones-devices-list
- free-test-esim-qr-codes
aliases:
- /en/guides/esim-activation-code-qr-code/
---

You have an eSIM activation code but no QR code: the seller sent a line of text, or a chat full of them, and there is nothing to scan. Paste it below and this page turns it into a scannable QR code in your browser: one code or a batch of them, with an optional caption, saved as an image. The site is plain static with no backend server, so the whole conversion runs on your phone: no sign-up, no upload, no network needed.

## Turn the activation code into a QR code

Paste the whole message from the seller into the box: the tool picks the activation code out of it and the button lights up. Add a plan name and a valid-until line for the card if you want one; both are optional. Touch and hold the image if you are installing on this phone, or scan it from another screen.

{{< tool-esim-qr >}}

{{< ad >}}

## No QR code, only an activation code? What to do

An eSIM activation code is plain text: the QR code a seller sends is only a picture of that same text. Three ways to get from one to the other.

- **The code itself**: Most sellers send it as LPA:1$example.com$AAAA-BBBB-CCCC-DDDD, where the middle part is the SM-DP+ address and the last part is the activation code.
- **Paste it as it came**: the whole message goes into one box, chat wording and all; the tool finds the LPA code itself, and spaces or line breaks do not matter.
- **Then scan it**: iPhone: touch and hold the QR image in a browser, then Add eSIM. Samsung: Settings > Connections > SIM manager > Add eSIM. Both also accept the address and code typed in by hand.

## Where the SM-DP+ address and activation code come from

They come from whoever sells the plan; there is no public lookup. What matters is which part is which.

- **LPA:1$**: The prefix means this is an activation code in the SGP.22 format; section 4.1 of the spec defines it as `1$SM-DP+ address$matching ID`, with `LPA:` added in QR codes.
- **The middle part**: The SM-DP+ address, a hostname such as `example.com` or `rsp.truphone.com`. It is a server name, not a website you open.
- **The last part**: The matching ID, the activation code proper, usually uppercase letters, digits and hyphens.
- **If the seller sent only a code**: Ask for the SM-DP+ address as well; without it the code alone cannot build a working QR code.

## The QR code will not scan: what to check

Most failures are the screen, not the code. Go in this order.

- **Brightness and size**: Turn the screen brightness up and enlarge the image; a photo of a dim screen often fails.
- **Same phone**: A camera cannot scan its own screen. Touch and hold the image instead, or enter the address and code by hand.
- **Scan the saved file**: Save the PNG and open it on the device that needs the eSIM, then scan from that other screen or from the photo library if the phone supports it.
- **Then suspect the code**: If a known-good test code also fails, the issue is the phone, the network or the carrier lock, not this QR code.
- **After installing**: A deleted eSIM usually has to be reissued by the seller; do not delete one just to troubleshoot.

## Batch: paste a whole message, get 30 codes

Several codes in one message? Paste the lot into the same box: the tool finds every one of them, up to 30. Each becomes a card you can name, save as a PNG, or take away as one ZIP.

{{< ad >}}

## Plain mode: any text or link

Switch to Plain mode in the mode switch at the top to turn any text or link into a QR code; paste several lines and tick "one card per line" for a batch the same way.

## FAQ

- **What is an LPA string?**: The text form of an eSIM activation code, written `LPA:1$SM-DP+ address$activation code`. The QR code a seller sends is a picture of exactly this string; GSMA SGP.22 section 4.1 defines the format.
- **Where do I find the SM-DP+ address?**: From the seller, in the same message as the code, either inside the LPA string or as a separate line. There is no public list to look it up, and the address alone is not a website you visit.
- **Why will the QR code not scan?**: Usually brightness, size, or scanning from the same screen. Raise the brightness, use the saved PNG on another screen, or touch and hold the image on an iPhone. If a public test code also fails, the phone or the network is the problem.
- **Is my activation code uploaded?**: No. The QR code is drawn in your browser by JavaScript served from this site; the code never leaves the device, and there is no upload endpoint.
- **How do I know nothing is uploaded?**: The code is open source on GitHub (github.com/vvotzs/vvotzs.github.io). Open the browser's F12 network panel, press the button, and watch: apart from the page's own static files there are no requests at all. A static site has no backend and no endpoint that could receive a code.

## Caveats and open questions

- **One person, one code**: An activation code is issued for one device and one install. Generating the QR code again does not create new data; if the plan is already installed, scanning it again will fail.
- **Anywhere the codes came from**: Codes posted in public groups may be used up or revoked, and some are region-locked. A QR code that scans correctly can still be refused by the SM-DP+ server.
- **The look of the code**: This tool draws rounded modules in the site colours; a small number of older scanner apps prefer plain black squares. If one app refuses it, try another, or use manual entry.
- **Unverified**: Whether a specific phone can read a photo of a QR code from its own gallery depends on the model and OS version; Apple and Samsung document touch and hold or manual entry, not gallery scanning.

## Sources

- [SGP.22 RSP Technical Specification v2.6.1](https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-22-technical-specification-v2-6-1): Activation code format, section 4.1: 1$SM-DP+ address$matching ID, with LPA: prefixed in QR codes.
- [Set up eSIM on iPhone](https://support.apple.com/en-us/118669): Touch and hold a QR code on iOS 17.4 or later, and the manual-entry path.
- [Galaxy eSIM and supported network carriers](https://www.samsung.com/sg/support/mobile-devices/galaxy-esim-and-supported-network-carriers/): Scanning a QR code and entering an activation code by hand.
- [QR Code Generator for JavaScript](https://github.com/kazuhikoarase/qrcode-generator): The MIT-licensed library this page bundles locally to build the QR matrix.
- [This site's source](https://github.com/vvotzs/vvotzs.github.io): Every line of the static site, including this tool's esim-qr.js, so the zero-request claim can be checked.

## Related on this site

Check the phone supports eSIM before you install, and if this code is already installed and still will not connect, work through the error guides.

- [eSIM compatible phones and devices 2026](/guides/esim-compatible-phones-devices-list/): Check the model and region first →
- [Free test eSIM QR codes](/guides/free-test-esim-qr-codes/): Prove the phone can download an eSIM →
- Red Bull MOBILE free eSIM: 1.1GB free, the code arrives as text →
- CodSIM check-in free eSIM: Daily check-in, 100MB per week →

