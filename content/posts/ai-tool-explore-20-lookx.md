---
title: [건축AI 도구 탐구 ⑳] LookX — Next generation AI platform for architects & designers
date: 2026-12-27
order: 111
category: AI·자동화
sub_category: 건축AI 도구 탐구
tags: 건축AI, 건축AI 도구 탐구, LookX, 룩스, LookXAI, AI렌더링, 렌더링, SketchUp, Rhino, AI시각화, LoRA, 모델학습, X-credit
summary: 건축 AI 도구 22개를 하나씩 직접 열어 보는 연재 ⑳편. LookX는 2023년 LA에서 시작한 LookX AI, Inc의 건축 전용 AI 플랫폼으로, RealTime 렌더·영상 생성·전용 모델 학습(Train Custom Models)·SketchUp·Rhino 플러그인·Style Adapter·업스케일을 제공합니다. 요금은 Basic 무료(100 X-points), Monthly $20/월, Annual $199/년(17% 절약), Team $269/월(5 seats·3,000 X-points 공유)이며 유료 플랜은 7일 무료 체험, 구독자는 이미지 무제한 생성에 580 X-points/월입니다. 비로그인으로 앱 화면(/pc/home)과 로그인 모달까지 직접 캡처한 4장과 기본 사용법 5단계를 정리했습니다.
cover: assets/posts/ai-tool-explore-20-lookx/cover.jpg
cover_alt: 건축AI 도구 탐구 ⑳ LookX — Next generation AI platform for architects & designers 표지
slug: ai-tool-explore-20-lookx
---

브라우저 창이 열린다. 보라와 분홍의 화면 위에 한 줄이 걸려 있다. 건축가를 위한 차세대 AI 플랫폼이라고 적혀 있다. 버튼 하나가 아래에 놓여 있다. 누르면 로그인 창이 앞을 막는다. 렌더 한 장을 보는 데 몇 겹의 문을 지나야 하는가.

건축 AI 도구 스물두 개를 하나씩 직접 열어 보고 "자세히, 천천히, 쉽게" 풀어 보는 연재 **「건축AI 도구 탐구」**의 ⑳편은 **LookX** 이다. 이번 편으로 **4부(렌더링)** 편을 마친다.

LookX 공식 홈페이지 첫 화면의 문장은 이렇다.

> **"Next generation AI platform for architects & designers"**
> **"Smart · Fast · Precise"**

2026년 12월 27일 **www.lookx.ai** 첫 화면에 적혀 있던 말이다. 아래에는 **"Get started for free"** 버튼이 있었다.

이 시리즈는 세 부분으로 쓴다. **① 쉬운 설명 → ② 실사 캡처로 화면 짚어보기 → ③ 슬라이드 정리.** 이번 ⑳편 슬라이드 12장은 **공식 페이지에서 직접 캡처한 화면과 공식 문구**를 바탕으로 정리한 캡처 기반 슬라이드다. LookX는 **계정 로그인**이 있어야 도구를 실행할 수 있어, 이번에는 **로그인 없이 열리는 공식 홈 · 요금(Individuals·Team·Education) · 앱 작업 공간(`/pc/home`) · 로그인 모달**까지를 직접 캡처했다. 실제 렌더 생성은 로그인 뒤 기능이라 **미확인**으로 밝혀 둔다.

> **근거 안내.** 이 글은 2026-12-27 11:30~11:40(KST) 무렵 브라우저로 직접 연 LookX 공식 홈페이지(lookx.ai), 요금 페이지(lookx.ai/price.html), 앱 화면(lookx.ai/pc/home), About(lookx.ai/about.html), 이용약관(lookx.ai/pc/term), Help Center(lookx.notion.site/help-center)를 근거로 썼다. `/pc/home`은 로그인 없이 화면이 열렸지만, **Image Rendering을 누르면 "Welcome to LookX" 로그인 모달**이 떠서 실제 렌더는 생성하지 못했다. 회원가입·결제·무료 체험 시작은 하지 않았다. 가격·기능은 바뀔 수 있어 도입 전 공식 페이지를 다시 확인하시길 권한다.

![표지 — 건축AI 도구 탐구 ⑳편 LookX — Next generation AI platform for architects & designers](assets/posts/ai-tool-explore-20-lookx/cover.jpg)

![슬라이드 1 — 건축AI 도구 탐구 ⑳ LookX](assets/posts/ai-tool-explore-20-lookx/slide-01.jpg)

## 1. 한눈에 보는 LookX

먼저 LookX를 한 장의 표로 정리했다.

| 항목 | 내용 |
| --- | --- |
| 이름 | **LookX** (LookX AI Cloud · LookX AI, Inc) |
| 운영 | 2023년 **LA**에서 건축가·AI 과학자·컴퓨터 엔지니어·디자이너가 창업 |
| 분야 | 건축AI 플랫폼 — 이미지 렌더링 · 텍스트→이미지 · 실시간 · 영상 · 모델 학습 |
| 요금 | **Basic FREE** · **Monthly $20/월** · **Annual $199/년** · **Team $269/월** (5 seats) |
| 무료 | **Basic 무료**(100 X-points) · 유료 플랜 **7-day free trial** |
| 사이트 | https://www.lookx.ai |
| 언어 | English · 中文 |
| 확인일 | 2026-12-27 (KST) |

![슬라이드 2 — 한눈에 보는 LookX](assets/posts/ai-tool-explore-20-lookx/slide-02.jpg)

## 2. 주요 기능 — 홈이 내세우는 9가지

- **RealTime** (new) — 텍스트·스케치를 즉시 렌더로
- **Video Generation** (new) — 이미지·텍스트로 영상 생성
- **Train Custom Models** — 스타일 이미지로 전용 모델(LoRA) 학습
- **Multi-Platform Plugin** — SketchUp · Rhino 플러그인
- **Style Adapter** — 참고 이미지로 스타일 적용
- **Upscale Image** — 고해상도 편집 · 디테일 보정
- **1-Click Duplication** — Creations Plaza 작품의 설정을 그대로 재현
- **Vocab Template** — 건축 전문 용어 라이브러리
- **Prompt Assistant** — 프롬프트를 상세 문단으로 자동 확장

![슬라이드 3 — 주요 기능 (홈이 내세우는 9가지)](assets/posts/ai-tool-explore-20-lookx/slide-03.jpg)

## 3. 앱 작업 공간 — /pc/home

"Get started for free"를 누르면 **`lookx.ai/pc/home`** 앱 화면이 열린다. 로그인하지 않아도 메뉴는 보인다.

- **배너** — "LookX AI 4.1 is Released! Best architectural model ever"
- **Image Tools** — Image Rendering · Text to Image · Real Time · Image Edit
- **Video Tools** — Text to Video · Image to Video
- **Model Tools** — Train Models
- **기타** — Chat Generation (new) · Creations Plaza · Models Agora
- **Recommended Tools** — Chat Generation · Image Generation – Gen4 · Text to Image – Gen3.5 · Real Time
- 도구를 클릭하면 **"Welcome to LookX" 로그인 모달**(Continue with Google · Email · Password · Sign up)이 뜬다

![슬라이드 4 — 앱 작업 공간 (/pc/home)](assets/posts/ai-tool-explore-20-lookx/slide-04.jpg)

## 4. 요금 — LookX 플랜 (USD)

2026년 12월 27일 공식 요금 페이지(Individuals · Team · Education 탭) 기준이다. 통화는 **미국 달러(USD)** 이다.

| 플랜 | 가격 | 혜택 |
| --- | --- | --- |
| **Basic** | **FREE** | 100 X-points(모델 학습·업스케일 등 고급 기능용) · normal lane · 카드 불필요 |
| **Monthly subscription** | **$20.00/월** | 7-day free trial · **unlimited image generations** · 580 X-points/월 · Lightning Lane |
| **Annual subscription** | **$199.00/년** — **save 17%** | 7-day free trial · unlimited image generations · 580 X-points/월 · Lightning Lane |
| **Team** | **$269.00/월** | **5 seats** · 3,000 X-points/월(구성원 공유) · unlimited image generations · **Super Lightning Lane** · Team Exclusive Project Cloud Drive · Team Exclusive Models Agora |
| **Custom solutions** (Enterprise) | Contact Sales | Custom credit amounts · Model customizations · Advanced security and compliance · Enterprise-wide Support · Private Cloud · API |
| **Education Plan** | Contact Sales | Educational discounts · 교육과정 정렬 · 교수·학생 교육 · 기술 지원 · 협업 평가 |

- **구독은 자동 갱신**되고, "Manage your plan"에서 언제든 취소할 수 있다
- **Top-up**(일회성 크레딧)은 구독 없이 쓰는 옵션으로 만료되지 않는다
- 가격·구성은 바뀔 수 있다. 도입 전 공식 페이지를 다시 확인하시길 권한다

![슬라이드 5 — LookX 요금 플랜](assets/posts/ai-tool-explore-20-lookx/slide-05.jpg)

## 5. 무료인가요? — Basic 무료 + 7일 무료 체험

LookX에는 **Basic 무료 플랜**이 있다. 공식 표현은 "No credit or debit card required"이다.

| 구분 | Basic (무료) | 유료 구독 (Monthly·Annual) |
| --- | --- | --- |
| 가격 | **FREE** | Monthly **$20/월** · Annual **$199/년** |
| 체험 | — | **7-day free trial** |
| 이미지 생성 | normal lane | **unlimited image generations** (X-point 차감 없음) |
| X-points | **100** (모델 학습·업스케일 등 고급 기능용) | **580/월** |
| 대기열 | normal lane | **Lightning Lane** |
| 결제 | 카드 불필요 | 구독 자동 갱신 |

- **X-credit** — Train Models는 **300 X-credit/회**, **첫 세션은 무료**이다
- "Start Creations"는 **free X-credit을 먼저** 사용하고, 소진되면 X-credit을 차감한다
- **Top-up** 크레딧은 **만료 없음** — 구독 없이 가끔 쓰는 용도
- 인보이스는 구독 관리 페이지에서 다운로드

![슬라이드 6 — 무료인가요? Basic 무료 + 7일 무료 체험](assets/posts/ai-tool-explore-20-lookx/slide-06.jpg)

## 6. X-credit와 사용량 — 무엇이 무료이고 무엇이 차감되나

- **구독 플랜** — 이미지 생성은 **unlimited**(No X-point charge for image generation)
- **580 X-points/월**(Monthly·Annual) — 모델 학습·업스케일 등 고급 기능용
- **Team 3,000 X-points/월** — 구성원 공유
- **Train Models** — 300 X-credit/회 · 첫 세션 무료 · 정확한 비용은 학습 시점 안내
- **Lightning Lane**(우선 대기열) — Monthly·Annual · **Super Lightning Lane** — Team

![슬라이드 7 — X-credit와 사용량](assets/posts/ai-tool-explore-20-lookx/slide-07.jpg)

## 7. 저작권 · 약관 — 구독자와 비구독자 구분

LookX 이용약관은 **구독자와 비구독자의 저작권을 다르게** 정하고 있다.

- **구독자** — AI로 생성한 결과물의 **소유권은 사용자**에게 있다 (For subscribed users)
- 단, 서비스 제공·도구 개선 목적으로 Base Image · Style Reference Image · 프롬프트 · 파라미터를 사용할 라이선스를 부여한다
- 도구가 생성한 콘텐츠의 지식재산권은 사용자에게 유지되고, 사전 서면 동의 없이 상업적으로 이용하지 않는다
- **비구독자** — 생성물 소유권은 **회사** · **개인적·비상업적 용도로만** 사용 가능
- **데이터** — 서비스 제공·개선·컴플라이언스를 위해 저장·처리·분석 권한을 부여한다 (Terms)
- **환불** — 7일 이내 `support@lookx.ai`로 요청, 회사 재량 · 구독은 자동 갱신
- 회사 — **LookX AI, Inc** (Diamond Bar, CA) · 2023년 LA 창업

![슬라이드 8 — 저작권 · 약관](assets/posts/ai-tool-explore-20-lookx/slide-08.jpg)

## 8. 도움말 — Image Rendering 사용 절차

Help Center(Notion)의 Image Rendering 안내다.

- 로그인 후 왼쪽 메뉴 **Image Tools → Image Rendering**
- **"Render Scene"** 에서 **Image Generation** 선택
- 설계 분야와 입력 이미지 유형을 지정 → 미리 학습된 장면(architectural / interior) 선택
- **Base Image** 업로드(드래그 · 클릭 · **Ctrl+V**) · **Style Reference Image**는 "style"에서 업로드
- 렌더링 유형과 출력 효과 선택
- **"More"** 에서 Negative prompt · Seed 설정(비우면 기본값)

![슬라이드 9 — Image Rendering 사용 절차 (Help Center)](assets/posts/ai-tool-explore-20-lookx/slide-09.jpg)

## 9. 실사 캡처로 화면 짚어보기

2026년 12월 27일 오전에 브라우저로 **LookX 공식 페이지를 직접 열어** 캡처했다. 로그인·회원가입·결제는 하지 않았다.

### 캡처 ① 첫 화면 — "Next generation AI platform for architects & designers"

![캡처 1 — LookX 공식 홈페이지(www.lookx.ai) 첫 화면. 상단 LookX.AI 로고와 Plugins·Pricing·Help·About Us·For Teams·Log in 메뉴, Start using LookX 버튼과 English 언어 선택, 보라·분홍 그라데이션 배경에 「Next generation AI platform for architects & designers」 제목, 「Smart | Fast | Precise」, 「Get started for free」 버튼이 보인다](assets/posts/ai-tool-explore-20-lookx/capture-home.jpg)

첫 화면은 **"Next generation AI platform for architects & designers"** 와 **"Smart | Fast | Precise"** 이다. 오른쪽 위 언어 선택은 English / 中文이다.

### 캡처 ② 요금 — Basic FREE · Monthly $20 · Annual $199

![캡처 2 — LookX 요금 페이지(lookx.ai/price.html)의 Individuals 탭. 「Get unlimited image generation and "Lightning Lane"」, Individuals·Team·Education 탭, Basic 카드(FREE·Get started for free·No credit or debit card required), Monthly subscription $20.00 per month·7-day free trial, Annual subscription $199.00 per year·save 17%·7-day free trial 카드가 보인다](assets/posts/ai-tool-explore-20-lookx/capture-pricing.jpg)

요금 페이지는 **Individuals / Team / Education** 세 탭으로 나뉜다. Individuals 탭에서 Basic **FREE**, Monthly **$20/월**, Annual **$199/년**(save 17%)이 나온다. 유료 두 플랜 모두 **7-day free trial** 버튼이 있다.

### 캡처 ③ 앱 작업 공간 — /pc/home

![캡처 3 — LookX 앱 작업 공간(lookx.ai/pc/home)의 첫 화면. 왼쪽 메뉴에 Home·Chat Generation (new)·Creations Plaza·Models Agora, Image Tools(Image Rendering·Text to Image·Real Time·Image Edit), Video Tools(Text to Video·Image to Video), Model Tools(Train Models), 가운데 「LookX AI 4.1 is Released! Best architectural model ever」 배너와 Recommended Tools(Chat Generation·Image Generation – Gen4·Text to Image – Gen3.5·Real Time) 카드가 보인다](assets/posts/ai-tool-explore-20-lookx/capture-app.jpg)

`lookx.ai/pc/home` 은 **로그인 없이도 화면이 열렸다.** 왼쪽 메뉴에 Image Tools · Video Tools · Model Tools가 있고, 가운데 **"LookX AI 4.1 is Released! Best architectural model ever"** 배너와 Recommended Tools 카드가 있다.

### 캡처 ④ Image Rendering 클릭 → "Welcome to LookX" 로그인 모달 (로그인 벽)

![캡처 4 — LookX 앱에서 Image Rendering을 누르면 뜨는 「Welcome to LookX」 로그인 모달. Don't have an account? Sign up 링크, Continue with Google 버튼, Email·Password 입력란과 Forgot password, Sign in 버튼, TERMS OF SERVICE 안내가 보인다](assets/posts/ai-tool-explore-20-lookx/capture-login.jpg)

왼쪽 메뉴의 **Image Rendering**을 누르면 **"Welcome to LookX"** 로그인 모달이 뜬다. Continue with Google, Email·Password, Forgot password, Sign up, Terms of Service 안내가 있다. **로그인하지 않아서 실제 렌더는 미확인**이다.

## 10. 비로그인 직접 해 본 것

- 공식 홈 · Pricing(Individuals·Team·Education) · About · Terms · Help Center(Notion) 열람
- `lookx.ai/pc/home` 앱 화면까지 열림 — 메뉴와 Recommended Tools 표시
- **Image Rendering** 클릭 → **"Welcome to LookX" 로그인 모달**에서 멈춤
- 플러그인 다운로드 링크(`lookx.ai/pc/plugin/install`)는 **404 Not Found**
- 실제 렌더 생성·모델 학습·영상 생성은 **로그인 뒤 기능이라 미확인**

![슬라이드 10 — 비로그인 직접 해 본 것](assets/posts/ai-tool-explore-20-lookx/slide-10.jpg)

## 11. 한국 실무에 쓸 수 있나

- **브라우저에서 바로** — 설치 없이 Image Rendering·Real Time·Text to Image
- **SketchUp · Rhino 플러그인** — 국내 실무에서 많이 쓰는 모델링 도구를 지원
- **Basic 무료(100 X-points)** — 카드 없이 시작
- **구독자는 이미지 생성 무제한** + 580 X-points/월 — 렌더를 많이 돌리는 사무소에 유리한 구조
- **언어는 English · 中文** — 한국어 지원은 이번 확인 범위 밖이다
- **저작권 — 구독자만 생성물 소유권이 사용자**에게 있다. **비구독자(Basic)는 개인·비상업적 용도로만** 쓸 수 있다고 약관에 적혀 있다
- **환불 7일 · 자동 갱신** — 도입 전 약관을 확인한다

**결론: 이미지 렌더링·실시간 생성·영상·전용 모델 학습까지 한 곳에 담은, 건축 전용 종합 AI 플랫폼이다.** 다만 상업용으로 쓸 때는 **구독 플랜**이어야 생성물 소유권이 사용자에게 온다는 점을 먼저 확인해야 한다.

## 12. 어떻게 쓰나요? — 기본 사용법 5단계

**1단계 — 가입(또는 7일 무료 체험).** lookx.ai에서 가입하면 Basic 무료(카드 불필요), 유료 플랜은 7-day free trial로 시작한다.

**2단계 — Image Tools → Image Rendering → Render Scene → Image Generation.**

**3단계 — 분야·장면·Base Image.** 설계 분야(Architecture / Interior)와 장면을 고르고 Base Image를 업로드한다(드래그 · 클릭 · Ctrl+V).

**4단계 — 유형·효과 선택.** 렌더링 유형·출력 효과를 고르고, 필요하면 Style Reference Image를 넣고, More에서 Negative prompt·Seed를 설정한다.

**5단계 — 생성 후 보정·내보내기.** 렌더를 생성하고 Image Edit·Upscale로 보정한 뒤, Video Tools로 영상도 만들 수 있다.

![슬라이드 11 — 기본 사용법 5단계](assets/posts/ai-tool-explore-20-lookx/slide-11.jpg)

## 13. 좋은 점과 주의할 점·한계

| 좋은 점 | 주의할 점·한계 |
| --- | --- |
| **건축 전용 플랫폼** — 렌더링 · 실시간 · 영상 · 모델 학습 | **저작권** — 구독자만 소유권 보유, 비구독자는 개인·비상업용만 |
| **Basic 무료** — 100 X-points, 카드 불필요 | **유료 플랜은 7일 체험 후 자동 갱신** |
| **구독자는 이미지 무제한** + 580 X-points/월 | **한국어 미확인** — English · 中文 |
| **SketchUp · Rhino 플러그인** | 플러그인 다운로드 링크가 **404**였음 (이번 확인 시점) |
| **Train Custom Models** — 첫 세션 무료 | 정확한 크레딧 비용은 **학습 시점에 확인** |
| **Top-up 만료 없음 · 환불 7일 요청** | 실제 렌더 품질은 **로그인 뒤에만 확인 가능** — 이번엔 미확인 |

**실무 체크리스트** — LookX를 검토한다면, 다음 일곱 가지를 그대로 확인하시길 권한다.

- [ ] 상업적 사용을 원한다면 **구독 플랜**(Monthly $20·Annual $199)인지 확인했나 — 비구독자 생성물은 회사 소유
- [ ] **7일 무료 체험·자동 갱신**과 취소 경로(Manage your plan)를 확인했나
- [ ] 구독 시 **이미지 생성 무제한 + 580 X-points/월**의 범위(모델 학습·업스케일 등)를 확인했나
- [ ] **Train Models** 비용(300 X-credit/회, 첫 세션 무료)을 확인했나
- [ ] **환불 7일 이내 요청** 조건과 약관을 확인했나
- [ ] SketchUp · Rhino 버전 호환과 **플러그인 다운로드** 가능 여부를 확인했나
- [ ] 데이터 처리(서비스 제공·개선 목적 저장·처리) 약관을 확인했나

## 14. 정리 — 숫자로 보는 LookX

- LookX는 **2023년 LA에서 창업한 LookX AI, Inc**의 건축 전용 AI 플랫폼 — **Smart · Fast · Precise**, 언어 English · 中文
- **Basic FREE**(100 X-points) · **Monthly $20/월** · **Annual $199/년**(17% 절약) · **Team $269/월**(5 seats · 3,000 X-points 공유)
- 구독: **unlimited image generations** · 580 X-points/월 · Lightning Lane · **7-day free trial**
- **Train Models 300 X-credit/회**(첫 회 무료) · **Top-up 만료 없음**
- 주요 기능 **9가지** · SketchUp·Rhino 플러그인 · 확인일 **2026-12-27**

이것으로 4부(렌더링, ⑱~⑳)를 마친다.

![슬라이드 12 — 정리: 숫자로 보는 LookX](assets/posts/ai-tool-explore-20-lookx/slide-12.jpg)

관련 글: [건축AI 도구 탐구 ⑲ mnml.ai — 브라우저와 BIM 플러그인으로 쓰는 건축AI 렌더링 스튜디오](/posts/ai-tool-explore-19-mnml/) · [건축AI 도구 탐구 ⑱ Veras(Chaos) — 건축AI 렌더링 플러그인](/posts/ai-tool-explore-18-veras/) · [건축AI 도구 탐구 ⑰ SketchUp(Trimble) — 3D 모델링 소프트웨어와 Claude용 MCP 커넥터](/posts/ai-tool-explore-17-sketchup/)
