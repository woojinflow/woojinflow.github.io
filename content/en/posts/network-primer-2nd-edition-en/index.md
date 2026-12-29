---
title: "We rewrote our Korean networking book after six years"
description: "The second edition of Introduction to Networks for IT Engineers is open for preorder in Korea. What changed in six years, and why it explains the reasons more than the commands"
summary: "The second edition of Introduction to Networks for IT Engineers is open for preorder in Korea. What changed in six years, and why it explains the reasons more than the commands"
date: 2026-12-29T18:26:00+09:00
categories: [Books]
tags: [networking, data-center, cloud-networking, network-security, korean-books]
featureimage: "feature.png"
translationKey: "network-primer-2nd-edition"
url: "/posts/network-primer-2nd-edition-en/"
---

[한국어로 읽기: 6년 만에 『IT 엔지니어를 위한 네트워크 입문』을 다시 썼습니다](/posts/network-primer-2nd-edition/)

The second edition of *Introduction to Networks for IT Engineers* (IT 엔지니어를 위한 네트워크 입문) is now open for preorder in Korea. Jaesung Ko and I published the first edition in October 2020. The new one ships from Monday, January 4, 2027.

The book is written in Korean. If you read Korean, or work with someone who does, the store links are at the end. If you don't, this post is still for you. It is about what changed in networking over six years, and what I think is worth learning now that AI can write the commands.

## If AI has the answer, why study networking?

Ask an AI for a switch configuration or the syntax of a firewall policy, and you have it in seconds. So people ask me whether it still makes sense to work through the fundamentals.

I think it matters more than before. An engineer still has to judge whether that answer fits this network, and which layer the real cause of an outage is in. To judge, you need a map in your head. It shows how one packet passes through switches and routers, firewalls and load balancers, and reaches the server. This book helps you draw that map.

## What changed in six years

- **Servers:** from virtual machines to containers and cloud
- **Data centers:** from three-tier design to spine-leaf fabric
- **Security:** from perimeter security to Zero Trust, detection and response
- **Linux labs:** from CentOS to RHEL and compatible distributions

We revised the whole book to follow these changes. These are the parts that are new or much larger.

- **Security (chapter 10):** Zero Trust, and detection and response tools such as EDR, NDR, XDR and MDR
- **Network design (chapter 14):** spine-leaf fabrics, oversubscription, and lossless networks for AI and HPC
- **Cloud network technology (chapter 15):** the path from TRILL and SDN to VXLAN, EVPN, Geneve, SmartNICs and DPUs
- **Public cloud networks (chapter 16):** from VPC design to hybrid cloud, using AWS as the example
- **Development and test environments (chapter 17):** how to choose between port forwarding, ngrok and Tailscale
- **IPv6 (appendix A):** addressing, transition technologies, and the new security threats that come with them

![On the left, one leaf switch with 12.8 Tbps of uplinks and 12.8 Tbps of downlinks. On the right, a spine-leaf fabric with AI GPU servers connected to a leaf](/assets/img/posts/network-primer-2e-en/ai-fabric.png)
_A network for AI GPU servers matches uplinks and downlinks 1:1. (Redrawn in English from figure 14-10)_

## More "why", fewer commands

We had more to say than the book could hold, and a good part of what we wrote had to come out. The first things to go were installation steps that change with every release and features that belong to a single vendor. In their place, we explain why each technology was created and what problem it was meant to solve.

Take the spine-leaf design, now the standard in data centers. It goes back to Clos's work on telephone switching networks in the 1950s.

The distributed anycast gateway is another example. When there is only one gateway, traffic between subnets has to detour through it. So engineers put a gateway with the same address on every leaf switch, and the traffic takes the direct path.

![On the left, traffic between two servers detours through one central gateway. On the right, every leaf switch has a gateway with the same IP and MAC address, and traffic goes straight across](/assets/img/posts/network-primer-2e-en/anycast-gateway.png)
_The path with one central gateway (left) and with a gateway on every leaf (right). (Simplified in English from figure 15-7)_

Once you know the problem, names like VXLAN and EVPN are much less intimidating. It also makes the next technology easier to learn, whatever it turns out to be.

## How the book is organized

If you are new to networking, read chapters 1 to 5 in order. After that, start with whichever chapter you need.

1. **Chapters 1-5, the basics:** the OSI model, TCP/IP, IP addresses and subnetting, switches, routers
2. **Chapters 6-9, connecting services:** load balancers and firewalls, DNS and GSLB, server networking, NAT and proxies
3. **Chapters 10-13, security and high availability:** firewalls and IPS, VPN, Zero Trust, redundancy, load balancing
4. **Chapters 14-17, modern data centers and cloud:** network design, overlays, public cloud, development and test environments

It is not only for network engineers. We also had two other readers in mind. One is the developer or server engineer whose application looks fine while the service is down, and who wants to find the network cause on their own. The other is the security engineer who wants to know how security devices behave on a real network.

## Thank you

I wrote this book with Jaesung Ko, who also goes by ZIGI and runs a Korean online community for network engineers and a tech blog. Thank you, Jaesung, for six years of patience and hard work.

Thank you also to the readers who told us about typos and gaps in the first edition, to our beta readers, and to everyone at Gilbut, our publisher. Some stories did not fit in the book, and I will tell them on this blog.

## About the book

| Item | Details |
|---|---|
| Title | Introduction to Networks for IT Engineers, 2nd edition (IT 엔지니어를 위한 네트워크 입문, 개정2판) |
| Language | Korean |
| Authors | Jaesung Ko (고재성), Woojin (SangHoon) Lee (이상훈) |
| Publisher | Gilbut (길벗) |
| Pages and list price | 600 pages, 39,000 won |
| ISBN | 979-11-407-2179-5 |
| Ships from | Monday, January 4, 2027 |

Preorder (the store pages are in Korean): [Kyobo](https://product.kyobobook.co.kr/detail/S000222327171) · [YES24](https://www.yes24.com/product/goods/208163548) · [Aladin](https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=411260009)
