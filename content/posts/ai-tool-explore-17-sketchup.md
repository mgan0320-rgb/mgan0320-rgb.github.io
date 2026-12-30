---
title: [건축AI 도구 탐구 ⑰] SketchUp(Trimble) — 3D 모델링 소프트웨어와 Claude용 MCP 커넥터
date: 2026-12-27
order: 98
category: AI·자동화
sub_category: 건축AI 도구 탐구
tags: 건축AI, 건축AI 도구 탐구, SketchUp, 스케치업, Trimble, 트림블, 3D모델링, LayOut, MCP, Claude커넥터, SketchUpFree, SketchUpAI, 3D Warehouse, Extension Warehouse
summary: AI에게 "2층 집을 만들어 줘"라고 말하면 3D 파일이 나온다고 한다. 스케치업에 Claude를 잇는 도구가 생겼다. 무엇이 되고 무엇이 안 되는지 공식 안내를 읽고 정리했다.
cover: assets/posts/ai-tool-explore-17-sketchup/cover.jpg
cover_alt: 건축AI 도구 탐구 ⑰ SketchUp(Trimble) — 3D 모델링 소프트웨어와 Claude용 MCP 커넥터 표지
slug: ai-tool-explore-17-sketchup
---

네모를 그린다. 위로 쭉 당긴다. 상자가 된다. 상자 위에 지붕을 얹는다. 스케치업으로 집을 만드는 방법이다. 그런데 이제는 말로도 된다고 한다. "박공지붕이 있는 2층 집을 만들어 줘." 정말 그것만으로 집이 나올까.

건축 AI 도구 스물두 개를 하나씩 열어 "자세히, 천천히, 쉽게" 풀어 쓰는 연재 **「건축AI 도구 탐구」** ⑰편은 **SketchUp(Trimble)** 이다. 우리말로 스케치업이라고 읽는다. 컴퓨터로 건물 모형을 만드는 프로그램이다.

SketchUp 공식 홈페이지 첫 화면에는 이렇게 적혀 있다.

> **"Bring your vision to life."**
> **"Effortlessly turn creative ideas into buildable 3D models with Trimble SketchUp—intuitive, professional-grade 3D modeling software trusted by architects, builders and designers worldwide."**

2026년 12월 27일 **sketchup.trimble.com/en** 첫 화면에서 본 문장이다. 머릿속 생각을 지을 수 있는 3D로 바꿔 준다는 뜻이다. 홈페이지에는 **"SketchUp 2027 is here"** 라며 새 버전도 알리고 있었다.

글은 세 부분으로 쓴다. **① 쉬운 설명 → ② 직접 찍은 화면 → ③ 슬라이드.** ⑰편 슬라이드 12장은 **공식 페이지에서 찍은 화면과 거기 적힌 문구**로 만들었다. SketchUp은 **Trimble ID로 로그인**해야 모형 만드는 화면(`app.sketchup.com/app`)이 열린다. 그래서 이번에는 **로그인 없이 보이는 공식 홈 · 요금 페이지 · Claude Connector 글 · Trimble Identity 로그인 화면**까지 찍었다. 모형을 만드는 화면과 Connector를 돌리는 일은 로그인해야 해서 **미확인**이다.

> **근거 안내.** 이 글은 2026-12-27 08:38~08:39(KST) 무렵 브라우저로 직접 연 SketchUp 공식 홈페이지(sketchup.trimble.com/en), 요금 페이지(plans-and-pricing), Claude Connector 공식 블로그 글, SketchUp Connector 도움말(help.sketchup.com)을 근거로 썼다. `app.sketchup.com/app`은 **id.trimble.com Trimble Identity 로그인 화면**에서 멈춰, 로그인 없이 모델링·Connector를 실행하지는 못했다. 회원가입·결제는 하지 않았다. 가격·기능은 바뀔 수 있어 도입 전 공식 페이지를 다시 확인하시길 권한다.

![표지 — 건축AI 도구 탐구 ⑰편 SketchUp(Trimble) — 3D 모델링 소프트웨어와 Claude용 MCP 커넥터](assets/posts/ai-tool-explore-17-sketchup/cover.jpg)

오른쪽은 저녁에 불이 켜진 건물이다. SketchUp 첫 화면에 있는 그림이다. 이런 건물도 네모를 그려 당기는 일에서 시작한다.

![슬라이드 1 — 건축AI 도구 탐구 ⑰ SketchUp (Trimble)](assets/posts/ai-tool-explore-17-sketchup/slide-01.jpg)

왼쪽 글에서 'Claude용 MCP 커넥터'를 본다. 이번 편의 새 이야기는 이것이다. 말로 모형을 만들게 해 주는 연결 도구다.

## 1. 한눈에 보는 SketchUp

SketchUp을 표 한 장에 담았다.

| 항목 | 내용 |
| --- | --- |
| 이름 | SketchUp (Trimble SketchUp) · 최신 버전 **SketchUp 2027** |
| 운영 | Trimble(트림블) |
| 분야 | 건축 · 시공 · 인테리어 · 조경 · 도시계획 **3D 모델링 소프트웨어** (Web · iPad · Desktop) |
| 요금 | **SketchUp Free 무료(비상업용)** ~ **Studio $71.58/월·사용자** (연간 결제, 세금·부가세 별도) |
| 사이트 | https://sketchup.trimble.com/en |
| 확인일 | 2026-12-27 (KST) |

![슬라이드 2 — 한눈에 보는 SketchUp](assets/posts/ai-tool-explore-17-sketchup/slide-02.jpg)

왼쪽 아래 요금 칸을 본다. 공짜부터 한 달 71.58달러까지 있다. 작은 글씨에 공짜는 돈 버는 일에 쓰지 못한다고 적혀 있다.

## 2. SketchUp 생태계

스케치업 둘레에는 함께 쓰는 것이 많다.
- **Extension Warehouse**: 일을 대신해 주는 **600+ 확장 프로그램**을 받는 곳
- **3D Warehouse**: 남이 만들어 둔 3D와 재료 수백만 개를 받는 곳 (Pro 안내로는 4M+, 곧 400만 개 넘게)
- **Scan Essentials**: 건물을 스캔해 얻은 수많은 점(포인트 클라우드)을 불러와 그 위에 3D를 만든다
- **Trimble Connect**: 파일을 인터넷에 두고 함께 본다
- **Trimble Marketplace · Developer Center**: 스케치업에 붙일 도구를 만드는 곳(SketchUp API)

![슬라이드 3 — SketchUp 생태계](assets/posts/ai-tool-explore-17-sketchup/slide-03.jpg)

주황색 큰 숫자 둘이 눈에 띈다. 600은 덧붙이는 프로그램, 4M은 가져다 쓰는 모형의 수다. 둘은 다른 것이다.

## 3. 산업별 활용과 Pro 구성

홈페이지는 **Architecture · Construction · Interior Design · Landscape Architecture · Urban Planning** 다섯 분야를 앞세운다. 건축, 공사, 실내, 조경, 도시계획이다. **"Join over a million industry professionals"** 라고도 적었다. 백만 명 넘게 쓴다는 말이다.

**Pro 구독**을 사면 무엇이 들어 있을까. 인터넷·iPad·컴퓨터에서 모두 쓴다. 사진 같은 재료와 배경(**Photoreal Materials and Environments**), 도면을 꾸미는 **LayOut 2D 문서화**, 날씨를 살피는 **PreDesign**, 1000+ 확장 프로그램이 들어 있다. 다른 프로그램 파일인 IFC·DWG도 주고받는다. Pro 페이지에는 **SketchUp AI**도 나온다. AI가 3D 모양을 만들고, 그림으로 보여 주고, 쓰는 법을 알려 준다고 한다.

![슬라이드 4 — 산업별 활용과 Pro 구성](assets/posts/ai-tool-explore-17-sketchup/slide-04.jpg)

왼쪽 넓은 칸이 Pro를 사면 받는 것이다. 오른쪽 어두운 칸의 SketchUp AI는 프로그램 안에 있다. 뒤에 나올 Claude 연결과는 따로다.

## 4. 요금 — SketchUp 플랜 (USD, 세금·부가세 별도)

2026년 12월 27일 공식 요금 페이지를 보고 적었다. 돈은 **미국 달러(USD)** 이고 **세금·부가세는 따로**다.

| 플랜 | 가격 (USD) | 내용 |
| --- | --- | --- |
| **SketchUp Free** | **무료** | SketchUp for Web — 비상업용, 지원 없음, Trimble Connect 10GB |
| **Go Annual / Monthly** | **$10.75/월·사용자** (연간 결제, 연 $129) / **$19.99/월** | iPad & Web 전용 — 3D Warehouse, 모바일 뷰어, Photoreal Materials(iPad만) |
| **Pro Annual / Monthly** | **$33.25/월·사용자** (연간 결제) / **$99.99/월** | 데스크톱 3D 모델러, LayOut, PreDesign, 1000+ 확장, IFC·DWG 호환 |
| **Studio Annual** | **$71.58/월·사용자** (연 $859, 연간만) | Windows 전용 — Revit 가져오기·내보내기, Scan Essentials, V-Ray, 포인트 클라우드 |
| **Pro Scan** | $41.58/월·사용자 (연간 결제) | Pro + Scan Essentials — 스캔→3D |
| **Pro Civil Contractor** | $41.58/월·사용자 (연간 결제) | Pro + Trimble Siteworks — 3D→현장 |
| **Pro Advanced Workflows** | $49.92/월·사용자 (연간 결제) | Pro + Revit 가져오기·Scan Essentials (Windows) |
| **Education** | 학생·교원 $55/사용자·연 | 대학 10-50석 $50 · 51-200석 $45 · 201-500석 $40 · 네트워크 랩 $30 |
| **SketchUp for Schools** | **무료** | Google Workspace for Education 또는 Microsoft Education 계정 |

- **3D Warehouse에서 받을 수 있는 수**: Go 1일 250·월 2,500 / Pro 1일 1,500·월 15,000 / Studio 무제한·월 25,000
- **기간이 끝나면 저절로 다시 산다.** 그때의 값으로 낸다 (따로 적힌 말이 없으면)
- **돌려받기**: 한 해 값은 사거나 다시 산 날부터 **14일 이내**, 한 달 값은 처음 산 뒤 **7일 이내**. 한 달 구독은 그만둘 수 있다
- **내는 방법**: Visa · American Express(미국만) · Mastercard · Discover · PayPal
- **값과 구성은 바뀔 수 있다.** 쓰기 전에 공식 페이지를 다시 본다

![슬라이드 5 — SketchUp 요금 플랜](assets/posts/ai-tool-explore-17-sketchup/slide-05.jpg)

카드 셋의 값은 한 해 것을 살 때 한 달 값이다. 한 달씩 사면 아래 줄처럼 더 비싸다. 가운데 Pro는 33.25달러가 99.99달러가 된다.

## 5. 무료인가요? — SketchUp Free와 유료 구독의 차이

**SketchUp Free**는 인터넷 창에서 바로 쓰는 공짜 프로그램 **SketchUp for Web**이다. 다만 **돈 버는 일에는 쓰지 못한다. 물어볼 곳도 없다.**

| 구분 | 무료 (SketchUp Free) | 유료 구독 |
| --- | --- | --- |
| 가져오기 | 불가 | .stl · .dwg · .dxf · .dae · .kmz · .3ds · .dem 등 |
| 내보내기 | .stl만 | .stl · .pdf · .dwg · .dxf · .fbx · .obj 등 |
| 스타일·재료 편집 | 불가 | 가능 |
| Outliner · 태그 폴더 · Solid Tools | 일부만 | 전체 |
| Trimble Connect | 10GB (개인) | 무제한 (비즈니스) |
| 협업 | 5명 · 1개 프로젝트 | 무제한 |
| 다운로드·인쇄 | .png 워터마크 | 가능 |
| 확장 프로그램 | 웹에서는 사용 불가 | 웹에서는 사용 불가 (데스크톱 전용) |
| 위치 정보 | 기본 | Site Context 포함 |

- **SketchUp for Web은 돈을 내지 않아도** 인터넷 창과 Trimble ID만 있으면 시작한다
- 무엇이 막혀 있는지는 공식 도움말의 **SketchUp for Web 기능 표**를 보고 적었다 (내보내기는 도움말마다 다르게 적혀 있을 수 있다)
- **Go**는 iPad와 인터넷 전용이다. **Pro**에는 컴퓨터용 프로그램과 LayOut이 들어 있다. **Studio**에는 Revit·포인트 클라우드·V-Ray까지 있다

![슬라이드 6 — 무료인가요? SketchUp Free와 유료 구독의 차이](assets/posts/ai-tool-explore-17-sketchup/slide-06.jpg)

가운데 칸의 빨간 글씨만 먼저 읽는다. 공짜에서 막힌 것들이다. 도면 파일을 불러오지 못하는 것이 가장 크다.

## 6. AI — SketchUp Connector for Claude (MCP)

말로 3D를 만드는 도구의 이름은 **SketchUp Connector**다. Claude라는 AI와 스케치업을 잇는다.
- **2026년 4월 28일 Trimble이 알렸다.** Trimble이 만든 **첫 MCP(Model Context Protocol) 커넥터**다. MCP는 AI에게 다른 프로그램을 쥐여 주는 약속이다
- 2026년 5월 8일 공식 블로그에 **「Design with dialogue: Meet the SketchUp Connector for Claude」** 가 올라왔다
- **인터넷에 있는 SketchUp**에서 말로 3D를 만들고, **스케치업 파일(.skp)** 로 받는다
- 넣을 수 있는 것: **설명(프롬프트) · 참고 이미지(스케치·사진·평면도) · 치수 · 아직 덜 된 생각**
- 같은 대화 안에서는 **앞서 만든 것**이 차례로 남는다. 스케치업 화면을 찍어 붙이고 고쳐 달라고 할 수도 있다. **늘 시키는 일은 나만의 스킬로** 가르쳐 둔다

![슬라이드 7 — AI: SketchUp Connector for Claude (MCP)](assets/posts/ai-tool-explore-17-sketchup/slide-07.jpg)

오른쪽 그림에 동네 모형과 나무 의자가 있다. 그 사이에 대화창이 끼어 있다. 말이 모형으로 이어진다는 뜻이다.

## 7. Claude Connector 사용법과 조건

- **Claude 계정과 Trimble ID**가 있어야 한다
- Claude에서 **Customize → Connectors → Connect Your Apps → SketchUp 검색 → Add → Connect** 순서로 누른다
- 이렇게 말한다: "18인치 폭, 42인치 길이의 미드센추리 모던 커피 테이블", "30′×45′ 바닥의 2층 단독주택과 박공지붕"
- 나오는 것은 **멈춰 있는 작은 그림 + .skp 받는 링크**다. 컴퓨터 · 인터넷 · iPad의 스케치업에서 연다
- **공짜(Free SketchUp entitlement)로는 30개 모델까지** 만든다. 그 뒤에는 **SketchUp을 사야** 한다
- 2026년 8월 도움말에는 **SketchUp Connector v1을 쓸 수 있는 AI는 Claude뿐**이라고 적혀 있다

![슬라이드 8 — Claude Connector 사용법과 조건](assets/posts/ai-tool-explore-17-sketchup/slide-08.jpg)

다섯 줄 가운데 넷째 줄을 본다. 공짜로 만들 수 있는 것은 30개까지다. 처음 연습하기에는 넉넉해 보인다.

## 8. Connector의 한계 (v1)

- **새 .skp 파일만 만든다.** 이미 있는 .skp는 고치지도, 그림으로 뽑지도 못한다
- **대화가 끝나면 남지 않는다.** 그때마다 .skp를 받아 둔다
- **미리보기는 멈춰 있는 그림**이다. 돌려 보려면 받아서 스케치업으로 연다
- 여러 대화에서 한꺼번에 만들면 **잘못 나올 수 있다**
- 처음 단위는 **인치(Imperial)** 다. 미터로 넣고 미터로 달라고 할 수 있다
- Claude가 쓰는 도구는 3개다. **get_docs**(설명서 읽기), **evaluate_py**(Python으로 모양 만들기), **save_model**(저장하고 주소 주기)

![슬라이드 9 — Connector의 한계 (v1)](assets/posts/ai-tool-explore-17-sketchup/slide-09.jpg)

첫째 줄이 가장 중요하다. 새 파일만 만든다. 내가 그리던 모형을 AI에게 고쳐 달라고 할 수는 없다.

## 9. 실사 캡처로 화면 짚어보기

2026년 12월 27일 오전에 **SketchUp 공식 홈페이지와 관련 페이지를 직접 열어** 찍었다. 로그인·회원가입·결제는 하지 않았다.

### 캡처 ① 첫 화면 — "SketchUp 3D modeling software · Bring your vision to life"

![캡처 1 — SketchUp 공식 홈페이지(sketchup.trimble.com/en) 첫 화면. 상단 Trimble SketchUp 로고와 WHY SKETCHUP?·PLANS·INDUSTRIES·RESOURCES 메뉴, PLANS AND PRICING 버튼, 「SketchUp 3D modeling software」 제목과 「Bring your vision to life」, 「Effortlessly turn creative ideas into buildable 3D models with Trimble SketchUp—intuitive, professional-grade 3D modeling software trusted by architects, builders and designers worldwide.」 문구, SUBSCRIBE NOW·START A TRIAL 버튼과 야간 건물 렌더 이미지가 보인다](assets/posts/ai-tool-explore-17-sketchup/capture-home.jpg)

직접 찍은 첫 화면이다. 왼쪽 아래 주황 버튼이 사는 것, 오른쪽 버튼이 써 보는 것이다. 오른쪽 위에 $ USD가 보인다.

첫 화면은 **"SketchUp 3D modeling software — Bring your vision to life"** 다. 오른쪽 위에 **$ USD**라고 적혀 있다. 그래서 이 글의 값은 미국 달러다.

### 캡처 ② 요금 — Go Annual $10.75 · Pro Annual $33.25 · Studio Annual $71.58

![캡처 2 — SketchUp 공식 홈페이지의 「COMPARE PLANS — Find the SketchUp that best fits your workflow」 절. MONTHLY·ANNUAL 선택과 $ USD 표시, Go Annual 10.75 USD per month / per user / billed annually, Pro Annual 33.25 USD per month, Studio Annual 71.58 USD per month 카드와 BUY NOW 버튼이 보인다](assets/posts/ai-tool-explore-17-sketchup/capture-pricing.jpg)

카드 석 장의 이름 뒤에 Annual이 붙어 있다. 한 해 것이라는 말이다. 위쪽의 MONTHLY를 누르면 값이 바뀐다.

**한 해 값으로 살 때 한 달에 얼마인지**를 보여 준다. Go **$10.75**, Pro **$33.25**, Studio **$71.58**다. 위쪽에서 MONTHLY / ANNUAL을 고른다.

### 캡처 ③ Claude Connector 공식 글 — "Design with dialogue"

![캡처 3 — SketchUp 공식 블로그 「Design with dialogue: Meet the SketchUp Connector for Claude」 글 상단. PRODUCT RELEASES 표시, 제목, SketchUp Team · May 8, 2026, 2 minute read, Claude 대화창과 SketchUp 모델(난간·건물·의자)을 연결한 그림이 보인다](assets/posts/ai-tool-explore-17-sketchup/capture-connector.jpg)

공식 블로그 글이다. 제목의 dialogue는 대화라는 뜻이다. 대화로 설계한다는 말을 아래 그림으로 보여 준다.

공식 블로그 글 **「Design with dialogue: Meet the SketchUp Connector for Claude」**(SketchUp Team · 2026년 5월 8일)이다. Claude 대화창과 스케치업 모형을 이은 그림이 맨 앞에 나온다.

### 캡처 ④ app.sketchup.com/app → Trimble Identity 로그인 화면 (로그인 벽)

![캡처 4 — SketchUp for Web(app.sketchup.com/app)에 접속하면 넘어가는 Trimble Identity 로그인 화면(id.trimble.com). Trimble 로고와 「로그인 — Trimble 전체를 위한 하나의 계정.」, 이메일이나 사용자 이름 입력란·계속 버튼, 패스키 사용, Google·Apple·Microsoft 간편 로그인, 로그인 유지 체크, 「신규 사용자? Trimble ID로 시작하기」 링크가 보인다](assets/posts/ai-tool-explore-17-sketchup/capture-login.jpg)

하얀 로그인 화면이다. 여기에 계정을 넣어야 모형 만드는 화면이 나온다. 나는 여기서 멈췄다.

`app.sketchup.com/app`을 열면 **id.trimble.com Trimble Identity 로그인 화면**으로 간다. 이메일·사용자 이름, 패스키, Google·Apple·Microsoft로 들어간다. 「신규 사용자? Trimble ID로 시작하기」 링크도 있다. **로그인하지 않고 만들어 볼 수 있는 화면은 없었다.**

## 10. 비로그인 직접 해 본 것

- 공식 홈 · 요금 페이지 · Claude Connector 블로그 글 · SketchUp Connector 도움말을 읽었다
- `app.sketchup.com/app`은 **id.trimble.com Trimble Identity 로그인 화면**에서 멈췄다
- 모형 만들기·Claude Connector 돌리기·.skp 만들기는 **로그인해야 해서 미확인**이다
- 요금 페이지의 돈은 **$ USD**이고 세금·부가세는 따로다

![슬라이드 10 — 비로그인 직접 해 본 것](assets/posts/ai-tool-explore-17-sketchup/slide-10.jpg)

왼쪽 넷째 줄이 솔직한 결과다. 로그인하지 않고 써 볼 곳은 없었다. 오른쪽 작은 그림이 그 로그인 화면이다.

## 11. 한국 실무에 쓸 수 있나

- **우리나라 설계사무소에서도 많이 쓰는 3D 도구다**: 600+ 확장, 3D Warehouse, LayOut·DWG·IFC를 쓴다
- **우리나라 값과 내는 방법은 확인하지 못했다**: 페이지가 $ USD로 적혀 있고 "Payment options may vary based on your location or region"이라는 안내가 붙는다. 사는 곳에 따라 다를 수 있다는 말이다
- **SketchUp Free로는 돈 버는 일을 못 한다**: 사무소 일에는 돈을 내는 구독(Go·Pro·Studio)이 필요하다
- **Claude Connector는 첫 버전(v1)이다**: 새 .skp만 만들고, 대화가 끝나면 남지 않고, 공짜는 30개까지다
- **AI가 만든 것은 초안이다**: 받아서 스케치업으로 열고 사람이 살피고 고친다

**스케치업은 3D 모형을 만들 때 널리 쓰는 도구다. 이제 Claude에게 말해 .skp 초안을 받는 길도 열렸다.** 다만 Connector는 아직 첫 버전이다. 지금은 받은 초안을 열어 직접 다듬는 것이 맞다.

## 12. 어떻게 쓰나요? — 기본 사용법 5단계

**1단계. Trimble ID를 만든다.** `app.sketchup.com`의 SketchUp for Web을 **공짜로 시작**하거나 구독을 산다.

**2단계. 새로 만들고 틀을 고른다.** 선·사각형을 그리고 Push/Pull로 당겨 모양을 세운다.

**3단계. 가져다 쓴다.** 3D Warehouse에서 가구와 재료를 가져온다. Extension Warehouse에서 확장 프로그램을 깐다 (돈을 내는 컴퓨터용).

**4단계. 도면으로 만들고 내보낸다.** LayOut으로 2D 도면을 꾸민다. 내보내기·IFC/DWG·그림 뽑기는 산 것에 따라 다르다.

**5단계. AI에게 말한다 (Claude Connector).** Claude의 Connectors에서 SketchUp을 잇는다. 말로 부탁하고 **.skp를 받아 스케치업에서 고친다.**

![슬라이드 11 — 기본 사용법 5단계](assets/posts/ai-tool-explore-17-sketchup/slide-11.jpg)

위에서 아래로 다섯 줄이다. 넷째 줄까지는 전부터 하던 일이다. 다섯째 줄의 AI가 새로 생겼다.

## 13. 좋은 점과 주의할 점·한계

받은 3D 파일은 저장해 둔다. 고치기 전과 뒤의 치수를 맞춰 본다. 모형을 만드는 일과 허가를 받을 수 있는지 살피는 일은 따로 한다.

| 좋은 점 | 주의할 점·한계 |
| --- | --- |
| **배우기 쉬운 3D 모델링** — Web · iPad · Desktop | **SketchUp Free는 비상업용** · 지원 없음 · 내보내기 제한 |
| **600+ 확장 · 4M+ 모델** — 생태계가 넓음 | **요금은 $ USD·세금 별도** · 국가별 결제 조건이 다를 수 있음 |
| **LayOut·PreDesign·IFC/DWG** — 문서화와 호환 | **웹에서는 확장 프로그램 사용 불가** (데스크톱 전용) |
| **Claude Connector(MCP)** — 대화로 .skp 생성 | **v1은 새 .skp 생성만** — 기존 파일 편집·렌더 불가 |
| **SketchUp AI** — AI 기반 3D 형상 생성·시각화 | Connector **무료 30개 모델** · 세션 간 저장 안 됨 · Claude만 지원 |

**할 때 하나씩 확인할 것.** SketchUp을 쓴다면 이 일곱 가지를 본다.

- [ ] 사무소 일(돈 버는 일)이라면 **돈을 내는 구독**(Go·Pro·Studio)을 골랐나. Free로는 안 된다
- [ ] 컴퓨터용 프로그램·LayOut·확장이 필요하면 **Pro 이상**인지 확인했나
- [ ] Revit·포인트 클라우드·V-Ray가 필요하면 **Studio(Windows 전용)** 를 확인했나
- [ ] 값이 **$ USD이고 세금·부가세는 따로**라는 것을 확인했나
- [ ] 한 해 14일·한 달 7일 **돌려받는 기간**과 저절로 다시 사는 조건을 확인했나
- [ ] Claude Connector가 **공짜로 30개 모델까지**이고 대화가 끝나면 남지 않는다는 것을 확인했나
- [ ] Connector가 만든 .skp를 **직접 열어 살피고 고칠 사람**을 정했나

## 14. 정리 — 숫자로 보는 SketchUp

- SketchUp은 **Trimble의 3D 모형 프로그램**이다. 새 버전은 **SketchUp 2027**이고, **600+ 확장 프로그램**, **4M+ 3D Warehouse 모델**, **100만+ 전문가**를 내세운다
- **공짜**: SketchUp Free (SketchUp for Web, 돈 버는 일에는 안 됨)
- **돈을 내는 것**: **Go $10.75/월** (연 $129, 월 $19.99) · **Pro $33.25/월** (연간 결제, 월 $99.99) · **Studio $71.58/월** (연 $859)
- **Education $55/사용자·연** · **SketchUp for Schools 무료**(교육 계정)
- **Claude Connector**: 2026-04-28 발표 · **무료 30개 모델** · **v1은 새 .skp만 만듦** · **Claude만 됨**
- 세금·부가세 별도 · **확인일 2026-12-27**

"박공지붕이 있는 2층 집을 만들어 줘." 로그인하지 않아 이 말을 직접 해 보지는 못했다. 안내대로라면 초안은 나온다. 하지만 그 집을 열어 치수를 재고 고치는 일은 사람에게 남아 있다. 이것으로 3부-B(⑭~⑰)가 끝났다.

![슬라이드 12 — 정리: 숫자로 보는 SketchUp](assets/posts/ai-tool-explore-17-sketchup/slide-12.jpg)

오른쪽 아래 칸이 Claude 연결이다. 30개까지 공짜, 새 파일만, Claude만. 이 세 가지를 기억하면 된다.

함께 읽을 글: [건축AI 도구 탐구 ⑯ PlanReviewer(플랜리뷰어) — 2D 도면을 공간으로 이해하고 체크리스트를 검토하는 AI](/posts/ai-tool-explore-16-planreviewer/) · [건축AI 도구 탐구 ⑮ 빌드잇(BUILDIT) — 필지 선택만으로 아파트 단지 배치안을 30분 만에](/posts/ai-tool-explore-15-buildit/) · [건축AI 도구 탐구 ⑩ Glazir Draft — 브라우저에서 AI로 3D 모델을 만들고 건축 법규까지 검토](/posts/ai-tool-explore-10-glazir/)
