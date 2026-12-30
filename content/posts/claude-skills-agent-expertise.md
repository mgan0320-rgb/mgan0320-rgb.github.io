---
title: [클로드랑 친해지기 ⑯] 스킬(Skill): 에이전트에게 전문성 부여하기 — 3가지 유형·SKILL.md·클로드로 스킬 만들기
date: 2026-12-23
category: AI·자동화
sub_category: 클로드랑 친해지기
tags: 클로드, Claude, 스킬, Skill, SKILL.md, skill-creator, 빌트인, 커스텀, 파트너, 커넥터, 에이전트, Agent Skills, 마크다운, 업무자동화, AI에이전트, 경비정산, 영수증, 프롬프트
summary: 같은 말을 또 했다. 이 순서대로 해 줘. 이 표 모양으로 해 줘. 매번 시키는 말을 한 번만 적어 두면 AI가 알아서 꺼내 쓴다. 그것이 스킬이다. 만드는 법과, 내려받아 바로 쓸 수 있는 영수증 정리 스킬을 담았다.
cover: assets/posts/claude-skills-agent-expertise/cover.jpg
cover_alt: 클로드랑 친해지기 ⑯ — 스킬(Skill): 에이전트에게 전문성 부여하기
slug: claude-skills-agent-expertise
order: 42
---

영수증을 정리해 달라고 한다. 날짜부터 적어 달라고 한다. 부가세 칸도 달라고 한다. 다음 달에 또 시킨다. 칸 순서가 달라졌다. 다시 처음부터 말한다. 한 번만 가르치면 안 될까.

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
- [⑮편](/posts/claude-fireflies-connector-wrapup/): Fireflies로 회의 받아쓰기, 커넥터 4종 모아 보기

이번 **⑯편**은 **스킬(Skill)** 이다. 앞에서 커넥터로 AI에게 손과 발을 달아 주었다. 커넥터는 Claude를 다른 프로그램과 이어 주는 선이다. 이제는 **일하는 방법을 적은 설명서**를 준다. 한 번 가르치면 다음부터 알아서 꺼내 쓴다. 스킬의 3가지 종류(빌트인·커스텀·파트너), `SKILL.md`라는 파일의 생김새, 그리고 **클로드에게 스킬을 만들어 달라고 하는 방법**을 차례로 본다.

> **확인 기준 안내.** 이 글은 Anthropic Claude Docs(Agent Skills), Claude Help Center(스킬 관련 문서), Agent Skills 공개 표준(`agentskills.io`), `anthropics/skills` GitHub 저장소를 **2026년 12월 23일** 기준으로 확인해 정리했다. 기능·화면·플랜 조건은 바뀔 수 있으니 설정 전에 공식 문서를 한 번 더 확인해야 한다. 개인 이름·이메일 주소·사업명·지번은 쓰지 않았고, 예시는 모두 비식별(○○)이다. 설명용 도해 2장과 노트북 발표자 슬라이드 12장, 그리고 내려받아 쓸 수 있는 스킬 샘플(ZIP)로 구성했다.

![슬라이드 1 — 클로드랑 친해지기 ⑯ 스킬(Skill)](assets/posts/claude-skills-agent-expertise/slide-01.jpg)

왼쪽 두꺼운 책이 일하는 방법을 적은 책이다. 오른쪽 쪽지에는 지난번에 손과 발을 달았다고 적혀 있다. 이번에는 이 책을 준다.

## 1. 왜 스킬이 필요한가 — "신입 직원을 6개월 차 경력직으로"

스킬을 만들면 진짜 자료 하나로 시험한다. 내가 적은 것이 어디에 쓰였는지 본다. 결과가 다르면 적은 글을 다시 읽고 고친다.

⑪~⑮편에서 AI의 **손과 발**을 달았다. 메일을 읽고, 노션에 적고, 캔바로 그리고, 회의를 녹음했다. 그런데 며칠 지나면 또 이렇게 말하게 된다.

- "이 순서대로 해."
- "이메일은 이 양식대로 써."
- "양식 다시 줘… 아, 퇴사했으니 또 달라졌네."
- "하지 말라니까 왜 해?"

할 줄은 아는데 **같은 말을 자꾸 해야** 한다. 새 직원이 오면 일하는 방법을 적은 종이를 준다. **클로드에게도 우리 사무소의 종이를 준다.** 그것이 **스킬(Skill)** 이다. 한 번 가르치면 다음에도 같은 방법으로 한다.

| | 스킬 없이 | 스킬이 있으면 |
| --- | --- | --- |
| 일 시킬 때 | "이 순서대로", "이 양식대로"를 매번 길게 지시 | "경비 정산표 만들어 줘" 한 마디 |
| 며칠 뒤 | 순서·양식이 달라져 다시 지시 | 저장해 둔 규칙을 그대로 꺼내 씀 |
| 결과물 | 매번 조금씩 다르다 | 늘 같은 양식·품질 |
| 고치고 싶을 때 | 프롬프트를 다시 씀 | 스킬 내용을 고쳐 다시 저장 |

> **한 줄 요지 — "한 번만 가르치면, 다음부터는 같은 규칙으로 알아서 꺼내 쓴다."**

새 직원은 첫날에 하나하나 묻는다. 여섯 달이 지나면 묻지 않는다. 그 사이에 배운 것을 적어 준 것이 스킬이다.

![슬라이드 2 — 왜 스킬이 필요한가](assets/posts/claude-skills-agent-expertise/slide-02.jpg)

왼쪽에는 같은 말이 빙빙 돈다. 이 순서대로, 이 양식대로. 오른쪽에서는 종이가 한 줄로 지나간다. 적어 두었기 때문이다.

## 2. 스킬의 3가지 유형 — 빌트인 · 커스텀 · 파트너

Anthropic 도움말은 스킬을 넷으로 나눈다. **앤트로픽 스킬(빌트인)**, **커스텀 스킬**, **조직 제공 스킬(Team·Enterprise)**, **파트너 스킬**이다. 혼자 쓰는 사람은 이 가운데 **3가지**를 만난다.

### ① 빌트인(Built-in) 스킬 — 앤트로픽이 기본 제공

클로드를 만든 앤트로픽이 처음부터 넣어 둔 것이다. **Excel·Word·PowerPoint·PDF** 파일을 만드는 스킬이 있다. 코드 실행과 파일 생성이 켜져 있으면 **누구에게나 저절로** 된다. 켤 것도 부를 것도 없다.

일을 시키면 화면에 **"생각 중"** 이 나온다. 눌러 펼치면 **어떤 스킬을 꺼냈는지** 보인다. "보고서를 엑셀로 정리해 줘" 하면 Excel 스킬이 나온다. "PDF로 만들어 줘" 하면 PDF 스킬이 나온다.

### ② 커스텀(Custom) 스킬 — 내가 내 계정에 만드는 맞춤형

우리 사무소의 **양식·규칙·일하는 순서**를 `SKILL.md`라는 파일에 적어 올린다. 내 계정에서만 쓴다. 언제든 내가 고친다.

- "경비 정산표는 이 열 순서로" → 경비 정산 스킬
- "과업지시서는 이 항목으로" → 과업지시서 읽기 스킬
- "아침 브리핑은 이 양식으로" → 아침 알림 스킬

### ③ 파트너(Partner) 스킬 — 서비스사가 직접 만든 전문 스킬

**Notion·Figma·Atlassian·Canva** 같은 회사가 직접 만든 스킬이다. **스킬 디렉터리(Skills Directory)** 라는 목록에서 설치한다. **그 회사의 커넥터와 함께 쓰면 더 좋다.** 2025년 12월에 Anthropic이 스킬 만드는 약속을 누구나 쓰게 내놓았다. 이 목록도 그때 열렸다.

- 목록에서 받은 스킬은 **읽기만 된다.** 고치려면 **한 벌을 내려받아 고치고** 내 스킬로 다시 올린다.
- 설치는 `Customize`(또는 `Plugins`) → `Skills` 탭 → Discover → 원하는 스킬 `Add`다. 설치하면 켜져 있다.

| 구분 | 빌트인 | 커스텀 | 파트너 |
| --- | --- | --- | --- |
| 만든 사람 | 앤트로픽 | 나 | Notion·Figma·Atlassian·Canva 등 |
| 예 | Excel·Word·PowerPoint·PDF | 사무소 양식·규칙 스킬 | Notion 스킬, Figma 스킬 |
| 어디서 | 자동 적용 | 내 계정에 업로드 | 스킬 디렉터리에서 설치 |
| 고치기 | ✗ | ✓ 내 것 | 보기 전용 → 복사본 수정 |
| 함께 쓰면 | 문서 출력 | 우리 업무 규칙 | 해당 서비스 커넥터와 시너지 |

![슬라이드 3 — 스킬의 3가지 유형](assets/posts/claude-skills-agent-expertise/slide-03.jpg)

폴더 세 개다. 톱니는 처음부터 있는 것, 체크판은 내가 만든 것, 악수는 다른 회사가 만든 것이다. 우리 양식을 넣는 곳은 가운데다.

## 3. 커넥터 vs 스킬 — 한눈에 구분

커넥터와 스킬은 자주 헷갈린다. 한 줄로 가르면 이렇다.

| | 커넥터 (Connector) | 스킬 (Skill) |
| --- | --- | --- |
| 무엇 | **어디에 접근해** 읽고 쓰는가 — 통로 | **어떻게 일하는가** — 규칙·양식·노하우 |
| 예 | Gmail 연결, Notion 연결, Canva 연결 | "이메일을 이 표 양식으로 요약" |
| 없으면 | 메일에 접근 자체를 못 함 | 읽어도 매번 다르게 요약함 |
| 비유 | 출입증·전화선 | 업무 매뉴얼 |
| 함께 쓰면 | MCP 커넥터는 **도구**를 주고 | 스킬은 **그 도구를 쓰는 방법**을 가르친다 |

Gmail 커넥터가 있으면 메일을 **읽을 수 있다.** 어떤 모양으로 줄일지는 **스킬**이 알려 준다. 커넥터는 문을 열어 주고, 스킬은 들어가서 할 일을 알려 준다.

> **비슷한 것들과의 차이.** **프로젝트**는 항상 로드되는 정적인 배경 지식이고, **스킬**은 필요할 때만 꺼내 쓰는 절차 지식이다. **사용자 지정 지침**은 모든 대화에 적용되지만, 스킬은 관련 있는 작업일 때만 로드된다. 그래서 스킬은 많이 설치해도 평소에는 이름과 설명만 컨텍스트에 올라간다(스킬당 약 100토큰).

![슬라이드 4 — 커넥터 vs 스킬](assets/posts/claude-skills-agent-expertise/slide-04.jpg)

왼쪽에는 다리, 오른쪽에는 펼친 책이 있다. 가운데 퍼즐이 맞물린다. 다리로 건너가고, 책을 보며 일한다.

## 4. `SKILL.md` 구조 — 프런트매터 + 마크다운 본문

가장 중요한 파일은 `SKILL.md` 한 장이다. 두 부분으로 되어 있다.

1. **맨 윗부분(YAML 프런트매터)**: `---`와 `---` 사이다. 스킬의 이름과 설명을 적는다
2. **아랫부분(마크다운 본문)**: AI가 따라 할 방법을 적는다. 마크다운은 `#`나 `-` 같은 기호로 제목과 목록을 나타내는 간단한 글쓰기다

```markdown
---
name: expense-receipt-organizer
description: 영수증·경비 내역을 날짜, 사용처, 항목, 내용, 공급가액, 부가세, 합계 열의 엑셀 정산표로 변환한다. 세무사 제출용 경비 정산표, 영수증 정리, 출장 경비 정리 요청을 받을 때 사용한다.
---

# 경비·영수증 정산표 변환

## 언제 사용하나
- "영수증 정리해 줘", "경비 정산표 만들어 줘"

## 출력 형식
| 날짜 | 사용처 | 항목 | 내용 | 공급가액 | 부가세 | 합계 |

## 절차
1. 입력에서 거래 건을 뽑는다 …
```

### 프런트매터 필드

Agent Skills 공개 표준(`agentskills.io/specification`)과 Claude Docs에 적힌 것이다.

| 필드 | 필수 | 규칙 |
| --- | --- | --- |
| `name` | **필수** | 64자 이하. 소문자 영문·숫자·하이픈만. 하이픈으로 시작·끝·연속 불가. **폴더 이름과 같아야** 한다 |
| `description` | **필수** | 1,024자 이하, 비어 있으면 안 된다. **무엇을 하는지 + 언제 쓰는지**를 모두 적는다 |
| `license` | 선택 | 라이선스 이름 또는 번들 라이선스 파일 참조 |
| `compatibility` | 선택 | 500자 이하. 환경 요구 사항(패키지·네트워크 등) |
| `metadata` | 선택 | 임의 키-값 맵 (예: author, version) |
| `allowed-tools` | 선택 | 미리 승인된 도구 목록(실험적) |

> **`dependencies`는 어디에 적나.** Claude Help Center의 "How to create custom skills" 문서에는 선택 필드 `dependencies`(예: `python>=3.8, pandas>=1.5.0`)가 안내되어 있다. 반면 공개 표준의 프런트매터 목록에는 `dependencies`가 없고 환경 요구 사항은 `compatibility`에 적는다. Claude Code 문서도 claude.ai 업로드에서 쓸 수 있는 필드를 `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools` 여섯 가지로 적는다. 그래서 이 글의 예제 스킬은 `compatibility`에 필요 패키지를 적었다.

### 가장 중요한 것은 `description`

AI는 **이 설명을 보고 꺼내 쓸지 말지 정한다.** 흐릿하게 쓰면 엉뚱할 때 나오거나, 필요할 때 안 나온다. 그래서 무엇을 하는지만 적지 않는다. **어떤 말이 나오면 꺼내야 하는지, 무엇을 받아 무엇을 내놓는지**도 적는다.

```text
✗ 나쁜 예:  "경비 정산을 도와줍니다."
✓ 좋은 예:  "영수증·경비 내역을 날짜, 사용처, 항목, 내용, 공급가액, 부가세, 합계 열의
            엑셀 정산표로 변환한다. 세무사 제출용 경비 정산표, 영수증 정리, 출장 경비 정리,
            지출 증빙 정리 요청을 받을 때 사용한다. 금액이 불명확하면 '확인 필요'로 표시한다."
```

Claude Docs도 같은 말을 한다. "`description`은 **무엇을 하는지와 언제 사용할지**를 모두 담아야 하며, 그러지 않으면 Claude가 알아보지 못한다." 쓰면 안 되는 것도 있다. `name`·`description`에는 **XML 태그(`<`, `>`)** 를 쓰지 않는다. `name`에는 `anthropic`·`claude`라는 말을 쓰지 않는다.

![슬라이드 5 — SKILL.md 구조와 description](assets/posts/claude-skills-agent-expertise/slide-05.jpg)

왼쪽이 파일 속이다. 위쪽에 이름과 설명, 아래쪽에 방법이 있다. 오른쪽 빨간 칸과 초록 칸을 견준다. 초록 칸은 언제 꺼내는지까지 적었다.

## 5. 폴더 구조와 선택 파일 — `scripts` · `references` · `assets`

스킬은 **폴더 하나**다. `SKILL.md` 하나만 있어도 된다. 일이 복잡하면 아래 폴더를 더한다.

```text
expense-receipt-organizer/
├── SKILL.md                    ← 필수: 프런트매터 + 마크다운 매뉴얼
├── references/
│   └── expense-categories.md   ← 보충 문서: 필요할 때만 읽는다
├── assets/
│   ├── expense-sheet-template.csv   ← 빈 양식(템플릿)
│   └── example-items.json           ← 입력 예시
└── scripts/
    └── make_expense_xlsx.py    ← 실행 코드: Claude가 실행하고 결과만 읽는다
```

| 폴더 | 무엇을 넣나 | 언제 로드되나 |
| --- | --- | --- |
| `scripts/` | 파이썬 스크립트·실행 코드 | 필요할 때 실행. 코드 자체는 컨텍스트에 안 들어가고 **출력만** 들어온다 |
| `references/` | 상세 문서, 분류 표, 매뉴얼 보충 | 필요할 때만 읽는다 |
| `assets/` | 템플릿, 이미지, 조회표, 스키마 | 출력에 쓸 때만 읽는다 |

한꺼번에 다 읽지 않는다. 세 번에 나누어 읽는다. 이것을 **프로그레시브 디스클로저(progressive disclosure)** 라고 한다. ① 이름과 설명(약 100토큰, 늘) → ② `SKILL.md` 본문(쓸 때만, 5,000토큰 이하 권장) → ③ 딸린 자료(필요할 때만). 토큰은 AI가 글을 세는 단위다. 책꽂이의 책을 제목만 보다가 필요한 것만 펼치는 것과 같다. 그래서 자료가 많아도 평소에는 자리를 차지하지 않는다.

### 코드 실행과 플랜 — 실제로 쓸 수 있나

- **스킬은 코드 실행(Code execution and file creation)이 켜져 있어야** 된다.
- **Free·Pro·Max·Ultra·Team·Enterprise 모두** 스킬을 쓸 수 있다. Anthropic 도움말에서 보았다.
- 코드 실행은 **Free·Pro·Max·Ultra에서는 처음부터 켜져 있다.** **Team은 회사 전체에 켜져 있고 소유자가 끌 수 있다.** **Enterprise는 새로 만든 조직이면 켜져 있다. 다만 인터넷 연결은 꺼져 있다.**
- 켜는 곳: Free·Pro·Max·Ultra는 **Settings > Capabilities**에서 `Code execution and file creation`(새 화면에서는 `Create and edit files`)을 본다. 꺼져 있으면 스킬이 회색이다.
- **딸린 프로그램(패키지)**: 앤트로픽의 문서 스킬은 **pandas·numpy·matplotlib** 같은 파이썬 꾸러미를 쓴다. 파이썬은 컴퓨터에게 일을 시키는 말이다. Claude와 Claude Code는 스킬을 부를 때 **PyPI·npm**에서 꾸러미를 받을 수 있다. **API로 쓰는 스킬은 그때 받지 못한다.** 미리 있는 것만 쓴다.
- 프로그램이 있는 자리는 `python3 ${CLAUDE_SKILL_DIR}/scripts/make_expense_xlsx.py`처럼 적는다. Claude Code와 Cowork이 `${CLAUDE_SKILL_DIR}`를 스킬 폴더 자리로 바꾼다. claude.ai 채팅에서는 폴더가 통째로 옮겨진다. 그래서 `scripts/render.py`처럼 짧은 자리도 함께 적어 둔다.
- **ZIP 모양**: **스킬 폴더가 맨 위에** 있어야 한다. `expense-receipt-organizer-skill.zip`을 열면 `expense-receipt-organizer/SKILL.md`가 나와야 한다. 파일만 덩그러니 있으면 안 된다.

![슬라이드 6 — 폴더 구조와 코드 실행](assets/posts/claude-skills-agent-expertise/slide-06.jpg)

왼쪽 폴더 안에 '필수'라고 붙은 것은 SKILL.md 하나다. 오른쪽에는 켜는 단추가 있다. 이것이 꺼져 있으면 아무것도 안 된다.

## 6. 실습 ① — 수동으로 만드는 방법 (구조 이해용, 짧게)

바탕화면에 폴더를 만든다. 메모장으로 `SKILL.md`를 쓴다. 폴더째 ZIP으로 묶어 올린다. **이렇게 생겼다는 것만 알면 된다.**

1. 바탕화면에 폴더 하나를 만든다. 폴더 이름이 곧 `name`이다 (예: `expense-receipt-organizer`)
2. 메모장으로 그 안에 `SKILL.md`를 쓴다. 위에 `---` 부분, 아래에 방법을 적는다
3. 폴더째 ZIP으로 묶는다. 폴더에서 오른쪽 단추 → `ZIP 파일로 압축` (폴더가 맨 위에 오게)
4. Claude에 올린다. `Plugins`(또는 `Customize`) → `Skills` → `Add` → `Upload skill` → ZIP 고르기 → 켜기

직접 해 보면 자주 틀린다. ZIP 모양이 다르거나, 윗부분을 잘못 쓰거나, 글자가 깨진다. 그래서 다음 방법을 쓴다.

## 7. 실습 ② — 가장 쉬운 방법: 클로드에게 "스킬 만들어 줘" (Skill Creator)

우리는 IT 전문가가 아니다. 그래서 **클로드에게 말로 만들어 달라고 한다.** **스킬이 스킬을 만든다.** Anthropic이 만든 **`skill-creator`** 라는 스킬이 그 일을 한다.

`skill-creator`는 무엇을 하고 싶은지 나에게 묻는다. `SKILL.md`와 폴더를 만든다. 시험할 말을 만들어 잘 되는지 보는 일도 돕는다. 공식 문서도 "Claude가 스킬 초안을 함께 쓰게 하려면 **`skill-creator` 스킬을 쓰라고 요청**한 뒤, 나온 결과를 고치라"고 한다.

### 켜는 순서

1. **Settings > Capabilities**에서 `Code execution and file creation`을 켠다
2. **Customize > Skills**에서 `skill-creator`를 켠다 (Anthropic이 만들었다고 나온다)
3. 말로 시킨다: "`skill-creator`로 ○○ 스킬을 만들어 줘"

### 4단계 — 말로 요청 → 초안 → 검토·저장 → 재사용·업데이트

| 단계 | 하는 일 | 비고 |
| --- | --- | --- |
| **① 말로 요청** | "영수증·경비 내역을 엑셀 정산표로 바꾸는 스킬을 만들어 줘" | 입력·출력·트리거를 함께 말하면 좋다 |
| **② 초안 생성** | `SKILL.md`·폴더 구조·`description`·리소스·ZIP까지 만들어 준다 | 이름·설명·절차가 초안으로 나온다 |
| **③ 검토·저장** | 내용을 읽어 보고 마음에 들면 업로드(ZIP → Skills) | description이 정확한지 본다 |
| **④ 재사용·업데이트** | 반복 업무에서 꺼내 쓰고, 안 맞는 부분은 다시 고쳐 달라고 한다 | ④에서 다시 ①로, 쓰면서 계속 다듬는다 |

> **팁 — `skill-creator`는 쓰면 쓸수록 나아진다.** 대화에서 테스트 프롬프트를 하나씩 돌려 보고 결과를 보여 주고, 마음에 안 들면 수정한다. Cowork과 Claude Code에서는 스킬이 없는 기준선(baseline)과 비교해 통과율·시간·토큰 수도 보여 준다.

```text
skill-creator로 우리 사무소 경비 정산 스킬을 만들어 줘.
영수증·경비 내역을 날짜, 사용처, 항목(교통비·식비·소모품비 등), 내용,
공급가액, 부가세, 합계 열의 엑셀 정산표로 바꾸는 스킬이야.
세무사 제출용이고, 금액이 불명확하면 지어내지 말고 "확인 필요"로 표시해 줘.
```

![클로드에게 스킬 만들어 달라고 하기 — skill-creator 4단계](assets/posts/claude-skills-agent-expertise/skill-creator-workflow.png)

왼쪽 회색은 손으로 만드는 길, 오른쪽은 말로 만드는 길이다. 우리는 오른쪽으로 간다. 맨 아래 남색 칸의 말을 그대로 복사해 쓴다.

![슬라이드 7 — 클로드에게 스킬 만들어 달라고 하기](assets/posts/claude-skills-agent-expertise/slide-07.jpg)

번호 네 개를 따라간다. 말하고, 초안을 받고, 읽고 묶고, 다시 쓴다. 3번의 빨간 글씨를 조심한다. 폴더째 묶어야 한다.

## 8. 샘플 스킬 — 경비·영수증 정산 스킬 (세무사 제출용)

건축사사무소는 달마다, 석 달마다 **영수증을 정리한다.** 그래서 이것으로 스킬 하나를 만들어 두었다. 아래 ZIP을 내려받아 클로드에 올리면 바로 쓴다.

- **[경비·영수증 정산 스킬 다운로드 (ZIP, 6.7KB)](/assets/downloads/claude-skills-agent-expertise/expense-receipt-organizer-skill.zip)**: `expense-receipt-organizer/` 폴더째 들어 있다. `SKILL.md` · `references/expense-categories.md` · `assets/expense-sheet-template.csv` · `assets/example-items.json` · `scripts/make_expense_xlsx.py`

### 스킬이 하는 일

- **넣는 것**: 영수증 사진·PDF, 카드 문자, 메모, 표로 된 글
- **나오는 것**: 엑셀 정산표. 칸 순서는 **날짜 · 사용처 · 항목 · 내용 · 공급가액 · 부가세 · 합계**다. 공급가액은 세금을 뺀 값이다
- **나누기**: 교통비 · 식비 · 소모품비 · 인쇄·도서비 · 통신비 · 교육·강의비 · 접대비 · 기타
- **돈 계산**: 부가세가 든 값만 있으면 `부가세 = 합계 ÷ 11`을 반올림한다. `공급가액 = 합계 − 부가세`다. 세금이 없는 것(면세)이나 간이영수증은 부가세 0 또는 "확인 필요"다
- **약속**: 모르는 돈·가게·날짜는 지어내지 않고 **"확인 필요"** 라고 적는다. 세금에 관한 판단(공제가 되는지, 어느 항목인지)은 하지 않는다. "세무사 확인"이라고 적는다

### `SKILL.md` 앞부분

```markdown
---
name: expense-receipt-organizer
description: 영수증·경비 내역을 날짜, 사용처, 항목, 내용, 공급가액, 부가세, 합계 열의
  엑셀 정산표로 변환한다. 세무사 제출용 경비 정산표, 영수증 정리, 출장 경비 정리,
  지출 증빙 정리 요청을 받을 때 사용한다. 사진이나 텍스트로 받은 영수증의 금액이
  불명확하면 지어내지 말고 "확인 필요"로 표시한다.
compatibility: Python 3와 openpyxl이 필요합니다. 엑셀 정산표는 빌트인 Excel 스킬로
  만들거나 scripts/make_expense_xlsx.py로 만듭니다.
metadata:
  author: 미지안 블로그 예제
  version: "1.0"
---

# 경비·영수증 정산표 변환 (expense-receipt-organizer)

## 언제 사용하나
- "영수증 정리해 줘", "경비 정산표 만들어 줘", "출장 경비 엑셀로 정리해 줘"
…
```

### 결과 예시

**넣은 것**: `2026-12-05 ○○택시 ○○역→○○ 사무소 12,000원` / `2026-12-05 ○○식당 점심 식대 44,000원` / `2026-12-06 ○○문구 A4 용지·토너 33,000원`

| 날짜 | 사용처 | 항목 | 내용 | 공급가액 | 부가세 | 합계 |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-05 | ○○택시 | 교통비 | ○○역→○○ 사무소 | 10,909 | 1,091 | 12,000 |
| 2026-12-05 | ○○식당 | 식비 | 점심 식대 | 40,000 | 4,000 | 44,000 |
| 2026-12-06 | ○○문구 | 소모품비 | A4 용지·토너 | 30,000 | 3,000 | 33,000 |
| **합계** | | | | **80,909** | **8,091** | **89,000** |

항목마다 더하면 교통비 12,000 · 식비 44,000 · 소모품비 33,000이다. 확인 필요 항목은 없다.

### 업로드하고 써 보는 순서

1. 위 ZIP을 내려받는다.
2. Claude에서 `Plugins`(또는 `Customize`) → `Skills` → `Add` → `Upload skill` → ZIP 고르기 → 올린 뒤 켜기
3. 시켜 본다. "이 영수증들 경비 정산표로 정리해 줘" → "생각 중"을 펼쳐 스킬이 나왔는지 본다.
4. 나오지 않으면 `description`의 말을 고친다. 아니면 "경비 정산 스킬 써서 정리해 줘"처럼 이름을 부른다.

> **스크립트 직접 돌려 보기.** `scripts/make_expense_xlsx.py`는 행 목록(JSON)을 받아 정산표·항목별 소계·확인 필요 3개 시트의 엑셀을 만든다: `python3 expense-receipt-organizer/scripts/make_expense_xlsx.py expense-receipt-organizer/assets/example-items.json expense-sheet.xlsx`. 빌트인 Excel 스킬이 켜져 있으면 스킬이 알아서 엑셀 파일을 만들어 주므로, 스크립트는 코드 실행 환경에서 같은 결과를 재현할 때 쓴다.

![슬라이드 8 — 경비·영수증 정산 스킬 예시](assets/posts/claude-skills-agent-expertise/slide-08.jpg)

왼쪽 구겨진 종이에 적힌 한 줄이 오른쪽에서 표의 한 줄이 된다. 가운데 초록 칸이 스킬이다. 가게와 지역 이름은 예시다.

## 9. 그 밖의 스킬 아이디어 — 과업지시서 분석, 매일 브리핑 → Notion

한 번 만들어 두고, 쓰면서 마음에 안 드는 곳만 고친다.

| 스킬 | 하는 일 | 입력 → 출력 |
| --- | --- | --- |
| **과업지시서 분석** | 과업 범위·산출물·일정·제출 형식·평가 기준을 표로 뽑는다 | 과업지시서 PDF·HWP → 분석 표 + 확인 필요 항목 |
| **매일 브리핑 → Notion 정리** | 아침 일정·급한 메일·할 일을 정해진 양식으로 Notion 일일 브리핑 페이지에 기록한다 | Gmail·Calendar 커넥터 → Notion 페이지 |
| **이메일 요약** | Gmail에서 읽어 온 메일을 정해진 표 양식으로 요약한다 | 메일 3~5건 → 핵심·기한·할 일 표 |
| **회의록 정리** | 전사본을 핵심 요약·결정 사항·액션 아이템 체크리스트로 바꾼다 | 전사본 → 회의록 + 액션 아이템 |

```text
과업지시서를 읽고 과업 범위, 산출물, 일정, 제출 형식, 평가 기준을 표로 뽑는 스킬을 만들어 줘.
근거가 없는 항목은 지어내지 말고 "확인 필요"로 표시하게 해 줘.

매일 아침 일정과 급한 메일 3건을 요약해서 Notion 일일 브리핑 페이지에 기록하는 스킬을 만들어 줘.
```

![슬라이드 9 — 스킬 아이디어](assets/posts/claude-skills-agent-expertise/slide-09.jpg)

카드 네 장이 다음에 만들 스킬이다. 저마다 '출력'이 적혀 있다. 무엇이 나오는지부터 정한다.

## 10. 여러 스킬 조합 — 시나리오 설계와 복잡한 작업

스킬은 하나씩 부르지 않아도 된다. **필요한 것끼리 알아서 모인다.** 큰일 하나를 여럿이 나누어 한다.

| 조합 | 흐름 |
| --- | --- |
| **과업지시서 분석 + 빌트인 Excel + 빌트인 PDF** | 과업지시서를 읽고(커스텀) → 과업 표를 엑셀로 정리(빌트인) → PDF 보고서로 출력(빌트인) |
| **아침 브리핑 + Notion 파트너 스킬 + Gmail 커넥터** | 일정·메일 수집(커넥터) → 정해진 양식으로 요약(커스텀) → Notion에 기록(파트너) |
| **경비 정산 + 빌트인 Excel** | 영수증 정리(커스텀) → 정산표 엑셀 생성(빌트인) |

### 내 업무에 맞는 스킬 시나리오 설계 6단계

1. **되풀이하는 일을 찾는다.** 매주, 매달 같은 말로 다시 설명하는 일이다
2. **무엇을 받아 무엇을 내놓는지 한 문장으로 쓴다.** "○○를 받아 △△ 표로 바꾼다"
3. **그 문장을 `description`에 넣는다.** 무엇을 하는지와 언제 꺼내는지를 쓴다
4. **클로드에게 만들게 한다.** "skill-creator로 ○○ 스킬 만들어 줘"
5. **시험한다.** 평소에 쓰는 말로 시켜서 나오는지 본다
6. **고친다.** 안 맞는 곳만 다시 고쳐 달라고 한다

> **한 스킬은 한 가지 일에 집중.** 큰 일은 스킬 여러 개로 나누는 게 조합하기 쉽다. Anthropic 문서도 "여러 개의 집중된 스킬이 하나의 큰 스킬보다 잘 조합된다"고 안내한다.

![슬라이드 10 — 여러 스킬 조합과 시나리오 설계](assets/posts/claude-skills-agent-expertise/slide-10.jpg)

스킬이 블록처럼 끼워진다. 윗줄은 읽고, 표로 만들고, PDF로 뽑는다. 색이 다른 것은 만든 곳이 다르다는 뜻이다.

![스킬 3가지 유형 · 커넥터 vs 스킬 · SKILL.md 구조](assets/posts/claude-skills-agent-expertise/skills-3types-and-structure.png)

이 글을 한 장에 모았다. 위는 스킬 세 종류, 가운데는 커넥터와 스킬, 아래는 폴더와 파일 속이다. 만들 때 옆에 펼쳐 둔다.

## 11. 체크리스트 · 트러블슈팅 · 보안

**만들기 전에 본다.**

- □ **코드 실행과 파일 생성**이 켜져 있나? Settings > Capabilities에서 본다 (팀·기업은 회사 설정)
- □ `skill-creator`를 켰나? Customize > Skills에서 본다
- □ 스킬이 **되풀이하는 일 한 가지**만 하나?
- □ `description`에 **무엇을 + 언제 + 받는 것과 내놓는 것**이 있나?
- □ `name`이 폴더 이름과 같나? (소문자·숫자·하이픈)
- □ `SKILL.md`가 500줄보다 짧은가? 긴 자료는 `references/`로 옮겼나?
- □ ZIP은 **스킬 폴더가 맨 위에** 있나?
- □ 예시와 시키는 말에 사람 이름·이메일·사업명이 없나? (○○로 가리기)

**안 되면 이 순서로 본다.**

- **스킬이 안 보인다 / 회색이다**: 코드 실행과 파일 생성이 꺼져 있을 수 있다. Free·Pro·Max·Ultra는 Settings > Capabilities, Team·Enterprise는 회사 설정(Owner)에서 켠다.
- **Claude가 스킬을 안 쓴다**: 스킬이 켜져 있는지, `description`에 "무엇을 + 언제"가 있는지 본다. 더 또렷하게 말해 본다. 그래도 안 되면 "○○ 스킬 써서 해 줘"라고 이름을 부른다.
- **올리는 메뉴가 없다**: Team·Enterprise는 소유자가 `User-created skills`를 꺼 두었을 수 있다. Enterprise에서는 내 역할에 `Create skills`가 없을 수 있다.
- **적은 것이 무시된다**: 모두가 함께 쓰는 여섯 칸(`name`·`description`·`license`·`compatibility`·`metadata`·`allowed-tools`)만 쓰는 것이 안전하다.
- **프로그램이 안 돈다**: 필요한 꾸러미(openpyxl 등)가 없거나 인터넷 연결이 꺼져 있을 수 있다. Enterprise는 처음에 꺼져 있다.

**조심할 것**

- **믿을 수 있는 스킬만 켠다.** 남이 만든 스킬은 `SKILL.md`와 프로그램을 읽어 본 뒤 켠다. 나쁜 스킬은 내 자료를 빼낼 수 있다.
- **비밀번호와 비밀 열쇠(API 키)를 넣지 않는다.** 스킬 파일을 나누면 받은 사람 모두가 본다. 다른 서비스는 커넥터로 각자 로그인한다.
- **세금 판단은 시키지 않는다.** 정리만 하게 한다. "세무사 확인"이라고 남기게 한다.
- **개인정보는 ○○로 가린다.** 예시·시키는 말·샘플 파일에 이름·연락처·계좌번호를 넣지 않는다.

![슬라이드 11 — 체크리스트·트러블슈팅·보안](assets/posts/claude-skills-agent-expertise/slide-11.jpg)

위 초록 칸은 잘 돌게 하는 것, 아래 빨간 칸은 조심할 것이다. 비밀번호를 넣지 말라는 줄을 꼭 읽는다.

## 12. 다음 장 예고 — ⑰편 스킬 실전 사례편

이번에는 스킬이 **무엇인지, 3가지 종류, `SKILL.md`, 클로드에게 만들어 달라고 하기**까지 했다.

다음 **⑰편**은 **스킬을 정말로 써 본 이야기**다. 우리 일에 쓸 스킬을 만들고 여럿을 이어 쓴다.

![슬라이드 12 — 다음 장 예고 ⑰편 스킬 실전 사례편](assets/posts/claude-skills-agent-expertise/slide-12.jpg)

왼쪽 아래에서 계단이 올라간다. 아래에는 이번에 한 일, 위에는 다음에 할 일이 있다. 다음에는 만든 스킬을 써 본다.

## 13. 체크리스트 & 주의사항

### 스킬 사용 전 체크리스트

- □ 스킬의 3가지 종류(빌트인·커스텀·파트너)를 말할 수 있는가?
- □ 커넥터(어디에 들어가나)와 스킬(어떻게 일하나)을 구별하는가?
- □ 코드 실행과 파일 생성이 켜져 있는가?
- □ `SKILL.md`에 `name`·`description`을 넣었는가?
- □ `description`에 "무엇을 + 언제"와 꺼낼 때의 말을 적었는가?
- □ ZIP은 폴더가 맨 위에 있는가?
- □ 샘플 스킬(`expense-receipt-organizer`)을 올려 시험해 보았는가?
- □ 되풀이하는 일 하나를 스킬로 만들기로 정했는가?

### 주의사항 · 확인 기준

- **언제 확인했나**: 2026-12-23. Anthropic Claude Platform Docs(Agent Skills 개요·작성 지침), Claude Docs(`claude.com/docs/skills/how-to`), Claude Help Center(What are skills / Use skills in Claude / How to create custom skills / Create and edit files with Claude / Browse skills, connectors, and plugins), Agent Skills 공개 표준(`agentskills.io/specification`), `anthropics/skills` 저장소에서 보았다.
- **맨 윗부분**: 꼭 써야 하는 것은 `name`·`description`이다. 써도 되고 안 써도 되는 것은 `license`·`compatibility`·`metadata`·`allowed-tools`다. Help Center에는 `dependencies`도 나온다. 그런데 공개 표준 목록에는 없다. 그래서 예제에는 `compatibility`를 썼다.
- **코드 실행**: 켜져 있어야 스킬이 된다. Free·Pro·Max·Ultra·Team·Enterprise 모두 쓸 수 있다. Free·Pro·Max·Ultra·Team은 처음부터 켜져 있다. Enterprise는 새 조직이면 켜져 있고 인터넷 연결은 꺼져 있다.
- **꾸러미**: 문서 스킬은 pandas·numpy·matplotlib 등을 쓴다. Claude와 Claude Code는 스킬을 부를 때 PyPI·npm에서 받을 수 있다. API 스킬은 받지 못한다.
- **파트너 스킬**: Notion·Figma·Atlassian·Canva 등이 목록에 있다. 받은 스킬은 읽기만 된다. 고치려면 한 벌을 내려받아 고친다.
- **가린 것**: 사람 이름·이메일 주소·사업명·자세한 지번을 넣지 않았다. 예시는 모두 이름을 가린 보통의 경우다.

## 14. 마무리

- **⑯편을 한 줄로**: **"한 번만 가르치면, 다음부터는 같은 규칙으로 알아서 꺼내 쓴다."**
- **3가지 종류**: 빌트인(처음부터 있는 Excel·Word·PowerPoint·PDF) · 커스텀(내가 만드는 `SKILL.md`) · 파트너(Notion·Figma·Atlassian·Canva가 만든 것, 목록에서 설치).
- **커넥터와 스킬**: 커넥터는 어디에 들어가는지, 스킬은 어떻게 일하는지다. 함께 쓰면 좋다.
- **`SKILL.md`**: 위에 `name`·`description`, 아래에 방법을 쓴다. **`description`이 가장 중요하다.** 무엇을, 언제 하는지 쓴다.
- **폴더**: `SKILL.md` 하나면 된다. `scripts/`·`references/`·`assets/`는 필요할 때 더한다. ZIP은 폴더가 맨 위다.
- **만드는 법**: `skill-creator`에게 말한다. ① 말하기 → ② 초안 → ③ 읽고 올리기 → ④ 다시 쓰고 고치기. **스킬이 스킬을 만든다.**
- **샘플**: 영수증 정리 스킬(`expense-receipt-organizer`)을 위 ZIP으로 바로 올려 볼 수 있다.
- **다음 편** ⑰편 **스킬을 정말로 써 본 이야기**.

다음 달에도 영수증을 정리한다. 이번에는 칸 순서를 말하지 않아도 된다. 이미 적어 두었다.

## 15. 참고 출처

- Claude Platform Docs — Agent Skills (overview): <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview>
- Claude Platform Docs — Skill authoring best practices: <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>
- Claude Docs — Create custom skills: <https://claude.com/docs/skills/how-to>
- Claude Docs — Skills overview: <https://claude.com/docs/skills/overview>
- Claude Docs — Extend Claude with skills (Claude Code): <https://code.claude.com/docs/en/skills>
- Agent Skills — Specification: <https://agentskills.io/specification>
- Agent Skills — Skill creation best practices: <https://agentskills.io/skill-creation/best-practices>
- Claude Help Center — What are skills?: <https://support.claude.com/en/articles/12512176-what-are-skills>
- Claude Help Center — Use skills in Claude: <https://support.claude.com/en/articles/12512180-using-skills-in-claude>
- Claude Help Center — How to create custom skills: <https://support.claude.com/en/articles/12512198-how-to-create-custom-skills>
- Claude Help Center — Create and edit files with Claude: <https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude>
- Claude Help Center — Browse skills, connectors, and plugins in one directory: <https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory>
- Claude Help Center — Provision and manage skills for your organization: <https://support.claude.com/en/articles/13119606-provisioning-and-managing-skills-for-your-organization>
- Claude — Skills: <https://claude.com/skills>
- Anthropic — Skills for organizations, partners, the ecosystem: <https://claude.com/resources/articles/organization-skills-and-directory>
- Anthropic Engineering — Equipping agents for the real world with Agent Skills: <https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills>
- Anthropic — The Complete Guide to Building Skills for Claude (PDF): <https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf>
- GitHub — anthropics/skills: <https://github.com/anthropics/skills>
- GitHub — anthropics/skills skill-creator SKILL.md: <https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md>
- GitHub — anthropics/claude-plugins-official skill-creator: <https://github.com/anthropics/claude-plugins-official/tree/main/plugins/skill-creator>
- GitHub — anthropics/skills Discussion #1948 (declaring external dependencies): <https://github.com/anthropics/skills/discussions/1948>

> 이 글의 슬라이드 12장은 제미나이 노트북(Gemini Notebook) 발표자 슬라이드로 만들었다. 도해 2장(스킬 3가지 유형·커넥터 vs 스킬·SKILL.md 구조, skill-creator 4단계)과 샘플 스킬(`expense-receipt-organizer`)은 공식 문서와 실무 사례를 바탕으로 직접 만든 설명용 예제다.
