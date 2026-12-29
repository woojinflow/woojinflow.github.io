---
title: "지금, 가장 짧은 판자는 어디인가"
description: "AI가 공격에서 바꾼 것과 바꾸지 못한 것, 2026년의 가장 짧은 판자 세 개, 그리고 3년 전 물리보안 예측 8개의 채점"
summary: "AI가 공격에서 바꾼 것과 바꾸지 못한 것, 2026년의 가장 짧은 판자 세 개, 그리고 3년 전 물리보안 예측 8개의 채점"
date: 2026-12-29T15:10:00+09:00
categories: [보안]
tags: [물리보안, 사이버보안, ciso, 패치관리, 랜섬웨어, 제로트러스트]
featureimage: "feature.png"
translationKey: "shortest-stave-1"
url: "/posts/shortest-stave-1/"
---

[Read in English: Where is your shortest stave today?](/posts/shortest-stave-1-en/)

보안 투자를 아무리 늘려도, 물은 가장 짧은 판자에서 샙니다.

2026년 12월 15일 전자신문 CIO·CISO 조찬세미나에서 「AI 시대, 가장 짧은 판자는 어디인가」를 발표했습니다. 못 오신 분들을 위해 두 편으로 정리합니다.

이 글은 '지금'을 다룹니다. AI가 공격에서 바꾼 것과 바꾸지 못한 것, 2026년의 가장 짧은 판자 세 개를 봅니다. 그리고 3년 전 물리보안에 대해 드렸던 예측 8개를 채점합니다.

## 보안에는 바뀌지 않는 속성이 두 가지 있습니다

### ① 비대칭 전투

방어자는 모든 곳을 100% 지켜야 하고, 공격자는 단 한 곳만 뚫으면 이깁니다.

돈으로 보면 차이가 더 분명합니다. 다크웹에는 이미 뚫어 둔 기업망에 들어갈 수 있는 '초기 접근 권한'이 상품처럼 올라옵니다. Rapid7의 2025년 보고서에서 평균 판매가는 2,700달러를 조금 넘었고, 열에 넷은 500~1,000달러였습니다. 반면 IBM이 2025년에 집계한 침해 사고 1건의 평균 비용은 444만 달러입니다. 수천 달러짜리 접근 권한 하나가 수십억 원의 피해로 이어질 수 있다는 뜻입니다.

물리보안도 같습니다. 출입문이 수백 개여도, 앞사람을 따라 들어가는 테일게이팅 한 번이면 충분합니다.

![비대칭 전투: 기업망 초기 접근 권한은 평균 2,700달러, 침해 사고 1건의 평균 비용은 444만 달러](/assets/img/posts/shortest-stave-1/asymmetric.png)

### ② 섀도우 복싱

공격자는 눈을 뜨고 우리를 먼저 보고, 우리는 눈을 감고 허공에 주먹을 휘두릅니다.

이 차이가 가장 잘 보이는 곳이 패치입니다. Mandiant가 조사한 '패치 공개부터 실제 악용까지 걸리는 시간'은 2018~2019년 평균 63일에서 2023년 5일로 줄었습니다. 막는 쪽은 거꾸로 갔습니다. Verizon DBIR 2026에서 치명 취약점을 완전히 조치하는 데 걸린 시간의 중앙값은 43일로, 1년 전의 32일보다 길어졌습니다.

두 조사는 연도와 기준이 달라 숫자를 그대로 나란히 놓을 수는 없습니다. 그래도 방향은 분명합니다. 고치기 전에 공격이 먼저 옵니다. 녹화만 하는 CCTV도 사고가 난 뒤에야 봅니다.

![섀도우 복싱: 패치 공개부터 악용까지 평균 5일, 치명 취약점 조치까지 중앙값 43일](/assets/img/posts/shortest-stave-1/shadow-boxing.png)

## AI는 공격을 '새롭게' 만든 게 아니라 '싸게' 만들었습니다

2003년 1월 25일, 우리가 '1.25 인터넷 대란'으로 기억하는 그날 SQL 슬래머 웜은 최소 7만 5천 대를 감염시켰습니다. 취약한 서버의 90% 이상이 10분 안에 감염됐습니다. 패치는 이미 6개월 전에 나와 있었습니다.

2026년 10월에는 국내 기업 90여 곳을 해킹한 일당의 총책이 경찰에 붙잡혔습니다. 총책은 컴퓨터와 무관한 전공자였고, 해킹은 블로그와 유튜브로 독학했습니다. 보안업체에서 모의해킹을 한 경력은 있었습니다.

눈여겨볼 것은 속도입니다. 한국경제 보도에 따르면 이들은 약 1년 동안 30곳을 해킹했습니다. 그런데 스스로 공격하는 AI 도구를 쓰기 시작한 뒤로는 44일 동안 60곳을 해킹했습니다.

20여 년 사이에 공격자가 노리는 곳은 크게 달라지지 않았습니다. 2026년에도 최초 침투 경로 1위는 취약점 악용입니다. 여전히 패치 안 된 곳입니다. 달라진 것은 공격의 문턱입니다.

![2003년 1.25 인터넷 대란과 2026년 AI 해킹, 노린 곳은 20년째 패치 안 된 곳](/assets/img/posts/shortest-stave-1/2003-2026.png)

## 2026년, 가장 짧은 판자 세 개

문턱이 낮아지면 공격은 언제나 가장 약한 곳으로 갑니다. 나무통에 담기는 물이 가장 짧은 판자의 높이로 정해지는 것과 같습니다. 다른 판자를 아무리 높여도 그 이상은 담을 수 없습니다. 수십억 원짜리 방화벽도 패치 안 된 서버 한 대 앞에서 무너집니다.

Verizon DBIR 2026의 숫자로 보면, 지금 가장 짧은 판자는 세 개입니다.

| 가장 짧은 판자 | DBIR 2026의 숫자 | 물리보안에서는 |
|---|---|---|
| 패치 안 된 장비 | 최초 침투 경로 1위, 31% (전년 20%) | 카메라와 출입통제기는 패치 주기가 유난히 긴 장비입니다 |
| 협력사 | 침해의 48%에 연루, 1년 새 60% 증가 | 협력사 사업장의 출입은 본사 기준 밖에 있습니다 |
| 사람 | 침해의 62%에 사람 요소 개입 | 사회공학의 마지막 단계는 결국 건물에 들어오는 것입니다 |

세 판자 모두에 물리보안이 걸쳐 있습니다.

## 3년 전 예측 8개, 채점해 봤습니다

"공격자는 사이버와 물리를 구분하지 않는데, 왜 방어는 둘을 나눠 놓았을까?"

3년 전 저는 이 질문에서 출발해 물리보안에 대한 예측 8개를 말씀드렸습니다. 지금 채점하면 7개는 현실이 됐고, 1개는 진행 중입니다.

| 3년 전 예측 | 결과 | 지금의 모습 |
|---|---|---|
| ① CISO가 물리보안을 겸직한다 | 현실 | 응답한 한국 CISO의 70% 이상이 이미 겸직 |
| ② CCTV는 비즈니스 센서가 된다 | 현실 | 한국 조직의 87%가 카메라 데이터를 보안 밖에서 쓰거나 쓸 계획 |
| ③ 사후 확인에서 사전 대응으로 간다 | 진행 중 | 사고를 4시간 안에 해결하는 조직은 47% |
| ④ Agentic AI가 운영 자동화로 들어온다 | 현실 | AI를 쓰거나 시험 중인 조직의 55%가 AI 검증 알람을 사용 |
| ⑤ 알림을 넘어 초동 조치까지 간다 | 현실 | 카메라를 넘나드는 실시간 추적과 출입 이벤트를 한 타임라인에 |
| ⑥ 보안이 움직이기 시작한다 | 현실 | 고정 카메라가 감지하면 드론이 날아가 확인 |
| ⑦ 물리보안에도 제로 트러스트가 들어온다 | 현실 | 게이트를 지난 뒤에도 "지금 여기 있어도 되는 사람인가"를 계속 확인 |
| ⑧ 격차가 벌어지면 물리보안이 가장 짧은 판자가 된다 | 현실 | 카메라를 노린 공격이 1년 사이 약 15배 |

채점은 제가 직접 했습니다. ①은 2026 CISO Summit 현장 서베이, ②~④의 수치는 제가 일하는 Verkada가 조사 회사 Dynata와 함께 한 2026년 설문(한국 응답 210곳)에서 가져왔습니다.

이 가운데 세 가지는 조금 더 말씀드리고 싶습니다.

### 한국이 더 빨랐습니다

솔직히 ①은 한국이 늦을 거라고 봤습니다. 보통 IT 트렌드가 2~3년 늦게 들어오고, 클라우드 전환도 느렸으니까요. 결과는 반대였습니다.

카메라와 출입문은 이미 네트워크에 연결된 엔드포인트입니다. 그렇게 보면 출입통제는 물리 공간의 IAM이고, 영상은 물리 공간의 로그이고, 출입 기록은 감사 로그입니다.

누가 영상에 접근했나, 데이터는 어디에 있나, 펌웨어는 누가 패치하나. 이 질문은 시설팀이 아니라 IT 보안의 질문입니다. CISO가 물리보안을 맡게 된 것은 조직도의 변화가 아니라 기술의 필연이었습니다.

![한국 CISO의 70% 이상이 이미 물리보안을 겸직(응답자 기준)](/assets/img/posts/shortest-stave-1/ciso.png)

### 아직 끝나지 않은 하나, 사전 대응

한국 응답자의 94%는 3년 안에 AI가 물리보안을 사전 예방으로 바꿀 거라고 답했습니다. 하지만 사고를 4시간 안에 해결하는 조직은 아직 절반이 안 됩니다. 기대는 이미 앞서 있고, 현실은 따라가는 중입니다.

그래도 방향은 보입니다. 물리보안 자동화가 늦었던 근본 원인은 화면을 보는 사람이 있어야 운영이 시작된다는 점이었습니다. 지금은 AI를 쓰거나 시험 중인 한국 조직(161곳)의 46%가 사고 보고서를, 42%가 타임라인을 자동으로 만듭니다. 관제 인력의 일이 '확인'에서 '판단'으로 바뀌고 있습니다.

### 가장 무거운 경고, 웹캠 한 대

Zscaler ThreatLabz의 2026년 보고서에서 카메라를 노린 공격은 1년 사이 10,322건에서 154,015건으로 늘었습니다.

2025년 3월 S-RM이 공개한 사건은 더 구체적입니다. 랜섬웨어 조직 Akira는 서버를 공격하다 EDR에 막혔습니다. 그러자 사내 네트워크를 뒤져 EDR이 없는 웹캠을 찾아냈고, 그 웹캠을 발판 삼아 네트워크의 파일을 암호화했습니다.

웹캠은 저장 공간이 작아 EDR을 설치하기 어려운 장비였습니다. 감시 대상도 아니어서 보안팀은 알아차리지 못했습니다. 그리고 그 웹캠의 패치는 이미 나와 있었습니다.

![카메라를 노린 공격은 1년 사이 약 15배, EDR에 막힌 랜섬웨어가 사내 웹캠을 발판으로 네트워크를 암호화](/assets/img/posts/shortest-stave-1/webcam.png)

## 여러분 조직의 가장 짧은 판자는 어디인가요?

질문 하나로 바꿔 보겠습니다. 여러분 회사 카메라의 펌웨어는 지금 누가, 언제 업데이트하고 있습니까? 답이 바로 나오지 않는다면, 그곳이 가장 짧은 판자일 수 있습니다.

[다음 글](/posts/shortest-stave-2/)에서는 같은 눈으로 앞으로 3년, 물리보안에 올 다섯 가지를 말씀드리겠습니다.

## 출처

- [Rapid7, 2025 Access Brokers Report](https://www.rapid7.com/about/press-releases/rapid7-access-brokers-report-new-research-reveals-depth-of-compromise-in-access-broker-deals-with-71-offering-privileged-access)
- [IBM, Cost of a Data Breach Report 2025](https://newsroom.ibm.com/2025-07-30-ibm-report-13-of-organizations-reported-breaches-of-ai-models-or-applications,-97-of-which-reported-lacking-proper-ai-access-controls)
- [Mandiant, Time-to-Exploit Trends 2023](https://cloud.google.com/blog/topics/threat-intelligence/time-to-exploit-trends-2023?hl=en)
- [Verizon, 2026 DBIR Executive Summary](https://www.verizon.com/business/resources/executivebriefs/2026-dbir-executive-summary.pdf)
- [CAIDA, The Spread of the Sapphire/Slammer Worm](https://www.caida.org/catalog/papers/2003_sapphire2/sapphire/)
- [한국경제, IT비전공자가 AI 해킹…병원·대학도 털렸다 (2026.10.26)](https://www.hankyung.com/article/2026102660191)
- 2026 CISO Summit 현장 서베이
- [Verkada·Dynata, 2026 State of Cloud Physical Security](https://www.verkada.com/report-state-of-cloud-physical-security/) (한국 n=210, AI 사용·시험 조직 n=161)
- [Zscaler ThreatLabz 2026: Mobile, IoT & OT](https://www.zscaler.com/blogs/security-research/threatlabz-2026-report-routers-cameras-and-decade-old-bugs-inside-2026-iot)
- [S-RM, Camera off: Akira deploys ransomware via webcam (2025.3.5)](https://www.s-rminform.com/latest-thinking/camera-off-akira-deploys-ransomware-via-webcam)
- [BleepingComputer, Akira ransomware encrypted network from a webcam to bypass EDR](https://www.bleepingcomputer.com/news/security/akira-ransomware-encrypted-network-from-a-webcam-to-bypass-edr/)
