---
title: [건축AI 도구 탐구 ④] Archistar — 호주 땅의 규제·위험·수익성과 생성 설계를 한 화면에
date: 2026-12-27
order: 75
category: AI 건축·업무 활용
sub_category: 피클 실무
tags: 건축AI, 건축AI 도구 탐구, Archistar, 아키스타, 사업성검토, 생성설계, AIPreCheck, 호주부동산, 해외건축AI, 도면검토
summary: 건축 AI 도구 22개를 하나씩 직접 열어 보는 연재 ④편. Archistar는 호주 전역 필지의 조닝·위험·사업성·수익률을 한 화면에 보여 주고 코드를 반영한 개념 설계를 생성하는 호주 시드니의 부동산 AI 플랫폼입니다. 비로그인으로 공개된 공식 홈페이지·제품·요금 페이지를 직접 눌러 본 실사 캡처 4장과 함께, 유료·무료 구분(Free부터, Basic A$95/월)과 기본 사용법 5단계를 쉽게 정리했습니다.
cover: assets/posts/ai-tool-explore-04-archistar/cover.jpg
cover_alt: [건축AI 도구 탐구 ④] Archistar — 호주 땅의 규제·위험·수익성과 생성 설계를 한 화면에 표지
slug: ai-tool-explore-04-archistar
---

안녕하세요, 미지안 건축사사무소입니다.

건축 AI 도구 스물두 개를 하나씩 직접 열어 보고 "자세히, 천천히, 쉽게" 풀어 보는 연재 **「건축AI 도구 탐구」**의 ④편은 **Archistar(아키스타)**입니다.

Archistar 첫 화면의 문장은 이렇습니다.

> **"Identify site opportunity & feasibility anywhere in Australia"**
> **"호주 어디든, 필지의 기회와 사업성을 찾아내십시오."**

"호주 어디든 필지의 개발 잠재력, 가치, 위험을 확인하고 AI로 3D 개념 설계를 생성하세요." — 2026년 12월 27일 Archistar 공식 홈페이지(archistar.ai) 첫 화면에 적혀 있던 말입니다.

이 시리즈는 세 부분으로 씁니다. **① 쉬운 설명 → ② 실사 캡처로 화면 짚어보기 → ③ 제미나이(NotebookLM) 슬라이드.** ①~㉒편 모두 이 순서를 지킵니다. ①편 랜드북(규칙·근거), ②편 밸류맵(실거래·가격), ③편 TestFit(배치·규모·수익)에 이어, ④편 Archistar는 **'호주 필지의 규제·위험·사업성과 생성 설계를 한 화면에 담은'** 도구입니다. 그리고 이 시리즈에서 처음으로 **호주 전용 데이터**라 한국에는 적용할 수 없다는 점을 분명히 밝히는 편이기도 합니다.

> **근거 안내.** 이 글은 2026-12-27 01:35~01:55(KST) 무렵 브라우저로 직접 연 Archistar 공식 홈페이지(archistar.ai), Property Platform 제품 페이지, 요금 페이지(pricing), 회사 소개(Our Story), 무료 가입 화면(signup)과 FAQ를 근거로 썼습니다. 요금 페이지는 연간 결제·월간 결제를 직접 전환해 보고, FAQ의 무료 계정 항목도 펼쳐 확인했습니다. 무료 계정·유료 계정 가입과 결제는 하지 않았으므로 지도·필지 검색·사업성 계산·생성 설계 등 **계정 안의 기능은 확인하지 못했고**, 그 범위는 본문에 밝혀 두었습니다. 가격·기능은 바뀔 수 있어 결제 전 공식 페이지를 다시 확인하시길 권합니다.

![표지 — 건축AI 도구 탐구 ④편 Archistar — 호주 땅의 규제·위험·수익성과 생성 설계를 한 화면에](assets/posts/ai-tool-explore-04-archistar/cover.jpg)

![슬라이드 1 — 건축AI 도구 탐구 ④ Archistar](assets/posts/ai-tool-explore-04-archistar/slide-01.jpg)

## 1. 한눈에 보는 Archistar

먼저 Archistar를 한 장의 표로 정리했습니다.

| 항목 | 내용 |
| --- | --- |
| 이름 | Archistar (아키스타) — Archistar Pty Ltd |
| 운영 | 호주 시드니 · 캐나다 밴쿠버 |
| 설립 | 2010년 Dr Benjamin Coorey (교육 포털 Archistar Academy로 출발), 2018년 Property Platform 출시 |
| 분야 | 부동산 조사, 사업성·수익률 계산, 위험 분석, 생성 설계, AI 도면 검토(AI PreCheck) |
| 언어 | 영어 |
| 요금 | 무료(Free) · Basic A$95/월 · Professional A$345/월 · National A$595/월 (호주 달러·GST 포함, 연 결제 할인) |
| 무료 범위 | 이메일로 계정을 만든 뒤 대지 2,000㎡ 미만에서 기본 요약·조닝·3D·위험 레이어·3D 생성 설계 (보고서 다운로드·CAD 내보내기는 미포함) |
| 로그인 | 이메일 계정 (archistar.ai/signup), 신용카드 불필요 |
| 사이트 | https://www.archistar.ai/ |
| 확인일 | 2026-12-27 (KST) |

![슬라이드 2 — 한눈에 보는 Archistar](assets/posts/ai-tool-explore-04-archistar/slide-02.jpg)

## 2. Archistar는 무엇인가 — 호주 필지의 규제·위험·수익성을 한눈에

쉽게 말하면 **호주 땅을 하나 찍으면, 그 땅에 걸린 규제와 위험, 값어치와 수익성, 그리고 지을 수 있는 건물 모양까지 한 화면에 보여 주는 도구**입니다.

홈페이지는 "중단된 도구들을 오가며 며칠을 쓰고, 사업성을 손으로 하나씩 계산하고, 설계 선택지는 유료 시간에 묶여 있다"는 **옛 방식**과, "25,000개 이상의 데이터 소스를 한 화면으로 보고, 몇 초 안에 사업성·수익률·가치를 계산하고, 몇 분 안에 수백 개의 개념 설계를 만든다"는 **Archistar 방식**을 나란히 비교해 소개합니다.

회사는 2010년 **Dr Benjamin Coorey**(건축·생성 설계 전공 박사)가 세운 교육 포털 **Archistar Academy**(건축·생성 설계를 가르치는 온라인 강의)에서 출발했습니다. 그 강의 경험이 대학 연구 프로젝트로 이어져, **2018년 Property Platform**이 나왔습니다. 2022년에는 미건축 개발사업을 3D로 홍보하는 **Snaploader**를 인수했고, 지금은 지자체·인증기관의 도면 검토를 돕는 **AI PreCheck**(구 eCheck)를 함께 운영합니다. 호주 시드니(388 George Street)와 캐나다 밴쿠버(1090 Homer St)에 사무실이 있습니다.

홈페이지가 밝히는 규모는 이렇습니다. **25,000개 이상 데이터 소스**, **연 850,000건 사업성 평가**, **연 1,100만 건 설계 생성**, **130,000명 이상 개인·1,000여 부동산 기업·30개 이상 지방정부** 사용. 데이터 파트너로 Nearmap(항공사진), Domain, Cotality, Cordell 등을 내세웁니다.

한 가지는 여기서 분명히 해 둡니다. Archistar의 Property Platform은 **호주 데이터 전용**입니다(요금 페이지 첫머리에 "Property Platform: currently Australia datasets only"라고 적혀 있습니다). AI PreCheck는 호주·캐나다·미국에서 운영됩니다. **한국 필지·건축법·조례 데이터는 없습니다.**

![슬라이드 3 — Archistar는 무엇인가](assets/posts/ai-tool-explore-04-archistar/slide-03.jpg)

## 3. 핵심 기능 다섯 가지 — 쉽게 풀어보기

### ① 필지 요약 — 규제와 위험을 지도 위에

Archistar에 주소를 넣거나 지도에 핀을 찍으면 **필지 요약(Site Summary)**이 열립니다. 그 땅에 걸린 **조닝**(용도지역), **건축선 후퇴(setback, 건물을 대지 경계에서 물러서게 하는 거리)**, 각종 **오버레이**, 허용되는 건축 유형을 한 화면에 보여 줍니다. 무료 플랜에도 포함되는 레이어만 해도 **조닝, 3D 건물, 최대 건축 높이, 3D 지형, 등고선(10m), 예상 도로 접면, 홍수, 산불, 문화유산, 전력선, 생물다양성(코알라·불개미 구역), 대지권(strata), 지역권(easement), 위성사진**이 있습니다.

![슬라이드 4 — ① 필지 요약](assets/posts/ai-tool-explore-04-archistar/slide-04.jpg)

### ② 사업성·수익률 계산기 — Feasibility Calculator

필지를 고르면 **사업성 계산기**가 바로 붙습니다. 대지 면적, 분할 면적, 판매가, 원가, 수익 위험 마진, 기타 개발비, 취득비를 넣으면 사업성과 **ROI(투자수익률)** 를 몇 초 안에 계산합니다. 공식 제품 페이지의 화면 예시는 이렇습니다.

- Lot Size **440㎡**, Subdivision Size **440㎡**
- Sale per duplex **$1,000,000**, Cost per duplex **$500,000**
- Profit risk margin **25%**, Other development **20%**, Closing cost **7%**
- 「Calculate」 버튼

"몇 초 안에 사업성과 ROI를 평가하고, 부동산 가치·시장 데이터와 함께 시나리오를 비교"한다는 것이 이 기능의 설명입니다.

![슬라이드 5 — ② 사업성·수익률 계산기](assets/posts/ai-tool-explore-04-archistar/slide-05.jpg)

### ③ 생성 설계 — 코드를 반영한 개념 설계 수백 개

Archistar의 간판 기능은 **생성 설계(Generative Design)** 입니다. "10가지 이상 건축 유형에서 코드를 반영한 개념 설계를 수백 개, 몇 분 안에" 만들어 냅니다. 각 안마다 **수익(yield), 연면적(GFA), 대지 건폐율**이 함께 나오고, **일조·환기·일영(overshadowing, 그림자가 이웃 대지에 드리우는 정도)** 분석까지 붙습니다. Autodesk Forma 플러그인도 있고, 마음에 든 안은 CAD로 내보낼 수 있습니다. 제품 페이지 화면에는 "148 Deakin Street"라는 예시 필지에서 **Duplex solution 1/3**(듀플렉스 해법 1/3)과 「Generate more Duplexes」 버튼이 보였습니다.

![슬라이드 6 — ③ 생성 설계](assets/posts/ai-tool-explore-04-archistar/slide-06.jpg)

### ④ AI PreCheck — 도면을 규정과 대조하는 AI

**AI PreCheck**는 Archistar의 도면 검토 제품입니다. 건축 도면을 올리면 지자체의 건축·조닝·엔지니어링 규정에 맞는지 AI가 검토해 **통과·불통과를 시각 보고서**로 돌려줍니다. 홈페이지는 "개발 허가 검토 55% 단축", "90% 첫 제출 품질"을 공식 수치로 내세우고, **호주·캐나다·미국 30개 이상 도시·정부**가 쓴다고 밝힙니다. 이 글의 주제(대지·사업성)와는 별개의 제품이지만, "같은 회사가 도면 검토까지 한다"는 점은 알아 둘 만합니다. 설계 결과는 **실사 보고서(due diligence report)** 로 브랜드 PDF로 내보낼 수 있습니다(유료 플랜).

![슬라이드 7 — ④ AI PreCheck와 보고서](assets/posts/ai-tool-explore-04-archistar/slide-07.jpg)

### ⑤ 누가 쓰나 — 여섯 가지 역할

홈페이지는 Archistar를 쓰는 사람들을 여섯으로 나눠 소개합니다.

- **Developers(개발업자)** — 수익은 최대로, 위험은 최소로. 수익성 있는 필지를 먼저 찾고 사업성을 시험
- **Architects(건축가)** — 몇 분 안에 개념 설계를 만들고 AI로 반복
- **Government(정부)** — 개발 허가 검토를 몇 주에서 몇 분으로
- **Home builders(주택 건설사)** — 대지를 간단히 평가해 빠르게 판매
- **Real estate agents(부동산 중개)** — 깊은 통찰로 매물 수주
- **Buyer's agents(매수 대행)** — 고객별 위험·투자 분석

## 4. 실사 캡처로 화면 짚어보기

글로만 읽으면 아직 감이 안 오실 수 있어, 2026년 12월 27일 새벽에 브라우저로 Archistar 공식 홈페이지와 제품·요금 페이지를 **직접 열고, 요금 결제 주기도 전환해 보며** 캡처했습니다. 계정 가입과 결제는 하지 않았습니다.

### 캡처 ① 메인 화면 — 호주 어디든, 큰 문장으로 시작합니다

![캡처 1 — Archistar 공식 홈페이지 첫 화면. 상단 메뉴 Products·Solutions·Pricing·Resources·Company·Accelerate·AU·Log in·Book a demo·See pricing. 왼쪽에 「Identify site opportunity & feasibility anywhere in Australia」, 「Identify development potential, valuation, and risk on any site in Australia and generate 3D design concepts with AI.」, 「See pricing」「Book a demo」 버튼, 아래에 25,000+ data sources·30× faster than the old way·850,000 feasibility assessments a year·11M designs generated a year. 오른쪽에 위성지도와 Layers 패널이 있는 Archistar 화면 예시](assets/posts/ai-tool-explore-04-archistar/capture-home.jpg)

첫 화면은 연한 배경에 큰 제목 **"Identify site opportunity & feasibility anywhere in Australia"**와 소개 문장, **「See pricing」·「Book a demo」** 버튼이 먼저 나옵니다. 아래 숫자 카드는 25,000+ 데이터 소스, 30배 빠른 속도, 연 850,000건 사업성 평가, 연 1,100만 건 설계 생성입니다. 오른쪽에는 Layers 패널이 붙은 위성지도 화면이 놓여 있습니다. 맨 위에는 "End of year offer — 연간 결제 시 4개월 무료" 안내 띠가 걸려 있었습니다.

### 캡처 ② 사업성·수익률 계산기 — 숫자를 넣으면 몇 초에 ROI

![캡처 2 — Archistar Property Platform 제품 페이지의 「Assess feasibility & ROI in seconds」 절. 왼쪽 화면 예시에 Feasibility Calculator 창이 떠 있어 Lot Size 440㎡, Subdivision Size 440㎡, Sale per duplex $1,000,000, Cost per duplex $500,000, Profit risk margin 25%, Other development 20%, Closing cost 7%와 Calculate 버튼이 보인다. 오른쪽에 제목과 Automated feasibility calculator·Valuation & market data·Compare scenarios before you commit 체크 항목](assets/posts/ai-tool-explore-04-archistar/capture-feasibility.jpg)

제품 페이지의 **"Assess feasibility & ROI in seconds"** 절입니다. 왼쪽 화면 예시의 **Feasibility Calculator** 창에는 Lot Size 440㎡, Subdivision Size 440㎡, Sale per duplex $1,000,000, Cost per duplex $500,000, Profit risk margin 25%, Other development 20%, Closing cost 7%, 「Calculate」 버튼이 들어 있습니다. 오른쪽에는 "자동 사업성 계산기 · 가치와 시장 데이터 · 확정 전 시나리오 비교" 세 가지가 체크 항목으로 적혀 있습니다.

### 캡처 ③ 생성 설계 — 코드를 반영한 개념 설계를 몇 분에

![캡처 3 — Archistar Property Platform 제품 페이지의 「Generate concept designs with AI」 절. 「Generative design produces hundreds of code-aware concept schemes across 10+ building types, with yield, GFA, and site coverage for every option.」 문장과 100s of schemes in minutes·Sunlight, ventilation & overshadowing analysis·Autodesk Forma plug-in 체크 항목. 오른쪽 화면 예시에는 148 Deakin Street 필지의 3D 듀플렉스 매싱과 Duplex solution 1/3, Generate more Duplexes·Generate more Houses 버튼, View analysis 버튼이 보인다](assets/posts/ai-tool-explore-04-archistar/capture-design.jpg)

**"Generate concept designs with AI"** 절입니다. "10가지 이상 건축 유형에서 코드를 반영한 개념 설계 수백 개를 만들고, 각 안의 yield·GFA·대지 건폐율을 보여 준다", "몇 분에 수백 개의 안 · 일조·환기·일영 분석 · Autodesk Forma 플러그인"이라고 적혀 있습니다. 오른쪽 화면 예시에는 **148 Deakin Street** 필지의 3D 듀플렉스 매싱과 **Duplex solution 1/3**, 「View analysis」 버튼이 보입니다.

### 캡처 ④ 가격 화면 — Free와 세 가지 유료 플랜

![캡처 4 — Archistar Pricing 페이지. 연간 결제를 선택한 상태로 Basic A$63.33/월(취소선 A$79.17, 첫해 A$760 그다음 해 A$950), Professional A$230/월(취소선 A$287.50, 첫해 A$2,760 그다음 해 A$3,450), National A$396.67/월(취소선 A$495.83, 첫해 A$4,760 그다음 해 A$5,950) 카드. 위에 「4 months free on annual plans — Pay for 8 months and get 12, on Basic, Professional and National」 안내와 Billed annually·Billed monthly 전환 버튼이 있다](assets/posts/ai-tool-explore-04-archistar/capture-pricing.jpg)

「Pricing」 메뉴를 누르면 **Free · Basic · Professional · National** 네 플랜이 나옵니다. 화면은 연간 결제(프로모션 적용) 상태로, 각 카드에 "첫해 A$… 그다음 해 A$…"와 월 환산 금액이 함께 적혀 있습니다. 「Billed monthly」로 전환하니 월 금액은 **A$95 · A$345 · A$595**로 바뀌었습니다. 자세한 내용은 아래 5절 표에 그대로 옮겼습니다.

## 5. 유료인가요, 무료인가요?

결론부터 말하면 **무료 계정(Free)이 있고, 유료는 세 단계**입니다. 다만 무료 계정도 **이메일로 가입(신용카드 불필요)** 해야 하고, 대지 면적 2,000㎡ 미만으로 제한됩니다. 2026년 12월 27일 공식 요금 페이지(archistar.ai/pricing) 기준, 가격은 **호주 달러(AUD), GST 포함**입니다.

| 플랜 | 월 가격 | 연 결제 | 무엇을 할 수 있나 |
| --- | --- | --- | --- |
| **Free** | 무료 | — | 1명, 대지 2,000㎡ 미만. 기본 필지 요약, 조닝, 3D 건물, 최대 높이, 3D 지형, 홍수·산불·문화유산·전력선 등 레이어, 3D 생성 설계(모든 건축 유형). **보고서 PDF 다운로드·CAD 내보내기·세부 규정은 미포함** |
| **Basic** | **A$95/월** | A$950/년 (현재 프로모션 첫해 A$760) | 호주 1개 주, 2,000㎡ 미만. Basic 사이트 요약, 조닝·3D·위험 레이어, Domain·Cotality·CRE 매물과 거래 이력, 규정·위험·보고서·사업성, **보고서 다운로드, CAD 내보내기**, 3D 생성 설계, 지하철 역세권(Suburb) 검색 |
| **Professional** | **A$345/월** | A$3,450/년 (프로모션 첫해 A$2,760) | Basic 포함 + 호주 1개 주, **면적 무제한**, 고급 사이트 요약, **Nearmap 고해상 항공사진**, Cordell 개발 매물·프로젝트, 사이트 찾기 도구·Archistar Intelligence, 대량 사이트 추가, Missing Middle 데이터, 맞춤 브랜드·교육 |
| **National** | **A$595/월** | A$5,950/년 (프로모션 첫해 A$4,760) | Professional 포함 + **호주 전 주·준주(모든 지역)** |

읽는 데 필요한 몇 가지를 덧붙입니다.

- **프로모션(2026-12-27 확인)** — "End of year offer: 연간 결제 시 4개월 무료(Pay for 8 months and get 12)"가 Basic·Professional·National에 적용됩니다. 신규 고객·업그레이드만 대상이고, 페이지에는 "Ends 31 December 2026"과 "Extended to Australia Day(26 January 2027)" 문구가 함께 표시돼 있었습니다
- **추가 사용자 A$50/월**, 연간 결제가 할인됩니다. AI PreCheck는 **별도 제품·별도 가격**입니다
- **무료 플랜의 한계** — 무료 계정은 "부동산 조사용 일상 도구"로 소개되며, 조닝 코드·기본 계획 규칙·3D·위험 레이어·3D 생성 설계까지는 되지만, **보고서 다운로드·CAD 내보내기·상세 규정·토지이용(land use)은 유료**입니다(요금 비교표에서 Free 칸이 'Not included')
- **AI PreCheck 가격** — 요금 페이지에 별도 가격은 보이지 않았습니다. 도입 문의로 안내됩니다

![슬라이드 8 — 요금제: 유료인가요, 무료인가요?](assets/posts/ai-tool-explore-04-archistar/slide-08.jpg)

## 6. 로그인과 확인 범위 — 어디까지 열어 봤나

「Log in」을 누르면 **start.archistar.ai**로 넘어갑니다. 무료 가입 화면(archistar.ai/signup)에는 이메일 입력란과 가입 버튼, "No credit card needed" 안내가 있습니다.

> **어디까지 열어 봤나.** 저는 2026-12-27 01:35~01:55(KST) 무렵 로그인·결제 없이 브라우저로 **홈페이지 첫 화면, Property Platform 제품 페이지, 요금 페이지(연간·월간 전환, FAQ 펼침), 회사 소개, 무료 가입 화면**까지만 열어 보았습니다. 계정을 만들지 않았으므로 **지도에서 필지 검색·필지 요약 열기·사업성 계산기 입력·생성 설계 실행·보고서 다운로드는 하지 못했습니다.** 또 이 환경에서 로그인 주소(start.archistar.ai)는 빈 화면으로 열려 로그인 화면 자체도 확인하지 못했습니다. 그 아래 8절의 2~5단계는 제품 페이지와 FAQ를 기준으로 정리한 것입니다.

![슬라이드 9 — 로그인과 확인 범위](assets/posts/ai-tool-explore-04-archistar/slide-09.jpg)

## 7. 한국 건축사사무소에서 쓸 수 있나

이 질문에 대한 답은 분명합니다. **호주 데이터 전용**이라 한국 대지에는 쓸 수 없습니다. 요금 페이지는 "Property Platform: currently Australia datasets only"라고 못 박고 있고, FAQ도 "부동산 조사는 호주 전역을 다루며, 플랜은 한 주에서 전국까지"라고 설명합니다. AI PreCheck도 호주·캐나다·미국에서만 운영됩니다. 한국의 지적도·토지이용계획·건축조례·용도지역 데이터는 없습니다.

그럼에도 한국 건축사에게 참고가 되는 부분이 있습니다.

- **"규제 → 위험 → 사업성 → 생성 설계 → 보고서"를 한 화면에 놓는 화면 설계** — ①~③편 도구들과 견줘 볼 수 있습니다
- **사업성 계산기의 입력 항목** — 대지 면적, 분할 면적, 판매가, 원가, 위험 마진, 취득비처럼 사업성 검토에서 빼먹기 쉬운 항목을 점검하는 틀로 쓸 수 있습니다
- **위험 레이어(홍수·산불·문화유산·전력선 등)** 를 사업성 검토에 붙이는 방식
- 해외(호주) 프로젝트를 하는 경우라면 직접 사용할 가치가 있습니다

다만 국내 실무에 그대로 들여오려면 데이터와 법규가 다르므로, **화면과 사고방식만 참고**하는 수준으로 이해하시길 권합니다.

![슬라이드 10 — 한국 건축사사무소에서 쓸 수 있나](assets/posts/ai-tool-explore-04-archistar/slide-10.jpg)

## 8. 어떻게 쓰나요? — 기본 사용법 5단계

처음 들어간 건축사·일반 사용자가 그대로 따라 할 수 있도록, 화면에서 본 순서대로 다섯 단계로 정리했습니다. **1~2단계는 직접 해 본 범위(비로그인), 3~5단계는 제품 페이지와 FAQ 기준**입니다.

**1단계 — 접속과 가입.** 주소창에 `archistar.ai`를 입력해 첫 화면을 엽니다. 오른쪽 위 **「See pricing」**에서 플랜을 보고, **「Sign up」** 또는 「Book a demo」로 들어갑니다. Free 계정은 이메일만으로 시작하고 신용카드가 필요 없습니다.

**2단계 — 필지 찾기.** 로그인하면 지도 화면이 열립니다. 호주 주소를 입력하거나 지도에 핀을 찍으면 **필지 요약**이 뜹니다. 조닝·후퇴선·오버레이·위험 레이어를 확인합니다.

**3단계 — 사업성 계산.** 「Feasibility Calculator」에 대지 면적·분할 면적·판매가·원가·위험 마진·취득비를 넣고 **Calculate**를 누릅니다. 사업성과 ROI를 확인하고, 부동산 가치·시장 데이터를 함께 봅니다.

**4단계 — 생성 설계.** 건축 유형(듀플렉스·타운하우스·아파트·상업·복합 등)을 고르고 생성 설계를 돌립니다. 수백 개의 안 중에서 yield·GFA·대지 건폐율이 좋은 안을 골라 **View analysis**(일조·환기·일영)로 확인합니다.

**5단계 — 보고서와 검증.** 마음에 드는 안을 보고서(PDF)나 CAD로 내보냅니다(유료 플랜). 숫자는 반드시 해당 주·시의 계획 규정(planning control) 원문과 현장에서 다시 확인합니다.

![슬라이드 11 — 기본 사용법 5단계](assets/posts/ai-tool-explore-04-archistar/slide-11.jpg)

## 9. 실무에서는 이 순서로 씁니다 — 5단계 흐름

Archistar의 기능을 실무의 다섯 단계로 묶으면 이렇게 됩니다.

| 단계 | 하는 일 | 화면에서 보는 것 | 결과 |
| --- | --- | --- | --- |
| ① | 필지 찾기 — 주소·핀 | 위성지도, 조닝, 조닝 코드 | 대상지 확정 |
| ② | 규제·위험 확인 — 오버레이 레이어 | 후퇴선, 홍수, 산불, 문화유산, 전력선, 지역권 | 리스크 목록 |
| ③ | 사업성 — Feasibility Calculator | 대지·분할 면적, 판매가, 원가, 위험 마진, ROI | 사업성 숫자 |
| ④ | 생성 설계 — 유형별 개념안 | 수백 개 안, yield·GFA·건폐율, 일조·환기·일영 | 비교표 |
| ⑤ | 보고서 — due diligence report, CAD | 보고서 PDF, CAD 내보내기 | 검토서·상담 자료 |

특히 ③에서 멈추지 말고 ⑤까지 가는 것이 중요합니다. Archistar가 보여 주는 숫자는 **호주 규정을 반영한 개념 단계의 계산**이고, 최종 판단은 해당 지자체의 계획 규정 원문과 건축사 검토로 이어져야 합니다.

## 10. 좋은 점과 주의할 점·한계

| 좋은 점 | 주의할 점·한계 |
| --- | --- |
| **규제·위험·사업성·생성 설계가 한 화면** — 필지 하나로 이어진다 | **호주 데이터 전용** — 한국 필지·법규에는 쓸 수 없다 |
| **25,000+ 데이터 소스** — Nearmap, Domain, Cotality, Cordell 등 | AI PreCheck는 호주·캐나다·미국만 |
| **무료 계정이 있다** — 신용카드 없이, 대지 2,000㎡ 미만 | 무료 계정은 **보고서 다운로드·CAD 내보내기 불가**, 2,000㎡ 미만 |
| **생성 설계로 수백 개 안** — yield·GFA·건폐율·일조·일영까지 | 월 A$95부터 · 연 결제 할인, 추가 사용자 A$50/월 |
| **AI 도면 검토(AI PreCheck)** — 허가 검토 자동화 | AI PreCheck는 별도 제품·별도 가격, 국내 미운영 |
| **영어·호주 기준** | 한국어 없음. GST 포함 호주 달러 결제 |

그 밖에 실무에서 알아 둘 것을 몇 가지 더 적습니다.

- **최종 인허가 판단이 아닙니다.** Archistar는 조사·사업성·개념 설계 도구이고, 허가 판단은 지자체의 몫입니다
- **보안 인증** — FAQ는 Archistar가 ISO 27001(정보보안)과 ISO 42001(AI 관리) 인증을 받았고, 데이터는 해당 국가에 두며 AI 학습에 쓰지 않는다고 밝힙니다
- **화면 예시의 주소** — 제품 페이지의 "148 Deakin Street"는 홍보용 예시 화면입니다
- **가격·구성은 바뀔 수 있습니다.** 2026-12-27 공식 요금 페이지 기준(호주 달러)입니다

**실무 체크리스트** — Archistar 화면을 보았다면, 다음 일곱 가지를 그대로 확인하시길 권합니다.

- [ ] 대상지가 호주(또는 AI PreCheck 대상국)인지 확인했다 — 한국은 해당 없음
- [ ] 해당 주(州)의 플랜(Basic·Professional은 1개 주, National은 전국)을 확인했다
- [ ] 대지 면적이 무료·Basic 한도(2,000㎡)를 넘는지 확인했다
- [ ] 조닝·후퇴선·오버레이를 해당 지자체 계획 규정 원문과 대조했다
- [ ] 사업성 계산기의 판매가·원가·마진 전제를 현지 시세로 다시 확인했다
- [ ] 생성 설계안의 yield·GFA·건폐율·일영을 뽑아 비교표로 정리했다
- [ ] 최종 판단은 건축사·지자체(허가권자) 확인으로 남겨 두었다

## 11. 어떤 분께 먼저 추천하나

- **호주 부동산 개발업자·건축사** — 필지 규제·위험·사업성·개념안을 한 흐름으로 보고 싶은 분
- **해외 프로젝트를 검토하는 국내 건축사사무소** — 호주·캐나다·미국 프로젝트가 있다면
- **지자체 도면 검토 담당자** — AI PreCheck(호주·캐나다·미국)가 어떤 식으로 검토를 자동화하는지 참고
- **건축 AI 도구를 연구하는 건축사** — "규제·위험·사업성·생성 설계·보고서"를 한 화면에 놓는 모델로 참고

반대로, 국내 대지·인허가 검토에 쓰기는 어렵습니다. 그 자리는 국내 법규와 건축사의 검토입니다.

## 12. 정리 — 호주 땅을 한 화면에 담은 Archistar

- Archistar는 **호주 필지의 조닝·위험·사업성·수익성·생성 설계·도면 검토를 한 플랫폼에 담은** 호주 시드니의 부동산 AI 서비스입니다
- 핵심은 **"필지 찍기 → 규제·위험 → 사업성 계산 → 생성 설계 → 보고서"** 의 한 줄 흐름입니다
- **무료 계정 있음** — 이메일 가입, 대지 2,000㎡ 미만. 유료는 **Basic A$95/월 · Professional A$345/월 · National A$595/월** (호주 달러·GST 포함, 연 결제 할인)
- **호주 데이터 전용** — AI PreCheck는 호주·캐나다·미국. 한국에는 적용할 수 없습니다
- **계정 안의 기능은 미실행** — 지도·필지 검색·사업성 계산·생성 설계는 계정 가입 후에 쓸 수 있어, 이 글은 공개 페이지와 캡처를 기준으로 정리했습니다

이 시리즈 1부(대지·사업성) 네 편을 나란히 두면 이렇습니다. **랜드북**은 규칙(고시 원문), **밸류맵**은 가격(실거래·시세), **TestFit**은 배치(생성 설계·수익), **Archistar**는 규제·위험·사업성·설계를 한 화면에 담은 해외 모델입니다. 다음 ⑤편부터는 2부로 넘어가 새 도구를 같은 형식으로 열어 보겠습니다.

![슬라이드 12 — 정리: 숫자로 보는 Archistar](assets/posts/ai-tool-explore-04-archistar/slide-12.jpg)

관련 글: [건축AI 도구 탐구 ① 랜드북(Landbook) — 지도에서 필지·규모·높이를 읽고, 고시 원문까지 쉽게 풀어보기](/posts/ai-tool-explore-01-landbook/) · [건축AI 도구 탐구 ② 밸류맵(ValueUpMap) — 토지·건물 실거래를 지도에서 읽고, AI로 시세와 건축설계까지](/posts/ai-tool-explore-02-valueupmap/) · [건축AI 도구 탐구 ③ TestFit — 대지에 건물을 자동으로 앉혀 규모·주차·수익을 분 단위로 비교](/posts/ai-tool-explore-03-testfit/)
