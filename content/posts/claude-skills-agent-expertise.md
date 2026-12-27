---
title: [클로드랑 친해지기 ⑯] 스킬(Skill): 에이전트에게 전문성 부여하기 — 3가지 유형·SKILL.md·클로드로 스킬 만들기
date: 2026-12-23
category: AI·자동화
sub_category: 클로드랑 친해지기
tags: 클로드, Claude, 스킬, Skill, SKILL.md, skill-creator, 빌트인, 커스텀, 파트너, 커넥터, 에이전트, Agent Skills, 마크다운, 업무자동화, AI에이전트, 경비정산, 영수증, 프롬프트
summary: ⑪~⑮편의 커넥터로 에이전트에게 손과 발을 달아 줬다면, ⑯편은 스킬(Skill)로 전문성을 심는 편입니다. 커넥터가 있어도 며칠 지나면 같은 지시를 반복하게 되는 이유, 앤트로픽 기본 제공 빌트인 스킬과 내가 만드는 커스텀 스킬, 서비스사가 만든 파트너 스킬의 3가지 유형, 커넥터 vs 스킬 구분, SKILL.md의 YAML 프런트매터와 description이 가장 중요한 이유, scripts·references·assets 폴더 구조와 코드 실행·플랜별 기본 활성화, 그리고 IT 전문가가 아니어도 되는 실전 방법 — "클로드에게 스킬 만들어 달라고 하기(skill-creator)" 4단계를 정리했습니다. 건축사사무소 경비·영수증 정산표 스킬 샘플을 실제 다운로드(ZIP)할 수 있고, 과업지시서 분석·매일 브리핑 → Notion 아이디어와 여러 스킬 조합 시나리오까지 담았습니다. 다음 ⑰편은 스킬 실전 사례편입니다.
cover: assets/posts/claude-skills-agent-expertise/cover.jpg
cover_alt: 클로드랑 친해지기 ⑯ — 스킬(Skill): 에이전트에게 전문성 부여하기
slug: claude-skills-agent-expertise
order: 42
---

안녕하세요, 미지안 건축사사무소입니다.

[①편](/posts/claude-desktop-5min-setup/)에서 클로드 데스크톱 앱을 세팅했고, [②편](/posts/claude-workflow-handover-rules/)에서 폴더·이름 규칙을 정했고, [③편](/posts/claude-inspection-flow-and-folders/)에서 정기점검 13단계와 표준 폴더 트리를 만들었고, [④편](/posts/claude-cowork-folder-cleanup/)에서 코워크(Cowork)에 폴더를 통째로 맡겨 정리를 실습했고, [⑤편](/posts/claude-cowork-brief-summary/)에서 100쪽 공고서를 원페이퍼로 요약했고, [⑥편](/posts/claude-cowork-rename-convert/)에서 현장 사진·서류의 이름과 형식을 한 번에 바꿨고, [⑦편](/posts/claude-cowork-receipts-to-excel/)에서 영수증 10장을 폴더째 맡겨 엑셀까지 정리했고, [⑧편](/posts/claude-cowork-research-to-deck/)에서 리서치 한 번으로 PPT·Word·PDF 3종 보고서를 만들었고, [⑨편](/posts/claude-morning-brief-40days/)에서 평일 7:54 모닝 브리프를 40일 돌렸고, [⑩편](/posts/claude-cowork-excel-merge-analysis/)에서 양식이 다른 엑셀 5개를 병합해 면적을 분석하고 PPT 보고서까지 만들었고, [⑪편](/posts/claude-connectors-mcp-intro/)에서 커넥터(Connectors)의 개념과 MCP·연결 방법을 정리했고, [⑫편](/posts/claude-gmail-email-assistant/)에서 Gmail 커넥터를 이메일 비서 에이전트로 부려 봤고, [⑬편](/posts/claude-canva-design-agent/)에서 Canva 커넥터로 디자인 초안을 뽑았고, [⑭편](/posts/claude-notion-knowledge-agent/)에서 Notion 커넥터로 회의록·프로젝트 DB·리서치를 기록하는 에이전트를 만들었고, [⑮편](/posts/claude-fireflies-connector-wrapup/)에서 Fireflies로 회의록 전담 에이전트를 만들고 커넥터 4종을 정리했습니다.

이번 **⑯편**은 **스킬(Skill) — 에이전트에게 전문성 부여하기**입니다. 커넥터로 손과 발을 달아 줬다면, 이제 **한 번만 가르치면 같은 규칙으로 알아서 꺼내 쓰는 업무 매뉴얼**을 심어 줄 차례입니다. 스킬의 3가지 유형(빌트인·커스텀·파트너), `SKILL.md`의 구조, 그리고 **"클로드에게 스킬 만들어 달라고 하기"**를 중심으로 정리했습니다.

> **확인 기준 안내.** 이 글은 Anthropic Claude Docs(Agent Skills), Claude Help Center(스킬 관련 문서), Agent Skills 공개 표준(`agentskills.io`), `anthropics/skills` GitHub 저장소를 **2026년 12월 23일** 기준으로 확인해 정리했습니다. 기능·화면·플랜 조건은 바뀔 수 있으니 설정 전에 공식 문서를 한 번 더 확인하세요. 개인 이름·이메일 주소·사업명·지번은 쓰지 않았고, 예시는 모두 비식별(○○)입니다. 설명용 도해 2장과 노트북 발표자 슬라이드 12장, 그리고 내려받아 쓸 수 있는 스킬 샘플(ZIP)로 구성했습니다.

![슬라이드 1 — 클로드랑 친해지기 ⑯ 스킬(Skill)](assets/posts/claude-skills-agent-expertise/slide-01.jpg)

## 1. 왜 스킬이 필요한가 — "신입 직원을 6개월 차 경력직으로"

⑪~⑮편에서 커넥터로 에이전트의 **손과 발**을 달아 줬습니다. 이메일을 읽고, 노션에 적고, 캔바로 디자인하고, 회의를 녹음했습니다. 그런데 며칠만 지나면 이런 말이 나옵니다.

- "이 순서대로 해."
- "이메일은 이 양식대로 써."
- "양식 다시 줘… 아, 퇴사했으니 또 달라졌네."
- "하지 말라니까 왜 해?"

능력은 생겼는데, **매번 같은 지시를 반복**해야 합니다. 직원에게 온보딩 매뉴얼을 주듯, **클로드에게 우리 사무소의 업무 매뉴얼을 심어 두는 것** — 그것이 **스킬(Skill)**입니다. 한 번만 가르치면 다음부터는 같은 규칙으로 알아서 꺼내 씁니다. 맥락(컨텍스트)이 그대로 쌓입니다.

| | 스킬 없이 | 스킬이 있으면 |
| --- | --- | --- |
| 일 시킬 때 | "이 순서대로", "이 양식대로"를 매번 길게 지시 | "경비 정산표 만들어 줘" 한 마디 |
| 며칠 뒤 | 순서·양식이 달라져 다시 지시 | 저장해 둔 규칙을 그대로 꺼내 씀 |
| 결과물 | 매번 조금씩 다르다 | 늘 같은 양식·품질 |
| 고치고 싶을 때 | 프롬프트를 다시 씀 | 스킬 내용을 고쳐 다시 저장 |

> **한 줄 요지 — "한 번만 가르치면, 다음부터는 같은 규칙으로 알아서 꺼내 쓴다."**

신입 직원이 첫날에는 하나하나 물어보지만, 6개월 차 경력직처럼 일하게 되는 것 — 그 차이를 만드는 것이 스킬입니다.

![슬라이드 2 — 왜 스킬이 필요한가](assets/posts/claude-skills-agent-expertise/slide-02.jpg)

## 2. 스킬의 3가지 유형 — 빌트인 · 커스텀 · 파트너

Anthropic 도움말 문서는 스킬을 크게 **앤트로픽 스킬(빌트인)**, **커스텀 스킬**, **조직 제공 스킬(Team·Enterprise)**, **파트너 스킬**로 나눕니다. 개인 사용자 기준으로 실무에서 만나는 것은 **3가지 유형**입니다.

### ① 빌트인(Built-in) 스킬 — 앤트로픽이 기본 제공

앤트로픽이 만들어 제공하는 문서 생성 능력입니다. **Excel·Word·PowerPoint·PDF** 파일을 만드는 스킬이 대표적이고, 코드 실행과 파일 생성이 켜져 있으면 **모든 사용자에게 자동으로 적용**됩니다. 따로 켤 것도, 부를 것도 없습니다.

작업을 시키면 화면에 **"생각 중"** 과정이 펼쳐지는데, 그걸 펼쳐 보면 **어떤 스킬을 꺼내 쓰는지** 볼 수 있습니다. "보고서를 엑셀로 정리해 줘" 하면 Excel 스킬이, "PDF로 만들어 줘" 하면 PDF 스킬이 불려 나오는 식입니다.

### ② 커스텀(Custom) 스킬 — 내가 내 계정에 만드는 맞춤형

사무소의 **양식·규칙·프로세스**를 `SKILL.md`라는 파일로 적어 업로드하는 스킬입니다. 내 계정에서만 작동하고, 내가 원하는 대로 고칠 수 있습니다.

- "경비 정산표는 이 열 순서로" → 경비 정산 스킬
- "과업지시서는 이 항목으로" → 과업지시서 분석 스킬
- "아침 브리핑은 이 양식으로" → 브리핑 스킬

### ③ 파트너(Partner) 스킬 — 서비스사가 직접 만든 전문 스킬

**Notion·Figma·Atlassian·Canva** 같은 서비스 회사가 직접 만든 스킬입니다. **스킬 디렉터리(Skills Directory)**에서 설치하고, 해당 서비스의 **커넥터와 연결하면 시너지가 커집니다.** 2025년 12월 Anthropic이 스킬을 공개 표준으로 공개하면서 함께 연 파트너 디렉터리가 현재까지 이어지고 있습니다.

- 디렉터리에서 설치한 스킬은 **보기 전용**입니다. 고치고 싶으면 **복사본을 내려받아 수정**해 내 스킬로 다시 올립니다.
- 설치는 `Customize`(또는 `Plugins`) → `Skills` 탭 → Discover → 원하는 스킬 `Add` → 설치되면 기본으로 켜집니다.

| 구분 | 빌트인 | 커스텀 | 파트너 |
| --- | --- | --- | --- |
| 만든 사람 | 앤트로픽 | 나 | Notion·Figma·Atlassian·Canva 등 |
| 예 | Excel·Word·PowerPoint·PDF | 사무소 양식·규칙 스킬 | Notion 스킬, Figma 스킬 |
| 어디서 | 자동 적용 | 내 계정에 업로드 | 스킬 디렉터리에서 설치 |
| 고치기 | ✗ | ✓ 내 것 | 보기 전용 → 복사본 수정 |
| 함께 쓰면 | 문서 출력 | 우리 업무 규칙 | 해당 서비스 커넥터와 시너지 |

![슬라이드 3 — 스킬의 3가지 유형](assets/posts/claude-skills-agent-expertise/slide-03.jpg)

## 3. 커넥터 vs 스킬 — 한눈에 구분

⑮편에서 다룬 커넥터와 스킬은 자주 헷갈리지만, 한 줄로 가르면 이렇습니다.

| | 커넥터 (Connector) | 스킬 (Skill) |
| --- | --- | --- |
| 무엇 | **어디에 접근해** 읽고 쓰는가 — 통로 | **어떻게 일하는가** — 규칙·양식·노하우 |
| 예 | Gmail 연결, Notion 연결, Canva 연결 | "이메일을 이 표 양식으로 요약" |
| 없으면 | 메일에 접근 자체를 못 함 | 읽어도 매번 다르게 요약함 |
| 비유 | 출입증·전화선 | 업무 매뉴얼 |
| 함께 쓰면 | MCP 커넥터는 **도구**를 주고 | 스킬은 **그 도구를 쓰는 방법**을 가르친다 |

Gmail 커넥터만 있으면 메일을 **읽을 수는** 있지만, 어떤 양식으로 요약할지는 **스킬**이 알려 줍니다. 커넥터로 Gmail에 접근하고, 스킬로 정의된 양식에 맞춰 요약하는 것입니다.

> **비슷한 것들과의 차이.** **프로젝트**는 항상 로드되는 정적인 배경 지식이고, **스킬**은 필요할 때만 꺼내 쓰는 절차 지식입니다. **사용자 지정 지침**은 모든 대화에 적용되지만, 스킬은 관련 있는 작업일 때만 로드됩니다. 그래서 스킬은 많이 설치해도 평소에는 이름과 설명만 컨텍스트에 올라갑니다(스킬당 약 100토큰).

![슬라이드 4 — 커넥터 vs 스킬](assets/posts/claude-skills-agent-expertise/slide-04.jpg)

## 4. `SKILL.md` 구조 — 프런트매터 + 마크다운 본문

스킬의 핵심 파일은 `SKILL.md` 한 장입니다. 두 부분으로 되어 있습니다.

1. **YAML 프런트매터** — 맨 위 `---`와 `---` 사이에 스킬의 이름과 설명을 적는 영역
2. **마크다운 본문** — 그 아래, 에이전트가 실제로 따를 매뉴얼 본체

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

Agent Skills 공개 표준(`agentskills.io/specification`)과 Claude Docs 기준입니다.

| 필드 | 필수 | 규칙 |
| --- | --- | --- |
| `name` | **필수** | 64자 이하. 소문자 영문·숫자·하이픈만. 하이픈으로 시작·끝·연속 불가. **폴더 이름과 같아야** 한다 |
| `description` | **필수** | 1,024자 이하, 비어 있으면 안 된다. **무엇을 하는지 + 언제 쓰는지**를 모두 적는다 |
| `license` | 선택 | 라이선스 이름 또는 번들 라이선스 파일 참조 |
| `compatibility` | 선택 | 500자 이하. 환경 요구 사항(패키지·네트워크 등) |
| `metadata` | 선택 | 임의 키-값 맵 (예: author, version) |
| `allowed-tools` | 선택 | 미리 승인된 도구 목록(실험적) |

> **`dependencies`는 어디에 적나.** Claude Help Center의 "How to create custom skills" 문서에는 선택 필드 `dependencies`(예: `python>=3.8, pandas>=1.5.0`)가 안내되어 있습니다. 반면 공개 표준의 프런트매터 목록에는 `dependencies`가 없고 환경 요구 사항은 `compatibility`에 적습니다. Claude Code 문서도 claude.ai 업로드에서 쓸 수 있는 필드를 `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools` 여섯 가지로 적습니다. 그래서 이 글의 예제 스킬은 `compatibility`에 필요 패키지를 적었습니다.

### 가장 중요한 것은 `description`

에이전트는 **이 설명을 보고 이 스킬을 꺼내 쓸지 말지 판단**합니다. 설명이 모호하면 엉뚱한 때 활성화되거나, 필요할 때 무시됩니다. 그래서 무엇을 하는지뿐 아니라 **어떤 말이 나오면 꺼내야 하는지(트리거·입력·출력)**를 구체적으로 적습니다.

```text
✗ 나쁜 예:  "경비 정산을 도와줍니다."
✓ 좋은 예:  "영수증·경비 내역을 날짜, 사용처, 항목, 내용, 공급가액, 부가세, 합계 열의
            엑셀 정산표로 변환한다. 세무사 제출용 경비 정산표, 영수증 정리, 출장 경비 정리,
            지출 증빙 정리 요청을 받을 때 사용한다. 금액이 불명확하면 '확인 필요'로 표시한다."
```

Claude Docs의 작성 지침도 같은 말을 합니다. "`description`은 **무엇을 하는지와 언제 사용할지**를 모두 담아야 하며, 그러지 않으면 Claude가 알아보지 못합니다." `name`·`description` 모두 **XML 태그(`<`, `>`)**와 `name`의 경우 `anthropic`·`claude` 예약어는 쓸 수 없습니다.

![슬라이드 5 — SKILL.md 구조와 description](assets/posts/claude-skills-agent-expertise/slide-05.jpg)

## 5. 폴더 구조와 선택 파일 — `scripts` · `references` · `assets`

스킬은 **하나의 폴더**입니다. 최소한 `SKILL.md` 하나만 있으면 작동하고, 복잡해지면 아래 폴더를 곁들입니다.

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

이렇게 세 단계로 나눠서 불러오는 것을 **프로그레시브 디스클로저(progressive disclosure)** 라고 합니다. ① 메타데이터(약 100토큰, 항상) → ② `SKILL.md` 본문(활성화될 때, 5,000토큰 이하 권장) → ③ 리소스(필요할 때만). 그래서 큰 자료도 컨텍스트를 평소에 차지하지 않습니다.

### 코드 실행과 플랜 — 실제로 쓸 수 있나

- **스킬은 코드 실행(Code execution and file creation)이 켜져 있어야 작동**합니다.
- Anthropic 도움말 기준으로 **Free·Pro·Max·Ultra·Team·Enterprise 모두** 스킬을 쓸 수 있습니다.
- 코드 실행과 파일 생성은 **Free·Pro·Max·Ultra는 기본 활성화**, **Team은 조직 차원에서 기본 활성화(소유자가 끌 수 있음)**, **Enterprise는 새 조직 기준 기본 활성화지만 네트워크 접근은 기본 꺼짐**입니다.
- 설정 경로: Free·Pro·Max·Ultra는 **Settings > Capabilities**에서 `Code execution and file creation`(최신 화면에서는 `Create and edit files`)을 확인합니다. 켜져 있지 않으면 스킬이 회색으로 보입니다.
- **패키지**: 앤트로픽 문서 스킬들이 쓰는 파이썬 라이브러리는 **pandas·numpy·matplotlib** 등입니다. Claude와 Claude Code는 스킬을 불러올 때 **PyPI·npm**에서 패키지를 설치할 수 있습니다. 반면 **API의 스킬은 런타임 패키지 설치가 안 되어** 미리 설치된 패키지만 씁니다.
- 스크립트 경로는 `python3 ${CLAUDE_SKILL_DIR}/scripts/make_expense_xlsx.py`처럼 씁니다. Claude Code와 Cowork이 `${CLAUDE_SKILL_DIR}`를 스킬 폴더 경로로 바꿔 주고, claude.ai 채팅에서는 스킬 폴더째 코드 실행 샌드박스로 복사되므로 `scripts/render.py`처럼 상대 경로도 알아볼 수 있게 적어 둡니다.
- **ZIP 구조**: 업로드용 ZIP은 **스킬 폴더 자체를 최상위**에 둡니다. `expense-receipt-organizer-skill.zip` 안에 `expense-receipt-organizer/SKILL.md`가 있는 식입니다. 파일만 ZIP 루트에 있으면 안 됩니다.

![슬라이드 6 — 폴더 구조와 코드 실행](assets/posts/claude-skills-agent-expertise/slide-06.jpg)

## 6. 실습 ① — 수동으로 만드는 방법 (구조 이해용, 짧게)

바탕화면에 폴더를 하나 만들고, 메모장으로 `SKILL.md`를 쓰고, 폴더째 ZIP으로 압축해 올리는 방법입니다. **구조가 이렇게 생겼다는 것만 알면 충분**합니다.

1. 바탕화면에 폴더 하나 만들기 — 이름이 곧 `name` (예: `expense-receipt-organizer`)
2. 메모장이나 편집기로 그 안에 `SKILL.md` 작성 — `---` 프런트매터 + 마크다운 본문
3. 폴더째 ZIP으로 압축 — 폴더에서 우클릭 → `ZIP 파일로 압축` (폴더가 ZIP의 최상위에 오게)
4. Claude에서 업로드 — `Plugins`(또는 `Customize`) → `Skills` → `Add` → `Upload skill` → ZIP 선택 → 토글 켜기

직접 해 보면 ZIP 구조·프런트매터·인코딩 같은 데서 실수가 잦습니다. 그래서 실전에서는 다음 절의 방법을 씁니다.

![슬라이드 7 — 클로드에게 스킬 만들어 달라고 하기](assets/posts/claude-skills-agent-expertise/slide-07.jpg)

## 7. 실습 ② — 가장 쉬운 방법: 클로드에게 "스킬 만들어 줘" (Skill Creator)

우리는 IT 전문가가 아닙니다. 그래서 실전 메인 방법은 **클로드에게 대화로 스킬을 만들어 달라고 시키는 것**입니다. **"스킬이 스킬을 만든다"** — Anthropic이 제공하는 **`skill-creator`** 스킬이 그 일을 합니다.

`skill-creator`는 사용자와 대화해 스킬의 의도를 잡고, `SKILL.md`와 폴더 구조를 만들고, 테스트 프롬프트로 검증까지 돕는 Anthropic의 스킬입니다. 공식 문서는 "Claude가 스킬 초안을 함께 쓰게 하려면 **`skill-creator` 스킬을 쓰라고 요청**한 뒤, 나온 결과를 고치라"고 안내합니다.

### 켜는 순서

1. **Settings > Capabilities**에서 `Code execution and file creation` 켜기
2. **Customize > Skills**에서 `skill-creator` 스킬 켜기 (Anthropic 제공으로 표시됩니다)
3. 대화에서 요청: "`skill-creator`로 ○○ 스킬을 만들어 줘"

### 4단계 — 말로 요청 → 초안 → 검토·저장 → 재사용·업데이트

| 단계 | 하는 일 | 비고 |
| --- | --- | --- |
| **① 말로 요청** | "영수증·경비 내역을 엑셀 정산표로 바꾸는 스킬을 만들어 줘" | 입력·출력·트리거를 함께 말하면 좋다 |
| **② 초안 생성** | `SKILL.md`·폴더 구조·`description`·리소스·ZIP까지 만들어 준다 | 이름·설명·절차가 초안으로 나온다 |
| **③ 검토·저장** | 내용을 읽어 보고 마음에 들면 업로드(ZIP → Skills) | description이 정확한지 본다 |
| **④ 재사용·업데이트** | 반복 업무에서 꺼내 쓰고, 안 맞는 부분은 다시 고쳐 달라고 한다 | ④에서 다시 ①로, 쓰면서 계속 다듬는다 |

> **팁 — `skill-creator`는 쓰면 쓸수록 나아집니다.** 대화에서 테스트 프롬프트를 하나씩 돌려 보고 결과를 보여 주고, 마음에 안 들면 수정합니다. Cowork과 Claude Code에서는 스킬이 없는 기준선(baseline)과 비교해 통과율·시간·토큰 수도 보여 줍니다.

```text
skill-creator로 우리 사무소 경비 정산 스킬을 만들어 줘.
영수증·경비 내역을 날짜, 사용처, 항목(교통비·식비·소모품비 등), 내용,
공급가액, 부가세, 합계 열의 엑셀 정산표로 바꾸는 스킬이야.
세무사 제출용이고, 금액이 불명확하면 지어내지 말고 "확인 필요"로 표시해 줘.
```

![클로드에게 스킬 만들어 달라고 하기 — skill-creator 4단계](assets/posts/claude-skills-agent-expertise/skill-creator-workflow.png)

## 8. 샘플 스킬 — 경비·영수증 정산 스킬 (세무사 제출용)

건축사사무소에서 매달·분기마다 반복하는 **경비/영수증 정산**을 예제로 스킬 하나를 실제로 만들어 두었습니다. 아래 ZIP을 내려받아 클로드에 올리면 바로 쓸 수 있습니다.

- **[경비·영수증 정산 스킬 다운로드 (ZIP, 6.7KB)](/assets/downloads/claude-skills-agent-expertise/expense-receipt-organizer-skill.zip)** — `expense-receipt-organizer/` 폴더째 들어 있습니다: `SKILL.md` · `references/expense-categories.md` · `assets/expense-sheet-template.csv` · `assets/example-items.json` · `scripts/make_expense_xlsx.py`

### 스킬이 하는 일

- **입력**: 영수증 사진·PDF, 카드 사용 내역 문자, 메모, 표 형식 텍스트
- **출력**: 엑셀 정산표 — 열 순서는 **날짜 · 사용처 · 항목 · 내용 · 공급가액 · 부가세 · 합계**
- **항목 분류**: 교통비 · 식비 · 소모품비 · 인쇄·도서비 · 통신비 · 교육·강의비 · 접대비 · 기타
- **금액 규칙**: 부가세 포함 금액만 있을 때 `부가세 = 합계 ÷ 11` 반올림, `공급가액 = 합계 − 부가세`. 면세·간이영수증은 부가세 0 또는 "확인 필요"
- **원칙**: 모르는 금액·상호·날짜는 지어내지 않고 **"확인 필요"**로 표시. 세무 판단(공제 여부·계정과목 확정)은 하지 않고 "세무사 확인"으로 표시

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

**입력**: `2026-12-05 ○○택시 ○○역→○○ 사무소 12,000원` / `2026-12-05 ○○식당 점심 식대 44,000원` / `2026-12-06 ○○문구 A4 용지·토너 33,000원`

| 날짜 | 사용처 | 항목 | 내용 | 공급가액 | 부가세 | 합계 |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-05 | ○○택시 | 교통비 | ○○역→○○ 사무소 | 10,909 | 1,091 | 12,000 |
| 2026-12-05 | ○○식당 | 식비 | 점심 식대 | 40,000 | 4,000 | 44,000 |
| 2026-12-06 | ○○문구 | 소모품비 | A4 용지·토너 | 30,000 | 3,000 | 33,000 |
| **합계** | | | | **80,909** | **8,091** | **89,000** |

항목별 소계: 교통비 12,000 · 식비 44,000 · 소모품비 33,000 / 확인 필요 항목: 없음

### 업로드하고 써 보는 순서

1. 위 ZIP을 내려받습니다.
2. Claude에서 `Plugins`(또는 `Customize`) → `Skills` → `Add` → `Upload skill` → ZIP 선택 → 업로드 후 토글 켜기
3. 대화에서 시켜 봅니다: "이 영수증들 경비 정산표로 정리해 줘" → 스킬이 자동으로 불려 나오는지 "생각 중"에서 확인합니다.
4. 안 불려 나오면 `description`의 트리거 문구를 손보거나, "경비 정산 스킬 써서 정리해 줘"처럼 이름을 불러 줍니다.

> **스크립트 직접 돌려 보기.** `scripts/make_expense_xlsx.py`는 행 목록(JSON)을 받아 정산표·항목별 소계·확인 필요 3개 시트의 엑셀을 만듭니다: `python3 expense-receipt-organizer/scripts/make_expense_xlsx.py expense-receipt-organizer/assets/example-items.json expense-sheet.xlsx`. 빌트인 Excel 스킬이 켜져 있으면 스킬이 알아서 엑셀 파일을 만들어 주므로, 스크립트는 코드 실행 환경에서 같은 결과를 재현할 때 씁니다.

![슬라이드 8 — 경비·영수증 정산 스킬 예시](assets/posts/claude-skills-agent-expertise/slide-08.jpg)

## 9. 그 밖의 스킬 아이디어 — 과업지시서 분석, 매일 브리핑 → Notion

한 번 저장해 두고, 쓰면서 마음에 안 드는 부분만 계속 고치면 됩니다.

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

## 10. 여러 스킬 조합 — 시나리오 설계와 복잡한 작업

스킬은 따로따로 부르지 않아도 **필요한 것이 알아서 조합**됩니다. 큰 작업 하나를 스킬 여러 개가 나눠 맡습니다.

| 조합 | 흐름 |
| --- | --- |
| **과업지시서 분석 + 빌트인 Excel + 빌트인 PDF** | 과업지시서를 읽고(커스텀) → 과업 표를 엑셀로 정리(빌트인) → PDF 보고서로 출력(빌트인) |
| **아침 브리핑 + Notion 파트너 스킬 + Gmail 커넥터** | 일정·메일 수집(커넥터) → 정해진 양식으로 요약(커스텀) → Notion에 기록(파트너) |
| **경비 정산 + 빌트인 Excel** | 영수증 정리(커스텀) → 정산표 엑셀 생성(빌트인) |

### 내 업무에 맞는 스킬 시나리오 설계 6단계

1. **반복되는 병목 찾기** — 매주·매달 같은 순서로 다시 설명하는 일
2. **입력과 출력을 한 문장으로** — "○○를 받아 △△ 표로 바꾼다"
3. **그 문장을 `description`으로** — 무엇을 + 언제(트리거)
4. **클로드에게 만들게 하기** — "skill-creator로 ○○ 스킬 만들어 줘"
5. **테스트 프롬프트로 검증** — 실제 요청 문장으로 불려 나오는지 확인
6. **수정·업데이트** — 안 맞는 부분만 다시 고쳐 달라고 하기

> **한 스킬은 한 가지 일에 집중.** 큰 일은 스킬 여러 개로 나누는 게 조합하기 쉽습니다. Anthropic 문서도 "여러 개의 집중된 스킬이 하나의 큰 스킬보다 잘 조합된다"고 안내합니다.

![슬라이드 10 — 여러 스킬 조합과 시나리오 설계](assets/posts/claude-skills-agent-expertise/slide-10.jpg)

![스킬 3가지 유형 · 커넥터 vs 스킬 · SKILL.md 구조](assets/posts/claude-skills-agent-expertise/skills-3types-and-structure.png)

## 11. 체크리스트 · 트러블슈팅 · 보안

**만들기 전 체크리스트**

- □ **코드 실행과 파일 생성**이 켜져 있나? — Settings > Capabilities (팀·기업은 조직 설정)
- □ `skill-creator` 스킬을 켰나? — Customize > Skills
- □ 스킬은 **한 가지 반복 업무**에 집중했나?
- □ `description`에 **무엇을 + 언제(트리거) + 입력·출력**이 들어갔나?
- □ `name`이 폴더 이름과 같나? (소문자·숫자·하이픈)
- □ `SKILL.md` 본문이 500줄 아래인가? 긴 자료는 `references/`로 뺐나?
- □ ZIP은 **스킬 폴더째 최상위**에 있나?
- □ 예시·프롬프트에 개인 이름·이메일·사업명이 없나? (○○ 비식별)

**트러블슈팅 — 안 될 때 이 순서로 봅니다.**

- **스킬이 안 보인다 / 회색이다** — 코드 실행과 파일 생성이 꺼져 있을 수 있습니다. Free·Pro·Max·Ultra는 Settings > Capabilities, Team·Enterprise는 조직 설정(Owner)에서 켭니다.
- **Claude가 스킬을 안 쓴다** — 스킬 토글이 켜져 있는지, `description`이 "무엇을 + 언제"를 담았는지, 요청을 더 명확히 말했는지 확인합니다. 그래도 안 되면 "○○ 스킬 써서 해 줘"처럼 이름을 불러 봅니다.
- **업로드 메뉴가 없다** — Team·Enterprise는 소유자가 `User-created skills`를 꺼 두었거나, Enterprise 사용자 지정 역할에 `Create skills` 권한이 없을 수 있습니다.
- **필드가 무시된다** — 공개 표준 필드(`name`·`description`·`license`·`compatibility`·`metadata`·`allowed-tools`)를 쓰는 게 안전합니다.
- **스크립트가 안 돈다** — 필요한 패키지(openpyxl 등)가 없거나 네트워크 접근이 꺼져 있을 수 있습니다. Enterprise는 네트워크 접근이 기본 꺼짐입니다.

**보안·비식별 주의**

- **신뢰할 수 있는 스킬만** — 남이 만든 스킬은 `SKILL.md`와 스크립트를 검토한 뒤 켭니다. 악성 스킬은 코드 실행 권한으로 데이터를 빼낼 수 있습니다.
- **비밀번호·API 키를 스킬에 넣지 않는다** — 스킬 파일은 공유하는 모든 사람에게 그대로 갑니다. 외부 서비스는 커넥터로 각자 계정으로 로그인합니다.
- **세무 판단은 하지 않게** — 정리 도구가 판단까지 하지 않도록 "세무사 확인"으로 남기게 씁니다.
- **개인정보는 ○○로** — 스킬 예시·프롬프트·샘플 파일에 개인 이름·연락처·계좌번호를 넣지 않습니다.

![슬라이드 11 — 체크리스트·트러블슈팅·보안](assets/posts/claude-skills-agent-expertise/slide-11.jpg)

## 12. 다음 장 예고 — ⑰편 스킬 실전 사례편

이번 편은 스킬의 **개념 · 3가지 유형 · `SKILL.md` · 클로드로 스킬 만들기**까지였습니다.

다음 **⑰편**은 **스킬 실전 사례편**입니다. 실제 업무 스킬을 만들어 쓰고, 여러 스킬을 조합한 사례를 다룹니다.

![슬라이드 12 — 다음 장 예고 ⑰편 스킬 실전 사례편](assets/posts/claude-skills-agent-expertise/slide-12.jpg)

## 13. 체크리스트 & 주의사항

### 스킬 사용 전 체크리스트

- □ 스킬의 3가지 유형(빌트인·커스텀·파트너)을 구분할 수 있는가?
- □ 커넥터(어디에 접근)와 스킬(어떻게 일하는가)의 차이를 설명할 수 있는가?
- □ 코드 실행과 파일 생성이 켜져 있는가?
- □ `SKILL.md`에 프런트매터 `name`·`description`을 넣었는가?
- □ `description`에 "무엇을 + 언제"와 트리거 단어를 적었는가?
- □ ZIP은 폴더째 최상위 구조인가?
- □ 샘플 스킬(`expense-receipt-organizer`)을 업로드해 테스트해 봤는가?
- □ 반복 업무 하나를 스킬 후보로 정했는가?

### 주의사항 · 확인 기준

- **확인 시점**: 2026-12-23. Anthropic Claude Platform Docs(Agent Skills 개요·작성 지침), Claude Docs(`claude.com/docs/skills/how-to`), Claude Help Center(What are skills / Use skills in Claude / How to create custom skills / Create and edit files with Claude / Browse skills, connectors, and plugins), Agent Skills 공개 표준(`agentskills.io/specification`), `anthropics/skills` 저장소에서 확인했습니다.
- **프런트매터**: 표준 필수 필드는 `name`·`description`. 선택은 `license`·`compatibility`·`metadata`·`allowed-tools`. Help Center에는 `dependencies`가 안내되지만 공개 표준 목록에는 없어, 예제는 `compatibility`를 썼습니다.
- **코드 실행**: 스킬은 코드 실행과 파일 생성이 켜져 있어야 합니다. Free·Pro·Max·Ultra·Team·Enterprise 모두 가능하며, Free·Pro·Max·Ultra·Team은 기본 활성화, Enterprise는 새 조직 기준 기본 활성화·네트워크 접근은 기본 꺼짐입니다.
- **패키지**: 문서 스킬은 pandas·numpy·matplotlib 등을 쓰고, Claude와 Claude Code는 스킬 로딩 시 PyPI·npm 설치가 가능합니다. API 스킬은 런타임 설치가 되지 않습니다.
- **파트너 스킬**: Notion·Figma·Atlassian·Canva 등이 스킬 디렉터리에 참여합니다. 디렉터리 설치 스킬은 보기 전용이라 고치려면 복사본을 내려받아 수정합니다.
- **비식별**: 이 글에는 개인 이름·이메일 주소·사업명·상세 지번을 넣지 않았습니다. 예시는 모두 비식별 일반 사례입니다.

## 14. 마무리

- **⑯편의 한 줄**: **"한 번만 가르치면, 다음부터는 같은 규칙으로 알아서 꺼내 쓴다."**
- **3가지 유형**: 빌트인(앤트로픽 기본 제공 — Excel·Word·PowerPoint·PDF) · 커스텀(내가 만드는 `SKILL.md`) · 파트너(Notion·Figma·Atlassian·Canva가 만든 스킬, 디렉터리에서 설치).
- **커넥터 vs 스킬**: 커넥터 = 어디에 접근(통로), 스킬 = 어떻게 일하는가(규칙·양식·노하우). 함께 쓸 때 시너지.
- **`SKILL.md`**: YAML 프런트매터(`name`·`description`) + 마크다운 본문. **`description`이 가장 중요** — 무엇을 + 언제(트리거).
- **폴더**: 최소 `SKILL.md` 하나. `scripts/`·`references/`·`assets/`는 필요할 때만. ZIP은 폴더째 최상위.
- **실전 방법**: "클로드에게 스킬 만들어 달라고 하기" — `skill-creator`로 ① 말로 요청 → ② 초안 → ③ 검토·저장 → ④ 재사용·업데이트. **스킬이 스킬을 만든다.**
- **샘플**: 경비·영수증 정산 스킬(`expense-receipt-organizer`)은 이 글의 ZIP으로 내려받아 바로 업로드해 볼 수 있습니다.
- **다음 편 예고** — ⑰편 **스킬 실전 사례편**: 실제 업무 스킬과 스킬 조합 사례.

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

> 이 글의 슬라이드 12장은 제미나이 노트북(Gemini Notebook) 발표자 슬라이드로 만들었습니다. 도해 2장(스킬 3가지 유형·커넥터 vs 스킬·SKILL.md 구조, skill-creator 4단계)과 샘플 스킬(`expense-receipt-organizer`)은 공식 문서와 실무 사례를 바탕으로 직접 만든 설명용 예제입니다.
