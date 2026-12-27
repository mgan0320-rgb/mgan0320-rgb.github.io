---
title: [클로드랑 친해지기 ⑭] Notion 연동: 기록을 저장하는 에이전트 — 회의록·프로젝트 DB·리서치 자동 기록
date: 2026-12-23
category: AI·자동화
sub_category: 클로드랑 친해지기
tags: 클로드, Claude, Notion, 노션, Notion커넥터, NotionMCP, 노션MCP, MCP, 커넥터, 플러그인, 회의록, 프로젝트DB, 리서치, 체크리스트, 업무자동화, ClaudeCowork, 코워크, OAuth, Notetaker, AI에이전트
summary: ⑪편에서 커넥터의 개념을, ⑫편에서 Gmail 이메일 비서를, ⑬편에서 Canva 디자인 초안을 다뤘다면 ⑭편은 Notion(노션) 연동 편입니다. 회의가 끝나면 머릿속엔 있는데 정리할 시간이 없는 기록을, Claude가 지정한 노션 페이지에 구조화해 저장하고 프로젝트 DB의 상태·담당자·마감일을 말로 바꿉니다. 2026년 12월 기준으로 정리한 커넥터 vs 플러그인(2026-11-30 Plugins 페이지 통합), 노션 연결 4단계와 연결 범위 선택, MCP(Model Context Protocol) 정의, 유료 Notion Notetaker와 무료 우회 루트(갤럭시 녹음→텍스트 변환→Claude 정리→Notion 저장), 실전 활용 3가지(회의록 자동 정리·프로젝트 DB 업데이트·리서치 모드와 체크리스트 결합), 운영 팁 4가지와 권한·주의사항까지 공식 문서로 확인해 정리했습니다.
cover: assets/posts/claude-notion-knowledge-agent/cover.jpg
cover_alt: 클로드랑 친해지기 ⑭ — Notion 연동: 기록을 저장하는 에이전트
slug: claude-notion-knowledge-agent
order: 40
---

안녕하세요, 미지안 건축사사무소입니다.

[①편](/posts/claude-desktop-5min-setup/)에서 클로드 데스크톱 앱을 세팅했고, [②편](/posts/claude-workflow-handover-rules/)에서 폴더·이름 규칙을 정했고, [③편](/posts/claude-inspection-flow-and-folders/)에서 정기점검 13단계와 표준 폴더 트리를 만들었고, [④편](/posts/claude-cowork-folder-cleanup/)에서 코워크(Cowork)에 폴더를 통째로 맡겨 정리를 실습했고, [⑤편](/posts/claude-cowork-brief-summary/)에서 100쪽 공고서를 원페이퍼로 요약했고, [⑥편](/posts/claude-cowork-rename-convert/)에서 현장 사진·서류의 이름과 형식을 한 번에 바꿨고, [⑦편](/posts/claude-cowork-receipts-to-excel/)에서 영수증 10장을 폴더째 맡겨 엑셀까지 정리했고, [⑧편](/posts/claude-cowork-research-to-deck/)에서 리서치 한 번으로 PPT·Word·PDF 3종 보고서를 만들었고, [⑨편](/posts/claude-morning-brief-40days/)에서 평일 7:54 모닝 브리프를 40일 돌렸고, [⑩편](/posts/claude-cowork-excel-merge-analysis/)에서 양식이 다른 엑셀 5개를 병합해 면적을 분석하고 PPT 보고서까지 만들었고, [⑪편](/posts/claude-connectors-mcp-intro/)에서 커넥터(Connectors)의 개념과 MCP·연결 방법을 정리했고, [⑫편](/posts/claude-gmail-email-assistant/)에서 Gmail 커넥터를 이메일 비서 에이전트로 부려 봤고, [⑬편](/posts/claude-canva-design-agent/)에서 Canva 커넥터로 디자인 초안을 뽑았습니다.

이번 **⑭편**은 ⑪편에서 개념으로 다뤘던 커넥터를 **Notion(노션)** 에 붙여, **회의록·프로젝트 DB·리서치를 자동으로 기록하는 에이전트**로 부려 보는 실전 편입니다.

> **확인 기준 안내.** 이 글은 Anthropic Claude Help Center, Claude Docs, Claude 마켓플레이스(Notion 플러그인), Notion Help Center(Notion MCP·Notion Notetaker·요금제), Notion Developers 문서, Model Context Protocol 공식 문서를 **2026년 12월 23일** 기준으로 확인해 정리했습니다. 실제 앱 화면의 메뉴 이름·위치는 버전에 따라 조금씩 다를 수 있습니다. 개인 이름·이메일 주소·사업명·지번은 쓰지 않았고, 예시는 모두 비식별(○○)입니다. 화면 캡처 대신 설명용 도해와 노트북 발표자 슬라이드로 구성했습니다.

![슬라이드 1 — 클로드랑 친해지기 ⑭](assets/posts/claude-notion-knowledge-agent/slide-01.jpg)

## 1. 왜 노션 연동이 필요한가

회의가 끝나면 머릿속에는 내용이 가득한데, 정리할 시간이 없습니다. 다음 회의가 이어지면 지난 회의에서 한 이야기는 잊어버리기 일쑤입니다.

처음에는 "그냥 페이지·아래한글 같은 건데 왜 써야 하지?" 싶었습니다. 그런데 기록이 쌓이기 시작하니 달라졌습니다. **키워드로 연결되고, AI가 가져와 정리·분석해 주는 살아 있는 다이어리**가 됩니다. 노션은 페이지와 데이터베이스가 한곳에 있고, Claude가 그 노션을 읽고 쓸 수 있으면 회의 기록이 저절로 남습니다.

| 노션만 쓸 때 | 노션 + Claude |
| --- | --- |
| 회의가 끝나면 내가 직접 열어서 정리 | 메모·녹음 텍스트를 붙여 넣으면 구조화해 저장 |
| 지난 회의를 찾으려면 직접 검색 | "지난 ○○ 회의 할 일이 뭐였지?" 하고 물으면 된다 |
| 상태·마감일을 한 줄씩 손으로 고침 | 말로 시키면 DB 속성이 바뀐다 |
| 정리할 시간이 없어 기록이 끊김 | 정리하는 시간을 줄이고, 다시 꺼내 보는 시간을 늘린다 |

> **한 줄 요지 — "기록이 쌓이면 살아 있는 다이어리가 된다."**

![슬라이드 2 — 왜 노션 연동이 필요한가](assets/posts/claude-notion-knowledge-agent/slide-02.jpg)

## 2. 녹음 꿀팁 — 유료 Notion 노트테이커와 무료 우회 루트

회의 내용을 남기는 가장 좋은 재료는 **녹음**입니다. 노션에는 원래 'AI Meeting Notes'라 불리던 기능이 있고, 지금은 **Notion Notetaker(노트테이커)** 라는 이름으로 안내됩니다. 노션 AI가 회의를 전사하고 핵심 내용과 할 일을 정리해 줍니다.

다만 공식 문서 기준으로 **Notetaker는 Notion Business 또는 Enterprise 플랜에서 쓸 수 있습니다.** Free·Plus 플랜은 Notion AI 체험판(제한된 체험 한도)이라 정기적인 회의 기록용으로는 부족합니다.

| 구분 | 유료 — Notion 노트테이커 | 무료 우회 루트 |
| --- | --- | --- |
| 준비물 | Notion Business·Enterprise 플랜 | 스마트폰 갤럭시 기본 녹음 + Claude |
| 흐름 | `/meet` → 전사 → AI 요약 자동 생성 | 갤럭시 기본 녹음 → 텍스트 변환 → Claude에 넣어 정리 → Notion 저장 |
| 비용 | 플랜 요금에 포함(Business 연간 결제 기준 US$20/좌석/월) | 추가 비용 없음 |
| 한도 | 하루 10시간/사용자 · 요약은 1분 이상 녹음 필요 | 파일·회의 길이만큼 |
| 언어 | 한국어 화자 라벨 지원 | Claude가 한국어로 정리 |
| 녹음 입력 | 데스크톱 앱이 시스템 오디오+마이크를 함께 받음 | 갤럭시 기본 녹음 앱의 텍스트 변환 |

**무료 우회 루트는 이렇게 됩니다.**

1. **갤럭시 기본 녹음으로 회의를 녹음**합니다.
2. 녹음 앱의 **텍스트 변환(받아쓰기)** 으로 전사 텍스트를 뽑습니다.
3. 그 텍스트를 **Claude에 넣어** 회의록 형식으로 정리합니다.
4. 정리 결과를 **Notion의 지정한 페이지에 저장**합니다.

> **스마트폰 키보드의 마이크 입력(음성 입력)은 긴 회의를 받아쓰기에 한계가 있습니다.** 회의 전체를 길게 받아쓰는 용도라면 갤럭시 기본 녹음처럼 녹음 후 텍스트 변환하는 쪽이 낫습니다.

참고로 노트테이커는 데스크톱 앱 버전 4.7.0 이상(맥은 macOS 13 이상)에서 쓸 수 있고, 이미 녹음한 오디오 파일(AAC·M4A·MP3·WAV)을 올려 전사·요약하게 할 수도 있습니다. 회의록 요약은 **녹음이 1분 이상** 있어야 만들어집니다.

**플랜 참고(2026-12-23 notion.com/ko/pricing, 연간 결제 기준)**: 무료 US$0 · 플러스 US$10/좌석/월 · 비즈니스 US$20/좌석/월 · 엔터프라이즈는 별도 문의. 비즈니스 좌석에는 Notion AI 크레딧(Standard 1,500 + Select 500/월)이 포함되고, Notion 노트테이커도 비즈니스부터입니다. 프로모션·결제 주기에 따라 달라질 수 있으니 내 워크스페이스의 청구 화면에서 확인하세요.

![슬라이드 3 — 녹음 꿀팁, 유료와 무료 우회 루트](assets/posts/claude-notion-knowledge-agent/slide-03.jpg)

## 3. 커넥터(Connector) vs 플러그인(Plugin) — 2026년 12월 기준

"커넥트에서 이제 플러그인으로 바꿨나?" 하고 물어보셔서, 공식 문서를 확인해 정리했습니다.

**결론부터: 커넥터가 없어진 것이 아니라, 플러그인이라는 큰 우산 아래로 들어갔습니다.** Claude는 2026년 11월 30일부터 Team 플랜에 이 통합을 단계적으로 적용하기 시작했고(Enterprise는 그 뒤 몇 주에 걸쳐), **Free·Pro·Max·Ultra 플랜에는 이미 적용되어 있습니다.** 사이드바의 `Customize`가 `Plugins`로 바뀌고, 따로 있던 Skills·Connectors·Plugins 탭이 하나의 **Plugins 페이지**로 합쳐졌습니다. 이미 연결해 둔 커넥터·스킬·플러그인은 그대로 남습니다.

| 구분 | 무엇인가 | 비유 | 이번 편에서 |
| --- | --- | --- | --- |
| **MCP** | AI 앱을 외부 데이터·도구에 잇는 연결 규격 (Model Context Protocol) | AI 앱을 위한 USB-C 포트 | 노션은 `https://mcp.notion.com/mcp` 서버를 운영 |
| **커넥터(Connector)** | Claude를 외부 서비스의 MCP 서버에 잇는 **연결 하나** | 기기에 꽂는 케이블 한 가닥 | Notion 커넥터 |
| **스킬(Skill)** | Claude가 일하는 방법을 적어 둔 지시·절차 | 업무 매뉴얼 | "우리 사무소 회의록 양식" |
| **플러그인(Plugin)** | 스킬·MCP 커넥터·명령·서브에이전트를 한 묶음으로 담은 **설치 패키지** | 케이블+매뉴얼이 든 도구 상자 | Notion 플러그인(안에 노션 커넥터 포함) |

확인된 사실만 정리하면 이렇습니다.

- **커넥터**는 Claude가 외부 앱·서비스의 데이터를 읽고, 그 서비스 안에서 행동하게 해 줍니다. Claude는 연결한 서비스의 **사용자 권한을 그대로 물려받아** — 원본에서 볼 수 없는 파일·채널·레코드는 커넥터로도 못 봅니다.
- **플러그인**은 스킬·MCP 커넥터·명령·서브에이전트를 묶은 설치 패키지입니다. 공식 도움말 기준 **플러그인은 모든 플랜**에서 쓸 수 있고, **웹 커넥터도 모든 사용자**에게 제공됩니다.
- 플러그인을 빼도 그 안에 든 커넥터는 따로 연결 해제해야 합니다.
- Claude 마켓플레이스의 **Notion 플러그인**은 제작사 **Notion**, **Verified**, **2025년 11월 등재**, **로그인 필요**이고, 카테고리는 Databases · Files and documents · Notes and memory입니다.
- 플러그인 안에 **노션 커넥터(MCP)** 가 들어 있어, 플러그인을 추가한 뒤 커넥터에 로그인해 씁니다.

### Notion 커넥터로 무엇을 할 수 있나 — 공식 문서 기준

Notion Developers 문서의 도구 목록과 Claude 마켓플레이스의 Notion 플러그인 페이지에서 확인한 대표 도구입니다.

| 할 수 있는 일 | 대표 도구 | 내용 |
| --- | --- | --- |
| **검색** | `notion-search` | 워크스페이스의 페이지·데이터베이스를 찾는다 |
| **읽기** | `notion-fetch` | 페이지·데이터베이스 내용을 연다 |
| **페이지 생성** | `notion-create-pages` | 새 문서를 만들고 데이터베이스 템플릿을 적용한다 |
| **페이지 수정** | `notion-update-page` | 기존 페이지를 고치고 블록·속성을 바꾼다 |
| **DB 조회** | `notion-query-data-sources` | 데이터베이스 항목을 조회한다 |
| **댓글** | `notion-create-comment`, `notion-get-comments` | 댓글을 달고 읽는다 |
| **회의록 조회** | `notion-query-meeting-notes` | Notion 회의록을 찾아 읽는다 |
| **목록·보기** | `notion-list-recent-pages`, `notion-create-view` | 최근 페이지와 보기(뷰)를 다룬다 |

**플랜에 따른 차이도 있습니다.** Notion Developers 문서에 따르면 **Notion MCP는 모든 노션 플랜(무료 포함)에서 동작합니다.** 다만 MCP 토큰(브라우저 로그인 없는 연결), 연결된 앱 검색(`notion-connector-search`), SQL 무제한 조회, 회의록 조회(`notion-query-meeting-notes`), 더 높은 요청 한도(분당 600회) 등 일부 기능은 Business·Enterprise 이상입니다. 무료·플러스는 분당 180회이고, 일상적인 MCP 읽기·쓰기는 Notion AI 크레딧을 쓰지 않습니다.

![슬라이드 4 — 커넥터 vs 플러그인](assets/posts/claude-notion-knowledge-agent/slide-04.jpg)

![커넥터 vs 플러그인 개념 비교와 노션 연결 범위·3대 활용 흐름](assets/posts/claude-notion-knowledge-agent/notion-connectors-vs-plugins.png)

## 4. 노션 연결 4단계 — 그리고 연결 범위 선택

⑪·⑫·⑬편과 같은 흐름입니다.

1. **① 채팅창 아래 `+` → Connectors → Manage connectors** — Claude 데스크톱 앱 채팅 입력창 왼쪽 아래의 `+`를 누릅니다(또는 `/` 입력). 사이드바에서 `Plugins`(예전 `Customize`) → Connectors로 들어가도 됩니다.
2. **② Connectors 옆 `+` → 디렉터리에서 Notion 선택 → Connect** — 목록에서 **Notion**(제작사 Notion, Verified)을 찾아 Connect(또는 Add to Claude)를 누릅니다.
3. **③ Notion 워크스페이스 로그인 → 접근 허용할 페이지·DB 범위 선택** — Notion 로그인 화면에서 워크스페이스를 고르고, **워크스페이스 전체 또는 특정 페이지만** 공유하도록 범위를 정한 뒤 승인합니다. "내가 볼 수 있는 페이지"를 기준으로 고르는 것이 안전합니다.
4. **④ Claude에서 `+` → Connectors에서 Notion 켜기 → 요청** — 대화마다 `+` 아래에서 Notion 토글을 켜고 요청합니다. 새 대화에서 안 보이면 새 대화를 열어 다시 켭니다.

> **연결은 "출입증"입니다.** Notion MCP는 내가 가진 노션 권한을 그대로 따릅니다 — 내가 볼 수 없는 페이지는 Claude도 못 봅니다. Notion 도움말도 "MCP 도구는 내 노션 권한 전체로 동작하며, 내가 접근할 수 있는 것은 무엇이든 접근할 수 있다"고 안내합니다. 워크스페이스 게스트는 연결할 수 없고, Team·Enterprise는 관리자(Owner)가 조직에 커넥터를 먼저 추가해야 할 수 있습니다.

**도구 승인.** Claude는 도구를 쓰기 전에 **Allow once / Always allow / Decline**을 묻습니다. 커넥터의 Tool permissions에서 도구별로 `Always allow`·`Needs approval`·`Blocked`를 고를 수 있고, 대화의 권한 모드가 `Manual`이면 매번 묻습니다. 처음에는 **Manual + Allow once**로 쓰는 것을 권합니다.

**무료 플랜이라도 꼭 가입해서 직접 만져 보세요.** 샘플 템플릿으로 빈 워크스페이스를 만든 뒤, 작은 회의록 페이지 하나에 정리해 보는 것만으로 감각이 잡힙니다. 노션 쪽도 무료 플랜으로 충분합니다.

**참고 — 노션 MCP 서버 주소는 `https://mcp.notion.com/mcp` 입니다.** OAuth 로그인을 쓰는 호스팅 서버이고, 예전 SSE 주소(`https://mcp.notion.com/sse`)는 2027년 2월 23일 종료 예정입니다. Notion 설정 → `Notion MCP`에서도 연결을 관리할 수 있습니다.

![슬라이드 5 — 노션 연결 4단계와 연결 범위](assets/posts/claude-notion-knowledge-agent/slide-05.jpg)

## 5. MCP 짧고 정확하게 — "프롬프터"가 아니라 "프로토콜"

**MCP = Model Context Protocol(모델 컨텍스트 프로토콜)** 입니다. "프롬프터"도, 프롬프트를 잘 쓰는 요령도 아닙니다.

공식 문서는 MCP를 이렇게 설명합니다. **"AI 앱을 외부 시스템(데이터 소스, 도구, 워크플로)에 연결하는 공개 표준"** — 그리고 "AI 앱을 위한 USB-C 포트"에 비유합니다. USB-C가 기기와 주변기기를 표준 방식으로 잇듯, MCP는 AI 앱과 외부 시스템을 표준 방식으로 잇습니다.

| 오해 | 정확히는 |
| --- | --- |
| 프롬프터(prompter) | **Model Context Protocol** — 연결 규격 |
| 프롬프트를 잘 쓰는 기술 | AI 앱이 외부 데이터·도구에 **연결되는** 오픈 표준 |
| Claude 전용 | Claude·ChatGPT·Cursor·VS Code 등 여러 앱이 함께 지원 |
| 커넥터와 같은 말 | 커넥터는 서비스가 운영하는 **MCP 서버에 대한 연결 하나** |

노션의 경우 그 MCP 서버가 `https://mcp.notion.com/mcp`이고, Claude의 Notion 커넥터는 이 서버에 로그인해 연결하는 창구입니다. ⑪편에서 정리한 "커넥터 = 손과 발"이라는 비유가 여기서 그대로 이어집니다.

![슬라이드 6 — MCP 짧고 정확하게](assets/posts/claude-notion-knowledge-agent/slide-06.jpg)

## 6. 실전 ① 설계 미팅·회의록 자동 정리

첫 번째 활용은 **설계 미팅·회의록 자동 정리**입니다. 회의 메모·키워드, 또는 갤럭시 녹음의 텍스트 변환 결과를 Claude에 붙여 넣고, **참석자 · 논의 사항 · 검색 내용 · 주제 · 할 일 · 마감일**을 구조화해 **지정된 Notion 페이지**에 저장합니다.

```text
2027년 ○○ 설계 회의록 페이지에 아래 회의 내용을 정리해 넣어 줘.
- 참석자 / 논의 사항 / 검색 내용·주제 / 할 일·마감일 순서로 구조화
- 할 일은 마감일과 함께 체크리스트로 만들어 줘
- 개인 이름과 상세 지번은 ○○로 가려 줘

[여기에 회의 메모 또는 녹음 텍스트 붙여넣기]
```

이때 **페이지 이름을 정확히** 불러야 합니다. "회의록에 추가해 줘"가 아니라 "2027년 ○○ 설계 회의록 페이지에 추가해 줘"처럼요. 비식별은 사람이 한 번 더 봅니다 — 개인 이름·상세 지번·이메일 주소는 빼고 ○○로 둡니다.

![슬라이드 7 — 실전 ① 설계 미팅·회의록 자동 정리](assets/posts/claude-notion-knowledge-agent/slide-07.jpg)

## 7. 실전 ② 프로젝트 DB 자동 업데이트

두 번째 활용은 **프로젝트 DB 자동 업데이트**입니다. 노션을 직접 열지 않고 말로 시킵니다.

```text
○○ 프로젝트 상태를 진행 중 → 검토로 바꾸고,
메모에 "클라이언트 최종 검토 대기 중"을 추가해 줘.
```

새 항목도 말로 만듭니다.

```text
○○ 설계 프로젝트를 새로 만들어 줘.
담당자 ○○, 마감일 2027년 1월 15일, 상태 진행 중.
```

잘 되려면 **DB 속성 이름(상태·담당자·마감일)을 미리 확인하고 알려 주는 것**이 중요합니다. 속성 이름이 "상태"인지 "진행상태"인지에 따라 결과가 달라지니, 먼저 "내 노션 구조 파악해 줘"로 시작하는 편이 안전합니다. 바뀐 뒤에는 되돌아가기 어려운 값(마감일·금액)이 맞는지 한 번 확인합니다.

![슬라이드 8 — 실전 ② 프로젝트 DB 자동 업데이트](assets/posts/claude-notion-knowledge-agent/slide-08.jpg)

## 8. 실전 ③ 리서치 모드(⑧편 연계) + 체크리스트 결합

세 번째 활용은 **리서치 모드**입니다. [⑧편](/posts/claude-cowork-research-to-deck/)에서 리서치 한 번으로 PPT·Word·PDF 3종 보고서를 만들었는데, 그 흐름을 노션에 그대로 이어 붙입니다.

- 웹 리서치와 과업지시서 분석 결과를 **Notion에 바로 기록**하고,
- **제출 서류 · 제출일 · 오늘 할 일 · 내일 할 일**을 체크리스트로 생성합니다.

```text
○○ 공고 과업지시서 분석 결과를 노션 ○○ 페이지에 기록하고,
제출 서류·제출일·오늘 할 일·내일 할 일을 체크리스트로 만들어 줘.
근거가 된 문장은 함께 적어 줘.
```

**리서치와 기록이 한 번에 끝납니다.** ⑧편에서 만든 보고서의 근거와 할 일이 노션에 남으니, 다음 회의에서 다시 꺼내 보기만 하면 됩니다. ⑧편의 리서치 결과를 그대로 넘겨도 되고, 노션에 저장된 과업지시서를 노션 검색으로 가져와 물어봐도 됩니다.

![슬라이드 9 — 실전 ③ 리서치 모드와 체크리스트](assets/posts/claude-notion-knowledge-agent/slide-09.jpg)

![회의록·메모 → Claude 정리 → Notion 자동 기록 흐름과 프롬프트 3종](assets/posts/claude-notion-knowledge-agent/notion-meeting-to-db.png)

## 9. 실전 운영 팁 4가지 — 그리고 핵심 철학

| | 팁 | 설명 |
| --- | --- | --- |
| **①** | **정확한 페이지·DB 이름 지정** | `"회의록에 추가해 줘"` ✗ → `"2027년 ○○ 설계 회의록 페이지에 추가해 줘"` ⭕ |
| **②** | **DB 속성 미리 확인·알려 주기** | 상태·담당자·마감일 같은 속성 이름을 먼저 알려 주면 오류가 줄어든다 |
| **③** | **복잡하면 구조 파악부터** | "내 노션 구조 파악해 줘"부터 요청하고, 샘플 템플릿을 활용한다 |
| **④** | **핵심 철학 — "AI는 결국 연계다"** | 국어·영어도, 건축과 건축법도 다 연결되듯, 노션도 기록과 AI 연결이 만나면 완전히 달라진다 |

> **"AI는 결국 연계다. 국어·영어도, 건축과 건축법도 다 연결되듯, 노션도 기록과 AI 연결이 만나면 완전히 달라진다."**

이 말이 이번 편의 결론입니다. 노션은 그냥 저장소가 아니라 **연결의 허브**입니다. 회의록이 프로젝트 DB로, 리서치가 체크리스트로 이어질 때 기록은 쓸모 있는 자산이 됩니다.

![슬라이드 10 — 실전 운영 팁 4가지](assets/posts/claude-notion-knowledge-agent/slide-10.jpg)

## 10. 주의와 권한 — "연결은 출입증"

노션 연동이 편하다고 해서 권한까지 넓어지지는 않습니다.

| AI(Claude + Notion)가 하는 일 | 사람이 하는 일 |
| --- | --- |
| 회의 메모·녹음 텍스트를 구조화해 지정 페이지에 저장 | 페이지·DB 이름과 속성을 정확히 알려 주기 |
| 프로젝트 DB의 상태·메모·마감일 업데이트, 새 항목 생성 | 최종 검토·승인, 되돌리기 어려운 값 확인 |
| 리서치·과업지시서 분석을 노션에 기록하고 체크리스트 생성 | 원문 대조, 비식별 처리 확인 |
| 페이지 검색·읽기, 댓글 읽기·쓰기 | 공개 범위·민감 정보 판단 |

- **권한**: Claude는 내가 가진 노션 권한을 그대로 물려받습니다 — 볼 수 없는 페이지는 못 봅니다. 연결을 끊으면(Disconnect) 그 접근도 끊깁니다.
- **승인**: 쓰기 전에는 Allow once / Always allow / Decline을 묻습니다. 처음에는 Manual 모드에서 Allow once를 권합니다. 쓰기를 막고 싶으면 Blocked.
- **대조**: 요약 내용은 원문 메모와 대조합니다. 날짜·마감일·이름은 AI가 지어내지 않게 내가 직접 줍니다.
- **크레딧**: 노션 MCP·API의 일상적인 읽기·쓰기는 Notion AI 크레딧을 쓰지 않습니다.

![슬라이드 11 — 주의와 권한](assets/posts/claude-notion-knowledge-agent/slide-11.jpg)

## 11. 다음 편 예고 — ⑮편 Fireflies(파이어플라이즈) 연동

다음 **⑮편**은 **Fireflies(파이어플라이즈) 연동**입니다. 회의 녹음·전사·요약 자동화 — ⑭편이 기록과 저장이었다면, ⑮편은 회의 녹음에서 요약까지 자동으로 잇는 이야기입니다.

![슬라이드 12 — 다음 편 예고 ⑮편 Fireflies 연동](assets/posts/claude-notion-knowledge-agent/slide-12.jpg)

## 12. 체크리스트 & 주의사항

### Notion 연동 사용 전 체크리스트

- □ **어느 노션 워크스페이스를 연결할지** 정했는가?
- □ 공유 범위를 **워크스페이스 전체 또는 특정 페이지만** 중에서 골랐는가?
- □ 연결 후 대화에서 `+` → Connectors의 **Notion 토글**을 켰는가?
- □ **페이지·DB 이름**을 정확히 불렀는가? ("회의록" ✗ → "2027년 ○○ 설계 회의록 페이지" ⭕)
- □ **DB 속성 이름**(상태·담당자·마감일)을 미리 알려 줬는가?
- □ 복잡하면 **"내 노션 구조 파악해 줘"**부터 요청했는가?
- □ **도구 승인**을 Manual + Allow once로 두었는가? 쓰기를 막으려면 Blocked
- □ 개인 이름·상세 지번·이메일 주소는 빼고 **○○로 비식별**했는가?
- □ 요약·날짜·마감일은 **원문과 대조**했는가?
- □ 안 쓰면 **Disconnect** 하기로 했는가?

### 주의사항 · 확인 기준

- **확인 시점**: 이 글의 커넥터·플러그인 구조, 메뉴 경로, 플랜 범위는 2026-12-23 기준 Anthropic Claude Help Center·Claude Docs·Claude 마켓플레이스, Notion Help Center·Notion Developers 문서, Model Context Protocol 공식 문서에서 확인한 내용입니다. 메뉴 이름과 위치는 앱 버전에 따라 달라질 수 있습니다.
- **커넥터 vs 플러그인**: 2026년 11월 30일부터 Team 플랜에 Plugins 페이지 통합이 단계적으로 적용되기 시작했고(Enterprise는 순차), Free·Pro·Max·Ultra에는 이미 적용되어 있습니다. 사이드바의 Customize가 Plugins로 바뀌었고, 기존 커넥터·스킬·플러그인은 그대로 유지됩니다.
- **Notion 플랜**: Notion MCP는 모든 노션 플랜(무료 포함)에서 동작합니다. MCP 토큰·연결된 앱 검색·SQL 무제한 조회·회의록 조회·더 높은 요청 한도 등 일부 기능은 Business·Enterprise 이상입니다.
- **Notion Notetaker**: Notion Business 또는 Enterprise 플랜(및 Notion AI가 포함된 일부 모바일 구독)에서 쓸 수 있습니다. Free·Plus는 제한된 체험판입니다. 하루 10시간/사용자 한도, 요약은 1분 이상 녹음 필요, 한국어 화자 라벨 지원.
- **요금(한국, 2026-12-23 notion.com/ko/pricing 연간 결제 기준)**: 무료 US$0 · 플러스 US$10/좌석/월 · 비즈니스 US$20/좌석/월 · 엔터프라이즈 별도 문의. 비즈니스 좌석에는 Standard 1,500 + Select 500 크레딧/월이 포함됩니다.
- **개인정보**: 이 글에는 개인 이름·이메일 주소·사업명·상세 지번을 넣지 않았습니다. 예시는 모두 비식별 일반 사례입니다.

## 13. 마무리

- **⑭편의 한 줄**: **"기록이 쌓이면 살아 있는 다이어리가 된다."** 회의가 끝나면 정리할 시간이 없는 기록을 Claude가 노션에 남깁니다.
- **연결 4단계**: `+` → Connectors → Manage connectors → `+` → Notion → Connect → 노션 로그인·공개 범위 선택 → 대화에서 Notion 켜기.
- **커넥터 vs 플러그인**: 커넥터=연결 하나(MCP 서버), 플러그인=스킬·커넥터·명령·에이전트 묶음. 2026-11-30부터 Plugins 페이지로 통합. MCP=Model Context Protocol("프롬프터" 아님).
- **녹음 꿀팁**: 유료 Notion 노트테이커(Business 이상)가 부담되면 **갤럭시 기본 녹음 → 텍스트 변환 → Claude 정리 → Notion 저장**.
- **실전 3가지**: ① 설계 미팅·회의록 자동 정리 ② 프로젝트 DB 자동 업데이트 ③ 리서치 모드(⑧편)+체크리스트 결합.
- **운영 팁**: 정확한 페이지·DB 이름, 속성 미리 알려 주기, "내 노션 구조 파악해 줘"부터, 그리고 **"AI는 결국 연계다."**
- **다음 편 예고** — ⑮편 Fireflies(파이어플라이즈) 연동, 회의 녹음·전사·요약 자동화.

## 14. 참고 출처

- Claude Help Center — Use plugins in Claude: <https://support.claude.com/en/articles/13837440-use-plugins-in-claude>
- Claude Help Center — Use connectors to extend Claude's capabilities: <https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities>
- Claude Help Center — Manage plugins, skills, and connectors from one Plugins page: <https://support.claude.com/en/articles/17740565-manage-plugins-skills-and-connectors-from-one-plugins-page>
- Claude Docs — Connectors, skills, and plugins: <https://claude.com/docs/extend/overview>
- Claude Docs — Plugins: <https://claude.com/docs/plugins/overview>
- Claude Docs — Get started with connectors: <https://claude.com/docs/connectors/getting-started>
- Claude Marketplace — Notion plugin: <https://claude.com/marketplace/plugins/notion-connector>
- Notion Help — Connect AI tools to your workspace with Notion MCP: <https://www.notion.com/help/notion-mcp>
- Notion Help — How to use Notion Notetaker: <https://www.notion.com/help/how-to-use-notion-notetaker>
- Notion Help — Use Notion pages in ChatGPT (Claude 패널 안내): <https://www.notion.com/help/use-notion-pages-in-chatgpt>
- Notion Help — Standard, Select & Notion credits: eligible features: <https://www.notion.com/help/standard-select-and-notion-credits-eligible-features>
- Notion Help — Set up auto-connect for Notion MCP: <https://www.notion.com/help/set-up-auto-connect-for-notion-mcp>
- Notion Developers — Connect to Notion MCP: <https://developers.notion.com/guides/mcp/get-started-with-mcp>
- Notion Developers — Notion MCP tool FAQs (전체 도구 목록): <https://developers.notion.com/guides/mcp/tools-faqs>
- Notion Developers — Notion MCP overview: <https://developers.notion.com/guides/mcp/overview>
- Notion 요금제 (한국, 2026-12-23 확인): <https://www.notion.com/ko/pricing>
- Model Context Protocol — What is the Model Context Protocol (MCP)?: <https://modelcontextprotocol.io/docs/getting-started/intro>

> 이 글의 슬라이드 12장은 제미나이 노트북(Gemini Notebook) 발표자 슬라이드로 만들었습니다. 도해 2장(커넥터 vs 플러그인, 회의록→Notion 자동 기록)은 공식 문서와 실무 사례를 바탕으로 직접 그린 설명용 모식도입니다.
