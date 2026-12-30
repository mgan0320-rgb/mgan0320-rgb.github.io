---
title: [클로드랑 친해지기 ⑭] Notion 연동: 기록을 저장하는 에이전트 — 회의록·프로젝트 DB·리서치 자동 기록
date: 2026-12-23
category: AI·자동화
sub_category: 클로드랑 친해지기
tags: 클로드, Claude, Notion, 노션, Notion커넥터, NotionMCP, 노션MCP, MCP, 커넥터, 플러그인, 회의록, 프로젝트DB, 리서치, 체크리스트, 업무자동화, ClaudeCowork, 코워크, OAuth, Notetaker, AI에이전트
summary: 회의가 끝나면 정리할 시간이 없다. 다음 회의가 바로 이어진다. Claude에 노션을 이어 회의록을 적고, 프로젝트 표를 고치고, 찾은 자료를 남기게 했다. 회의를 공짜로 받아쓰는 방법도 적었다.
cover: assets/posts/claude-notion-knowledge-agent/cover.jpg
cover_alt: 클로드랑 친해지기 ⑭ — Notion 연동: 기록을 저장하는 에이전트
slug: claude-notion-knowledge-agent
order: 40
---

회의가 끝났다. 적을 것이 머릿속에 가득하다. 그런데 다음 회의가 시작된다. 며칠 뒤에 누가 묻는다. 그때 무엇으로 정했더라. 대화창을 거슬러 올라간다. 찾을 수가 없다. 끝나자마자 누가 노션에 적어 주면 안 될까.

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
- [⑬편](/posts/claude-canva-design-agent/): Canva로 디자인 초안 만들기

이번 **⑭편**에서는 **Notion(노션)** 을 잇는다. 노션은 글과 표를 한곳에 모으는 프로그램이다. **회의록, 프로젝트 표(DB), 찾은 자료를 Claude가 대신 적게** 해 본다. DB는 칸마다 이름이 붙은 표다.

> **확인 기준 안내.** 이 글은 Anthropic Claude Help Center, Claude Docs, Claude 마켓플레이스(Notion 플러그인), Notion Help Center(Notion MCP·Notion Notetaker·요금제), Notion Developers 문서, Model Context Protocol 공식 문서를 **2026년 12월 23일** 기준으로 확인해 정리했다. 실제 앱 화면의 메뉴 이름·위치는 버전에 따라 조금씩 다를 수 있다. 개인 이름·이메일 주소·사업명·지번은 쓰지 않았고, 예시는 모두 비식별(○○)이다. 화면 캡처 대신 설명용 도해와 노트북 발표자 슬라이드로 구성했다.

![슬라이드 1 — 클로드랑 친해지기 ⑭](assets/posts/claude-notion-knowledge-agent/slide-01.jpg)

가운데 하얀 상자가 노션이다. 사방에서 선이 들어온다. 아래 글씨처럼 쌓일수록 살아난다. 이 글은 그 선 하나를 꽂는 이야기다.

## 1. 왜 노션 연동이 필요한가

회의가 끝나면 머릿속은 가득한데 정리할 시간이 없다. 다음 회의가 이어지면 앞의 이야기는 잊는다.

처음에는 "그냥 페이지·아래한글 같은 건데 왜 써야 하지?" 싶었다. 그런데 기록이 쌓이니 달랐다. **낱말로 이어지고, AI가 꺼내 와 정리해 준다. 살아 있는 일기장**이 된다. Claude가 노션을 읽고 쓸 수 있으면 회의 기록이 저절로 남는다.

| 노션만 쓸 때 | 노션 + Claude |
| --- | --- |
| 회의가 끝나면 내가 직접 열어서 정리 | 메모·녹음 텍스트를 붙여 넣으면 구조화해 저장 |
| 지난 회의를 찾으려면 직접 검색 | "지난 ○○ 회의 할 일이 뭐였지?" 하고 물으면 된다 |
| 상태·마감일을 한 줄씩 손으로 고침 | 말로 시키면 DB 속성이 바뀐다 |
| 정리할 시간이 없어 기록이 끊김 | 정리하는 시간을 줄이고, 다시 꺼내 보는 시간을 늘린다 |

> **한 줄 요지 — "기록이 쌓이면 살아 있는 다이어리가 된다."**

![슬라이드 2 — 왜 노션 연동이 필요한가](assets/posts/claude-notion-knowledge-agent/slide-02.jpg)

왼쪽 어두운 곳에는 생각이 흩어지고 종이가 찢어져 있다. 오른쪽에서는 표 세 개가 주황 선으로 이어진다. 회의에서 한 말이 다음 회의로 이어진다.

## 2. 녹음 꿀팁 — 유료 Notion 노트테이커와 무료 우회 루트

회의를 남기려면 **녹음**이 가장 좋다. 노션에도 받아쓰는 기능이 있다. 예전 이름은 'AI Meeting Notes', 지금 이름은 **Notion Notetaker(노트테이커)** 다. 노션 AI가 회의를 글로 받아쓰고, 중요한 것과 할 일을 정리한다.

다만 **Notetaker는 Notion Business나 Enterprise 요금을 내야 쓴다.** Free·Plus에서는 맛보기로만 된다. 회의가 자주 있으면 모자란다.

| 구분 | 유료 — Notion 노트테이커 | 무료 우회 루트 |
| --- | --- | --- |
| 준비물 | Notion Business·Enterprise 플랜 | 스마트폰 갤럭시 기본 녹음 + Claude |
| 흐름 | `/meet` → 전사 → AI 요약 자동 생성 | 갤럭시 기본 녹음 → 텍스트 변환 → Claude에 넣어 정리 → Notion 저장 |
| 비용 | 플랜 요금에 포함(Business 연간 결제 기준 US$20/좌석/월) | 추가 비용 없음 |
| 한도 | 하루 10시간/사용자 · 요약은 1분 이상 녹음 필요 | 파일·회의 길이만큼 |
| 언어 | 한국어 화자 라벨 지원 | Claude가 한국어로 정리 |
| 녹음 입력 | 데스크톱 앱이 시스템 오디오+마이크를 함께 받음 | 갤럭시 기본 녹음 앱의 텍스트 변환 |

**돈을 들이지 않으려면 이렇게 한다.**

1. **갤럭시에 처음부터 있는 녹음 앱으로 회의를 녹음**한다.
2. 녹음 앱의 **텍스트 변환(받아쓰기)** 을 눌러 글로 바꾼다.
3. 그 글을 **Claude에 넣어** 회의록 모양으로 만든다.
4. **Notion에 정해 둔 페이지에 넣는다.**

> **스마트폰 키보드의 마이크 입력(음성 입력)은 긴 회의를 받아쓰기에 한계가 있다.** 회의 전체를 길게 받아쓰는 용도라면 갤럭시 기본 녹음처럼 녹음 후 텍스트 변환하는 쪽이 낫다.

노트테이커를 쓴다면 데스크톱 앱 4.7.0 이상(맥은 macOS 13 이상)이 있어야 한다. 이미 녹음한 파일(AAC·M4A·MP3·WAV)을 올려도 된다. **1분 이상** 녹음해야 줄인 글이 나온다.

**요금(2026-12-23 notion.com/ko/pricing, 1년 치로 낼 때)**: 무료 US$0 · 플러스 US$10/좌석/월 · 비즈니스 US$20/좌석/월 · 엔터프라이즈는 따로 물어본다. 좌석은 사람 한 명의 자리다. 비즈니스에는 Notion AI를 쓰는 표(크레딧, Standard 1,500 + Select 500/월)가 들어 있다. 노트테이커도 비즈니스부터다. 할인이나 내는 때에 따라 다르니 내 청구 화면에서 확인한다.

![슬라이드 3 — 녹음 꿀팁, 유료와 무료 우회 루트](assets/posts/claude-notion-knowledge-agent/slide-03.jpg)

왼쪽은 돈을 내는 방법, 오른쪽은 공짜 방법이다. 오른쪽을 위에서 아래로 읽는다. 녹음하고, 글로 바꾸고, Claude에 넣고, 노션에 둔다.

## 3. 커넥터(Connector) vs 플러그인(Plugin) — 2026년 12월 기준

"커넥트에서 이제 플러그인으로 바꿨나?" 하고 물어보는 사람이 있었다. 그래서 공식 문서를 찾아보았다.

**커넥터가 없어진 것이 아니다. 플러그인이라는 큰 상자 안으로 들어갔다.** Claude는 2026년 11월 30일부터 Team 요금제를 차례로 바꾸기 시작했다(Enterprise는 그 뒤 몇 주에 걸쳐). **Free·Pro·Max·Ultra는 이미 바뀌었다.** 왼쪽 메뉴의 `Customize`가 `Plugins`가 되었다. 따로 있던 Skills·Connectors·Plugins가 **Plugins 페이지** 하나로 모였다. 이미 이어 둔 것은 그대로 있다.

| 구분 | 무엇인가 | 비유 | 이번 편에서 |
| --- | --- | --- | --- |
| **MCP** | AI 앱을 외부 데이터·도구에 잇는 연결 규격 (Model Context Protocol) | AI 앱을 위한 USB-C 포트 | 노션은 `https://mcp.notion.com/mcp` 서버를 운영 |
| **커넥터(Connector)** | Claude를 외부 서비스의 MCP 서버에 잇는 **연결 하나** | 기기에 꽂는 케이블 한 가닥 | Notion 커넥터 |
| **스킬(Skill)** | Claude가 일하는 방법을 적어 둔 지시·절차 | 업무 매뉴얼 | "우리 사무소 회의록 양식" |
| **플러그인(Plugin)** | 스킬·MCP 커넥터·명령·서브에이전트를 한 묶음으로 담은 **설치 패키지** | 케이블+매뉴얼이 든 도구 상자 | Notion 플러그인(안에 노션 커넥터 포함) |

확인한 것만 적는다.

- **커넥터**는 Claude가 다른 프로그램의 내용을 읽고 그 안에서 일하게 해 준다. Claude는 **내가 볼 수 있는 것만 본다.** 내가 못 보는 파일은 커넥터로도 못 본다.
- **플러그인**은 스킬·MCP 커넥터·명령·서브에이전트를 한데 담은 것이다. 스킬은 일하는 방법을 적은 글, 서브에이전트는 일을 나누어 맡는 작은 AI다. **플러그인은 모든 요금제**에서, **웹 커넥터도 모든 사람**이 쓴다.
- 플러그인을 빼도 그 안의 커넥터는 따로 끊어야 한다.
- Claude 마켓플레이스의 **Notion 플러그인**은 **Notion**이 만들었다. **Verified**(확인됨) 표시가 있고 **2025년 11월에 올라왔다.** **로그인이 필요하다.** 종류는 Databases · Files and documents · Notes and memory다.
- 플러그인 안에 **노션 커넥터(MCP)** 가 들어 있다. 플러그인을 더한 뒤 커넥터에 로그인해 쓴다.

### Notion 커넥터로 무엇을 할 수 있나 — 공식 문서 기준

Notion Developers 문서와 Claude 마켓플레이스에서 찾은 도구다. 도구는 AI가 누를 수 있는 단추다.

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

**요금제에 따라 다른 것도 있다.** **Notion MCP는 무료를 포함해 모든 노션 요금제에서 된다.** 다만 몇 가지는 Business·Enterprise 이상이어야 한다. MCP 토큰(로그인 창 없이 잇기), 이어진 앱 찾기(`notion-connector-search`), SQL로 끝없이 찾기, 회의록 찾기(`notion-query-meeting-notes`), 더 자주 묻기(분당 600회)다. 무료·플러스는 분당 180회다. 보통 읽고 쓰는 일에는 Notion AI 크레딧이 들지 않는다.

![슬라이드 4 — 커넥터 vs 플러그인](assets/posts/claude-notion-knowledge-agent/slide-04.jpg)

아래 상자 그림을 본다. 상자가 플러그인이다. 그 안에 든 것 하나가 커넥터다. 상자가 생겼다고 안의 것이 없어지지는 않는다.

![커넥터 vs 플러그인 개념 비교와 노션 연결 범위·3대 활용 흐름](assets/posts/claude-notion-knowledge-agent/notion-connectors-vs-plugins.png)

위 왼쪽 파랑이 커넥터, 오른쪽 주황이 플러그인이다. 아래 왼쪽은 잇는 순서, 오른쪽은 이어서 할 일 세 가지다. 이 글 앞뒤를 한 장에 모았다.

## 4. 노션 연결 4단계 — 그리고 연결 범위 선택

⑪·⑫·⑬편과 순서가 같다.

1. **① 채팅창 아래 `+` → Connectors → Manage connectors**: 글 쓰는 칸 왼쪽 아래의 `+`를 누른다(`/`를 쳐도 된다). 왼쪽 메뉴의 `Plugins`(예전 `Customize`) → Connectors로 들어가도 된다.
2. **② Connectors 옆 `+` → 목록에서 Notion → Connect**: **Notion**(만든 곳 Notion, Verified)을 찾아 Connect(또는 Add to Claude)를 누른다.
3. **③ Notion 로그인 → 어디까지 보여 줄지 고르기**: 노션 화면에서 내 작업 공간(워크스페이스)을 고른다. **전체를 보여 줄지, 몇 페이지만 보여 줄지** 정하고 허락한다. "내가 볼 수 있는 페이지"부터 생각하는 것이 안전하다.
4. **④ Claude에서 `+` → Connectors에서 Notion 켜기 → 시키기**: 대화마다 `+` 아래에서 Notion을 켠다. 보이지 않으면 새 대화를 열어 다시 켠다.

> **연결은 "출입증"이다.** Notion MCP는 내가 가진 노션 권한을 그대로 따른다 — 내가 볼 수 없는 페이지는 Claude도 못 본다. Notion 도움말도 "MCP 도구는 내 노션 권한 전체로 동작하며, 내가 접근할 수 있는 것은 무엇이든 접근할 수 있다"고 안내한다. 워크스페이스 게스트는 연결할 수 없고, Team·Enterprise는 관리자(Owner)가 조직에 커넥터를 먼저 추가해야 할 수 있다.

**무엇을 하기 전에 묻는다.** Claude는 **Allow once / Always allow / Decline**(이번만 / 늘 / 안 됨)을 묻는다. 커넥터의 Tool permissions에서 단추마다 `Always allow`·`Needs approval`·`Blocked`를 고를 수도 있다. 대화를 `Manual`로 두면 매번 묻는다. 처음에는 **Manual + Allow once**가 좋다.

**무료라도 꼭 가입해서 직접 만져 본다.** 빈 작업 공간을 만든다. 작은 회의록 하나를 넣어 본다. 그것만으로 느낌이 온다. 노션도 무료로 충분하다.

**노션 MCP 주소는 `https://mcp.notion.com/mcp`다.** 비밀번호를 Claude에 주지 않고 노션에서 허락하는 방법(OAuth)으로 잇는다. 예전 SSE 주소(`https://mcp.notion.com/sse`)는 2027년 2월 23일에 끝난다. 노션 설정 → `Notion MCP`에서도 볼 수 있다.

![슬라이드 5 — 노션 연결 4단계와 연결 범위](assets/posts/claude-notion-knowledge-agent/slide-05.jpg)

번호 네 개를 따라간다. 셋째에서 멈춰 본다. 전체를 보여 줄지 몇 페이지만 보여 줄지 고르는 자리다. 여기만은 천천히 한다.

## 5. MCP 짧고 정확하게 — "프롬프터"가 아니라 "프로토콜"

**MCP는 Model Context Protocol(모델 컨텍스트 프로토콜)의 줄임말**이다. AI와 프로그램을 잇는 약속이다. "프롬프터"가 아니다. 시키는 말을 잘 쓰는 요령도 아니다.

공식 문서에는 이렇게 적혀 있다. **"AI 앱을 외부 시스템(데이터 소스, 도구, 워크플로)에 연결하는 공개 표준"**. 그리고 "AI 앱을 위한 USB-C 포트"라고 한다. USB-C 구멍은 모양이 같다. 그래서 어느 기계에나 꽂힌다. MCP도 그렇다. 모양을 맞춰 두어 어느 AI나 꽂을 수 있다.

| 오해 | 정확히는 |
| --- | --- |
| 프롬프터(prompter) | **Model Context Protocol** — 연결 규격 |
| 프롬프트를 잘 쓰는 기술 | AI 앱이 외부 데이터·도구에 **연결되는** 오픈 표준 |
| Claude 전용 | Claude·ChatGPT·Cursor·VS Code 등 여러 앱이 함께 지원 |
| 커넥터와 같은 말 | 커넥터는 서비스가 운영하는 **MCP 서버에 대한 연결 하나** |

노션이 만들어 둔 구멍이 `https://mcp.notion.com/mcp`다. Claude의 Notion 커넥터는 거기에 꽂는 선이다. ⑪편에서 "커넥터 = 손과 발"이라고 했다. 노션에서도 같다.

![슬라이드 6 — MCP 짧고 정확하게](assets/posts/claude-notion-knowledge-agent/slide-06.jpg)

왼쪽 선이 오른쪽 구멍에 꽂히고 있다. 선은 AI, 구멍은 노션 같은 프로그램이다. 모양이 맞아서 꽂힌다. 그 모양을 정한 약속이 MCP다.

## 6. 실전 ① 설계 미팅·회의록 자동 정리

첫 번째는 **회의록 적기**다. 회의 때 적은 낱말이나 갤럭시가 받아쓴 글을 Claude에 붙인다. **온 사람 · 이야기한 것 · 찾은 것 · 주제 · 할 일 · 마감일**로 나누게 한다. 그리고 **정해 둔 Notion 페이지**에 넣게 한다.

```text
2027년 ○○ 설계 회의록 페이지에 아래 회의 내용을 정리해 넣어 줘.
- 참석자 / 논의 사항 / 검색 내용·주제 / 할 일·마감일 순서로 구조화
- 할 일은 마감일과 함께 체크리스트로 만들어 줘
- 개인 이름과 상세 지번은 ○○로 가려 줘

[여기에 회의 메모 또는 녹음 텍스트 붙여넣기]
```

**페이지 이름을 정확히** 불러야 한다. "회의록에 추가해 줘"라고 하지 않는다. "2027년 ○○ 설계 회의록 페이지에 추가해 줘"라고 한다. 이름을 가렸는지는 사람이 한 번 더 본다. 사람 이름·자세한 지번·이메일 주소는 ○○로 바꾼다.

![슬라이드 7 — 실전 ① 설계 미팅·회의록 자동 정리](assets/posts/claude-notion-knowledge-agent/slide-07.jpg)

왼쪽에는 삐뚤삐뚤한 메모가 있다. 가운데 톱니를 지나 오른쪽에서 칸이 있는 표가 된다. 온 사람, 이야기, 할 일, 마감일로 나뉘었다.

## 7. 실전 ② 프로젝트 DB 자동 업데이트

넣고 나면 그 페이지를 열어 본다. 제목, 날짜, 프로젝트가 맞는지 본다. 넣지 못했으면 다른 곳에 넣었다고 하지 않게 한다. 확인할 일로 남긴다.

두 번째는 **프로젝트 표 고치기**다. 노션을 열지 않고 말로 시킨다.

```text
○○ 프로젝트 상태를 진행 중 → 검토로 바꾸고,
메모에 "클라이언트 최종 검토 대기 중"을 추가해 줘.
```

새 줄도 말로 만든다.

```text
○○ 설계 프로젝트를 새로 만들어 줘.
담당자 ○○, 마감일 2027년 1월 15일, 상태 진행 중.
```

**표의 칸 이름(상태·담당자·마감일)을 먼저 알려 주어야** 한다. 칸 이름이 "상태"인지 "진행상태"인지에 따라 다르게 된다. 그래서 "내 노션 구조 파악해 줘"부터 시키는 것이 안전하다. 바꾼 뒤에는 마감일과 금액을 꼭 본다. 틀리면 되돌리기 어렵다.

![슬라이드 8 — 실전 ② 프로젝트 DB 자동 업데이트](assets/posts/claude-notion-knowledge-agent/slide-08.jpg)

왼쪽 말풍선이 시킨 말이다. 오른쪽에서 카드 한 장이 '진행 중'에서 '검토'로 옮겨 간다. 노션을 열지 않고 옮겼다. 날짜는 예시다.

## 8. 실전 ③ 리서치 모드(⑧편 연계) + 체크리스트 결합

세 번째는 **찾은 자료 남기기**다. [⑧편](/posts/claude-cowork-research-to-deck/)에서는 자료를 한 번 찾아 PPT·Word·PDF 3종을 만들었다. 이번에는 그것을 노션에 이어 붙인다.

- 찾은 자료와 과업지시서 읽은 것을 **Notion에 바로 적는다.** 과업지시서는 일을 맡긴 쪽이 할 일을 적어 준 글이다.
- **낼 서류 · 내는 날 · 오늘 할 일 · 내일 할 일**을 체크리스트로 만든다.

```text
○○ 공고 과업지시서 분석 결과를 노션 ○○ 페이지에 기록하고,
제출 서류·제출일·오늘 할 일·내일 할 일을 체크리스트로 만들어 줘.
근거가 된 문장은 함께 적어 줘.
```

**찾기와 적기가 한 번에 끝난다.** 보고서의 근거와 할 일이 노션에 남는다. 다음 회의에서 꺼내 보면 된다. ⑧편에서 찾은 것을 그대로 넘겨도 된다. 노션에 넣어 둔 과업지시서를 찾아오게 해서 물어봐도 된다.

![슬라이드 9 — 실전 ③ 리서치 모드와 체크리스트](assets/posts/claude-notion-knowledge-agent/slide-09.jpg)

왼쪽의 PDF와 워드가 깔때기로 들어간다. 오른쪽에는 체크할 일 세 줄이 나온다. 읽을 것이 할 것으로 바뀌었다.

![회의록·메모 → Claude 정리 → Notion 자동 기록 흐름과 프롬프트 3종](assets/posts/claude-notion-knowledge-agent/notion-meeting-to-db.png)

맨 윗줄이 순서다. 모으고, 정리하고, 적고, 다시 쓴다. 넷째 칸이 중요하다. 다시 꺼내 쓰려고 적는 것이다. 맨 아래 남색 칸에 시키는 말 세 개가 있다.

## 9. 실전 운영 팁 4가지 — 그리고 핵심 철학

| | 팁 | 설명 |
| --- | --- | --- |
| **①** | **정확한 페이지·DB 이름 지정** | `"회의록에 추가해 줘"` ✗ → `"2027년 ○○ 설계 회의록 페이지에 추가해 줘"` ⭕ |
| **②** | **DB 속성 미리 확인·알려 주기** | 상태·담당자·마감일 같은 속성 이름을 먼저 알려 주면 오류가 줄어든다 |
| **③** | **복잡하면 구조 파악부터** | "내 노션 구조 파악해 줘"부터 요청하고, 샘플 템플릿을 활용한다 |
| **④** | **핵심 철학 — "AI는 결국 연계다"** | 국어·영어도, 건축과 건축법도 다 연결되듯, 노션도 기록과 AI 연결이 만나면 완전히 달라진다 |

> **"AI는 결국 연계다. 국어·영어도, 건축과 건축법도 다 연결되듯, 노션도 기록과 AI 연결이 만나면 완전히 달라진다."**

이 말이 이번 편의 답이다. 노션은 넣어 두기만 하는 창고가 아니다. **서로 이어지는 자리**다. 회의록이 프로젝트 표로 간다. 찾은 자료가 체크리스트가 된다. 이어질 때 기록을 다시 쓰게 된다.

![슬라이드 10 — 실전 운영 팁 4가지](assets/posts/claude-notion-knowledge-agent/slide-10.jpg)

왼쪽 위 칸에 빨간 가위표와 초록 동그라미가 있다. 같은 부탁인데 페이지 이름을 말했는지가 다르다. 넷 가운데 이것부터 한다.

## 10. 주의와 권한 — "연결은 출입증"

노션을 이었다고 볼 수 있는 것이 늘지는 않는다.

| AI(Claude + Notion)가 하는 일 | 사람이 하는 일 |
| --- | --- |
| 회의 메모·녹음 텍스트를 구조화해 지정 페이지에 저장 | 페이지·DB 이름과 속성을 정확히 알려 주기 |
| 프로젝트 DB의 상태·메모·마감일 업데이트, 새 항목 생성 | 최종 검토·승인, 되돌리기 어려운 값 확인 |
| 리서치·과업지시서 분석을 노션에 기록하고 체크리스트 생성 | 원문 대조, 비식별 처리 확인 |
| 페이지 검색·읽기, 댓글 읽기·쓰기 | 공개 범위·민감 정보 판단 |

- **볼 수 있는 것**: Claude는 내가 볼 수 있는 것만 본다. 끊으면(Disconnect) 더는 보지 못한다.
- **허락**: 쓰기 전에 Allow once / Always allow / Decline을 묻는다. 처음에는 Manual에서 Allow once를 고른다. 쓰지 못하게 하려면 Blocked다.
- **맞춰 보기**: 줄인 글을 원래 메모와 견준다. 날짜·마감일·이름은 내가 직접 준다. 그래야 AI가 지어내지 않는다.
- **크레딧**: 보통 읽고 쓰는 일에는 Notion AI 크레딧이 들지 않는다.

![슬라이드 11 — 주의와 권한](assets/posts/claude-notion-knowledge-agent/slide-11.jpg)

왼쪽 방패 앞에 허락을 묻는 창이 떴다. 손가락이 'Allow once'를 누른다. 이번 한 번만 된다는 뜻이다.

## 11. 다음 편 예고 — ⑮편 Fireflies(파이어플라이즈) 연동

다음 **⑮편**은 **Fireflies(파이어플라이즈)** 다. 이번에는 적고 넣었다. 다음에는 회의를 녹음하고 받아쓰는 일부터 맡긴다.

![슬라이드 12 — 다음 편 예고 ⑮편 Fireflies 연동](assets/posts/claude-notion-knowledge-agent/slide-12.jpg)

왼쪽 14편에서 오른쪽 15편으로 빛이 간다. 오른쪽에는 소리 물결이 있다. 다음에는 말소리부터 글로 바꾼다.

## 12. 체크리스트 & 주의사항

### Notion 연동 사용 전 체크리스트

- □ **어느 노션 워크스페이스를 이을지** 정했는가?
- □ **전체를 보여 줄지, 몇 페이지만 보여 줄지** 골랐는가?
- □ 대화에서 `+` → Connectors의 **Notion**을 켰는가?
- □ **페이지·DB 이름**을 정확히 불렀는가? ("회의록" ✗ → "2027년 ○○ 설계 회의록 페이지" ⭕)
- □ **표의 칸 이름**(상태·담당자·마감일)을 먼저 알려 주었는가?
- □ 복잡하면 **"내 노션 구조 파악해 줘"** 부터 시켰는가?
- □ **허락**을 Manual + Allow once로 두었는가? 못 쓰게 하려면 Blocked
- □ 사람 이름·자세한 지번·이메일 주소를 **○○로 가렸는가?**
- □ 줄인 글·날짜·마감일을 **원래 글과 견주었는가?**
- □ 안 쓰면 **Disconnect** 하기로 했는가?

### 주의사항 · 확인 기준

- **언제 확인했나**: 2026-12-23에 Anthropic Claude Help Center·Claude Docs·Claude 마켓플레이스, Notion Help Center·Notion Developers 문서, Model Context Protocol 공식 문서에서 보았다. 메뉴 이름과 자리는 앱에 따라 다를 수 있다.
- **커넥터와 플러그인**: 2026년 11월 30일부터 Team 요금제가 Plugins 페이지로 차례로 바뀌고 있다(Enterprise는 그다음). Free·Pro·Max·Ultra는 이미 바뀌었다. 왼쪽 메뉴의 Customize가 Plugins가 되었다. 쓰던 커넥터·스킬·플러그인은 그대로 있다.
- **Notion 요금제**: Notion MCP는 무료를 포함해 모든 요금제에서 된다. MCP 토큰·이어진 앱 찾기·SQL로 끝없이 찾기·회의록 찾기·더 자주 묻기는 Business·Enterprise 이상이다.
- **Notion Notetaker**: Notion Business·Enterprise(와 Notion AI가 든 일부 모바일 구독)에서 쓴다. Free·Plus는 맛보기다. 한 사람이 하루 10시간까지다. 1분 이상 녹음해야 줄인 글이 나온다. 한국어로 말한 사람을 나누어 준다.
- **요금(한국, 2026-12-23 notion.com/ko/pricing, 1년 치로 낼 때)**: 무료 US$0 · 플러스 US$10/좌석/월 · 비즈니스 US$20/좌석/월 · 엔터프라이즈는 따로 물어본다. 비즈니스에는 Standard 1,500 + Select 500 크레딧/월이 들어 있다.
- **개인정보**: 사람 이름·이메일 주소·사업명·자세한 지번을 넣지 않았다. 예시는 모두 이름을 가린 보통의 경우다.

## 13. 마무리

- **⑭편을 한 줄로**: **"기록이 쌓이면 살아 있는 다이어리가 된다."** 회의 뒤에 정리할 시간이 없던 것을 Claude가 노션에 적는다.
- **잇는 4단계**: `+` → Connectors → Manage connectors → `+` → Notion → Connect → 로그인하고 보여 줄 곳 고르기 → 대화에서 켜기.
- **커넥터와 플러그인**: 커넥터는 선 하나(MCP 서버에 잇는 것), 플러그인은 스킬·커넥터·명령·에이전트를 담은 상자다. 2026-11-30부터 Plugins 페이지로 모였다. MCP는 Model Context Protocol이다("프롬프터"가 아니다).
- **공짜로 받아쓰기**: 유료 노트테이커(Business 이상)가 부담되면 **갤럭시 녹음 → 글로 바꾸기 → Claude 정리 → Notion에 넣기**다.
- **해 본 3가지**: ① 회의록 적기 ② 프로젝트 표 고치기 ③ 찾은 자료(⑧편)와 체크리스트 남기기.
- **알게 된 것**: 페이지·DB 이름을 정확히 부른다. 칸 이름을 먼저 알려 준다. "내 노션 구조 파악해 줘"부터 시킨다. 그리고 **"AI는 결국 연계다."**
- **다음 편** ⑮편 Fireflies(파이어플라이즈): 회의를 녹음하고 받아쓰고 줄이기.

그때 무엇으로 정했더라. 이제는 대화창을 거슬러 올라가지 않는다. 노션에 그날의 회의록이 있다.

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

> 이 글의 슬라이드 12장은 제미나이 노트북(Gemini Notebook) 발표자 슬라이드로 만들었다. 도해 2장(커넥터 vs 플러그인, 회의록→Notion 자동 기록)은 공식 문서와 실무 사례를 바탕으로 직접 그린 설명용 모식도다.
