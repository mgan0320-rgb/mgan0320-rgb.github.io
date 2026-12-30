---
title: [건축AI 도구 탐구 ⑧] CodeComply.AI — 도면을 읽고 미국 건축 코드로 검토하는 AI
date: 2026-12-27
order: 79
category: AI·자동화
sub_category: 건축AI 도구 탐구
tags: 건축AI, 건축AI 도구 탐구, CodeComply, 코드컴플라이, AIPlanReview, PlanChat, EgressCapacity, IBC, NFPA, ADA, FHA, 미국건축코드, 도면검토, 컴플라이언스
summary: 도면 위의 계단 하나가 빨갛게 켜졌다. 불이 났을 때 사람이 다 나갈 수 없다는 표시였다. 도면을 읽고 문제를 찾아 준다는 미국의 CodeComply를 눌러 보았다.
cover: assets/posts/ai-tool-explore-08-codecomply/cover.jpg
cover_alt: 건축AI 도구 탐구 ⑧ CodeComply.AI — 도면을 읽고 미국 건축 코드로 검토하는 AI 표지
slug: ai-tool-explore-08-codecomply
---

화면에 도면이 떠 있다. 계단 하나가 빨갛게 켜진다. 옆에 'Fail'이라고 뜬다. 이 층에 있는 사람이 모두 빠져나가기에는 계단이 좁다는 말이다. AI가 도면을 읽고 스스로 찾았다고 한다. 우리 도면에도 쓸 수 있을까.

건축 AI 도구 스물두 개를 하나씩 열어 "자세히, 천천히, 쉽게" 풀어 쓰는 연재 **「건축AI 도구 탐구」** ⑧편은 **CodeComply.AI(코드컴플라이)**다.

CodeComply.AI 첫 화면에는 이렇게 적혀 있다.

> **"AI Compliance & Design. Catch issues before they become redlines."**
> **"AI 컴플라이언스와 설계. 지적(레드라인)이 되기 전에 문제를 잡으세요."**

레드라인은 도면을 살피는 사람이 빨간 펜으로 그은 줄이다. 고치라는 뜻이다. 2026년 12월 27일 CodeComply.AI 공식 홈페이지(codecomply.ai/ai-compliance-design/) 첫 화면에서 본 문장이다.

글은 세 부분으로 쓴다. **① 쉬운 설명 → ② 직접 찍은 화면 → ③ 제미나이(NotebookLM) 슬라이드.** ①~㉒편이 모두 이 순서다. ⑧편은 2부 **법규검토**의 마지막 편이다. 먼저 말해 둔다. CodeComply.AI는 **미국 건축 규칙(IBC·NFPA·ADA·FHA)만** 본다. 우리나라 허가에는 그대로 쓸 수 없다. 다만 **로그인 없이 눌러 보는 화면**이 있어서 도면을 살피는 모습(Egress Capacity 검토)을 직접 볼 수 있었다.

> **근거 안내.** 이 글은 2026-12-27 02:46~02:48(KST) 무렵 브라우저로 직접 연 CodeComply.AI 공식 페이지(AI Compliance & Design), About(회사 소개), Demo(데모 예약) 페이지와 **공개 인터랙티브 투어(Storylane)** 를 근거로 썼다. 투어에서는 **「Take the tour」를 눌러 실제 제품 화면(Level 3 - Four Park 도면의 Compliance 탭)까지** 직접 열어 보았다. 계정 가입·결제·데모 예약은 하지 않았으므로 실제 도면 업로드와 검토 실행은 하지 못했고, 그 범위는 본문에 밝혀 두었다. 가격·기능은 바뀔 수 있어 도입 전 공식 페이지를 다시 확인하기를 권한다.

![표지 — 건축AI 도구 탐구 ⑧편 CodeComply.AI — 도면을 읽고 미국 건축 코드로 검토하는 AI](assets/posts/ai-tool-explore-08-codecomply/cover.jpg)

주황 띠에 '미국 건축 코드'라고 적혀 있다. 우리 법이 아니다. 이 말을 먼저 읽고 시작한다.

![슬라이드 1 — 건축AI 도구 탐구 ⑧ CodeComply.AI](assets/posts/ai-tool-explore-08-codecomply/slide-01.jpg)

아래 칸의 영어 한 줄은 빨간 줄이 그어지기 전에 문제를 잡으라는 말이다. 심사받기 전에 먼저 고치자는 뜻이다.

## 1. 한눈에 보는 CodeComply.AI

CodeComply.AI를 표 한 장에 담았다.

| 항목 | 내용 |
| --- | --- |
| 이름 | CodeComply.AI (코드컴플라이) — CodeComply.Ai |
| 운영 | 미국 플로리다 — 건축 코드 컴플라이언스 회사 SLS(현 SOCOTEC)와 건설사 Coastal Construction에서 분사 |
| 제품 | AI PreCheck(시행청·신청자) · AI Plan Review(시행청·심사자) · AI Compliance & Design(설계자·엔지니어) |
| 분야 | 도면 PDF 벡터화 → 구조화된 건물 데이터 → 건축 코드 QA/QC, 생성 설계 시험, 인용 문서 |
| 언어 | 영어 |
| 요금 | 무료 플랜 없음 · 단일 사용자 라이선스 월 250달러부터 · Enterprise 별도 (도입은 Book a Demo) |
| 코드 범위 | ICC(IBC), NFPA, ADA, FHA + 미국 지역 조례(local amendments) |
| 사이트 | https://codecomply.ai/ai-compliance-design/ |
| 확인일 | 2026-12-27 (KST) |

![슬라이드 2 — 한눈에 보는 CodeComply.AI](assets/posts/ai-tool-explore-08-codecomply/slide-02.jpg)

넷째 줄의 큰 주황 숫자가 한 달 값이다. 공짜로 쓰는 방법은 없다. 셋째 줄에는 영어라고만 적혀 있다.

## 2. CodeComply.AI는 무엇인가 — 도면을 읽는 AI

CodeComply.AI는 **도면 PDF를 그림이 아니라 숫자로 읽어, 미국 건축 규칙에 맞는지 살피는 AI**다. 사람이 보는 도면에서 방과 문과 계단을 하나씩 알아본다. 넓이와 폭도 잰다.

홈페이지는 이렇게 소개한다. "CodeComply는 당신의 도면 세트를 **살아 있는 코드 인식(code-aware) 작업 공간**으로 바꾼다 — 관할( jurisdictional) 맞춤 검토를 돌리고, 설계 대안을 시험하고, 인용이 붙은 문서를 같은 도구로 만들 수 있다." 여기서 코드는 건축 규칙을 말한다.

회사 소개(About)에 따르면 CodeComply.AI는 두 회사에서 나왔다. **미국 플로리다에서 가장 큰 건축 규칙 검토 회사 SLS(현 SOCOTEC)** 와 **플로리다에서 가장 큰 건설사 Coastal Construction**이다. 건축가, 규칙을 살피던 사람, 심사하던 사람들이 만들었다. 제품은 세 가지다.

- **AI PreCheck**: 허가를 내주는 관청과 신청하는 사람이 쓴다. 정식으로 내기 전에 도면에서 빠진 것과 서로 다른 것을 찾는다
- **AI Plan Review**: 관청에서 도면을 살피는 사람이 쓴다. 규칙에 어긋난 곳을 더 빨리 찾게 돕는다
- **AI Compliance & Design**: 건축가·엔지니어가 쓴다. 설계하는 동안 ICC·NFPA·ADA 규칙에 맞는지 본다

이 글에서 보는 것은 건축사와 엔지니어가 쓰는 **AI Compliance & Design**이다. 회사 소개에는 함께 회사를 세운 **Patrick Hughes**(President & Co-Founder)와 **Michael Sheehan**, **Patrick E. Murphy** 등이 나온다.

![슬라이드 3 — CodeComply.AI는 무엇인가](assets/posts/ai-tool-explore-08-codecomply/slide-03.jpg)

왼쪽 도면이 화살표를 지나 오른쪽에서 숫자로 바뀐다. 거기서 길이 둘로 갈린다. 위는 관청이, 아래는 설계하는 사람이 쓴다.

## 3. 문제 제기 — 홈페이지가 인용한 숫자

홈페이지에는 "Code questions don't wait for submittal. Your answers shouldn't either."라고 적혀 있다. 규칙에 대한 물음은 도면을 낼 때까지 기다려 주지 않으니 답도 먼저 찾자는 말이다. 미국에서 허가받기가 얼마나 번거로운지 숫자 네 개로 보여 준다. **McKinsey·ITPro에서 가져온 숫자라고 홈페이지가 밝혔다.**

| 숫자 | 홈페이지 설명 | 출처 표기 |
| --- | --- | --- |
| **80%** | 신청자의 80%가 도면을 **3회 이상** 다시 제출 | McKinsey & Company |
| **10~15%** | 프로젝트 비용의 10~15%가 **설계·조정 오류**에서 발생 | ITPro |
| **약 1%** | 지난 20년간 **건설 생산성 연간 증가율** | McKinsey Global Institute |
| **약 50%** | 오스틴(Austin)의 인허가 현대화 이후 **심사 시간 단축** | McKinsey & Company |

홈페이지는 이렇게 말한다. "해법은 더 많은 레드라인이 아니라, 도면이 사무실을 떠나기 전에 문제를 잡고 대안을 탐색하는 것이다." 도면을 내기 전에 먼저 고치자는 말이다.

![슬라이드 4 — 문제 제기: 공식 홈페이지 인용 수치](assets/posts/ai-tool-explore-08-codecomply/slide-04.jpg)

네 숫자 모두 홈페이지가 다른 곳에서 가져온 것이다. 왼쪽 위 80%를 본다. 열에 여덟은 도면을 세 번 넘게 다시 낸다고 한다. 미국 이야기다.

## 4. "Bluebeam은 표시하고, CodeComply는 읽는다"

이 한마디를 알면 CodeComply.AI가 무엇인지 안다. **Bluebeam**은 미국에서 많이 쓰는, PDF 도면에 표시하는 프로그램이다. CodeComply는 표시하지 않고 **"읽는다"**고 말한다.

- **도면을 몇 초 만에 읽는다**: 납작한 PDF의 선을 하나하나 알아볼 수 있는 선으로 바꾼다(벡터화)
- **건물을 숫자로 바꾼다**: 방(rooms), 문, 계단, **재실 부하(Occupant Load, 한곳에 몇 사람이 있을지 셈한 수)**, 소방, 전기를 재고 나눠 적는다
- **자로 재지 않는다**: 도면의 눈금(scale)만 맞추면 넓이·폭·개수가 나온다
- **먼저 알려 준다**: 규칙을 살피기 전에, 도면에 비어 있거나 헷갈리는 곳을 알려 준다

(이 자리에는 "Video coming soon!"이라고 적힌 빈 영상 칸이 있었다.)

![슬라이드 5 — Bluebeam은 표시하고, CodeComply는 읽는다](assets/posts/ai-tool-explore-08-codecomply/slide-05.jpg)

왼쪽은 종이에 빨간 표시를 한 도면이다. 오른쪽은 층마다 방과 계단을 나눠 놓았다. 표시하는 것과 읽는 것이 이렇게 다르다.

## 5. 작동 5단계 — AI Compliance & Design은 이렇게 돌아갑니다

홈페이지의 "How AI Compliance & Design works"에는 다섯 걸음이 있다.

1. **Upload your plan set** 도면을 올린다: 처음 그린 그림(schematic)이든, DD, CD, 허가용이든 어떤 건물이든 도면 묶음을 올리면 모두 읽기 시작한다. DD는 설계를 다듬는 단계, CD는 공사할 도면을 그리는 단계다
2. **Run a Readiness Check** 준비됐는지 본다: 내기 전에 **IBC, NFPA, ADA, FHA와 그 지역의 조례(local amendments)**에 내 도면이 얼마나 맞는지 확인한다
3. **Test ideas without redrawing** 다시 그리지 않고 시험한다: 방의 쓰임(occupancy)이나 나가는 길(egress)을 바꾸면 규칙에 맞는지 바로 본다
4. **Resolve issues with cited answers** 근거가 붙은 답으로 푼다: **PlanChat**에 물어 규칙의 뜻을 알아보고 다른 방법을 찾는다. **모든 답에 어느 조항인지(citation)** 가 붙는다
5. **Submit with a compliance report** 보고서와 함께 낸다: 심사하는 사람에게 **조항을 적은 보고서**를 도면과 함께 낸다. 다시 내는 일을 줄이려는 것이다

![슬라이드 6 — 작동 5단계](assets/posts/ai-tool-explore-08-codecomply/slide-06.jpg)

다섯 점이 한 줄로 이어진다. 가운데 03이 재미있다. 도면을 다시 그리지 않고 방의 쓰임을 바꿔 본다.

## 6. 기능 8가지 — 기능마다 짧은 인터랙티브 투어

| 기능 | 무엇을 하나 |
| --- | --- |
| **AI Plan Review** | 전체 도면 세트를 심사자가 읽는 방식으로 읽어 컴플라이언스 엔진으로 검토 — 모든 시트·분야, 쉬운 설명과 정확한 코드 인용 |
| **Readiness Checks** | 심사자 책상에 가기 전에 내 도면이 준비됐는지 확인 |
| **Custom Checks** | 관할 지역 조례, 고객 기준, 프로젝트 유형 요건을 얹어 기본 코드와 함께 자동 실행 |
| **PlanChat** | 도면 위에서 바로 질문 — 해석 검증, 적합한 대안 탐색, 예외 사례 연구. **인용된 답변** |
| **VersionVue** | 리비전 간에 정확히 무엇이 바뀌었는지 세 번의 클릭으로 확인 |
| **Drawing Search** | 도면 전체에서 이미지·텍스트 검색 — 계단·주기(callout)·부호(fixture tag)를 몇 초에 |
| **IssueHub** | 걸린 모든 이슈를 한 작업 공간에 모아 검토·진행 추적·업무 배정·협업 |
| **Collaboration Tools** | 댓글·배정·알림을 한곳에, 프로젝트에 영구히 붙여 둠 |

홈페이지는 "Everything your design workflow needs. Nothing it doesn't."라며 **기능마다 직접 눌러 보는 짧은 화면**을 붙여 두었다. 나는 첫 번째 **AI Plan Review**를 열었다.

![슬라이드 7 — 기능 8가지](assets/posts/ai-tool-explore-08-codecomply/slide-07.jpg)

칸이 여덟 개다. 가운데 주황 띠에 기능마다 눌러 볼 수 있다고 적혀 있다. 나는 왼쪽 위 첫 칸을 눌렀다.

## 7. 실사 캡처로 화면 짚어보기

2026년 12월 27일 새벽에 CodeComply.AI 공식 페이지를 열었다. **누구나 눌러 보는 투어를 직접 눌러 제품 화면까지** 찍었다. 가입과 결제는 하지 않았다.

### 캡처 ① 메인 화면 — "Catch issues before they become redlines"

![캡처 1 — CodeComply.AI의 AI Compliance & Design 페이지 첫 화면. 상단 메뉴 PRODUCTS·CUSTOMERS·COMPANY·RESOURCES·LOG IN·BOOK A DEMO, 왼쪽에 「AI Compliance & Design. Catch issues before they become redlines.」 제목과 소개 문장, 「BOOK A DEMO」「EXPLORE FEATURES」 버튼, 오른쪽에 AI Plan Review 화면 예시(18 INCOMPLETE · 22 PASSED · 23 FAILED · 8 INFO, Florida Building Code(FBC) 2023, Level 3 - Four Park - Existing, Occupant Load·Accessory Occupancy 등)](assets/posts/ai-tool-explore-08-codecomply/capture-home.jpg)

직접 찍은 첫 화면이다. 오른쪽 작은 창에 살펴본 결과가 줄지어 있다. 빨간 버튼은 시연 예약과 기능 보기다.

첫 화면은 **"AI Compliance & Design. Catch issues before they become redlines."**라는 제목으로 시작한다. **「BOOK A DEMO」·「EXPLORE FEATURES」** 버튼이 있다. 오른쪽 보기 화면에는 **AI Plan Review** 결과가 떠 있다. **18 INCOMPLETE · 22 PASSED · 23 FAILED · 8 INFO**다. 덜 된 것 18개, 통과 22개, 탈락 23개, 알림 8개라는 말이다. 쓴 규칙은 **Florida Building Code(FBC) 2023**, 도면 이름은 "Level 3 - Four Park - Existing"이다. Occupant Load와 Accessory Occupancy 같은 항목도 보인다.

### 캡처 ② 작동 5단계 — 도면 업로드부터 컴플라이언스 보고서까지

![캡처 2 — CodeComply.AI 페이지의 「How AI Compliance & Design works」 절. 01 Upload your plan set, 02 Run a Readiness Check, 03 Test ideas without redrawing, 04 Resolve issues with cited answers, 05 Submit with a compliance report 다섯 단계가 가로로 나열돼 있다](assets/posts/ai-tool-explore-08-codecomply/capture-steps.jpg)

글 다섯 덩어리가 왼쪽부터 순서대로 있다. 맨 왼쪽이 도면 올리기, 맨 오른쪽이 보고서 내기다.

**"How AI Compliance & Design works."** 자리다. 01 도면 올리기 → 02 준비됐는지 보기(IBC·NFPA·ADA·FHA·지역 조례) → 03 다시 그리지 않고 시험하기 → 04 근거가 붙은 답으로 풀기(PlanChat) → 05 보고서와 함께 내기다. 아래 10절의 「기본 사용법 5단계」와 이어진다.

### 캡처 ③ 인터랙티브 투어 — 도면 위 Egress Capacity 검토 화면을 직접 열었습니다

![캡처 3 — CodeComply.AI의 AI Plan Review 인터랙티브 투어(Storylane)를 「Take the tour」로 시작한 실제 제품 화면. 상단에 Level 3 - Four Park·FL 3·Compliance·Compare·Extract Data·Export PDF, 왼쪽 도면에 붉게 표시된 계단(Exit)과 오른쪽 Compliance 패널: Egress Capacity Fail — 「Egress capacity test failed. The Egress capacity must be greater than the Occupant Load.」, Occupant Load 400 (597), Exit 1 폭 32·44 in, Clear Width 30, Factor 0.15·0.2, 200 ECC·220 ECC, Occupant Load 299 vs 200, 아래 Travel Distance·Dead End·Exit Separation 항목. 빨간 말풍선 「Identify code issues first like this Egress Capacity issue.」](assets/posts/ai-tool-explore-08-codecomply/capture-tour.jpg)

도면 가운데 빨간 칸이 문제가 있는 계단이다. 옆의 빨간 말풍선이 그것을 가리킨다. 오른쪽 창에는 사람 수와 계단 폭이 적혀 있다.

「AI Plan Review」의 **「CLICK TO EXPLORE」** 버튼을 누르면 **Storylane이라는 눌러 보는 화면**이 열린다. 「Take the tour」를 누르니 **로그인 없이 제품 화면**이 떴다.

- 위쪽에 **Level 3 - Four Park · FL 3 · Compliance · Compare · Extract Data · Export PDF**
- 왼쪽 도면에서 문제가 있는 계단(Exit)이 빨갛게 표시된다
- 오른쪽 **Compliance 창**에 **Egress Capacity(피난 용량, 한꺼번에 빠져나갈 수 있는 사람 수)가 Fail**이다: "Egress capacity test failed. The Egress capacity must be greater than the Occupant Load." 빠져나갈 수 있는 수가 안에 있는 사람 수보다 커야 한다는 말이다
- **Occupant Load 400 (597)**, Exit 1 폭 **32·44 in**, Clear Width **30**, Factor **0.15·0.2**, 200 ECC·220 ECC, Occupant Load **299 vs 200**
- 그 아래로 **Travel Distance(출구까지 걷는 거리) · Dead End(막다른 길) · Exit Separation(출구 사이의 거리)**가 이어진다
- 빨간 말풍선: **"Identify code issues first like this Egress Capacity issue."** 이런 피난 문제부터 먼저 찾으라는 말이다

다음으로 넘기면 전체 도면과 왼쪽 도구 모음(NAVIGATE·EDITOR·MARKUP·DISPLAY), Compliance·Compare 탭이 함께 보인다. **"표시(markup)가 아니라 도면을 읽어 계산한다"**는 말이 무슨 뜻인지 이 화면을 보고 알았다.

![슬라이드 8 — 직접 열어 본 인터랙티브 투어: Egress Capacity Fail 화면](assets/posts/ai-tool-explore-08-codecomply/slide-08.jpg)

앞 화면의 숫자만 옮긴 그림이다. 왼쪽이 사람 수, 오른쪽이 출구의 폭이다. 있는 사람은 299, 나갈 수 있는 사람은 200으로 읽힌다. 그래서 Fail이다.

### 캡처 ④ 요금 — 단일 사용자 라이선스 월 250달러부터

![캡처 4 — CodeComply.AI 페이지의 Pricing 절. 왼쪽 라이트 카드(LICENSE-BASED PLAN — For solo practitioners & small studios: Unlimited projects and reviews, Access to all AI design + compliance features, Collaboration with internal and external users, Streamlined setup), 오른쪽 검은 카드(ENTERPRISE PLAN — For firms & multi-project teams: Tailored onboarding and team training, Dedicated support representative, Flexible user management and permissions, Volume-based pricing built around your team). 아래에 「Single user license starts at $250/month」과 「BOOK A CALL」 버튼](assets/posts/ai-tool-explore-08-codecomply/capture-pricing.jpg)

밝은 카드가 혼자 쓰는 사람, 어두운 카드가 큰 팀이다. 값은 카드 안에 없다. 카드 아래 작은 글씨에 250달러가 적혀 있다.

「Pricing that scales with your practice.」 자리에는 카드가 두 장 있다. 왼쪽은 **라이선스 기반 플랜**(1인·소규모), 오른쪽은 **Enterprise 플랜**(여러 일을 하는 팀)이다. 그 아래에 값이 적혀 있다. **"Single user license starts at $250/month."** 한 사람이 쓰면 월 250달러부터라는 말이다. 자세한 것은 8절 표에 옮겼다.

## 8. 유료인가요, 무료인가요?

**공짜로 쓰는 방법이 없다.** 홈페이지에는 가입하고 돈을 내는 화면 대신 **「BOOK A DEMO」**(1:1 시연 예약)와 **「BOOK A CALL」** 버튼이 있다. 값은 한 사람이 쓰는 쪽의 시작 값만 나와 있다. 2026년 12월 27일 공식 페이지를 보고 적었다. 돈은 **미국 달러(USD)** 다.

| 플랜 | 가격 | 대상 | 포함 내용 |
| --- | --- | --- | --- |
| **License-based plan** | **단일 사용자 라이선스 월 $250부터** | 1인 실무자·소규모 스튜디오 | 무제한 프로젝트·검토, 모든 AI 설계·컴플라이언스 기능, 내·외부 사용자와 협업, 몇 분 안의 간단한 설정 |
| **Enterprise plan** | **홈페이지 미공개 · 볼륨 기반 견적 (도입 문의)** | 다수 프로젝트 팀 | 맞춤 온보딩·팀 교육, 전담 지원 담당자, 유연한 사용자 관리·권한, 팀 규모에 맞춘 볼륨 기반 가격 |

표를 읽을 때 알아 둘 것이다.

- **공짜로 써 보기 없음**: 누구나 보는 페이지에는 그런 안내가 없었다. 대신 **「BOOK A DEMO」**(진짜 도면으로 30분 이내 1:1로 보여 주기)와 「BOOK A CALL」이 있다
- **시연 예약**: Demo 페이지는 「AI PreCheck」·「AI Plan Review」를 관청(governments)용, 「AI Compliance & Design」을 건축·엔지니어·시공(AEC)용으로 나눈다. 돈을 받지 않고 1:1로 보여 주며 줌 링크와 확인 메일을 보내 준다
- **보안**: 페이지 아래에 "SOC 2 Type I 감사를 완료했고 SOC 2 Type II 감사를 진행 중"이라고 적혀 있다. 자료를 안전하게 지키는지 다른 곳이 살펴본 것이다
- **값과 기능은 바뀔 수 있다.** Enterprise는 값이 나와 있지 않아 "도입 문의"로 적었다

![슬라이드 9 — 요금제: 유료인가요, 무료인가요?](assets/posts/ai-tool-explore-08-codecomply/slide-09.jpg)

왼쪽은 250이라는 숫자가 있고 오른쪽은 없다. 큰 팀은 물어봐야 값을 안다.

## 9. 한국 건축법에 쓸 수 있나 — 미국 코드 전용입니다

도면에서 읽은 것도 맞아야 하고, 맞춰 본 규칙도 맞아야 한다. 미국 규칙으로 나온 결과를 우리나라 허가에 그대로 옮기면 안 된다.

답은 분명하다. **CodeComply.AI는 미국 건축 규칙만 본다.** 홈페이지가 밝힌 것은 **ICC(IBC, International Building Code. 미국에서 쓰는 건축 규칙), NFPA(미국방화협회의 소방 규칙), ADA(미국 장애인법), FHA(미국 공정주택법)** 와 **그 지역의 조례(local amendments)** 다. 투어 화면에 뜬 것도 **Florida Building Code(FBC) 2023, NFPA 70 2023, NFPA 101 2024** 등 미국 규칙이었다.

우리나라의 **건축법·주차장법·지자체 건축조례 자료는 없다.** 우리 허가를 살피는 데 그대로 쓸 수 없다.

그래도 볼 만한 것이 있다.

- **도면을 숫자로 읽어 규칙과 맞춰 보는 방법**: 안에 있는 사람 수(Occupant Load)와 빠져나갈 수 있는 수(Egress Capacity)를 도면에서 셈해 견준다. 우리 법규를 살피는 도구를 생각할 때 참고가 된다
- **근거 붙이기(citation)**: PlanChat의 모든 답에 어느 조항인지 붙인다
- **바뀐 곳 찾기(VersionVue)·도면 검색(Drawing Search)·문제 모아 두기(IssueHub)**: 설계가 자주 바뀌는 일에 맞다
- 미국 규칙을 쓰는 외국 일이 있다면 직접 살펴볼 만하다

**우리나라 허가에는 쓸 수 없다. "도면을 읽는 AI"가 어떻게 생각하고 보여 주는지 참고하면 된다.**

![슬라이드 10 — 한국 건축법에 쓸 수 있나](assets/posts/ai-tool-explore-08-codecomply/slide-10.jpg)

위쪽 칸 다섯이 볼 수 있는 규칙이다. 모두 미국 것이다. 주황 띠 아래에 우리나라 자료가 없다고 적혀 있다.

## 10. 어떻게 쓰나요? — 기본 사용법 5단계

처음 쓰는 사람이 따라 할 수 있게 공식 페이지의 다섯 걸음을 순서대로 적었다. **1단계(투어)는 내가 해 본 것, 2~5단계는 공식 페이지를 보고 적은 것**이다.

**1단계. 페이지를 열고 눌러 본다.** 주소창에 `codecomply.ai/ai-compliance-design/`을 넣는다. **「EXPLORE FEATURES」 → 기능 카드의 「CLICK TO EXPLORE」 → 「Take the tour」** 를 누르면 로그인 없이 제품 화면을 본다. 「BOOK A DEMO」로 30분 이내 1:1 시연을 예약한다.

**2단계. 도면을 올린다(Upload your plan set).** 처음 그린 그림(schematic), DD, CD, 허가용 등 어느 단계든 도면 묶음을 올린다. CodeComply가 모두 읽고 방·문·계단·사람 수를 숫자로 바꾼다.

**3단계. 준비됐는지 본다(Readiness Check).** 내기 전에 **IBC·NFPA·ADA·FHA와 그 지역의 조례**에 내 도면이 얼마나 맞는지(Passed·Failed·Incomplete·Info) 확인한다.

**4단계. 바꿔 보고 묻는다.** 다시 그리지 않고 방의 쓰임(occupancy)이나 나가는 길(egress)을 바꿔 본다. 헷갈리면 **PlanChat**에 묻고, **조항이 붙은 답**을 메모에 옮긴다.

**5단계. 보고서와 함께 낸다.** 마음에 드는 안을 고르고 **조항을 적은 보고서**를 도면과 함께 낸다. 이것은 미국 규칙이다. **우리나라 일이라면 우리 법으로 건축사가 처음부터 다시 살펴야 한다.**

![슬라이드 11 — 기본 사용법 5단계](assets/posts/ai-tool-explore-08-codecomply/slide-11.jpg)

계단을 왼쪽 아래에서 오른쪽 위로 오른다. 첫 칸은 시연 예약이다. 도면을 정말 올려 보는 것은 둘째 칸부터다.

## 11. 좋은 점과 주의할 점·한계

| 좋은 점 | 주의할 점·한계 |
| --- | --- |
| **도면을 벡터화해 데이터로 읽는다** — 방·문·계단·재실 부하·소방·전기 | **미국 코드 전용** — IBC·NFPA·ADA·FHA, 한국 건축법·조례에는 쓸 수 없다 |
| **재실 부하·피난 용량을 자동 계산** — 투어 화면에서 직접 확인 | **무료 플랜 없음** — 단일 사용자 라이선스 월 250달러부터, Enterprise 별도 |
| **근거 인용(citation)** — PlanChat의 모든 답변에 코드 인용 | 실제 검토 실행은 **데모 예약·도입 후** — 이 글에서는 투어까지만 |
| **기능 8가지 + 기능별 인터랙티브 투어** | 투어 화면의 코드도 Florida Building Code 2023 등 미국 코드 |
| **기능별 투어를 비로그인으로 공개** — 제품을 먼저 볼 수 있음 | "AI는 팀을 대체하지 않는다" — 최종 결정은 사용자의 몫 |
| **SOC 2 Type I 완료** (Type II 진행 중) | 영어 서비스, 미국 달러 결제 |

일할 때 알아 둘 것을 더 적는다.

- **"An assistant for your team, not a replacement."**: 홈페이지는 "CodeComply는 당신의 판단을 지원하며 덮어쓰지 않는다. 모든 답변에 인용이 붙고, 모든 결정은 당신의 것이다"라고 말한다. 돕는 도구이지 대신하는 도구가 아니라는 뜻이다
- **투어의 도면**: "Level 3 - Four Park"는 광고에 쓴 예시 도면이다
- **보안**: SOC 2 Type I은 끝났고 Type II는 하는 중이다 (전체 보고서는 물어봐야 한다)
- **묻는 곳**: 홈페이지 「BOOK A DEMO」·「BOOK A CALL」·Company 페이지의 Contact

**할 때 하나씩 확인할 것.** CodeComply.AI를 살펴본다면 이 일곱 가지를 본다.

- [ ] 내 일이 **미국 규칙(IBC·NFPA·ADA·FHA)** 을 쓰는 곳인지 확인했다. 우리나라는 아니다
- [ ] 그 지역의 **조례(local amendments)** 도 들어 있는지 확인했다
- [ ] 값(한 사람 월 250달러부터)과 우리 팀이 몇 명인지 따져 보았다
- [ ] 투어에서 본 기능(Readiness Checks·PlanChat·VersionVue·IssueHub)이 우리가 일하는 방법에 맞는지 확인했다
- [ ] **모든 답에 붙은 조항**을 원문에서 직접 확인했다
- [ ] 도면을 올리기 전에 **보안(SOC 2 Type I·Type II)** 을 확인했다
- [ ] 마지막 결정은 **건축사·심사하는 사람**에게 남겨 두었다

## 12. 정리 — 도면을 읽고 미국 건축 코드로 검토하는 CodeComply.AI

- CodeComply.AI는 **도면 PDF에서 방·문·계단·사람 수를 숫자로 읽고, IBC·NFPA·ADA·FHA와 지역 조례에 맞는지 살피는** 미국의 AI다
- 제품은 **AI PreCheck · AI Plan Review · AI Compliance & Design** 세 가지, 기능은 8가지(AI Plan Review·Readiness Checks·Custom Checks·PlanChat·VersionVue·Drawing Search·IssueHub·Collaboration Tools)다
- **공짜로 쓸 수 없다**: 한 사람 **월 250달러부터**, Enterprise는 쓰는 만큼 값을 묻는다. 시작하려면 **Book a Demo**
- **로그인 없이 직접 해 본 것**: **눌러 보는 투어**로 도면 위 **Egress Capacity Fail**(Occupant Load 400 (597), Exit 1 폭 32·44 in, Clear Width 30) 화면까지 보았다
- **미국 규칙만 본다**: 우리나라 건축법·조례 자료가 없다. 우리 허가는 건축사와 관청이 확인한다

빨갛게 켜진 계단은 우리 도면이 아니었다. 우리 도면을 올려도 우리 법으로 봐 주지는 않는다. 그래도 AI가 도면을 숫자로 읽는 모습은 눈으로 보았다. 이것으로 2부 **법규검토** 네 편(⑤ 아키박스 · ⑥ ALRIS · ⑦ 로키텍트 · ⑧ CodeComply.AI)이 끝났다. ⑨편부터는 3부다.

![슬라이드 12 — 정리: 숫자로 보는 CodeComply.AI](assets/posts/ai-tool-explore-08-codecomply/slide-12.jpg)

왼쪽 위가 값, 왼쪽 아래가 기능 8가지와 순서 5가지다. 오른쪽 아래에는 미국 규칙만 본다고 적혀 있다.

함께 읽을 글: [건축AI 도구 탐구 ⑤ 아키박스(ARCHBOX) — 지자체 조례까지 대조하는 건축 실무 포털](/posts/ai-tool-explore-05-archbox/) · [건축AI 도구 탐구 ⑥ ALRIS(알리스) — 건축 법령을 묻고 근거를 각주로 남기는 AI](/posts/ai-tool-explore-06-alris/) · [건축AI 도구 탐구 ⑦ 로키텍트(LAWCHITECT) — 내 프로젝트에 적용되는 건축 법규를 선별하는 AI](/posts/ai-tool-explore-07-lawchitect/)
