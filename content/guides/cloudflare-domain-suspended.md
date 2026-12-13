---
title: "Cloudflare 域名被暂停怎么办？clientHold 查法与申诉"
url: cloudflare-domain-suspended
description: "This domain has been suspended 多半不是 Cloudflare 挂了：邮箱验证没过、域名过期或被举报滥用。先看 WHOIS 认出是谁停的。"
category: cloud
date: 2026-12-13T23:40
verified: 2026-12-13
draft: false
read_note: "Cloudflare Registrar 帮助中心（FAQ、故障排查、续费、注册人联系信息、域名状态与 Registrar API 状态取值、Blocked Content、滥用举报义务、联系客服的套餐限制、域名注册协议 4.3、Registrar 滥用流程页）、ICANN 的 EPP 状态码说明与注册数据准确性页面、Cloudflare 自助订阅协议，以及 Cloudflare 社区与开发者论坛里两条「域名被暂停」实录（2025-09、2026-01），2026-12-13 逐页读过；编辑手上没有处于 suspended 状态的域名，没有走完一次真实申诉，按钮路径按官方文档写，页面文案按社区转贴标注。"
title_en: "Cloudflare Domain Suspended? Fix It and Appeal"
description_en: "This domain has been suspended is usually not Cloudflare being down: an unverified registrant email, an expired domain or an abuse report."
read_note_en: "Cloudflare Registrar docs (FAQ, troubleshooting, renewals, registrant contact updates, domain status and the Registrar API status values, Blocked Content, abuse report obligations, support eligibility by plan, the Domain Registration Agreement 4.3, the Registrar abuse process page), ICANN's EPP status code and registration data accuracy pages, Cloudflare's self-serve subscription terms, and two community threads documenting a suspended domain (September 2025 and January 2026), all read on 13 December 2026. The editor had no suspended domain and completed no real appeal; button paths follow the docs and page wording is attributed to the community where it comes from."
body_en: |
  Open your own site and a single line reads "This domain has been suspended". The first instinct is to blame Cloudflare. Usually it is not Cloudflare: the name still exists in DNS, and what has been paused is its **registration** — by your registrar, by the registry behind your TLD, or by your hosting provider.

  Who pressed the button matters more than the sentence itself. This guide goes in the order the problem arrives: identify who suspended the name, then restore it by type. Every claim is tied to Cloudflare or ICANN wording; where neither says anything, the text says "community".

  ## The short answer: five notices, five different desks

  - **The page mentions ICANN contact verification**: the registrant email was not verified within 15 days, so the registrar suspended the name under ICANN rules. Verifying it restores the domain; if Cloudflare is your registrar, resend the email in the dashboard, otherwise ask that registrar. → the **registrar**.
  - **A parked page and the domain has just expired**: days 31 to 40 after expiry are the suspension window and a renewal brings it back; days 41 to 70 are redemption, with a restore fee; days 71 to 75 delete it. → the **registrar**, with a payment.
  - **The email or page mentions abuse, phishing, copyright or terms of service**: a registrar or Cloudflare Trust & Safety action. → an **appeal**, Step 4.
  - **The domain is registered elsewhere and only uses Cloudflare for DNS**: Cloudflare only runs resolution and cannot suspend a registration it does not hold. → the **Registrar** field in WHOIS.
  - **Your host panel says Account suspended**: that is the host, not the domain. → the **host**.

  > [!NOTE]
  > "This domain has been suspended" is a template that many registrars and hosts reuse. Two facts decide who to contact: the Registrar in WHOIS, and who sent the notice.

  ## Step 1: identify who suspended it in two minutes

  - **WHOIS**: look up the domain at lookup.icann.org and read two lines — Registrar, which company holds the registration, and Domain Status, the current status codes. Only "Cloudflare, Inc." (IANA ID 1910) means Cloudflare registered it.
  - **Read the status codes** (ICANN's own wording): **clientHold** "tells your domain's registry to not activate your domain in the DNS and as a consequence, it will not resolve", and ICANN calls it uncommon, usually enacted during legal disputes, non-payment, or when the domain is subject to deletion. **serverHold** is set by the registry and also stops resolution; your registrar is still the way to fix it. **redemptionPeriod** means the grace period after expiry has passed and a 30-day restore window is running. **pendingDelete** means it is queued for deletion and cannot be recovered.
  - **Do not mistake a lock for a suspension**: **clientTransferProhibited** only blocks transfers; the domain still resolves.
  - **Check the Cloudflare dashboard**: Manage domains, pick the domain, Manage, and read the expiry date and renewal status. The Registrar API lists seven registration statuses: active, registration_pending, transfer_pending, expired, suspended (Cloudflare's note: "The registry suspended the domain"), redemption_period and pending_delete.
  - **A green dashboard proves little**: in a community case from January 2026 the dashboard showed everything normal while visitors got the suspension page (community); the registrar swapping nameservers for parking ones, which Cloudflare's FAQ documents, is exactly the kind of cause a zone view cannot show.

  ## Step 2: the registrant email was never verified (the most common cause)

  ICANN's rule is hard: within 15 days of a registration, an inbound transfer, or a change to the registrant details, a registrar must verify the registrant email. If it gets no affirmative response it "must verify the information manually or suspend the registration until it can verify it". A second rule is harsher: where the registrant wilfully provides inaccurate data or fails to update it or answer an accuracy inquiry within 15 days, the registrar "must terminate or suspend the domain name registration or place it on clientHold and clientTransferProhibited until the data can be confirmed".

  Cloudflare's FAQ is blunter: when the registrant email is unverified or the verification link has expired, ICANN requires the registrar to place a hold and Cloudflare "temporarily replaces your nameservers with parking nameservers", which is why the site stops resolving; "once you complete verification, your nameservers are automatically restored".

  Three fixes, in order:

  - Resend the verification email from the email verification settings in the Cloudflare dashboard.
  - Check spam and promotions; the verification mail often lands there.
  - Confirm under Manage domains, your domain, Contacts that the registrant email is an address you can actually receive mail at.

  Two traps:

  - **Verification only triggers when the registrant email differs from your verified Cloudflare account email** (Cloudflare's troubleshooting page). A typo or a mailbox that does not exist yet means the mail never arrives.
  - **Changing the registrant email is not instant**: a change of first name, last name, organisation or email counts as a Change of Registrant. Cloudflare emails an approval link, the request auto-cancels after seven days, and when the email changes both the old and the new address must approve. Approving applies a 60-day transfer lock unless you tick "Do not apply 60 day transfer lock" before accepting.

  One lesson worth keeping: **do not use the domain's own mailbox as the registrant address**. The moment the domain is suspended, the verification mail lands in a mailbox that cannot be opened, and only a human can fix it (community cases). Use a separate mailbox you read every week.

  Some extensions differ: for .mx, .nz and .ca the verification mail comes from a third party, noreply@emailverification.info, and the registry may swap your nameservers for ns1.emailverification.info until verification completes (Cloudflare's troubleshooting page).

  ## Step 3: the domain expired — how much time is left

  Cloudflare starts auto-renew about 30 days before expiry, retries three more times and makes the last attempt on the day before expiry. Its FAQ says plainly that a failed renewal is almost always a payment problem: an expired card, insufficient funds, a 3-D Secure check that never went through.

  The timeline Cloudflare publishes for most TLDs:

  - **Day 0**: expiration.
  - **Days 1 to 30**: grace period; the domain resolves normally and can be renewed at any time.
  - **Days 31 to 40**: suspension; visitors get a parked suspension page and you can still renew in the dashboard.
  - **Days 41 to 70**: redemption; nothing resolves, and a restore is possible for a restore fee on top of the renewal.
  - **Days 71 to 75**: pending delete; it cannot be restored or renewed, and afterwards anyone can register it.

  To renew by hand: Manage domains, Manage, Registration, Renew/Extend Domain, up to 10 years. Once the payment clears the status becomes Renewal Pending and returns to Active when the renewal finishes. Cloudflare's "40-day grace period for most top-level domains" is the two stretches above — 1 to 30 resolving normally, 31 to 40 parked — with redemption starting on day 41.

  Three cautions: a domain in redemption or pending delete cannot be transferred to another registrar; Cloudflare renewals are final and not refunded; .uk is the exception, where a renewal up to 90 days after expiry restores the domain with no restore fee.

  ## Step 4: suspended for abuse — how to appeal

  Start with the contract. Clause 4.3 of the Cloudflare Domain Registration Agreement says Cloudflare, the registry and the sponsoring registrar "reserve the right to deny, cancel, suspend, transfer, redirect, modify, or renew the Registrar Services or a Registration, or place any domain name(s) on lock, hold or similar status", including to comply with law, to prevent liability, or "if domain name use is abusive". The agreement defines abusive use as illegal, disruptive, malicious or fraudulent action and names malware, botnets, phishing, piracy, trademark or copyright infringement, fraudulent or deceptive practices and counterfeiting.

  What you receive: an email from Cloudflare Trust & Safety to the abuse contact on the account (or the Super Administrator if none is set) or to the domain holder. Cloudflare asks for a reply within 24 hours with anything relevant to its assessment, and warns that failing to respond "may result in the removal or blocking of reported content, websites, or apps and suspension or termination of Cloudflare services for the associated account".

  The review routes, per Cloudflare's docs:

  - **Blocked Content in the dashboard**: an active block has a Request Review button; the status becomes In Review and the Trust & Safety team reviews the block again.
  - **Abuse reports**: the page listing reports filed against your domain.
  - **Abuse Report Mitigations API**: the same review request, programmatically.
  - If visitors see a "Suspected Phishing" warning page, that is an interstitial block rather than a domain suspension, and Request Review handles it the same way.

  Email and timing: the official docs give the abuse form and the dashboard; the reply address that keeps appearing in community threads is abusereply@cloudflare.com (community, not listed in the docs). Trust & Safety publishes no response time, community reports run from days to weeks, and neither support nor the community forum can see those cases.

  Free subdomains (.dpdns.org, .us.kg and the like) are suspended and reclaimed by their provider under the provider's own terms; the WHOIS registrant is the provider, not you, and the Cloudflare dashboard cannot show that layer. Appeal to the provider: DigitalPlat's README lists a dedicated abuse mailbox, and its public-suffix discussion records names suspended after review.

  ## Step 5: the domain is not at Cloudflare, it only uses Cloudflare DNS

  This is where people waste an afternoon. Cloudflare Registrar registers and manages domains, and it requires Cloudflare's own nameservers; the reverse is the important half: **if the Registrar in WHOIS is not Cloudflare, Cloudflare does not control the registration at all** — it only resolves and proxies.

  - **Registrar is someone else**: the suspension, the redemption and the verification mail all belong to that company. Cloudflare cannot lift it or see the details.
  - **The zone is Active and the DNS records are right, but the site is down**: the problem is the origin or the host. Host suspensions usually say "Account suspended" or "This website has been suspended", with nothing to do with the registration.
  - **Cloudflare refuses to add the domain and says it is banned**: that is a block on Cloudflare's network, not a registration status; the community route is a mail to abusereply@cloudflare.com.

  One line to remember: whoever charges you for the registration controls its status; whoever stores your files controls whether the site opens.

  ## Step 6: do not do this twice

  - **Registrant email**: a separate mailbox you keep reading, not the domain's own address; verify the Cloudflare account email first.
  - **Renewals**: leave auto-renew on and replace a card before it expires; Cloudflare's expiry summary emails are not marketing.
  - **Abuse**: set an abuse contact under Manage Account, Configurations, Abuse report contact email address, and turn on abuse notifications; keep proxies, tunnels and login pages off your main domain.
  - **Free names**: treat them as tests or secondary sites, never as the only entrance; check WHOIS status once a quarter.

  ## FAQ

  - **Who sends "This domain has been suspended"?**: read the keywords on the page and in the email, then check Registrar in WHOIS. ICANN verification wording means the registrar; abuse wording means Trust & Safety or the registrar; a parked page plus a recent expiry means the registrar.
  - **What does clientHold mean?**: a registrar-set hold that keeps the domain out of DNS, so it does not resolve (ICANN's wording); ICANN says it usually appears during legal disputes, non-payment or when the domain is subject to deletion, and only the registrar can remove it.
  - **How long until it works again?**: email verification restores the nameservers automatically once you verify (official); an expiry renewal applies at once, up to one DNS cache lifetime; for abuse there is no published time.
  - **The verification mail never arrives**: resend it, check spam, then confirm the registrant mailbox. Changing the address needs both the old and the new address to approve, and an unapproved request expires in seven days.
  - **Can I transfer the domain away while it is suspended?**: no. clientHold, redemptionPeriod and pendingDelete all block transfers; clear the hold first.
  - **Can I appeal a suspended free subdomain?**: to the provider, under its terms; if Cloudflare only runs the DNS it has no part in it.

  ## Caveats and open questions

  - **Not tested end to end**: the editor has no suspended domain and did not complete a real appeal on 13 December 2026. Page wording comes from community screenshots and Cloudflare's FAQ; button paths follow the official docs.
  - **Wording changes**: "This domain has been suspended" is not unique to Cloudflare, and each registrar and registry phrases its suspension page differently. WHOIS status codes and the notice email are the reliable signals.
  - **The timeline has exceptions**: the day counts above are for most gTLDs; ccTLDs have their own rules (.uk is 90 days).
  - **Trust & Safety timing is experience, not policy**: Cloudflare publishes no response or review deadline.
  - **Free-domain rules move**: suffixes, quotas and reclaim terms follow the provider's current dashboard and terms.

  ## Related on this site

  If the domain came from a giveaway, the provider's own rules are the next thing to read; these entries cover the free names this guide is mostly about, plus the Cloudflare services people put behind them.

  - [DigitalPlat FreeDomain: free .dpdns.org and .qzz.io names](/en/d/digitalplat-freedomain-dpdns/): free second-level domains delegated to Cloudflare, with real WHOIS details and a provider-run abuse process
  - [L53: a free first year of a .ggff.net subdomain](/en/d/l53-ggff-free-domain-2y-2026/): a paid-then-cheap subdomain, where renewal is the thing to watch
  - [NamesLink: a free .xyz for the first year](/en/d/nameslink-free-xyz-domain/): a registrar-issued domain, so the WHOIS contact is yours to verify
  - [pp.ua: free registration and renewal](/en/d/pp-ua-free-domain/): a ccTLD-style free name with its own activation step
  - [ClouDNS free subdomain](/en/d/cloudns-free-zone-subdomain/): free names under a DNS provider, where the zone is yours but the parent name is not

  ## Sources

  - [Registrar FAQ](https://developers.cloudflare.com/registrar/faq/): "ICANN requires the registrar to place a hold on the domain and Cloudflare temporarily replaces your nameservers with parking nameservers", "Once you complete verification, your nameservers are automatically restored", "Day 31 - 40: Suspension Period", "A failed renewal is almost always a payment problem", "Cloudflare currently offers a 40-day grace period for most top-level domains" (read 13 Dec 2026).
  - [Troubleshoot failed domain transfers](https://developers.cloudflare.com/registrar/troubleshooting/): "Per ICANN requirements, if the registrant email is not verified within 15 days, a hold is placed on the domain and nameservers are replaced with a parking server until verification is complete", "Verification is triggered when your registrant contact email differs from your verified Cloudflare account email", the .mx/.nz/.ca third-party sender, and clientHold or serverHold as a restricted status (read 13 Dec 2026).
  - [Renew domains](https://developers.cloudflare.com/registrar/account-options/renew-domains/): auto-renew about 30 days before expiry, three retries, the last attempt the day before, "the status of your domain changes to Renewal Pending", "All renewals are final and Cloudflare will not issue refunds" (read 13 Dec 2026).
  - [Registrant contact updates](https://developers.cloudflare.com/registrar/account-options/domain-contact-updates/): Change of Registrant approval, seven-day auto-cancel, both addresses for an email change, the optional 60-day transfer lock (read 13 Dec 2026).
  - [Get Registration (Registrar API)](https://developers.cloudflare.com/api/registrar/registrations/methods/get/): status values active, registration_pending, transfer_pending, expired, "suspended: The registry suspended the domain", redemption_period, pending_delete (read 13 Dec 2026).
  - [Cloudflare Domain Registration Agreement](https://www.cloudflare.com/domain-registration-agreement/): clause 4.3, "deny, cancel, suspend ... or place any domain name(s) on lock, hold or similar status", and the abuse definition naming malware, botnets, phishing, piracy, trademark or copyright infringement (read 13 Dec 2026).
  - [Cloudflare's approach to abuse](https://www.cloudflare.com/trust-hub/abuse-approach/): registrar services, "Cloudflare takes action to mitigate technical abuse like phishing by domains using our registrar services" (read 13 Dec 2026).
  - [Cloudflare Registrar Abuse Process](https://www.cloudflare.com/products/registrar/abuse/): registrar categories on the abuse form, registrar-abuse@cloudflare.com (read 13 Dec 2026).
  - [Customer abuse report obligations](https://developers.cloudflare.com/fundamentals/reference/report-abuse/abuse-report-obligations/): "Respond to any abuse report notification within 24 hours", and the warning about removal, blocking, "suspension or termination of Cloudflare services for the associated account" (read 13 Dec 2026).
  - [View and submit reports](https://developers.cloudflare.com/fundamentals/reference/report-abuse/submit-report/): "If Cloudflare applied a mitigation to your website because of an abuse report, you may be able to request a review of that mitigation in the dashboard or using the Abuse Report Mitigations API" (read 13 Dec 2026).
  - [Blocked Content](https://developers.cloudflare.com/fundamentals/reference/report-abuse/blocked-content/): active, pending and resolved blocks, "When you select Request Review, the status changes to In Review" (read 13 Dec 2026).
  - [Add abuse contact](https://developers.cloudflare.com/fundamentals/account/account-security/abuse-contact/): Manage Account, Configurations, Abuse report contact email address (read 13 Dec 2026).
  - [Contacting Cloudflare Support](https://developers.cloudflare.com/support/contacting-cloudflare-support/): "Free plan customers can only submit cases for billing, account, and registrar issues", and no contractual SLA on Free (read 13 Dec 2026).
  - [ICANN: EPP Status Codes](https://www.icann.org/resources/pages/epp-status-codes-2014-06-16-en/): clientHold "tells your domain's registry to not activate your domain in the DNS and as a consequence, it will not resolve", "usually enacted during legal disputes, non-payment, or when your domain is subject to deletion", serverHold, redemptionPeriod, pendingDelete, clientTransferProhibited (read 13 Dec 2026).
  - [ICANN: Registration Data Accuracy obligations](https://www.icann.org/resources/pages/registration-data-accuracy-obligations-gdpr-2021-06-14-en): the 15-day verification window, "must verify the information manually or suspend the registration", "place it on clientHold and clientTransferProhibited until the data can be confirmed" (read 13 Dec 2026).
  - [Cloudflare Self-Serve Subscription Agreement](https://www.cloudflare.com/terms/): "We may at our sole discretion terminate your user account or Suspend or terminate your use or access to the Service at any time" (read 13 Dec 2026).
  - [Community: domain suspended due to unconfirmed email](https://community.cloudflare.com/t/domain-suspended-due-to-unconfirmed-email-unable-to-cancel-pending-ownership-chan/833239): the suspension page text "This domain has been suspended pending email verification from the domain holder" (community, 2 Sep 2025).
  - [Community: contact verification suspension](https://www.answeroverflow.com/m/1461915644957036747): the ICANN-mandated suspension text and "Everything on the Cloudflare dashboard is all green" (community, 17 Jan 2026).
  - [IANA registrar IDs](https://www.iana.org/assignments/registrar-ids/registrar-ids.xhtml): Cloudflare, Inc., IANA ID 1910, the name to look for in WHOIS (read 13 Dec 2026).
  - [DigitalPlat FreeDomain README](https://github.com/DigitalPlatDev/FreeDomain/blob/main/README.md): the provider's abuse reporting mailbox and policy for free subdomains (read 13 Dec 2026).

  All pages above are the companies' own except the two community threads and the DigitalPlat repository, which are labelled as such. As of 13 December 2026 this site has no affiliate or referral agreement with Cloudflare, ICANN or DigitalPlat, and no link in this guide earns a commission.
---

打开自己的站，看到一行「This domain has been suspended」，很容易先怀疑 Cloudflare 挂了。绝大多数时候不是：域名在 DNS 里还活着，被按下暂停的是它的**注册状态**——按钮可能是你的注册商按的，也可能是域名注册局，或者你的主机商。

这句话认人比认字重要。下面按问题出现的顺序写：先认出是谁停的，再按类型恢复。每条说法都钉了 Cloudflare 或 ICANN 的原文；两边都没写的，文中直接标「社区」。

## 先说结论：五种暂停，五个不同的人

- **页面写着 ICANN 联系验证**：注册人邮箱没在 15 天内验证，注册商按 ICANN 规定挂起域名。点验证链接就恢复；注册商是 Cloudflare 就在后台重发验证信，不是就找那家。→ 找**注册商**。
- **页面是停放页、域名刚好过期**：过期第 31–40 天进入暂停期，续费就回来；41–70 天是赎回期，要加恢复费；71–75 天删除。→ 找**注册商**续费。
- **邮件或页面提到滥用、钓鱼、版权、服务条款**：注册商或 Cloudflare Trust & Safety 的处置。→ 走**申诉**，见第四步。
- **域名在别家注册，只是把 DNS 托管在 Cloudflare**：Cloudflare 只有解析权，停不了你的注册。→ 看 WHOIS 的 Registrar 一栏，找**那家注册商**。
- **主机后台显示 Account suspended**：那是主机停站，跟域名注册无关。→ 找**主机商**。

> [!NOTE]
> 「This domain has been suspended」是一句通用模板，很多注册商和主机商都在用。决定找谁的两件事只有：WHOIS 里的 Registrar 是谁，和那封通知是谁发的。

## 第一步：两分钟查清是谁停的

- **查 WHOIS**：在 lookup.icann.org 输入域名，看两行——Registrar（谁管注册）和 Domain Status（当前状态码）。只有 Registrar 写着 Cloudflare, Inc.（IANA ID 1910），才是 Cloudflare 注册的域名。
- **读懂状态码**（ICANN 官方解释）：**clientHold**「告诉域名注册局不要在 DNS 里激活你的域名，结果是它不解析」，ICANN 说它不常见，通常出现在法律纠纷、欠费、或域名即将被删除时；**serverHold** 是注册局设的，同样不解析，要改还是得通过你的注册商；**redemptionPeriod** 是过期后过了宽限期、30 天赎回期内；**pendingDelete** 已排进删除队列，恢复不了。
- **别把锁当成暂停**：**clientTransferProhibited** 只是转移锁，域名照常解析，看到它不用慌。
- **看 Cloudflare 后台**：Manage domains → 选域名 → Manage，能看到到期日与续费状态。Registrar API 的 registration status 只有七种：active、registration_pending、transfer_pending、expired、suspended（官方注释「The registry suspended the domain」）、redemption_period、pending_delete。
- **别只信控制台全绿**：社区里有过案例，域名被暂停期间 Cloudflare 后台一切正常，只有访客看到停用页（社区，2026-01）；官方 FAQ 里「注册商把 NS 换成了停放服务器」正是这类后台看不出的原因。

## 第二步：注册人邮箱没验证（最常见的一种）

ICANN 的规则是硬的：注册、转入、或改注册人信息之后 15 天内，注册商必须验证注册人邮箱；「如果注册商没有收到注册人的肯定回复，它必须人工核实，或者暂停注册直到能核实」。另一条更狠：注册人故意提供不准确信息、或 15 天内不更新、不回应对准确性的问询时，「注册商必须终止或暂停域名注册，或把它置于 clientHold 与 clientTransferProhibited，直到数据被确认」。

Cloudflare 官方 FAQ 写得更直接：注册人邮箱未验证或验证链接过期时，ICANN 要求注册商挂起域名，Cloudflare 会「临时把你的 NS 换成停放服务器」，站点因此打不开；验证一完成，NS 自动恢复。

三步修：

- 在 Cloudflare 后台的邮箱验证设置里重发验证信。
- 检查垃圾邮件与推广文件夹，验证信常被丢进去。
- 到 Manage domains → 你的域名 → Contacts，确认注册人邮箱是一个你真的能收信的地址。

两个容易踩的点：

- **只有「注册人邮箱与你已验证的 Cloudflare 账号邮箱不同」才会触发验证**（官方故障排查页）。所以注册人邮箱填错、或填了一个还没建好的邮箱，就会一直收不到信。
- **改注册人邮箱不等于立刻生效**：改名字、姓、组织、邮箱都算 Change of Registrant，Cloudflare 会发批准链接，7 天不批自动取消；改邮箱时新旧两个地址都要批准；批准后默认加 60 天转移锁，不想锁就在点接受前勾上「Do not apply 60 day transfer lock」。

还有一个坑值得记牢：**别拿域名自己的邮箱当注册人邮箱**。域名一停，验证信就寄进一个打不开的邮箱，只能人工救（社区案例）。注册人邮箱用一个长期在用的独立邮箱。

特殊后缀：.mx、.nz、.ca 的验证信由第三方发，发件人是 noreply@emailverification.info；没按时验证时，注册局可能把 NS 临时换成 ns1.emailverification.info 之类，同样等验证完成才恢复（官方故障排查页）。

## 第三步：域名过期了，还剩多少时间

Cloudflare 会在到期前约 30 天第一次自动续费，失败后再试三次，最后一次在到期前一天。官方说得很白：续费失败几乎都是付款问题——卡过期、余额不足、3-D Secure 没过。

时间线（Cloudflare 官方，适用于多数 TLD）：

- **第 0 天**：到期。
- **第 1–30 天**：宽限期，域名照常解析，随时可续费。
- **第 31–40 天**：暂停期，访客看到停放页；仍可在后台续费。
- **第 41–70 天**：赎回期，不再解析；可以恢复，可能要付恢复费加续费。
- **第 71–75 天**：pending delete，不能恢复也不能续费；之后释放给任何人注册。

手动续：Manage domains → Manage → Registration → Renew/Extend Domain，最多 10 年；付款通过后状态先变 Renewal Pending，完成再变 Active。Cloudflare 说的「多数 TLD 40 天宽限期」，就是上面 1–30 正常解析加 31–40 停放这两段，第 41 天才进赎回期。

三个提醒：赎回期和待删除期都不能转出到别家；Cloudflare 的续费一律不退款；.uk 是例外——90 天内可以直接续费恢复，不收恢复费。

## 第四步：被举报滥用了，怎么申诉

先看依据。Cloudflare 的域名注册协议 4.3 条写明：Cloudflare、注册局与注册商「reserve the right to deny, cancel, suspend, transfer, redirect, modify, or renew the Registrar Services or a Registration, or place any domain name(s) on lock, hold or similar status」，理由包括配合法律、防止责任，以及「if domain name use is abusive」——协议把滥用定义为非法、破坏性、恶意或欺诈行为，并点名 malware、botnet、phishing、盗版、商标或版权侵权、欺诈与仿冒。

你会收到什么：Cloudflare Trust & Safety 发到账号 abuse 联系人（没设就发给超级管理员）或域名持有人的邮件。官方要求 24 小时内回复，附上你认为相关的材料；「不及时回复或不处理举报中的问题，可能导致被举报的内容、网站或 app 被移除或封锁，以及与该账号相关的 Cloudflare 服务被暂停或终止」。

申诉路线（按官方文档）：

- **后台 Blocked Content**：active 状态的封锁点 Request Review，状态变成 In Review，交回 Trust & Safety 复审；pending 状态点它是取消已排期的封锁。
- **Abuse reports 页**：看针对你域名提交的报告。
- **Abuse Report Mitigations API**：同样能提交复审请求。
- 访客看到的是「Suspected Phishing」警告页，那是拦截页、不是域名暂停，也走同一套 Request Review。

邮件与时限：官方文档只给了 abuse 表单和 dashboard；社区里反复出现的回信地址是 abusereply@cloudflare.com（社区，官方文档未列）。Trust & Safety 不公布答复时限，社区经验是按天到周计，普通客服与社区论坛都看不到这类工单。免费套餐想开注册商工单是可以的——官方写明 Free 计划只能为账单、账号与注册商问题提交工单。

免费二级域名（.dpdns.org、.us.kg 这类）：暂停和回收由服务商按自己的条款做，WHOIS 上的注册人是服务商而不是你，Cloudflare 后台也看不到这一层。要申诉直接找服务商——DigitalPlat 的 README 就单列了 abuse 举报邮箱，公开后缀列表的讨论串里也能看到「review 后已暂停该域名」这种处理。

## 第五步：域名不在 Cloudflare，只是用它的 DNS

这是最容易白忙一场的一类。Cloudflare Registrar 只注册并管理域名，而且要求域名用 Cloudflare 自己的 NS；反过来说，**只要 WHOIS 的 Registrar 不是 Cloudflare，域名的注册状态就不归 Cloudflare 管**，它只有解析与代理权。

- **Registrar 是别家**：暂停、赎回、验证信，全在那家；Cloudflare 改不了，也查不到细节。
- **Cloudflare 后台 zone 是 Active、DNS 记录也对，但站点打不开**：问题在源站或主机。主机停站常见的字样是「Account suspended」或「This website has been suspended」，跟域名注册无关。
- **Cloudflare 拒绝添加你的域名、提示 banned**：这是「域名被 Cloudflare 网络封禁」，跟注册状态无关，社区案例里走 abusereply 申诉。

一句话记：谁收你的注册费，谁管注册状态；谁放你的文件，谁管站点能不能打开。

## 第六步：别再来第二次

- **注册人邮箱**：用长期在用的独立邮箱，别用域名自己的邮箱；Cloudflare 账号邮箱先验证。
- **续费**：自动续费保持开启，快过期的卡提前换；Cloudflare 的到期汇总邮件不是广告，值得看。
- **滥用**：在 Manage Account → Configurations 设 Abuse report contact email address，并打开 abuse 通知；代理、隧道、钓鱼页别放在主域名下。
- **免费域名**：只当测试或副站，不当唯一入口；每季度查一次 WHOIS 状态。

## 常见问题

- **This domain has been suspended 是谁发的？**：先看页面和邮件里的关键词，再查 WHOIS 的 Registrar。写着 ICANN 验证就是注册商；提到滥用就是 Trust & Safety 或注册商；显示停放页且域名刚过期就是注册商。
- **clientHold 是什么意思？**：注册商设的停用状态，域名不会在 DNS 里激活、不解析（ICANN 原文）；ICANN 说常见于法律纠纷、欠费或域名即将删除；去掉它只能找注册商。
- **要多久才能恢复？**：邮箱验证，点完链接 NS 自动恢复（官方）；过期续费立刻生效，最多等一轮 DNS 缓存；滥用没有官方时限，社区经验按天到周。
- **一直没收到验证邮件怎么办？**：先重发并翻垃圾箱，再确认注册人邮箱能收信；改邮箱要走新旧双批准，7 天不批会作废。
- **暂停期间能把域名转走吗？**：不能。clientHold、redemptionPeriod、pendingDelete 都挡转移，先按上面的方法解除。
- **免费域名被暂停能申诉吗？**：找服务商，按它的条款；Cloudflare 只做 DNS 的话完全管不到。

## 提醒与待核实

- **没有实测**：编辑手上没有处于 suspended 状态的域名，2026-12-13 也没有走完一次真实申诉；页面文案来自社区转贴与官方 FAQ，按钮路径按官方文档写。
- **文案会变**：「This domain has been suspended」不是 Cloudflare 独有的句子，各注册商与注册局的停用页措辞不同；判断以 WHOIS 状态码与通知邮件为准。
- **时间线有例外**：上面的天数适用于多数 gTLD；ccTLD 另有规则（.uk 是 90 天）。
- **时限只能当经验**：Trust & Safety 的答复与复审时限官方不公布。
- **免费域名规则随时会改**：后缀、额度、回收条款以服务商当下的面板与条款为准。

## 站内相关

如果这个域名本身是撸来的免费域名，下一个该读的是服务商自己的条款；下面几条是本篇最常打交道的免费域名与 Cloudflare 免费额度。

- [DigitalPlat FreeDomain：免费 .dpdns.org / .qzz.io 二级域名](/d/digitalplat-freedomain-dpdns/)：免费二级域名委派给 Cloudflare，要填真实 WHOIS，滥用由服务商处理
- [L53：.ggff.net 二级域名首年免费](/d/l53-ggff-free-domain-2y-2026/)：首年免费、之后按年低价，重点是别忘了续费
- [NamesLink 免费 .xyz 首年 $0](/d/nameslink-free-xyz-domain/)：注册商真正签发的域名，WHOIS 联系人是你要去验证的
- [pp.ua 免费域名](/d/pp-ua-free-domain/)：注册与续期都免费，另有短信或 Telegram 激活步骤
- [ClouDNS 免费二级域名](/d/cloudns-free-zone-subdomain/)：zone 是你的，父域名不是你的

## 来源与参考

- [Registrar FAQ](https://developers.cloudflare.com/registrar/faq/)：「ICANN requires the registrar to place a hold on the domain and Cloudflare temporarily replaces your nameservers with parking nameservers」「Once you complete verification, your nameservers are automatically restored」「Day 31 - 40: Suspension Period」「A failed renewal is almost always a payment problem」（2026-12-13 读取）。
- [Troubleshoot failed domain transfers](https://developers.cloudflare.com/registrar/troubleshooting/)：「Per ICANN requirements, if the registrant email is not verified within 15 days, a hold is placed on the domain and nameservers are replaced with a parking server until verification is complete」「Verification is triggered when your registrant contact email differs from your verified Cloudflare account email」，以及 .mx/.nz/.ca 的第三方发件人与 clientHold / serverHold 的说明（2026-12-13 读取）。
- [Renew domains](https://developers.cloudflare.com/registrar/account-options/renew-domains/)：提前约 30 天自动续费、再试三次、最后一天前一次，「the status of your domain changes to Renewal Pending」「All renewals are final and Cloudflare will not issue refunds」（2026-12-13 读取）。
- [Registrant contact updates](https://developers.cloudflare.com/registrar/account-options/domain-contact-updates/)：Change of Registrant 批准、7 天自动取消、改邮箱要新旧两址批准、可勾选不加 60 天转移锁（2026-12-13 读取）。
- [Get Registration（Registrar API）](https://developers.cloudflare.com/api/registrar/registrations/methods/get/)：active、registration_pending、transfer_pending、expired、「suspended: The registry suspended the domain」、redemption_period、pending_delete（2026-12-13 读取）。
- [Cloudflare Domain Registration Agreement](https://www.cloudflare.com/domain-registration-agreement/)：4.3 条原文，以及把 malware、botnet、phishing、盗版、商标或版权侵权列为滥用的定义（2026-12-13 读取）。
- [Cloudflare's approach to abuse](https://www.cloudflare.com/trust-hub/abuse-approach/)：注册商服务一节，「Cloudflare takes action to mitigate technical abuse like phishing by domains using our registrar services」（2026-12-13 读取）。
- [Cloudflare Registrar Abuse Process](https://www.cloudflare.com/products/registrar/abuse/)：abuse 表单的 Registrar 类别与 registrar-abuse@cloudflare.com（2026-12-13 读取）。
- [Customer abuse report obligations](https://developers.cloudflare.com/fundamentals/reference/report-abuse/abuse-report-obligations/)：「Respond to any abuse report notification within 24 hours」，以及可能被移除、封锁、「suspension or termination of Cloudflare services for the associated account」（2026-12-13 读取）。
- [View and submit reports](https://developers.cloudflare.com/fundamentals/reference/report-abuse/submit-report/)：「If Cloudflare applied a mitigation to your website because of an abuse report, you may be able to request a review of that mitigation in the dashboard or using the Abuse Report Mitigations API」（2026-12-13 读取）。
- [Blocked Content](https://developers.cloudflare.com/fundamentals/reference/report-abuse/blocked-content/)：active / pending / resolved 三种封锁，「When you select Request Review, the status changes to In Review」（2026-12-13 读取）。
- [Add abuse contact](https://developers.cloudflare.com/fundamentals/account/account-security/abuse-contact/)：Manage Account → Configurations → Abuse report contact email address（2026-12-13 读取）。
- [Contacting Cloudflare Support](https://developers.cloudflare.com/support/contacting-cloudflare-support/)：「Free plan customers can only submit cases for billing, account, and registrar issues」，Free 计划没有合同 SLA（2026-12-13 读取）。
- [ICANN：EPP Status Codes](https://www.icann.org/resources/pages/epp-status-codes-2014-06-16-en/)：clientHold「tells your domain's registry to not activate your domain in the DNS and as a consequence, it will not resolve」，「usually enacted during legal disputes, non-payment, or when your domain is subject to deletion」，以及 serverHold、redemptionPeriod、pendingDelete、clientTransferProhibited（2026-12-13 读取）。
- [ICANN：Registration Data Accuracy](https://www.icann.org/resources/pages/registration-data-accuracy-obligations-gdpr-2021-06-14-en)：15 天验证窗口，「must verify the information manually or suspend the registration」「place it on clientHold and clientTransferProhibited until the data can be confirmed」（2026-12-13 读取）。
- [Cloudflare Self-Serve Subscription Agreement](https://www.cloudflare.com/terms/)：「We may at our sole discretion terminate your user account or Suspend or terminate your use or access to the Service at any time」（2026-12-13 读取）。
- [社区：域名因未验证邮箱被暂停](https://community.cloudflare.com/t/domain-suspended-due-to-unconfirmed-email-unable-to-cancel-pending-ownership-chan/833239)：停用页文案「This domain has been suspended pending email verification from the domain holder」（社区，2025-09-02）。
- [社区：联系验证导致的暂停](https://www.answeroverflow.com/m/1461915644957036747)：ICANN 验证版的停用页文案，以及「Everything on the Cloudflare dashboard is all green」（社区，2026-01-17）。
- [IANA registrar IDs](https://www.iana.org/assignments/registrar-ids/registrar-ids.xhtml)：Cloudflare, Inc.，IANA ID 1910，WHOIS 里该找的名字（2026-12-13 读取）。
- [DigitalPlat FreeDomain README](https://github.com/DigitalPlatDev/FreeDomain/blob/main/README.md)：免费二级域名的 abuse 举报邮箱与政策（2026-12-13 读取）。

除两条社区帖与 DigitalPlat 仓库（已逐条标注）外，以上都是各公司自己的页面。截至 2026-12-13，本站与 Cloudflare、ICANN、DigitalPlat 均无联盟或推荐关系，本文没有任何链接带来佣金。
