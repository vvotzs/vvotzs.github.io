---
title: "eSIM 激活码转二维码：只有 LPA 也能扫"
url: esim-activation-code-qr-code
description: "只有 eSIM 激活码、没有二维码？粘贴 LPA 字符串就在浏览器里生成可扫的二维码：单条或批量 30 条，可加文字、存 PNG，激活码不上传。"
category: esim
kicker: "eSIM 工具"
crumb: "激活码转二维码"
date: 2026-12-08
verified: 2026-12-08
draft: false
seo_title: "eSIM激活码转二维码：LPA二维码生成"
topic: "eSIM 流量"
card_title: "粘贴激活码，现场生成二维码"
card_desc: "单条或批量 30 条，可加文字、存 PNG →"
read_note: "激活码格式按 GSMA SGP.22 v2.6.1 第 4.1 节核对，手动输入与扫码路径按 Apple、三星官方帮助页，2026-12-08 读取；工具本身在浏览器本地运行，不上传任何激活码。"
title_en: "eSIM Activation Code to QR Code: LPA Converter"
description_en: "Your seller sent an activation code but no QR code. Paste the LPA string and get a scannable eSIM QR code in your browser: one or 30 at once, caption optional, PNG download."
kicker_en: "ESIM TOOL"
crumb_en: "Activation code to QR"
seo_title_en: "eSIM Activation Code to QR Code: LPA Generator"
topic_en: "eSIM data"
card_title_en: "Paste the code, get a QR code"
card_desc_en: "One or 30 at a time, caption, PNG →"
read_note_en: "Activation-code format checked against GSMA SGP.22 v2.6.1 section 4.1 and the manual-entry steps against Apple and Samsung support pages, read 8 December 2026. The tool itself runs in the browser and never uploads a code."
deals:
  - redbull-mobile-free-esim
  - codsim-checkin-free-esim
related_guides:
  - esim-compatible-phones-devices-list
  - free-test-esim-qr-codes
all_deals_in:
  - esim
batch_limit: 30
grid_columns: 3
qr_dark: "#9A4A10"
qr_accent: "#F38020"
qr_bg: "#FFF1E6"
default_text: ""
body_en: |
  You have an eSIM activation code but no QR code: the seller sent a line of text, or a chat full of them, and there is nothing to scan. Paste it below and this page turns it into a scannable QR code in your browser: one code or a batch of them, with an optional caption, saved as an image. The site is plain static with no backend server, so the whole conversion runs on your phone: no sign-up, no upload, no network needed.

  ## Turn the activation code into a QR code

  Paste the full LPA string, or just the SM-DP+ address plus the activation code, then press the button. Touch and hold the image if you are installing on this phone, or scan it from another screen.

  tool: esim-qr

  ## No QR code, only an activation code? What to do

  An eSIM activation code is plain text: the QR code a seller sends is only a picture of that same text. Three ways to get from one to the other.

  - **The code itself**: Most sellers send it as `LPA:1$dp.esimdigi.com$029LV-4THJ9-RFA21-D927R`, where the middle part is the SM-DP+ address and the last part is the activation code.
  - **Split it, or paste it whole**: This tool accepts the whole LPA string in one field, or the address and code in two fields, so you can copy exactly what the seller sent.
  - **Then scan it**: iPhone: touch and hold the QR image in a browser, then Add eSIM. Samsung: Settings > Connections > SIM manager > Add eSIM. Both also accept the address and code typed in by hand.

  ## Where the SM-DP+ address and activation code come from

  They come from whoever sells the plan; there is no public lookup. What matters is which part is which.

  - **LPA:1$**: The prefix means this is an activation code in the SGP.22 format; section 4.1 of the spec defines it as `1$SM-DP+ address$matching ID`, with `LPA:` added in QR codes.
  - **The middle part**: The SM-DP+ address, a hostname such as `dp.esimdigi.com` or `rsp.truphone.com`. It is a server name, not a website you open.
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

  Sellers and Telegram groups often post dozens of codes in one message, mixed with emoji numbers and Chinese or English chatter. Batch mode pulls the codes out and lays the QR codes in a grid.

  1. Copy the entire message, emoji and all, and paste it into the box in the batch tab.
  2. Press Find the codes: full LPA strings are read first, then an address with its nearby code, then long bare codes.
  3. Check the list; every address, code and caption can be edited, and rows you do not need can be deleted. The row number is the card number (QR_01, QR_02…).
  4. Press Make the QR codes: up to the batch limit from this page's settings are drawn in a 3-column grid, each labelled QR_01 and up so you can match it to the original message, with Save and Copy on every card.
  5. Press Download all as ZIP to get the whole set, named QR_01.png upwards, plus a text list of the payloads.

  ## Plain mode: any text or link

  The mode switch at the top also has a Plain mode: it does not look for activation codes, it simply turns whatever you paste into the same house-style QR code with the same downloads.

  - **Single**: a URL, a note, Wi-Fi credentials; paste it and the code appears.
  - **Batch**: one item per line, blank lines skipped; still up to 30 codes, still a 3-column grid, still numbered from QR_01.
  - **Back to eSIM mode**: tap eSIM mode at the top and the address and activation-code fields return.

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

  - [SGP.22 RSP Technical Specification v2.6.1](https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-22-technical-specification-v2-6-1): Activation code format, section 4.1: `1$SM-DP+ address$matching ID`, with `LPA:` in QR codes.
  - [Set up eSIM on iPhone](https://support.apple.com/en-us/118669): Touch and hold a QR code on iOS 17.4 or later, and the manual-entry path.
  - [Galaxy eSIM and supported network carriers](https://www.samsung.com/sg/support/mobile-devices/galaxy-esim-and-supported-network-carriers/): Scanning a QR code and entering an activation code by hand.
  - [QR Code Generator for JavaScript](https://github.com/kazuhikoarase/qrcode-generator): The MIT-licensed library this page bundles locally to build the QR matrix.
  - [This site's source](https://github.com/vvotzs/vvotzs.github.io): Every line of the static site, including this tool's esim-qr.js, so the zero-request claim can be checked.

  ## Related on this site

  Check the phone supports eSIM before you install, and if this code is already installed and still will not connect, work through the error guides.

  - [eSIM compatible phones and devices 2026](/en/guides/esim-compatible-phones-devices-list/): Check the model and region first →
  - [Free test eSIM QR codes](/en/guides/free-test-esim-qr-codes/): Prove the phone can download an eSIM →
  - [Red Bull MOBILE free eSIM](/en/d/redbull-mobile-free-esim/): 1.1GB free, the code arrives as text →
  - [CodSIM check-in free eSIM](/en/d/codsim-checkin-free-esim/): Daily check-in, 100MB per week →
---

手里只有 eSIM 激活码（长这样：LPA:1$地址$激活码），没有二维码，扫不上？把这段字符粘进下面的框，几秒钟就能生成一个能扫的 eSIM 二维码：单条、批量 30 条都行，还能在码下加一行文字，存成图片发出去。本站是纯静态站，没有后端服务器，整个转换在你自己手机里跑：不用注册、不上传，也不依赖网络。

## 先把激活码变成二维码

粘贴完整的 LPA 字符串，或者分开填 SM-DP+ 地址和激活码，点一下「生成二维码」。要装 eSIM 的是同一台手机，就长按生成的图片识别；另一台设备扫屏幕上的码也行。

tool: esim-qr

## 没有二维码只有激活码怎么办

eSIM 激活码本来就是一段文字，二维码只是这段文字的图片。三条路走通就行。

- **先认清码本身**：商家多半发的是 `LPA:1$dp.esimdigi.com$029LV-4THJ9-RFA21-D927R` 这种形态：中间的 `dp.esimdigi.com` 是 SM-DP+ 地址，最后一段是激活码。
- **要么整串粘，要么拆开填**：这个工具两个入口都能用——一整串 LPA 贴进一个框，或者把地址和激活码分两栏填，照着商家的原文抄不会错。
- **拿到码再去装**：iPhone 在浏览器里长按二维码图片，轻点「添加 eSIM」；三星是 Settings > Connections > SIM manager > Add eSIM。两边也都能手动输入地址和激活码。

## SM-DP+ 地址和激活码在哪里看

这两样都来自卖你套餐的那个人，没有公开查询处。要分清的是哪一段是哪一段。

- **开头的 LPA:1$**：表示这是一串 SGP.22 格式的激活码；规范第 4.1 节写的是 `1$SM-DP+ 地址$匹配 ID`，做成二维码时前面加 `LPA:`。
- **中间那段**：SM-DP+ 地址，形如 `dp.esimdigi.com`、`rsp.truphone.com` 的主机名。它是一台服务器，不是让你打开的网页。
- **最后那段**：匹配 ID，也就是真正的激活码，通常是大写字母、数字和连字符。
- **只收到一段码时**：记得跟商家要 SM-DP+ 地址；少了地址，光有码拼不出能用的二维码。

## 二维码扫不出来怎么排查

多数时候不是码坏了，是屏幕和光线的问题。按这个顺序来。

- **亮度和大小**：把屏幕调亮、把图片放大；拍一张灰蒙蒙的屏幕照片，扫描器常常读不出来。
- **同一台手机**：相机扫不到自己的屏幕。iPhone 长按图片识别，或者直接手动输入地址和激活码。
- **换个屏幕扫**：把生成的 PNG 存下来，发到要装 eSIM 的那台设备上再扫，或在支持相册识别的机型上从相册打开。
- **再怀疑码**：拿一张公开的测试码也装不上，问题就在手机、网络或网络锁，不在这个二维码。
- **装上之后别再删**：删掉的 eSIM 通常要找商家重发，别拿删除当排障步骤。

## 批量转换：一次贴进来 30 条

商家和 Telegram 群常常一口气发几十条码，中间夹着表情序号和一堆说明文字。批量模式负责把码挑出来，按网格出图。

1. 把整段消息原样复制，表情和中文都带上，粘进「批量生成」标签页的输入框。
2. 点「识别激活码」：先找完整的 LPA 串，再找「地址 + 附近的激活码」，最后找长的裸激活码。
3. 看一眼清单：地址、激活码、文字都能改，用不上的行直接删掉；行号就是卡片的编号（QR_01、QR_02…）。
4. 点「生成二维码」：最多按本页设置的上限生成（现在是 30 条），3 列网格排列，每张都带 QR_01 这样的编号，方便对着原文核对；每张都能「存图」或「复制」。
5. 需要全拿就走「全部下载 ZIP」：包里的 PNG 按 QR_01.png、QR_02.png 命名，另附一份文本清单。

## 普通模式：任意文字或链接也能转

工具顶部的模式切换里还有一个「普通模式」：不认激活码，贴什么就转什么，同一个二维码样式、同一套下载。

- **单条**：网址、一段说明、Wi-Fi 账号密码，贴进去直接出码。
- **批量**：一行一条，空行自动跳过；同样最多 30 条、同样 3 列网格、同样按 QR_01 起编号。
- **切回 eSIM 模式**：再点一下顶部的「eSIM 模式」，地址和激活码两栏就回来了。

## 常见问题

- **LPA 字符串是什么？**：eSIM 激活码的文字形式，写法是 `LPA:1$SM-DP+ 地址$激活码`。商家发的二维码就是这串文字的图片，格式定义在 GSMA SGP.22 规范第 4.1 节。
- **SM-DP+ 地址在哪里找？**：找卖你套餐的商家，它和激活码在同一条消息里，要么在 LPA 串中间，要么单独一行。没有公开处可以查，它也不是让你访问的网页。
- **二维码扫不出来怎么办？**：先看亮度和尺寸，再看是不是同一块屏幕在扫。调亮屏幕、把存下来的 PNG 换到另一台设备上扫，iPhone 可以直接长按图片识别；公开测试码也失败，就是手机或网络的问题。
- **激活码会被上传吗？**：不会。二维码由本站提供的 JavaScript 在你的浏览器里画出来，激活码不离开设备，页面上也没有任何上传接口。
- **怎么证明没上传？**：代码全开源在 GitHub（github.com/vvotzs/vvotzs.github.io）；生成时可以按 F12 打开浏览器网络面板，点一次「生成二维码」，除了页面自己的静态资源，看不到任何对外请求。纯静态站没有后端，也没有能接收激活码的接口。

## 提醒与待核实

- **一张码只对一次安装**：激活码是按一台设备、一次安装发的。重新生成二维码不会变出新流量，套餐已经装上了再扫一次，多半被服务器拒绝。
- **群里转发的码**：公开群里流出的码可能已经被用掉、被商家作废，或者限制地区。二维码扫得出来，SM-DP+ 那边照样可能拒绝。
- **码的样子**：这里画的是圆角模块加站点配色的码，少数老旧扫描器只认黑白方块；某个 App 读不出时换一个，或改用手动输入。
- **待核实**：某些机型能否直接从相册识别二维码、从截图里添加 eSIM，官方帮助页没有统一说法；Apple 与三星写明的是长按识别和手动输入。

## 来源与参考

- [SGP.22 RSP Technical Specification v2.6.1](https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-22-technical-specification-v2-6-1)：激活码格式第 4.1 节：`1$SM-DP+ 地址$匹配 ID`，二维码里前面加 `LPA:`。
- [在 iPhone 上设置 eSIM](https://support.apple.com/zh-cn/118669)：iOS 17.4 起长按邮件或浏览器里的二维码，以及手动输入详细信息的路径。
- [Galaxy eSIM and supported network carriers](https://www.samsung.com/sg/support/mobile-devices/galaxy-esim-and-supported-network-carriers/)：扫码与手动输入激活码的路径。
- [QR Code Generator for JavaScript](https://github.com/kazuhikoarase/qrcode-generator)：本页本地打包的 MIT 许可二维码库，只用来生成二维码矩阵。
- [本站源码](https://github.com/vvotzs/vvotzs.github.io)：纯静态站的全部代码（含这个工具的 esim-qr.js），可自行核对生成过程与零请求。

## 站内相关

装之前先确认手机支持 eSIM；码本来能用、装上却连不上数据，就去排错那两篇。

- [2026 支持 eSIM 的手机与设备清单](/guides/esim-compatible-phones-devices-list/)：先按品牌与地区核对机型 →
- [公开的 eSIM 测试二维码](/guides/free-test-esim-qr-codes/)：先用测试码确认手机能下载 →
- [Red Bull MOBILE 免费 eSIM](/d/redbull-mobile-free-esim/)：1.1GB 免费，激活码只给文字 →
- [CodSIM 签到免费 eSIM](/d/codsim-checkin-free-esim/)：每日签到攒流量，100MB/7 天起 →
