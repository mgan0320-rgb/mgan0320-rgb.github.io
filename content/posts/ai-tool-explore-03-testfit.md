---
title: [건축AI 도구 탐구 ③] TestFit — 대지에 건물을 자동으로 앉혀 규모·주차·수익을 분 단위로 비교
date: 2026-12-27
order: 74
category: AI 건축·업무 활용
sub_category: 피클 실무
tags: 건축AI, 건축AI 도구 탐구, TestFit, 테스트핏, 사업성검토, 생성설계, 주차계획, UrbanPlanner, SiteSolver, 해외건축AI
summary: 건축 AI 도구 22개를 하나씩 직접 열어 보는 연재 ③편. TestFit은 대지에 건물을 자동으로 앉혀 용적률·세대수·주차대수·수익을 분 단위로 비교하는 미국 댈러스의 부동산 사업성 플랫폼입니다. 비로그인으로 홈페이지의 Urban Planner 인터랙티브 데모를 직접 움직여 본 실사 캡처 4장과 함께, 유료·무료 구분(무료 체험 없음, Urban Planner $75/월부터)과 기본 사용법 5단계를 쉽게 정리했습니다.
cover: assets/posts/ai-tool-explore-03-testfit/cover.jpg
cover_alt: [건축AI 도구 탐구 ③] TestFit — 대지에 건물을 자동으로 앉혀 규모·주차·수익을 분 단위로 비교 표지
slug: ai-tool-explore-03-testfit
---

안녕하세요, 미지안 건축사사무소입니다.

건축 AI 도구 스물두 개를 하나씩 직접 열어 보고 "자세히, 천천히, 쉽게" 풀어 보는 연재 **「건축AI 도구 탐구」**의 ③편은 **TestFit(테스트핏)**입니다.

TestFit 첫 화면의 문장은 이렇습니다.

> **"Automate Site Plans. Accelerate Decisions."**
> **"대지 계획을 자동으로, 결정을 빠르게."**

"어떤 대지든 시험해 보고, 제약 조건을 이해하고, 마지막 주차면 하나까지 편집할 수 있는 AI가 만든 계획에서부터 사업 이야기를 시작하세요." — 2026년 12월 27일 TestFit 공식 홈페이지(testfit.io) 첫 화면에 적혀 있던 말입니다.

이 시리즈는 세 부분으로 씁니다. **① 쉬운 설명 → ② 실사 캡처로 화면 짚어보기 → ③ 제미나이(NotebookLM) 슬라이드.** ①~㉒편 모두 이 순서를 지킵니다. ①편 랜드북이 '규칙과 근거 원문', ②편 밸류맵이 '실거래와 가격'이었다면, ③편 TestFit은 **'이 대지에 건물을 어떻게 앉히면 몇 세대·몇 대 주차가 나오는가'**를 자동으로 계산하는 도구입니다.

> **근거 안내.** 이 글은 2026-12-27 01:35~01:45(KST) 무렵 브라우저로 직접 연 TestFit 공식 홈페이지(testfit.io)와 제품 소개(Site Solver·Parking Solver·Urban Planner), 요금 페이지, 회사 소개, 그리고 홈페이지 안의 **Urban Planner 인터랙티브 데모**(거리 종류와 층수 슬라이더)를 근거로 썼습니다. 데모는 슬라이더를 직접 움직여 결과 숫자가 바뀌는 것까지 확인하고 캡처했습니다. 로그인·결제는 하지 않았으므로 실제 앱 안의 대지 그리기·생성 설계는 확인하지 못했고, 그 범위는 본문에 밝혀 두었습니다. 가격·기능은 바뀔 수 있어 결제 전 공식 페이지를 다시 확인하시길 권합니다.

![표지 — 건축AI 도구 탐구 ③편 TestFit — 대지에 건물을 자동으로 앉혀 규모·주차·수익을 분 단위로 비교](assets/posts/ai-tool-explore-03-testfit/cover.jpg)

![슬라이드 1 — 건축AI 도구 탐구 ③ TestFit](assets/posts/ai-tool-explore-03-testfit/slide-01.jpg)

## 1. 한눈에 보는 TestFit

먼저 TestFit을 한 장의 표로 정리했습니다.

| 항목 | 내용 |
| --- | --- |
| 이름 | TestFit (테스트핏) |
| 운영 | TestFit, Inc. — 미국 텍사스주 댈러스 |
| 공동창업자 | Clifton Harness(CEO) · Ryan Griege(CTO) |
| 분야 | 대지 계획·생성 설계·주차 배치·사업성·물량 산출 (부동산 사업성 플랫폼) |
| 제품 | Site Solver · Parking Solver · Urban Planner |
| 언어 | 영어만 지원, 지원·교육은 미국 업무시간(9:00~17:00 CST) |
| 요금 | Urban Planner $75/월/사용자 · Parking Solver $195/월/사용자 · Site Solver 연 $15,000/조직부터 · Site Solver Portfolio 연 $20,000/조직부터 (무료 체험 없음) |
| 로그인 | 이메일 계정 (app.testfit.io → auth.testfit.io), Site Solver는 데모 예약 |
| 사이트 | https://www.testfit.io/ |
| 확인일 | 2026-12-27 (KST) |

![슬라이드 2 — 한눈에 보는 TestFit](assets/posts/ai-tool-explore-03-testfit/slide-02.jpg)

## 2. TestFit은 무엇인가 — 대지 위에 건물을 앉혀 보는 계산기

쉽게 말하면 **대지에 건물을 자동으로 앉혀 놓고 "이 대지에서 가장 많이 지을 수 있는 방법"을 여러 안으로 뽑아 주는 도구**입니다.

보통은 대지 경계를 그리고, 층수와 건물 깊이를 잡아 보고, 주차면을 하나하나 세어 보며, 그래도 요구 주차대수를 채우는지 계산기를 두드립니다. TestFit은 이 과정을 자동으로 합니다. 대지에 경계·층수·용도 같은 조건을 넣으면 건물 배치와 주차장을 만들어 주고, 조건을 바꾸면 세대수·연면적·주차대수·수익 같은 숫자가 실시간으로 따라 바뀝니다. 홈페이지는 이 도구를 이렇게 소개합니다.

> "어떤 대지든 시험해 보고, 제약 조건을 이해하고, 마지막 주차면 하나까지 편집할 수 있는 AI가 만든 계획에서부터 사업 이야기를 시작하세요. … 대지 하나에 대한 하나의 계획을, 수익·비용·토공량이 담긴 채로 거래 팀 모두가 함께 봅니다."

회사는 설립자들의 이야기도 공개합니다. 공동창업자 **Clifton Harness**(CEO)는 개발회사에서 일하며 아파트 세대 구성과 주차면을 세는 일에 지쳤고, 예전 룸메이트였던 개발자 **Ryan Griege**(CTO)에게 "더 빨리 할 수 있게 해 달라"고 부탁해 프로그램을 만들기 시작했다고 합니다. 회사 소개에 따르면 Ryan Griege는 **2016년 초**에 합류했고, 첫 버전은 사용자 화면조차 없는 간단한 명령줄 도구였다고 합니다. 지금은 개발업자, 건축가, 도시계획가, 토목기사, 시공사까지 쓰는 플랫폼으로 커졌습니다.

홈페이지에는 "6,200+ 사용자가 TestFit으로 거래를 수주한다", 소개 페이지에는 "6,600+ 사용자가 신뢰한다", "주 1,500+ 건의 거래를 평가한다"고 적혀 있습니다(요금 페이지에는 "주 650+ 건"으로 적혀 있어 페이지마다 표기가 다릅니다 — 모두 사이트에 적힌 그대로입니다).

![슬라이드 3 — TestFit은 무엇인가](assets/posts/ai-tool-explore-03-testfit/slide-03.jpg)

## 3. 핵심 기능 다섯 가지 — 쉽게 풀어보기

### ① Site Solver — 대지에서 사업성까지 자동 배치

가장 윗 단계 제품은 **Site Solver**입니다. 필지 데이터나 APN(미국 필지 번호), 또는 직접 경계를 그려 대지를 잡고, 홍수 구역·습지(ESRI 연계), 미국 토양 데이터(SSURGO) 같은 제약을 깔아 놓습니다. 이어서 **조닝(FAR, 주택 밀도, 주차 비율)** 같은 코드 파라미터를 넣으면, AI가 건물 배치와 코어(계단·엘리베이터·방화벽)를 자동으로 잡아 여러 설계안을 만듭니다.

- **대지 선택**: 필지 데이터·APN 선택, 직접 경계 그리기, 도로 배치
- **대지 제약**: 홍수·습지(ESRI), 토양 데이터(SSURGO) — 토양 유형, 지하수위, 기반암 깊이, 경사
- **코드·규정**: 조닝 프로파일(FAR, 주차 비율), 수직 동선(계단·방화벽·엘리베이터), 코어 자동/수동 배치
- **절토·성토**(cut and fill — 땅을 깎고 채우는 양): 경사 지형에서 가장 경제적인 배치
- **사업 모델링**: 대지비·공사비·간접비·매출을 넣고 생성 설계를 FAR·주차 비율·yield on cost로 정렬
- **물량 산출·사업 파이프라인**: 면적·세대·주차 수량, 파이프라인 지도
- **내보내기**: Revit·CAD 내보내기(홈페이지 "Export to Revit and CAD")

![슬라이드 4 — ① Site Solver](assets/posts/ai-tool-explore-03-testfit/slide-04.jpg)

### ② Parking Solver와 Urban Planner

**Parking Solver**는 실제 주차면 수를 세며 편집하는 주차 배치 도구입니다. 살아 있는 매싱(건물 덩어리) 위에 주차 레이아웃을 그리고, 주차면 크기와 차로 폭을 직접 정할 수 있습니다. **Urban Planner**는 브라우저에서 돌아가는 지구·블록 규모 도구입니다. 도로, 조닝, 지역권(easement), 매싱이 한 모델 안에 있고, 도로 하나를 옮기거나 코드를 바꾸면 모든 블록이 다시 계산되며 **FAR·건폐율·밀도**가 따라 바뀝니다.

![슬라이드 5 — ② Parking Solver와 Urban Planner](assets/posts/ai-tool-explore-03-testfit/slide-05.jpg)

### ③ 대지를 다루는 9가지 유형

TestFit 홈페이지는 다룰 수 있는 건축 유형을 아홉 가지로 소개합니다.

- **Multi-Family** 멀티패밀리 — 단지형(podium), 랩(wrap), 중층
- **Garden** 가든 — 복층형(walk-up), 엘리베이터 가든, 55+ 커뮤니티
- **Subdivision** 단지 분할 — 필지·도로·상품 구성
- **Low-Density** 저밀도 — 타운하우스, 듀플렉스, 코티지 코트
- **Industrial** 산업 — 크로스도크, 라스트마일, 소형 베이, LTL
- **Data Center** 데이터센터 — 홀, 야드, 전력
- **Retail** 리테일 — 패드, 그로서리, 드라이브스루
- **Hotel** 호텔 — 객실, 포디엄·타워
- **Parking** 주차 — 지상·구조식, 주차면 단위

미국 부동산 시장의 용어(멀티패밀리·가든·서브디비전 등)라서 낯설 수 있지만, **"용도별로 건물 배치·주차를 계산하는 규칙을 따로 갖고 있다"**고 이해하면 됩니다.

![슬라이드 6 — 대지를 다루는 9가지 유형](assets/posts/ai-tool-explore-03-testfit/slide-06.jpg)

### ④ 생성 설계(Generative Design)와 물량 산출

Site Solver의 핵심은 **생성 설계**입니다. 조건을 넣으면 "생각하지 못한 안까지 포함해 가능한 시나리오"를 여러 개 만들어 내고, 마음에 드는 안을 고르면 비슷한 안을 다시 생성해 다듬습니다. 각 안은 **NRSF(순임대면적), 효율, yield on cost(비용 대비 수익률)** 같은 지표로 비교할 수 있고, 모델에서 면적·세대 수·주차대수 같은 **물량 산출(quantity takeoff)** 이 나와 초기 공사비 추정에 씁니다. 홈페이지는 "주차면 하나까지 편집"을 강조하는데, 자동으로 만든 계획을 사람이 손으로 고칠 수 있다는 뜻입니다.

### ⑤ 누가 쓰나 — 역할별 효과

TestFit은 개발자·건축가·시공사·토목기사가 같은 대지 계획을 함께 보도록 만들었다고 말합니다. 홈페이지가 인용한 **2026 TestFit ROI 보고서**(고객 설문)의 숫자는 이렇습니다.

- **Developers**: 사업성 검토 1건당 **16.7시간** 절약
- **Architects**: **92%**가 "일을 더 따냈다"고 응답
- **Contractors**: 검토 1건당 **15시간 이상** 절약
- **Civil Engineers**: 검토 1건당 **16시간 이상** 절약
- **Urban planners**: 검토 1건당 **8.9시간** 절약, **78%**가 "사업성 검토의 정확도가 높아졌다"고 응답

고객 사례도 여러 개 공개돼 있습니다. RBA Architects는 "TestFit으로 프로젝트 수수료 75만 달러($750K) 이상을 땄다", TruSteel Buildings는 "예전 60~80시간 걸리던 일을 2시간에 끝내 연 400건 이상을 한다", Upper Merion Township의 도시계획가는 "SketchUp으로 하루 걸리던 일을 공청회에서 15분 만에 실시간으로 보여 준다"고 말했습니다.

## 4. 실사 캡처로 화면 짚어보기

글로만 읽으면 아직 감이 안 오실 수 있어, 2026년 12월 27일 새벽에 브라우저로 TestFit 공식 홈페이지를 **직접 열고, Urban Planner 공개 데모의 슬라이더를 직접 움직이며** 캡처했습니다. 로그인과 결제는 하지 않았습니다.

### 캡처 ① 메인 화면 — 문장보다 그림이 먼저입니다

![캡처 1 — TestFit 공식 홈페이지 첫 화면. 왼쪽에 「REAL ESTATE FEASIBILITY PLATFORM」, 「Automate Site Plans. Accelerate Decisions.」 제목과 「Watch a Demo」 버튼, 오른쪽에 사각형 주거동 매싱 그림과 함께 Units 350, Beds 472, Stalls Required 525, Parking Stalls 420, SF per Stall 299.12, Stalls per Unit 1.42 숫자 카드가 떠 있다. 위쪽 메뉴는 Product·Solutions·Resources·Pricing·Sign In·Talk to Sales](assets/posts/ai-tool-explore-03-testfit/capture-home.jpg)

첫 화면은 검은 배경 위에 **"Automate Site Plans. Accelerate Decisions."**라는 큰 제목과 **「Watch a Demo」** 버튼, 그리고 입체적인 주거동 매싱 그림이 먼저 나옵니다. 그림 위에는 **Units 350 · Beds 472 · Stalls Required 525** 같은 사업성 숫자가 실시간으로 바뀌며 뜹니다. 아래쪽에는 Parking Stalls 420, SF per Stall 299.12, Stalls per Unit 1.42처럼 "주차면 한 대당 몇 제곱피트인지"까지 숫자로 보여 줍니다. 숫자를 "마지막 주차면 하나까지" 편집한다는 말이 이런 화면에서 나온다는 걸 알 수 있습니다.

### 캡처 ② 제품 화면 — 세 가지 제품이 한 줄에

![캡처 2 — TestFit 홈페이지의 TestFit Products 절. 세 카드가 나란히 놓여 있다. 왼쪽 Site Solver는 「Detailed building layouts and generative design across every typology」, 가운데 Parking Solver는 「Editable parking layouts with real stall counts, on top of live massing」, 오른쪽 Urban Planner는 「Browser-based massing with tabulations that update as you model」, 각각 Explore 버튼이 있다](assets/posts/ai-tool-explore-03-testfit/capture-products.jpg)

홈페이지를 조금 내리면 **Site Solver · Parking Solver · Urban Planner** 세 제품이 카드로 나란히 놓입니다. 카드마다 「Explore …」 버튼이 있어 각 제품 페이지로 들어갑니다. 맨 아래에는 "Built for the Deal Team — One site plan for everyone on the deal, with the yield, cost and grading built in"이라는 안내가 이어집니다.

### 캡처 ③ 공개 데모 — 슬라이더를 움직여 보니

![캡처 3 — TestFit Urban Planner 페이지의 공개 인터랙티브 데모를 직접 움직인 화면. Street를 Avenue로 바꾸고 Floors를 7로 올리자 왼쪽 3D 블록 매싱이 다시 그려졌고, 아래 숫자는 GFA 2,409,800 sf, FAR 4.48, Coverage 64%, Courtyards 8로 바뀌었다. 오른쪽에는 Building depth 66 ft, Courtyard aspect ratio 1.20, Floors 7, Setback 10 ft, Footprint 344,300 sf, Height 84 ft와 「Try it on your own site」 버튼이 있다](assets/posts/ai-tool-explore-03-testfit/capture-demo.jpg)

Urban Planner 제품 페이지 중간에는 **「Change the Rules, Watch the Buildings Respond」(규칙을 바꾸면 건물이 따라 움직인다)**라는 공개 데모가 있습니다. 로그인 없이 동작합니다. 처음 값은 Floors 5, GFA 1,721,300 sf, FAR 3.20, Coverage 64%, Courtyards 8이었습니다. 여기서 **Street를 Avenue로 바꾸고 Floors를 7로 올리자** 3D 블록 매싱이 다시 그려지면서 숫자가 **GFA 2,409,800 sf, FAR 4.48, Coverage 64%, Courtyards 8, Footprint 344,300 sf, Height 84 ft**로 바뀌었습니다. 도로 폭을 바꾸면 블록이 잘리고, 층수를 올리면 연면적과 FAR이 바로 따라 오르는 구조입니다. 오른쪽 아래에는 "Try it on your own site — $75 per user a month · billed monthly · cancel anytime" 버튼이 있습니다.

![슬라이드 7 — 홈페이지에서 직접 눌러 본 Urban Planner 데모](assets/posts/ai-tool-explore-03-testfit/slide-07.jpg)

### 캡처 ④ 가격 화면 — 네 가지 플랜

![캡처 4 — TestFit Pricing 페이지. TESTFIT PRICING 「Pick the Plan That Fits Your Deals」 아래 네 카드가 놓여 있다. For individuals: Urban Planner $75/month per user, billed monthly, Parking Solver $195/month per user. For teams: Site Solver Starting at $15,000/year per org, billed annually. For large organizations: Site Solver Portfolio Starting at $20,000/year per org. 각 카드에 Buy Now 또는 Book a Demo 버튼이 있다](assets/posts/ai-tool-explore-03-testfit/capture-pricing.jpg)

「Pricing」 메뉴를 누르면 이 네 칸이 먼저 나옵니다. 각 칸의 자세한 내용은 아래 6절 표에 그대로 옮겼습니다.

![슬라이드 8 — 누가 쓰나: 역할별 효과 (2026 ROI 보고서)](assets/posts/ai-tool-explore-03-testfit/slide-08.jpg)

## 5. 홈페이지에서 직접 눌러 본 순서

TestFit 홈페이지에서 비로그인으로 할 수 있는 일은 **제품·요금 읽기**와 **Urban Planner 공개 데모 움직이기**까지입니다. 제가 직접 해 본 차례대로 적었습니다.

| 단계 | 화면 | 보이는 것 |
| --- | --- | --- |
| 1 | 첫 화면 | "Automate Site Plans. Accelerate Decisions.", Watch a Demo, Units·Beds·Stalls Required 숫자 카드 |
| 2 | TestFit Products | Site Solver · Parking Solver · Urban Planner 세 제품 카드 |
| 3 | Urban Planner 페이지 | 지구·블록 매싱 소개, 6단계 설명, 공개 데모 |
| 4 | 공개 데모 | Street(Avenue), Floors 7 → GFA 2,409,800 sf · FAR 4.48 · Coverage 64% · Height 84 ft |
| 5 | Pricing | Urban Planner $75/월, Parking Solver $195/월, Site Solver 연 $15,000부터, Portfolio 연 $20,000부터 |
| 6 | Sign In | app.testfit.io → auth.testfit.io 이메일 로그인 화면 (여기서 멈춤) |

## 6. 유료인가요, 무료인가요?

결론부터 말하면 **무료 체험이 없는 유료 도구**입니다. 요금 페이지 FAQ에 "Is there a free trial? — There is no free trial. Urban Planner and Parking Solver are billed monthly, so you can try one for a month and cancel anytime."이라고 적혀 있습니다. 2026년 12월 27일 공식 요금 페이지(testfit.io/pricing) 기준입니다.

| 플랜 | 가격 | 무엇을 할 수 있나 | 누구에게 |
| --- | --- | --- | --- |
| **Urban Planner** | **$75/월/사용자** (월 결제) | 지구 단위 매싱 스터디 — 2D·3D 매싱, 도로 배치와 밀도 계산, 모델링 중 yield 확인 | 개인 (도시계획·지구 단위) |
| **Parking Solver** | **$195/월/사용자** (월 결제, Urban Planner 포함) | 주차장 배치 자동 생성, 주차면 크기·차로 폭 설정, 주차 스터디·간이 사업성 | 개인 (주차 스터디) |
| **Site Solver** | **연 $15,000/조직부터** (연 결제, 데모 예약) | 조직 인원 무제한, 멀티패밀리·산업·리테일 등 상세 유형, 생성 설계, 자체 세대 유형, MCP, 전담 온보딩·계정 매니저, Site Intelligence 포함 | 팀 (자동 사업성·딜 평가) |
| **Site Solver Portfolio** | **연 $20,000/조직부터** (연 결제, 데모 예약) | Site Solver 포함, 볼륨 할인, SSO, 분기 리뷰, Pro Forma 포함 | 대형 조직 (포트폴리오 평가) |

추가 기능(애드온)은 이렇습니다.

- **Site Intelligence +$150/월** — 조닝·환경 데이터, 3D 지형 절토·성토 분석, 전력·유틸리티 인프라 지도
- **Pro Forma +$170/월** — 설계와 연결된 살아 있는 pro forma(사업수지표), 자체 엑셀 템플릿 가져오기
- **MCP Connection +$100/월** — AI 비서(클로드 등)에 TestFit을 MCP로 연결해 "바로 편집 가능한 대지 계획"을 프롬프트로 만들기 (Site Solver에는 포함)

읽는 데 필요한 몇 가지를 덧붙입니다.

- **모든 플랜에 Revit·SketchUp 연동**이 포함됩니다(FAQ). 홈페이지에도 "Export to Revit and CAD"가 있습니다
- **Urban Planner·Parking Solver는 사용자당**, **Site Solver는 조직당(인원 무제한)** 요금입니다
- **무료로 어디까지** — 홈페이지, 제품 소개, 요금 페이지, **Urban Planner 공개 데모**, 무료 계산기 페이지(FAR 계산기·절토·성토 비용 계산기·대지 분석 체크리스트)는 로그인 없이 볼 수 있습니다. 다만 무료 계산기 페이지는 설명과 신청 양식(JavaScript 필요)이 있는 페이지로, 숫자를 바로 넣어 계산하는 화면은 보이지 않았습니다
- **무료 체험 없음** — Urban Planner·Parking Solver는 월 결제 후 한 달 써 보고 취소하는 방식이고, Site Solver는 "Book a Demo"로 상담합니다
- **확인 못 한 것** — 앱 안에서 생성 설계가 몇 초 만에 몇 개의 안을 만드는지, 실제 대지 그리기·내보내기 화면은 로그인 없이 확인하지 못했습니다

![슬라이드 9 — 요금제: 유료인가요, 무료인가요?](assets/posts/ai-tool-explore-03-testfit/slide-09.jpg)

## 7. 로그인과 확인 범위 — 어디까지 열어 봤나

「Sign In」을 누르면 **app.testfit.io**가 **auth.testfit.io/u/login/identifier**의 로그인 화면(이메일 입력)으로 넘어갑니다. 화면 아래에는 Sign up(계정 만들기) 링크가 있습니다.

> **어디까지 열어 봤나.** 저는 2026-12-27 01:35~01:45(KST) 무렵 로그인·결제 없이 브라우저로 **홈페이지 첫 화면, 제품 소개(Site Solver·Parking Solver·Urban Planner), 요금 페이지, 회사 소개, Urban Planner 공개 데모(슬라이더 조작), 무료 계산기 페이지, 로그인 화면**까지만 열어 보았습니다. 계정을 만들지 않았으므로 **앱 안의 대지 그리기·생성 설계 실행·물량 산출·Revit/CAD 내보내기는 하지 못했습니다.** 그 아래 8절의 3~5단계는 제품 소개와 공개 데모를 기준으로 정리한 것입니다.

![슬라이드 10 — 로그인과 확인 범위](assets/posts/ai-tool-explore-03-testfit/slide-10.jpg)

## 8. 어떻게 쓰나요? — 기본 사용법 5단계

처음 들어간 건축사·일반 사용자가 그대로 따라 할 수 있도록, 화면에서 본 순서대로 다섯 단계로 정리했습니다. **1~2단계는 직접 해 본 범위(비로그인), 3~5단계는 제품 소개와 공개 데모 기준**입니다.

**1단계 — 접속과 데모.** 주소창에 `testfit.io`를 입력해 첫 화면을 엽니다. 위쪽 메뉴 **Pricing**에서 플랜과 가격을 보고, **Product → Urban Planner** 페이지의 공개 데모에서 Street·Floors 슬라이더를 직접 움직여 봅니다. (로그인 없이 됩니다.)

**2단계 — 플랜 선택.** 가볍게 써 보려면 **Urban Planner $75/월/사용자** 또는 **Parking Solver $195/월/사용자**(월 결제, 언제든 취소)로 시작합니다. 조직 단위 자동 사업성·생성 설계가 필요하면 **Site Solver**(연 $15,000부터)를 **Book a Demo**로 상담합니다.

**3단계 — 대지 만들기.** 로그인해서 새 프로젝트를 열고, **필지 데이터·APN으로 선택**하거나 **직접 경계를 그려** 대지를 잡습니다. 도로를 배치하고, 필요하면 홍수·습지·토양 같은 제약 레이어를 켭니다.

**4단계 — 조건 넣고 생성 설계.** 건축 유형(아홉 가지 중 하나)을 고르고, **조닝(FAR·주차 비율·층수·후퇴선 등)** 과 세대 유형, 주차 기준을 넣습니다. 그러면 자동으로 여러 설계안이 만들어지고, 각 안의 **세대수·연면적·주차대수·yield on cost**를 나란히 비교합니다. 마음에 드는 안은 다시 생성해 다듬거나, 주차면·건물 깊이를 직접 고칩니다.

**5단계 — 내보내기와 검증.** 고른 안을 **Revit·CAD로 내보내고**, 물량 산출·보고서로 사업성을 정리합니다. 숫자는 반드시 국내 법규(건축법·조례·지구단위계획)와 현장 조건으로 다시 확인합니다. TestFit의 조닝·주차 기준은 미국 기준이며, 국내 조례는 직접 입력해야 합니다.

![슬라이드 11 — 기본 사용법 5단계](assets/posts/ai-tool-explore-03-testfit/slide-11.jpg)

## 9. 실무에서는 이 순서로 씁니다 — 5단계 흐름

TestFit의 기능을 실무의 다섯 단계로 묶으면 이렇게 됩니다.

| 단계 | 하는 일 | 화면에서 보는 것 | 결과 |
| --- | --- | --- | --- |
| ① | 대지 잡기 — 필지 선택 또는 경계 그리기 | 필지·도로·제약(홍수·토양) | 대상지 모델 |
| ② | 조건 넣기 — 유형, 조닝, 주차 기준 | FAR, 층수, 후퇴선, 주차 비율 | 설계 조건 |
| ③ | 생성 설계 — 여러 안 비교 | 세대수, 연면적, 주차대수, yield on cost, 효율 | 대안 비교표 |
| ④ | 다듬기 — 편집·재생성 | 주차면, 건물 깊이, 도로 | 최종 개념안 |
| ⑤ | 내보내기 — Revit·CAD, 물량·보고서 | 물량 산출, 보고서 | 사업성·설계 기초 자료 |

특히 ③에서 멈추지 말고 ⑤까지 가는 것이 중요합니다. TestFit이 보여 주는 숫자는 **미국 기준의 개념 설계 숫자**이고, 국내 인허가·법규 판단은 건축사와 허가권자 확인으로 이어져야 합니다.

## 10. 좋은 점과 주의할 점·한계

| 좋은 점 | 주의할 점·한계 |
| --- | --- |
| **대지→배치→주차→수익 자동 계산** — 조건을 바꾸면 숫자가 바로 따라 바뀐다 | **영어만 지원**하고 지원·교육은 미국 업무시간(9:00~17:00 CST)이다 |
| **생성 설계로 여러 안 비교** — 조건에 맞는 시나리오를 여러 개 뽑아 비교 | **무료 체험이 없다.** Urban Planner $75/월, Site Solver 연 $15,000부터 |
| **Revit·SketchUp·CAD 연동** — 모든 플랜에 포함 | 조닝·주차·토양 데이터는 **미국 중심**이다. 필지·홍수·조닝 데이터는 국가별로 없을 수 있다 |
| **물량 산출·수익(yield on cost)** — 초기 사업성 검토에 바로 쓴다 | 국내 건축법·조례·지구단위계획·평 단위가 자동 적용되지 않는다 |
| **공개 데모로 써 보기** — 로그인 없이 Urban Planner 데모를 움직여 볼 수 있다 | 데모는 샘플 블록이며, 내 대지에 대한 생성 설계는 로그인 후다 |

그 밖에 실무에서 알아 둘 것을 몇 가지 더 적습니다.

- **최종 설계·인허가 도구가 아닙니다.** 개념 단계의 사업성·매싱 검토 도구이고, 상세 설계와 인허가는 별도입니다
- **한국 사무소에서의 쓸모** — 국내 대지에 그대로 적용하기는 어렵지만, **대안을 여러 개 만들어 숫자로 비교하는 사고방식**과 보고서 구성은 참고할 만합니다. 해외(미국·캐나다·호주 등) 프로젝트나 글로벌 개발사의 사업성 검토 흐름을 이해하는 데 유용합니다
- **MCP 연결** — Site Solver에는 AI 비서에서 프롬프트로 편집 가능한 대지 계획을 만드는 MCP 연결이 포함되고, Parking Solver에서는 월 $100 애드온입니다
- **가격·구성은 바뀔 수 있습니다.** 2026-12-27 공식 요금 페이지 기준(달러)입니다

**실무 체크리스트** — TestFit을 써 보았다면, 다음 일곱 가지를 그대로 확인하시길 권합니다.

- [ ] 이 대지를 다룰 플랜(Urban Planner / Parking Solver / Site Solver)과 비용을 확인했다
- [ ] 조닝(FAR·주차 비율·층수·후퇴선)을 한국 조례 값으로 직접 입력했다
- [ ] 생성 설계 여러 안의 세대수·주차대수·연면적을 나란히 비교했다
- [ ] yield on cost·물량 산출의 비용 전제(미국 단가)를 확인했다
- [ ] Revit·SketchUp·CAD로 내보낸 뒤 치수·단위(피트/미터)를 확인했다
- [ ] 홍수·토양·조닝 데이터가 한국에는 없는 항목임을 기억했다
- [ ] 최종 판단은 국내 법규 원문, 현장, 허가권자 확인으로 남겨 두었다

## 11. 어떤 분께 먼저 추천하나

- **개발사업 예비검토 담당자** — 대지에 몇 세대·몇 대 주차가 나오는지 빠르게 여러 안으로 비교하고 싶은 분
- **해외 프로젝트를 하는 건축사사무소** — 미국·캐나다 등에서 개념 매싱·주차 계획을 자동화하고 싶을 때
- **시공사·토목기사·도시계획가** — 초기 물량 산출과 절토·성토 검토가 필요한 분
- **건축 AI 도구를 공부하는 건축사** — "생성 설계 + 사업성 숫자" 화면 구성을 참고하고 싶은 분

반대로, 국내 소규모 대지의 인허가 검토용으로 바로 쓰기는 어렵습니다. 그 자리는 여전히 국내 법규와 건축사의 검토입니다.

## 12. 정리 — 대지에 앉힌 숫자로 사업성을 읽는다

- TestFit은 **대지에 건물을 자동으로 앉혀 규모·주차·수익을 여러 안으로 비교하는** 미국 댈러스의 부동산 사업성 플랫폼입니다
- 핵심은 **"대지 → 조건 → 생성 설계 → 숫자 비교 → Revit·CAD"** 흐름입니다
- **무료 체험 없음** — Urban Planner $75/월/사용자, Parking Solver $195/월/사용자, Site Solver 연 $15,000/조직부터, Site Solver Portfolio 연 $20,000/조직부터 (달러)
- **영어만 지원, 미국 데이터 중심** — 글로벌 사용은 되지만 일부 데이터 레이어는 국가별로 없을 수 있습니다
- **공개 데모는 비로그인** — Urban Planner 페이지에서 Street·Floors를 움직여 GFA·FAR이 바뀌는 것을 직접 확인했습니다

앞서 다룬 랜드북(규칙)과 밸류맵(실거래·가격)에 TestFit(배치·규모·수익)을 나란히 두면, **"규칙 → 가격 → 설계안"** 세 단계가 모두 채워집니다. 다만 TestFit의 마지막 단계는 미국 기준이므로, 국내에서는 조례 값으로 바꿔 넣는 수고가 필요합니다.

다음 ④편에서는 호주 시드니의 Archistar를 같은 형식(쉬운 설명 → 실사 캡처 → 제미나이 슬라이드)으로 열어 보겠습니다.

![슬라이드 12 — 정리: 숫자로 보는 TestFit](assets/posts/ai-tool-explore-03-testfit/slide-12.jpg)

관련 글: [건축AI 도구 탐구 ① 랜드북(Landbook) — 지도에서 필지·규모·높이를 읽고, 고시 원문까지 쉽게 풀어보기](/posts/ai-tool-explore-01-landbook/) · [건축AI 도구 탐구 ② 밸류맵(ValueUpMap) — 토지·건물 실거래를 지도에서 읽고, AI로 시세와 건축설계까지](/posts/ai-tool-explore-02-valueupmap/) · [3분 14초 만에 다가구 도면 세트까지 — '머대노' 실전 시연](/posts/meodaeno-ai-architect-3min-design/)
