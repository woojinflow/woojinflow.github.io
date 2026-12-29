---
title: "Where is your shortest stave today?"
description: "What AI has changed about attacks and what it has not, the three shortest staves of 2026, and eight physical security predictions graded three years later"
summary: "What AI has changed about attacks and what it has not, the three shortest staves of 2026, and eight physical security predictions graded three years later"
date: 2026-12-29T15:20:00+09:00
categories: [Security]
tags: [physical-security, cybersecurity, patching, ransomware, zero-trust]
featureimage: "feature.png"
translationKey: "shortest-stave-1"
url: "/posts/shortest-stave-1-en/"
---

[한국어로 읽기: 지금, 가장 짧은 판자는 어디인가](/posts/shortest-stave-1/)

However much you invest in security, the water leaks out at the shortest stave.

On December 15, 2026, I gave a talk called "Where is the shortest stave in the age of AI?" at a breakfast seminar for CIOs and CISOs in Korea. The host was ETNews, a Korean IT daily. This is the talk in two posts, for everyone who could not be there.

This first post is about today. It covers what AI has changed about attacks and what it has not, and the three shortest staves of 2026. Then I grade eight predictions about physical security that I made three years ago.

## Two things about security that do not change

### ① Asymmetric warfare

Defenders must protect everything, 100% of the time. Attackers win by breaking in at one spot.

The gap is easiest to see in money. On the dark web, "initial access" to a company network that someone has already broken into is sold like a product. In Rapid7's 2025 report, the average price was a little over $2,700, and about four in ten listings were priced between $500 and $1,000. The average cost of one data breach, as counted by IBM in 2025, was $4.44 million. Access worth a few thousand dollars can become a loss worth millions.

Physical security works the same way. A building can have hundreds of doors, and one person tailgating behind an employee is enough.

![Asymmetric warfare: initial access to a company network costs $2,700 on average, one data breach costs $4.44 million](/assets/img/posts/shortest-stave-1-en/asymmetric.png)

### ② Shadow boxing

Attackers have their eyes open and see us first. We punch the air with our eyes closed.

Patching shows this best. Mandiant measures the time from a patch's release to real exploitation. It fell from an average of 63 days in 2018-2019 to 5 days in 2023. Defenders went the other way. In the Verizon 2026 DBIR, the median time to fully fix critical vulnerabilities was 43 days, up from 32 a year earlier.

The two studies cover different years and use different methods, so the numbers cannot be compared directly. The direction is still clear. The attack arrives before the fix. A CCTV system that only records has the same problem: people look at it after the incident.

![Shadow boxing: 5 days on average from patch release to exploitation, a median of 43 days to fix critical vulnerabilities](/assets/img/posts/shortest-stave-1-en/shadow-boxing.png)

## AI did not make attacks new. It made them cheap.

On January 25, 2003, the SQL Slammer worm infected at least 75,000 machines. More than 90% of vulnerable servers were hit within 10 minutes. Koreans still remember that day as the "1.25 Internet Crisis". The patch had been out for six months.

In October 2026, Korean police arrested the leader of a ring that had hacked about 90 Korean companies. He had studied something unrelated to computers and taught himself to hack from blogs and YouTube, though he had worked as a penetration tester at a security firm.

The number to look at is the speed. According to The Korea Economic Daily, the ring hacked 30 companies in about a year. After it started using an AI tool that attacks on its own, it hacked 60 more in 44 days.

In more than 20 years, the target has hardly changed. In 2026, the number one way in is still an exploited vulnerability, a place nobody patched. What changed is the barrier to entry.

![The SQL Slammer worm in 2003 and AI hacking in 2026: the same target for 20 years, whatever is unpatched](/assets/img/posts/shortest-stave-1-en/2003-2026.png)

## The three shortest staves of 2026

When the barrier drops, attacks go where the defense is weakest. A barrel holds only as much water as its shortest stave allows. Raising the other staves does not help. A firewall worth millions of dollars falls in front of one unpatched server.

By the numbers in the Verizon 2026 DBIR, there are three short staves today.

| The shortest stave | In the 2026 DBIR | In physical security |
|---|---|---|
| Unpatched devices | #1 way in, 31% (20% a year earlier) | Cameras and access controllers go unusually long between patches |
| Third parties | Involved in 48% of breaches, up 60% in a year | Doors at supplier sites are outside headquarters' standards |
| People | A human element in 62% of breaches | The last step of social engineering is walking into the building |

Physical security touches all three.

## Eight predictions, graded three years later

"Attackers do not separate cyber from physical. So why do we split the defense in two?"

Three years ago, I started from this question and shared eight predictions about physical security with the Korean market. Graded today, seven came true and one is still in progress.

| Prediction | Result | What it looks like now |
|---|---|---|
| ① CISOs take on physical security | True | Over 70% of responding Korean CISOs already run it too |
| ② CCTV becomes a business sensor | True | 87% of Korean respondents use camera data beyond security, or plan to |
| ③ From after-the-fact to proactive | In progress | 47% resolve incidents within four hours |
| ④ Agentic AI enters operations | True | 55% of those using or testing AI have AI-verified alarms |
| ⑤ Beyond alerts to first response | True | Live tracking across cameras, with door events on one timeline |
| ⑥ Security starts to move | True | A fixed camera detects, and a drone flies over to check |
| ⑦ Zero trust reaches physical security | True | Past the gate, systems keep asking "should this person be here now?" |
| ⑧ Physical security becomes the shortest stave | True | Attacks on cameras rose about 15x in a year |

I did the grading myself. The figure for ① comes from an on-site survey at the 2026 CISO Summit. The figures for ② to ④ come from a 2026 survey by Verkada, where I work, and the research firm Dynata, which included 210 organizations in Korea.

Three of these deserve a closer look.

### Korea moved faster than I expected

I expected Korea to lag on ①. IT trends usually reach Korea two or three years late, and the move to the cloud has been slow. The opposite happened.

Cameras and doors are already endpoints on the network. Seen that way, access control is the IAM of physical space, video is its log, and door records are its audit log.

Who accessed the video? Where is the data stored? Who patches the firmware? These are questions for IT security, not for the facilities team. CISOs did not take on physical security because an org chart changed. Technology made it inevitable.

![Over 70% of responding Korean CISOs already run physical security too](/assets/img/posts/shortest-stave-1-en/ciso.png)

### The one still in progress: getting ahead of incidents

In the same survey, 94% of Korean respondents said AI will move physical security toward prevention within three years. Yet fewer than half resolve an incident within four hours. Expectations are ahead, and reality is catching up.

The direction is visible, though. Physical security was slow to automate because nothing started until a person looked at a screen. Now, among the 161 Korean organizations using or testing AI, 46% generate incident reports automatically and 42% generate timelines. The operator's job is moving from checking to deciding.

### The heaviest warning: one webcam

In Zscaler ThreatLabz's 2026 report, attacks on cameras rose from 10,322 to 154,015 in a year.

A case that S-RM published in March 2025 makes it concrete. The ransomware group Akira attacked a server and was blocked by EDR. It searched the internal network, found a webcam with no EDR, and used that webcam to encrypt files across the network.

The webcam had too little storage to run EDR. Nobody was monitoring it, so the security team did not notice. And a patch for that webcam already existed.

![Attacks on cameras rose about 15x in a year; a ransomware group blocked by EDR pivoted to a webcam and encrypted the network](/assets/img/posts/shortest-stave-1-en/webcam.png)

## Where is your shortest stave?

Here is one question to take back to work. Who updates the firmware on your company's cameras, and when? If the answer does not come right away, that may be your shortest stave.

In [the next post](/posts/shortest-stave-2-en/), I use the same lens to look at five things coming to physical security in the next three years.

## Sources

- [Rapid7, 2025 Access Brokers Report](https://www.rapid7.com/about/press-releases/rapid7-access-brokers-report-new-research-reveals-depth-of-compromise-in-access-broker-deals-with-71-offering-privileged-access)
- [IBM, Cost of a Data Breach Report 2025](https://newsroom.ibm.com/2025-07-30-ibm-report-13-of-organizations-reported-breaches-of-ai-models-or-applications,-97-of-which-reported-lacking-proper-ai-access-controls)
- [Mandiant, Time-to-Exploit Trends 2023](https://cloud.google.com/blog/topics/threat-intelligence/time-to-exploit-trends-2023?hl=en)
- [Verizon, 2026 DBIR Executive Summary](https://www.verizon.com/business/resources/executivebriefs/2026-dbir-executive-summary.pdf)
- [CAIDA, The Spread of the Sapphire/Slammer Worm](https://www.caida.org/catalog/papers/2003_sapphire2/sapphire/)
- [The Korea Economic Daily, on the AI hacking ring, Oct 26, 2026 (in Korean)](https://www.hankyung.com/article/2026102660191)
- 2026 CISO Summit, on-site survey
- [Verkada and Dynata, 2026 State of Cloud Physical Security](https://www.verkada.com/report-state-of-cloud-physical-security/) (Korea n=210, organizations using or testing AI n=161)
- [Zscaler ThreatLabz 2026: Mobile, IoT & OT](https://www.zscaler.com/blogs/security-research/threatlabz-2026-report-routers-cameras-and-decade-old-bugs-inside-2026-iot)
- [S-RM, Camera off: Akira deploys ransomware via webcam, Mar 5, 2025](https://www.s-rminform.com/latest-thinking/camera-off-akira-deploys-ransomware-via-webcam)
- [BleepingComputer, Akira ransomware encrypted network from a webcam to bypass EDR](https://www.bleepingcomputer.com/news/security/akira-ransomware-encrypted-network-from-a-webcam-to-bypass-edr/)
