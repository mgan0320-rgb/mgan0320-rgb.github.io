---
title: [클로드랑 친해지기 ⑪] 커넥터: 에이전트에게 손과 발 달아 주기 — Gmail·Notion·Canva 연결과 MCP 기초
date: 2026-12-23
category: AI·자동화
sub_category: 클로드랑 친해지기
tags: 클로드, Claude, 커넥터, Connectors, MCP, ModelContextProtocol, OAuth, Gmail, Notion, Canva, GoogleDrive, Microsoft365, ClaudeCowork, 코워크, AI에이전트, 업무자동화, 예약작업, 커스텀커넥터
summary: ⑩편까지는 로컬 폴더 안에서 파일을 넘겨받아 분석했습니다. ⑪편은 에이전트에게 '손과 발'을 달아 주는 커넥터 이야기입니다. 사람이 하던 복사·붙여넣기 병목을 없애고 Gmail·Notion·Canva 같은 외부 서비스에 직접 연결하는 개념, 커넥터 뒤의 MCP(Model Context Protocol)를 와이파이 공유기와 OAuth로 이해하기, Before/After 비교, 공식 커넥터 디렉터리와 카테고리, Claude 데스크톱 연결 4단계, 커스텀 커넥터(Add custom connector)와 카카오톡 '나에게 보내기' MCP 예고까지 정리했습니다.
cover: assets/posts/claude-connectors-mcp-intro/cover.jpg
cover_alt: 클로드랑 친해지기 ⑪ — 커넥터: 에이전트에게 손과 발 달아 주기
slug: claude-connectors-mcp-intro
order: 37
---

안녕하세요, 미지안 건축사사무소입니다.

[①편](/posts/claude-desktop-5min-setup/)에서 클로드 데스크톱 앱을 세팅했고, [②편](/posts/claude-workflow-handover-rules/)에서 폴더·이름 규칙을 정했고, [③편](/posts/claude-inspection-flow-and-folders/)에서 정기점검 13단계와 표준 폴더 트리를 만들었고, [④편](/posts/claude-cowork-folder-cleanup/)에서 코워크(Cowork)에 폴더를 통째로 맡겨 정리를 실습했고, [⑤편](/posts/claude-cowork-brief-summary/)에서 100쪽 공고서를 원페이퍼로 요약했고, [⑥편](/posts/claude-cowork-rename-convert/)에서 현장 사진·서류의 이름과 형식을 한 번에 바꿨고, [⑦편](/posts/claude-cowork-receipts-to-excel/)에서 영수증 10장을 폴더째 맡겨 엑셀까지 정리했고, [⑧편](/posts/claude-cowork-research-to-deck/)에서 리서치 한 번으로 PPT·Word·PDF 3종 보고서를 만들었고, [⑨편](/posts/claude-morning-brief-40days/)에서 평일 7:54 모닝 브리프를 40일 돌렸고, [⑩편](/posts/claude-cowork-excel-merge-analysis/)에서 양식이 다른 엑셀 5개를 병합해 면적을 분석하고 PPT 보고서까지 만들었습니다.

이번 **⑪편**은 방향이 바뀝니다. ⑩편까지는 **내 컴퓨터의 로컬 폴더** 안에서의 작업이었습니다. ⑪편부터는 **외부 서비스와 직접 연결**합니다 — 에이전트에게 **손과 발**을 달아 주는 **커넥터(Connectors)** 이야기입니다. 그 뒤에 있는 기술 **MCP(Model Context Protocol)**도 와이파이 공유기에 빗대어 쉽게 풀어 봅니다.

> **확인 기준 안내.** 이 글은 Anthropic 공식 도움말과 Claude Docs(Claude Help Center·claude.com/docs·claude.com/marketplace), MCP 공식 문서를 **2026년 12월 23일** 기준으로 확인해 정리했습니다. 실제 앱 화면의 메뉴 이름·위치는 버전에 따라 조금씩 다를 수 있습니다. 개인 이메일 주소·계정·이름은 쓰지 않았고, 화면 캡처 대신 설명용 도해와 노트북 발표자 슬라이드로 구성했습니다.

![슬라이드 1 — 클로드랑 친해지기 ⑪](assets/posts/claude-connectors-mcp-intro/slide-01.jpg)

## 1. ⑩편까지의 한계 — 파일은 잘하는데, 밖으로는 못 나간다

⑩편까지 코워크로 해 본 일을 돌아보면 분명 성과가 있었습니다. 파일을 넘겨 분석하고, 엑셀을 합치고, 보고서를 만들었습니다. 그런데 **아쉬운 점**이 하나 있었습니다.

- **이메일을 요약하려면** 메일함에서 내용을 복사해 붙여 넣어야 했습니다.
- **Notion에 넣으려면** 코워크가 만든 결과물을 또 복사해서 Notion에 입력해야 했습니다.
- 데스크톱 코워크 창을 열어 놓아도, **내가 직접 열지 않으면** 외부 서비스에 접근할 수 없었습니다.

결국 **1~4단계 AI**를 아무리 써도, 중간중간 **사람이 복사·붙여넣기**를 해야 했습니다. 그게 병목이었습니다. 일의 양이 아니라 **서비스와 서비스 사이를 사람이 이어 주는 일**이 오래 걸렸습니다.

![슬라이드 2 — ⑩편까지의 한계](assets/posts/claude-connectors-mcp-intro/slide-02.jpg)

## 2. 커넥터 = 에이전트에게 손과 발 달아 주기

비유하자면 이렇습니다.

- **코워크**는 파일 읽기·분석을 잘하는, **뛰어난 두뇌**를 가진 에이전트입니다.
- **커넥터**는 그 에이전트에게 달아 주는 **손과 발**입니다.

**인턴 비유**가 더 쉽습니다. 지금까지 코워크는 사무실에 앉아서 **넘겨받은 서류만 검토하는 인턴**이었습니다. 대단히 똑똑하지만, 내가 서류를 가져다주지 않으면 아무것도 할 수 없었습니다. 여기에 커넥터를 달아 주면 — 이메일도 확인하고, 디자인 시안도 요청하고, 회의록도 정리해 주는 **다재다능한 팀원**이 됩니다.

Anthropic 공식 도움말도 커넥터를 이렇게 정의합니다. "커넥터는 Claude가 내 앱과 서비스에 접근해 데이터를 가져오고, 연결된 서비스 안에서 행동할 수 있게 해 준다." 그리고 **"Claude는 연결된 서비스에서 내 계정의 권한을 그대로 물려받는다. 내가 볼 수 없는 파일·채널·레코드는 커넥터도 닿을 수 없다."** — 이 문장이 뒤에서 나올 보안 이야기의 핵심입니다.

![슬라이드 3 — 커넥터의 개념](assets/posts/claude-connectors-mcp-intro/slide-03.jpg)

## 3. 연결하면 이렇게 흐른다 — 전체 워크플로우와 예약 작업

커넥터를 하나 달면, 그다음은 연결의 연쇄입니다.

> **Gmail 연결 → 피클 AI 같은 협업 에이전트와 연계 → 보고서 정리 → Notion에 자동 정리 → 다시 Claude·ChatGPT로 데이터가 이어지는 흐름**

지금까지는 단계마다 사람이 복사·붙여넣기로 데이터를 넘겼습니다. 커넥터로 외부 접근 권한을 열어 두면, 그 손이 필요 없어집니다.

여기서 한 단계 더 나갑니다. **백그라운드 실행·예약 작업**입니다. 커넥터로 외부 접근 권한을 열어 두면, 사람이 매번 시키지 않아도 **반복 업무를 자동화하는 길**로 이어집니다. 공식 문서(Cowork의 예약 작업, Scheduled tasks)에 따르면 예약 작업은 **연결된 도구와 스킬·플러그인을 그대로 사용**합니다. 예를 들어 "매일 아침 메일을 요약해 줘", "매주 월요일 팀 채널을 정리해 줘" 같은 일을 일정에 맞춰 돌릴 수 있습니다. 클라우드에서 도는 예약 작업은 컴퓨터가 잠들어 있거나 앱이 닫혀 있어도 돌아갑니다(유료 플랜 기능입니다). 폴더를 쓰는 작업은 컴퓨터가 깨어 있고 Claude Desktop이 열려 있어야 하는 점은 ⑩편의 로컬 작업과 같습니다.

![슬라이드 4 — 연결의 전체 흐름과 백그라운드·예약 작업](assets/posts/claude-connectors-mcp-intro/slide-04.jpg)

## 4. 솔직한 한계 — 국내 서비스, 그리고 사람의 승인

커넥터가 만능은 아닙니다. 솔직하게 짚어 봅니다.

**첫째, 국내 서비스는 아직 얇습니다.** 공식 디렉터리는 해외 서비스가 중심입니다. **네이버 메일**과 **다음 한메일**에는 공식 커넥터가 없습니다. 그래서 업무 자동화는 **Gmail을 중심**에 두게 됩니다.

> **카카오는 조금 다릅니다(2026-12 확인).** 카카오는 **PlayMCP**라는 카카오 공식 플랫폼을 커넥터 디렉터리에 Verified로 올려 두었습니다(2026년 1월 등록). PlayMCP는 카카오톡 '나에게 보내기'·톡캘린더·카카오맵 같은 카카오 서비스의 MCP를 도구함(Toolbox)에 담아 연결하는 게이트웨이입니다. 다만 Gmail처럼 메일함 전체를 다루는 직접 커넥터는 아직 아니고, 도구함에 무엇을 담았는지에 따라 쓸 수 있는 기능이 달라집니다. 이 글 뒤에서 다룰 **커스텀 커넥터로 카카오톡 '나에게 보내기'용 MCP를 직접 만들어 붙이는** 방법도 그래서 의미가 있습니다.

**둘째, 사람이 해야 하는 단계는 남습니다.** 민감한 파일 열람, 보안 승인 버튼처럼 **개인이 직접 확인·인증**해야 하는 단계는 여전히 사람이 해야 합니다. "민감한 파일 열람 권한이 필요합니다 — 승인하시겠습니까?" 같은 창이 뜨면, 그건 사람이 누르는 것입니다.

**셋째, 권한은 그대로 물려받습니다.** 커넥터는 내 계정 권한 안에서만 움직이고, 내가 못 보는 파일은 못 봅니다. 반대로 말하면, 내가 볼 수 있는 권한이 넓으면 커넥터도 그만큼 넓게 닿을 수 있으니 **무엇을 연결하는지**를 먼저 확인해야 합니다.

![슬라이드 5 — 솔직한 한계](assets/posts/claude-connectors-mcp-intro/slide-05.jpg)

## 5. 기술적 배경 — MCP(Model Context Protocol)

커넥터 뒤에는 앤트로픽(Anthropic)이 **2024년 11월 25일** 공개한 **MCP(모델 컨텍스트 프로토콜)** 가 있습니다. AI 애플리케이션과 외부 시스템(데이터·도구·워크플로우)을 잇는 **열린 표준**입니다. MCP 공식 문서는 스스로를 **"AI 애플리케이션용 USB-C 포트"**라고 비유합니다. USB-C가 전자기기를 하나의 규격으로 연결하듯, MCP는 AI 애플리케이션과 외부 시스템을 하나의 규격으로 잇습니다.

**와이파이 공유기 비유**가 더 직관적입니다. 공유기가 어떤 프로토콜로 신호를 바꾸는지 몰라도 비밀번호만 치면 인터넷이 됩니다. 커넥터도 마찬가지입니다. MCP가 뭔지 몰라도, **클릭해서 로그인·권한 허용만 하면** 연결됩니다. 프로토콜을 외우는 건 개발자 몫이고, 사용자는 공유기 비밀번호를 치는 사람입니다.

> **여기서 한 가지, 정확히 바로잡습니다.** 구술 중에 "아이디·패스워드를 저장한다"고 표현한 부분이 있는데, 실제로 커넥터는 보통 아이디·비밀번호를 직접 저장하는 게 아닙니다. **OAuth 로그인으로 접근 권한 토큰을 허용**하는 방식입니다. 내가 해당 서비스(Gmail·Notion 등)의 로그인 화면에서 승인하면, 서비스가 Claude에 **제한된 권한 토큰**을 발급합니다. 비밀번호는 서비스에만 남고 Claude에는 가지 않습니다. 연결을 해제(Disconnect)하면 그 토큰도 끊어집니다. 참고로 커스텀 커넥터를 만들 때는 인증 방식을 **OAuth / API 키 / 로그인 없음** 중에서 고를 수 있습니다.

![슬라이드 6 — MCP와 OAuth](assets/posts/claude-connectors-mcp-intro/slide-06.jpg)

## 6. 커넥터 없을 때 vs 있을 때 — Before / After

말로 설명하는 것보다 나란히 놓으면 차이가 큽니다.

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

![슬라이드 7 — Before / After 비교](assets/posts/claude-connectors-mcp-intro/slide-07.jpg)

## 7. 공식 커넥터 디렉터리와 카테고리

Claude의 **커넥터 디렉터리(Connectors Directory)** 는 claude.ai·Claude Desktop·모바일·Claude Code·Cowork이 **같은 카탈로그**를 씁니다. 각 커넥터는 **Verified(Anthropic이 개발자 확인)** 와 **Community(커뮤니티)** 등급으로 나뉘고, 카테고리별로 찾거나 전체 목록을 훑을 수 있습니다. 공식 문서는 총 개수를 고정해 밝히지 않지만, 2026년 말 외부 집계 기준으로 **1,000종 안팎**이 등록되어 있을 만큼 계속 늘고 있습니다.

실제로 디렉터리에서 Verified로 확인되는 대표 커넥터를 묶어 보면 이렇습니다.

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

그 밖에 Figma, Atlassian(Jira·Confluence), Asana, Dropbox, Zoom 등도 Verified로 올라와 있습니다. 카테고리 이름은 앱 버전에 따라 조금씩 다르게 보일 수 있습니다(예: "파일 및 문서", "이메일 및 메시지", "디자인 및 미디어").

![슬라이드 8 — 공식 커넥터 디렉터리와 카테고리](assets/posts/claude-connectors-mcp-intro/slide-08.jpg)

## 8. 핵심 원칙 — 전부 연결할 필요 없다

디렉터리를 열면 수백~1,000종이 넘습니다. 그렇다고 **전부 연결하면 안 됩니다.** 1인 건축사사무소는 내가 실제로 쓰는 **2~3개**면 충분합니다.

- **추천 조합**: Gmail + Notion + Google Drive(또는 Microsoft 365)
- 렌더링이 필요한 날: Canva를 하나 더. 일정까지 손대고 싶으면 Google Calendar.
- 많이 연결할수록 대화마다 도구가 차지하는 공간이 커집니다. 공식 도움말도 **10개 이상 켜 둘 때는 "필요할 때 불러오기(On demand)" 모드**를 권합니다.
- 안 쓰는 커넥터는 **연결 해제**합니다. 필요할 때 다시 연결하면 됩니다.
- 시작은 늘 **"내가 매일 복사·붙여넣기 하는 일" 하나**를 고르는 것부터입니다.

![슬라이드 9 — 전부 연결할 필요 없다](assets/posts/claude-connectors-mcp-intro/slide-09.jpg)

## 9. Claude 데스크톱에서 커넥터 연결하기 — 4단계

공식 도움말(2026-12-22 갱신) 기준으로 정리했습니다.

1. **① 채팅창 아래 `+` 버튼 클릭** — 채팅 입력창 왼쪽 아래의 `+`를 누릅니다(또는 `/`를 입력해 메뉴를 엽니다).
2. **② Connectors → Manage connectors** — 메뉴에서 **Connectors(커넥터)** 에 마우스를 올리고 **Manage connectors**를 선택한 뒤, Connectors 옆의 **`+`**를 누릅니다.
3. **③ 디렉터리에서 서비스 선택** — 카테고리로 찾거나 검색해서 **Gmail·Notion** 같은 서비스를 고르고 **Connect**(또는 Add)를 누릅니다.
4. **④ 해당 서비스 로그인 및 권한 허용(OAuth 인증)** — 서비스 로그인 화면에서 승인하면 끝입니다. **설정 파일도, API 키 입력도 없이 클릭만으로 연결**됩니다.

다른 길도 있습니다. 사이드바의 **Customize → Connectors**에서도 같은 디렉터리가 열립니다. 연결한 뒤에는 대화마다 `+` → Connectors에서 그 대화에 쓸 서비스만 켜고 끕니다. Claude가 도구를 쓰기 전에 물어보면 **Allow once(한 번 허용)** 또는 **Always allow(항상 허용)** 을 고릅니다. 커넥터 페이지에서 도구별로 **Always allow / Needs approval / Always ask / Blocked**를 정할 수 있습니다.

![Claude 데스크톱 커넥터 연결 4단계](assets/posts/claude-connectors-mcp-intro/connect-4steps.png)

![슬라이드 10 — Claude 데스크톱에서 연결하는 4단계](assets/posts/claude-connectors-mcp-intro/slide-10.jpg)

## 10. 꿀팁 — 커스텀 커넥터(Add custom connector)와 카카오톡 '나에게 보내기' 예고

목록에 없는 서비스라도 그 서비스가 **MCP를 지원**하면 **커스텀 커넥터(Add custom connector)** 로 연결할 수 있습니다.

- **방법**: Connectors 화면 → **Add → Custom → Web** → 이름과 **원격 MCP 서버 URL**(예: `https://example.com/mcp`) 입력 → 인증 설정 확인 → **Add**
- **조건**: Claude는 Anthropic의 클라우드 인프라에서 MCP 서버로 접속하므로, 서버가 **공개 인터넷에서 HTTPS(443)** 로 닿아야 합니다. 사설망·VPN 안의 서버는 그냥은 안 됩니다.
- **인증 방식**: **OAuth**, **API 키**(고정 헤더), **로그인 없음** 중에서 고릅니다.
- **요금제 제한**: 무료 플랜은 커스텀 커넥터를 **1개**까지 추가할 수 있습니다.
- 로컬 컴퓨터의 도구를 붙이는 **데스크톱 확장(Desktop extension)** 이라는 별도 길도 있습니다.

**예고** — 다른 사람이 아니라 **카카오톡 '나에게 보내기'** 용 MCP를 직접 만들어 붙이는 방법도 뒤 편에서 다룰 예정입니다. 앞에서 말씀드린 PlayMCP와 달리, 내가 필요한 기능만 담은 작은 MCP 서버를 직접 만들어 원격 MCP URL로 붙여 보는 실습이 될 것입니다.

![슬라이드 11 — 커스텀 커넥터와 카카오톡 '나에게 보내기' 예고](assets/posts/claude-connectors-mcp-intro/slide-11.jpg)

## 11. 다음 편 예고 — ⑫편 Gmail 연동 실전

다음 **⑫편**은 **Gmail 연동 실전**입니다. 연결 단계부터 시작해 **실제 메일 요약·분류·자동 정리**까지 자세히 해 보겠습니다. ⑪편이 개념과 연결이었다면, ⑫편은 Gmail로 직접 해 보는 편입니다.

![슬라이드 12 — 다음 편 예고](assets/posts/claude-connectors-mcp-intro/slide-12.jpg)

## 12. 체크리스트 & 주의사항

### 연결 전 체크리스트

- □ **매일 복사·붙여넣기 하는 일** 하나를 골랐는가? (그것부터 연결)
- □ **2~3개만** 연결했는가? (Gmail + Notion + Google Drive/Microsoft 365)
- □ 연결 전에 그 커넥터가 **무엇을 읽고 쓸 수 있는지**(read/write) 확인했는가?
- □ 로그인 화면이 **그 서비스의 진짜 도메인**인지 확인했는가? (OAuth 승인 페이지)
- □ 자동 실행(예약 작업)이 **메시지 발송·결제처럼 되돌리기 어려운 일**을 하게 되지는 않는가?
- □ 안 쓰는 커넥터는 **연결 해제(Disconnect)** 했는가?

### 주의사항 · 확인 기준

- **확인 시점**: 이 글의 커넥터 이름·카테고리·메뉴 경로는 2026-12-23 기준 Anthropic 공식 도움말·Claude Docs·마켓플레이스에서 확인한 내용입니다. 메뉴 이름과 위치는 앱 버전에 따라 달라질 수 있습니다.
- **커넥터 수**: 공식 문서는 디렉터리 총 개수를 고정해 밝히지 않습니다. "2026년 말 1,000종 안팎"은 외부 집계 기준이므로 참고값으로만 봐 주세요.
- **국내 서비스**: 네이버 메일·다음 한메일에 공식 커넥터가 없다는 점은 디렉터리에서 확인한 사항입니다. 카카오 PlayMCP는 Verified로 등록되어 있으며, 카카오톡 '나에게 보내기' 등은 도구함에 담은 MCP에 따라 달라집니다.
- **OAuth 정정**: 커넥터는 아이디·비밀번호를 저장하는 것이 아니라 OAuth 로그인으로 접근 권한 토큰을 허용하는 방식입니다. API 키가 필요한 커스텀 서버는 예외적으로 키를 헤더로 보냅니다.
- **예약 작업 요금제**: Cowork 예약 작업은 유료 플랜(Pro·Max·Ultra·Team·Enterprise)에서 제공됩니다. "Always ask"로 설정된 도구를 쓰면 예약 작업이 답을 기다리거나 그 도구 없이 끝날 수 있습니다.
- **개인정보**: 이 글에는 개인 이메일 주소·계정·이름을 넣지 않았습니다. 도해의 서비스 이름은 공개된 공식 커넥터 이름만 사용했습니다.

## 13. 마무리

- **⑪편의 한 줄**: ⑩편까지는 로컬 폴더 안이었다면, ⑪편은 **에이전트에게 손과 발(커넥터)** 을 달아 주는 이야기입니다.
- **병목은 복사·붙여넣기** — 이메일 요약, Notion 회의록 정리에서 사람이 하던 그 일을 없앱니다.
- **MCP** — 앤트로픽이 2024년 11월 공개한 공개 표준. 와이파이 공유기처럼, 프로토콜을 몰라도 **클릭과 OAuth 로그인**으로 연결됩니다.
- **Before / After** — "오늘 온 메일 요약해 줘", "방금 회의 내용을 Notion 프로젝트에 정리해 줘" 한 마디.
- **디렉터리** — 커뮤니케이션(Gmail·Slack·Microsoft 365), 문서(Notion·Google Drive), 디자인·CAD·일정(Canva·Google Calendar·Blender·Autodesk Fusion·Trimble SketchUp), 국내 PlayMCP.
- **전부 연결하지 않습니다.** 1인 건축사는 2~3개면 충분합니다.
- **연결 4단계** — `+` → Connectors → 디렉터리에서 선택 → OAuth 로그인·권한 허용.
- **다음 편 예고** — ⑫편 Gmail 연동 실전.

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

> 이 글의 슬라이드 12장은 제미나이 노트북(Gemini Notebook) 발표자 슬라이드로 만들었습니다. 도해 2장(Before/After, 연결 4단계)은 공식 도움말을 바탕으로 직접 그린 설명용 모식도입니다.
