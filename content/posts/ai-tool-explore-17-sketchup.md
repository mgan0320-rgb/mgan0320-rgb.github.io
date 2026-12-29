---
title: [건축AI 도구 탐구 ⑰] SketchUp(Trimble) — 3D 모델링 소프트웨어와 Claude용 MCP 커넥터
date: 2026-12-27
order: 98
category: AI·자동화
sub_category: 건축AI 도구 탐구
tags: 건축AI, 건축AI 도구 탐구, SketchUp, 스케치업, Trimble, 트림블, 3D모델링, LayOut, MCP, Claude커넥터, SketchUpFree, SketchUpAI, 3D Warehouse, Extension Warehouse
summary: 건축 AI 도구 22개를 하나씩 직접 열어 보는 연재 ⑰편. Trimble SketchUp은 600여 개 확장 프로그램과 3D Warehouse를 갖춘 3D 모델링 소프트웨어로, SketchUp Free(무료·비상업용)부터 Go(월 $10.75)·Pro(월 $33.25)·Studio(월 $71.58) 구독까지 있습니다. 2026년 4월 발표된 Claude용 SketchUp Connector(MCP)는 대화로 .skp 파일을 만들어 주지만 v1은 새 파일 생성만 가능하고 무료 이용권은 30개 모델까지입니다. 비로그인으로 직접 본 공식 페이지 캡처 4장과 요금표, 기본 사용법 5단계를 정리했습니다.
cover: assets/posts/ai-tool-explore-17-sketchup/cover.jpg
cover_alt: 건축AI 도구 탐구 ⑰ SketchUp(Trimble) — 3D 모델링 소프트웨어와 Claude용 MCP 커넥터 표지
slug: ai-tool-explore-17-sketchup
---

모델링 창을 여는 순간 면 하나가 떠오른다. 선을 밀어 올리면 벽이 되고, 다시 밀면 방이 된다. 그 손놀림을 이제는 대화로 대신하려는 도구가 왔다. 다만 문 앞에는 로그인 벽이 서 있다.

건축 AI 도구 스물두 개를 하나씩 직접 열어 보고 "자세히, 천천히, 쉽게" 풀어 보는 연재 **「건축AI 도구 탐구」**의 ⑰편은 **SketchUp(Trimble)** 이다.

SketchUp 공식 홈페이지 첫 화면의 문장은 이렇다.

> **"Bring your vision to life."**
> **"Effortlessly turn creative ideas into buildable 3D models with Trimble SketchUp—intuitive, professional-grade 3D modeling software trusted by architects, builders and designers worldwide."**

2026년 12월 27일 **sketchup.trimble.com/en** 첫 화면에 적혀 있던 말이다. 홈페이지에는 **"SketchUp 2027 is here"** 라는 새 버전 안내도 붙어 있었다.

이 시리즈는 세 부분으로 쓴다. **① 쉬운 설명 → ② 실사 캡처로 화면 짚어보기 → ③ 슬라이드 정리.** 이번 ⑰편 슬라이드 12장은 **공식 페이지에서 직접 캡처한 화면과 공식 문구**를 바탕으로 정리한 캡처 기반 슬라이드다. SketchUp은 **Trimble ID 로그인**이 있어야 모델러(`app.sketchup.com/app`)를 쓸 수 있어, 이번에는 **로그인 없이 볼 수 있는 공식 홈 · 요금 페이지 · Claude Connector 글 · Trimble Identity 로그인 화면**까지를 직접 캡처했다. 모델링 화면과 Connector 실행은 로그인 뒤 기능이라 **미확인**으로 밝혀 둔다.

> **근거 안내.** 이 글은 2026-12-27 08:38~08:39(KST) 무렵 브라우저로 직접 연 SketchUp 공식 홈페이지(sketchup.trimble.com/en), 요금 페이지(plans-and-pricing), Claude Connector 공식 블로그 글, SketchUp Connector 도움말(help.sketchup.com)을 근거로 썼다. `app.sketchup.com/app`은 **id.trimble.com Trimble Identity 로그인 화면**에서 멈춰, 로그인 없이 모델링·Connector를 실행하지는 못했다. 회원가입·결제는 하지 않았다. 가격·기능은 바뀔 수 있어 도입 전 공식 페이지를 다시 확인하시길 권한다.

![표지 — 건축AI 도구 탐구 ⑰편 SketchUp(Trimble) — 3D 모델링 소프트웨어와 Claude용 MCP 커넥터](assets/posts/ai-tool-explore-17-sketchup/cover.jpg)

![슬라이드 1 — 건축AI 도구 탐구 ⑰ SketchUp (Trimble)](assets/posts/ai-tool-explore-17-sketchup/slide-01.jpg)

## 1. 한눈에 보는 SketchUp

먼저 SketchUp을 한 장의 표로 정리했다.

| 항목 | 내용 |
| --- | --- |
| 이름 | SketchUp (Trimble SketchUp) · 최신 버전 **SketchUp 2027** |
| 운영 | Trimble(트림블) |
| 분야 | 건축 · 시공 · 인테리어 · 조경 · 도시계획 **3D 모델링 소프트웨어** (Web · iPad · Desktop) |
| 요금 | **SketchUp Free 무료(비상업용)** ~ **Studio $71.58/월·사용자** (연간 결제, 세금·부가세 별도) |
| 사이트 | https://sketchup.trimble.com/en |
| 확인일 | 2026-12-27 (KST) |

![슬라이드 2 — 한눈에 보는 SketchUp](assets/posts/ai-tool-explore-17-sketchup/slide-02.jpg)

## 2. SketchUp 생태계

- **Extension Warehouse** — 작업을 자동화하는 **600+ 확장 프로그램**
- **3D Warehouse** — 수백만 개의 기성 3D 모델과 재료 (Pro 안내 기준 4M+ 모델)
- **Scan Essentials** — 포인트 클라우드를 불러와 실측 데이터로 3D 모델링
- **Trimble Connect** — 모델과 파일을 클라우드에서 공유·검토·협업
- **Trimble Marketplace · Developer Center** — SketchUp API로 도구 개발

![슬라이드 3 — SketchUp 생태계](assets/posts/ai-tool-explore-17-sketchup/slide-03.jpg)

## 3. 산업별 활용과 Pro 구성

홈페이지는 **Architecture · Construction · Interior Design · Landscape Architecture · Urban Planning** 다섯 분야를 내세우며, **"Join over a million industry professionals"** 라고 소개한다.

**Pro 구독**에는 Web · iPad · Desktop 접근, **Photoreal Materials and Environments**, **LayOut 2D 문서화**, **PreDesign** 기후 분석, 1000+ 확장 프로그램, IFC·DWG 호환이 포함된다. Pro 페이지에는 **SketchUp AI**(AI 기반 3D 형상 생성·시각화·도움말)도 소개돼 있다.

![슬라이드 4 — 산업별 활용과 Pro 구성](assets/posts/ai-tool-explore-17-sketchup/slide-04.jpg)

## 4. 요금 — SketchUp 플랜 (USD, 세금·부가세 별도)

2026년 12월 27일 공식 요금 페이지 기준이다. 통화는 **미국 달러(USD)** 이고 **세금·부가세는 별도**이다.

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

- **3D Warehouse 다운로드** — Go 1일 250·월 2,500 / Pro 1일 1,500·월 15,000 / Studio 무제한·월 25,000
- **구독은 기간이 끝나면 당시 가격으로 자동 갱신**된다 (별도 표기가 없으면)
- **환불** — 연간 구독은 구매·연간 갱신일로부터 **14일 이내**, 월간 구독은 취소 가능하고 최초 구매 후 **7일 이내** 환불
- **결제 수단** — Visa · American Express(미국만) · Mastercard · Discover · PayPal
- **가격·구성은 바뀔 수 있다.** 도입 전 공식 페이지를 다시 확인하시길 권한다

![슬라이드 5 — SketchUp 요금 플랜](assets/posts/ai-tool-explore-17-sketchup/slide-05.jpg)

## 5. 무료인가요? — SketchUp Free와 유료 구독의 차이

**SketchUp Free**는 브라우저에서 바로 쓰는 무료 3D 모델러 **SketchUp for Web**이다. 다만 **상업용이 아니고, 지원이 없다.**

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

- **SketchUp for Web은 구독 없이도** 브라우저와 Trimble ID만으로 시작할 수 있다
- 무료 버전 제한은 공식 도움말의 **SketchUp for Web 기능 표** 기준이다 (내보내기 표기는 도움말 문서에 따라 다르게 안내될 수 있음)
- **Go**는 iPad & Web 전용, **Pro**는 데스크톱 모델러와 LayOut, **Studio**는 Revit·포인트 클라우드·V-Ray까지 포함한다

![슬라이드 6 — 무료인가요? SketchUp Free와 유료 구독의 차이](assets/posts/ai-tool-explore-17-sketchup/slide-06.jpg)

## 6. AI — SketchUp Connector for Claude (MCP)

- **2026년 4월 28일 Trimble 발표** — Anthropic의 Claude와 연동하는 **SketchUp Connector**는 Trimble이 만든 **첫 MCP(Model Context Protocol) 커넥터**이다
- 2026년 5월 8일 공식 블로그 **「Design with dialogue: Meet the SketchUp Connector for Claude」**
- **클라우드 SketchUp 환경**에서 대화로 3D 형상을 만들고 **네이티브 .skp 파일**로 저장·다운로드한다
- 입력으로 쓸 수 있는 것: **설명(프롬프트) · 참고 이미지(스케치·사진·평면도) · 치수 · 부분 아이디어**
- 같은 대화 안에서 **버전 이력**을 관리하고, SketchUp 화면 스크린샷을 붙여 수정을 요청할 수 있으며, **항상 같은 작업을 시키는 나만의 스킬**을 학습시킬 수 있다

![슬라이드 7 — AI: SketchUp Connector for Claude (MCP)](assets/posts/ai-tool-explore-17-sketchup/slide-07.jpg)

## 7. Claude Connector 사용법과 조건

- **Claude 계정 + Trimble ID**(인증) 필요
- Claude에서 **Customize → Connectors → Connect Your Apps → SketchUp 검색 → Add → Connect**
- 예시 프롬프트: "18인치 폭, 42인치 길이의 미드센추리 모던 커피 테이블", "30′×45′ 바닥의 2층 단독주택과 박공지붕"
- 결과는 **정적 썸네일 미리보기 + .skp 다운로드 링크** — SketchUp Desktop · Web · iPad에서 열 수 있다
- **무료 이용권(Free SketchUp entitlement)** 은 최대 **30개 모델**까지 생성, 그 뒤에는 **유료 SketchUp 구독**이 필요하다
- 2026년 8월 기준 도움말 안내: **SketchUp Connector v1을 지원하는 AI는 Claude만**이다

![슬라이드 8 — Claude Connector 사용법과 조건](assets/posts/ai-tool-explore-17-sketchup/slide-08.jpg)

## 8. Connector의 한계 (v1)

- **새 .skp 파일만 생성** — 기존 .skp 파일은 편집하거나 렌더링하지 못한다
- **모델은 Claude 세션 사이에 저장되지 않는다** — 매번 .skp를 내려받아야 한다
- **미리보기는 정적 썸네일** — 3D로 보려면 내려받아 SketchUp에서 열어야 한다
- 여러 대화 스레드에서 동시에 생성하면 결과가 **불안정할 수 있다**
- 기본 단위는 **인치(Imperial)** — 미터법 입력과 미터법 단위 요청이 가능하다
- Claude가 호출하는 도구 3개: **get_docs**(문서), **evaluate_py**(모델에 Python 실행), **save_model**(저장·URL)

![슬라이드 9 — Connector의 한계 (v1)](assets/posts/ai-tool-explore-17-sketchup/slide-09.jpg)

## 9. 실사 캡처로 화면 짚어보기

2026년 12월 27일 오전에 브라우저로 **SketchUp 공식 홈페이지와 관련 페이지를 직접 열어** 캡처했다. 로그인·회원가입·결제는 하지 않았다.

### 캡처 ① 첫 화면 — "SketchUp 3D modeling software · Bring your vision to life"

![캡처 1 — SketchUp 공식 홈페이지(sketchup.trimble.com/en) 첫 화면. 상단 Trimble SketchUp 로고와 WHY SKETCHUP?·PLANS·INDUSTRIES·RESOURCES 메뉴, PLANS AND PRICING 버튼, 「SketchUp 3D modeling software」 제목과 「Bring your vision to life」, 「Effortlessly turn creative ideas into buildable 3D models with Trimble SketchUp—intuitive, professional-grade 3D modeling software trusted by architects, builders and designers worldwide.」 문구, SUBSCRIBE NOW·START A TRIAL 버튼과 야간 건물 렌더 이미지가 보인다](assets/posts/ai-tool-explore-17-sketchup/capture-home.jpg)

첫 화면은 **"SketchUp 3D modeling software — Bring your vision to life"** 이다. 오른쪽 위에 통화 표시가 **$ USD**로 되어 있어, 이번 확인은 미국 달러 기준 요금이다.

### 캡처 ② 요금 — Go Annual $10.75 · Pro Annual $33.25 · Studio Annual $71.58

![캡처 2 — SketchUp 공식 홈페이지의 「COMPARE PLANS — Find the SketchUp that best fits your workflow」 절. MONTHLY·ANNUAL 선택과 $ USD 표시, Go Annual 10.75 USD per month / per user / billed annually, Pro Annual 33.25 USD per month, Studio Annual 71.58 USD per month 카드와 BUY NOW 버튼이 보인다](assets/posts/ai-tool-explore-17-sketchup/capture-pricing.jpg)

요금은 **연간 결제 기준 월 금액**으로 표시된다 — Go **$10.75**, Pro **$33.25**, Studio **$71.58**. 위쪽에 MONTHLY / ANNUAL 선택이 있다.

### 캡처 ③ Claude Connector 공식 글 — "Design with dialogue"

![캡처 3 — SketchUp 공식 블로그 「Design with dialogue: Meet the SketchUp Connector for Claude」 글 상단. PRODUCT RELEASES 표시, 제목, SketchUp Team · May 8, 2026, 2 minute read, Claude 대화창과 SketchUp 모델(난간·건물·의자)을 연결한 그림이 보인다](assets/posts/ai-tool-explore-17-sketchup/capture-connector.jpg)

공식 블로그 글 **「Design with dialogue: Meet the SketchUp Connector for Claude」**(SketchUp Team · 2026년 5월 8일)이다. Claude 대화창과 SketchUp 모델을 연결한 그림이 첫 화면에 나온다.

### 캡처 ④ app.sketchup.com/app → Trimble Identity 로그인 화면 (로그인 벽)

![캡처 4 — SketchUp for Web(app.sketchup.com/app)에 접속하면 넘어가는 Trimble Identity 로그인 화면(id.trimble.com). Trimble 로고와 「로그인 — Trimble 전체를 위한 하나의 계정.」, 이메일이나 사용자 이름 입력란·계속 버튼, 패스키 사용, Google·Apple·Microsoft 간편 로그인, 로그인 유지 체크, 「신규 사용자? Trimble ID로 시작하기」 링크가 보인다](assets/posts/ai-tool-explore-17-sketchup/capture-login.jpg)

`app.sketchup.com/app`에 접속하면 **id.trimble.com Trimble Identity 로그인 화면**으로 이동한다. 이메일·사용자 이름, 패스키, Google·Apple·Microsoft 간편 로그인이 있고, 「신규 사용자? Trimble ID로 시작하기」 링크가 있다. **로그인 없이 체험할 수 있는 모델러 화면은 없었다.**

## 10. 비로그인 직접 해 본 것

- 공식 홈 · 요금 페이지 · Claude Connector 블로그 글 · SketchUp Connector 도움말 열람
- `app.sketchup.com/app` → **id.trimble.com Trimble Identity 로그인 화면**에서 멈춤
- 모델링 화면·Claude Connector 실행·.skp 생성은 **로그인 뒤 기능이라 미확인**
- 요금 페이지의 통화는 **$ USD**, 세금·부가세 별도 안내

![슬라이드 10 — 비로그인 직접 해 본 것](assets/posts/ai-tool-explore-17-sketchup/slide-10.jpg)

## 11. 한국 실무에 쓸 수 있나

- **국내 실무 점유율이 높은 3D 모델링 도구** — 600+ 확장, 3D Warehouse, LayOut·DWG·IFC 호환
- **한국어 요금·결제 안내는 이번 확인 범위 밖** — 페이지가 $ USD 기준이고 "Payment options may vary based on your location or region" 안내가 붙는다
- **SketchUp Free는 비상업용** — 사무소 업무·수익 활동에는 유료 구독(Go·Pro·Studio)이 필요하다
- **Claude Connector는 v1** — 새 .skp 생성만, 세션 간 모델 저장 안 됨, 무료 30개 모델까지
- **AI 결과는 초안** — Connector가 만든 모델은 내려받아 SketchUp에서 직접 검토·수정해야 한다

**결론: 3D 모델링의 표준 도구이자, Claude MCP 커넥터로 '대화 → .skp 초안'까지 이어지는 첫 단계가 열린 도구다.** 다만 Connector는 아직 초기 버전이므로, 실무에서는 생성된 초안을 열어 직접 다듬는 방식이 현실적이다.

## 12. 어떻게 쓰나요? — 기본 사용법 5단계

**1단계 — Trimble ID 만들기.** `app.sketchup.com`의 SketchUp for Web을 **무료로 시작**하거나 구독 플랜을 산다.

**2단계 — 새 모델 → 템플릿 선택.** 그리기 도구(선·사각형·Push/Pull)로 3D 모델링을 시작한다.

**3단계 — 3D Warehouse와 확장.** 3D Warehouse에서 가구·재료를 불러오고, Extension Warehouse 확장을 설치한다 (유료·데스크톱).

**4단계 — 문서화와 내보내기.** LayOut으로 2D 도면·문서를 만들고, 내보내기·IFC/DWG·렌더는 구독 플랜에 따라 사용한다.

**5단계 — AI로 만들기 (Claude Connector).** Claude의 Connectors에서 SketchUp을 연결 → 대화로 모델을 요청 → **.skp 내려받아 SketchUp에서 편집**한다.

![슬라이드 11 — 기본 사용법 5단계](assets/posts/ai-tool-explore-17-sketchup/slide-11.jpg)

## 13. 좋은 점과 주의할 점·한계

| 좋은 점 | 주의할 점·한계 |
| --- | --- |
| **배우기 쉬운 3D 모델링** — Web · iPad · Desktop | **SketchUp Free는 비상업용** · 지원 없음 · 내보내기 제한 |
| **600+ 확장 · 4M+ 모델** — 생태계가 넓음 | **요금은 $ USD·세금 별도** · 국가별 결제 조건이 다를 수 있음 |
| **LayOut·PreDesign·IFC/DWG** — 문서화와 호환 | **웹에서는 확장 프로그램 사용 불가** (데스크톱 전용) |
| **Claude Connector(MCP)** — 대화로 .skp 생성 | **v1은 새 .skp 생성만** — 기존 파일 편집·렌더 불가 |
| **SketchUp AI** — AI 기반 3D 형상 생성·시각화 | Connector **무료 30개 모델** · 세션 간 저장 안 됨 · Claude만 지원 |

**실무 체크리스트** — SketchUp을 검토한다면, 다음 일곱 가지를 그대로 확인하시길 권한다.

- [ ] 사무소 업무(상업용)라면 **유료 구독**(Go·Pro·Studio)을 골랐나 — Free는 비상업용
- [ ] 데스크톱 모델러·LayOut·확장이 필요하면 **Pro 이상**을 확인했나
- [ ] Revit·포인트 클라우드·V-Ray가 필요하면 **Studio(Windows 전용)** 를 확인했나
- [ ] 요금이 **$ USD, 세금·부가세 별도**임을 확인했나
- [ ] 연간 14일·월간 7일 **환불 기간**과 자동 갱신 조건을 확인했나
- [ ] Claude Connector를 쓸 때 **무료 30개 모델 한도**·세션 간 미저장을 확인했나
- [ ] Connector 결과(.skp)를 **직접 열어 검토·수정**할 사람을 정했나

## 14. 정리 — 숫자로 보는 SketchUp

- SketchUp은 **Trimble의 3D 모델링 소프트웨어** — 최신 **SketchUp 2027**, **600+ 확장 프로그램**, **4M+ 3D Warehouse 모델**, **100만+ 전문가**
- **무료** SketchUp Free (SketchUp for Web, 비상업용) · **Go $10.75/월** (연 $129, 월 $19.99) · **Pro $33.25/월** (연간 결제, 월 $99.99) · **Studio $71.58/월** (연 $859)
- **Education $55/사용자·연** · **SketchUp for Schools 무료**(교육 계정)
- **Claude Connector** — 2026-04-28 발표 · **무료 30개 모델** · **v1은 새 .skp 생성만** · **Claude만 지원**
- 세금·부가세 별도 · **확인일 2026-12-27**

이것으로 3부-B(⑭~⑰)를 마친다.

![슬라이드 12 — 정리: 숫자로 보는 SketchUp](assets/posts/ai-tool-explore-17-sketchup/slide-12.jpg)

관련 글: [건축AI 도구 탐구 ⑯ PlanReviewer(플랜리뷰어) — 2D 도면을 공간으로 이해하고 체크리스트를 검토하는 AI](/posts/ai-tool-explore-16-planreviewer/) · [건축AI 도구 탐구 ⑮ 빌드잇(BUILDIT) — 필지 선택만으로 아파트 단지 배치안을 30분 만에](/posts/ai-tool-explore-15-buildit/) · [건축AI 도구 탐구 ⑩ Glazir Draft — 브라우저에서 AI로 3D 모델을 만들고 건축 법규까지 검토](/posts/ai-tool-explore-10-glazir/)
