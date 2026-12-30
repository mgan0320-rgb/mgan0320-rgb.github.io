---
title: [건축AI 도구 탐구 ③] TestFit — 대지에 건물을 자동으로 앉혀 규모·주차·수익을 분 단위로 비교
date: 2026-12-27
order: 74
category: AI·자동화
sub_category: 건축AI 도구 탐구
tags: 건축AI, 건축AI 도구 탐구, TestFit, 테스트핏, 사업성검토, 생성설계, 주차계획, UrbanPlanner, SiteSolver, 해외건축AI
summary: 건물을 조금만 옮겨도 주차 칸을 처음부터 다시 센다. TestFit은 건물을 땅에 놓으면 몇 집, 몇 대인지 바로 셈해 준다고 한다. 공개된 화면에서 층수를 5층에서 7층으로 올려 보았다.
cover: assets/posts/ai-tool-explore-03-testfit/cover.jpg
cover_alt: [건축AI 도구 탐구 ③] TestFit — 대지에 건물을 자동으로 앉혀 규모·주차·수익을 분 단위로 비교 표지
slug: ai-tool-explore-03-testfit
---

땅 위에 건물을 그린다. 조금 옮긴다. 그러면 주차 칸이 달라진다. 다시 센다. 층을 하나 올린다. 또 센다. 건물을 옮기는 손을 따라 숫자가 저절로 바뀔 수는 없을까.

건축 AI 도구 스물두 개를 하나씩 직접 열어 보고 "자세히, 천천히, 쉽게" 풀어 쓰는 연재 **「건축AI 도구 탐구」**다. ③편은 **TestFit(테스트핏)**이다.

TestFit 첫 화면에는 이렇게 적혀 있다.

> **"Automate Site Plans. Accelerate Decisions."**
> **"대지 계획을 자동으로, 결정을 빠르게."**

그 아래에는 이런 말이 있다. "어떤 대지든 시험해 보고, 제약 조건을 이해하고, 마지막 주차면 하나까지 편집할 수 있는 AI가 만든 계획에서부터 사업 이야기를 시작하세요." 2026년 12월 27일 TestFit 공식 홈페이지(testfit.io) 첫 화면의 문장을 옮긴 것이다.

글은 세 부분으로 쓴다. **① 쉬운 설명 → ② 직접 찍은 화면 → ③ 제미나이(NotebookLM) 슬라이드.** ①~㉒편이 모두 이 순서다. ①편 랜드북은 규칙을, ②편 밸류맵은 값을 보여 주었다. TestFit은 **'이 땅에 건물을 어떻게 놓으면 몇 집, 몇 대가 되는가'**를 저절로 셈한다.

> **근거 안내.** 이 글은 2026-12-27 01:35~01:45(KST) 무렵 브라우저로 직접 연 TestFit 공식 홈페이지(testfit.io)와 제품 소개(Site Solver·Parking Solver·Urban Planner), 요금 페이지, 회사 소개, 그리고 홈페이지 안의 **Urban Planner 인터랙티브 데모**(거리 종류와 층수 슬라이더)를 근거로 썼다. 데모는 슬라이더를 직접 움직여 결과 숫자가 바뀌는 것까지 확인하고 캡처했다. 로그인·결제는 하지 않았으므로 실제 앱 안의 대지 그리기·생성 설계는 확인하지 못했고, 그 범위는 본문에 밝혀 두었다. 가격·기능은 바뀔 수 있어 결제 전 공식 페이지를 다시 확인하기를 권한다.

![표지 — 건축AI 도구 탐구 ③편 TestFit — 대지에 건물을 자동으로 앉혀 규모·주차·수익을 분 단위로 비교](assets/posts/ai-tool-explore-03-testfit/cover.jpg)

오른쪽 그림에 건물이 여러 채 있고 그 사이가 주차장이다. 건물을 옮기면 주차장도 달라진다. TestFit이 그것을 대신 셈한다.

![슬라이드 1 — 건축AI 도구 탐구 ③ TestFit](assets/posts/ai-tool-explore-03-testfit/slide-01.jpg)

그림의 네 귀퉁이에 이름표가 있다. 땅의 테두리, 건물, 주차, 수익이다. 이 넷을 한꺼번에 본다.

## 1. 한눈에 보는 TestFit

TestFit을 표 한 장에 담았다.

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

다섯째 줄의 주황 숫자가 값이다. 달러다. 넷째 줄도 본다. 영어만 되고 도움은 미국 낮 시간에 받는다.

## 2. TestFit은 무엇인가 — 대지 위에 건물을 앉혀 보는 계산기

TestFit은 **땅에 건물을 저절로 앉혀 보고 "가장 많이 지을 수 있는 방법"을 여러 가지로 보여 주는 도구**다.

보통은 땅의 테두리를 그리고, 층수와 건물 깊이를 정한다. 주차 칸을 하나하나 센다. 모자라지 않는지 계산기를 두드린다. TestFit은 이것을 대신 한다. 땅의 테두리·층수·쓰임을 넣으면 건물과 주차장을 놓아 준다. 하나를 바꾸면 몇 집인지, 넓이가 얼마인지, 몇 대인지, 얼마를 버는지가 바로 바뀐다. 홈페이지는 이렇게 소개한다.

> "어떤 대지든 시험해 보고, 제약 조건을 이해하고, 마지막 주차면 하나까지 편집할 수 있는 AI가 만든 계획에서부터 사업 이야기를 시작하세요. … 대지 하나에 대한 하나의 계획을, 수익·비용·토공량이 담긴 채로 거래 팀 모두가 함께 본다."

이 도구를 만든 이야기도 있다. **Clifton Harness**(CEO)는 개발회사에서 일했다. 아파트가 몇 집인지, 주차 칸이 몇 개인지 세는 일에 지쳤다. 그래서 예전에 같은 방을 쓰던 개발자 **Ryan Griege**(CTO)에게 "더 빨리 할 수 있게 해 달라"고 부탁했다. Ryan Griege는 **2016년 초**에 함께하게 되었다. 처음 만든 것은 화면도 없이 글자만 치는 프로그램이었다고 한다. 지금은 개발업자, 건축가, 도시계획가, 토목기사, 시공사가 함께 쓴다.

홈페이지에는 "6,200+ 사용자가 TestFit으로 거래를 수주한다"고 적혀 있다. 소개 페이지에는 "6,600+ 사용자가 신뢰한다", "주 1,500+ 건의 거래를 평가한다"고 적혀 있다. 요금 페이지에는 "주 650+ 건"이라고 되어 있다. 페이지마다 숫자가 다르다. 적힌 그대로 옮겼다.

![슬라이드 3 — TestFit은 무엇인가](assets/posts/ai-tool-explore-03-testfit/slide-03.jpg)

왼쪽에 땅의 조건을 넣는다. 가운데 동그라미에서 건물과 주차가 만들어진다. 오른쪽 사람들이 같은 그림을 본다.

## 3. 핵심 기능 다섯 가지 — 쉽게 풀어보기

### ① Site Solver — 대지에서 사업성까지 자동 배치

가장 비싼 제품이 **Site Solver**다. 땅은 필지 자료나 APN(미국의 땅 번호)으로 고르거나 직접 그린다. 물에 잠기는 곳과 습지(ESRI 연계), 흙 자료(SSURGO)를 깔아 본다. 이어서 **그 동네의 건축 규칙(FAR, 주택 밀도, 주차 비율)**을 넣는다. FAR은 우리의 용적률과 비슷한 말이다. 그러면 AI가 건물을 놓고 계단·엘리베이터·방화벽 자리를 잡아 여러 안을 만든다.

- **땅 고르기**: 필지 자료·APN으로 고르기, 직접 그리기, 도로 놓기
- **땅의 걸림돌**: 홍수·습지(ESRI), 흙 자료(SSURGO). 어떤 흙인지, 지하수와 단단한 바위가 얼마나 깊은지, 얼마나 기울었는지 본다
- **규칙**: 건축 규칙(FAR, 주차 비율), 오르내리는 길(계단·방화벽·엘리베이터), 저절로 놓기와 손으로 놓기
- **땅 깎고 메우기**(cut and fill): 비탈진 땅에서 흙을 가장 적게 옮기는 자리를 찾는다
- **돈 셈하기**: 땅값·공사비·그 밖의 돈·번 돈을 넣고 FAR, 주차 비율, yield on cost(들인 돈에 견준 수익) 순서로 늘어놓는다
- **얼마나 드는지 세기**: 넓이·집 수·주차 수, 여러 사업을 모은 지도
- **내보내기**: Revit·CAD로 보낸다(홈페이지 "Export to Revit and CAD")

![슬라이드 4 — ① Site Solver](assets/posts/ai-tool-explore-03-testfit/slide-04.jpg)

네 줄을 위에서 아래로 읽는다. 땅을 고르고, 걸림돌을 보고, 규칙을 넣고, 여러 안을 받는다.

### ② Parking Solver와 Urban Planner

**Parking Solver**는 주차장을 그리는 도구다. 건물 덩어리 옆에 주차 칸을 놓으면 몇 대인지 바로 센다. 칸 크기와 차가 다니는 길의 폭도 정한다. **Urban Planner**는 동네 한 덩어리를 그리는 도구다. 인터넷 창에서 돌아간다. 도로, 건축 규칙, 남이 지나다닐 수 있는 땅(easement), 건물 덩어리가 한곳에 있다. 도로 하나를 옮기면 모든 블록을 다시 셈해 **FAR·건폐율·밀도**가 바뀐다.

![슬라이드 5 — ② Parking Solver와 Urban Planner](assets/posts/ai-tool-explore-03-testfit/slide-05.jpg)

왼쪽은 주차장을 한 칸씩 그린다. 오른쪽은 동네를 통째로 그린다. 보는 크기가 다르다.

### ③ 대지를 다루는 9가지 유형

다룰 수 있는 건물은 아홉 가지다.

- **Multi-Family** 여러 집이 사는 건물: 주차장 위에 올린 것(podium), 주차장을 둘러싼 것(wrap), 중간 높이
- **Garden** 낮은 아파트: 계단으로 오르는 것(walk-up), 엘리베이터가 있는 것, 55+ 커뮤니티
- **Subdivision** 단지 나누기: 땅·도로·집 종류
- **Low-Density** 드문드문 짓는 집: 타운하우스, 듀플렉스, 코티지 코트
- **Industrial** 공장·창고: 크로스도크, 라스트마일, 소형 베이, LTL
- **Data Center** 데이터센터: 컴퓨터 방, 마당, 전기
- **Retail** 가게: 패드, 그로서리, 드라이브스루
- **Hotel** 호텔: 객실, 포디엄·타워
- **Parking** 주차장: 땅 위와 건물 안, 한 칸씩

미국 말이라 낯설다. **"건물 종류마다 놓는 방법과 주차를 세는 규칙이 따로 있다"**고 알면 된다.

![슬라이드 6 — 대지를 다루는 9가지 유형](assets/posts/ai-tool-explore-03-testfit/slide-06.jpg)

건물 그림이 아홉 개다. 9번 주차장도 하나의 건물로 친다. 집이 아닌 것이 절반이 넘는다.

### ④ 생성 설계(Generative Design)와 물량 산출

Site Solver가 가장 잘하는 것은 **생성 설계**다. 조건을 넣으면 AI가 여러 안을 만든다. 사람이 생각하지 못한 것도 나온다. 마음에 드는 것을 고르면 비슷한 것을 다시 만들어 다듬는다. **NRSF(빌려줄 수 있는 넓이), 효율, yield on cost(들인 돈에 견준 수익)**로 견준다. 넓이·집 수·주차 수도 세어 준다(**quantity takeoff**). 공사비를 처음 어림할 때 쓴다. 홈페이지는 "주차면 하나까지 편집"이라고 거듭 말한다. AI가 만든 것을 사람이 손으로 고칠 수 있다는 뜻이다.

### ⑤ 누가 쓰나 — 역할별 효과

개발하는 사람, 건축가, 시공사, 토목기사가 같은 그림을 함께 본다고 한다. 홈페이지에는 **2026 TestFit ROI 보고서**(손님에게 물어본 것)의 숫자가 있다.

- **개발업자**: 한 건을 살필 때 **16.7시간** 덜 든다
- **건축가**: **92%**가 "일을 더 따냈다"고 했다
- **시공사**: 한 건에 **15시간 이상** 덜 든다
- **토목기사**: 한 건에 **16시간 이상** 덜 든다
- **도시계획가**: 한 건에 **8.9시간** 덜 들고, **78%**가 "사업성 검토의 정확도가 높아졌다"고 했다

손님 이야기도 있다. RBA Architects는 "TestFit으로 프로젝트 수수료 75만 달러($750K) 이상을 땄다"고 했다. TruSteel Buildings는 "예전 60~80시간 걸리던 일을 2시간에 끝내 연 400건 이상을 한다"고 했다. Upper Merion Township의 도시계획가는 "SketchUp으로 하루 걸리던 일을 공청회에서 15분 만에 실시간으로 보여 준다"고 했다. 모두 회사가 홈페이지에 올린 말이다.

## 4. 실사 캡처로 화면 짚어보기

2026년 12월 27일 새벽에 TestFit 홈페이지를 **직접 열었다. 누구나 만져 볼 수 있는 Urban Planner 화면에서 단추를 움직이며** 찍었다. 로그인과 결제는 하지 않았다.

### 캡처 ① 메인 화면 — 문장보다 그림이 먼저입니다

![캡처 1 — TestFit 공식 홈페이지 첫 화면. 왼쪽에 「REAL ESTATE FEASIBILITY PLATFORM」, 「Automate Site Plans. Accelerate Decisions.」 제목과 「Watch a Demo」 버튼, 오른쪽에 사각형 주거동 매싱 그림과 함께 Units 350, Beds 472, Stalls Required 525, Parking Stalls 420, SF per Stall 299.12, Stalls per Unit 1.42 숫자 카드가 떠 있다. 위쪽 메뉴는 Product·Solutions·Resources·Pricing·Sign In·Talk to Sales](assets/posts/ai-tool-explore-03-testfit/capture-home.jpg)

직접 찍은 첫 화면이다. 건물 두 덩어리에 파란 선이 그려져 있다. 그림 위 작은 칸에서 350이 집의 수다.

첫 화면은 검은 바탕이다. **"Automate Site Plans. Accelerate Decisions."**라는 큰 제목과 **「Watch a Demo」** 버튼, 건물 덩어리 그림이 나온다. 그림 위에 **Units 350 · Beds 472 · Stalls Required 525**가 떠서 계속 바뀐다. 350집, 침대 472개, 있어야 할 주차 525대라는 뜻이다. 아래에는 Parking Stalls 420, SF per Stall 299.12, Stalls per Unit 1.42도 있다. 주차 한 칸이 얼마나 넓은지까지 보여 준다.

### 캡처 ② 제품 화면 — 세 가지 제품이 한 줄에

![캡처 2 — TestFit 홈페이지의 TestFit Products 절. 세 카드가 나란히 놓여 있다. 왼쪽 Site Solver는 「Detailed building layouts and generative design across every typology」, 가운데 Parking Solver는 「Editable parking layouts with real stall counts, on top of live massing」, 오른쪽 Urban Planner는 「Browser-based massing with tabulations that update as you model」, 각각 Explore 버튼이 있다](assets/posts/ai-tool-explore-03-testfit/capture-products.jpg)

카드 셋의 그림이 다르다. 왼쪽은 건물 덩어리, 가운데는 주차 칸, 오른쪽은 갈색 동네다. 무엇을 그릴지 보고 고른다.

조금 내리면 **Site Solver · Parking Solver · Urban Planner**가 카드로 나란히 있다. 「Explore …」 버튼을 누르면 자세한 페이지로 간다. 맨 아래에는 "Built for the Deal Team — One site plan for everyone on the deal, with the yield, cost and grading built in"이라고 적혀 있다. 함께 일하는 모두가 그림 한 장을 본다는 말이다.

### 캡처 ③ 공개 데모 — 슬라이더를 움직여 보니

![캡처 3 — TestFit Urban Planner 페이지의 공개 인터랙티브 데모를 직접 움직인 화면. Street를 Avenue로 바꾸고 Floors를 7로 올리자 왼쪽 3D 블록 매싱이 다시 그려졌고, 아래 숫자는 GFA 2,409,800 sf, FAR 4.48, Coverage 64%, Courtyards 8로 바뀌었다. 오른쪽에는 Building depth 66 ft, Courtyard aspect ratio 1.20, Floors 7, Setback 10 ft, Footprint 344,300 sf, Height 84 ft와 「Try it on your own site」 버튼이 있다](assets/posts/ai-tool-explore-03-testfit/capture-demo.jpg)

내가 단추를 움직인 화면이다. 색이 다른 덩어리 네 개가 7층이 되었다. 왼쪽 아래 숫자가 그때 함께 바뀌었다.

Urban Planner 페이지 가운데에 **「Change the Rules, Watch the Buildings Respond」(규칙을 바꾸면 건물이 따라 움직인다)**라는 화면이 있다. 로그인 없이 만져 볼 수 있다. 처음에는 Floors 5, GFA 1,721,300 sf, FAR 3.20, Coverage 64%, Courtyards 8이었다. **Street를 Avenue로 바꾸고 Floors를 7로 올렸다.** 건물이 다시 그려지고 숫자가 **GFA 2,409,800 sf, FAR 4.48, Coverage 64%, Courtyards 8, Footprint 344,300 sf, Height 84 ft**로 바뀌었다. GFA는 모든 층을 더한 넓이, sf는 미국에서 쓰는 넓이 단위다. 층을 올리면 넓이와 FAR이 바로 따라 오른다. 오른쪽 아래에는 "Try it on your own site — $75 per user a month · billed monthly · cancel anytime" 버튼이 있다.

![슬라이드 7 — 홈페이지에서 직접 눌러 본 Urban Planner 데모](assets/posts/ai-tool-explore-03-testfit/slide-07.jpg)

왼쪽이 처음, 오른쪽이 바꾼 뒤다. 5층을 7층으로 올렸다. FAR이 3.20에서 4.48이 되었다. 64%는 그대로다. 건물이 땅을 덮은 자리는 바뀌지 않았다.

### 캡처 ④ 가격 화면 — 네 가지 플랜

![캡처 4 — TestFit Pricing 페이지. TESTFIT PRICING 「Pick the Plan That Fits Your Deals」 아래 네 카드가 놓여 있다. For individuals: Urban Planner $75/month per user, billed monthly, Parking Solver $195/month per user. For teams: Site Solver Starting at $15,000/year per org, billed annually. For large organizations: Site Solver Portfolio Starting at $20,000/year per org. 각 카드에 Buy Now 또는 Book a Demo 버튼이 있다](assets/posts/ai-tool-explore-03-testfit/capture-pricing.jpg)

네 칸 가운데 왼쪽 둘은 사람마다, 오른쪽 둘은 회사마다 값을 낸다. 왼쪽 둘에만 바로 사는 주황 단추가 있다.

「Pricing」을 누르면 네 칸이 나온다. 자세한 것은 6절 표에 옮겼다.

![슬라이드 8 — 누가 쓰나: 역할별 효과 (2026 ROI 보고서)](assets/posts/ai-tool-explore-03-testfit/slide-08.jpg)

줄마다 하는 일이 다른 사람이다. 둘째 줄 건축가만 시간이 아니라 일을 더 땄다는 비율이다. 모두 회사가 물어서 모은 숫자다.

## 5. 홈페이지에서 직접 눌러 본 순서

로그인하지 않고 할 수 있는 것은 **제품과 요금 읽기**, **Urban Planner 화면 만져 보기**까지다. 해 본 차례대로 적었다.

| 단계 | 화면 | 보이는 것 |
| --- | --- | --- |
| 1 | 첫 화면 | "Automate Site Plans. Accelerate Decisions.", Watch a Demo, Units·Beds·Stalls Required 숫자 카드 |
| 2 | TestFit Products | Site Solver · Parking Solver · Urban Planner 세 제품 카드 |
| 3 | Urban Planner 페이지 | 지구·블록 매싱 소개, 6단계 설명, 공개 데모 |
| 4 | 공개 데모 | Street(Avenue), Floors 7 → GFA 2,409,800 sf · FAR 4.48 · Coverage 64% · Height 84 ft |
| 5 | Pricing | Urban Planner $75/월, Parking Solver $195/월, Site Solver 연 $15,000부터, Portfolio 연 $20,000부터 |
| 6 | Sign In | app.testfit.io → auth.testfit.io 이메일 로그인 화면 (여기서 멈춤) |

## 6. 유료인가요, 무료인가요?

**공짜로 써 볼 수 없는 유료 도구**다. 요금 페이지에 "Is there a free trial? — There is no free trial. Urban Planner and Parking Solver are billed monthly, so you can try one for a month and cancel anytime."이라고 적혀 있다. 한 달 돈을 내고 써 본 뒤 그만둘 수 있다는 말이다. 2026년 12월 27일 공식 요금 페이지(testfit.io/pricing)를 보고 적었다.

| 플랜 | 가격 | 무엇을 할 수 있나 | 누구에게 |
| --- | --- | --- | --- |
| **Urban Planner** | **$75/월/사용자** (월 결제) | 지구 단위 매싱 스터디 — 2D·3D 매싱, 도로 배치와 밀도 계산, 모델링 중 yield 확인 | 개인 (도시계획·지구 단위) |
| **Parking Solver** | **$195/월/사용자** (월 결제, Urban Planner 포함) | 주차장 배치 자동 생성, 주차면 크기·차로 폭 설정, 주차 스터디·간이 사업성 | 개인 (주차 스터디) |
| **Site Solver** | **연 $15,000/조직부터** (연 결제, 데모 예약) | 조직 인원 무제한, 멀티패밀리·산업·리테일 등 상세 유형, 생성 설계, 자체 세대 유형, MCP, 전담 온보딩·계정 매니저, Site Intelligence 포함 | 팀 (자동 사업성·딜 평가) |
| **Site Solver Portfolio** | **연 $20,000/조직부터** (연 결제, 데모 예약) | Site Solver 포함, 볼륨 할인, SSO, 분기 리뷰, Pro Forma 포함 | 대형 조직 (포트폴리오 평가) |

더 붙일 수 있는 것도 있다.

- **Site Intelligence +$150/월**: 건축 규칙과 환경 자료, 땅 깎고 메우기, 전기·수도 지도
- **Pro Forma +$170/월**: 설계를 바꾸면 따라 바뀌는 수입·지출 표(pro forma), 내 엑셀 가져오기
- **MCP Connection +$100/월**: 클로드 같은 AI에 TestFit을 꽂아 말로 땅 그림을 만들기 (Site Solver에는 포함)

표를 읽을 때 알아 둘 것이다.

- **어느 것을 사도 Revit·SketchUp과 이어진다**(FAQ). 홈페이지에도 "Export to Revit and CAD"가 있다
- **Urban Planner·Parking Solver는 한 사람마다**, **Site Solver는 회사 하나마다(몇 명이든)** 돈을 낸다
- **공짜로 어디까지**: 홈페이지, 제품 소개, 요금, **Urban Planner 만져 보기 화면**, 무료 계산기 페이지(FAR 계산기·절토·성토 비용 계산기·대지 분석 체크리스트)는 로그인 없이 본다. 무료 계산기 페이지에는 설명과 신청하는 칸(JavaScript 필요)만 있었다. 바로 셈하는 화면은 보이지 않았다
- **공짜로 써 보기 없음**: Urban Planner·Parking Solver는 한 달 돈을 내고 써 본 뒤 그만둔다. Site Solver는 "Book a Demo"로 상담한다
- **확인하지 못한 것**: 앱 안에서 몇 초 만에 몇 개를 만드는지, 땅을 그리고 내보내는 화면은 보지 못했다

![슬라이드 9 — 요금제: 유료인가요, 무료인가요?](assets/posts/ai-tool-explore-03-testfit/slide-09.jpg)

왼쪽 75달러와 오른쪽 15,000달러는 낱말이 다르다. 앞은 한 달, 뒤는 한 해다. 오른쪽 아래 주황 띠에 공짜 체험이 없다고 적혀 있다.

## 7. 로그인과 확인 범위 — 어디까지 열어 봤나

「Sign In」을 누르면 **app.testfit.io**에서 **auth.testfit.io/u/login/identifier**의 로그인 화면(이메일 입력)으로 간다. 아래에 Sign up(계정 만들기)이 있다.

> **어디까지 열어 봤나.** 저는 2026-12-27 01:35~01:45(KST) 무렵 로그인·결제 없이 브라우저로 **홈페이지 첫 화면, 제품 소개(Site Solver·Parking Solver·Urban Planner), 요금 페이지, 회사 소개, Urban Planner 공개 데모(슬라이더 조작), 무료 계산기 페이지, 로그인 화면**까지만 열어 보았다. 계정을 만들지 않았으므로 **앱 안의 대지 그리기·생성 설계 실행·물량 산출·Revit/CAD 내보내기는 하지 못했다.** 그 아래 8절의 3~5단계는 제품 소개와 공개 데모를 기준으로 정리한 것이다.

![슬라이드 10 — 로그인과 확인 범위](assets/posts/ai-tool-explore-03-testfit/slide-10.jpg)

왼쪽은 내가 본 것, 오른쪽은 로그인해야 하는 것이다. 맨 아래 주황 칸이 중요하다. 우리 법은 저절로 들어가지 않는다.

## 8. 어떻게 쓰나요? — 기본 사용법 5단계

처음 쓰는 사람이 따라 할 수 있게 다섯 걸음으로 적었다. **1~2단계는 내가 해 본 것(로그인 안 함), 3~5단계는 제품 소개를 보고 적은 것**이다.

**1단계. 들어가 만져 본다.** 주소창에 `testfit.io`를 넣는다. 위쪽 **Pricing**에서 값을 본다. **Product → Urban Planner** 페이지에서 Street·Floors 단추를 움직여 본다. (로그인 없이 된다.)

**2단계. 무엇을 살지 고른다.** 가볍게 써 보려면 **Urban Planner $75/월/사용자** 또는 **Parking Solver $195/월/사용자**(월 결제, 언제든 취소)다. 회사에서 여러 안을 저절로 만들고 싶다면 **Site Solver**(연 $15,000부터)를 **Book a Demo**로 상담한다.

**3단계. 땅을 만든다.** 로그인해 새 일을 연다. **필지 자료·APN으로 고르거나** **직접 그린다.** 도로를 놓고, 필요하면 홍수·습지·흙 자료를 켠다.

**4단계. 조건을 넣고 여러 안을 받는다.** 건물 종류(아홉 가지 중 하나)를 고른다. **건축 규칙(FAR·주차 비율·층수·후퇴선 등)** 과 집 종류, 주차 기준을 넣는다. 여러 안이 나오면 **집 수·넓이·주차 수·yield on cost**를 나란히 본다. 마음에 드는 것은 다시 만들어 다듬거나 손으로 고친다.

**5단계. 내보내고 다시 확인한다.** 고른 안을 **Revit·CAD로 보내고** 수량과 보고서를 정리한다. 숫자는 우리 법(건축법·조례·지구단위계획)과 현장에 맞춰 꼭 다시 본다. TestFit의 규칙은 미국 것이다. 우리 조례는 손으로 넣어야 한다.

![슬라이드 11 — 기본 사용법 5단계](assets/posts/ai-tool-explore-03-testfit/slide-11.jpg)

화살표 모양 칸이 다섯 개다. 2번까지는 돈을 내지 않고 한다. 3번에서 가입하고 값을 낸다.

## 9. 실무에서는 이 순서로 씁니다 — 5단계 흐름

일하는 순서로 묶으면 이렇다.

| 단계 | 하는 일 | 화면에서 보는 것 | 결과 |
| --- | --- | --- | --- |
| ① | 대지 잡기 — 필지 선택 또는 경계 그리기 | 필지·도로·제약(홍수·토양) | 대상지 모델 |
| ② | 조건 넣기 — 유형, 조닝, 주차 기준 | FAR, 층수, 후퇴선, 주차 비율 | 설계 조건 |
| ③ | 생성 설계 — 여러 안 비교 | 세대수, 연면적, 주차대수, yield on cost, 효율 | 대안 비교표 |
| ④ | 다듬기 — 편집·재생성 | 주차면, 건물 깊이, 도로 | 최종 개념안 |
| ⑤ | 내보내기 — Revit·CAD, 물량·보고서 | 물량 산출, 보고서 | 사업성·설계 기초 자료 |

③에서 멈추지 말고 ⑤까지 간다. TestFit의 숫자는 **미국 규칙으로 어림한 숫자**다. 우리나라에서 허가가 나는지는 건축사가 살피고 허가하는 곳에 확인해야 한다.

## 10. 좋은 점과 주의할 점·한계

| 좋은 점 | 주의할 점·한계 |
| --- | --- |
| **대지→배치→주차→수익 자동 계산** — 조건을 바꾸면 숫자가 바로 따라 바뀐다 | **영어만 지원**하고 지원·교육은 미국 업무시간(9:00~17:00 CST)이다 |
| **생성 설계로 여러 안 비교** — 조건에 맞는 시나리오를 여러 개 뽑아 비교 | **무료 체험이 없다.** Urban Planner $75/월, Site Solver 연 $15,000부터 |
| **Revit·SketchUp·CAD 연동** — 모든 플랜에 포함 | 조닝·주차·토양 데이터는 **미국 중심**이다. 필지·홍수·조닝 데이터는 국가별로 없을 수 있다 |
| **물량 산출·수익(yield on cost)** — 초기 사업성 검토에 바로 쓴다 | 국내 건축법·조례·지구단위계획·평 단위가 자동 적용되지 않는다 |
| **공개 데모로 써 보기** — 로그인 없이 Urban Planner 데모를 움직여 볼 수 있다 | 데모는 샘플 블록이며, 내 대지에 대한 생성 설계는 로그인 후다 |

일할 때 알아 둘 것을 더 적는다.

- **설계를 끝내거나 허가를 받는 도구가 아니다.** 처음에 얼마나 지을지 어림하는 도구다. 자세한 설계와 허가는 따로다
- **우리 사무소에서는**: 우리나라 땅에 그대로 쓰기는 어렵다. 그래도 **여러 안을 만들어 숫자로 견주는 방법**과 보고서 모양은 배울 만하다. 미국·캐나다·호주에서 하는 일이나 외국 개발회사가 일하는 방법을 알고 싶을 때도 쓸모 있다
- **AI와 잇기(MCP)**: Site Solver에는 AI에게 말해 땅 그림을 만드는 기능이 들어 있다. Parking Solver에서는 월 $100을 더 낸다
- **값과 기능은 바뀔 수 있다.** 2026-12-27 공식 요금 페이지(달러)를 보고 적었다

**할 때 하나씩 확인할 것.** TestFit을 써 보았다면 이 일곱 가지를 본다.

- [ ] 무엇을 살지(Urban Planner / Parking Solver / Site Solver)와 값을 확인했다
- [ ] 건축 규칙(FAR·주차 비율·층수·후퇴선)을 우리 조례 값으로 직접 넣었다
- [ ] 여러 안의 집 수·주차 수·넓이를 나란히 견주었다
- [ ] yield on cost와 수량에 쓴 값(미국 단가)을 확인했다
- [ ] Revit·SketchUp·CAD로 보낸 뒤 치수와 단위(피트/미터)를 확인했다
- [ ] 홍수·흙·건축 규칙 자료가 우리나라에는 없다는 것을 기억했다
- [ ] 마지막 결정은 우리 법 원문, 현장, 허가하는 곳에 남겨 두었다

## 11. 어떤 분께 먼저 추천하나

- **개발을 미리 살피는 분**: 몇 집, 몇 대가 되는지 여러 안으로 빨리 견주고 싶을 때
- **외국 일을 하는 건축사사무소**: 미국·캐나다에서 건물 덩어리와 주차를 빨리 잡고 싶을 때
- **시공사·토목기사·도시계획가**: 처음에 수량과 흙 옮기는 양을 알고 싶을 때
- **건축 AI를 공부하는 건축사**: 그림과 숫자를 한 화면에 놓는 방법을 보고 싶을 때

우리나라의 작은 땅에서 허가를 살피는 데 바로 쓰기는 어렵다. 그 일은 우리 법을 보는 건축사가 한다.

## 12. 정리 — 대지에 앉힌 숫자로 사업성을 읽는다

여러 안을 견줄 때는 크기만 보지 않는다. 사람과 차가 드나드는 길, 셈에 넣은 값도 함께 본다. 빨리 나온 안일수록 그 땅의 규칙과 다시 맞춰 본다.

- TestFit은 **땅에 건물을 저절로 놓고 크기·주차·수익을 여러 안으로 견주는** 미국 댈러스의 도구다
- **"땅 → 조건 → 여러 안 → 숫자 견주기 → Revit·CAD"** 순서로 쓴다
- **공짜로 써 보기 없음**: Urban Planner $75/월/사용자, Parking Solver $195/월/사용자, Site Solver 연 $15,000/조직부터, Site Solver Portfolio 연 $20,000/조직부터 (달러)
- **영어만 되고 미국 자료가 많다**: 다른 나라에서도 쓰지만 없는 자료가 있을 수 있다
- **만져 보는 화면은 로그인이 필요 없다**: Street·Floors를 움직이니 GFA·FAR이 바뀌는 것을 직접 보았다

랜드북(규칙)과 밸류맵(값)에 TestFit(놓아 보기)을 더하면 **"규칙 → 가격 → 설계안"** 이 이어진다. 층을 올리는 손을 따라 숫자가 바뀌는 것은 정말 보았다. 다만 그 숫자는 미국 규칙이다. 우리 땅에 쓰려면 조례 값으로 바꿔 넣어야 한다.

④편에서는 호주 시드니의 Archistar를 같은 순서로 열어 본다.

![슬라이드 12 — 정리: 숫자로 보는 TestFit](assets/posts/ai-tool-explore-03-testfit/slide-12.jpg)

왼쪽 위는 직접 움직여 본 결과다. 가운데 띠에 걸리는 점 셋이 모여 있다. 공짜 체험이 없고, 영어뿐이고, 미국 자료가 많다.

함께 읽을 글: [건축AI 도구 탐구 ① 랜드북(Landbook) — 지도에서 필지·규모·높이를 읽고, 고시 원문까지 쉽게 풀어보기](/posts/ai-tool-explore-01-landbook/) · [건축AI 도구 탐구 ② 밸류맵(ValueUpMap) — 토지·건물 실거래를 지도에서 읽고, AI로 시세와 건축설계까지](/posts/ai-tool-explore-02-valueupmap/) · [3분 14초 만에 다가구 도면 세트까지 — '머대노' 실전 시연](/posts/meodaeno-ai-architect-3min-design/)
