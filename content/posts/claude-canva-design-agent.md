---
title: [클로드랑 친해지기 ⑬] Canva 연동: AI 디자이너 에이전트 — 포스터·발표자료·멀티 버전 제작과 한계
date: 2026-12-23
category: AI·자동화
sub_category: 클로드랑 친해지기
tags: 클로드, Claude, Canva, 캔바, Canva커넥터, CanvaMCP, AI디자이너, 포스터, 발표자료, 설계공모, 리사이즈, 프롬프트, 디자인초안, 업무자동화, ClaudeCowork, 코워크, OAuth, 플랜, 무료, Pro
summary: ⑪편에서 커넥터의 개념을, ⑫편에서 Gmail 이메일 비서를 다뤘다면 ⑬편은 Canva(캔바) 커넥터로 디자인 초안을 만드는 AI 디자이너 에이전트 편입니다. 발표자료·인포그래픽·현상설계(설계공모) 설명 자료·주민센터·SNS 포스터처럼 건축 실무에서 반복되는 디자인을 몇 분 만에 초안으로 뽑습니다. Canva 커넥터 연결 4단계, 공식 문서로 확인한 기능과 무료(Free) vs Pro 플랜 차이, "'알잘깔딱센'은 안 된다"는 핵심 꿀팁과 Before/After 프롬프트, 실전 활용 3가지(정사각형 포스터·설계공모 8페이지 발표자료·플랫폼별 멀티 버전), 그리고 복잡한 인포그래픽·섬세한 타이포그래피·현장 사진·조감도 삽입에서의 한계까지 정리했습니다.
cover: assets/posts/claude-canva-design-agent/cover.jpg
cover_alt: 클로드랑 친해지기 ⑬ — Canva 연동: AI 디자이너 에이전트
slug: claude-canva-design-agent
order: 39
---

안녕하세요, 미지안 건축사사무소입니다.

[①편](/posts/claude-desktop-5min-setup/)에서 클로드 데스크톱 앱을 세팅했고, [②편](/posts/claude-workflow-handover-rules/)에서 폴더·이름 규칙을 정했고, [③편](/posts/claude-inspection-flow-and-folders/)에서 정기점검 13단계와 표준 폴더 트리를 만들었고, [④편](/posts/claude-cowork-folder-cleanup/)에서 코워크(Cowork)에 폴더를 통째로 맡겨 정리를 실습했고, [⑤편](/posts/claude-cowork-brief-summary/)에서 100쪽 공고서를 원페이퍼로 요약했고, [⑥편](/posts/claude-cowork-rename-convert/)에서 현장 사진·서류의 이름과 형식을 한 번에 바꿨고, [⑦편](/posts/claude-cowork-receipts-to-excel/)에서 영수증 10장을 폴더째 맡겨 엑셀까지 정리했고, [⑧편](/posts/claude-cowork-research-to-deck/)에서 리서치 한 번으로 PPT·Word·PDF 3종 보고서를 만들었고, [⑨편](/posts/claude-morning-brief-40days/)에서 평일 7:54 모닝 브리프를 40일 돌렸고, [⑩편](/posts/claude-cowork-excel-merge-analysis/)에서 양식이 다른 엑셀 5개를 병합해 면적을 분석하고 PPT 보고서까지 만들었고, [⑪편](/posts/claude-connectors-mcp-intro/)에서 커넥터(Connectors)의 개념과 MCP·연결 방법을 정리했고, [⑫편](/posts/claude-gmail-email-assistant/)에서 Gmail 커넥터를 이메일 비서 에이전트로 부려 봤습니다.

이번 **⑬편**은 ⑪편에서 개념으로 다뤘던 커넥터를 **Canva(캔바)** 에 붙여, 디자인 감각이 없어도 **초안 디자인을 몇 분 만에 뽑는 AI 디자이너 에이전트**로 부려 보는 실전 편입니다.

> **확인 기준 안내.** 이 글은 Canva Developers 문서(Canva MCP), Canva 공식 안내 페이지(Canva AI Connector — Claude, 연결·요금 안내), Anthropic Claude Help Center와 Claude Docs, Claude 플러그인 목록(Canva)을 **2026년 12월 23일** 기준으로 확인해 정리했습니다. 실제 앱 화면의 메뉴 이름·위치는 버전에 따라 조금씩 다를 수 있습니다. 개인 이름·이메일 주소·사업명·지번은 쓰지 않았고, 예시는 모두 비식별(○○)입니다. 화면 캡처 대신 설명용 도해와 노트북 발표자 슬라이드로 구성했습니다.

![슬라이드 1 — 클로드랑 친해지기 ⑬](assets/posts/claude-canva-design-agent/slide-01.jpg)

## 1. 왜 디자인 감각이 없어도 괜찮은가

건축 실무에서는 디자인이 계속 필요합니다. 발표자료, 인포그래픽, 현상설계(설계공모) 설명 자료, 주민센터·SNS에 올릴 포스터까지 — 설계 공부보다 **배치와 글자 크기** 때문에 시간이 날아가는 일이 반복됩니다.

매번 디자이너나 직원에게 부탁하기도 어렵고, 백지에서 직접 만들면 한 장에 반나절이 걸립니다. 여기서 Claude에 **Canva 커넥터**를 연결하면 **"초안 디자인" 역할**까지 맡길 수 있습니다. 몇 분 만에 백지에서 탈출할 수 있습니다.

한 가지는 분명히 해 둡니다. Canva가 돌려주는 것은 **전문 디자이너의 최종본이 아니라, 계속 가공할 수 있는 초안**입니다. Canva의 디자인은 이미지 한 장이 아니라 **열어서 고칠 수 있는 편집 가능한 디자인**으로 돌아옵니다. 초안을 받아 내가 고치고 다듬는 전제, 이것이 이번 편의 출발점입니다.

그래서 ⑬편의 순서는 이렇습니다.

1. **Canva 커넥터 연결** (⑪·⑫편과 같은 흐름)
2. **공식 문서 기준 기능과 무료 vs Pro 차이**
3. **핵심 꿀팁 — "알잘깔딱센"은 안 된다**
4. **실전 활용 3가지** — 정사각형 포스터, 설계공모 8페이지 발표자료, 멀티 버전 리사이즈
5. **솔직한 한계** — 초안은 AI가, 마무리는 내가

![슬라이드 2 — 왜 디자인 감각이 없어도 괜찮은가](assets/posts/claude-canva-design-agent/slide-02.jpg)

## 2. Canva 커넥터로 무엇을 할 수 있나 — 공식 문서 기준

Anthropic 커넥터 디렉터리의 **Canva** 플러그인은 제작사 **Canva**, **Verified**, **2025년 11월 등재**이고, 대화 안에서 디자인을 미리 보고 편집하는 **Interactive(대화형)** 배지가 붙어 있습니다. Claude Help Center의 대화형 커넥터 목록에도 Canva가 "디자인 생성·편집"으로 올라 있습니다.

Canva 개발자 문서(Canva MCP, 2026년 12월 기준)를 보면 Canva MCP 도구는 **46개**이고, 할 수 있는 일은 이렇습니다.

| 할 수 있는 일 | 내용 |
| --- | --- |
| **디자인 생성** | 한 줄 설명으로 새 디자인을 만든다(`generate-design`) — 이미지 한 장이 아니라 편집 가능한 Canva 디자인 |
| **디자인 편집** | 기존 디자인의 텍스트·페이지를 고친다 — 편집 트랜잭션(시작 → 수정 → 확정)으로, 확정 전에는 바뀌지 않는다 |
| **검색·읽기** | 내 디자인과 폴더, 페이지, 발표자 메모, 썸네일을 찾아 읽는다 |
| **내보내기** | PDF·PNG·JPG·PPTX·MP4 등 여러 형식으로 내보낸다(`export-design`) |
| **이미지** | 이미지 생성(`generate-image`), 배경 제거, 레이어 분리 |
| **정리·협업** | 폴더 생성, 이동, 댓글 달기·답글 |
| **가져오기** | PDF·PPTX 같은 파일을 링크로 불러와 Canva 디자인으로 만든다 |

**권한**은 내가 가진 그대로입니다. "내가 볼 수 없는 디자인은 Claude도 못 본다" — 연결한 Canva 계정의 권한을 그대로 물려받고, 편집도 내가 편집 권한을 가진 디자인에만 됩니다.

![슬라이드 3 — Canva 커넥터 연결 4단계](assets/posts/claude-canva-design-agent/slide-03.jpg)

## 3. 무료(Free) vs Pro — 어디서 갈리나

가장 많이 받는 질문이 "돈 내야 하나요?"입니다. 공식 문서 기준으로 정리하면 이렇습니다.

| 구분 | Canva Free | Canva Pro 이상(Pro·Business·Enterprise) |
| --- | --- | --- |
| **연결** | 가능 — Canva AI Connector는 Canva Free·Canva Education을 포함한 모든 Canva 계정에서 쓸 수 있다 | 동일 |
| **디자인 생성·편집·검색** | 가능 | 가능 |
| **내보내기** | 가능 — **표준 품질** | **무손실 PNG, 투명 배경, 프리미엄 요소**까지 |
| **새 크기로 리사이즈** | ✗ | ✓ (`resize-design`, Pro 이상) |
| **브랜드 키트·브랜드 템플릿** | ✗ | ✓ (`list-brand-kits`, `search-brand-templates` 등 Pro 이상) |
| **자동 채우기(autofill)** | ✗ | ✓ (Pro 이상) |
| **AI 사용량** | "제한된 AI 한도" | Pro "높은 한도", Business "더 높은 한도" |

정확히 덧붙이면 이렇습니다.

- **Canva 개발자 문서의 플랜 기준**: 모든 플랜 = 디자인 생성, 편집, 검색, 내보내기, 댓글, 에셋 업로드, 대부분의 핵심 기능 / **Canva Pro 이상** = 새 크기로 리사이즈, 자동 채우기, 브랜드 키트, 브랜드 템플릿.
- **Claude 쪽 플랜**: Anthropic 도움말은 "웹 커넥터는 모든 사용자"에게 제공된다고 안내합니다. 즉 **Claude Free에서도 Canva 커넥터를 연결할 수 있고**, Canva Free와 조합해 생성·편집·내보내기(표준 품질)까지 해 볼 수 있습니다.
- **AI 사용량은 별도 예산이 아닙니다.** Canva 공식 안내에 따르면 커넥터에서 디자인·이미지를 생성하면 **Canva 계정의 월간 AI 사용량**에서 차감됩니다. Canva 안에서 쓰는 것과 같은 한도이고, Free는 제한된 한도, Pro는 더 높은 한도입니다. 남은 양은 Canva 설정 → 결제(Billing) → AI usage에서 확인합니다.
- **프리미엄 요소**가 들어간 디자인은 어느 플랜이든 라이선스가 없으면 내보내기가 `license_required`로 실패할 수 있습니다.
- Canva의 일부 도움말 페이지는 플랜 표기가 조금씩 다르게 적혀 있습니다(예: 자동 채우기·Education 계정). 이 글은 **Canva 개발자 문서의 플랜 표**를 기준으로 삼았고, 세부 조건은 내 계정에서 한 번 확인하는 것이 안전합니다. 참고로 Canva 요금제 페이지에는 무료 플랜에도 '브랜드 키트 1개(색상 최대 3개)'가 표시되지만, 커넥터에서 브랜드 키트를 불러 쓰는 도구(`list-brand-kits` 등)는 개발자 문서 기준 Pro 이상입니다.
- **가격은 참고만**: Canva 공식 요금제 페이지(한국, 2026-12-23 확인, 연간 결제 기준)에서 무료는 **₩0**, Pro는 월 **₩9,900**(연간 결제 시), Business는 월 **₩13,900**(1인당)으로 안내되고 있습니다. 요금제 페이지의 Pro 주요 기능에도 "AI 도구(크기 조정, 자동 번역, 배경 제거 등)"가 들어 있습니다. 프로모션·결제 주기에 따라 달라질 수 있습니다.

**그래서 운영 순서는 이렇습니다 — 무료 계정으로 시작하고, 마음에 들면 유료(Pro)로 올린다.** 포스터 한 장, 발표자료 한 벌 뽑아 보는 데는 Free로 충분합니다. "리사이즈를 자주 쓴다", "브랜드 키트로 색·폰트를 고정하고 싶다"가 되면 그때 Pro를 검토합니다.

![슬라이드 4 — Canva 커넥터로 할 수 있는 일](assets/posts/claude-canva-design-agent/slide-04.jpg)

## 4. 1단계 — Canva 커넥터 연결 4단계

⑪·⑫편의 연결 흐름과 같습니다.

1. **① 채팅창 아래 `+` 버튼 클릭** — Claude 데스크톱 채팅 입력창 왼쪽 아래의 `+`를 누릅니다(또는 `/`를 입력해 메뉴를 엽니다).
2. **② Connectors → Manage connectors** — 메뉴에서 **Connectors**에 마우스를 올리고 **Manage connectors**를 선택한 뒤, Connectors 옆의 **`+`**를 누릅니다.
3. **③ 디렉터리에서 Canva 선택 → Connect** — 검색이나 카테고리에서 **Canva**(제작사 Canva, Verified, Interactive)를 찾아 **Connect**를 누릅니다.
4. **④ Canva 계정 로그인 → OAuth 권한 허용** — Canva 로그인 화면에서 **Allow**를 누르면 끝입니다. 설정 파일도, API 키 입력도 없습니다.

다른 길은 사이드바의 **Customize → Connectors**입니다. 연결한 뒤에는 대화마다 `+` → Connectors에서 **Canva만 켜고 끌 수 있습니다.** 새 대화에서 Canva가 안 보이면 대화를 새로 열어 `+` → Connectors에서 켜면 됩니다.

> **연결은 "출입증"입니다.** Canva는 **사용자마다 OAuth로 따로 인증**하고, Claude는 내가 볼 수 있는 디자인만 봅니다. 연결을 끊으면(Disconnect) 그 접근도 끊깁니다. Canva는 "Canva는 내 비공개 디자인으로 AI를 학습하지 않는다"고 안내하고 있고, Canva 팀·기업 관리자는 관리자 화면에서 AI 커넥터를 통째로 끌 수 있습니다.

**도구 승인에 대해 한 가지.** 대화형 커넥터 문서에 따르면 각 도구는 처음에 **Needs approval(승인 필요)** 상태이고, Claude가 도구를 쓰기 전에 **Allow once / Always allow / Decline**을 묻습니다. 도구 권한에서 `Always allow`·`Needs approval`·`Blocked`를 고를 수 있고, 대화의 권한 모드가 `Manual`이면 매번 묻고 `Auto`면 자동 점검이 위험을 표시하지 않는 한 묻지 않고 실행됩니다. 처음에는 **Manual로 두고 Allow once**로 쓰는 것을 권합니다.

![슬라이드 5 — 무료(Free) vs Pro](assets/posts/claude-canva-design-agent/slide-05.jpg)

## 5. 핵심 꿀팁 — "알잘깔딱센"은 안 된다

이번 편에서 가장 강조하고 싶은 한 문장입니다.

> **"알잘깔딱센"(알아서 잘, 딱, 깔끔하고 센스 있게)으로는 좋은 결과가 안 나옵니다.**

`"깔끔하게 해 줘"`는 저희에게도 편한 말이지만, Claude에게는 "네가 알아서 추측해 봐"와 같습니다. 색도, 글자 크기도, 여백도 매번 달라지고 — 마음에 안 들어도 뭘 어떻게 바꿔 달라고 해야 할지 말하기가 어렵습니다. 결국 다시 주문하거나 백지로 돌아가게 됩니다.

대신 **구체적으로** 지시합니다. 예를 들어 `"흰색 배경에 파란색 포인트, 미니멀한 느낌으로"`처럼요.

| | Before — "알잘깔딱센" | After — 구체적 디자인 지시 |
| --- | --- | --- |
| **프롬프트** | "설계공모 안내 포스터 깔끔하게 만들어 줘" | "흰색 배경에 파란색 포인트, 미니멀한 느낌으로. 제목은 크게, 아래에 일정 세 줄, 맨 아래 로고 자리는 비워 둬." |
| **결과** | 색·크기·배치가 매번 달라진다 | 원하는 방향으로 나온다 |
| **수정** | 뭘 바꿀지 말하기 어렵다 | 링크를 열어 "배경색을 녹색으로", "제목을 더 크게" 한 번에 하나씩 |
| **다음 행동** | 다시 주문하거나 백지에서 다시 | 반복 수정으로 다듬는다 |

**프롬프트에 꼭 넣는 요소 6가지**를 기억하면 쉽습니다.

| 요소 | 넣는 말 예시 |
| --- | --- |
| **배경** | "흰색 배경", "연한 회색 바탕" |
| **포인트 색** | "파란색 포인트", "짙은 녹색" |
| **분위기** | "미니멀한 느낌", "공공기관 안내문처럼 단정하게" |
| **글자** | "제목은 크게", "본문은 세 줄 이하" |
| **여백·배치** | "로고 자리는 비워 둬", "하단에 일정 표" |
| **형식·크기** | "정사각형 1080×1080", "8페이지 발표자료", "A4 안내문" |

그리고 **이름·숫자·날짜는 AI가 지어내지 않게 내가 직접 줍니다.** 공고 번호, 일정, 문의처, 금액 같은 값은 프롬프트에 원문 그대로 적어 주고, 결과가 나오면 원문과 다시 대조합니다.

![슬라이드 6 — 핵심 꿀팁 "알잘깔딱센"은 안 된다](assets/posts/claude-canva-design-agent/slide-06.jpg)

![슬라이드 7 — 프롬프트에 꼭 넣는 요소 6가지](assets/posts/claude-canva-design-agent/slide-07.jpg)

![Canva 프롬프트 가이드 — "알잘깔딱센"은 안 된다](assets/posts/claude-canva-design-agent/canva-prompt-guide.png)

## 6. 실전 ① 정사각형 포스터·안내문

첫 번째 활용은 **정사각형 포스터·안내문**입니다. 예를 들어 ○○지역 설계용역(현상설계)의 핵심 메시지를 **주민센터·SNS용 정사각형 포스터**로 만들 때입니다.

1. **내용 먼저 정리** — 핵심 메시지 3줄, 일정, 문의처를 먼저 메모에 적습니다. (이름·상세 지번·개인 연락처는 빼고 ○○로 비식별)
2. **Claude에 Canva로 제작 요청** — "스퀘어 1080×1080 포스터로 만들어 줘. 흰색 배경에 짙은 녹색 포인트, 제목은 크게…"처럼 배경·색·글자·배치를 적어 요청합니다.
3. **생성된 Canva 링크를 열어 반복 수정** — 마음에 안 드는 부분은 링크를 열어 **"배경색을 녹색으로 바꿔 줘"**, **"제목을 더 크게"**처럼 한 번에 하나씩 말합니다. 고칠 때마다 같은 링크의 디자인이 바뀝니다.
4. **같은 내용으로 A4 안내문·정사각형 포스터를 각각** — 주민센터 게시용 A4 안내문과 SNS용 정사각형 포스터를 한 내용으로 따로 뽑아 둡니다.

포스터는 "예쁜 그림"이 아니라 **읽히는 안내문**이어야 합니다. 그래서 제목·일정·문의처의 위계가 가장 중요하고, 그 위계를 정해 주는 것이 "구체적 지시"입니다.

![슬라이드 8 — 실전 ① 정사각형 포스터·안내문](assets/posts/claude-canva-design-agent/slide-08.jpg)

## 7. 실전 ② 대표 브리핑·설계공모 8페이지 발표자료

두 번째 활용은 **대표 브리핑·설계공모 8페이지 발표자료(PPT)** 입니다. **과업지시서** 내용을 압축해, 발주처·프로젝트 컨텍스트·지역 요구 사항과 설계자의 중점 포인트를 담은 **8페이지 슬라이드 초안**을 만듭니다.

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

실제로 부려 보면 **2~5분 안에 8페이지 슬라이드 초안**이 나옵니다. 백지에서 시작하는 것보다 시간이 크게 줄어듭니다. 결과는 편집 가능한 Canva 디자인으로 열려, PPTX·PDF로 내보내거나 Canva 에디터에서 이어서 고칠 수 있습니다.

**숫자와 과업 조항은 원문 그대로 확인**해야 합니다. 과업지시서의 조항 번호, 면적, 일정 같은 값은 Claude가 요약 과정에서 틀리게 옮길 수 있으니, 원문과 한 줄씩 대조하고 틀린 부분은 직접 고칩니다.

![슬라이드 9 — 실전 ② 설계공모 8페이지 발표자료](assets/posts/claude-canva-design-agent/slide-09.jpg)

## 8. 실전 ③ 멀티 버전·플랫폼별 리사이즈

세 번째 활용은 **멀티 버전**입니다. 같은 내용을 **홈페이지용 / 인스타그램용 / 쇼츠·카드뉴스용**처럼 **통일된 디자인의 2~4가지 버전**으로 뽑아 두고, 각 버전의 **Canva 링크를 확보**해 둡니다.

예를 들면 이렇습니다.

- **홈페이지용** — 가로형 (예: 1200×630)
- **인스타그램용** — 정사각형 (1080×1080)
- **쇼츠·카드뉴스용** — 세로형 (1080×1920)

여기서 플랜에 따라 방법이 갈립니다.

| 구분 | 방법 |
| --- | --- |
| **Canva Pro 이상** | `resize-design` 도구로 **새 크기로 리사이즈** — 같은 디자인을 크기별로 변환 |
| **Canva Free** | 리사이즈는 안 됩니다. **크기별로 새로 생성 요청**(`generate-design`)하거나, Canva 에디터에서 크기를 바꿔 직접 조정 |

**브랜드 키트·브랜드 템플릿도 Pro 이상**입니다. Free로 같은 색·폰트를 유지하려면 프롬프트에 색 코드와 폰트 이름을 직접 적어 주는 것이 현실적입니다.

![슬라이드 10 — 실전 ③ 멀티 버전·리사이즈](assets/posts/claude-canva-design-agent/slide-10.jpg)

## 9. 솔직한 한계 — "초안은 AI가, 마무리는 내가"

Canva 커넥터도 만능은 아닙니다. 지금까지 써 보면, 다음 세 가지는 AI에게 맡기기 어렵습니다.

1. **복잡한 인포그래픽** — 도표·수치가 많고 화살표와 라벨이 얽힌 도해는 레이아웃이 무너지기 쉽습니다.
2. **섬세한 타이포그래피** — 글자 간격, 줄바꿈, 제목·부제의 위계는 한두 픽셀 차이에서 품질이 갈립니다.
3. **분위기 있는 현장 사진·조감도 삽입** — 현장 사진과 조감도를 "분위기가 살게" 넣는 일은 사람의 판단이 필요합니다.

이런 부분은 **Canva 에디터나 PPT로 내려받아 직접 마무리**합니다. 그래서 역할 분담 원칙은 이렇습니다.

| AI(Claude + Canva)가 하는 일 | 사람이 하는 일 |
| --- | --- |
| 구조·초안 — 페이지 구성, 제목·본문 배치, 레이아웃 후보 | 현장 사진·조감도 삽입, 분위기 있는 사진 고르기 |
| 디자인 생성 — 한 줄 설명으로 편집 가능한 Canva 디자인 | 복잡한 인포그래픽, 섬세한 타이포그래피 미세 조정 |
| 반복 변형 — "배경색을 녹색으로", "제목을 더 크게", 멀티 버전 | 숫자·날짜·법령·과업 조항 최종 대조 |
| 내보내기 — PDF·PNG·PPTX 등 형식별 내보내기 | 최종 품질 판단, 공개 전 최종 확인 |

**"초안은 AI가, 마무리는 내가."** 이 한 줄이 이번 편의 결론입니다.

![슬라이드 11 — 솔직한 한계와 역할 분담](assets/posts/claude-canva-design-agent/slide-11.jpg)

![AI 초안 vs 사람 마무리 — 역할 분담과 3대 활용](assets/posts/claude-canva-design-agent/canva-role-split.png)

**승인과 운영 원칙**도 함께 둡니다. Claude는 도구를 쓰기 전에 Allow once / Always allow / Decline을 묻습니다. 쓰기를 아예 꺼 두려면 도구 권한에서 Blocked로 막습니다. 공개 전 최종 확인은 사람이 하고, 자동 검사가 위험을 놓칠 수 있으니 **Manual 모드**를 유지합니다.

## 10. 다음 편 예고 — ⑭편 Notion(노션) 연동

다음 **⑭편**은 **Notion(노션) 연동**입니다. 회의록·업무 기록·프로젝트 DB 자동화 — ⑬편이 디자인 초안이었다면, ⑭편은 기록과 관리의 자동화입니다.

![슬라이드 12 — 다음 편 예고 ⑭편 Notion 연동](assets/posts/claude-canva-design-agent/slide-12.jpg)

## 11. 체크리스트 & 주의사항

### Canva 커넥터 사용 전 체크리스트

- □ **어느 Canva 계정을 연결할지** 정했는가? (업무용 계정 중심)
- □ **무료로 먼저** 생성·편집·내보내기를 해 보고, 리사이즈·브랜드 키트가 필요할 때 Pro를 검토했는가?
- □ 프롬프트에 **배경·포인트 색·분위기·글자·여백·형식**을 적었는가? ("알잘깔딱센"은 ✗)
- □ **이름·숫자·날짜**는 내가 원문 그대로 줬는가?
- □ **도구 승인**을 Manual + Allow once로 두었는가? 쓰기를 막으려면 Blocked
- □ **AI 사용량**이 Canva의 월간 한도와 같은 것을 확인했는가?
- □ 공개 전 **원문 대조·최종 확인**은 사람이 했는가?
- □ 안 쓰면 **Disconnect** 하기로 했는가?

### 주의사항 · 확인 기준

- **확인 시점**: 이 글의 커넥터 기능·플랜·메뉴 경로는 2026-12-23 기준 Canva Developers 문서(Canva MCP), Canva 공식 안내 페이지, Anthropic Claude Help Center·Claude Docs, Claude 플러그인 목록(Canva)에서 확인한 내용입니다. 메뉴 이름과 위치는 앱 버전에 따라 달라질 수 있습니다.
- **플랜 범위**: Canva AI Connector는 Canva Free를 포함한 모든 Canva 계정에서 연결됩니다. 디자인 생성·편집·검색·내보내기·댓글은 모든 플랜, **리사이즈·자동 채우기·브랜드 키트·브랜드 템플릿은 Canva Pro 이상**입니다. 내보내기는 Free 표준 품질, Pro 이상은 무손실 PNG·투명 배경·프리미엄 요소까지이며, 프리미엄 요소가 든 디자인은 라이선스가 없으면 실패할 수 있습니다.
- **AI 사용량**: 디자인·이미지 생성은 Canva 자체 월간 AI 사용량에서 차감됩니다. 별도 예산이 아닙니다. Free는 제한된 한도입니다.
- **Claude 쪽 플랜**: Anthropic 도움말 기준 웹 커넥터는 모든 사용자에게 제공됩니다. Team·Enterprise는 조직 소유자가 먼저 켜 두어야 할 수 있고, 각자 인증은 따로 합니다.
- **지원 범위 차이**: Canva의 일부 도움말 페이지는 플랜 표기가 다르게 적혀 있습니다(예: 자동 채우기·Education 계정). 이 글은 개발자 문서의 플랜 표를 기준으로 했으니, 내 계정에서 한 번 확인하세요.
- **개인정보**: 이 글에는 개인 이름·이메일 주소·사업명·상세 지번을 넣지 않았습니다. 예시는 모두 비식별 일반 사례입니다.

## 12. 마무리

- **⑬편의 한 줄**: **"초안은 AI가, 마무리는 내가."** Canva 커넥터로 몇 분 만에 백지에서 탈출합니다.
- **1단계** `+` → Connectors → Manage connectors → Canva → Canva 로그인·OAuth Allow. 새 대화에서 `+` → Connectors에서 Canva 켜기.
- **플랜**: 무료로 시작해 생성·편집·검색·내보내기까지. **리사이즈·브랜드 키트·브랜드 템플릿·자동 채우기는 Pro 이상.** AI 사용량은 Canva 월간 한도에서 차감.
- **핵심 꿀팁**: **"알잘깔딱센"은 안 된다.** "흰색 배경에 파란색 포인트, 미니멀한 느낌으로"처럼 구체적으로. 링크를 열어 한 번에 하나씩 반복 수정.
- **실전 3가지**: ① 주민센터·SNS용 정사각형 포스터 ② 과업지시서를 압축한 설계공모 8페이지 발표자료(2~5분) ③ 홈페이지·인스타·쇼츠용 멀티 버전.
- **한계**: 복잡한 인포그래픽, 섬세한 타이포그래피, 현장 사진·조감도 삽입은 Canva 에디터·PPT로 내려받아 사람이 마무리.
- **다음 편 예고** — ⑭편 Notion(노션) 연동, 회의록·업무 기록·프로젝트 DB 자동화.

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

> 이 글의 슬라이드 12장은 제미나이 노트북(Gemini Notebook) 발표자 슬라이드로 만들었습니다. 도해 2장(Canva 프롬프트 가이드, AI·사람 역할 분담)은 공식 문서와 실무 사례를 바탕으로 직접 그린 설명용 모식도입니다.
