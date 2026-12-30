---
title: [클로드랑 친해지기 ⑬] Canva 연동: AI 디자이너 에이전트 — 포스터·발표자료·멀티 버전 제작과 한계
date: 2026-12-23
category: AI·자동화
sub_category: 클로드랑 친해지기
tags: 클로드, Claude, Canva, 캔바, Canva커넥터, CanvaMCP, AI디자이너, 포스터, 발표자료, 설계공모, 리사이즈, 프롬프트, 디자인초안, 업무자동화, ClaudeCowork, 코워크, OAuth, 플랜, 무료, Pro
summary: 포스터 한 장을 만들려고 앉았다. 흰 화면만 보고 있으면 시간이 간다. Claude에 Canva를 연결하면 몇 분 만에 고칠 수 있는 초안이 나온다. 어떻게 말해야 잘 나오는지, 어디부터는 내가 해야 하는지 적었다.
cover: assets/posts/claude-canva-design-agent/cover.jpg
cover_alt: 클로드랑 친해지기 ⑬ — Canva 연동: AI 디자이너 에이전트
slug: claude-canva-design-agent
order: 39
---

포스터를 만들어야 한다. 화면은 하얗다. 글자를 크게 해 본다. 다시 작게 한다. 색도 바꿔 본다. 설계보다 이 일에 시간이 더 간다. 처음 한 장을 누가 먼저 그려 주면 안 될까.

앞에서 한 일은 아래 글에 있다.

- [①편](/posts/claude-desktop-5min-setup/): 클로드 데스크톱 앱 설치
- [②편](/posts/claude-workflow-handover-rules/): 폴더와 이름 정하기
- [③편](/posts/claude-inspection-flow-and-folders/): 정기점검 13단계와 폴더 만들기
- [④편](/posts/claude-cowork-folder-cleanup/): 코워크(Cowork)에 폴더 정리 맡기기. 코워크는 클로드가 내 컴퓨터의 폴더에서 일하는 기능이다
- [⑤편](/posts/claude-cowork-brief-summary/): 100쪽 공고서를 한 장으로 줄이기
- [⑥편](/posts/claude-cowork-rename-convert/): 사진·서류의 이름과 형식 바꾸기
- [⑦편](/posts/claude-cowork-receipts-to-excel/): 영수증 10장을 엑셀로 옮기기
- [⑧편](/posts/claude-cowork-research-to-deck/): 자료를 찾아 PPT·Word·PDF 3종 만들기
- [⑨편](/posts/claude-morning-brief-40days/): 평일 7:54 아침 알림을 40일 받아 보기
- [⑩편](/posts/claude-cowork-excel-merge-analysis/): 모양이 다른 엑셀 5개 합치기
- [⑪편](/posts/claude-connectors-mcp-intro/): 커넥터(Connectors)와 MCP가 무엇인지
- [⑫편](/posts/claude-gmail-email-assistant/): Gmail을 연결해 메일 맡기기

이번 **⑬편**은 **Canva(캔바)** 를 연결한다. Canva는 포스터나 발표자료를 만드는 프로그램이다. 커넥터는 Claude를 다른 프로그램과 이어 주는 선이다. 둘을 이으면 말로 시켜서 **몇 분 만에 초안을 받을 수 있다.**

> **확인 기준 안내.** 이 글은 Canva Developers 문서(Canva MCP), Canva 공식 안내 페이지(Canva AI Connector — Claude, 연결·요금 안내), Anthropic Claude Help Center와 Claude Docs, Claude 플러그인 목록(Canva)을 **2026년 12월 23일** 기준으로 확인해 정리했다. 실제 앱 화면의 메뉴 이름·위치는 버전에 따라 조금씩 다를 수 있다. 개인 이름·이메일 주소·사업명·지번은 쓰지 않았고, 예시는 모두 비식별(○○)이다. 화면 캡처 대신 설명용 도해와 노트북 발표자 슬라이드로 구성했다.

![슬라이드 1 — 클로드랑 친해지기 ⑬](assets/posts/claude-canva-design-agent/slide-01.jpg)

왼쪽은 선으로만 그린 건물이다. 푸른 물결을 지나 오른쪽에서 색이 있는 화면들로 바뀐다. 내 생각이 디자인 초안이 되는 모습이다. 맨 아래에 이 글의 한 줄이 있다.

## 1. 왜 디자인 감각이 없어도 괜찮은가

받은 뒤에는 두 가지를 먼저 본다. 고칠 수 있는 파일인가. 글과 숫자가 내 자료와 같은가. 본보기 디자인에 들어 있던 글을 진짜 내용으로 쓰지 않는다.

건축사 일에도 디자인이 자꾸 필요하다. 발표자료를 만든다. 그림으로 설명하는 자료도 만든다. 설계공모 자료도 만든다. 주민센터나 SNS에 올릴 포스터도 만든다. 어려운 것은 내용이 아니다. **어디에 놓고 글자를 얼마나 크게 할지**에서 시간이 간다.

날마다 디자이너나 직원에게 부탁하기는 어렵다. 흰 화면에서 혼자 시작하면 한 장에 반나절이 걸린다. Claude에 **Canva 커넥터**를 연결하면 **첫 그림**을 맡길 수 있다. 몇 분이면 흰 화면에서 벗어난다.

Canva가 주는 것은 **다 된 작품이 아니다. 더 고칠 수 있는 초안**이다. 사진 한 장으로 굳어서 오지 않는다. 열어서 글자와 색을 **고칠 수 있는 디자인**으로 온다. 받아서 내가 다듬는다. 이것을 알고 시작한다.

이 글은 이 순서로 간다.

1. **Canva 연결하기** (⑪·⑫편과 같은 방법)
2. **할 수 있는 일, 무료와 Pro의 차이**
3. **가장 중요한 말하기 방법: "알잘깔딱센"은 안 된다**
4. **해 볼 일 3가지**: 정사각형 포스터, 설계공모 8페이지 발표자료, 크기 바꾸기
5. **안 되는 것**: 초안은 AI가, 마무리는 내가

![슬라이드 2 — 왜 디자인 감각이 없어도 괜찮은가](assets/posts/claude-canva-design-agent/slide-02.jpg)

왼쪽 흰 종이에는 깜박이는 줄 하나뿐이다. 옆에 빨간 시계가 돌아간다. 오른쪽에는 제목과 그림 자리가 이미 잡혀 있다. 여기서부터 고치면 된다.

## 2. Canva 커넥터로 무엇을 할 수 있나 — 공식 문서 기준

Claude에는 연결할 수 있는 프로그램의 목록이 있다. **Canva**도 거기에 있다. 만든 곳은 **Canva**이고, 확인된 곳이라는 **Verified** 표시가 붙어 있다. **2025년 11월**에 올랐다. **Interactive(대화형)** 표시도 있다. 대화 안에서 디자인을 미리 보고 고칠 수 있다는 뜻이다. Claude 도움말에도 "디자인 생성·편집"으로 나온다.

Canva가 개발자에게 알리는 문서(Canva MCP, 2026년 12월 기준)를 보면 쓸 수 있는 기능이 **46개**다. MCP는 AI와 프로그램을 잇는 약속이다. 할 수 있는 일은 이렇다.

| 할 수 있는 일 | 내용 |
| --- | --- |
| **디자인 생성** | 한 줄 설명으로 새 디자인을 만든다(`generate-design`) — 이미지 한 장이 아니라 편집 가능한 Canva 디자인 |
| **디자인 편집** | 기존 디자인의 텍스트·페이지를 고친다 — 편집 트랜잭션(시작 → 수정 → 확정)으로, 확정 전에는 바뀌지 않는다 |
| **검색·읽기** | 내 디자인과 폴더, 페이지, 발표자 메모, 썸네일을 찾아 읽는다 |
| **내보내기** | PDF·PNG·JPG·PPTX·MP4 등 여러 형식으로 내보낸다(`export-design`) |
| **이미지** | 이미지 생성(`generate-image`), 배경 제거, 레이어 분리 |
| **정리·협업** | 폴더 생성, 이동, 댓글 달기·답글 |
| **가져오기** | PDF·PPTX 같은 파일을 링크로 불러와 Canva 디자인으로 만든다 |

**볼 수 있는 것**은 내가 볼 수 있는 만큼이다. "내가 볼 수 없는 디자인은 Claude도 못 본다." 고치는 것도 내가 고칠 수 있는 디자인만 된다.

![슬라이드 4 — Canva 커넥터로 할 수 있는 일](assets/posts/claude-canva-design-agent/slide-04.jpg)

네 칸이 할 수 있는 일이다. 오른쪽 아래 방패를 본다. 내가 볼 수 있는 디자인만 AI도 본다고 적혀 있다.

## 3. 무료(Free) vs Pro — 어디서 갈리나

가장 많이 받는 물음은 "돈 내야 하나요?"이다. 공식 문서를 보고 정리했다.

| 구분 | Canva Free | Canva Pro 이상(Pro·Business·Enterprise) |
| --- | --- | --- |
| **연결** | 가능 — Canva AI Connector는 Canva Free·Canva Education을 포함한 모든 Canva 계정에서 쓸 수 있다 | 동일 |
| **디자인 생성·편집·검색** | 가능 | 가능 |
| **내보내기** | 가능 — **표준 품질** | **무손실 PNG, 투명 배경, 프리미엄 요소**까지 |
| **새 크기로 리사이즈** | ✗ | ✓ (`resize-design`, Pro 이상) |
| **브랜드 키트·브랜드 템플릿** | ✗ | ✓ (`list-brand-kits`, `search-brand-templates` 등 Pro 이상) |
| **자동 채우기(autofill)** | ✗ | ✓ (Pro 이상) |
| **AI 사용량** | "제한된 AI 한도" | Pro "높은 한도", Business "더 높은 한도" |

조금 더 적어 둔다.

- **어디까지 무료인가**: 만들기, 고치기, 찾기, 내보내기, 댓글, 파일 올리기는 어느 요금제에서나 된다. 크기 바꾸기, 자동 채우기, 브랜드 키트, 브랜드 템플릿은 **Canva Pro 이상**이다. 브랜드 키트는 우리 회사의 색과 글꼴을 모아 둔 것이다.
- **Claude도 무료로 되나**: Anthropic 도움말은 "웹 커넥터는 모든 사용자"가 쓸 수 있다고 한다. **Claude Free에서도 Canva를 연결할 수 있다.** Canva Free와 함께 쓰면 만들고 고치고 보통 품질로 내보내는 것까지 해 볼 수 있다.
- **AI를 쓰는 양은 따로 주지 않는다.** Claude에서 시켜도 **내 Canva의 한 달 AI 사용량**에서 줄어든다. Free는 적고 Pro는 많다. 남은 양은 Canva 설정 → 결제(Billing) → AI usage에서 본다.
- **유료 재료**가 들어간 디자인은 사용권이 없으면 내보내지지 않을 수 있다. 이때 `license_required`라고 나온다.
- Canva 도움말끼리도 요금제 설명이 조금씩 다르다(예: 자동 채우기·Education 계정). 이 글은 **Canva 개발자 문서의 표**를 따랐다. 내 계정에서 한 번 확인한다. 요금제 페이지에는 무료에도 '브랜드 키트 1개(색상 최대 3개)'가 있다고 나온다. 하지만 Claude에서 그것을 불러 쓰는 기능(`list-brand-kits` 등)은 개발자 문서에 Pro 이상으로 적혀 있다.
- **값은 참고만 한다**: Canva 한국 요금제 페이지(2026-12-23 확인, 연간 결제 기준)에서 무료는 **₩0**, Pro는 월 **₩9,900**(연간 결제 시), Business는 월 **₩13,900**(1인당)이었다. Pro에는 "AI 도구(크기 조정, 자동 번역, 배경 제거 등)"가 들어 있다고 적혀 있다. 할인이나 결제 방법에 따라 달라진다.

**그러니 무료로 시작한다. 써 보고 마음에 들면 Pro로 올린다.** 포스터 한 장, 발표자료 한 벌은 Free로 충분하다. "크기를 자주 바꾼다", "색과 글꼴을 늘 같게 하고 싶다"는 생각이 들면 그때 Pro를 본다.

![슬라이드 5 — 무료(Free) vs Pro](assets/posts/claude-canva-design-agent/slide-05.jpg)

가운데가 무료, 오른쪽 파란 칸이 Pro다. 빨간 X는 하나뿐이다. 크기 바꾸기와 브랜드 키트다. 이것이 필요 없으면 무료로 된다.

## 4. 1단계 — Canva 커넥터 연결 4단계

⑪·⑫편에서 연결한 방법과 같다.

1. **① 채팅창 아래 `+` 버튼 누르기**: Claude 데스크톱에서 글 쓰는 칸 왼쪽 아래의 `+`를 누른다. `/`를 써도 메뉴가 열린다.
2. **② Connectors → Manage connectors**: 메뉴의 **Connectors**에 마우스를 올린다. **Manage connectors**를 고른다. Connectors 옆의 **`+`**를 누른다.
3. **③ 목록에서 Canva 고르기 → Connect**: **Canva**를 찾는다. 만든 곳이 Canva이고 Verified, Interactive 표시가 있는지 본다. **Connect**를 누른다.
4. **④ Canva에 로그인하고 허용하기**: Canva 화면에서 **Allow**를 누르면 끝이다. 비밀번호를 Claude에 주지 않고 Canva에서 허락하는 이 방법을 OAuth라고 한다. 설정 파일이나 API 키(프로그램끼리 쓰는 비밀 열쇠)는 필요 없다.

왼쪽 줄의 **Customize → Connectors**로 들어가도 된다. 연결한 뒤에는 대화마다 `+` → Connectors에서 **Canva만 켜고 끈다.** 새 대화에서 Canva가 안 보이면 여기서 켠다.

> **연결은 "출입증"이다.** Canva는 **사용자마다 OAuth로 따로 인증**하고, Claude는 내가 볼 수 있는 디자인만 본다. 연결을 끊으면(Disconnect) 그 접근도 끊긴다. Canva는 "Canva는 내 비공개 디자인으로 AI를 학습하지 않는다"고 안내하고 있고, Canva 팀·기업 관리자는 관리자 화면에서 AI 커넥터를 통째로 끌 수 있다.

**Claude가 허락을 물을 때가 있다.** 기능마다 처음에는 **Needs approval(승인 필요)** 로 되어 있다. 쓰기 전에 **Allow once / Always allow / Decline**을 묻는다. 한 번만 허락, 늘 허락, 거절이다. 기능마다 `Always allow`·`Needs approval`·`Blocked`를 미리 정할 수도 있다. 대화를 `Manual`로 두면 매번 묻는다. `Auto`로 두면 위험하다고 나오지 않는 한 묻지 않고 한다. 처음에는 **Manual로 두고 Allow once**를 누른다.

![슬라이드 3 — Canva 커넥터 연결 4단계](assets/posts/claude-canva-design-agent/slide-03.jpg)

동그라미 넷을 왼쪽부터 누르면 연결된다. 셋째의 자물쇠가 Canva에서 허락하는 곳이다. 넷째는 새 대화에서 Canva를 켜는 일이다.

## 5. 핵심 꿀팁 — "알잘깔딱센"은 안 된다

이번 글에서 가장 중요한 한 문장이다.

> **"알잘깔딱센"(알아서 잘, 딱, 깔끔하고 센스 있게)으로는 좋은 결과가 안 나온다.**

`"깔끔하게 해 줘"`는 사람에게는 편한 말이다. Claude에게는 "네가 알아서 맞혀 봐"와 같다. 색도, 글자 크기도, 빈자리도 할 때마다 다르다. 마음에 안 들어도 무엇을 바꿔 달라고 할지 모르겠다. 결국 처음부터 다시 한다.

그 대신 **보이는 대로** 말한다. `"흰색 배경에 파란색 포인트, 미니멀한 느낌으로"`처럼 말한다. 미니멀은 꼭 필요한 것만 두었다는 뜻이다.

| | Before — "알잘깔딱센" | After — 구체적 디자인 지시 |
| --- | --- | --- |
| **프롬프트** | "설계공모 안내 포스터 깔끔하게 만들어 줘" | "흰색 배경에 파란색 포인트, 미니멀한 느낌으로. 제목은 크게, 아래에 일정 세 줄, 맨 아래 로고 자리는 비워 둬." |
| **결과** | 색·크기·배치가 매번 달라진다 | 원하는 방향으로 나온다 |
| **수정** | 뭘 바꿀지 말하기 어렵다 | 링크를 열어 "배경색을 녹색으로", "제목을 더 크게" 한 번에 하나씩 |
| **다음 행동** | 다시 주문하거나 백지에서 다시 | 반복 수정으로 다듬는다 |

**꼭 넣을 말은 6가지**다.

| 요소 | 넣는 말 예시 |
| --- | --- |
| **배경** | "흰색 배경", "연한 회색 바탕" |
| **포인트 색** | "파란색 포인트", "짙은 녹색" |
| **분위기** | "미니멀한 느낌", "공공기관 안내문처럼 단정하게" |
| **글자** | "제목은 크게", "본문은 세 줄 이하" |
| **여백·배치** | "로고 자리는 비워 둬", "하단에 일정 표" |
| **형식·크기** | "정사각형 1080×1080", "8페이지 발표자료", "A4 안내문" |

그리고 **이름·숫자·날짜는 내가 직접 준다.** 비워 두면 AI가 지어낼 수 있다. 공고 번호, 일정, 문의처, 금액은 원문 그대로 적어 준다. 결과가 나오면 원문과 다시 맞춰 본다.

![슬라이드 6 — 핵심 꿀팁 "알잘깔딱센"은 안 된다](assets/posts/claude-canva-design-agent/slide-06.jpg)

왼쪽 빨간 칸은 '깔끔하게'라고만 말했다. 종이가 뒤죽박죽이다. 오른쪽 초록 칸은 색과 자리를 말했다. 제목과 글과 로고 자리가 나뉘었다.

![슬라이드 7 — 프롬프트에 꼭 넣는 요소 6가지](assets/posts/claude-canva-design-agent/slide-07.jpg)

1번부터 6번까지 한 마디씩 채우면 주문이 된다. 맨 아래 노란 줄도 읽는다. 이름과 숫자와 날짜는 내가 준다.

![Canva 프롬프트 가이드 — "알잘깔딱센"은 안 된다](assets/posts/claude-canva-design-agent/canva-prompt-guide.png)

앞의 두 그림을 한 장에 모았다. 맨 아래 남색 띠에는 고칠 때 쓰는 말이 있다. 한 번에 하나씩 말한다.

## 6. 실전 ① 정사각형 포스터·안내문

먼저 **정사각형 포스터·안내문**이다. ○○지역 설계용역(현상설계)을 알리는 포스터를 만든다고 하자. **주민센터와 SNS에 올릴 것**이다.

1. **내용부터 적는다.** 꼭 알릴 말 3줄, 일정, 문의처를 메모에 쓴다. 이름·상세 지번·개인 연락처는 빼고 ○○로 적는다.
2. **Claude에게 Canva로 만들어 달라고 한다.** "스퀘어 1080×1080 포스터로 만들어 줘. 흰색 배경에 짙은 녹색 포인트, 제목은 크게…"처럼 배경·색·글자·자리를 말한다.
3. **나온 Canva 링크를 열어 고친다.** **"배경색을 녹색으로 바꿔 줘"**, **"제목을 더 크게"**처럼 한 번에 하나씩 말한다. 같은 링크의 디자인이 바뀐다.
4. **같은 내용으로 두 장을 만든다.** 주민센터에 붙일 A4 안내문과 SNS에 올릴 정사각형 포스터다.

포스터는 예쁜 그림보다 **읽히는 안내문**이어야 한다. 제목이 먼저 보이고, 일정이 보이고, 문의처가 보여야 한다. 무엇을 가장 크게 할지는 내가 말해 준다.

![슬라이드 8 — 실전 ① 정사각형 포스터·안내문](assets/posts/claude-canva-design-agent/slide-08.jpg)

왼쪽에서 오른쪽으로 네 번 간다. 위아래의 굽은 화살표는 다시 돌아온다는 뜻이다. 한 번에 끝나지 않는다. 고치고 또 본다.

## 7. 실전 ② 대표 브리핑·설계공모 8페이지 발표자료

다음은 **설계공모 8페이지 발표자료(PPT)** 다. **과업지시서**를 줄여서 만든다. 과업지시서는 일을 맡긴 쪽이 무엇을 해 달라고 적은 문서다. 누가 맡겼는지, 어떤 곳인지, 동네에서 무엇을 바라는지, 설계자가 어디에 힘을 줄지를 **8페이지 초안**에 담는다.

| 페이지 | 담는 내용 |
| --- | --- |
| 1 | 표지 — 사업명(○○), 제안사 |
| 2 | 과업 개요 — 발주처·용역 범위·기간 |
| 3 | 대상지와 현황 — 위치(○○), 대지 조건 |
| 4 | 지역 요구 사항 — 과업지시서에서 뽑은 조항 |
| 5 | 설계 중점 포인트 1 — 핵심 컨셉 |
| 6 | 설계 중점 포인트 2 — 공간 계획 |
| 7 | 일정과 협력 — 추진 일정, 협력 분야 |
| 8 | 마무리 — 다음 단계, 요청 사항 |

시켜 보면 **2~5분 안에 8페이지 초안**이 나온다. 흰 화면에서 시작하는 것보다 훨씬 빠르다. Canva에서 이어서 고칠 수 있다. PPTX·PDF로 내보낼 수도 있다.

**숫자와 조항은 원문을 펴고 확인한다.** Claude가 줄이면서 조항 번호, 면적, 일정을 틀리게 옮길 수 있다. 한 줄씩 맞춰 보고 틀린 곳은 직접 고친다.

![슬라이드 9 — 실전 ② 설계공모 8페이지 발표자료](assets/posts/claude-canva-design-agent/slide-09.jpg)

작은 화면 여덟 개가 여덟 페이지다. 위의 넷은 어떤 일인지, 아래의 넷은 어떻게 할지를 말한다. 맨 아래에는 숫자를 원문과 맞춰 보라고 적혀 있다.

## 8. 실전 ③ 멀티 버전·플랫폼별 리사이즈

마지막은 **여러 크기로 만들기**다. 같은 내용을 **홈페이지용 / 인스타그램용 / 쇼츠·카드뉴스용**으로 나눈다. 모양은 같게 하고 크기만 다르게 **2~4가지**를 만든다. 각각의 **Canva 링크를 적어 둔다.**

크기는 이렇게 잡는다.

- **홈페이지용**: 가로로 긴 것 (예: 1200×630)
- **인스타그램용**: 정사각형 (1080×1080)
- **쇼츠·카드뉴스용**: 세로로 긴 것 (1080×1920)

이 일은 요금제에 따라 방법이 다르다.

| 구분 | 방법 |
| --- | --- |
| **Canva Pro 이상** | `resize-design` 도구로 **새 크기로 리사이즈** — 같은 디자인을 크기별로 변환 |
| **Canva Free** | 리사이즈는 안 된다. **크기별로 새로 생성 요청**(`generate-design`)하거나, Canva 에디터에서 크기를 바꿔 직접 조정 |

**브랜드 키트·브랜드 템플릿도 Pro 이상**이다. Free로 같은 색과 글꼴을 쓰려면 색 번호와 글꼴 이름을 말로 적어 준다.

![슬라이드 10 — 실전 ③ 멀티 버전·리사이즈](assets/posts/claude-canva-design-agent/slide-10.jpg)

같은 건물 그림이 세 화면에 들어갔다. 컴퓨터는 가로, 가운데는 정사각형, 휴대폰은 세로다. 저절로 크기를 바꾸는 것은 Pro 이상에서만 된다.

## 9. 솔직한 한계 — "초안은 AI가, 마무리는 내가"

Canva를 연결해도 다 되지는 않는다. 써 보니 세 가지는 맡기기 어렵다.

1. **복잡한 그림 설명**: 표와 숫자가 많고 화살표와 이름표가 얽히면 자리가 쉽게 흐트러진다.
2. **글자 다듬기**: 글자 사이, 줄을 바꾸는 곳, 제목과 작은 제목의 크기는 한두 픽셀만 달라도 느낌이 다르다. 픽셀은 화면의 작은 점 하나다.
3. **현장 사진·조감도 넣기**: 분위기에 맞는 사진을 골라 알맞은 곳에 놓는 일은 사람이 보고 정한다.

이런 것은 **Canva나 PPT에서 내가 직접 끝낸다.** 할 일을 이렇게 나눈다.

| AI(Claude + Canva)가 하는 일 | 사람이 하는 일 |
| --- | --- |
| 구조·초안 — 페이지 구성, 제목·본문 배치, 레이아웃 후보 | 현장 사진·조감도 삽입, 분위기 있는 사진 고르기 |
| 디자인 생성 — 한 줄 설명으로 편집 가능한 Canva 디자인 | 복잡한 인포그래픽, 섬세한 타이포그래피 미세 조정 |
| 반복 변형 — "배경색을 녹색으로", "제목을 더 크게", 멀티 버전 | 숫자·날짜·법령·과업 조항 최종 대조 |
| 내보내기 — PDF·PNG·PPTX 등 형식별 내보내기 | 최종 품질 판단, 공개 전 최종 확인 |

**"초안은 AI가, 마무리는 내가."** 이 글에서 하고 싶은 말은 이 한 줄이다.

![슬라이드 11 — 솔직한 한계와 역할 분담](assets/posts/claude-canva-design-agent/slide-11.jpg)

가운데 선에서 반으로 나뉜다. 왼쪽은 선으로 그린 건물이고 AI가 한다. 오른쪽은 진짜 같은 사진이고 사람이 한다.

![AI 초안 vs 사람 마무리 — 역할 분담과 3대 활용](assets/posts/claude-canva-design-agent/canva-role-split.png)

파란 칸이 AI, 주황 칸이 사람이다. 맨 아래 화살표를 따라가면 흰 화면에서 시작해 사람이 확인하고 공개하는 것으로 끝난다.

**허락하는 방법도 정해 둔다.** Claude는 기능을 쓰기 전에 Allow once / Always allow / Decline을 묻는다. 아예 못 쓰게 하려면 Blocked로 막는다. 자동 검사가 위험을 놓칠 수 있으니 **Manual**로 둔다. 남에게 보이기 전에는 사람이 마지막으로 본다.

## 10. 다음 편 예고 — ⑭편 Notion(노션) 연동

다음 **⑭편**은 **Notion(노션) 연결**이다. 회의록과 업무 기록을 저절로 모으는 이야기다. ⑬편이 그림의 초안이었다면 ⑭편은 기록이다.

![슬라이드 12 — 다음 편 예고 ⑭편 Notion 연동](assets/posts/claude-canva-design-agent/slide-12.jpg)

왼쪽 파란 화면이 이번 글의 디자인이다. 화살표가 오른쪽 흰 화면으로 간다. 다음 글에서 다룰 노션의 기록이다.

## 11. 체크리스트 & 주의사항

### Canva 커넥터 사용 전 체크리스트

- □ **어느 Canva 계정을 연결할지** 정했는가? (일에 쓰는 계정)
- □ **무료로 먼저** 만들고 고치고 내보내 보았는가? 크기 바꾸기나 브랜드 키트가 필요할 때 Pro를 본다
- □ **배경·포인트 색·분위기·글자·여백·형식**을 적었는가? ("알잘깔딱센"은 ✗)
- □ **이름·숫자·날짜**는 내가 원문 그대로 주었는가?
- □ **Manual + Allow once**로 두었는가? 못 쓰게 하려면 Blocked
- □ **AI 사용량**이 Canva의 한 달 사용량에서 줄어드는 것을 아는가?
- □ 공개하기 전에 **사람이 원문과 맞춰 보았는가?**
- □ 안 쓰면 **Disconnect**로 끊기로 했는가?

### 주의사항 · 확인 기준

- **언제 확인했나**: 2026-12-23에 Canva Developers 문서(Canva MCP), Canva 안내 페이지, Claude 도움말과 문서, Claude 플러그인 목록(Canva)을 보고 적었다. 메뉴의 이름과 자리는 앱에 따라 달라질 수 있다.
- **요금제**: Canva AI Connector는 Canva Free를 포함한 모든 Canva 계정에서 연결된다. 만들기·고치기·찾기·내보내기·댓글은 어느 요금제에서나 된다. **크기 바꾸기·자동 채우기·브랜드 키트·브랜드 템플릿은 Canva Pro 이상**이다. 내보낼 때 Free는 보통 품질이다. Pro 이상은 무손실 PNG(흐려지지 않는 그림)·투명 배경·유료 재료까지 된다. 유료 재료가 든 디자인은 사용권이 없으면 내보내지지 않을 수 있다.
- **AI 사용량**: 디자인과 그림을 만들면 Canva의 한 달 AI 사용량에서 줄어든다. 따로 주는 것이 아니다. Free는 적다.
- **Claude의 요금제**: 도움말에는 웹 커넥터를 누구나 쓸 수 있다고 되어 있다. Team·Enterprise는 회사의 관리자가 먼저 켜 두어야 할 수 있다. 로그인은 각자 한다.
- **설명이 다른 곳**: Canva 도움말끼리 요금제 설명이 조금 다르다(예: 자동 채우기·Education 계정). 이 글은 개발자 문서의 표를 따랐다. 내 계정에서 한 번 확인한다.
- **개인정보**: 이름·이메일 주소·사업명·상세 지번은 넣지 않았다. 예시는 모두 ○○로 가린 것이다.

## 12. 마무리

흰 화면 앞에서 보내던 시간이 줄었다. 처음 한 장은 AI가 그린다. 그다음은 내가 고친다.

- **한 줄로 말하면**: **"초안은 AI가, 마무리는 내가."**
- **연결**: `+` → Connectors → Manage connectors → Canva → 로그인하고 Allow. 새 대화에서는 `+` → Connectors에서 켠다.
- **요금제**: 무료로 시작한다. **크기 바꾸기·브랜드 키트·브랜드 템플릿·자동 채우기는 Pro 이상**이다. AI 사용량은 Canva의 한 달 사용량에서 줄어든다.
- **말하기**: **"알잘깔딱센"은 안 된다.** "흰색 배경에 파란색 포인트, 미니멀한 느낌으로"처럼 보이는 대로 말한다. 링크를 열어 한 번에 하나씩 고친다.
- **해 볼 일 3가지**: ① 주민센터·SNS용 정사각형 포스터 ② 과업지시서를 줄인 설계공모 8페이지 발표자료(2~5분) ③ 홈페이지·인스타·쇼츠용 크기별 만들기
- **내가 할 일**: 복잡한 그림 설명, 글자 다듬기, 현장 사진·조감도 넣기
- **다음 글**: ⑭편 Notion(노션) 연결, 회의록과 업무 기록 모으기

## 13. 참고 출처

- Canva Developers — About Canva MCP: <https://www.canva.dev/docs/apps/mcp/>
- Canva Developers — Access and permissions (플랜별 기능): <https://www.canva.dev/docs/apps/mcp/access/>
- Canva Developers — MCP tools and rate limits (도구 46개·플랜·속도 제한): <https://www.canva.dev/docs/apps/mcp/tools/>
- Canva — Canva + Claude: Create editable, on-brand designs: <https://www.canva.com/ai-connector/claude/>
- Canva — Design smarter than ever with Canva's AI Connector: <https://www.canva.com/ai-connector/>
- Canva — How to connect Canva to an AI Agent in 7 Minutes (AI 사용량 안내): <https://www.canva.com/resources/connect-canva-to-ai-agent/>
- Canva — 요금제 (한국, 2026-12-23 확인): <https://www.canva.com/ko_kr/pricing/>
- Canva Newsroom — Create on-brand Canva designs directly inside Claude: <https://www.canva.com/newsroom/news/claude-ai-connector/>
- Canva Help Center — Connect Canva to Claude: <https://www.canva.com/help/connect-claude-to-canva/>
- Canva Help Center — Connect Canva to an AI assistant: <https://www.canva.com/help/mcp-agent-setup/>
- Canva Help Center — Actions you can take in AI assistants connected to Canva MCP: <https://www.canva.com/help/mcp-canva-usage/>
- Claude Marketplace — Canva plugin (Canva, Verified): <https://claude.com/marketplace/plugins/canva-connector>
- Claude Help Center — Use interactive connectors in Claude: <https://support.claude.com/en/articles/13454812-use-interactive-connectors-in-claude>
- Claude Help Center — Use connectors to extend Claude's capabilities: <https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities>
- Claude Docs — Use interactive connectors: <https://claude.com/docs/connectors/interactive>

> 이 글의 슬라이드 12장은 제미나이 노트북(Gemini Notebook) 발표자 슬라이드로 만들었다. 도해 2장(Canva 프롬프트 가이드, AI·사람 역할 분담)은 공식 문서와 실무 사례를 바탕으로 직접 그린 설명용 모식도다.
