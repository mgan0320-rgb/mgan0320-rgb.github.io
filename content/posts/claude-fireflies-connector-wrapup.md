---
title: [클로드랑 친해지기 ⑮] Fireflies 연동과 커넥터 총정리 — 회의 녹음·전사·액션 아이템 자동화와 스킬 예고
date: 2026-12-23
category: AI·자동화
sub_category: 클로드랑 친해지기
tags: 클로드, Claude, Fireflies, 파이어플라이즈, Fireflies커넥터, 회의록, 전사, Transcription, 회의녹음, 액션아이템, Notion, Gmail, Canva, 커넥터, MCP, 통신비밀보호법, 녹음동의, 예약작업, 스킬, 마크다운, 업무자동화, AI에이전트
summary: ⑪편 커넥터 개념에서 시작한 시리즈를 ⑮편에서 마무리합니다. ⑭편의 Notion 노트테이커가 Business 이상 유료 플랜이라면, 유료 노션을 쓰지 않는 사무소는 회의록 전담 에이전트로 Fireflies.ai를 씁니다. Zoom·Google Meet·Microsoft Teams 회의에 봇이 들어가 자동 녹음·전사하고, Claude가 전사본에서 핵심 요약·화자 구분·결정 사항·체크리스트·액션 아이템을 뽑아 Notion 회의록 페이지와 DB에 기록합니다. 2026년 12월 기준 Fireflies 요금제(Free·Pro·Business·Enterprise)와 무제한 전사 조건, 커넥터 연결 4단계와 MCP 도구, 실전 활용 3가지, 통신비밀보호법 제3조·제14조를 정확히 정리한 녹음·사전 동의 절차, 그리고 Gmail·Canva·Notion·Fireflies 커넥터 4종 총정리와 연결 테스트·트러블슈팅·보안 체크리스트까지 담았습니다. 다음 ⑯편은 스킬(Skill)과 마크다운(Markdown) 예고입니다.
cover: assets/posts/claude-fireflies-connector-wrapup/cover.jpg
cover_alt: 클로드랑 친해지기 ⑮ — Fireflies 연동과 커넥터 총정리
slug: claude-fireflies-connector-wrapup
order: 41
---

안녕하세요, 미지안 건축사사무소입니다.

[①편](/posts/claude-desktop-5min-setup/)에서 클로드 데스크톱 앱을 세팅했고, [②편](/posts/claude-workflow-handover-rules/)에서 폴더·이름 규칙을 정했고, [③편](/posts/claude-inspection-flow-and-folders/)에서 정기점검 13단계와 표준 폴더 트리를 만들었고, [④편](/posts/claude-cowork-folder-cleanup/)에서 코워크(Cowork)에 폴더를 통째로 맡겨 정리를 실습했고, [⑤편](/posts/claude-cowork-brief-summary/)에서 100쪽 공고서를 원페이퍼로 요약했고, [⑥편](/posts/claude-cowork-rename-convert/)에서 현장 사진·서류의 이름과 형식을 한 번에 바꿨고, [⑦편](/posts/claude-cowork-receipts-to-excel/)에서 영수증 10장을 폴더째 맡겨 엑셀까지 정리했고, [⑧편](/posts/claude-cowork-research-to-deck/)에서 리서치 한 번으로 PPT·Word·PDF 3종 보고서를 만들었고, [⑨편](/posts/claude-morning-brief-40days/)에서 평일 7:54 모닝 브리프를 40일 돌렸고, [⑩편](/posts/claude-cowork-excel-merge-analysis/)에서 양식이 다른 엑셀 5개를 병합해 면적을 분석하고 PPT 보고서까지 만들었고, [⑪편](/posts/claude-connectors-mcp-intro/)에서 커넥터(Connectors)의 개념과 MCP·연결 방법을 정리했고, [⑫편](/posts/claude-gmail-email-assistant/)에서 Gmail 커넥터를 이메일 비서 에이전트로 부려 봤고, [⑬편](/posts/claude-canva-design-agent/)에서 Canva 커넥터로 디자인 초안을 뽑았고, [⑭편](/posts/claude-notion-knowledge-agent/)에서 Notion 커넥터로 회의록·프로젝트 DB·리서치를 기록하는 에이전트를 만들었습니다.

이번 **⑮편**은 회의록 전담 에이전트 **Fireflies(파이어플라이즈)** 를 연동하고, ⑪~⑮편에서 다룬 **커넥터 4종(Gmail·Canva·Notion·Fireflies)을 한눈에 총정리**하는 마무리 편입니다. 마지막에 다음 장 **⑯편 스킬(Skill)·마크다운(Markdown)** 예고까지 이어집니다.

> **확인 기준 안내.** 이 글은 Fireflies 공식 요금 페이지(`fireflies.ai/pricing`), Fireflies Knowledge Base·API 문서, Anthropic Claude Help Center·Claude Docs, 국가법령정보센터 통신비밀보호법 조문을 **2026년 12월 23일** 기준으로 확인해 정리했습니다. 요금과 화면 구성은 바뀔 수 있으니 가입·결제 전에 공식 페이지를 한 번 더 확인하세요. 개인 이름·이메일 주소·사업명·지번은 쓰지 않았고, 예시는 모두 비식별(○○)입니다. 화면 캡처 대신 설명용 도해 2장과 노트북 발표자 슬라이드 12장으로 구성했습니다.

![슬라이드 1 — 클로드랑 친해지기 ⑮](assets/posts/claude-fireflies-connector-wrapup/slide-01.jpg)

## 1. 왜 Fireflies.ai가 필요한가 — 메모를 못 하는 회의

회의가 끝나면 머릿속에는 내용이 가득한데, 기억이 잘 나지 않습니다. 그래서 메모를 하려고 하면 정작 회의에 집중하기 어렵습니다. [⑭편](/posts/claude-notion-knowledge-agent/)에서 정리한 **Notion 노트테이커(Notetaker)** 는 Notion **Business 이상** 유료 플랜에서 쓸 수 있는 기능이라, 무료·플러스 노션을 쓰는 사무소에는 부담이 됩니다.

그래서 이번 편의 주인공은 **회의록 전담 에이전트 — Fireflies.ai**입니다. Zoom·Google Meet·Microsoft Teams 같은 화상회의에 **Fireflies.ai Notetaker** 봇이 들어가 **자동으로 녹음하고, 전사(Transcription, 음성을 텍스트로 받아쓰는 기능)** 해 줍니다. 전사본에는 **화자 구분과 타임스탬프**가 붙습니다. 그 전사본을 Claude가 읽고 요약·체크리스트·액션 아이템으로 정리하면 됩니다.

**전사(Transcription)가 무엇인가.** 요즘 말로는 **받아쓰기**입니다. 내가 말한 것을 글로 옮겨 적는 일이고, 영어로는 Transcription이라고 합니다. 음성 인식(STT)이 요즘이 워낙 좋아져서, 1~2시간 회의도 전사본으로 남길 수 있게 됐습니다.

| | Fireflies 없이 | Fireflies + Claude |
| --- | --- | --- |
| 회의 중 | 메모하느라 회의에 집중이 어렵다 | 그냥 회의만 하면 된다 — 봇이 녹음·전사 |
| 회의 직후 | 기억을 더듬어 정리 | 전사본·요약·액션 아이템이 이미 준비 |
| 회의록 | 손으로 옮겨 적는다 | "어제 ○○ 미팅 요약해 줘" 한 마디 |
| 후속 일 | 누가 뭘 하기로 했는지 잊는다 | 담당자·마감일 체크리스트 → Notion DB |
| 비용 | 무료 | Free로 시작, 필요하면 Pro |

**무료 대안도 있습니다.** 갤럭시 기본 녹음, 스마트폰 녹음 앱, 회의 메모는 추가 비용이 들지 않습니다. Fireflies는 여기에 **자동 입장·전사·화자 구분·검색·Claude 연동**을 더하는 쪽입니다. 가끔 쓰는 회의라면 무료 대안으로 충분하고, 매주 회의록이 쌓이는 사무소라면 Fireflies가 훨씬 편합니다.

> **한 줄 요지 — "회의는 봇이 들어가 녹음·전사하고, 정리는 Claude가 한다."**

![슬라이드 2 — 왜 Fireflies.ai인가](assets/posts/claude-fireflies-connector-wrapup/slide-02.jpg)

## 2. Fireflies 요금제 — 2026년 12월 공식 가격

공식 요금 페이지(`fireflies.ai/pricing`)와 Fireflies 지식 베이스를 **2026년 12월 23일** 기준으로 정리했습니다. 가격은 **US 달러, 좌석(seat)당**입니다. 팀에 초대한 사람 한 명마다 좌석이 하나씩 늘어납니다.

| 구분 | Free | Pro | Business | Enterprise |
| --- | --- | --- | --- | --- |
| 가격(연간 결제) | $0 | **$10/좌석/월** | **$19/좌석/월** | **$39/좌석/월** |
| 가격(월 결제) | $0 | $18/좌석/월 | $29/좌석/월 | 연간 결제만 |
| 전사 | 기본 전사 3건* | 무제한 | 무제한 | 무제한 |
| AI 요약 | 제한적 | 무제한 | 무제한 | 무제한 |
| 보관(저장) | 400분/팀 | 8,000분/좌석 | 무제한 | 무제한 |
| AI 크레딧 | 20 (가입 시 1회성) | 20 | 30 | 50 |
| 회의당 녹음 한도 | 2시간 | 2시간 | 3시간 | 4시간 |
| 영상 녹화 | ✗ | ✓ (720p) | ✓ (720p·1080p) | ✓ |
| 액션 아이템·태스크 | 기본 | ✓ | ✓ | ✓ |
| API 한도 | 30회/분 · 500회/일 | 60회/분 · 5,000회/일 | 좌석별 풀링 | 좌석별 풀링 |
| 그 밖의 특징 | Chrome 확장·모바일 앱·데스크톱 앱 | 무제한 연동, AI Skills, Voice Agents | 다국어 모드, 팀 분석, 공개 회의 | SSO·SCIM, 감사 로그, 프라이빗 저장 |

**\*Free 플랜의 "무제한 전사" 조건.** 2026년 9월 1일 이후 가입자는 기본 전사 3건이 제공됩니다. 여기서 **Auto-join을 `All meetings with web-conf link`로**, **요약 메일을 `Everyone on the invite`로** 두 가지 모두 켜면, 공유 봇 회의(shared bot meetings)·Chrome 확장·모바일 앱에서 전사가 무제한으로 열립니다. 다른 옵션을 고르면 기본 3건으로 돌아갑니다.

**표 아래에 덧붙일 사실.**

- **AI 크레딧은 팀 공용 1회성**입니다. Free 20, Pro 20, Business 30, Enterprise 50이 가입 때 한 번 지급되고, 추가 크레딧은 **유료 플랜에서만** 살 수 있습니다.
- **AI 요약·전사·요약 메일은 크레딧을 쓰지 않습니다.** 크레딧은 AskFred·AI Skills 같은 고급 AI 기능에 쓰입니다.
- **보관(storage)은 월 한도가 아니라 저장 총량**입니다. Free 400분은 팀 전체 기준으로 7시간이 안 되므로, 회의를 계속 저장하면 오래된 회의를 지워 공간을 비워야 합니다.
- **한국어.** Fireflies의 **100개 이상 언어 전사·요약 지원 목록에 한국어(ko, ko-KR)** 가 들어 있습니다. 다만 기본 회의 언어가 **English (Global)** 로 되어 있으니, 설정에서 **한국어**나 **Auto-detect**로 바꿔 두세요. 여러 언어를 섞어 쓰는 **Multi-Language Mode**는 Business 이상입니다.
- **가입은 Google 또는 Microsoft(Outlook) 계정**으로만 됩니다. 아이디·비밀번호를 새로 만드는 방식이 아닙니다.

**그래서 어느 플랜으로 시작할까.**

| 이런 경우 | 추천 |
| --- | --- |
| 가끔 쓰는 회의록, 비용 없이 먼저 써 보고 싶다 | **Free** — 조건부 무제한 전사 + 저장 400분/팀 |
| 매일 회의록, 무제한 AI 요약, 액션 아이템 관리가 필요하다 | **Pro** — 연 $10/좌석/월 |
| 저장 무제한·팀 분석·다국어 회의가 필요하다 | Business |
| SSO·감사 로그·프라이빗 저장 등 보안 요건이 있다 | Enterprise |

![슬라이드 3 — Fireflies 요금제](assets/posts/claude-fireflies-connector-wrapup/slide-03.jpg)

## 3. Fireflies 커넥터 연결 4단계 — 그리고 "내 회의만" 원칙

⑪~⑭편과 같은 흐름입니다. Claude 데스크톱 앱 기준으로 안내합니다.

1. **① 채팅창 아래 `+` → Connectors → Manage connectors** — Claude 데스크톱 앱 채팅 입력창 왼쪽 아래의 `+`를 누릅니다(또는 `/` 입력). 사이드바에서 `Plugins`(예전 `Customize`) → Connectors로 들어가도 됩니다.
2. **② Connectors 옆 `+` → 커넥터 디렉터리에서 Fireflies 검색 → Connect** — Fireflies는 **공식 Claude MCP 디렉터리**에 등재되어 있습니다. 목록에서 **Fireflies**를 찾아 Connect를 누릅니다.
3. **③ Fireflies 계정 로그인 → 권한 허용** — Google 또는 Microsoft 계정으로 OAuth 로그인한 뒤 권한을 허용합니다. 로그인 화면에 뜨는 **Fred read / Fred write** 권한은 AskFred 세션 도구를 쓸 때 필요합니다. 읽기만 쓰고 싶으면 Fred write를 꺼 관리해도 됩니다.
4. **④ Claude에서 `+` → Connectors → Fireflies 켜기 → 요청** — 대화마다 `+` 아래에서 Fireflies 토글을 켜고 요청합니다. 새 대화에서 안 보이면 새 대화를 열어 다시 켭니다.

**수동 연결도 있습니다.** 디렉터리에서 연결하지 않고 **커스텀 커넥터(Add custom connector)** 로 붙이려면 Fireflies MCP 서버 주소 **`https://api.fireflies.ai/mcp`** 를 넣으면 됩니다. 인증은 OAuth(Google·Microsoft) 또는 Fireflies **API 키**(설정 → Developer Settings)를 씁니다. Fireflies MCP 서버는 **Streamable HTTP**만 지원하므로, 예전 SSE 방식(`--transport sse-only`)을 쓰면 405·410 오류가 날 수 있습니다.

**플랜 주의.** Fireflies의 Claude 연결 안내에는 **"유료 Claude 플랜(Pro·Team·Enterprise)"이 필요하다**고 적혀 있습니다. Anthropic 도움말은 웹 커넥터가 모든 사용자에게 제공된다고 안내하지만, Fireflies처럼 서비스가 정한 조건이 있는 경우는 Fireflies 쪽 안내를 따르는 것이 안전합니다. Claude **Team·Enterprise** 플랜에서는 관리자(Owner)가 먼저 조직에 Fireflies 커넥터를 허용해야 할 수 있습니다.

> **연결은 "출입증"입니다.** Claude는 연결한 Fireflies 계정의 권한을 그대로 물려받습니다. Fireflies 문서는 "**자기 계정의 회의만** 접근할 수 있다"고 적습니다. 다시 말해 **내가 참석했거나 접근 권한이 있는 회의록만** 조회됩니다. 다른 사람의 회의는 Claude도 못 봅니다.

Fireflies 도움말에 따르면, MCP로 주고받은 데이터는 Fireflies가 아니라 **Anthropic의 약관**에 따라 처리됩니다. Fireflies 쪽은 "한 번 Fireflies 밖으로 나간 데이터의 삭제·보관·학습 여부를 보장할 수 없다"고 명시하니, 외부 AI로 보내면 안 되는 회의는 연결 범위를 따로 관리하세요.

![슬라이드 4 — Fireflies 커넥터 연결 4단계](assets/posts/claude-fireflies-connector-wrapup/slide-04.jpg)

## 4. Fireflies MCP 도구 — 무엇을 읽고 쓸 수 있나

Fireflies API 문서의 MCP 도구 목록(2026년 12월)을 보면, **읽기 도구**와 **쓰기 도구**가 함께 있습니다.

| 할 수 있는 일 | 대표 도구 | 내용 |
| --- | --- | --- |
| **회의 목록·검색** | `fireflies_get_transcripts`, `fireflies_search` | 날짜·키워드·참석자로 회의를 찾는다 |
| **전사본 읽기** | `fireflies_get_transcript` | 화자·타임스탬프가 붙은 문장을 가져온다 |
| **요약 읽기** | `fireflies_get_summary` | 개요·키워드·액션 아이템을 가져온다 |
| **진행 중 회의** | `fireflies_get_active_meetings` | 현재 진행 중인 회의 목록을 본다 |
| **분석** | `fireflies_get_analytics` | 회의 수·발언 지표 등 |
| **공유** | `fireflies_share_meeting`, `fireflies_revoke_meeting_access` | 회의를 메일로 공유하거나 회수한다 |
| **제목·공개 범위** | `fireflies_update_meeting_title`, `fireflies_update_meeting_privacy` | 회의 제목·공개 범위를 바꾼다 |
| **이동·클립** | `fireflies_move_meeting`, `fireflies_create_soundbite` | 채널로 옮기고 클립을 만든다 |
| **Fred** | `fred_session_` 계열 | AskFred에게 회의를 물어본다 |

**쓰기 도구는 내 계정으로 실행됩니다.** 회의 공유·공개 범위 변경은 되돌리기 어려울 수 있으니, 커넥터 페이지의 **Tool permissions**에서 쓰기 도구를 **Needs approval**(승인 필요)로 두고 확인을 거쳐 쓰세요. 처음에는 `Manual` + `Allow once`를 권합니다. 도구 목록과 사용 가능 여부는 **클라이언트·Fireflies 플랜·권한**에 따라 달라지고, `fireflies_search`·`fireflies_fetch`는 실험(Experimental) 도구입니다.

![슬라이드 5 — Fireflies MCP 도구](assets/posts/claude-fireflies-connector-wrapup/slide-05.jpg)

## 5. 실전 ① — 긴 1~2시간 회의 전사본 → 핵심 요약·화자 구분·결정 사항·시간순 정리

첫 번째 활용은 **긴 회의 전사본을 정리하는 것**입니다. 1~2시간짜리 회의도 전사본은 수만 자입니다. Claude가 이 텍스트를 읽고 **핵심 요약 · 화자 구분 · 결정 사항 · 시간순 진행**으로 구조화합니다.

```text
어제 ○○ 주민센터 프로젝트 미팅 회의록을 Fireflies에서 가져와
핵심 요약 · 화자별 발언 · 결정 사항 · 시간순 진행으로 정리해 줘.
근거가 된 문장에는 타임스탬프를 붙여 줘.
```

- **화자 구분** — 전사본의 화자 라벨을 그대로 살려 "누가 무슨 말을 했는지"를 남깁니다.
- **결정 사항** — "결정됐다"고 말한 것만 따로 모읍니다.
- **시간순 정리** — 논의가 어떻게 흘렀는지 타임스탬프와 함께 다시 꺼내 볼 수 있습니다.
- **대조** — 요약과 결정 사항은 **원문 전사본과 한 번 대조**합니다. AI가 지어내지 않게 "근거 문장을 함께"라고 붙입니다.

> **팁 — "어제 ○○ 미팅"처럼 회의를 이름으로 부르게 하세요.** Fireflies에 회의 제목이 `○○ 주민센터 미팅`처럼 남아 있으면 찾기가 쉽습니다. 이름이 애매하면 `fireflies_get_transcripts`로 날짜 범위를 정해 찾게 합니다.

![슬라이드 6 — 실전 ① 긴 회의 전사본 정리](assets/posts/claude-fireflies-connector-wrapup/slide-06.jpg)

## 6. 실전 ② — 설계팀·클라이언트 요청사항, 크리틱·대표님 피드백 → 체크리스트·액션 아이템

두 번째 활용은 **요청사항과 피드백을 체크리스트·액션 아이템으로 뽑는 것**입니다. 설계팀·클라이언트의 요청사항, 현상관리·크리틱·대표님 피드백은 회의에서 "말로만" 지나가기 쉽습니다. 전사본에서 그 부분만 뽑아 **누가·무엇을·언제까지** 할지 정리합니다.

```text
이 회의 전사본에서 설계팀·클라이언트 요청사항과
현상관리·크리틱·대표님 피드백을 뽑아
담당자 · 할 일 · 마감일이 있는 체크리스트로 만들어 줘.
각 항목에 발언 근거와 타임스탬프를 함께 적어 줘.
```

- **요청사항** — 클라이언트가 "이렇게 해 달라"고 한 것.
- **피드백** — 크리틱·현상관리·대표님이 지적한 것.
- **액션 아이템** — 할 일·담당자·마감일이 붙은 체크리스트. 마감일이 회의에서 안 정해졌으면 "미정"으로 두고 내가 채웁니다. AI가 날짜를 지어내지 않게 합니다.

![슬라이드 7 — 실전 ② 체크리스트·액션 아이템](assets/posts/claude-fireflies-connector-wrapup/slide-07.jpg)

## 7. 실전 ③ — Fireflies × Notion: 복사·붙여넣기 제로

세 번째 활용은 **Fireflies와 Notion을 함께 쓰는 것**입니다. [⑭편](/posts/claude-notion-knowledge-agent/)에서 Notion 커넥터를 연결해 두었으니, 이제 **전사본이 회의록 페이지와 액션 아이템 DB까지 알아서 이어집니다.**

**흐름**: 화상회의 자동 녹음 → Fireflies 전사·요약 → Claude가 회의록 구조로 정리 → **Notion 회의록 페이지에 기록** → **액션 아이템을 Notion DB에 추가**.

```text
이 회의의 액션 아이템을 Notion ○○ 프로젝트 DB에
할 일 · 담당자 · 마감일로 추가하고,
회의록 링크를 함께 붙여 줘.

회의록은 ○○ 회의록 페이지에
"요약 · 화자별 발언 · 결정 사항 · 체크리스트" 순서로 정리해 줘.
```

**중간에 복사·붙여넣기가 0번입니다.** Fireflies에서 전사본을 복사해 와서 Claude에 붙이고, 결과를 다시 Notion에 붙이는 일을 하지 않습니다. Claude가 **Fireflies 커넥터로 읽고 → 정리하고 → Notion 커넥터로 씁니다.** 지난 회의록을 물어볼 때도 같습니다. "지난주 ○○ 미팅에서 결정된 게 뭐였지?" 하고 물으면 Fireflies와 Notion을 오가며 답을 찾습니다.

![슬라이드 8 — Fireflies + Notion](assets/posts/claude-fireflies-connector-wrapup/slide-08.jpg)

![화상회의 녹음 → Fireflies 전사 → Claude 정리 → Notion 기록 파이프라인과 사전 동의](assets/posts/claude-fireflies-connector-wrapup/fireflies-notion-pipeline.png)

## 8. 한국 법적 주의사항 — 통신비밀보호법 제3조·제14조를 정확히

회의 녹음은 편의보다 **법과 동의**가 먼저입니다. 통신비밀보호법 조문을 정확히 읽어 보겠습니다. (시행 2026년 10월 2일, 법률 제21989호 기준)

> **통신비밀보호법 제3조(통신 및 대화비밀의 보호) 제1항**
> 누구든지 이 법과 「형사소송법」, 「고위공직자범죄수사처 설치 및 운영에 관한 법률」, 「특별검사의 임명 등에 관한 법률」, 「군사법원법」에 따르지 아니하고는 우편물의 검열·전기통신의 감청 또는 통신사실확인자료의 제공을 하거나 **공개되지 아니한 타인간의 대화를 녹음 또는 청취하지 못한다.**

> **제14조(타인의 대화비밀 침해금지) 제1항**
> 누구든지 **공개되지 아니한 타인간의 대화를 녹음하거나 전자장치 또는 기계적 수단을 이용하여 청취할 수 없다.**

**여기서 "타인간의 대화"가 핵심입니다.** 이 조문이 금지하는 것은 **내가 참여하지 않은 제3자 사이의 대화**를 엿듣거나 녹음하는 것입니다. 대법원도 "대화에 원래부터 참여하지 않는 제3자가 그 대화를 녹음·청취해서는 안 된다는 취지"로 해석해 왔습니다(대법원 2006. 10. 12. 선고 2006도4981 등). 즉 **내가 당사자로 참여한 회의를 녹음하는 것**은 이 조문이 직접 금지하는 대상이 아닙니다. 위반하면 제16조 제1항에 따라 **1년 이상 10년 이하의 징역과 5년 이하의 자격정지**에 처해질 수 있습니다.

**그런데도 사전 고지·동의를 받아야 하는 이유.**

- **업무 윤리** — 녹음 사실을 숨기고 회의하면 신뢰 문제가 됩니다. Fireflies 봇은 참가자 목록에 **드러나게** 들어갑니다.
- **보안·비밀유지** — 고객사·발주처와 비밀유지 약정(NDA)이 있으면 녹음·외부 전송이 제한될 수 있습니다.
- **해외 법규** — 미국 일부 주처럼 **모든 참석자의 동의**를 요구하는 곳도 있고, EU는 GDPR로 대화 내용을 개인정보로 다룹니다. 해외 참석자가 있는 회의는 더 조심합니다.
- **민사 분쟁 예방** — 나중에 "동의한 적 없다"는 말이 나오지 않게.
- **증거** — 위법한 녹음은 재판·징계에서 증거로 쓰이지 못할 수 있습니다(제4조, 제14조 제2항에서 준용).

**Fireflies가 제공하는 동의 장치.**

| 장치 | 내용 |
| --- | --- |
| **1시간 전 안내 메일** | 회의 1시간 전 참석자에게 녹음 안내 메일. 거절 링크를 누르면 봇이 들어오지 않는다 |
| **회의 채팅 고정 안내** | 봇이 들어오면 채팅에 "녹음·노트 시작" 안내가 고정된다 |
| **봇 숨김 불가** | 봇은 참가자 목록에 `Fireflies.ai Notetaker`로 보이고 숨길 수 없다 |
| **채팅 명령** | `/ff pause`(일시정지) · `/ff resume`(재개) · `/ff leave`(나가기) |
| **Zoom 동의 팝업** | Zoom 설정에 따라 참석자가 승인해야 봇이 들어온다 |
| **모바일 앱·Chrome 확장** | 대면 회의(모바일 앱)·Google Meet(Chrome 확장)는 봇 없이 녹음되므로, 고지·동의는 사람이 직접 챙긴다 |

**실무 원칙 5가지.**

1. **회의 전에 고지한다** — "회의록 정리를 위해 녹음·전사합니다. 괜찮으세요?"
2. **동의하지 않으면 녹음하지 않는다** — 한 사람이라도 꺼리면 `/ff leave`로 봇을 내보내거나 녹음을 끈다.
3. **민감한 구간은 일시정지** — 개인 신상·금액 협상·비밀 사안은 `/ff pause`.
4. **보관 주기와 범위를 정한다** — 저장 한도(Free 400분/팀)와 사내 규정을 확인한다.
5. **사내 규정·발주처 계약을 먼저 확인한다** — 고객사 회의는 그 회사 규정이 우선이다.

> **이 절은 일반 정보이며 법률 자문이 아닙니다.** 실제 분쟁이 걱정되면 변호사·개인정보보호 책임자에게 확인하세요.

![슬라이드 9 — 한국 법적 주의사항](assets/posts/claude-fireflies-connector-wrapup/slide-09.jpg)

## 9. 커넥터 4종 총정리 — ⑪~⑮편 마무리

⑪편에서 개념을 잡고 ⑫~⑮편에서 하나씩 연결해 본 커넥터 4종을 한눈에 비교합니다.

| 커넥터 | 하는 일 | 무료 기준 | 강점 | 주의점 |
| --- | --- | --- | --- | --- |
| **Gmail** (⑫) | 검색·읽기, 초안·답장, 라벨·분류 | Claude 웹 커넥터는 모든 사용자 | 아침 브리핑·자연어 메일 검색·초안 | **발송은 초안 확인 뒤 직접** — 자동 발송은 하지 않는다 |
| **Canva** (⑬) | 포스터·발표자료 초안, 편집·내보내기 | Canva Free도 연결 가능. 리사이즈·브랜드 키트는 Pro | 디자인을 편집 가능한 초안으로 | 섬세한 타이포그래피·조감도 삽입은 한계 |
| **Notion** (⑭) | 회의록·프로젝트 DB·리서치 기록 | Notion MCP는 무료 포함. 노트테이커는 Business+ | 기록을 살아 있는 DB로 | 페이지·DB 이름과 속성을 정확히 |
| **Fireflies** (⑮) | 화상회의 녹음·전사, 요약·액션 아이템 | Free: 기본 3건(설정 시 무제한)·저장 400분/팀. Pro: 무제한 AI 요약 | 내가 참석한 회의만, 전사본→체크리스트→Notion DB | **녹음 전 사전 동의** |

그 밖에 **Google Calendar**(오늘 일정), **GitHub**(저장소·이슈·PR), **Slack**·**Microsoft 365** 등도 같은 방식으로 연결합니다. 다만 ⑪편에서 말했듯 **전부 연결할 필요는 없습니다.** 내 업무에서 반복되는 병목 하나에 하나씩 붙이는 게 좋습니다.

### 연결 테스트 시나리오 — 두 개만 해 봐도 감이 잡힌다

| 시나리오 | 흐름 |
| --- | --- |
| **① Gmail ↔ Notion 양방향 연계** | Gmail에서 지난주 ○○ 관련 메일·첨부 검색 → Notion ○○ 회의록 페이지에 요약 기록 → 그 내용으로 Gmail 후속 메일 초안 |
| **② 매일 오전 9시 브리핑 예약 작업** | Gmail·Calendar에서 오늘 일정 + 급한 메일 3건을 읽어 → Notion 일일 브리핑 페이지에 기록 (매일 오전 9시) |

```text
① "지난주 ○○ 프로젝트 관련 메일과 첨부를 Gmail에서 찾아 요약하고,
   ○○ 회의록 페이지에 정리한 다음, 후속 답장 초안을 만들어 줘. 보내지는 마."

② "매일 오전 9시에 오늘 일정과 급한 메일 3건을 요약해서
   ○○ 일일 브리핑 페이지에 기록해 줘."
```

![슬라이드 10 — 커넥터 4종 총정리](assets/posts/claude-fireflies-connector-wrapup/slide-10.jpg)

![커넥터 4종 총정리와 연결 테스트, 다음 장 예고](assets/posts/claude-fireflies-connector-wrapup/connectors-4-summary.png)

## 10. 연결 테스트·트러블슈팅·보안·비용 체크리스트

**트러블슈팅 — 안 될 때 이 순서로 봅니다.**

- **커넥터가 켜져 있나** — 대화 입력창 `+` → Connectors에서 그 커넥터 **토글이 ON**인지 확인합니다.
- **도구 권한이 막혀 있나** — 커넥터 페이지 → Tool permissions에서 **Blocked**로 되어 있지 않은지, **Needs approval**면 승인이 떴는지 봅니다.
- **회사 계정(관리자 차단)** — Microsoft 365 같은 회사 계정은 **관리자가 연동을 막을 수 있습니다**. Claude Team·Enterprise는 Owner가, Fireflies 쪽도 관리자 설정이 필요할 수 있습니다.
- **Fireflies에 회의가 없나** — 봇이 캘린더에 초대됐는지, Auto-join이 켜져 있는지, 참석자가 녹음 승인을 거절하지 않았는지, 저장 한도를 넘지 않았는지 확인합니다.
- **도구 목록이 다르다** — 클라이언트·Fireflies 플랜·권한에 따라 달라집니다. 없는 도구는 계획이 당신 클라이언트에 아직 열리지 않은 것입니다.

**예약 작업의 제약 — "PC를 켜 둬야 한다"는 절반만 맞습니다.**

- Claude Cowork의 **예약 작업(Scheduled tasks)** 은 유료 플랜(Pro·Max·Ultra·Team·Enterprise)에서 제공됩니다.
- **2026년 10월 6일 이후**, Pro·Max·Ultra의 새 Cowork 작업은 **클라우드에서 실행**되어 **컴퓨터가 꺼져 있거나 데스크톱 앱이 닫혀 있어도** 정해진 시각에 돌아갑니다.
- 다만 **로컬 폴더를 쓰거나 `Require this computer`를 켠 작업**, **로컬 커넥터(데스크톱 확장)** 를 쓰는 작업은 **컴퓨터가 깨어 있고 Claude 데스크톱 앱이 열려 있어야** 합니다.
- 그래서 "매일 오전 9시 브리핑"처럼 **클라우드 커넥터만 쓰는 작업**은 PC를 켜 둘 필요가 없습니다. 로컬 파일까지 다루게 하려면 PC를 켜 두거나, 상시 켜져 있는 **클라우드·모바일 AI 비서(피클 AI 등)** 에 맡기는 방법도 있습니다.

**보안·비용 체크리스트.**

- □ **초안 확인 후 직접 발송** — Gmail 초안은 사람이 읽고 보냅니다. 자동 발송은 만들지 않습니다.
- □ **녹음 전 사전 동의** — Fireflies 봇 입장 전에 고지하고, 꺼리면 봇을 뺍니다.
- □ **예약 작업은 토큰·사용량이 는다** — 매일 도는 작업은 컨텍스트를 꽤 씁니다. Pro 이상을 권합니다.
- □ **안 쓰는 커넥터는 정기 해제** — 커넥터 페이지에서 **Disconnect**(연결 해제) 또는 **Remove**. 연결을 끊어도 그 서비스 계정이 삭제되지는 않습니다.
- □ **쓰기 도구는 Needs approval** — 공유·수정·발송 계열은 승인을 거칩니다.
- □ **개인정보** — 전사본에 개인 이름·연락처·금액이 들어가면 Claude·Notion에 남기기 전에 비식별(○○)을 합니다.

> **태도 한 줄 — "GitHub든 뭐든 직접 눌러 보고 '아, 이런 게 있구나'를 쌓아야 거부감이 사라진다."**

![슬라이드 11 — 연결 테스트·트러블슈팅·보안 체크리스트](assets/posts/claude-fireflies-connector-wrapup/slide-11.jpg)

## 11. 다음 장 예고 — ⑯편 스킬(Skill)·마크다운(Markdown)

이번 편까지 커넥터 4종을 다 연결했습니다. 그런데 매번 "이렇게 정리해 줘, 저렇게 써 줘" 하고 **길게 지시하기가 번거롭습니다.**

그래서 다음 **⑯편**은 **스킬(Skill)과 마크다운(Markdown)** 입니다. **"이메일 정리해"** 한 마디로 **늘 같은 스타일·품질**이 나오게 하는 방법으로 넘어갑니다. 지금처럼 프롬프트를 매번 베껴 붙여넣는 대신, 일하는 방법을 문서로 적어 두고 재사용하는 단계입니다.

![슬라이드 12 — 다음 장 예고 ⑯편 스킬·마크다운](assets/posts/claude-fireflies-connector-wrapup/slide-12.jpg)

## 12. 체크리스트 & 주의사항

### Fireflies 연동 사용 전 체크리스트

- □ **Fireflies 계정**을 만들었는가? (Google 또는 Microsoft 계정)
- □ 회의 언어를 **한국어** 또는 Auto-detect로 바꿨는가? (기본은 English)
- □ Claude에서 `+` → Connectors의 **Fireflies 토글**을 켰는가?
- □ 유료 Claude 플랜 조건을 확인했는가? (Fireflies 안내 기준 Pro·Team·Enterprise)
- □ **사전 고지·동의** 절차를 정했는가? (1시간 전 메일·채팅 안내·동의 없으면 뺀다)
- □ 회의록·액션 아이템을 어느 **Notion 페이지·DB**에 저장할지 정했는가?
- □ **쓰기 도구**를 Needs approval로 두었는가?
- □ 개인 이름·연락처·금액은 **○○로 비식별**했는가?
- □ 안 쓰면 **Disconnect** 하기로 했는가?

### 주의사항 · 확인 기준

- **확인 시점**: Fireflies 요금·기능·동의 절차는 2026-12-23 기준 Fireflies 공식 요금 페이지·Knowledge Base·API 문서에서, Claude 연결·예약 작업은 Anthropic Claude Help Center·Claude Docs에서, 법령은 국가법령정보센터 통신비밀보호법(시행 2026-10-02)에서 확인했습니다.
- **Fireflies 요금(2026-12-23, US 달러, 좌석당)**: Free $0 · Pro 연 $10/월 $18 · Business 연 $19/월 $29 · Enterprise 연 $39(연간만). AI 크레딧은 가입 시 1회성(Free·Pro 20, Business 30, Enterprise 50). 가격은 바뀔 수 있습니다.
- **Free 플랜 전사**: 2026-09-01 이후 가입자는 기본 전사 3건. Auto-join `All meetings with web-conf link` + 요약 메일 `Everyone on the invite`를 모두 켜면 공유 봇 회의·Chrome 확장·모바일 앱 전사가 무제한. 저장 400분/팀, 회의당 2시간.
- **MCP**: Fireflies MCP 주소는 `https://api.fireflies.ai/mcp`(Streamable HTTP·OAuth). 도구 목록은 클라이언트·플랜·권한에 따라 달라지며, `fireflies_search`·`fireflies_fetch`는 실험 도구입니다. **자기 계정의 회의만** 접근됩니다.
- **법령**: 통신비밀보호법 제3조 제1항·제14조 제1항은 "공개되지 아니한 **타인간의** 대화" 녹음·청취를 금지합니다. 내가 당사자로 참여한 회의의 녹음은 직접 금지 대상이 아니지만, 업무 윤리·보안·해외 법규·분쟁 예방을 위해 **사전 고지·동의**를 받으세요. 이 글은 법률 자문이 아닙니다.
- **예약 작업**: 클라우드 실행 작업은 PC가 꺼져 있어도 됩니다. 로컬 폴더·로컬 커넥터·`Require this computer` 작업만 PC와 데스크톱 앱이 켜져 있어야 합니다.
- **개인정보**: 이 글에는 개인 이름·이메일 주소·사업명·상세 지번을 넣지 않았습니다. 예시는 모두 비식별 일반 사례입니다.

## 13. 마무리

- **⑮편의 한 줄**: **"회의는 봇이 들어가 녹음·전사하고, 정리는 Claude가 한다."**
- **연결 4단계**: `+` → Connectors → Manage connectors → `+` → Fireflies 검색 → Connect → Fireflies 로그인·권한 허용 → 대화에서 Fireflies 켜기.
- **요금**: Free(조건부 무제한 전사·저장 400분)로 시작 → 매일 회의록·무제한 AI 요약이면 **Pro(연 $10/좌석/월)**.
- **실전 3가지**: ① 긴 회의 전사본 → 핵심 요약·화자 구분·결정 사항·시간순 ② 요청사항·피드백 → 체크리스트·액션 아이템 ③ Fireflies × Notion — 복사·붙여넣기 제로.
- **법**: 통신비밀보호법 제3조·제14조는 "타인간의 대화"를 금지한다. 내가 참여한 회의라도 **사전 고지·동의**가 원칙, 꺼리면 `/ff leave`.
- **커넥터 4종**: Gmail(⑫)·Canva(⑬)·Notion(⑭)·Fireflies(⑮). 전부 연결하지 말고, 반복되는 병목 하나에 하나씩.
- **태도**: **"GitHub든 뭐든 직접 눌러 보고 '아, 이런 게 있구나'를 쌓아야 거부감이 사라진다."**
- **다음 편 예고** — ⑯편 **스킬(Skill)·마크다운(Markdown)**: "이메일 정리해" 한 마디로 늘 같은 스타일·품질이 나오게.

## 14. 참고 출처

- Fireflies — Pricing & Plans (2026-12-23 확인): <https://fireflies.ai/pricing>
- Fireflies Knowledge Base — Understanding Fireflies Billing: Terms, Plans & AI Credits: <https://guide.fireflies.ai/articles/9606045468-fireflies-billing-terms>
- Fireflies Knowledge Base — Learn About Fireflies Free Plan Features: <https://guide.fireflies.ai/articles/6176608577-learn-about-fireflies-free-plan-features>
- Fireflies Knowledge Base — Unlock Unlimited Transcriptions on the Fireflies Free Plan: <https://guide.fireflies.ai/articles/8632872350-unlock-unlimited-transcriptions-on-the-fireflies-free-plan>
- Fireflies Knowledge Base — Learn about storage, and rate limits: <https://guide.fireflies.ai/articles/2631950139-learn-about-transcription-credits-storage-and-rate-limits-for-meetings>
- Fireflies Knowledge Base — Learn about Fireflies supported languages: <https://guide.fireflies.ai/articles/2973706448-learn-about-fireflies-supported-languages>
- Fireflies Knowledge Base — Fireflies MCP Connectors for ChatGPT & Claude: <https://guide.fireflies.ai/articles/8272956938-learn-about-the-fireflies-mcp-server-model-context-protocol>
- Fireflies Knowledge Base — Fireflies MCP Server: Connect Your AI Tools Directly to Your Meeting Data: <https://guide.fireflies.ai/articles/3039542843-learn-about-fireflies-mcp-server-connect-your-ai-tool>
- Fireflies Knowledge Base — Recording Consent and Meeting Compliance: Opt-In, Opt-Out, and Controls: <https://guide.fireflies.ai/articles/7003995379-Recording+Consent+and+Meeting+Compliance+in+Fireflies%3A+Opt-In%2C+Opt-Out%2C+and+Controls>
- Fireflies Knowledge Base — How Fireflies joins and records your meetings — FAQs: <https://guide.fireflies.ai/articles/9554534786-how-fireflies-joins-and-records-your-meetings-faqs>
- Fireflies API Docs — MCP Server Configuration: <https://docs.fireflies.ai/getting-started/mcp-configuration>
- Fireflies API Docs — MCP Tools: <https://docs.fireflies.ai/mcp-tools/overview>
- Fireflies Blog — Fireflies + Claude: Connect Your Meetings to Claude: <https://fireflies.ai/blog/fireflies-claude>
- Claude Help Center — Use connectors to extend Claude's capabilities: <https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities>
- Claude Help Center — Schedule recurring tasks in Claude Cowork: <https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork>
- Claude Docs — Get started with connectors: <https://claude.com/docs/connectors/getting-started>
- Claude Docs — Scheduled tasks: <https://claude.com/docs/cowork/scheduled-tasks>
- 국가법령정보센터 — 통신비밀보호법 제3조(통신 및 대화비밀의 보호): <https://law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1024694309>
- 국가법령정보센터 — 통신비밀보호법 제14조(타인의 대화비밀 침해금지): <https://law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1028764483>
- 국가법령정보센터 — 통신비밀보호법 제16조(벌칙): <https://law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1028764417>

> 이 글의 슬라이드 12장은 제미나이 노트북(Gemini Notebook) 발표자 슬라이드로 만들었습니다. 도해 2장(화상회의→Fireflies→Claude→Notion 파이프라인, 커넥터 4종 총정리)은 공식 문서와 실무 사례를 바탕으로 직접 그린 설명용 모식도입니다.
