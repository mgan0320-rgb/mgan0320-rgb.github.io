---
title: [건축AI 도구 탐구 ⑱] Veras(Chaos) — 건축AI 렌더링 플러그인
date: 2026-12-27
order: 104
category: AI·자동화
sub_category: 건축AI 도구 탐구
tags: 건축AI, 건축AI 도구 탐구, Veras, 베라스, Chaos, 카오스, AI렌더링, 렌더링, SketchUp, Revit, Rhino, Archicad, AutoCAD, Enscape, V-Ray, AI시각화
summary: 건축 AI 도구 22개를 하나씩 직접 열어 보는 연재 ⑱편. Chaos의 Veras는 SketchUp·Revit·Rhino·Archicad·AutoCAD 등 BIM/CAD 안에서 스케치·이미지·3D 모델을 AI로 포토리얼 이미지·영상·3D로 바꾸는 렌더링 플러그인입니다. 가격은 Veras Starter ₩24,000/월(연간 결제, 연 ₩288,000)·Pro ₩41,000/월(연 ₩492,000)·Ultra ₩181,000/월(월간)이고 무료 상시 플랜 없이 14일 무료 체험(100 크레딧, 영상 렌더 20편)을 제공합니다. 30+ AI 모델과 8개 CAD/BIM 프로그램 지원, 데이터 처리·저작권 FAQ, 비로그인 공식 페이지 캡처 4장과 기본 사용법 5단계를 정리했습니다.
cover: assets/posts/ai-tool-explore-18-veras/cover.jpg
cover_alt: 건축AI 도구 탐구 ⑱ Veras(Chaos) — 건축AI 렌더링 플러그인 표지
slug: ai-tool-explore-18-veras
---

안녕하세요, 미지안 건축사사무소입니다.

건축 AI 도구 스물두 개를 하나씩 직접 열어 보고 "자세히, 천천히, 쉽게" 풀어 보는 연재 **「건축AI 도구 탐구」**의 ⑱편은 **Veras(Chaos)** 입니다. 이번 편부터 **4부(렌더링)** 입니다.

Veras 공식 홈페이지 첫 화면의 문장은 이렇습니다.

> **"Your AI creative partner for faster design exploration & modeling."**
> **"From a sketch, image, or prompt to a fully editable 3D scene. From a 3D model to a photoreal image or animation. All natively in your BIM, in minutes."**

2026년 12월 27일 **chaos.com/veras** 첫 화면에 적혀 있던 말입니다. 위쪽 배너에는 **"Nano Banana 3 is here. Get 5,000 bonus credits and go bananas!"** 라는 기간 한정 안내가 붙어 있었습니다.

이 시리즈는 세 부분으로 씁니다. **① 쉬운 설명 → ② 실사 캡처로 화면 짚어보기 → ③ 슬라이드 정리.** 이번 ⑱편 슬라이드 12장은 **공식 페이지에서 직접 캡처한 화면과 공식 문구**를 바탕으로 정리한 캡처 기반 슬라이드입니다. Veras는 **Chaos 계정 로그인**이 있어야 플러그인과 웹 앱(`veras.evolvelab.io`)을 쓸 수 있어, 이번에는 **로그인 없이 볼 수 있는 공식 홈 · 요금(연간/월간) · 14일 무료 체험 · 기능 페이지 · Chaos 로그인 화면**까지를 직접 캡처했습니다. 플러그인 실행 화면과 실제 렌더는 로그인 뒤 기능이라 **미확인**으로 밝혀 둡니다.

> **근거 안내.** 이 글은 2026-12-27 10:58~11:03(KST) 무렵 브라우저로 직접 연 Veras 공식 홈페이지(chaos.com/veras), 요금 절, 14일 체험 페이지(chaos.com/veras/trial), 기능 페이지(chaos.com/veras/features), What's new(chaos.com/veras/whats-new), FAQ와 Veras 도움말(documentation.chaos.com)을 근거로 썼습니다. `veras.evolvelab.io`는 **accounts.chaos.com Chaos 계정 Sign in 화면**으로 넘어가, 로그인 없이 플러그인·웹 앱을 실행하지는 못했습니다. 회원가입·결제·체험 시작은 하지 않았습니다. 가격·기능은 바뀔 수 있어 도입 전 공식 페이지를 다시 확인하시길 권합니다.

![표지 — 건축AI 도구 탐구 ⑱편 Veras(Chaos) — 건축AI 렌더링 플러그인](assets/posts/ai-tool-explore-18-veras/cover.jpg)

![슬라이드 1 — 건축AI 도구 탐구 ⑱ Veras (Chaos)](assets/posts/ai-tool-explore-18-veras/slide-01.jpg)

## 1. 한눈에 보는 Veras

먼저 Veras를 한 장의 표로 정리했습니다.

| 항목 | 내용 |
| --- | --- |
| 이름 | **Veras** (Chaos Veras) |
| 운영 | Chaos (카오스) — V-Ray · Enscape · Corona 제작사 |
| 분야 | 건축AI 렌더링 — 스케치·이미지·프롬프트·3D 모델 → 포토리얼 이미지·영상 |
| 요금 | **Veras Starter ₩24,000/월** (연간 결제) ~ **Ultra ₩181,000/월** (월간 결제) · 세금 별도 |
| 체험 | **14일 무료 체험** (100 크레딧 · 영상 렌더 20편) — 무료 상시 플랜 없음 |
| 사이트 | https://www.chaos.com/veras |
| 확인일 | 2026-12-27 (KST) |

![슬라이드 2 — 한눈에 보는 Veras](assets/posts/ai-tool-explore-18-veras/slide-02.jpg)

## 2. 지원 프로그램 — BIM · CAD · 엔진

공식 홈은 Veras가 **BIM/CAD 안에서 바로** 돌아간다고 소개합니다.

- **Works with** — Revit · SketchUp · Rhino · Archicad · Vectorworks · Autodesk Forma · Allplan · **AutoCAD**
- **Available in** — Enscape · V-Ray · Corona · **Web app**(`veras.evolvelab.io`)
- **AutoCAD**는 AutoCAD 2025 · 2026 · 2027 (Windows)을 지원합니다
- 홈 첫 화면 카운터 — **100k+ Downloads · 30M+ Renders · 30+ 모델** (Nano Banana · GPT-6 Astra · Opus 5.5)

![슬라이드 3 — 지원 프로그램 (BIM · CAD · 엔진)](assets/posts/ai-tool-explore-18-veras/slide-03.jpg)

## 3. 주요 기능 — 워크플로 4 + 기능 16

공식 Features 페이지가 내세우는 기능입니다.

**대표 워크플로 4가지**

- **Image to 3D model** — 스케치·평면도·이미지를 편집 가능한 3D 씬으로 (Revit · Rhino · SketchUp)
- **Build custom workflows (Nodes)** — 이미지·영상·3D 생성을 한 워크플로로 연결
- **3D model to image** — 3D 모델을 텍스트 프롬프트와 프리셋으로 포토리얼 이미지로
- **Image to video** — 이미지를 프롬프트·프리셋으로 영상으로

**그 밖의 기능**

- Sketch to image · Text to image · One click stylised renderings · Mood board 입력
- 2D 평면도 → 3D 퍼스펙티브 · 3D → 악소노메트릭 다이어그램
- Annotative edits(렌더 위에 그려서 수정) · 장면에 에셋 채우기 · 단일 이미지에서 여러 시점 · Image as Input

![슬라이드 4 — 주요 기능 (워크플로 4 + 기능 16)](assets/posts/ai-tool-explore-18-veras/slide-04.jpg)

## 4. 요금 — Veras 플랜 (KRW, 세금 별도)

2026년 12월 27일 공식 요금 절 기준입니다. 한국에서 접속한 페이지라 통화는 **원화(₩)** 로 표시됐고 **세금은 별도**입니다.

| 플랜 | 가격 | 크레딧 · 환산 (공식 안내) |
| --- | --- | --- |
| **Veras Starter** | **₩24,000/월** — 연간 결제, 연 ₩288,000 | 500 크레딧 — ≈ Nano Banana 2 1K 이미지 50장 또는 AI 영상 50편/월 |
| **Veras Pro** | **₩41,000/월** — 연간 결제, 연 ₩492,000 | 2,000 크레딧 — ≈ 이미지 200장 또는 AI 영상 200편/월 |
| **Veras Ultra** | **₩181,000/월** — 월간 결제만 | 6,000 크레딧 — ≈ 이미지 600장 또는 AI 영상 600편/월 |
| 월간 결제 | Starter ₩30,000/월 · Pro ₩84,000/월 · Ultra ₩181,000/월 | "1 license – billed monthly" |

- 연간 결제 탭에 **"Save up to 50%"** 표시 — 연간 결제가 월간보다 저렴합니다
- **Named license** — 개인 전용 라이선스, Chaos 로그인으로 어느 기기에서나 사용
- **Always included** — 무료 지원·학습 자료 · 커뮤니티 · **14일 환불 보장*** · 지속 업데이트
- **세금 별도** · 구독은 취소할 때까지 자동 갱신(당시 표준 가격)
- **"All Chaos products are intended for professional use only"** — 전문가용
- **AI 크레딧을 사용하면 환불 권한이 사라집니다** (Use of AI credits voids the right to a refund) — 공식 안내
- **기간 한정 프로모션** — 2026-12-10~31 연간 라이선스 구매 시 5,000 크레딧 추가(2027-01-04 지급, 2027-03-31 만료, Chaos 계정당 1회)
- 가격·구성은 바뀔 수 있습니다. 도입 전 공식 페이지를 다시 확인하시길 권합니다

![슬라이드 5 — Veras 요금 플랜](assets/posts/ai-tool-explore-18-veras/slide-05.jpg)

## 5. 무료인가요? — 14일 무료 체험 (무료 상시 플랜 없음)

Veras에는 **상시 무료 플랜이 없습니다.** 대신 **14일 무료 체험**이 있습니다.

| 구분 | 14일 무료 체험 | 유료 구독 |
| --- | --- | --- |
| 가격 | **₩0 / 14-day free trial** | Starter ₩24,000/월 ~ (연간 결제) |
| 크레딧 | **100 크레딧** — ≈ Nano Banana 2 1K 이미지 10장 또는 AI 영상 10편 | Starter 500 · Pro 2,000 · Ultra 6,000 |
| 영상 렌더 | **20편** | 플랜 크레딧에 따름 |
| 포함 기능 | 모든 기능 · 기술 지원 · 무료 학습 자료 | 모든 기능 |
| 라이선스 | 체험 중 **Named license**(개인용) | Named / Floating |
| 결제 | 선불 청구 없음 — 무료 기간이 끝나면 자동 결제 시작 | 연 결제 또는 월 결제 |

- 체험 후 **Named license**는 연 **₩492,000**, **Floating license**는 연 **₩756,000**으로 청구됩니다
- **Floating license**(팀 라이선스)는 유료 구독으로 전환한 뒤 공유할 수 있습니다
- 체험 종료 **하루 전까지** 취소할 수 있습니다
- "No upfront charges—your payment starts automatically after the free period."
- 결제·체험 시작은 이번 확인에서 하지 않았습니다

![슬라이드 6 — 무료인가요? 14일 무료 체험](assets/posts/ai-tool-explore-18-veras/slide-06.jpg)

## 6. AI 모델 — 무엇이 그리나

Veras FAQ의 "What is the underlying AI model?" 답변에 적힌 모델 목록입니다.

- **Nano Banana 2**(Google Gemini 3 Flash) · **Nano Banana Pro**(Gemini 3 Pro) · **Nano Banana 3**
- **Stable Diffusion**(LAION) · **WAN 2.2**(이미지→영상) · **Veo 3.1**(Lite · Fast · Standard) · **Gemini Omni**
- **Grok Imagine**(Fast · 1k · 2k) · **Grok Imagine Video** · **GPT-6 Astra** · **Claude Opus 5.5**
- **Tencent Hunyuan 3D 3.1**(이미지→3D) · **Microsoft Trellis**(이미지→3D 에셋) · **Florence 2**(이미지 캡션) · **Qwen 2511**(이미지 회전)
- 홈 카운터는 **30+ 모델**이라고 적고 있습니다

![슬라이드 7 — AI 모델](assets/posts/ai-tool-explore-18-veras/slide-07.jpg)

## 7. 새 소식 — What's new (2026)

공식 What's new 페이지에 실린 최신 업데이트입니다.

- **Veras for AutoCAD** — AutoCAD 2025 · 2026 · 2027(Windows)에서 현재 뷰로 이미지·영상 생성
- **Nano Banana 3** — 1K · 2K · 4K 출력, 소스 이미지 + 참고 이미지 최대 8장
- **Improved Design Lock** — 참조 렌더의 재료·색·조명·식재를 다른 뷰에 유지
- **새 모델** — Nano Banana Image 2.1 · GPT Image 2.6
- **Veras in 10 additional languages** — 언어 10개 추가
- **Revit 리본에 Nodes 워크플로 최대 14개 고정** · **Veras inside Enscape** (Enscape의 라이브 뷰에서 바로 생성)

![슬라이드 8 — 새 소식 (What's new 2026)](assets/posts/ai-tool-explore-18-veras/slide-08.jpg)

## 8. 데이터와 저작권 — 공식 FAQ

- **클라우드로 보내는 것** — 카메라 뷰와 형상 스냅샷(essential data)만 보내며, 원본 이미지·형상은 저장·공유하지 않는다고 FAQ에 적혀 있습니다
- **암호화** — 전송·저장 모두 AES-256 · TLS 1.2 (REST API), Firebase/Firestore
- **처리 서버** — 미국 내 보안 서버(AWS·Azure, ISO 27001)
- **AI 모델 학습에 사용하지 않음**, 제3자 공유 없음
- **저작권** — Chaos는 출력물 소유권을 주장하지 않습니다. 다만 제품 운영·개선을 위한 제한적 사용 권한은 보유합니다
- "As long as the input is yours, the output is yours." — 입력이 당신의 것이면 출력도 당신의 것

![슬라이드 9 — 데이터와 저작권 (공식 FAQ)](assets/posts/ai-tool-explore-18-veras/slide-09.jpg)

## 9. 실사 캡처로 화면 짚어보기

2026년 12월 27일 오전에 브라우저로 **Veras 공식 페이지를 직접 열어** 캡처했습니다. 로그인·회원가입·결제는 하지 않았습니다.

### 캡처 ① 첫 화면 — "Your AI creative partner for faster design exploration & modeling."

![캡처 1 — Veras 공식 홈페이지(chaos.com/veras) 첫 화면. 상단 Chaos 로고와 Products·Industry solutions·Learning & Community·Support·Pricing 메뉴, Try·Buy 버튼, 「Nano Banana 3 is here. Get 5,000 bonus credits and go bananas!」 배너와 「Until 31 Dec · Go annual and get 5,000 bonus credits.」, See annual plans·Start your free trial 버튼, 겨울 통나무집 렌더 이미지가 보인다](assets/posts/ai-tool-explore-18-veras/capture-home.jpg)

첫 화면은 **"Nano Banana 3 is here. Get 5,000 bonus credits and go bananas!"** 배너와 **"Your AI creative partner for faster design exploration & modeling."** 문구로 시작합니다. 아래로 **100k+ Downloads · 30+ models · 30M+ Renders** 카운터와 Revit·SketchUp·Rhino·Archicad·Vectorworks·Forma·Allplan·AutoCAD 아이콘이 이어집니다.

### 캡처 ② 요금 — Starter ₩24,000 · Pro ₩41,000 · Ultra ₩181,000

![캡처 2 — Veras 공식 홈페이지의 「Plans & pricing.」 절. Monthly·Annual 선택과 Annual 선택 상태, Veras Starter ₩24000/month · Billed annually ₩288 000, Veras Pro ₩41000/month · Billed annually ₩492 000, Veras Ultra(월간 결제만) 카드와 Add to cart 버튼, Always included 목록(무료 지원·커뮤니티·14일 환불 보장·지속 업데이트)이 보인다](assets/posts/ai-tool-explore-18-veras/capture-pricing.jpg)

요금은 **연간 결제(Annual) 기준 월 금액**으로 표시됩니다 — Starter **₩24,000**, Pro **₩41,000**, Ultra는 **월간 결제만** 합니다. 왼쪽의 Monthly / Annual 토글을 바꾸면 월간 가격(Starter ₩30,000, Pro ₩84,000, Ultra ₩181,000)이 나옵니다.

### 캡처 ③ 14일 무료 체험 — ₩0, 100 크레딧

![캡처 3 — Veras 14일 무료 체험 페이지(chaos.com/veras/trial)의 「Try Veras free for 14 days.」 절. Named license 카드(Includes 100 credits, Up to 10~ Nano Banana 2 1K images or Up to 10~ AI videos, ₩0/14-day free trial, Then billed annually ₩492 000)와 Floating license 카드(Then billed annually ₩756 000), Start your trial 버튼이 보인다](assets/posts/ai-tool-explore-18-veras/capture-trial.jpg)

**14일 무료 체험** 페이지입니다. 체험에는 **100 크레딧**(≈ Nano Banana 2 1K 이미지 10장 또는 AI 영상 10편)이 들어 있고, **선불 청구 없이** 무료 기간이 끝나면 자동으로 연 결제가 시작된다고 안내합니다. 체험 중에는 Named license(개인용)가 주어지고, Floating license(팀 라이선스)는 유료 전환 후 공유할 수 있습니다.

### 캡처 ④ veras.evolvelab.io → accounts.chaos.com Chaos 계정 Sign in 화면 (로그인 벽)

![캡처 4 — Veras 웹 앱(veras.evolvelab.io)에 접속하면 넘어가는 Chaos 계정 로그인 화면(accounts.chaos.com). Chaos 로고와 「Sign in — One Chaos account. All Chaos services.」, 「Your former CGarchitect login, existing Enscape, Anima, or Veras login now works as your Chaos account.」, Username or email 입력란·Continue 버튼, Continue with Google·Continue with Trimble 버튼, New user? Create account 링크와 Chaos Academy 배너가 보인다](assets/posts/ai-tool-explore-18-veras/capture-login.jpg)

Veras 웹 앱(`veras.evolvelab.io`)에 접속하면 **accounts.chaos.com Chaos 계정 Sign in 화면**으로 넘어갑니다. 사용자 이름·이메일, Google·Trimble 간편 로그인, "Create account" 링크가 있습니다. **로그인 없이 체험할 수 있는 Veras 화면은 없었습니다.** 체험 신청 버튼(Start your trial)은 checkout.chaos.com으로 이어졌지만 로딩만 보여 계정 로그인 뒤 기능이라 미확인입니다.

## 10. 비로그인 직접 해 본 것

- 공식 홈 · 요금 절(연간/월간) · 14일 체험 페이지 · Features · What's new · FAQ 열람
- `veras.evolvelab.io` → **accounts.chaos.com Chaos 계정 Sign in 화면**에서 멈춤
- Start your trial → checkout.chaos.com — 로딩 화면만 보이고 계정 로그인 뒤 기능이라 **미확인**
- 플러그인 설치·실제 렌더·Nodes·3D 변환은 **로그인 뒤 기능이라 미확인**
- 가격 페이지 통화는 **원화(₩)**, **세금 별도** 안내

![슬라이드 10 — 비로그인 직접 해 본 것](assets/posts/ai-tool-explore-18-veras/slide-10.jpg)

## 11. 한국 실무에 쓸 수 있나

- **Chaos는 V-Ray · Enscape · Corona를 만드는 회사** — 국내 실무에서 쓰는 렌더링 도구와 같은 회사가 만든 AI 렌더입니다
- **SketchUp · Revit · Rhino · Archicad · AutoCAD 지원** — 국내 실무 주력 도구와 겹칩니다
- **원화(₩) 가격 표시** — 카드·세금 별도. 연간 결제 시 최대 50% 절약
- **무료 상시 플랜 없음** — 14일 체험(100 크레딧) 뒤 유료 구독. 체험은 기간이 끝나면 자동 결제됩니다
- **한국어 지원 여부는 이번 확인 범위 밖** — What's new에 "Veras in 10 additional languages"만 안내되어 있고 어떤 언어인지는 미확인입니다
- **데이터 처리 서버는 미국** — FAQ에 AWS·Azure(ISO 27001)라고 적혀 있습니다
- **저작권** — Chaos는 출력물 소유권을 주장하지 않지만, 국가별 저작권 판단 기준은 다를 수 있다고 FAQ에 명시되어 있습니다

**결론: BIM/CAD 안에서 스케치·모델을 바로 AI 렌더로 바꾸는, 건축 실무 전용에 가장 가까운 AI 렌더링 도구입니다.** 다만 상시 무료 플랜이 없고 크레딧 소진 시 추가 구매가 필요하므로, 14일 체험으로 한 번 써 보고 플랜을 고르는 순서가 현실적입니다.

## 12. 어떻게 쓰나요? — 기본 사용법 5단계

**1단계 — Chaos 계정 만들기.** Chaos 계정을 만들고 **14일 무료 체험**을 시작하거나 구독 플랜을 고릅니다.

**2단계 — 설치 파일(installer) 실행.** CAD 프로그램을 닫고 installer를 실행하면 Veras 플러그인이 자동으로 설치됩니다.

**3단계 — Veras 탭 열기.** 3D 소프트웨어(예: SketchUp)를 열고 툴바의 **Veras 탭**을 클릭합니다.

**4단계 — 뷰·프롬프트·프리셋으로 생성.** 뷰·스케치·이미지·프롬프트·프리셋을 고르고 **Generate** — 크레딧이 차감됩니다.

**5단계 — 다듬고 내보내기.** 마음에 드는 안을 고르고 Annotative edits·Design Lock으로 다듬어 저장·내보내기·영상으로 만듭니다.

![슬라이드 11 — 기본 사용법 5단계](assets/posts/ai-tool-explore-18-veras/slide-11.jpg)

## 13. 좋은 점과 주의할 점·한계

| 좋은 점 | 주의할 점·한계 |
| --- | --- |
| **BIM/CAD 안에서 바로** — SketchUp·Revit·Rhino·Archicad·AutoCAD 등 8개 | **무료 상시 플랜 없음** — 14일 체험 뒤 유료 |
| **30+ AI 모델** — Nano Banana·Veo·Grok Imagine·GPT-6 Astra 등 | **크레딧 소진 시 추가 구매** — 크레딧형 요금 |
| **원화(₩) 가격** — ₩24,000/월부터, 연간 결제 최대 50% 절약 | **세금 별도** · 자동 갱신 · AI 크레딧 사용 시 환불 불가 |
| **14일 무료 체험** — 100 크레딧 · 영상 렌더 20편 | **한국어 지원 여부 미확인** — 언어 10개 추가 안내만 있음 |
| **데이터 학습 미사용** 안내 · 미국 서버 | 처리 서버가 **미국** — 데이터 위치 확인 필요 |
| **저작권** — Chaos는 출력물 소유권 주장 안 함 | 국가별 저작권 판단 기준이 다를 수 있음 |

**실무 체크리스트** — Veras를 검토한다면, 다음 일곱 가지를 그대로 확인하시길 권합니다.

- [ ] 사무소 업무(전문가용)에 쓸 **플랜**을 정했나 — 무료 상시 플랜 없음
- [ ] 14일 체험이 **자동으로 유료 전환**된다는 점과 취소 시점(종료 하루 전)을 확인했나
- [ ] **연간 결제 vs 월간 결제** 가격 차이(Starter ₩24,000 vs ₩30,000, Pro ₩41,000 vs ₩84,000)를 비교했나
- [ ] **크레딧이 얼마나 드는지** — 이미지·영상·3D 변환의 크레딧 단가가 내 업무에 맞나
- [ ] **세금 별도·자동 갱신·AI 크레딧 사용 시 환불 불가** 조건을 확인했나
- [ ] 국내 실무 도구(SketchUp·Revit·Rhino·ArchiCAD) 버전이 **지원 목록**에 있나
- [ ] 프로젝트 데이터가 **미국 서버**에서 처리된다는 점과 저작권 조건을 확인했나

## 14. 정리 — 숫자로 보는 Veras

- Veras는 **Chaos의 건축AI 렌더링 플러그인** — **100k+ 다운로드 · 30M+ 렌더 · 30+ AI 모델 · 8개 CAD/BIM 프로그램**
- **Starter ₩24,000/월**(연 ₩288,000) · **Pro ₩41,000/월**(연 ₩492,000) · **Ultra ₩181,000/월**(월간)
- 월간 결제: Starter ₩30,000 · Pro ₩84,000 · Ultra ₩181,000
- **14일 무료 체험** — 100 크레딧 · 영상 렌더 20편 · 무료 상시 플랜 없음
- **Named 연 ₩492,000** vs **Floating 연 ₩756,000** · 14일 환불 보장* · 세금 별도
- 확인일 **2026-12-27** · 공식 사이트(chaos.com/veras) 기준

이것으로 4부-A(⑱~⑳)의 첫 편 Veras를 마칩니다.

![슬라이드 12 — 정리: 숫자로 보는 Veras](assets/posts/ai-tool-explore-18-veras/slide-12.jpg)

관련 글: [건축AI 도구 탐구 ⑰ SketchUp(Trimble) — 3D 모델링 소프트웨어와 Claude용 MCP 커넥터](/posts/ai-tool-explore-17-sketchup/) · [건축AI 도구 탐구 ⑯ PlanReviewer(플랜리뷰어) — 2D 도면을 공간으로 이해하고 체크리스트를 검토하는 AI](/posts/ai-tool-explore-16-planreviewer/) · [건축AI 도구 탐구 ⑩ Glazir Draft — 브라우저에서 AI로 3D 모델을 만들고 건축 법규까지 검토](/posts/ai-tool-explore-10-glazir/)
