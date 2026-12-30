---
title: [클로드랑 친해지기 ⑮] Fireflies 연동과 커넥터 총정리 — 회의 녹음·전사·액션 아이템 자동화와 스킬 예고
date: 2026-12-23
category: AI·자동화
sub_category: 클로드랑 친해지기
tags: 클로드, Claude, Fireflies, 파이어플라이즈, Fireflies커넥터, 회의록, 전사, Transcription, 회의녹음, 액션아이템, Notion, Gmail, Canva, 커넥터, MCP, 통신비밀보호법, 녹음동의, 예약작업, 스킬, 마크다운, 업무자동화, AI에이전트
summary: 회의가 끝났다. 무엇을 정했는지 벌써 흐릿하다. 회의에 봇이 들어와 받아 적고, Claude가 할 일을 뽑는다. Fireflies를 이어 보고, 지금까지 이은 네 가지를 한 표에 모았다. 녹음하기 전에 꼭 물어볼 것도 적었다.
cover: assets/posts/claude-fireflies-connector-wrapup/cover.jpg
cover_alt: 클로드랑 친해지기 ⑮ — Fireflies 연동과 커넥터 총정리
slug: claude-fireflies-connector-wrapup
order: 41
---

회의를 한다. 받아 적으면 말을 놓친다. 말을 들으면 받아 적지 못한다. 끝나고 녹음을 처음부터 다시 듣는다. 누가 무엇을 하기로 했더라. 받아쓰기를 누가 대신 해 줄 수 없을까.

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
- [⑭편](/posts/claude-notion-knowledge-agent/): Notion에 회의록·프로젝트 표·찾은 자료 적기

이번 **⑮편**에서는 회의록을 맡을 **Fireflies(파이어플라이즈)** 를 잇는다. 그리고 ⑪~⑮편에서 이은 **커넥터 4종(Gmail·Canva·Notion·Fireflies)** 을 한 표에 모은다. 커넥터는 Claude를 다른 프로그램과 이어 주는 선이다. 끝에는 다음 **⑯편 스킬(Skill)·마크다운(Markdown)** 이야기를 조금 한다.

> **확인 기준 안내.** 이 글은 Fireflies 공식 요금 페이지(`fireflies.ai/pricing`), Fireflies Knowledge Base·API 문서, Anthropic Claude Help Center·Claude Docs, 국가법령정보센터 통신비밀보호법 조문을 **2026년 12월 23일** 기준으로 확인해 정리했다. 요금과 화면 구성은 바뀔 수 있으니 가입·결제 전에 공식 페이지를 한 번 더 확인하면 된다. 개인 이름·이메일 주소·사업명·지번은 쓰지 않았고, 예시는 모두 비식별(○○)이다. 화면 캡처 대신 설명용 도해 2장과 노트북 발표자 슬라이드 12장으로 구성했다.

![슬라이드 1 — 클로드랑 친해지기 ⑮](assets/posts/claude-fireflies-connector-wrapup/slide-01.jpg)

오른쪽 그림의 가운데가 Claude다. 네 귀퉁이에 메일, 디자인, 기록, 회의가 하나씩 이어져 있다. 이번에 붙이는 것은 오른쪽 아래 Fireflies다.

## 1. 왜 Fireflies.ai가 필요한가 — 메모를 못 하는 회의

회의가 끝나면 머릿속은 가득하다. 그런데 막상 쓰려면 생각나지 않는다. 받아 적으면 회의를 못 듣는다. [⑭편](/posts/claude-notion-knowledge-agent/)에서 본 **Notion 노트테이커(Notetaker)** 가 받아 적어 준다. 하지만 **Business 이상** 요금을 내야 한다. 노션을 무료나 플러스로 쓰는 사무소에는 부담이다.

그래서 이번에는 **Fireflies.ai**를 쓴다. Zoom·Google Meet·Microsoft Teams 화상회의에 **Fireflies.ai Notetaker**라는 봇이 손님처럼 들어온다. **저절로 녹음하고 글로 받아쓴다.** 누가 말했는지, 몇 분에 말했는지도 붙는다. Claude는 그 글을 읽고 줄이고 할 일을 뽑는다.

**전사(Transcription)는 무엇일까.** **받아쓰기**다. 말한 것을 글로 옮겨 적는 일이다. 컴퓨터가 말을 알아듣는 솜씨(STT)가 많이 좋아졌다. 1~2시간 회의도 글로 남길 수 있다.

| | Fireflies 없이 | Fireflies + Claude |
| --- | --- | --- |
| 회의 중 | 메모하느라 회의에 집중이 어렵다 | 그냥 회의만 하면 된다 — 봇이 녹음·전사 |
| 회의 직후 | 기억을 더듬어 정리 | 전사본·요약·액션 아이템이 이미 준비 |
| 회의록 | 손으로 옮겨 적는다 | "어제 ○○ 미팅 요약해 줘" 한 마디 |
| 후속 일 | 누가 뭘 하기로 했는지 잊는다 | 담당자·마감일 체크리스트 → Notion DB |
| 비용 | 무료 | Free로 시작, 필요하면 Pro |

**돈이 들지 않는 방법도 있다.** 갤럭시 기본 녹음, 휴대폰 녹음 앱, 손으로 쓰는 메모다. Fireflies는 **스스로 회의에 들어가고, 받아쓰고, 말한 사람을 나누고, 찾아 주고, Claude와 이어진다.** 어쩌다 하는 회의라면 무료로 충분하다. 매주 회의록이 쌓인다면 Fireflies가 편하다.

> **한 줄 요지 — "회의는 봇이 들어가 녹음·전사하고, 정리는 Claude가 한다."**

![슬라이드 2 — 왜 Fireflies.ai인가](assets/posts/claude-fireflies-connector-wrapup/slide-02.jpg)

왼쪽에는 손으로 쓴 수첩이 있다. 오른쪽에는 로봇이 회의에 들어가 있다. 로봇이 받아쓴 글에는 시각과 말한 사람이 붙는다.

## 2. Fireflies 요금제 — 2026년 12월 공식 가격

**2026년 12월 23일**에 공식 요금 페이지(`fireflies.ai/pricing`)와 Fireflies 도움말에서 본 값이다. **미국 달러이고 좌석(seat)마다** 낸다. 좌석은 사람 한 명의 자리다. 한 명을 부르면 자리가 하나 는다.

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

**\*Free에서 "무제한 받아쓰기"가 되는 조건.** 2026년 9월 1일 뒤에 가입하면 3건까지 받아쓴다. 두 가지를 모두 켜면 더 열린다. **Auto-join을 `All meetings with web-conf link`로** 둔다. **요약 메일을 `Everyone on the invite`로** 둔다. 그러면 함께 쓰는 봇이 들어간 회의(shared bot meetings)·Chrome 확장·모바일 앱에서 끝없이 받아쓴다. 다른 것을 고르면 3건으로 돌아간다.

**표에 다 적지 못한 것이 있다.**

- **AI 크레딧은 팀이 함께 쓰고 한 번만 준다.** 크레딧은 AI를 쓰는 표 같은 것이다. Free 20, Pro 20, Business 30, Enterprise 50을 가입할 때 받는다. 더 사려면 **유료 요금제**여야 한다.
- **받아쓰기·요약·요약 메일에는 크레딧이 들지 않는다.** AskFred·AI Skills 같은 다른 AI 기능에 든다.
- **보관(storage)은 한 달치가 아니라 모두 합친 양이다.** Free 400분은 팀 전체가 쓰는 양이다. 7시간이 안 된다. 다 차면 오래된 회의를 지워야 한다.
- **한국어도 된다.** Fireflies가 알아듣는 **100개 이상 언어에 한국어(ko, ko-KR)** 가 있다. 다만 처음에는 **English (Global)** 로 맞춰져 있다. 설정에서 **한국어**나 **Auto-detect**로 바꾼다. 여러 말을 섞어 쓰는 **Multi-Language Mode**는 Business 이상이다.
- **가입은 Google이나 Microsoft(Outlook) 계정**으로만 한다. 아이디와 비밀번호를 새로 만들지 않는다.

**무엇으로 시작할까.**

| 이런 경우 | 추천 |
| --- | --- |
| 가끔 쓰는 회의록, 비용 없이 먼저 써 보고 싶다 | **Free** — 조건부 무제한 전사 + 저장 400분/팀 |
| 매일 회의록, 무제한 AI 요약, 액션 아이템 관리가 필요하다 | **Pro** — 연 $10/좌석/월 |
| 저장 무제한·팀 분석·다국어 회의가 필요하다 | Business |
| SSO·감사 로그·프라이빗 저장 등 보안 요건이 있다 | Enterprise |

![슬라이드 3 — Fireflies 요금제](assets/posts/claude-fireflies-connector-wrapup/slide-03.jpg)

요금 칸이 네 개다. 앞의 값은 1년 치로 낼 때, 뒤의 값은 다달이 낼 때다. 파란 칸이 Pro다. 어쩌다 쓰면 맨 왼쪽 무료로 시작한다.

## 3. Fireflies 커넥터 연결 4단계 — 그리고 "내 회의만" 원칙

⑪~⑭편과 순서가 같다. Claude 데스크톱 앱에서 한다.

1. **① 채팅창 아래 `+` → Connectors → Manage connectors**: 글 쓰는 칸 왼쪽 아래의 `+`를 누른다(`/`를 쳐도 된다). 왼쪽 메뉴의 `Plugins`(예전 `Customize`) → Connectors로 들어가도 된다.
2. **② Connectors 옆 `+` → Fireflies 찾기 → Connect**: Fireflies는 **Claude의 공식 목록(MCP 디렉터리)** 에 있다. MCP는 AI와 프로그램을 잇는 약속이다. **Fireflies**를 찾아 Connect를 누른다.
3. **③ Fireflies 로그인 → 허락하기**: Google이나 Microsoft 계정으로 들어가 허락한다. 비밀번호를 Claude에 주지 않고 그 서비스에서 허락하는 방법(OAuth)이다. **Fred read / Fred write**라는 칸이 보인다. AskFred에게 물어볼 때 쓴다. 읽기만 하려면 Fred write를 꺼도 된다.
4. **④ Claude에서 `+` → Connectors → Fireflies 켜기 → 시키기**: 대화마다 `+` 아래에서 Fireflies를 켠다. 보이지 않으면 새 대화를 열어 다시 켠다.

**주소를 직접 넣어 이을 수도 있다.** 목록 대신 **커스텀 커넥터(Add custom connector)** 를 고르고 **`https://api.fireflies.ai/mcp`** 를 넣는다. 로그인은 OAuth(Google·Microsoft)로 하거나 Fireflies **API 키**(설정 → Developer Settings)로 한다. API 키는 프로그램끼리 쓰는 비밀 열쇠다. 이 주소는 **Streamable HTTP**라는 방식만 받는다. 예전 SSE 방식(`--transport sse-only`)으로 이으면 405·410 오류가 날 수 있다.

**Claude 요금제도 본다.** Fireflies 안내에는 **"유료 Claude 플랜(Pro·Team·Enterprise)"이 필요하다**고 적혀 있다. 그런데 Claude를 만든 Anthropic의 도움말에는 웹 커넥터를 누구나 쓸 수 있다고 적혀 있다. 두 말이 다르면 Fireflies 쪽을 따르는 것이 안전하다. Claude **Team·Enterprise**를 쓰는 회사라면 관리자(Owner)가 먼저 허락해야 할 수도 있다.

> **연결은 "출입증"이다.** Claude는 연결한 Fireflies 계정의 권한을 그대로 물려받는다. Fireflies 문서는 "**자기 계정의 회의만** 접근할 수 있다"고 적는다. 다시 말해 **내가 참석했거나 접근 권한이 있는 회의록만** 조회된다. 다른 사람의 회의는 Claude도 못 본다.

Fireflies 도움말에는 이런 말도 있다. MCP로 주고받은 내용은 **Anthropic의 약관**에 따라 다룬다. Fireflies는 "한 번 Fireflies 밖으로 나간 데이터의 삭제·보관·학습 여부를 보장할 수 없다"고 밝힌다. 밖으로 나가면 안 되는 회의가 있다. 그런 회의는 잇지 않는다.

![슬라이드 4 — Fireflies 커넥터 연결 4단계](assets/posts/claude-fireflies-connector-wrapup/slide-04.jpg)

번호 1부터 4까지 왼쪽에서 오른쪽으로 간다. 들어가고, 찾고, 허락하고, 켠다. 아래의 주소는 직접 이을 때만 쓴다.

## 4. Fireflies MCP 도구 — 무엇을 읽고 쓸 수 있나

Fireflies 문서(2026년 12월)의 도구 목록을 보았다. 도구는 AI가 누를 수 있는 단추다. **읽는 단추**와 **바꾸는 단추**가 함께 있다.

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

**바꾸는 단추는 내 이름으로 눌린다.** 회의를 남에게 보내거나 볼 수 있는 사람을 바꾸면 되돌리기 어렵다. 커넥터 페이지의 **Tool permissions**에서 이 단추들을 **Needs approval**(물어보고 하기)로 둔다. 처음에는 `Manual` + `Allow once`가 좋다. 어떤 단추가 보이는지는 **쓰는 앱·Fireflies 요금제·허락한 것**에 따라 다르다. `fireflies_search`·`fireflies_fetch`는 아직 시험하는(Experimental) 단추다.

![슬라이드 5 — Fireflies MCP 도구](assets/posts/claude-fireflies-connector-wrapup/slide-05.jpg)

왼쪽 파란 칸은 읽기만 한다. 오른쪽 주황 칸은 무언가를 바꾼다. 주황 칸에는 허락을 받고 하라는 표시가 있다.

## 5. 실전 ① — 긴 1~2시간 회의 전사본 → 핵심 요약·화자 구분·결정 사항·시간순 정리

받아쓴 글에는 정해진 것과 그냥 해 본 말이 섞여 있다. 누가 언제까지 무엇을 할지도 따로 가려야 한다. AI가 줄인 글을 읽고, 회의록에 무엇을 남길지는 사람이 정한다.

첫 번째는 **긴 회의를 줄이는 일**이다. 1~2시간을 받아쓰면 수만 자다. Claude가 읽고 넷으로 나눈다. **중요한 것, 말한 사람, 정한 것, 시간 순서**다.

```text
어제 ○○ 주민센터 프로젝트 미팅 회의록을 Fireflies에서 가져와
핵심 요약 · 화자별 발언 · 결정 사항 · 시간순 진행으로 정리해 줘.
근거가 된 문장에는 타임스탬프를 붙여 줘.
```

- **말한 사람**: 받아쓴 글에 붙은 이름표를 그대로 둔다. 누가 무슨 말을 했는지 남는다.
- **정한 것**: "결정됐다"고 말한 것만 모은다.
- **시간 순서**: 이야기가 어떻게 흘렀는지 몇 분인지와 함께 본다.
- **맞춰 보기**: 줄인 글과 정한 것은 **받아쓴 원래 글과 한 번 견준다.** AI가 지어내지 않게 "근거 문장을 함께"라고 붙인다.

> **팁 — "어제 ○○ 미팅"처럼 회의를 이름으로 부르게 하면 된다.** Fireflies에 회의 제목이 `○○ 주민센터 미팅`처럼 남아 있으면 찾기가 쉽다. 이름이 애매하면 `fireflies_get_transcripts`로 날짜 범위를 정해 찾게 한다.

![슬라이드 6 — 실전 ① 긴 회의 전사본 정리](assets/posts/claude-fireflies-connector-wrapup/slide-06.jpg)

위가 시키는 말이고 아래가 받은 글이다. 줄마다 앞에 [14:22] 같은 시각이 있다. 그 시각으로 가서 정말 그렇게 말했는지 듣는다. 내용은 예시다.

## 6. 실전 ② — 설계팀·클라이언트 요청사항, 크리틱·대표님 피드백 → 체크리스트·액션 아이템

두 번째는 **부탁과 의견을 할 일로 바꾸는 일**이다. 설계팀과 클라이언트가 부탁한다. 현상관리와 크리틱에서 의견이 나온다. 나도 한마디 한다. 모두 말로만 지나가기 쉽다. 받아쓴 글에서 그 부분만 뽑는다. **누가·무엇을·언제까지** 할지 적는다. 크리틱은 설계안을 놓고 서로 의견을 주는 자리다.

```text
이 회의 전사본에서 설계팀·클라이언트 요청사항과
현상관리·크리틱·대표님 피드백을 뽑아
담당자 · 할 일 · 마감일이 있는 체크리스트로 만들어 줘.
각 항목에 발언 근거와 타임스탬프를 함께 적어 줘.
```

- **부탁받은 것**: 클라이언트가 "이렇게 해 달라"고 한 것이다.
- **의견**: 크리틱·현상관리·대표가 짚은 것이다.
- **할 일(액션 아이템)**: 할 일·맡은 사람·마감일이 붙은 목록이다. 회의에서 마감일을 정하지 않았으면 "미정"으로 두고 내가 채운다. AI가 날짜를 지어내지 않게 한다.

![슬라이드 7 — 실전 ② 체크리스트·액션 아이템](assets/posts/claude-fireflies-connector-wrapup/slide-07.jpg)

왼쪽에는 말로 한 의견 세 개가 흩어져 있다. 오른쪽에서는 네모 칸이 있는 할 일이 된다. 맡은 사람, 날짜, 근거가 붙었다. 날짜는 예시다.

## 7. 실전 ③ — Fireflies × Notion: 복사·붙여넣기 제로

세 번째는 **Fireflies와 Notion을 함께 쓰는 일**이다. [⑭편](/posts/claude-notion-knowledge-agent/)에서 Notion을 이어 두었다. 이제 **받아쓴 글이 회의록 페이지와 할 일 표까지 저절로 간다.**

**순서는 이렇다.** 화상회의를 녹음한다 → Fireflies가 받아쓰고 줄인다 → Claude가 회의록 모양으로 만든다 → **Notion 회의록 페이지에 적는다** → **할 일을 Notion 표(DB)에 넣는다.**

```text
이 회의의 액션 아이템을 Notion ○○ 프로젝트 DB에
할 일 · 담당자 · 마감일로 추가하고,
회의록 링크를 함께 붙여 줘.

회의록은 ○○ 회의록 페이지에
"요약 · 화자별 발언 · 결정 사항 · 체크리스트" 순서로 정리해 줘.
```

**복사해서 붙이는 일이 0번이다.** 받아쓴 글을 Claude에 옮기지 않는다. 나온 글을 Notion에 옮기지도 않는다. Claude가 **Fireflies에서 읽고 → 정리하고 → Notion에 쓴다.** 지난 회의도 물어볼 수 있다. "지난주 ○○ 미팅에서 결정된 게 뭐였지?" 하고 묻는다. 그러면 두 곳을 오가며 찾는다.

![슬라이드 8 — Fireflies + Notion](assets/posts/claude-fireflies-connector-wrapup/slide-08.jpg)

네 칸이 이어진다. 녹음, 받아쓰기, 정리, Notion에 넣기다. 칸과 칸 사이에 사람이 복사하는 자리가 없다.

![화상회의 녹음 → Fireflies 전사 → Claude 정리 → Notion 기록 파이프라인과 사전 동의](assets/posts/claude-fireflies-connector-wrapup/fireflies-notion-pipeline.png)

맨 윗줄은 앞 그림과 같은 네 칸이다. 그 바로 아래 붉은 칸을 본다. 녹음하기 전에 허락을 받으라는 말이다. 가운데에는 Notion에 어떤 모양으로 남는지가 있다.

## 8. 한국 법적 주의사항 — 통신비밀보호법 제3조·제14조를 정확히

녹음은 편하다. 그런데 **법과 허락**이 먼저다. 통신비밀보호법을 글자 그대로 읽어 본다. (시행 2026년 10월 2일, 법률 제21989호 기준)

> **통신비밀보호법 제3조(통신 및 대화비밀의 보호) 제1항**
> 누구든지 이 법과 「형사소송법」, 「고위공직자범죄수사처 설치 및 운영에 관한 법률」, 「특별검사의 임명 등에 관한 법률」, 「군사법원법」에 따르지 아니하고는 우편물의 검열·전기통신의 감청 또는 통신사실확인자료의 제공을 하거나 **공개되지 아니한 타인간의 대화를 녹음 또는 청취하지 못한다.**

> **제14조(타인의 대화비밀 침해금지) 제1항**
> 누구든지 **공개되지 아니한 타인간의 대화를 녹음하거나 전자장치 또는 기계적 수단을 이용하여 청취할 수 없다.**

**"타인간의 대화"가 무슨 뜻일까.** **내가 끼지 않은, 다른 사람끼리의 이야기**다. 그것을 몰래 듣거나 녹음하지 말라는 것이다. 대법원도 "대화에 원래부터 참여하지 않는 제3자가 그 대화를 녹음·청취해서는 안 된다는 취지"로 읽어 왔다(대법원 2006. 10. 12. 선고 2006도4981 등). 그러니 **내가 함께 이야기한 회의를 녹음하는 것**은 이 조문이 바로 막는 일이 아니다. 어기면 제16조 제1항에 따라 **1년 이상 10년 이하의 징역과 5년 이하의 자격정지**를 받을 수 있다.

**그래도 먼저 알리고 허락을 받는다. 왜 그럴까.**

- **서로 믿는 일이라서**: 녹음을 숨기면 믿음이 깨진다. Fireflies 봇은 참가자 목록에 **보이게** 들어간다.
- **비밀을 지켜야 해서**: 고객사나 발주처와 비밀을 지키기로 약속(NDA)했을 수 있다. 그러면 녹음하거나 밖으로 보내지 못할 수 있다.
- **나라마다 법이 달라서**: 미국의 몇몇 주는 **모든 참석자의 동의**를 받으라고 한다. EU는 GDPR이라는 법으로 대화도 개인정보로 본다. 외국에 있는 사람이 들어오면 더 조심한다.
- **나중에 다투지 않으려고**: "동의한 적 없다"는 말이 나오지 않게 한다.
- **증거가 못 될 수 있어서**: 법을 어긴 녹음은 재판·징계에서 증거로 쓰지 못할 수 있다(제4조, 제14조 제2항에서 준용).

**Fireflies에도 알리는 장치가 있다.**

| 장치 | 내용 |
| --- | --- |
| **1시간 전 안내 메일** | 회의 1시간 전 참석자에게 녹음 안내 메일. 거절 링크를 누르면 봇이 들어오지 않는다 |
| **회의 채팅 고정 안내** | 봇이 들어오면 채팅에 "녹음·노트 시작" 안내가 고정된다 |
| **봇 숨김 불가** | 봇은 참가자 목록에 `Fireflies.ai Notetaker`로 보이고 숨길 수 없다 |
| **채팅 명령** | `/ff pause`(일시정지) · `/ff resume`(재개) · `/ff leave`(나가기) |
| **Zoom 동의 팝업** | Zoom 설정에 따라 참석자가 승인해야 봇이 들어온다 |
| **모바일 앱·Chrome 확장** | 대면 회의(모바일 앱)·Google Meet(Chrome 확장)는 봇 없이 녹음되므로, 고지·동의는 사람이 직접 챙긴다 |

**우리가 지킬 것은 다섯 가지다.**

1. **회의 전에 말한다.** "회의록 정리를 위해 녹음·전사한다. 괜찮으세요?"
2. **싫다고 하면 녹음하지 않는다.** 한 사람이라도 꺼리면 `/ff leave`로 봇을 내보내거나 녹음을 끈다.
3. **조심할 이야기에서는 멈춘다.** 사람 이야기, 돈 이야기, 비밀 이야기는 `/ff pause`다.
4. **얼마나 둘지 정한다.** 저장할 수 있는 양(Free 400분/팀)과 회사 규칙을 본다.
5. **회사 규칙과 발주처 계약을 먼저 본다.** 고객사 회의에서는 그 회사 규칙이 먼저다.

> **이 절은 일반 정보이며 법률 자문이 아니다.** 실제 분쟁이 걱정되면 변호사·개인정보보호 책임자에게 확인하면 된다.

![슬라이드 9 — 한국 법적 주의사항](assets/posts/claude-fireflies-connector-wrapup/slide-09.jpg)

왼쪽은 법이 막는 것이다. 다른 사람끼리의 이야기를 녹음하는 일이다. 오른쪽 검은 칸은 회의 중에 치는 말이다. pause는 멈춤, resume은 다시, leave는 나가기다.

## 9. 커넥터 4종 총정리 — ⑪~⑮편 마무리

⑪편에서 커넥터가 무엇인지 보았다. ⑫~⑮편에서 하나씩 이었다. 네 가지를 나란히 놓는다.

| 커넥터 | 하는 일 | 무료 기준 | 강점 | 주의점 |
| --- | --- | --- | --- | --- |
| **Gmail** (⑫) | 검색·읽기, 초안·답장, 라벨·분류 | Claude 웹 커넥터는 모든 사용자 | 아침 브리핑·자연어 메일 검색·초안 | **발송은 초안 확인 뒤 직접** — 자동 발송은 하지 않는다 |
| **Canva** (⑬) | 포스터·발표자료 초안, 편집·내보내기 | Canva Free도 연결 가능. 리사이즈·브랜드 키트는 Pro | 디자인을 편집 가능한 초안으로 | 섬세한 타이포그래피·조감도 삽입은 한계 |
| **Notion** (⑭) | 회의록·프로젝트 DB·리서치 기록 | Notion MCP는 무료 포함. 노트테이커는 Business+ | 기록을 살아 있는 DB로 | 페이지·DB 이름과 속성을 정확히 |
| **Fireflies** (⑮) | 화상회의 녹음·전사, 요약·액션 아이템 | Free: 기본 3건(설정 시 무제한)·저장 400분/팀. Pro: 무제한 AI 요약 | 내가 참석한 회의만, 전사본→체크리스트→Notion DB | **녹음 전 사전 동의** |

**Google Calendar**(오늘 일정), **GitHub**(프로그램을 모아 두는 곳), **Slack**·**Microsoft 365**도 같은 방법으로 잇는다. 그런데 ⑪편에서 말했듯 **다 이을 필요는 없다.** 되풀이해서 막히는 일 하나를 고른다. 거기에 하나를 붙인다.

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

네 줄이 네 커넥터다. 오른쪽 노란 표시를 세로로 읽는다. 메일은 보내기 전에 읽고, 회의는 녹음하기 전에 묻는다.

![커넥터 4종 총정리와 연결 테스트, 다음 장 예고](assets/posts/claude-fireflies-connector-wrapup/connectors-4-summary.png)

색깔 기둥 네 개가 메일, 디자인, 기록, 회의다. 가운데 두 칸은 해 볼 만한 연습이다. 맨 아래 왼쪽은 안 될 때 볼 것, 오른쪽은 다음 편이다.

## 10. 연결 테스트·트러블슈팅·보안·비용 체크리스트

**안 되면 이 순서로 본다.**

- **켜져 있나**: 글 쓰는 칸의 `+` → Connectors에서 그 커넥터가 **ON**인지 본다.
- **막혀 있나**: 커넥터 페이지 → Tool permissions에서 **Blocked**인지 본다. **Needs approval**이면 허락을 묻는 창이 떴는지 본다.
- **회사 계정인가**: Microsoft 365 같은 회사 계정은 **관리자가 막아 두었을 수 있다.** Claude Team·Enterprise는 Owner가 열어 준다. Fireflies도 관리자 설정이 필요할 수 있다.
- **Fireflies에 회의가 있나**: 봇이 캘린더에 초대됐는지, Auto-join이 켜졌는지 본다. 참석자가 녹음을 거절했을 수도 있다. 저장할 자리가 다 찼을 수도 있다.
- **단추가 다른가**: 쓰는 앱·Fireflies 요금제·허락한 것에 따라 다르다. 없는 단추는 아직 내게 열리지 않은 것이다.

**"PC를 켜 둬야 한다"는 말은 반만 맞는다.**

- Claude Cowork에는 정해진 시간에 일하는 **예약 작업(Scheduled tasks)** 이 있다. 유료 요금제(Pro·Max·Ultra·Team·Enterprise)에서 쓴다.
- **2026년 10월 6일 이후** Pro·Max·Ultra의 새 Cowork 작업은 **클라우드에서 돌아간다.** 클라우드는 인터넷 저편에 늘 켜져 있는 컴퓨터다. **내 컴퓨터가 꺼져 있거나 앱이 닫혀 있어도** 제시간에 한다.
- 다만 **내 컴퓨터의 폴더를 쓰는 일**, **`Require this computer`를 켠 일**, **내 컴퓨터에 깐 커넥터(데스크톱 확장)** 를 쓰는 일은 다르다. **컴퓨터가 깨어 있고 Claude 데스크톱 앱이 열려 있어야** 한다.
- 그래서 "매일 오전 9시 브리핑"처럼 **클라우드에 있는 것만 읽는 일**은 PC를 켜 두지 않아도 된다. 내 컴퓨터의 파일도 봐야 하면 PC를 켜 둔다. 늘 켜져 있는 **클라우드·모바일 AI 비서(피클 AI 등)** 에게 맡길 수도 있다.

**지킬 것과 돈 이야기다.**

- □ **읽고 나서 직접 보낸다.** Gmail 초안은 사람이 읽고 보낸다. 저절로 보내게 만들지 않는다.
- □ **녹음 전에 허락을 받는다.** Fireflies 봇이 들어오기 전에 말한다. 꺼리면 봇을 뺀다.
- □ **예약 작업은 사용량을 많이 쓴다.** 날마다 돌면 AI가 읽고 쓰는 글(토큰)이 는다. Pro 이상을 권한다.
- □ **안 쓰는 커넥터는 끊는다.** 커넥터 페이지에서 **Disconnect**(연결 해제)나 **Remove**를 누른다. 끊어도 그 서비스의 계정은 그대로 있다.
- □ **바꾸는 단추는 Needs approval로 둔다.** 보내기·고치기·나누기는 허락을 거친다.
- □ **이름을 가린다.** 받아쓴 글에 사람 이름·연락처·금액이 있으면 Claude·Notion에 남기기 전에 ○○로 바꾼다.

> **태도 한 줄 — "GitHub든 뭐든 직접 눌러 보고 '아, 이런 게 있구나'를 쌓아야 거부감이 사라진다."**

![슬라이드 11 — 연결 테스트·트러블슈팅·보안 체크리스트](assets/posts/claude-fireflies-connector-wrapup/slide-11.jpg)

왼쪽 칸은 켜졌는지 보는 단추다. 가운데는 구름과 컴퓨터다. 구름에서 하는 일은 PC가 꺼져도 되고, 내 컴퓨터에서 하는 일은 켜 두어야 한다.

## 11. 다음 장 예고 — ⑯편 스킬(Skill)·마크다운(Markdown)

커넥터 4종을 다 이었다. 그런데 매번 "이렇게 정리해 줘, 저렇게 써 줘" 하고 **길게 말해야 한다. 귀찮다.**

그래서 다음 **⑯편**은 **스킬(Skill)과 마크다운(Markdown)** 이다. 스킬은 일하는 방법을 적어 둔 글이다. 마크다운은 그 글을 쓰는 간단한 방법이다. **"이메일 정리해"** 한마디로 **늘 같은 모양**이 나오게 한다. 같은 말을 매번 복사해 붙이지 않는다. 한 번 적어 두고 다시 쓴다.

![슬라이드 12 — 다음 장 예고 ⑯편 스킬·마크다운](assets/posts/claude-fireflies-connector-wrapup/slide-12.jpg)

왼쪽 파란 칸은 다 끝난 커넥터다. 화살표가 오른쪽 초록 칸으로 간다. 다음은 긴 말을 한마디로 줄이는 스킬이다.

## 12. 체크리스트 & 주의사항

### Fireflies 연동 사용 전 체크리스트

- □ **Fireflies 계정**을 만들었는가? (Google 또는 Microsoft 계정)
- □ 회의 언어를 **한국어**나 Auto-detect로 바꿨는가? (처음에는 English다)
- □ Claude에서 `+` → Connectors의 **Fireflies**를 켰는가?
- □ Claude 요금제를 확인했는가? (Fireflies 안내로는 Pro·Team·Enterprise)
- □ **먼저 알리고 허락받는** 순서를 정했는가? (1시간 전 메일·채팅 안내·싫다면 뺀다)
- □ 회의록과 할 일을 어느 **Notion 페이지·DB**에 넣을지 정했는가?
- □ **바꾸는 단추**를 Needs approval로 두었는가?
- □ 이름·연락처·금액을 **○○로 가렸는가?**
- □ 안 쓰면 **Disconnect** 하기로 했는가?

### 주의사항 · 확인 기준

- **언제 확인했나**: 모두 2026-12-23에 보았다. Fireflies 요금·기능·동의 순서는 Fireflies 공식 요금 페이지·Knowledge Base·API 문서에서 보았다. Claude 연결과 예약 작업은 Anthropic Claude Help Center·Claude Docs에서 보았다. 법은 국가법령정보센터의 통신비밀보호법(시행 2026-10-02)에서 보았다.
- **Fireflies 요금(2026-12-23, 미국 달러, 좌석마다)**: Free $0 · Pro 연 $10/월 $18 · Business 연 $19/월 $29 · Enterprise 연 $39(연간만). AI 크레딧은 가입할 때 한 번 준다(Free·Pro 20, Business 30, Enterprise 50). 값은 바뀔 수 있다.
- **Free의 받아쓰기**: 2026-09-01 이후 가입하면 3건이다. Auto-join `All meetings with web-conf link`와 요약 메일 `Everyone on the invite`를 모두 켜면 함께 쓰는 봇 회의·Chrome 확장·모바일 앱에서 무제한이다. 저장은 400분/팀, 회의 하나에 2시간이다.
- **MCP**: 주소는 `https://api.fireflies.ai/mcp`(Streamable HTTP·OAuth)다. 보이는 단추는 앱·요금제·허락한 것에 따라 다르다. `fireflies_search`·`fireflies_fetch`는 시험하는 단추다. **내 계정의 회의만** 볼 수 있다.
- **법**: 통신비밀보호법 제3조 제1항·제14조 제1항은 "공개되지 아니한 **타인간의** 대화"를 녹음하거나 듣지 못하게 한다. 내가 함께한 회의의 녹음을 바로 막는 것은 아니다. 그래도 믿음·비밀·외국의 법·다툼을 생각해 **먼저 알리고 허락을 받는다.** 이 글은 법률 자문이 아니다.
- **예약 작업**: 클라우드에서 도는 일은 PC가 꺼져 있어도 된다. 내 컴퓨터의 폴더·커넥터를 쓰거나 `Require this computer`를 켠 일만 PC와 앱이 켜져 있어야 한다.
- **개인정보**: 사람 이름·이메일 주소·사업명·자세한 지번을 넣지 않았다. 예시는 모두 이름을 가린 보통의 경우다.

## 13. 마무리

- **⑮편을 한 줄로**: **"회의는 봇이 들어가 녹음·전사하고, 정리는 Claude가 한다."**
- **잇는 4단계**: `+` → Connectors → Manage connectors → `+` → Fireflies 찾기 → Connect → 로그인하고 허락하기 → 대화에서 켜기.
- **요금**: Free(조건을 맞추면 무제한 받아쓰기·저장 400분)로 시작한다. 날마다 회의록을 쓰고 AI 요약이 끝없이 필요하면 **Pro(연 $10/좌석/월)** 다.
- **해 본 3가지**: ① 긴 회의를 네 가지로 줄이기 ② 부탁과 의견을 할 일로 바꾸기 ③ Notion까지 복사 없이 보내기.
- **법**: 통신비밀보호법 제3조·제14조는 "타인간의 대화"를 막는다. 내가 함께한 회의라도 **먼저 알리고 허락을 받는다.** 꺼리면 `/ff leave`다.
- **커넥터 4종**: Gmail(⑫)·Canva(⑬)·Notion(⑭)·Fireflies(⑮). 다 잇지 말고 되풀이해서 막히는 일 하나에 하나씩 붙인다.
- **마음가짐**: **"GitHub든 뭐든 직접 눌러 보고 '아, 이런 게 있구나'를 쌓아야 거부감이 사라진다."**
- **다음 편** ⑯편 **스킬(Skill)·마크다운(Markdown)**: "이메일 정리해" 한마디로 늘 같은 모양이 나오게 한다.

회의에서 이제 받아 적지 않아도 된다. 말을 듣고 있으면 된다. 다만 녹음을 켜기 전에 한 번 묻는다.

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

> 이 글의 슬라이드 12장은 제미나이 노트북(Gemini Notebook) 발표자 슬라이드로 만들었다. 도해 2장(화상회의→Fireflies→Claude→Notion 파이프라인, 커넥터 4종 총정리)은 공식 문서와 실무 사례를 바탕으로 직접 그린 설명용 모식도다.
