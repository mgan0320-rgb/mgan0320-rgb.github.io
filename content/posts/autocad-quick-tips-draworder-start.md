---
title: "[AutoCAD] 객체 뒤로 보내기·초기 화면 이동 — 드로우오더와 시작 탭, 짧은 실무 팁"
date: 2026-12-24
order: 23
category: AI 건축·업무 활용
sub_category: 설계공모·LLM
tags: AutoCAD, 캐드, DRAWORDER, 드로우오더, TEXTTOFRONT, HATCHTOBACK, STARTMODE, GOTOSTART, ZOOM, ViewCube, 단축키, 실무 팁
summary: 2026년 12월 14일 수집한 제미나이 최근 대화 목록에 「AutoCAD 객체 뒤로 보내기」와 「초기 화면 이동」 두 제목이 남아 있습니다. 본문은 열지 못해, Autodesk 공식 도움말을 기준으로 드로우오더(DRAWORDER)의 네 가지와 TEXTTOFRONT·HATCHTOBACK, 시작 탭(STARTMODE·GOTOSTART)과 이전 보기(ZOOM Previous)·ViewCube Home view를 정리했습니다. 같은 공간에서만 통하고, 시작 탭을 다시 켜려면 재시작이 필요하다는 점이 자주 걸리는 곳입니다.
cover: assets/posts/autocad-quick-tips-draworder-start/cover.jpg
cover_alt: AutoCAD 객체 뒤로 보내기·초기 화면 이동 — 드로우오더와 시작 탭, 짧은 실무 팁
slug: autocad-quick-tips-draworder-start
---

안녕하세요, 미지안 건축사사무소입니다.

캐드에서 막히는 곳은 대개 큰 기능이 아닙니다. 해치가 선을 가리고, 글자가 표에서 빠지고, 시작 탭이 사라져 있는 식입니다. 2026년 12월 14일 수집한 제미나이 최근 대화 35건의 제목 목록에는 **「AutoCAD 객체 뒤로 보내기」**와 **「초기 화면 이동」**이 나란히 남아 있습니다.

두 대화의 본문은 열지 못했습니다. 그래서 이 글은 두 제목에서 출발해, **Autodesk 공식 도움말이 설명하는 명령과 시스템 변수**를 2026년 12월 24일 기준으로 정리했습니다. "초기 화면 이동"은 시작 탭으로 가는 것과 하던 보기로 돌아가는 것, 두 갈래로 읽을 수 있어 둘 다 다룹니다.

> **근거 안내.** 이 글은 2026-12-14 수집 제미나이 최근 대화 목록의 제목 두 개(「AutoCAD 객체 뒤로 보내기」, 「초기 화면 이동」)에서 출발했습니다. 대화 시점·본문·답변은 확인하지 못했습니다. 명령·옵션·시스템 변수의 값은 Autodesk AutoCAD 도움말(2026)과 Autodesk 기술 자료를 2026-12-24 확인한 내용입니다. 8절의 상황별 처방은 이 글의 정리입니다. 화면 구성과 단축키는 버전·설정에 따라 다를 수 있습니다.

![표지 — AutoCAD 객체 뒤로 보내기·초기 화면 이동](assets/posts/autocad-quick-tips-draworder-start/cover.jpg)

![슬라이드 1 — AutoCAD 객체 뒤로 보내기·초기 화면 이동](assets/posts/autocad-quick-tips-draworder-start/slide-01.jpg)

## 1. 기록으로 확인된 두 제목

| 항목 | 내용 |
| --- | --- |
| 출처 | 제미나이 최근 대화 목록(2026-12-14 수집, 35건) |
| 제목 ① | 「AutoCAD 객체 뒤로 보내기」 |
| 제목 ② | 「초기 화면 이동」 |
| 확인한 것 | 제목 두 줄 |
| 확인하지 못한 것 | 대화 시점, 본문, 답변, 어떤 도면에서 막혔는지 |

제목만으로는 "뒤로 보내기"가 한 객체를 뒤로 보내는 이야기인지, 도면 전체의 그리기 순서를 정리하는 이야기인지 알 수 없습니다. 그래서 일반적인 경우를 모두 덮도록 정리했습니다.

![슬라이드 2 — 기록으로 확인된 두 제목](assets/posts/autocad-quick-tips-draworder-start/slide-02.jpg)

## 2. 객체가 가려질 때 — 드로우오더의 네 가지

AutoCAD는 **새로 만든 객체를 기존 객체 앞에** 그립니다. 그래서 해치·이미지·굵은 폴리선·채움 영역이 선이나 글자를 가리는 일이 생깁니다. 이때 쓰는 명령이 **DRAWORDER(단축 DR)**입니다. 그리기 순서는 화면 표시 순서이면서 **플롯 순서**이기도 합니다.

| 옵션 | 하는 일 |
| --- | --- |
| **Front** (맨 앞) | 고른 객체를 도면의 맨 위로 |
| **Back** (맨 뒤) | 고른 객체를 도면의 맨 아래로 |
| **Above Objects** (객체 위) | 고른 객체를 **지정한 참조 객체 바로 위**로 |
| **Under Objects** (객체 아래) | 고른 객체를 **지정한 참조 객체 바로 아래**로 |

쓰는 순서는 이렇습니다. ① DRAWORDER 입력 → ② 순서를 바꿀 객체 선택, Enter → ③ 옵션 선택 → ④ Above/Under는 **참조 객체를 따로 선택**하고 Enter. Front/Back은 ③에서 끝납니다.

![슬라이드 3 — 객체가 가려질 때: 드로우오더의 네 가지](assets/posts/autocad-quick-tips-draworder-start/slide-03.jpg)

## 3. 명령 한 줄로 끝내는 세 가지

전체를 한 번에 정리할 때는 DRAWORDER의 옵션별 명령을 씁니다. 리본의 **홈 › 수정 패널 › Draw Order** 드롭다운에도 같은 명령이 있습니다.

- **TEXTTOFRONT** — 도면의 모든 문자·치수·지시선을 다른 객체 앞으로. 문자·치수·지시선 중 무엇을 올릴지도 고를 수 있습니다
- **HATCHTOBACK** (단축 **HB**) — 도면의 모든 해치를 다른 객체 뒤로
- **DRAWORDER** (단축 **DR**) — 고른 객체 하나하나의 순서를 바꿀 때

글자를 하나하나 고르지 않아도 됩니다. 도면 전체의 문자를 올리려면 TEXTTOFRONT 한 줄이면 됩니다.

![슬라이드 4 — 명령 한 줄로 끝내는 세 가지](assets/posts/autocad-quick-tips-draworder-start/slide-04.jpg)

## 4. 드로우오더가 안 먹힐 때 — 같은 공간인가

가장 먼저 확인할 것은 **모델 공간과 배치(도면 공간) 중 어디에 있느냐**입니다. Autodesk 도움말은 겹치는 객체의 순서를 **같은 공간 안에서만** 바꿀 수 있고, 모델 공간과 배치 사이에서는 바꿀 수 없다고 적습니다. 배치에서 보이는 모델 공간 객체를 뒤로 보내려 해도 배치의 객체와는 순서를 맞출 수 없습니다.

- **DRAWORDERCTL** — 객체를 만들거나 편집할 때 겹침을 기본으로 어떻게 표시할지 정합니다
- **HPDRAWORDER** — 해치와 채움의 그리기 순서를 정합니다
- 화면이 바로 바뀌지 않으면 **REGEN**으로 도면을 다시 그려 봅니다

![슬라이드 5 — 드로우오더가 안 먹힐 때: 같은 공간인가](assets/posts/autocad-quick-tips-draworder-start/slide-05.jpg)

## 5. 새 객체의 순서 — 먼저 고른 객체를 닮는다

FILLET이나 PEDIT처럼 **여러 기존 객체로 새 객체를 만드는 명령**의 결과는, **먼저 고른 객체의 그리기 순서**를 물려받습니다(도움말 기준). 그래서 결과물이 기대와 다른 순서로 보이면, 명령을 다시 하기 전에 **어느 객체를 먼저 골랐는지**를 돌아보면 됩니다. 고르는 순서를 바꾸면 결과의 순서도 바뀝니다.

![슬라이드 6 — 새 객체의 순서: 먼저 고른 객체를 닮는다](assets/posts/autocad-quick-tips-draworder-start/slide-06.jpg)

## 6. 초기 화면 이동 ① — 시작 탭

"초기 화면"을 **AutoCAD를 열었을 때의 시작 탭**으로 읽으면, 명령은 둘입니다.

- **GOTOSTART** — 어느 도면 탭에서든 시작 탭으로 바로 이동합니다. 버전에 따라 **Ctrl+Home**도 같은 일을 합니다
- **STARTMODE** — 시작 탭을 보이게 하는 시스템 변수입니다

| STARTMODE | 결과 |
| --- | --- |
| **1** | 시작 탭을 보인다 |
| **0** | 시작 탭을 숨긴다 |

주의할 점은 **STARTMODE를 0에서 1로 바꿀 때**입니다. 도움말과 현장 안내에 따르면 그 자리에서 바로 나타나지 않고, 명령줄에 "응용프로그램을 다시 시작하면 복원된다"는 안내가 나옵니다. **AutoCAD를 닫았다 다시 열어야** 시작 탭이 돌아옵니다. 0으로 숨기는 쪽은 즉시 반영됩니다.

또 하나, STARTMODE는 **도면 파일이 아니라 레지스트리에 저장**되므로 모든 도면에 똑같이 적용되고 세션이 바뀌어도 유지됩니다.

![슬라이드 7 — 초기 화면 이동 ①: 시작 탭](assets/posts/autocad-quick-tips-draworder-start/slide-07.jpg)

## 7. 초기 화면 이동 ② — 하던 보기로 돌아가기

"초기 화면"을 **작업 시작 때의 보기**로 읽으면 ZOOM의 옵션이 답입니다.

- **ZOOM Previous** — 이전 보기로 한 단계씩 되돌아갑니다. **Z → P** 두 글자로 됩니다
- **ZOOM Extents** — 도면의 모든 객체가 보이도록 범위를 맞춥니다 (**Z → E**)
- **ZOOM Window** — 직사각형 영역을 지정해 그 안을 보여 줍니다 (**Z → W**)

마우스 휠도 그대로 씁니다. 휠을 누른 채 움직이면 **팬**, 휠을 굴리면 **줌**입니다. 도움말이 강조하는 것은 **커서의 위치**입니다. 커서를 돋보기처럼 생각하고, 보고 싶은 곳에 커서를 두고 굴리면 그 자리가 중심이 됩니다.

**3D 뷰**에서는 ViewCube의 **Home view**가 같은 역할을 합니다. ViewCube에 마우스를 올리면 나타나는 집 모양 아이콘을 오른쪽 클릭 → 「Set Current View as Home」으로 지금 보기를 저장하고, 집 아이콘이나 ViewCube 메뉴의 「Home」으로 돌아옵니다. Home view는 모델과 함께 저장되며, 비교적 최근 버전에서 만든 도면의 기본값은 Top/Left/Front 방향입니다. ViewCube 자체는 **NAVVCUBE** 명령으로 켜고 끕니다.

![슬라이드 8 — 초기 화면 이동 ②: 하던 보기로 돌아가기](assets/posts/autocad-quick-tips-draworder-start/slide-08.jpg)

## 8. 상황별 처방 다섯

**아래는 이 글의 정리입니다.**

| 상황 | 먼저 할 일 |
| --- | --- |
| 해치가 벽선·문자를 가린다 | **HATCHTOBACK(HB)** 한 줄. 전체가 아니라면 DRAWORDER로 고른 해치만 **Back** |
| 치수·문자가 해치에 묻힌다 | **TEXTTOFRONT** 한 줄 |
| 해치는 선 뒤, 문자 앞에 두고 싶다 | DRAWORDER → 해치 선택 → **Above/Under**에서 참조 객체를 문자로 |
| 배치에서 모델 공간 객체가 가려진다 | 같은 공간 안에서만 순서를 바꿀 수 있음을 확인. 배치는 배치 객체로 정리 |
| 시작 탭이 사라졌다 | **STARTMODE 1**을 넣고 **AutoCAD를 다시 시작** |

![슬라이드 9 — 상황별 처방 다섯](assets/posts/autocad-quick-tips-draworder-start/slide-09.jpg)

## 9. 자주 하는 실수 세 가지

- **Front만 쓰면 다른 게 가려진다** — 맨 앞으로 보내면 그 객체가 다른 것까지 덮습니다. 중간에 두고 싶으면 **Above/Under**로 참조 객체를 지정합니다
- **공간이 다르다** — 모델 공간과 배치의 객체는 서로 순서를 바꿀 수 없습니다. "안 먹힌다"면 먼저 탭을 봅니다
- **STARTMODE 1을 넣고 재시작을 안 한다** — 0 → 1은 자리에서 반영되지 않습니다. 닫았다 다시 열어야 합니다

![슬라이드 10 — 자주 하는 실수 세 가지](assets/posts/autocad-quick-tips-draworder-start/slide-10.jpg)

## 10. 숫자로 보면

- **4** — DRAWORDER의 옵션(Front·Back·Above Objects·Under Objects)
- **2** — 순서를 바꿀 수 있는 공간(모델 공간·배치)
- **0 · 1** — STARTMODE 값(숨김·보임)
- **3** — ZOOM의 기본 옵션(Previous·Extents·Window)
- **Z → P** — 이전 보기로 돌아가는 두 글자
- **DR · HB** — DRAWORDER·HATCHTOBACK의 단축 별칭
- **1** — ViewCube Home view

![슬라이드 11 — 숫자로 보면](assets/posts/autocad-quick-tips-draworder-start/slide-11.jpg)

## 11. 근거·한계

- **확인한 것** — 2026-12-14 수집 제미나이 최근 대화 목록의 제목 두 개
- **확인하지 못한 것** — 두 대화의 시점·본문·답변, 어떤 도면과 버전에서 막혔는지
- **공식 자료 기준** — Autodesk AutoCAD 도움말(DRAWORDER·TEXTTOFRONT·HATCHTOBACK·DRAWORDERCTL·HPDRAWORDER·STARTMODE·ZOOM·ViewCube·NAVVCUBE), Autodesk 단축키 자료, Autodesk 2017 Tips & Tricks 문서. 2026-12-24 확인
- **이 글의 정리** — 8절의 상황별 처방
- **주의** — 메뉴 이름, 단축키, 기본값은 버전과 설정에 따라 다릅니다. AutoCAD LT와 전체 버전의 차이는 확인하지 못했습니다
- 인명·회사명·계정은 싣지 않았습니다

![슬라이드 12 — 근거·한계: 제목 두 줄과 공식 도움말까지](assets/posts/autocad-quick-tips-draworder-start/slide-12.jpg)

## 마무리 — 순서는 명령 한 줄로 돌아온다

가려진 객체는 대개 **명령 한 줄**로 정리됩니다. 해치 전체면 HB, 문자·치수 전체면 TEXTTOFRONT, 하나만이면 DR. 그리고 순서를 바꿔도 안 되면 **같은 공간인지**를 먼저 봅니다. 초기 화면도 마찬가지입니다. 시작 탭은 STARTMODE와 GOTOSTART, 하던 보기는 Z → P와 ViewCube의 집. 네 가지 이름만 기억해 두면 도면을 열자마자 막히는 일은 줄어듭니다.

읽어 주셔서 감사합니다.
