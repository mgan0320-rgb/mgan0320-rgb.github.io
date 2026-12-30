---
title: [클로드랑 친해지기 ⑪] 커넥터: 에이전트에게 손과 발 달아 주기 — Gmail·Notion·Canva 연결과 MCP 기초
date: 2026-12-23
category: AI·자동화
sub_category: 클로드랑 친해지기
tags: 클로드, Claude, 커넥터, Connectors, MCP, ModelContextProtocol, OAuth, Gmail, Notion, Canva, GoogleDrive, Microsoft365, ClaudeCowork, 코워크, AI에이전트, 업무자동화, 예약작업, 커스텀커넥터
summary: 메일을 복사한다. AI에게 붙여 넣는다. 답을 복사한다. 노션에 다시 붙여 넣는다. 이 일을 줄이고 싶었다. AI가 Gmail과 노션을 직접 열게 하는 '커넥터'를 쉬운 말로 풀었다.
cover: assets/posts/claude-connectors-mcp-intro/cover.jpg
cover_alt: 클로드랑 친해지기 ⑪ — 커넥터: 에이전트에게 손과 발 달아 주기
slug: claude-connectors-mcp-intro
order: 37
---

메일을 연다. 글을 복사한다. AI 창에 붙여 넣는다. 답이 나온다. 또 복사한다. 이번에는 노션을 연다. 다시 붙여 넣는다. 요약은 AI가 했는데 내 손이 더 바쁘다. AI가 메일을 직접 열면 안 될까.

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
- [⑩편](/posts/claude-cowork-excel-merge-analysis/): 모양이 다른 엑셀 5개를 합쳐 PPT까지 만들기

이번 **⑪편**부터는 밖으로 나간다. ⑩편까지는 **내 컴퓨터의 폴더** 안에서 일했다. 이제 Gmail이나 Notion에 **바로 연결**한다. AI에게 **손과 발**을 달아 주는 **커넥터(Connectors)** 이야기다. 그 뒤에 있는 **MCP(Model Context Protocol)** 도 와이파이 공유기에 빗대어 풀어 본다.

> **확인 기준 안내.** 이 글은 Anthropic 공식 도움말과 Claude Docs(Claude Help Center·claude.com/docs·claude.com/marketplace), MCP 공식 문서를 **2026년 12월 23일** 기준으로 확인해 정리했다. 실제 앱 화면의 메뉴 이름·위치는 버전에 따라 조금씩 다를 수 있다. 개인 이메일 주소·계정·이름은 쓰지 않았고, 화면 캡처 대신 설명용 도해와 노트북 발표자 슬라이드로 구성했다.

![슬라이드 1 — 클로드랑 친해지기 ⑪](assets/posts/claude-connectors-mcp-intro/slide-01.jpg)

가운데 로봇에서 선 세 개가 내려온다. 끝에 Gmail, Notion, Canva가 있다. 이 선이 커넥터다.

## 1. ⑩편까지의 한계 — 파일은 잘하는데, 밖으로는 못 나간다

⑩편까지 코워크는 일을 잘했다. 파일을 읽었다. 엑셀을 합쳤다. 보고서도 만들었다. 그런데 **아쉬운 점**이 하나 있었다.

- **메일을 요약하려면** 내가 메일을 복사해 붙여 넣어야 했다.
- **Notion에 넣으려면** 나온 글을 또 복사해 Notion에 붙여야 했다.
- 코워크 창을 켜 두어도 **내가 직접 열어 주지 않으면** 메일이나 노션을 볼 수 없었다.

**1~4단계 AI**를 아무리 써도 사이사이에 **사람이 복사하고 붙여 넣어야** 했다. 거기서 자꾸 막혔다. 일이 많아서가 아니다. **프로그램과 프로그램 사이를 사람이 이어 주느라** 오래 걸렸다.

![슬라이드 2 — ⑩편까지의 한계](assets/posts/claude-connectors-mcp-intro/slide-02.jpg)

왼쪽에 AI가 있고 오른쪽에 메일과 노션이 있다. 가운데 다리가 끊어졌다. 한 사람이 짐을 들고 건넌다. 그 짐이 복사하고 붙여 넣는 일이다.

## 2. 커넥터 = 에이전트에게 손과 발 달아 주기

연결하기 전에 어느 계정인지, 어떤 문서가 열리는지 확인한다. 읽어도 된다는 허락과 고치거나 공개해도 된다는 허락은 다르다. 따로 본다.

사람에 빗대면 이렇다.

- **코워크**는 파일을 잘 읽는 **머리**다.
- **커넥터**는 그 머리에 달아 주는 **손과 발**이다.

**인턴**이라고 생각하면 더 쉽다. 지금까지 코워크는 책상에 앉아 **가져다준 서류만 보는 인턴**이었다. 똑똑하지만 서류를 가져다주지 않으면 할 일이 없다. 커넥터를 달면 이 인턴이 일어나 걸어 다닌다. 메일을 확인한다. 디자인을 부탁한다. 회의록도 정리한다.

Anthropic 도움말에는 이렇게 적혀 있다. "커넥터는 Claude가 내 앱과 서비스에 접근해 데이터를 가져오고, 연결된 서비스 안에서 행동할 수 있게 해 준다." 그리고 **"Claude는 연결된 서비스에서 내 계정의 권한을 그대로 물려받는다. 내가 볼 수 없는 파일·채널·레코드는 커넥터도 닿을 수 없다."** 내가 못 보는 것은 AI도 못 본다는 말이다. 안전 이야기를 할 때 다시 나온다.

![슬라이드 3 — 커넥터의 개념](assets/posts/claude-connectors-mcp-intro/slide-03.jpg)

왼쪽 인턴은 책상에 앉아 있다. 주황 화살표가 커넥터다. 오른쪽에서는 메일과 달력을 들고 돌아다닌다.

## 3. 연결하면 이렇게 흐른다 — 전체 워크플로우와 예약 작업

하나를 연결하면 다음 일로 이어진다.

> **Gmail 연결 → 피클 AI 같은 협업 에이전트와 연계 → 보고서 정리 → Notion에 자동 정리 → 다시 Claude·ChatGPT로 데이터가 이어지는 흐름**

지금까지는 칸마다 사람이 복사해 옮겼다. 연결해 두면 그 손이 쉰다.

한 걸음 더 가면 **정해 둔 시간에 저절로 하는 일**이 있다. 이것을 예약 작업(Scheduled tasks)이라고 한다. "매일 아침 메일을 요약해 줘", "매주 월요일 팀 채널을 정리해 줘"라고 한 번만 말해 둔다. 공식 문서에 따르면 예약 작업은 **연결해 둔 프로그램을 그대로 쓴다.** 클라우드(인터넷 저편의 컴퓨터)에서 도는 것은 내 컴퓨터가 꺼져 있어도 된다. 유료 요금제에서 쓸 수 있다. 내 폴더를 쓰는 일은 다르다. 컴퓨터가 켜져 있고 Claude Desktop이 열려 있어야 한다. ⑩편과 같다.

![슬라이드 4 — 연결의 전체 흐름과 백그라운드·예약 작업](assets/posts/claude-connectors-mcp-intro/slide-04.jpg)

메일에서 시작해 가운데 AI를 지나 노션으로 간다. 아래의 주황 선은 다시 AI로 돌아온다. 정리한 글을 다음 일에 또 쓴다는 뜻이다.

## 4. 솔직한 한계 — 국내 서비스, 그리고 사람의 승인

다 되지는 않는다. 안 되는 것도 적는다.

**첫째, 우리나라 서비스가 적다.** 목록에는 외국 서비스가 많다. **네이버 메일**과 **다음 한메일**은 공식 커넥터가 없다. 그래서 메일 일은 **Gmail로** 하게 된다.

> **카카오는 조금 다르다(2026-12 확인).** 카카오는 **PlayMCP**라는 카카오 공식 플랫폼을 커넥터 디렉터리에 Verified로 올려 두었다(2026년 1월 등록). PlayMCP는 카카오톡 '나에게 보내기'·톡캘린더·카카오맵 같은 카카오 서비스의 MCP를 도구함(Toolbox)에 담아 연결하는 게이트웨이다. 다만 Gmail처럼 메일함 전체를 다루는 직접 커넥터는 아직 아니고, 도구함에 무엇을 담았는지에 따라 쓸 수 있는 기능이 달라진다. 이 글 뒤에서 다룰 **커스텀 커넥터로 카카오톡 '나에게 보내기'용 MCP를 직접 만들어 붙이는** 방법도 그래서 의미가 있다.

**둘째, 사람이 눌러야 할 것이 남는다.** 중요한 파일을 열거나 허락하는 단추는 **사람이 직접** 누른다. "민감한 파일 열람 권한이 필요하다 — 승인하시겠습니까?" 같은 창이 뜨면 읽고 내가 정한다.

**셋째, 내가 볼 수 있는 만큼 본다.** 내가 못 보는 파일은 커넥터도 못 본다. 거꾸로, 내가 많이 볼 수 있으면 커넥터도 많이 본다. 그래서 **무엇을 연결하는지** 먼저 확인한다.

![슬라이드 5 — 솔직한 한계](assets/posts/claude-connectors-mcp-intro/slide-05.jpg)

위 칸에 네이버 메일과 다음 한메일이 지워져 있다. 카카오는 조금만 된다. 아래에서 화살표가 Gmail로 간다. 오른쪽 손가락은 사람이 누를 단추다.

## 5. 기술적 배경 — MCP(Model Context Protocol)

커넥터 뒤에는 **MCP(모델 컨텍스트 프로토콜)** 가 있다. AI와 다른 프로그램이 이야기하는 방법을 정해 둔 약속이다. 앤트로픽(Anthropic)이 **2024년 11월 25일**에 누구나 쓸 수 있게 공개했다. MCP 문서는 스스로를 **"AI 애플리케이션용 USB-C 포트"**라고 부른다. USB-C는 구멍 하나로 여러 기계를 꽂는다. MCP도 약속 하나로 여러 프로그램을 잇는다.

**와이파이 공유기**를 떠올리면 쉽다. 공유기 안에서 무슨 일이 일어나는지 몰라도 된다. 비밀번호만 넣으면 인터넷이 된다. 커넥터도 그렇다. MCP를 몰라도 **눌러서 로그인하고 허락하면** 연결된다. 어려운 약속은 만드는 사람이 안다.

> **여기서 한 가지, 정확히 바로잡는다.** 말로 설명할 때 "아이디·패스워드를 저장한다"고 한 적이 있다. 맞지 않는 말이다. 커넥터는 보통 아이디와 비밀번호를 저장하지 않는다. **OAuth 로그인으로 접근 권한 토큰을 허용**하는 방식이다. 내가 해당 서비스(Gmail·Notion 등)의 로그인 화면에서 승인하면, 서비스가 Claude에 **제한된 권한 토큰**을 발급한다. 비밀번호는 서비스에만 남고 Claude에는 가지 않는다. 연결을 해제(Disconnect)하면 그 토큰도 끊어진다. 참고로 커스텀 커넥터를 만들 때는 인증 방식을 **OAuth / API 키 / 로그인 없음** 중에서 고를 수 있다.

![슬라이드 6 — MCP와 OAuth](assets/posts/claude-connectors-mcp-intro/slide-06.jpg)

왼쪽은 얽힌 선이다. 가운데 공유기가 그것을 맡는다. 오른쪽으로는 열쇠 하나만 나온다. 이 열쇠가 허락표다. 비밀번호가 아니다.

## 6. 커넥터 없을 때 vs 있을 때 — Before / After

나란히 놓으면 차이가 보인다.

### 이메일 요약

| 구분 | 흐름 |
| --- | --- |
| **없이** | Gmail 접속 → 메일 열기 → 복사 → 코워크 탭에 붙여넣기 → 요약 요청 → 결과 복사 → 결과 옮기기 |
| **있이** | *"오늘 온 메일 요약해 줘"* 한 마디로 끝 — 메일 읽기 → 요약 → Notion 저장 → 아침에 확인까지 확장 |

### Notion 회의록 정리

| 구분 | 흐름 |
| --- | --- |
| **없이** | 결과 복사 → Notion 열기 → 페이지 생성 → 붙여넣기 |
| **있이** | *"방금 회의 내용을 Notion 프로젝트에 정리해 줘"* 로 끝 |

![Before/After — 커넥터 없을 때와 있을 때](assets/posts/claude-connectors-mcp-intro/before-after.png)

회색 칸은 사람이 하던 일이다. 메일 하나에 일곱 번 움직인다. 아래 주황 줄에서는 한 마디만 하면 나머지가 이어진다.

![슬라이드 7 — Before / After 비교](assets/posts/claude-connectors-mcp-intro/slide-07.jpg)

왼쪽 계단이 한 칸씩 내려간다. 모두 내 손이 하던 일이다. 오른쪽에는 말 한마디만 있다.

## 7. 공식 커넥터 디렉터리와 카테고리

연결할 수 있는 프로그램을 모아 둔 곳이 **커넥터 디렉터리(Connectors Directory)** 다. claude.ai·Claude Desktop·모바일·Claude Code·Cowork에서 **같은 목록**이 보인다. 표시는 두 가지다. **Verified**는 Anthropic이 만든 곳을 확인한 것이다. **Community**는 여러 사람이 올린 것이다. 공식 문서에는 모두 몇 개인지 나오지 않는다. 밖에서 센 자료로는 2026년 말에 **1,000종 안팎**이다. 지금도 늘고 있다.

목록에서 Verified로 확인한 것을 몇 개 묶었다.

| 갈래 | 커넥터 (제공사) | 무엇을 하나 |
| --- | --- | --- |
| **커뮤니케이션** | Gmail (Google) | 메일 검색·읽기, 답장 초안, 스레드 요약 |
| | Slack (Slack) | 메시지 보내기, 캔버스 만들기, 채널 데이터 가져오기 |
| | Microsoft 365 (Anthropic) | Outlook·OneDrive·SharePoint·Teams — 회사·학교 계정 또는 outlook.com 개인 계정 |
| **콘텐츠·문서** | Notion (Notion) | 워크스페이스 검색·수정, 페이지·데이터베이스 관리 |
| | Google Drive (Google) | 파일 검색·읽기·업로드, Docs·Sheets·Slides·PDF 분석 |
| **디자인·CAD·일정** | Canva (Canva) | 디자인 검색·생성·자동 채우기·내보내기 |
| | Google Calendar (Google) | 일정 조회, 가능 시간 찾기, 일정 생성·수정 |
| | Blender (Blender Lab) | Blender 파이썬 API를 자연어로 다루기(애드온 필요) |
| | Autodesk Fusion (Autodesk) | 실행 중인 Fusion에서 CAD 형상 생성·수정·검사(로컬 연결) |
| | Trimble SketchUp (Trimble) | 3D 모델 생성·반복 |
| **국내** | PlayMCP (KAKAO) | 카카오 서비스 MCP를 도구함에 담아 연결하는 게이트웨이 |

Figma, Atlassian(Jira·Confluence), Asana, Dropbox, Zoom도 Verified로 올라 있다. 묶음의 이름은 앱에 따라 조금 다르게 보일 수 있다(예: "파일 및 문서", "이메일 및 메시지", "디자인 및 미디어").

![슬라이드 8 — 공식 커넥터 디렉터리와 카테고리](assets/posts/claude-connectors-mcp-intro/slide-08.jpg)

기둥 셋으로 나뉜 목록이다. 오른쪽 기둥에 Autodesk Fusion과 SketchUp이 있다. 건축사가 쓰는 프로그램도 들어 있다.

## 8. 핵심 원칙 — 전부 연결할 필요 없다

목록을 열면 수백~1,000종이 넘는다. **다 연결하지 않는다.** 혼자 하는 건축사사무소라면 정말 쓰는 **2~3개**면 된다.

- **먼저 연결할 것**: Gmail + Notion + Google Drive(또는 Microsoft 365)
- 그림을 만드는 날에는 Canva를 더한다. 일정까지 맡기려면 Google Calendar를 더한다.
- 많이 연결하면 대화마다 AI가 읽을 것이 늘어난다. 도움말은 **10개 이상 켤 때는 "필요할 때 불러오기(On demand)"** 를 쓰라고 한다.
- 안 쓰는 것은 **연결을 끊는다.** 필요하면 다시 연결한다.
- **"내가 매일 복사하고 붙여 넣는 일" 하나**를 고르는 것부터 시작한다.

![슬라이드 9 — 전부 연결할 필요 없다](assets/posts/claude-connectors-mcp-intro/slide-09.jpg)

흐린 그림이 아주 많다. 색이 있는 것은 Gmail, Notion, Google Drive 셋뿐이다. 가운데 사무소와 굵은 선으로 이어졌다. 이만큼이면 된다.

## 9. Claude 데스크톱에서 커넥터 연결하기 — 4단계

공식 도움말(2026-12-22에 고친 것)을 보고 정리했다.

1. **① 채팅창 아래 `+` 버튼 누르기**: 글 쓰는 칸 왼쪽 아래의 `+`를 누른다. `/`를 써도 메뉴가 열린다.
2. **② Connectors → Manage connectors**: 메뉴의 **Connectors(커넥터)** 에 마우스를 올린다. **Manage connectors**를 고른다. Connectors 옆의 **`+`**를 누른다.
3. **③ 목록에서 고르기**: **Gmail·Notion**처럼 쓸 것을 찾아 **Connect**(또는 Add)를 누른다.
4. **④ 로그인하고 허락하기(OAuth 인증)**: 그 서비스의 화면에서 허락하면 끝이다. **설정 파일이나 API 키(프로그램끼리 쓰는 비밀 열쇠)를 넣지 않는다. 누르기만 하면 된다.**

왼쪽 줄의 **Customize → Connectors**에서도 같은 목록이 열린다. 연결한 뒤에는 대화마다 `+` → Connectors에서 쓸 것만 켜고 끈다. Claude가 물어보면 **Allow once(한 번 허용)** 나 **Always allow(항상 허용)** 를 고른다. 기능마다 **Always allow / Needs approval / Always ask / Blocked**를 미리 정할 수도 있다.

![Claude 데스크톱 커넥터 연결 4단계](assets/posts/claude-connectors-mcp-intro/connect-4steps.png)

번호 넷을 왼쪽부터 따라 한다. 아래 칸에는 다른 길과 끊는 방법이 있다. 끊는 방법도 처음에 알아 둔다.

![슬라이드 10 — Claude 데스크톱에서 연결하는 4단계](assets/posts/claude-connectors-mcp-intro/slide-10.jpg)

같은 네 단계를 화면 모양으로 그렸다. 4번 화면의 주황 단추가 허락하는 곳이다. 맨 아래에는 대화마다 켜고 끌 수 있다고 적혀 있다.

## 10. 꿀팁 — 커스텀 커넥터(Add custom connector)와 카카오톡 '나에게 보내기' 예고

목록에 없는 것도 연결할 수 있다. 그 서비스가 **MCP를 쓸 수 있으면** 된다. 이것을 **커스텀 커넥터(Add custom connector)** 라고 한다. 주소를 내가 직접 적어 넣는 것이다.

- **방법**: Connectors 화면 → **Add → Custom → Web** → 이름과 **MCP 서버 주소**(예: `https://example.com/mcp`)를 적는다 → 로그인 방법을 확인한다 → **Add**
- **조건**: Claude는 Anthropic의 컴퓨터에서 그 주소로 찾아간다. 그래서 **인터넷에서 HTTPS(443)로 열리는 주소**여야 한다. 회사 안에서만 열리는 주소는 그냥은 안 된다.
- **로그인 방법**: **OAuth**, **API 키**, **로그인 없음** 가운데 고른다.
- **요금제**: 무료는 커스텀 커넥터를 **1개**까지 넣을 수 있다.
- 내 컴퓨터에 있는 프로그램을 잇는 **데스크톱 확장(Desktop extension)** 이라는 길도 있다.

**카카오톡 '나에게 보내기'** 를 직접 만들어 붙이는 방법은 뒤에서 다룰 생각이다. 앞의 PlayMCP와는 다르다. 필요한 기능만 넣은 작은 MCP 서버를 만들고, 그 주소를 붙여 본다.

![슬라이드 11 — 커스텀 커넥터와 카카오톡 '나에게 보내기' 예고](assets/posts/claude-connectors-mcp-intro/slide-11.jpg)

주소를 적는 칸에 톱니바퀴가 물려 있다. 목록에 없으면 주소를 직접 넣는다는 뜻이다. 오른쪽 아래 노란 그림이 뒤에서 해 볼 카카오톡이다.

## 11. 다음 편 예고 — ⑫편 Gmail 연동 실전

다음 **⑫편**은 **Gmail 연결**이다. 연결부터 시작해 **메일을 요약하고, 나누고, 정리하는 것**까지 해 본다. ⑪편이 무엇인지 알아보는 글이었다면 ⑫편은 직접 해 보는 글이다.

![슬라이드 12 — 다음 편 예고](assets/posts/claude-connectors-mcp-intro/slide-12.jpg)

편지 봉투에서 화살표 셋이 나온다. 요약하기, 나누기, 노션에 정리하기다. 다음 글에서 할 일이다.

## 12. 체크리스트 & 주의사항

### 연결 전 체크리스트

- □ **매일 복사하고 붙여 넣는 일** 하나를 골랐는가? (그것부터 연결)
- □ **2~3개만** 연결했는가? (Gmail + Notion + Google Drive/Microsoft 365)
- □ 그 커넥터가 **무엇을 읽고 무엇을 고칠 수 있는지**(read/write) 보았는가?
- □ 로그인 화면이 **그 서비스의 진짜 주소**인가?
- □ 저절로 하는 일에 **메시지 보내기·결제처럼 되돌리기 어려운 것**이 들어 있지 않은가?
- □ 안 쓰는 것은 **연결을 끊었는가(Disconnect)?**

### 주의사항 · 확인 기준

- **언제 확인했나**: 커넥터의 이름·묶음·메뉴는 2026-12-23에 Anthropic 도움말·Claude Docs·마켓플레이스를 보고 적었다. 메뉴의 이름과 자리는 앱에 따라 달라질 수 있다.
- **커넥터 수**: 공식 문서에는 모두 몇 개인지 없다. "2026년 말 1,000종 안팎"은 밖에서 센 것이라 참고만 한다.
- **우리나라 서비스**: 네이버 메일·다음 한메일의 공식 커넥터가 없다는 것은 목록에서 확인했다. 카카오 PlayMCP는 Verified로 있다. 카카오톡 '나에게 보내기' 같은 기능은 도구함에 무엇을 담았는지에 따라 다르다.
- **비밀번호**: 커넥터는 아이디와 비밀번호를 저장하지 않는다. OAuth로 허락표(토큰)만 받는다. API 키가 필요한 커스텀 서버는 열쇠를 보내는 것이 다르다.
- **예약 작업**: Cowork 예약 작업은 유료 요금제(Pro·Max·Ultra·Team·Enterprise)에서 된다. "Always ask"로 둔 기능을 쓰면 답을 기다리거나 그 기능 없이 끝날 수 있다.
- **개인정보**: 이메일 주소·계정·이름은 넣지 않았다. 그림에 나온 이름은 공개된 커넥터 이름이다.

## 13. 마무리

복사하고 붙여 넣던 손을 쉬게 하는 이야기였다. 먼저 하나만 고른다. 내가 매일 복사하는 그 일이다.

- **한 줄로 말하면**: ⑩편까지는 내 폴더 안이었다. ⑪편부터는 AI에게 **손과 발(커넥터)** 을 달아 밖으로 내보낸다.
- **막히던 곳은 복사하고 붙여 넣기**였다. 메일 요약과 Notion 회의록에서 그 일이 없어진다.
- **MCP**: 앤트로픽이 2024년 11월에 공개한 약속. 공유기처럼 속을 몰라도 **누르고 로그인하면** 된다.
- **이렇게 말한다**: "오늘 온 메일 요약해 줘", "방금 회의 내용을 Notion 프로젝트에 정리해 줘"
- **연결할 수 있는 것**: 메일과 대화(Gmail·Slack·Microsoft 365), 문서(Notion·Google Drive), 디자인·CAD·일정(Canva·Google Calendar·Blender·Autodesk Fusion·Trimble SketchUp), 우리나라의 PlayMCP
- **다 연결하지 않는다.** 1인 건축사는 2~3개면 된다.
- **연결 4단계**: `+` → Connectors → 목록에서 고르기 → 로그인하고 허락하기
- **다음 글**: ⑫편 Gmail 연결

## 14. 참고 출처

- Anthropic Help Center — Use connectors to extend Claude's capabilities: <https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities>
- Anthropic Help Center — Get started with custom connectors using remote MCP: <https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp>
- Claude Docs — Get started with connectors: <https://claude.com/docs/connectors/getting-started>
- Claude Docs — Connectors directory: <https://claude.com/docs/connectors/directory>
- Claude Docs — Add a connector that isn't in the directory: <https://claude.com/docs/connectors/custom/add-unlisted>
- Claude Docs — Authentication for connectors: <https://claude.com/docs/connectors/building/authentication>
- Claude Docs — Schedule recurring tasks (Cowork): <https://claude.com/docs/cowork/scheduled-tasks>
- Claude Marketplace — Connectors: <https://claude.com/marketplace/plugins>
- Claude Marketplace — PlayMCP (KAKAO): <https://claude.com/marketplace/plugins/playmcp>
- Anthropic — Introducing the Model Context Protocol (2024-11-25): <https://www.anthropic.com/news/model-context-protocol>
- Model Context Protocol — Introduction: <https://modelcontextprotocol.io/docs/getting-started/intro>

> 이 글의 슬라이드 12장은 제미나이 노트북(Gemini Notebook) 발표자 슬라이드로 만들었다. 도해 2장(Before/After, 연결 4단계)은 공식 도움말을 바탕으로 직접 그린 설명용 모식도다.
