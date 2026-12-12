---
title: '[美区/欧区]Nodaroo免费VPS/容器：2C4G50G KVM或2C6G容器（IPv6免费，Discord登录）'
url: nodaroo-free-container-host
category: cloud
link: https://free.nodaroo.com/
domain: nodaroo.com
brand: Nodaroo
value: 2C4G50G VPS 或 2C6G 容器（$0）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 2026-12-02重开免费机：洛杉矶AMD 9950X的2C4G50G KVM（带root、只给IPv6）或2C6G50G容器，Discord登录免绑卡；IPv4需2,500积分，容器与VPS共用一个免费名额，数量有限先到先得
regions: '[美/欧区] 免费机在洛杉矶、芝加哥与阿姆斯特丹节点，面板自动分配；德国节点已不再提供'
kyc_level: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: '2026-12-02'
end: ''
conditions: Discord登录、免绑卡免KYC；每个账号一台免费机，容器与VPS共用一个名额；IPv6免费、IPv4需2,500积分；节点自动分配，手动选点花150积分；免费机数量有限，先到先得。
steps:
- 打开free.nodaroo.com，用Discord授权登录（会加入其Discord，免绑卡）
- 在面板选「VPS托管」开KVM（2C/4G/50G，IPv6），或选容器（2C/6G/50G）；两者共用一个免费名额
- 开机后用IPv6连接；需要IPv4或更高配置要用积分/充值兑换
- 只放测试、Bot与定时任务，重要数据另存备份，别当唯一生产环境
risk: 2026-11-26曾因免费机被拿去挖矿而暂停开通，12-02才重开，随时可能再次停；平台域名2026-11-09才注册、上线不足一个月，跑路与清退风险高；只有IPv6，没有公网IPv4（2,500积分才换）；免费机数量少，社区反映IPv6名额很快抢完；容器无root、只有高位端口，跑不了Docker-in-Docker；社区反馈上游不支持大陆IP，直连可能不通；免费机保留期官方未承诺「永久」，以商家后续公告为准。
source_url: https://www.nodeloc.com/t/120253
source: 我们2026-12-03浏览器复核：free.nodaroo.com登录页正常、状态「All Services Operational」，nodaroo.com首页明写免费容器6GB/200% CPU/50GB/1名额＋1附加端口、免费VPS 4GB/2 vCore/50GB，IPv6免费、充值$5解锁加配、手动选点150积分，节点洛杉矶/芝加哥/阿姆斯特丹；NodeLoc t/120253（2026-12-01预告12-02 20:00放机：洛杉矶9950X、两个同配节点、VPS与Docker容器）、t/120455（2026-12-02 16:15 UTC反馈可注册）与NodeSeek post-1101792、linux.do t/3290055（2026-12-02：免费VPS 2C4G50G、IPv6免费、IPv4 2500积分、旧容器占名额需删除、KVM可root）
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[US/EU] Nodaroo free VPS or container: 2 vCPU / 4 GB / 50 GB KVM or 2 vCPU / 6 GB container (IPv6 only, Discord login)'
value_en: 2 vCPU / 4 GB / 50 GB VPS or 2 vCPU / 6 GB container ($0)
highlight_en: 'Free machines reopened on 2 December 2026: a 2 vCPU / 4 GB / 50 GB KVM with root and IPv6 only on AMD Ryzen 9 9950X in Los Angeles, or a 2 vCPU / 6 GB / 50 GB container, both with Discord login and no card; IPv4 costs 2,500 points, the container and VPS share one free slot, and stock is limited and first come first served'
regions_en: '[US/EU] Free machines sit in Los Angeles, Chicago and Amsterdam and are placed automatically; the German node is gone'
conditions_en: Discord login with no card or KYC; one free machine per account, with the container and VPS sharing one slot; IPv6 is free and IPv4 costs 2,500 points; placement is automatic and choosing a location costs 150 points; free stock is limited and first come first served.
risk_en: Free creation was suspended on 26 November 2026 after people mined on the free tier and only reopened on 2 December, so it can stop again at any time; the domain was registered on 9 November 2026 and the host is under a month old, so shutdown and data-loss risk is high; there is IPv6 only, with public IPv4 costing 2,500 points; free stock is small and community posts say the IPv6 slots ran out within hours; containers have no root and only high-numbered ports, so no Docker-in-Docker; community posts say the upstream does not support mainland China IPs, so direct connections may fail; the operator has not promised any retention period, so treat later announcements as the source of truth.
body_en: 'Nodaroo reopened free machines on the evening of 2 December 2026: sign in to free.nodaroo.com with Discord for one machine, with no card and no KYC. The free VPS is an AMD Ryzen 9 9950X box with 2 vCPUs, 4 GB of RAM and 50 GB of disk, a KVM guest with root and IPv6 only (IPv4 costs 2,500 points), in Los Angeles (LA82, LA85, LA98), Chicago and Amsterdam, placed automatically unless you pay 150 points to pick a location. The free container is 200% shared CPU (2 vCores), 6 GB of RAM, 50 GB of disk, one slot and one extra port, with ports assigned by the panel. The container and the VPS share a single free slot, so you must delete the container before creating a VPS, and a top-up of at least $5 is needed to raise VPS specs.'
steps_en:
- Open free.nodaroo.com and authorise Sign in with Discord (no card, and it joins their Discord)
- In the dashboard choose VPS hosting for a 2 vCPU / 4 GB / 50 GB KVM with IPv6, or a container with 2 vCPU / 6 GB / 50 GB; both use the same free slot
- Connect over IPv6 once it boots; IPv4 or bigger specs need points or a top-up
- Keep it to tests, bots and cron jobs, back up anything important elsewhere and never make it the only production environment
source_en: 'Our browser check on 3 December 2026: free.nodaroo.com loads normally with the status All Services Operational; nodaroo.com states the free container at 6 GB / 200% CPU / 50 GB / one slot plus one extra port and the free VPS at 4 GB / 2 vCores / 50 GB, with free IPv6, VPS upgrades unlocked by a $5 top-up, manual location choice at 150 points and nodes in Los Angeles, Chicago and Amsterdam; NodeLoc t/120253 (1 December 2026, announcing a 2 December 20:00 drop of Los Angeles Ryzen 9 9950X machines, two identical nodes, VPS and Docker containers), t/120455 (2 December 2026 16:15 UTC, signups working) plus NodeSeek post-1101792 and linux.do t/3290055 (2 December 2026: free VPS 2 vCPU / 4 GB / 50 GB, free IPv6, IPv4 at 2,500 points, old containers taking the free slot must be deleted, KVM with root)'
---
Nodaroo在2026-12-02晚重开免费机：free.nodaroo.com用Discord登录即可开一台，免绑卡免KYC。免费VPS为AMD Ryzen 9 9950X、2 vCPU/4GB/50GB，KVM带root、只给IPv6（IPv4要2,500积分），节点在洛杉矶（LA82/85/98）、芝加哥与阿姆斯特丹，位置自动分配，手动选点150积分；免费容器则是200%共享CPU（2 vCore）/6GB/50GB/1个名额＋1个附加端口，端口由面板分配。容器与VPS共用一个免费名额，要换VPS得先删掉旧容器；充值满$5才解锁VPS加配。
