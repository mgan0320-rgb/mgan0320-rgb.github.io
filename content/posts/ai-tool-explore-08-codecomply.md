---
title: [건축AI 도구 탐구 ⑧] CodeComply.AI — 도면을 읽고 미국 건축 코드로 검토하는 AI
date: 2026-12-27
order: 79
category: AI·자동화
sub_category: 건축AI 도구 탐구
tags: 건축AI, 건축AI 도구 탐구, CodeComply, 코드컴플라이, AIPlanReview, PlanChat, EgressCapacity, IBC, NFPA, ADA, FHA, 미국건축코드, 도면검토, 컴플라이언스
summary: 건축 AI 도구 22개를 하나씩 직접 열어 보는 연재 ⑧편. CodeComply.AI는 도면 PDF를 벡터화해 방·문·계단·재실 부하를 구조화된 데이터로 읽고, IBC·NFPA·ADA·FHA와 지역 조례로 검토하는 미국의 AI 컴플라이언스 서비스입니다. 비로그인으로 직접 열어 본 공개 인터랙티브 투어(Egress Capacity Fail 화면)를 포함한 실사 캡처 4장과 함께, 무료 플랜 없음·단일 사용자 라이선스 월 250달러부터, 한국 건축법에는 쓸 수 없는 이유, 기본 사용법 5단계를 쉽게 정리했습니다.
cover: assets/posts/ai-tool-explore-08-codecomply/cover.jpg
cover_alt: 건축AI 도구 탐구 ⑧ CodeComply.AI — 도면을 읽고 미국 건축 코드로 검토하는 AI 표지
slug: ai-tool-explore-08-codecomply
---

안녕하세요, 미지안 건축사사무소입니다.

건축 AI 도구 스물두 개를 하나씩 직접 열어 보고 "자세히, 천천히, 쉽게" 풀어 보는 연재 **「건축AI 도구 탐구」**의 ⑧편은 **CodeComply.AI(코드컴플라이)**입니다.

CodeComply.AI 첫 화면의 문장은 이렇습니다.

> **"AI Compliance & Design. Catch issues before they become redlines."**
> **"AI 컴플라이언스와 설계. 지적(레드라인)이 되기 전에 문제를 잡으세요."**

2026년 12월 27일 CodeComply.AI 공식 홈페이지(codecomply.ai/ai-compliance-design/) 첫 화면에 적혀 있던 말입니다.

이 시리즈는 세 부분으로 씁니다. **① 쉬운 설명 → ② 실사 캡처로 화면 짚어보기 → ③ 제미나이(NotebookLM) 슬라이드.** ①~㉒편 모두 이 순서를 지킵니다. 2부 **법규검토**의 마지막 편인 ⑧편 CodeComply.AI는 **미국 건축 코드(IBC·NFPA·ADA·FHA) 전용**이라 한국 인허가에는 그대로 쓸 수 없다는 점을 먼저 밝히는 편입니다. 다만 **로그인 없이 공개된 인터랙티브 투어**로 실제 제품 화면(도면 위 Egress Capacity 검토)을 직접 눌러 볼 수 있었습니다.

> **근거 안내.** 이 글은 2026-12-27 02:46~02:48(KST) 무렵 브라우저로 직접 연 CodeComply.AI 공식 페이지(AI Compliance & Design), About(회사 소개), Demo(데모 예약) 페이지와 **공개 인터랙티브 투어(Storylane)** 를 근거로 썼습니다. 투어에서는 **「Take the tour」를 눌러 실제 제품 화면(Level 3 - Four Park 도면의 Compliance 탭)까지** 직접 열어 보았습니다. 계정 가입·결제·데모 예약은 하지 않았으므로 실제 도면 업로드와 검토 실행은 하지 못했고, 그 범위는 본문에 밝혀 두었습니다. 가격·기능은 바뀔 수 있어 도입 전 공식 페이지를 다시 확인하시길 권합니다.

![표지 — 건축AI 도구 탐구 ⑧편 CodeComply.AI — 도면을 읽고 미국 건축 코드로 검토하는 AI](assets/posts/ai-tool-explore-08-codecomply/cover.jpg)

![슬라이드 1 — 건축AI 도구 탐구 ⑧ CodeComply.AI](assets/posts/ai-tool-explore-08-codecomply/slide-01.jpg)

## 1. 한눈에 보는 CodeComply.AI

먼저 CodeComply.AI를 한 장의 표로 정리했습니다.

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

## 2. CodeComply.AI는 무엇인가 — 도면을 읽는 AI

쉽게 말하면 **"도면 PDF를 '글을 읽는 문서'가 아니라 '데이터'로 바꿔서, 미국 건축 코드에 맞는지 자동으로 검토하는 AI"** 입니다.

홈페이지는 이 제품을 이렇게 소개합니다. "CodeComply는 당신의 도면 세트를 **살아 있는 코드 인식(code-aware) 작업 공간**으로 바꿉니다 — 관할( jurisdictional) 맞춤 검토를 돌리고, 설계 대안을 시험하고, 인용이 붙은 문서를 같은 도구로 만들 수 있습니다."

회사 소개(About)에 따르면 CodeComply.AI는 **미국 플로리다 최대의 건축 코드 컴플라이언스 회사 SLS(현 SOCOTEC)** 와 **플로리다 최대 건설사 Coastal Construction** 에서 분사한 회사로, 건축가·코드 컨설턴트·심사자 출신들이 만들었습니다. 제품은 세 가지입니다.

- **AI PreCheck** — 시행청(building department)과 신청자용. 신청자가 정식 심사 전에 도면의 누락·불일치를 점검
- **AI Plan Review** — 시행청·심사자용. 심사관이 코드 이슈를 더 빨리, 더 일관되게 찾도록 지원
- **AI Compliance & Design** — 건축가·엔지니어용. 설계 단계에서 ICC·NFPA·ADA 요건에 맞는지 시험

이 글에서 다루는 **AI Compliance & Design** 페이지가 건축사·엔지니어가 쓰는 제품입니다. 회사 소개에는 공동창업자 **Patrick Hughes**(President & Co-Founder), **Michael Sheehan**, **Patrick E. Murphy** 등 팀이 소개돼 있습니다.

![슬라이드 3 — CodeComply.AI는 무엇인가](assets/posts/ai-tool-explore-08-codecomply/slide-03.jpg)

## 3. 문제 제기 — 홈페이지가 인용한 숫자

홈페이지는 "Code questions don't wait for submittal. Your answers shouldn't either."(코드 질문은 제출을 기다려 주지 않습니다. 답도 그래서는 안 됩니다)라며, 미국 인허가의 현실을 네 개의 숫자로 보여 줍니다. **출처는 홈페이지가 직접 밝힌 McKinsey·ITPro의 인용 수치**입니다.

| 숫자 | 홈페이지 설명 | 출처 표기 |
| --- | --- | --- |
| **80%** | 신청자의 80%가 도면을 **3회 이상** 다시 제출 | McKinsey & Company |
| **10~15%** | 프로젝트 비용의 10~15%가 **설계·조정 오류**에서 발생 | ITPro |
| **약 1%** | 지난 20년간 **건설 생산성 연간 증가율** | McKinsey Global Institute |
| **약 50%** | 오스틴(Austin)의 인허가 현대화 이후 **심사 시간 단축** | McKinsey & Company |

홈페이지의 주장은 이렇습니다. "해법은 더 많은 레드라인이 아니라, 도면이 사무실을 떠나기 전에 문제를 잡고 대안을 탐색하는 것이다."

![슬라이드 4 — 문제 제기: 공식 홈페이지 인용 수치](assets/posts/ai-tool-explore-08-codecomply/slide-04.jpg)

## 4. "Bluebeam은 표시하고, CodeComply는 읽는다"

이 문장이 CodeComply.AI의 특징을 가장 잘 요약합니다. **Bluebeam**은 미국에서 널리 쓰는 PDF 도면 표시(markup) 프로그램인데, CodeComply는 "표시"가 아니라 **"읽는다"**고 말합니다.

- **도면을 몇 초 만에 벡터화** — 납작한 PDF를 페이지 위의 표시가 아니라 **구조화된 건물 데이터**로 바꿉니다
- **구조화된 건물 데이터** — 방(rooms), 문, 계단, **재실 부하(Occupant Load, 방에 있는 사람 수 기준)**, 소방, 전기 — 측정·정리된 데이터
- **수동 측정 없음** — 눈금(scale)만 맞추면 면적·폭·개수가 자동 계산
- **테스트 전에 문제 표시** — 도면 자체의 공백·모호함을 어떤 컴플라이언스 검사가 돌기 훨씬 전에 경고

(이 절에는 "Video coming soon!"이라는 영상 자리표시가 있었습니다.)

![슬라이드 5 — Bluebeam은 표시하고, CodeComply는 읽는다](assets/posts/ai-tool-explore-08-codecomply/slide-05.jpg)

## 5. 작동 5단계 — AI Compliance & Design은 이렇게 돌아갑니다

홈페이지는 "How AI Compliance & Design works" 절에서 다섯 단계를 제시합니다.

1. **Upload your plan set** — 개략도(schematic), DD, CD, 인허가용 등 **어느 단계든, 어느 건물 유형이든** 도면 세트를 올리면 CodeComply가 전체 세트를 읽기 시작
2. **Run a Readiness Check** — 제출 전에 **IBC, NFPA, ADA, FHA와 관할 지역 조례(local amendments)** 대비 내 도면이 어디까지 와 있는지 확인
3. **Test ideas without redrawing** — 용도(occupancy)를 바꾸고, 용도를 맞바꾸고, 출입구(egress) 변경을 시험해 컴플라이언스 영향을 실시간 확인
4. **Resolve issues with cited answers** — **PlanChat**으로 해석을 연구하고, 대안을 검증하고, 적합한 경로를 탐색 — **모든 답변에 인용(citation)** 이 붙음
5. **Submit with a compliance report** — 심사자에게 **코드 인용 보고서**를 도면과 함께 제출. 돌발 상황과 재제출을 줄이고 승인을 빠르게

![슬라이드 6 — 작동 5단계](assets/posts/ai-tool-explore-08-codecomply/slide-06.jpg)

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

홈페이지는 "Everything your design workflow needs. Nothing it doesn't."라며 **기능마다 짧은 인터랙티브 투어**를 붙여 두었습니다. 제가 직접 열어 본 것은 첫 번째 **AI Plan Review 투어**입니다.

![슬라이드 7 — 기능 8가지](assets/posts/ai-tool-explore-08-codecomply/slide-07.jpg)

## 7. 실사 캡처로 화면 짚어보기

2026년 12월 27일 새벽에 브라우저로 CodeComply.AI 공식 페이지를 열고, **공개 인터랙티브 투어를 직접 클릭해 제품 화면까지** 캡처했습니다. 계정 가입과 결제는 하지 않았습니다.

### 캡처 ① 메인 화면 — "Catch issues before they become redlines"

![캡처 1 — CodeComply.AI의 AI Compliance & Design 페이지 첫 화면. 상단 메뉴 PRODUCTS·CUSTOMERS·COMPANY·RESOURCES·LOG IN·BOOK A DEMO, 왼쪽에 「AI Compliance & Design. Catch issues before they become redlines.」 제목과 소개 문장, 「BOOK A DEMO」「EXPLORE FEATURES」 버튼, 오른쪽에 AI Plan Review 화면 예시(18 INCOMPLETE · 22 PASSED · 23 FAILED · 8 INFO, Florida Building Code(FBC) 2023, Level 3 - Four Park - Existing, Occupant Load·Accessory Occupancy 등)](assets/posts/ai-tool-explore-08-codecomply/capture-home.jpg)

첫 화면은 **"AI Compliance & Design. Catch issues before they become redlines."**라는 제목과 소개 문장, **「BOOK A DEMO」·「EXPLORE FEATURES」** 버튼으로 시작합니다. 오른쪽 화면 예시에는 **AI Plan Review** 결과 패널이 떠 있습니다 — **18 INCOMPLETE · 22 PASSED · 23 FAILED · 8 INFO**, 코드 표시로 **Florida Building Code(FBC) 2023**, 도면 이름 "Level 3 - Four Park - Existing", 항목으로 Occupant Load·Accessory Occupancy 등이 보입니다.

### 캡처 ② 작동 5단계 — 도면 업로드부터 컴플라이언스 보고서까지

![캡처 2 — CodeComply.AI 페이지의 「How AI Compliance & Design works」 절. 01 Upload your plan set, 02 Run a Readiness Check, 03 Test ideas without redrawing, 04 Resolve issues with cited answers, 05 Submit with a compliance report 다섯 단계가 가로로 나열돼 있다](assets/posts/ai-tool-explore-08-codecomply/capture-steps.jpg)

**"How AI Compliance & Design works."** 절입니다. 01 도면 세트 업로드 → 02 Readiness Check(IBC·NFPA·ADA·FHA·지역 조례) → 03 다시 그리지 않고 아이디어 시험 → 04 인용이 붙은 답변으로 해결(PlanChat) → 05 컴플라이언스 보고서로 제출. 이 다섯 단계가 아래 10절의 「기본 사용법 5단계」와 그대로 이어집니다.

### 캡처 ③ 인터랙티브 투어 — 도면 위 Egress Capacity 검토 화면을 직접 열었습니다

![캡처 3 — CodeComply.AI의 AI Plan Review 인터랙티브 투어(Storylane)를 「Take the tour」로 시작한 실제 제품 화면. 상단에 Level 3 - Four Park·FL 3·Compliance·Compare·Extract Data·Export PDF, 왼쪽 도면에 붉게 표시된 계단(Exit)과 오른쪽 Compliance 패널: Egress Capacity Fail — 「Egress capacity test failed. The Egress capacity must be greater than the Occupant Load.」, Occupant Load 400 (597), Exit 1 폭 32·44 in, Clear Width 30, Factor 0.15·0.2, 200 ECC·220 ECC, Occupant Load 299 vs 200, 아래 Travel Distance·Dead End·Exit Separation 항목. 빨간 말풍선 「Identify code issues first like this Egress Capacity issue.」](assets/posts/ai-tool-explore-08-codecomply/capture-tour.jpg)

「AI Plan Review」 기능의 **「CLICK TO EXPLORE」** 버튼을 누르면 **Storylane 인터랙티브 투어**가 열립니다. 「Take the tour」를 누르자 **로그인 없이 실제 제품 화면**이 떴습니다.

- 상단에 **Level 3 - Four Park · FL 3 · Compliance · Compare · Extract Data · Export PDF**
- 왼쪽 도면에서 문제가 있는 계단(Exit)이 붉게 표시
- 오른쪽 **Compliance 패널**에 **Egress Capacity(피난 용량) — Fail**: "Egress capacity test failed. The Egress capacity must be greater than the Occupant Load."(피난 용량이 재실 부하보다 커야 합니다)
- **Occupant Load 400 (597)**, Exit 1 폭 **32·44 in**, Clear Width **30**, Factor **0.15·0.2**, 200 ECC·220 ECC, Occupant Load **299 vs 200**
- 그 아래로 **Travel Distance(보행 거리) · Dead End(막다른 길) · Exit Separation(출입구 간격)** 항목이 줄줄이 표시
- 빨간 말풍선: **"Identify code issues first like this Egress Capacity issue."**(이런 피난 용량 이슈부터 코드 문제를 먼저 찾으세요)

투어의 다음 단계로 넘어가면 전체 도면 화면과 왼쪽 도구 모음(NAVIGATE·EDITOR·MARKUP·DISPLAY), Compliance·Compare 탭이 함께 보입니다. **"표시(markup)가 아니라 도면을 읽어 계산한다"**는 회사의 주장이 이 화면 하나로 이해됩니다.

![슬라이드 8 — 직접 열어 본 인터랙티브 투어: Egress Capacity Fail 화면](assets/posts/ai-tool-explore-08-codecomply/slide-08.jpg)

### 캡처 ④ 요금 — 단일 사용자 라이선스 월 250달러부터

![캡처 4 — CodeComply.AI 페이지의 Pricing 절. 왼쪽 라이트 카드(LICENSE-BASED PLAN — For solo practitioners & small studios: Unlimited projects and reviews, Access to all AI design + compliance features, Collaboration with internal and external users, Streamlined setup), 오른쪽 검은 카드(ENTERPRISE PLAN — For firms & multi-project teams: Tailored onboarding and team training, Dedicated support representative, Flexible user management and permissions, Volume-based pricing built around your team). 아래에 「Single user license starts at $250/month」과 「BOOK A CALL」 버튼](assets/posts/ai-tool-explore-08-codecomply/capture-pricing.jpg)

「Pricing that scales with your practice.」 절에는 카드 두 장이 있습니다. 왼쪽은 **라이선스 기반 플랜**(1인·소규모), 오른쪽은 **Enterprise 플랜**(다수 프로젝트 팀). 카드 아래 문장이 가격을 말해 줍니다 — **"Single user license starts at $250/month."** (단일 사용자 라이선스는 월 250달러부터). 자세한 내용은 아래 8절 표에 옮겼습니다.

## 8. 유료인가요, 무료인가요?

결론부터 말하면 **무료 플랜이 없습니다.** 홈페이지에는 가입·결제 화면 대신 **「BOOK A DEMO」**(1:1 데모 예약)와 **「BOOK A CALL」** 버튼이 있고, 가격은 라이선스 기반 플랜의 시작가만 공개돼 있습니다. 2026년 12월 27일 공식 페이지 기준, 통화는 **미국 달러(USD)** 입니다.

| 플랜 | 가격 | 대상 | 포함 내용 |
| --- | --- | --- | --- |
| **License-based plan** | **단일 사용자 라이선스 월 $250부터** | 1인 실무자·소규모 스튜디오 | 무제한 프로젝트·검토, 모든 AI 설계·컴플라이언스 기능, 내·외부 사용자와 협업, 몇 분 안의 간단한 설정 |
| **Enterprise plan** | **홈페이지 미공개 · 볼륨 기반 견적 (도입 문의)** | 다수 프로젝트 팀 | 맞춤 온보딩·팀 교육, 전담 지원 담당자, 유연한 사용자 관리·권한, 팀 규모에 맞춘 볼륨 기반 가격 |

읽는 데 필요한 몇 가지를 덧붙입니다.

- **무료 체험 없음** — 공개 페이지에는 무료 플랜·무료 체험 안내가 보이지 않았습니다. 대신 **「BOOK A DEMO」**(실 도면 세트로 30분 이내 1:1 시연)와 「BOOK A CALL」이 있습니다
- **데모 예약** — Demo 페이지에서 「AI PreCheck」·「AI Plan Review」는 시행청(governments)용, 「AI Compliance & Design」은 AEC 전문가용으로 안내하며, 무료 1:1 워크스루에 줌 링크와 확인 메일을 보내 줍니다
- **보안** — "SOC 2 Type I 감사를 완료했고 SOC 2 Type II 감사를 진행 중"이라고 페이지 하단에 밝힙니다
- **가격·구성은 바뀔 수 있습니다.** Enterprise 가격은 공개되지 않아 "도입 문의"로 적어 둡니다

![슬라이드 9 — 요금제: 유료인가요, 무료인가요?](assets/posts/ai-tool-explore-08-codecomply/slide-09.jpg)

## 9. 한국 건축법에 쓸 수 있나 — 미국 코드 전용입니다

이 질문에 대한 답은 분명합니다. **CodeComply.AI는 미국 건축 코드 전용**입니다. 홈페이지가 밝히는 코드 범위는 **ICC(IBC, International Building Code — 미국 국제건축법), NFPA(미국방화협회 소방 코드), ADA(미국 장애인법), FHA(미국 공정주택법)** 와 **관할 지역 조례(local amendments)** 입니다. 투어 화면에 뜬 코드 목록도 **Florida Building Code(FBC) 2023, NFPA 70 2023, NFPA 101 2024** 등 미국 코드였습니다.

한국의 **건축법·주차장법·지자체 건축조례 데이터는 없습니다.** 국내 인허가 검토에는 그대로 쓸 수 없습니다.

그런데도 한국 건축사에게 읽어 볼 가치가 있는 부분이 있습니다.

- **"도면을 데이터로 읽어 코드와 대조한다"는 접근** — 재실 부하(Occupant Load)와 피난 용량(Egress Capacity)을 도면에서 자동 계산해 비교하는 화면 구성은 국내 법규 검토 도구를 생각할 때 좋은 참고가 됩니다
- **근거 인용(citation)** — PlanChat의 모든 답변에 코드 조항 인용을 붙이는 방식
- **리비전 비교(VersionVue)·도면 검색(Drawing Search)·이슈 관리(IssueHub)** — 설계 변경이 잦은 실무 흐름
- 미국·캐나다 등 해외 프로젝트(미국 코드 적용 현장)가 있다면 직접 검토할 가치가 있습니다

**결론: 국내 인허가에는 쓸 수 없고, "도면을 읽는 AI"의 사고방식과 화면을 참고하는 수준**으로 이해하시길 권합니다.

![슬라이드 10 — 한국 건축법에 쓸 수 있나](assets/posts/ai-tool-explore-08-codecomply/slide-10.jpg)

## 10. 어떻게 쓰나요? — 기본 사용법 5단계

처음 들어간 건축사·일반 사용자가 그대로 따라 할 수 있도록, 공식 페이지의 5단계를 화면 순서대로 정리했습니다. **1단계(투어)는 직접 해 본 범위, 2~5단계는 공식 페이지 기준**입니다.

**1단계 — 페이지 열기와 투어.** 주소창에 `codecomply.ai/ai-compliance-design/`을 입력합니다. 먼저 **「EXPLORE FEATURES」 → 기능 카드의 「CLICK TO EXPLORE」 → 「Take the tour」** 로 로그인 없이 제품 화면을 볼 수 있습니다. 「BOOK A DEMO」로 30분 이내 1:1 시연을 예약합니다.

**2단계 — 도면 세트 업로드(Upload your plan set).** 개략도(schematic), DD, CD, 인허가용 등 어느 단계든 도면 세트를 올립니다. CodeComply가 전체 세트를 읽고 방·문·계단·재실 부하를 구조화된 데이터로 바꿉니다.

**3단계 — Readiness Check.** 제출 전에 **IBC·NFPA·ADA·FHA와 관할 지역 조례**를 기준으로 내 도면이 어디까지 와 있는지(Passed·Failed·Incomplete·Info) 확인합니다.

**4단계 — 아이디어 시험과 PlanChat.** 다시 그리지 않고 용도(occupancy)·용도 변경·출입구(egress) 변경의 영향을 실시간으로 시험합니다. 해석이 애매하면 **PlanChat**으로 물어보고, **인용이 붙은 답변**을 메모에 옮깁니다.

**5단계 — 컴플라이언스 보고서로 제출.** 마음에 드는 안을 고르고 **코드 인용 보고서**를 도면과 함께 심사자에게 제출합니다. 다만 미국 코드 기준이므로, **국내 프로젝트라면 이 과정을 국내 법규와 건축사 검토로 다시 해야 합니다.**

![슬라이드 11 — 기본 사용법 5단계](assets/posts/ai-tool-explore-08-codecomply/slide-11.jpg)

## 11. 좋은 점과 주의할 점·한계

| 좋은 점 | 주의할 점·한계 |
| --- | --- |
| **도면을 벡터화해 데이터로 읽는다** — 방·문·계단·재실 부하·소방·전기 | **미국 코드 전용** — IBC·NFPA·ADA·FHA, 한국 건축법·조례에는 쓸 수 없다 |
| **재실 부하·피난 용량을 자동 계산** — 투어 화면에서 직접 확인 | **무료 플랜 없음** — 단일 사용자 라이선스 월 250달러부터, Enterprise 별도 |
| **근거 인용(citation)** — PlanChat의 모든 답변에 코드 인용 | 실제 검토 실행은 **데모 예약·도입 후** — 이 글에서는 투어까지만 |
| **기능 8가지 + 기능별 인터랙티브 투어** | 투어 화면의 코드도 Florida Building Code 2023 등 미국 코드 |
| **기능별 투어를 비로그인으로 공개** — 제품을 먼저 볼 수 있음 | "AI는 팀을 대체하지 않는다" — 최종 결정은 사용자의 몫 |
| **SOC 2 Type I 완료** (Type II 진행 중) | 영어 서비스, 미국 달러 결제 |

그 밖에 실무에서 알아 둘 것을 몇 가지 더 적습니다.

- **"An assistant for your team, not a replacement."** — 홈페이지는 "CodeComply는 당신의 판단을 지원하며 덮어쓰지 않습니다. 모든 답변에 인용이 붙고, 모든 결정은 당신의 것입니다"라고 밝힙니다
- **기능 투어의 예시 도면** — "Level 3 - Four Park"는 홍보용 예시 도면입니다
- **보안 인증** — SOC 2 Type I 감사 완료, Type II 진행 중 (전체 보안 보고서는 문의)
- **문의** — 홈페이지 「BOOK A DEMO」·「BOOK A CALL」·Company 페이지의 Contact

**실무 체크리스트** — CodeComply.AI를 검토한다면, 다음 일곱 가지를 그대로 확인하시길 권합니다.

- [ ] 프로젝트가 **미국 코드(IBC·NFPA·ADA·FHA)** 적용 현장인지 확인했다 — 한국은 해당 없음
- [ ] 관할 지역의 **local amendments(지역 조례)** 가 반영되는지 확인했다
- [ ] 라이선스 비용(단일 사용자 월 250달러부터)과 팀 규모를 따져 봤다
- [ ] 투어에서 본 기능(Readiness Checks·PlanChat·VersionVue·IssueHub)이 우리 업무 흐름에 맞는지 확인했다
- [ ] **모든 답변의 인용**을 해당 코드 원문에서 직접 확인했다
- [ ] 도면 업로드 전 **보안(SOC 2 Type I·Type II)** 조건을 확인했다
- [ ] 최종 제출 판단은 **건축사·심사자**의 확인으로 남겨 두었다

## 12. 정리 — 도면을 읽고 미국 건축 코드로 검토하는 CodeComply.AI

- CodeComply.AI는 **도면 PDF를 벡터화해 방·문·계단·재실 부하를 구조화된 데이터로 읽고, IBC·NFPA·ADA·FHA와 지역 조례로 검토하는** 미국의 AI 컴플라이언스 서비스입니다
- 제품은 **AI PreCheck · AI Plan Review · AI Compliance & Design** 세 가지, 기능은 8가지(AI Plan Review·Readiness Checks·Custom Checks·PlanChat·VersionVue·Drawing Search·IssueHub·Collaboration Tools)
- **무료 플랜 없음** — 단일 사용자 라이선스 **월 250달러부터**, Enterprise는 볼륨 기반 견적. 도입은 **Book a Demo**
- **비로그인으로 직접 해 본 것** — 공개 **인터랙티브 투어**로 도면 위 **Egress Capacity Fail**(Occupant Load 400 (597), Exit 1 폭 32·44 in, Clear Width 30) 화면까지 확인
- **미국 코드 전용** — 한국 건축법·조례 데이터 없음. 국내 인허가는 건축사·행정청 확인으로

이것으로 2부 **법규검토** 네 편(⑤ 아키박스 · ⑥ ALRIS · ⑦ 로키텍트 · ⑧ CodeComply.AI)이 끝났습니다. ⑨편부터는 3부로 넘어가 새 도구를 같은 형식으로 열어 보겠습니다.

![슬라이드 12 — 정리: 숫자로 보는 CodeComply.AI](assets/posts/ai-tool-explore-08-codecomply/slide-12.jpg)

관련 글: [건축AI 도구 탐구 ⑤ 아키박스(ARCHBOX) — 지자체 조례까지 대조하는 건축 실무 포털](/posts/ai-tool-explore-05-archbox/) · [건축AI 도구 탐구 ⑥ ALRIS(알리스) — 건축 법령을 묻고 근거를 각주로 남기는 AI](/posts/ai-tool-explore-06-alris/) · [건축AI 도구 탐구 ⑦ 로키텍트(LAWCHITECT) — 내 프로젝트에 적용되는 건축 법규를 선별하는 AI](/posts/ai-tool-explore-07-lawchitect/)
