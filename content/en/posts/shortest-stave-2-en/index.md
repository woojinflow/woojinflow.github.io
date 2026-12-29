---
title: "Five things coming to physical security in the next three years"
description: "What happens in cybersecurity repeats in physical security a few years later. Five predictions from that rule, and three numbers to check next quarter"
summary: "What happens in cybersecurity repeats in physical security a few years later. Five predictions from that rule, and three numbers to check next quarter"
date: 2026-12-29T15:25:00+09:00
categories: [Security]
tags: [physical-security, cybersecurity, supply-chain-security, ai-glasses, access-control]
featureimage: "feature.png"
translationKey: "shortest-stave-2"
url: "/posts/shortest-stave-2-en/"
---

[한국어로 읽기: 다음 3년, 물리보안에 올 다섯 가지](/posts/shortest-stave-2/)

What happens in cybersecurity repeats in physical security a few years later. This is the rule I use to look ahead in physical security.

Three years ago, I used it to make eight predictions. Graded today, seven have come true. The scorecard is in the previous post, ["Where is your shortest stave today?"](/posts/shortest-stave-1-en/) In this post, I use the same rule to make my personal predictions for the next three years. It comes from a talk I gave on December 15, 2026, at a CIO and CISO seminar hosted by ETNews, a Korean IT daily.

## Cyber goes first, physical follows

In 2003, the SQL Slammer worm spread by itself and swept through unpatched servers. Thirteen years later, in 2016, Mirai also spread by itself, this time through cameras and DVRs. It went after devices still using their factory default passwords. At its peak, it had infected more than 600,000 devices.

![Automated worms swept through servers in 2003, and Mirai swept through cameras and DVRs the same way in 2016](/assets/img/posts/shortest-stave-2-en/2003-2016.png)

So I took what AI has already changed in cybersecurity and applied it to physical security.

| What happened in cybersecurity | What comes to physical security | When |
|---|---|---|
| Attack tools became cheap and small | ① AI wearables become a new channel for data leaks | 1-2 years |
| Unpatched devices became the #1 target | ② Physical security devices come under supply chain security review | 1-2 years |
| Attacks come in through suppliers | ③ Suppliers' physical security becomes a standard item in supply chain security | 2-3 years |
| AI fabricates identities | ④ Physical and digital identity become one | 2-3 years |
| Accountability moved up to executives | ⑤ Physical security has to be proven with evidence | 1-3 years |

All five predictions and their timelines are my own. They are not predictions or official positions of the company I work for.

## ① AI wearables become a new channel for data leaks (1-2 years)

This one has already started. In May and June 2026, five cases of cheating with AI glasses were caught at national certification exams in Korea.

Companies have moved too. In November 2026, the chipmaker SK hynix banned bringing AI glasses into its sites or wearing them there. Two Korean aerospace and defense companies did something similar. Korea Aerospace Industries (KAI) banned IoT devices with cameras, and Hanwha Aerospace restricts AI glasses at its main sites.

There is no clear technical answer to this yet. AI glasses are hard to tell from ordinary glasses, and metal detectors and X-ray machines do not reliably catch them. Until an answer arrives, policy is the line of defense.

![AI wearables: five cases of cheating at national exams in Korea in May and June 2026, then bans and restrictions at corporate sites in November](/assets/img/posts/shortest-stave-2-en/wearable.png)

## ② Physical security devices come under supply chain security review (1-2 years)

In the Verizon 2026 DBIR, the number one way in was an exploited vulnerability, at 31%. Cameras and access controllers are no exception. In 2025, a ransomware group that had been blocked by EDR moved to an office webcam that had none, and encrypted the network from there.

Until now, buyers compared physical security devices on image quality and unit price. Next, they will ask how fast the manufacturer responds to a vulnerability.

![The criteria for buying physical security devices move from image quality and unit price to speed of vulnerability response](/assets/img/posts/shortest-stave-2-en/device-review.png)

## ③ Suppliers' physical security becomes a standard item in supply chain security (2-3 years)

In the same report, third parties such as suppliers were involved in 48% of breaches. In manufacturing, it was 61%.

The auto industry is a step ahead. TISAX, its information security assessment, has a separate section on prototype protection. Assessors visit supplier sites and check the physical security of the places that handle prototype parts and vehicles.

I expect other industries to follow. The shortest stave decides how much water a barrel holds, and your supplier's shortest stave is your shortest stave.

![48% of breaches involve a third party, 61% in manufacturing](/assets/img/posts/shortest-stave-2-en/suppliers.png)

## ④ Physical and digital identity become one (2-3 years)

Gaps open when people join and when they leave.

**When someone joins:** In 2024, the security training company KnowBe4 held four video interviews and still hired an impostor. The applicant used a stolen identity and a photo altered with AI. There are also reports of candidates changing their faces in interviews with real-time deepfakes.

**When someone leaves:** The IT account closes quickly, but the access badge can stay active for days.

That is why door records and account records will have to prove together who is really where.

![Identity: AI-generated faces when someone joins, access badges that stay active for days when someone leaves](/assets/img/posts/shortest-stave-2-en/identity.png)

## ⑤ Physical security has to be proven with evidence (1-3 years)

Final accountability for security is moving up to executives. That changes the question from "Did you install it?" to "Can you prove it with records?"

Access logs and permission reviews become that evidence. How many cameras you have will matter less than showing who came in, when, and who reviewed their access.

![The question moves from &quot;Did you install it?&quot; to &quot;Can you prove it with records?&quot;](/assets/img/posts/shortest-stave-2-en/evidence.png)

## Three numbers to check next quarter

Predictions are for preparing, not for being right. So here are three numbers to check next quarter.

1. **Up-to-date firmware rate:** the share of your physical security devices running the latest firmware
2. **Supplier site coverage:** the share of supplier sites that meet headquarters' standards
3. **Time to revoke access:** how long it takes to revoke physical access after someone leaves

An organization's security level is set by its shortest stave, not its tallest. Attackers armed with AI are looking for that stave. Whoever finds it first and raises it wins.

Thank you for reading. In three years, I will grade these five as well.

## Sources

- [Verizon, 2026 DBIR Executive Summary](https://www.verizon.com/business/resources/executivebriefs/2026-dbir-executive-summary.pdf)
- [Cloudflare, Inside the infamous Mirai IoT Botnet](https://blog.cloudflare.com/inside-mirai-the-infamous-iot-botnet-a-retrospective-analysis)
- [Krebs on Security, Hacked Cameras, DVRs Powered Today’s Massive Internet Outage](https://krebsonsecurity.com/2016/10/hacked-cameras-dvrs-powered-todays-massive-internet-outage/comment-page-2/)
- [The Korea Economic Daily, on cheating with AI glasses, Oct 21, 2026 (in Korean)](https://www.hankyung.com/article/2026102167371)
- [The Korea Economic Daily, on SK and KAI restricting AI glasses, Nov 17, 2026 (in Korean)](https://www.hankyung.com/article/202611172288i)
- [The Korea Economic Daily, on defense companies and AI glasses, Nov 17, 2026 (in Korean)](https://www.hankyung.com/article/202611171893i)
- [S-RM, Camera off: Akira deploys ransomware via webcam, Mar 5, 2025](https://www.s-rminform.com/latest-thinking/camera-off-akira-deploys-ransomware-via-webcam)
- [LRQA, TISAX](https://www.lrqa.com/en/tisax/)
- [KnowBe4, How a North Korean Fake IT Worker Tried to Infiltrate Us](https://blog.knowbe4.com/how-a-north-korean-fake-it-worker-tried-to-infiltrate-us?hsLang=en-us)
- [Palo Alto Networks Unit 42, North Korean Synthetic Identity Creation](https://unit42.paloaltonetworks.com/north-korean-synthetic-identity-creation/)
