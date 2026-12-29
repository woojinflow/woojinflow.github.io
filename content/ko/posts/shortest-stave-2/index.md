---
title: "다음 3년, 물리보안에 올 다섯 가지"
description: "사이버보안에서 일어난 일은 몇 년 뒤 물리보안에서 반복됩니다. 이 법칙으로 내다본 다섯 가지와, 다음 분기에 확인해 볼 숫자 세 개"
summary: "사이버보안에서 일어난 일은 몇 년 뒤 물리보안에서 반복됩니다. 이 법칙으로 내다본 다섯 가지와, 다음 분기에 확인해 볼 숫자 세 개"
date: 2026-12-29T15:15:00+09:00
categories: [보안]
tags: [물리보안, 사이버보안, ciso, 공급망보안, ai안경, 출입통제]
featureimage: "feature.png"
translationKey: "shortest-stave-2"
url: "/posts/shortest-stave-2/"
---

[Read in English: Five things coming to physical security in the next three years](/posts/shortest-stave-2-en/)

사이버보안에서 일어난 일은 몇 년 뒤 물리보안에서 반복됩니다. 제가 물리보안의 앞날을 내다볼 때 쓰는 법칙입니다.

3년 전 이 법칙으로 물리보안에 대한 예측 8개를 말씀드렸고, 지금 채점해 보니 7개가 현실이 됐습니다. 채점 결과는 앞 글 [「지금, 가장 짧은 판자는 어디인가」](/posts/shortest-stave-1/)에 정리했습니다. 이 글에서는 같은 법칙으로 다음 3년을 개인적으로 예측해 봅니다. 2026년 12월 15일 전자신문 CIO·CISO 조찬세미나에서 발표한 내용입니다.

## 사이버보안이 먼저 겪고, 물리보안이 뒤따릅니다

2003년 SQL 슬래머 웜은 스스로 퍼지며 패치 안 된 서버를 휩쓸었습니다. 13년 뒤인 2016년에는 Mirai가 역시 스스로 퍼지며 카메라와 DVR을 휩쓸었습니다. 이번에 노린 것은 공장에서 나올 때의 기본 비밀번호를 그대로 쓰는 장비였습니다. 감염된 기기는 가장 많을 때 60만 대를 넘었습니다.

![2003년 사이버보안의 자동화 웜과 2016년 물리보안의 Mirai, 같은 방식이 13년 뒤에 반복됨](/assets/img/posts/shortest-stave-2/2003-2016.png)

그래서 사이버보안에서 AI가 이미 바꾼 것을 물리보안에 대입해 봤습니다.

| 사이버보안에서 일어난 일 | 물리보안에 올 일 | 예상 시점 |
|---|---|---|
| 공격 도구가 싸고 작아졌다 | ① AI 웨어러블이 정보 유출의 새 통로가 된다 | 1~2년 |
| 패치 안 된 장비가 1순위 표적이 됐다 | ② 물리보안 장비가 공급망 보안 심사 대상이 된다 | 1~2년 |
| 공격이 협력사를 거쳐 들어온다 | ③ 협력사 물리보안이 공급망 보안의 표준 항목이 된다 | 2~3년 |
| 신원을 AI로 만들어 낸다 | ④ 신원 확인은 물리와 디지털이 하나가 된다 | 2~3년 |
| 책임이 경영진으로 올라갔다 | ⑤ 물리보안이 증빙의 대상이 된다 | 1~3년 |

다섯 가지 예측과 예상 시점은 모두 제 개인적인 예측입니다. 제가 일하는 회사의 예측이나 공식 입장이 아닙니다.

## ① AI 웨어러블이 정보 유출의 새 통로가 된다 (1~2년)

이 예측은 이미 시작됐습니다. 2026년 5월과 6월 국가기술자격시험에서 AI 안경을 쓴 부정행위가 5건 적발됐습니다.

기업도 움직였습니다. 2026년 11월 SK하이닉스는 AI 안경의 사업장 반입과 착용을 금지했습니다. KAI도 카메라가 달린 IoT 기기의 반입을 금지했고, 한화에어로스페이스는 주요 사업장 반입을 제한하고 있습니다.

솔직히 이 문제에는 아직 뚜렷한 기술적 답이 없습니다. 일반 안경과 구분이 어렵고, 금속탐지기나 X-ray로도 거르기 어렵습니다. 그 답이 나올 때까지는 정책이 방어선입니다.

![AI 웨어러블: 2026년 5~6월 국가기술자격시험에서 AI 안경 부정행위 5건 적발, 11월 기업 사업장 반입 금지와 제한](/assets/img/posts/shortest-stave-2/wearable.png)

## ② 물리보안 장비가 공급망 보안 심사 대상이 된다 (1~2년)

Verizon DBIR 2026에서 최초 침투 경로 1위는 취약점 악용(31%)이었습니다. 카메라와 출입통제기도 예외가 아닙니다. 2025년에는 한 랜섬웨어 조직이 EDR에 막히자, EDR이 없는 사내 웹캠을 발판 삼아 네트워크를 암호화한 일도 있었습니다.

지금까지 물리보안 장비를 고르는 기준은 화질과 단가였습니다. 앞으로는 '제조사가 취약점에 얼마나 빨리 대응하는가'가 기준이 될 것입니다.

![물리보안 장비를 고르는 기준이 화질과 단가에서 취약점 대응 속도로 바뀜](/assets/img/posts/shortest-stave-2/device-review.png)

## ③ 협력사 물리보안이 공급망 보안의 표준 항목이 된다 (2~3년)

같은 보고서에서 침해의 48%에 협력사 같은 제3자가 연루돼 있었습니다. 제조업은 61%입니다.

자동차 업계는 한발 앞서 있습니다. 정보보안 평가 제도인 TISAX에는 시제품 보호 항목이 따로 있고, 심사원이 협력사 현장을 찾아가 시제품 부품과 차량을 다루는 곳의 물리보안을 확인합니다.

이 흐름은 다른 산업으로도 퍼질 것입니다. 나무통에 담기는 물은 가장 짧은 판자가 정합니다. 협력사의 가장 짧은 판자가 곧 우리의 가장 짧은 판자입니다.

![침해의 48%에 협력사가 연루, 제조업은 61%](/assets/img/posts/shortest-stave-2/suppliers.png)

## ④ 신원 확인은 물리와 디지털이 하나가 된다 (2~3년)

빈틈은 입사할 때도, 퇴사할 때도 생깁니다.

**입사할 때:** 2024년 보안 교육 회사 KnowBe4는 화상 면접을 네 번 하고도 위장 취업자를 채용했습니다. 훔친 신원에 AI로 고친 사진을 붙인 지원자였습니다. 실시간 딥페이크로 얼굴을 바꿔 면접을 보는 사례도 보고되고 있습니다.

**퇴사할 때:** 퇴사자의 IT 계정은 금방 닫히는데, 출입증은 며칠씩 살아 있는 경우도 있습니다.

그래서 '누가, 실제로 어디에 있는가'를 출입 기록과 계정 기록이 함께 증명하게 될 것입니다.

![신원 확인: 입사할 때는 AI로 합성한 얼굴, 퇴사할 때는 며칠씩 살아 있는 출입증](/assets/img/posts/shortest-stave-2/identity.png)

## ⑤ 물리보안이 증빙의 대상이 된다 (1~3년)

보안의 최종 책임이 경영진으로 올라가고 있습니다. 그러면 질문도 바뀝니다. '설치했는가'가 아니라 '기록으로 증명할 수 있는가'입니다.

출입 기록과 권한 검토가 그 증거가 됩니다. 카메라를 몇 대 달았는지보다, 누가 언제 들어왔고 그 권한을 누가 검토했는지를 보여 줄 수 있어야 합니다.

![질문이 설치했는가에서 기록으로 증명할 수 있는가로 바뀜](/assets/img/posts/shortest-stave-2/evidence.png)

## 다음 분기에 확인해 볼 숫자 세 개

예측은 맞히기 위한 게 아니라 대비하기 위한 것입니다. 그래서 다음 분기에 확인해 볼 숫자 세 개를 제안드립니다.

1. **펌웨어 최신화율:** 물리보안 장비 가운데 최신 펌웨어를 쓰는 비율
2. **협력사 사업장 적용 비율:** 본사 기준이 적용된 협력사 사업장의 비율
3. **출입 권한 회수 시간:** 퇴사 후 출입 권한이 회수되기까지 걸리는 시간

조직의 보안 수준은 가장 높은 판자가 아니라 가장 짧은 판자가 정합니다. AI를 든 공격자는 그 판자를 찾고 있습니다. 먼저 찾아 높이는 쪽이 이깁니다.

읽어 주셔서 감사합니다. 3년 뒤, 오늘의 다섯 가지도 다시 채점해 보겠습니다.

## 출처

- [Verizon, 2026 DBIR Executive Summary](https://www.verizon.com/business/resources/executivebriefs/2026-dbir-executive-summary.pdf)
- [Cloudflare, Inside the infamous Mirai IoT Botnet](https://blog.cloudflare.com/inside-mirai-the-infamous-iot-botnet-a-retrospective-analysis)
- [Krebs on Security, Hacked Cameras, DVRs Powered Today’s Massive Internet Outage](https://krebsonsecurity.com/2016/10/hacked-cameras-dvrs-powered-todays-massive-internet-outage/comment-page-2/)
- [한국경제, 국가자격시험도 AI 안경 쓰고 커닝…올해 5건 적발 (2026.10.21)](https://www.hankyung.com/article/2026102167371)
- [한국경제, AI 안경 금지령 내린 SK…KAI는 탐지시스템 도입 검토 (2026.11.17)](https://www.hankyung.com/article/202611172288i)
- [한국경제, 방산업계 AI 안경 반입 금지령 (2026.11.17)](https://www.hankyung.com/article/202611171893i)
- [S-RM, Camera off: Akira deploys ransomware via webcam (2025.3.5)](https://www.s-rminform.com/latest-thinking/camera-off-akira-deploys-ransomware-via-webcam)
- [LRQA, TISAX](https://www.lrqa.com/en/tisax/)
- [KnowBe4, How a North Korean Fake IT Worker Tried to Infiltrate Us](https://blog.knowbe4.com/how-a-north-korean-fake-it-worker-tried-to-infiltrate-us?hsLang=en-us)
- [Palo Alto Networks Unit 42, North Korean Synthetic Identity Creation](https://unit42.paloaltonetworks.com/north-korean-synthetic-identity-creation/)
