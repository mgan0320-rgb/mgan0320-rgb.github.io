---
title: 건축사의 노션 ⑲ — 공유·권한·계정 분리
date: 2026-12-30
category: AI·자동화
sub_category: 노션 20편
tags: 건축사의 노션, 노션, Notion, 공유, 권한, 게스트, 초대, 페이지 잠금, Lock page, Lock database, 2단계 인증, 계정 분리, 건축사 사무소, 교육 시리즈
summary: ⑱편의 스타터 키트를 누구와 어떻게 나눠 쓸지 정합니다 — 사무소 안(멤버)과 밖(게스트), 도구(연결)를 구분해 공유하고, 페이지를 잠그고(`Lock page`·`Lock database`), 계정을 나누고 2단계 인증을 켭니다. 권한 5단계(`Full access`·`Can edit`·`Can edit content`·`Can comment`·`Can view`)와 일반 액세스 3단계, 게스트 한도 10명(무료), 연결은 페이지 단위, 계정 전환(`Add another account`), 자주 하는 실수 3가지, 따라하기 5단계와 복사용 템플릿 5줄 체크리스트를 정리했습니다. 건축사의 노션 20편 중 19편(6부 응용 두 번째 편)입니다.
cover: assets/posts/notion-19-sharing-permissions-accounts/cover.jpg
cover_alt: 건축사의 노션 ⑲ — 공유·권한·계정 분리 표지
slug: notion-19-sharing-permissions-accounts
---

안녕하세요, 미지안 건축사사무소입니다.

![표지 — 건축사의 노션 ⑲ 공유·권한·계정 분리](assets/posts/notion-19-sharing-permissions-accounts/cover.jpg)

*(표지 금고 상자의 `STARTER KIT` 영문은 ⑱편 스타터 키트 상자의 그림 장식이고, 평면도의 `WORKSPACE`·`MEETING`·`ARCHIVE`·`TERRACE` 영문 방 이름도 도해 장식입니다.)*

## ⑱편에 이어 — 공유·권한·계정 분리

[1편](/posts/notion-01-first-setup/)에서 계정과 워크스페이스를 나누고, [2편](/posts/notion-02-pages-blocks-tables/)에서 페이지를 블록으로 쌓고 표를 골랐고, [3편](/posts/notion-03-templates-and-style/)에서 템플릿으로 홈 화면을 꾸미고, [4편](/posts/notion-04-shortcuts-search-history/)에서 단축키 20개를 익혔고, [5편](/posts/notion-05-database-basics/)에서 첫 업무 DB(행·열·보기)의 뼈대를 세웠고, [6편](/posts/notion-06-views-filters-sorts/)에서 보기·필터·정렬을 세웠고, [7편](/posts/notion-07-relations-rollups/)에서 관계형(Relation)과 롤업(Rollup)으로 두 DB를 잇고, [8편](/posts/notion-08-formulas-buttons-templates/)에서 수식(Formula)·버튼(Button)·DB 템플릿으로 계산과 반복 입력을 줄이고, [9편](/posts/notion-09-schedule-system/)에서 일정 한 줄을 6속성으로 설계해 다중 캘린더로 굴렸고, [10편](/posts/notion-10-worklog-records/)에서 업무일지와 기록 DB로 한 일을 남기고, [11편](/posts/notion-11-dashboard/)에서 홈 대시보드 한 장을 완성했고, [12편](/posts/notion-12-notion-ai-agent/)에서 노션 안의 AI를 봤고, [13편](/posts/notion-13-chatgpt-claude-notion/)에서 노션 밖의 AI(ChatGPT·Claude)에게 스키마와 문구를 받아 붙여넣고, [14편](/posts/notion-14-automation-connections/)에서 노션 밖의 5분·1시간 예약에게 노션 API로 일을 시켰고, [15편](/posts/notion-15-project-board/)에서 `Project` 대장 53건과 `일정관리` 709행을 관계형·롤업으로 잇는 프로젝트 보드를 세웠고, [16편](/posts/notion-16-meeting-notes-reports/)에서 회의록 템플릿과 `업무 기록`·`정기점검 기록`·`🥒 피클 기록`으로 회의와 현장의 기록을 남겼고, [17편](/posts/notion-17-estimate-contract-bids/)에서 견적·계약·공모·입찰의 날짜를 한 보기에 모았고, [18편](/posts/notion-18-template-setup/)에서 표준 도면 세 장(`Project`·회의록·`일정관리`)을 복제해 사무소의 「스타터 키트」를 세웠다면 — 이번 ⑲편은 **그 키트를 누구와 어떻게 나눠 쓸지 정하는 공유·권한·계정 분리**입니다. ⑱편이 템플릿 3종을 세워 「내 사무소 세팅」을 끝냈다면, ⑲편은 사무소 안(멤버)과 밖(게스트), 도구(연결)를 구분해 공유하고, 페이지를 잠그고, 계정을 나누고 2단계 인증을 켭니다. **응용 19 / 20** — 6부 응용(복제해 쓰고, 공유하고, 공개한다)의 두 번째 편입니다.

**한 편의 공통 순서** — ① 건축사 상황 → ② 핵심 기능 → ③ 미지안 노션 화면으로 따라하기 → ④ 복사용 템플릿 → ⑤ 체크리스트.

이번 ⑲편의 목표는 **공유·권한·계정 분리 — 사무소 안(멤버)과 밖(게스트), 도구(연결)를 구분해 공유하고, 페이지를 잠그고, 계정을 나누고 2단계 인증을 켜는 것**입니다. 표지를 뺀 슬라이드 11장을 순서대로 따라가면 됩니다. *(5절의 `일정관리` 공유 범위는 **이 글을 위한 제안**이고, ③절의 `회의록` DB 공유 예시는 **이 글을 위한 가상 예시**입니다 — 각 자리와 ③절 첫머리에 자세히 밝혔습니다.)*

---

## ① 건축사 상황 — 사무소 열쇠 꾸러미 하나, 다섯 종류의 열쇠

### 사무소 열쇠 꾸러미 — 마스터 키, 직원 출입증, 외부 열람증, 보관함 잠금, 금고

![슬라이드 2 — 사무소 열쇠 꾸러미: 마스터 키, 직원 출입증, 외부 열람증, 보관함 잠금, 금고](assets/posts/notion-19-sharing-permissions-accounts/slide-02.jpg)

*(슬라이드 2의 출입증 그림 속 `STAFF ACCESS`·`VISITOR` 영문은 그림 장식 라벨이며, 슬라이드 문장으로 실제 기능 이름을 주장하지 않습니다.)*

- **건축사사무소에는 열쇠가 다섯 종류입니다** — 마스터 키는 대표, 직원 출입증은 직원, 외부 열람증은 거래처·건축주, 보관함 잠금은 기준 문서, 금고는 계정 비밀번호.
- **마스터 키 = 워크스페이스 소유자(Workspace owner)** — 설정·결제·멤버 관리를 쥔 사람. 워크스페이스마다 최소 한 명입니다.
- **직원 출입증 = 멤버(Member)** — 사무소 공간 전체를 드나들고 새 페이지를 만듭니다. 무료 플랜에서 사람 수가 둘 이상 되면 블록 한도가 5,000 → 1,000으로 줄어듭니다.
- **외부 열람증 = 게스트(Guest)** — 페이지 한 장(그리고 그 하위 페이지)만. 워크스페이스 전체는 못 봅니다. 무료 플랜은 게스트 10명까지입니다.
- **도구 출입증 = 연결(Connection)** — 피클 같은 외부 도구·자동화에 페이지를 위탁하는 것. 위탁한 페이지와 하위 페이지만 봅니다.
- **보관함 잠금 = 페이지 잠금(`Lock page`)** — 열쇠가 있는 사람도 내용은 못 고칩니다. 다시 열 때는 잠금을 끕니다. *(슬라이드 2는 보관함 잠금과 금고를 한 상자 「보관함 잠금 & 금고 (페이지 잠금 & 2단계 인증)」로 묶어 그렸습니다.)*
- **금고 = 2단계 인증** — 비밀번호가 새어 나가도 한 번 더 확인합니다. 계정 분리는 사무소 키와 개인 키를 다른 고리에 거는 일입니다.
- **한 줄 원칙** — 출입증은 안·밖·도구 셋으로 나누고, 잠금과 금고로 한 겹씩 더 막는다.

---

## ② 핵심 기능 — 공유·권한·계정 분리: 세 종류의 사람, 다섯 단계 권한, 잠금, 연결, 계정, 2단계 인증

### 사례 1 — 세 종류의 사람(과 도구): 멤버 · 게스트 · 연결

![슬라이드 3 — 세 종류의 사람(과 도구): 멤버 · 게스트 · 연결](assets/posts/notion-19-sharing-permissions-accounts/slide-03.jpg)

- **멤버(Member)** — 같은 사무소 사람. 워크스페이스 전체를 보고 새 페이지를 만듭니다. **제한 멤버(Restricted member)**는 지정된 팀스페이스·페이지만 보고, 유료 플랜의 시트를 씁니다.
- **게스트(Guest)** — 외부 사람(거래처·외주·건축주). 페이지 단위로 초대하고, 초대받은 페이지와 그 하위 페이지를 봅니다. 워크스페이스 전체·그룹·설정·결제·멤버 초대·연결 추가는 못 합니다.
- **연결(Connection)** — 노션 밖 도구(피클 같은 AI 비서·자동화)를 페이지에 붙입니다: `•••` → `More` → `Connections` → `Add connections`. 붙인 페이지와 하위 페이지를 읽고 씁니다.
- **공식 사실(developers.notion.com, 2026-12-30 확인)** — 연결은 사람이 아니라 자기 권한으로 움직입니다. 페이지를 위탁한 사람이 워크스페이스를 떠나도 연결의 접근은 남고, 새 연결은 페이지 접근 0에서 시작합니다.
- **공식 사실(notion.com/pricing, 2026-12-30 확인)** — 무료 플랜 게스트는 10명까지이고 유료 플랜은 게스트 무제한입니다. 요금은 멤버 수(시트)로만 매깁니다.
- **공식 사실(notion.com/help/whos-who-in-a-workspace, 2026-12-30 확인)** — 게스트는 워크스페이스 전역 권한이 없고 페이지별로 초대하며 하위 페이지를 열람합니다. 그 밖에 임시 멤버(Marketplace 컨설턴트)와 (Enterprise) 멤버십 관리자·조직 소유자라는 역할이 있습니다.
- **미지안 실측(2026-12-30 `notion` CLI)** — 워크스페이스 `미지안건축사사무소 워크스페이스` · 연결 사용자 `미지안건축사사무소`(피클). 최근 페이지 600개의 편집 이력은 **사람 ID 하나(474개)와 연결 ID 하나(126개)뿐**입니다.
- **참고** — 노션 API로는 멤버·게스트 목록을 읽을 수 없습니다. 사람 이름은 `Settings` → `Members`·`Guests`에서 직접 봅니다. *(그래서 이 글은 워크스페이스에 멤버·게스트가 몇 명인지 확인하지 않았고, "게스트 0명"이라고 쓰지 않았습니다.)*
- **한 줄 원칙** — 안 사람은 멤버, 밖 사람은 게스트, 도구는 연결 — 셋을 섞지 않는다.

*(슬라이드 3 표 아래 줄 `Settings → Members·Guests 에는 없고 연결 ID로 기록됨`은 요약 표현입니다 — 연결이 사람 목록에 뜨지 않고 연결 사용자 `미지안건축사사무소` ID로 API에 보인다는 실측을 옮긴 것입니다. 슬라이드 3에는 제한 멤버·임시 멤버·미지안 실측 수치가 활자로 없습니다.)*

### 사례 2 — 권한은 다섯 단계, 일반 액세스는 세 단계

![슬라이드 4 — 권한은 다섯 단계, 일반 액세스는 세 단계](assets/posts/notion-19-sharing-permissions-accounts/slide-04.jpg)

- **공유** — 페이지 위 `Share` → 이름이나 이메일 검색 → 권한 고르기 → `Invite`. 워크스페이스 밖 이메일이면 게스트로 초대하고 `Skip for now`를 눌러 멤버로 올리지 않습니다. `Share` 안에는 링크 복사와 `Publish` 탭도 있습니다.
- **권한 5단계(notion.com/help/sharing-and-permissions, 2026-12-30 확인)** — *(처음 원고에서 네 단계로 세었다가, 공식 도움말이 데이터베이스 페이지 전용 `Can edit content`를 포함해 다섯 단계로 안내하는 것을 확인해 다섯 단계로 정정했습니다.)*
  - `Full access`: 내용을 고치고 다른 사람에게도 공유합니다 — 대표·관리자에게만.
  - `Can edit`: 내용은 고치지만 공유는 못 합니다 — 함께 일하는 팀원.
  - `Can edit content`: 데이터베이스 페이지에만 있는 권한 — 행과 속성 값은 고치지만 DB 구조·속성·보기·필터는 못 바꿉니다.
  - `Can comment`: 댓글만 답니다.
  - `Can view`: 읽기만 합니다.
- **일반 액세스 3단계(`General access`)** — `Only people invited`(초대한 사람만) · `Everyone at {워크스페이스}`(`Hide in search`로 검색에서 숨김) · `Anyone on the web with link`(링크를 아는 누구나 — `Link expires`로 만료를 겁니다).
- **상속** — 하위 페이지는 부모 페이지 권한을 따라갑니다. 따로 주려면 `Share`에서 권한을 바꾸며 `Change and unlink`. 둘 이상 권한은 넓은 쪽이 이깁니다.
- **공식 사실(notion.com/help/sharing-and-permissions, 2026-12-30 확인)** — 공유 페이지를 `Private` 섹션으로 옮기면 다른 사람 접근이 사라집니다(그 페이지 한정 — 하위 페이지는 유지). `Can also create pages`와 DB 페이지별 접근 권한은 Business·Enterprise 전용이고, 다른 사람의 권한 요청은 `Inbox`에서 수락·거절합니다.
- **한 줄 원칙** — 초대 전에 권한부터 — 그다음이 이메일과 `Invite`.

*(슬라이드 4의 「일반 액세스 3단계」 표 아래 `※ 개별 페이지 및 하위 항목 설정 가능` 줄은 소스에 없는 슬라이드 요약 문구이고, `Private` 이동·`Inbox`·Business·Enterprise 전용 권한은 슬라이드 활자에 없습니다.)*

### 사례 3 — 페이지 잠금: 내용은 `Lock page`, 구조는 `Lock database`

![슬라이드 5 — 페이지 잠금: 내용은 Lock page, 구조는 Lock database](assets/posts/notion-19-sharing-permissions-accounts/slide-05.jpg)

- **`Lock page`** — 페이지 위 `•••` → `Lock page`. 곧바로 모두에게 읽기 전용 — 나까지도 내용을 못 고칩니다. 브레드크럼에 `Locked`가 붙습니다.
- **다시 열기** — `Locked` → `Unlock for me`(나만 열고 남에게는 잠긴 그대로) 또는 `Unlock for everyone`.
- **`Lock database`** — 전체 페이지 데이터베이스의 보기·속성(구조)을 잠급니다. 자료는 계속 편집하되 보기·속성은 못 바꿉니다.
- **공식 사실(notion.com/help/collaborate-within-a-workspace, 2026-12-30 확인)** — 잠금은 권한과 다릅니다. 편집 권한(`Full access`·`Can edit`)이 있으면 같은 메뉴에서 잠금을 끌 수 있습니다. 실수 방지용 한 겹의 보호입니다.
- **잠금은 페이지마다 따로 겁니다** — 하위 페이지는 저절로 잠기지 않습니다. 잠긴 페이지에도 댓글은 달립니다. *(이 두 줄 — 잠금의 비재귀성과 잠긴 페이지 댓글 허용 — 은 노션 공식 도움말이 아니라 제3자 가이드에서 확인한 동작입니다. 공식 도움말이 확인해 주는 것은 `Lock page`·`Lock database`의 동작과 편집 권한자가 잠금을 끌 수 있다는 점까지입니다.)*
- **미지안 실무 — 이 글을 위한 제안** — `일정관리`처럼 매일 5분 캘린더 동기화가 들어오는 DB는 공유 범위를 `Only people invited`로 두고 연결(피클)만 붙이는 것을 제안합니다. 이 문장은 실제로 적용한 기록이 아니라 **이 글을 위한 제안**입니다.
- **한 줄 원칙** — 잠금은 「실수로 못 고치게」 — 「누가 못 보게」는 `Share`에서 권한으로.

*(슬라이드 5에는 `Locked 라벨 부착`, `해제 시: Unlock for me`만 활자로 있고 `Unlock for everyone`·비재귀성·댓글 허용·`일정관리` 제안은 없습니다.)*

### 사례 4 — 연결은 페이지 단위로: `미지안 업무일정 v.02`에 「사용 권한 없음」이 떴다

![슬라이드 6 — 연결은 페이지 단위로: 미지안 업무일정 v.02에 「사용 권한 없음」이 떴다](assets/posts/notion-19-sharing-permissions-accounts/slide-06.jpg)

- **2026-12-21** — 새 워크스페이스의 `미지안 업무일정 v.02` 페이지 주소를 열었더니 연결(피클)에 「이 페이지에 대한 사용 권한 없음」이 떴습니다. 워크스페이스가 바뀌면서 페이지가 연결에 위탁되지 않은 것입니다.
- **해결** — 페이지 위 `•••` → `More` → `Connections` → `Add connections` → `Pickle`을 붙였습니다. **2026-12-22 09:36** `미지안건축사사무소 워크스페이스`로 다시 연결하고 페이지가 보이는 것을 확인했습니다.
- **원리** — 연결은 `Connections`에 붙은 페이지와 그 하위 페이지만 봅니다. 위탁되지 않은 페이지는 없는 페이지처럼 `not_found`로 답합니다.
- **응용** — 5분 캘린더 동기화 예약(`노션 일정 구글캘린더 실시간 동기화`)은 이 연결로 `일정관리`를 읽고, 매일 기록을 발굴하는 자동화는 `○○ AI` 아래 기록 DB를 읽습니다 — 연결마다 위탁한 페이지 안에서만 돕니다.
- **응용** — `5-AI 단톡방`은 `5-AI 대화 로그`·`5-AI 공용 규칙·맥락` DB 한 쌍을 여러 AI가 같이 쓰는 우편함입니다. 공유 범위를 페이지·DB 한 쌍으로 좁혀 두면 무엇을 같이 보는지가 분명합니다.
- **응용** — `○○ AI` 아래 AI 기록 DB 7곳(피클·ChatGPT·클로드·뮤즈·젠스파크·버드·제미나이) 중 공식 기록은 6곳뿐입니다. 기록마다 DB를 나누니 누가 무엇을 썼는지 섞이지 않습니다(2026-12-30 확인).
- **공식 사실(notion.com/help/add-members-admins-guests-and-groups, 2026-12-30 확인)** — 무료 플랜은 「비회원의 페이지 접근 요청」을 끌 수 없습니다. 끄는 설정(`Settings` → `Security`)은 Plus·Business부터입니다.
- **공식 사실(notion.com/help/add-and-manage-connections-with-the-api · developers.notion.com, 2026-12-30 확인)** — 부모 페이지를 위탁하면 하위 페이지 접근이 따라오고, 빼려면 `Disconnect`를 누릅니다. 연결의 페이지 접근 관리(`Manage page access`)는 Enterprise 전용입니다.
- **한 줄 원칙** — 연결도 사람처럼 페이지 단위로 — 붙일 페이지를 고르고, 안 붙일 페이지는 붙이지 않는다.

*(슬라이드 6은 `not_found (사용 권한 없음)`으로 적었는데, 실제 화면 문구는 「이 페이지에 대한 사용 권한 없음」이고 `not_found`는 `notion` CLI 응답 코드입니다 — 같은 상황을 두 표현으로 합쳐 표기했습니다. 슬라이드 6의 적용 사례 3줄은 짧게 줄인 요약입니다.)*

### 사례 5 — 계정 분리: 사무소 계정과 개인 계정을 다른 고리에 건다

![슬라이드 7 — 계정 분리: 사무소 계정과 개인 계정을 다른 고리에 건다](assets/posts/notion-19-sharing-permissions-accounts/slide-07.jpg)

- **미지안 실무** — 지메일 계정 넷을 역할로 나눠 씁니다: 주 업무 메일 `○○@○○`(일일브리핑·드라이브) · 실무 메일 `○○@○○`(정기점검·정보공개청구) · 노션·홈페이지 문의 메일 `○○@○○` · 기기·보안 알림만 받는 `○○@○○`.
- **노션 계정은 문의 메일 계정(`○○@○○`) 하나로 따로 둡니다** — 워크스페이스 이름 `미지안건축사사무소 워크스페이스`, `notion me`로 확인한 연결 사용자 `미지안건축사사무소`(2026-12-30).
- **왜** — 업무 공간에 개인 메일·개인 메모가 섞이면 검색이 오염되고, 외부인에게 페이지를 공유할 때 엉뚱한 메모까지 따라갈 수 있습니다(①편).
- **계정 전환** — 왼쪽 아래 워크스페이스 이름 → 전환 목록 → `Add another account`로 다른 계정을 한 번 로그인해 두면, 그다음부터는 목록에서 클릭 한 번으로 오갑니다.
- **단축키(Windows)** — `Alt + Shift + 숫자`로 그 워크스페이스, `Alt + Shift + [ ]`로 이전·다음. 로그인 토큰은 90일 뒤 만료됩니다 — 다시 `Add another account`.
- **나가기** — 전환 목록에서 계정 옆 `•••` → `Log out`(그 계정만) · `Log out all`(전부). 다른 기기까지 끊으려면 `Settings` → `{이름}` → `Log out of all devices`.
- **공식 사실(notion.com/help/create-delete-and-switch-workspaces, 2026-12-30 확인)** — 계정 수 제한은 없고(Mac 단축키는 `Ctrl`), 계정별 로그아웃과 `Log out of all devices`가 있습니다.
- **한 줄 원칙** — 한 브라우저에서 계정을 여러 개 열어도, 사무소 일은 사무소 계정 안에서만 한다.

*(슬라이드 7은 업무용 고리에 `주 업무 (○○@○○)`와 `문의/노션용 (○○@○○)` 두 열쇠만 그렸고, 실무 메일·기기 알림 계정과 `Log out`·`Log out all`·단축키는 활자로 없습니다. `○○@○○`는 이메일 가림 표기입니다.)*

### 사례 6 — 2단계 인증: 비밀번호가 새어도 금고 한 겹 더

![슬라이드 8 — 2단계 인증: 비밀번호가 새어도 금고 한 겹 더](assets/posts/notion-19-sharing-permissions-accounts/slide-08.jpg)

- **켜는 곳** — `Settings` → `{이름}` → `Account security` → `2-step verification` 옆 `Add verification method` → `Code from authenticator` 또는 `Text me a code`.
- **공식 사실(notion.com/help/two-step-verification, 2026-12-30 확인)** — 2단계 인증은 모든 플랜에서 됩니다. 비밀번호 로그인에 붙습니다 — 구글·SSO 로그인이면 그 계정의 인증을 따릅니다.
- **공식 사실** — 인증 수단은 **최대 4개**(인증 앱 2 + 전화번호 2)입니다. 처음 켤 때 **백업 코드 6개**를 줍니다 — 한 번만 쓸 수 있고, 다 쓰면 다시 발급합니다.
- **공식 사실** — 비밀번호를 새로 정하거나 바꾸면 2단계 인증 설정을 먼저 요구하고, 끝내지 않으면 그 비밀번호는 지워집니다(2026-10-13 공지).
- **공식 사실** — Enterprise만 게스트에게 MFA를 강제할 수 있습니다. 그 밖의 플랜·멤버 강제는 없습니다(2026-12-30 확인).
- **미지안 실무** — 네이버 메일은 2026-11-28 2단계 인증을 켜고 등록 기기를 두었습니다. 구글 계정의 새 기기 로그인·비밀번호 유출 알림은 오는데 본인 확인이 안 된 것이 남아 있습니다 — 새 기기 알림은 받는 즉시 본인인지 확인합니다.
- **미지안 실무** — 노션 계정(`○○@○○`)에도 2026-12-19 새 기기(Windows) 로그인 알림이 왔습니다 — 본인 의도인지 확인하고, 안 쓴 기기면 `Log out of all devices` 뒤 비밀번호와 2단계를 다시 세웁니다.
- **한 줄 원칙** — 비밀번호는 열쇠, 2단계 인증은 금고 — 백업 코드 6개는 금고 밖에 따로 둔다.

*(슬라이드 8의 설정 경로는 `Settings → Account security → Add verification method`로 줄여 적혀 `{이름}`과 `2-step verification` 글자가 없고, 「최대 4수단」·비밀번호 변경 시 요구·Enterprise 게스트 MFA·미지안 실무 두 줄도 활자로 없습니다.)*

### 공유·권한에서 자주 하는 실수 3가지

![슬라이드 9 — 공유·권한에서 자주 하는 실수 3가지](assets/posts/notion-19-sharing-permissions-accounts/slide-09.jpg)

- **실수 ① 게스트에게 워크스페이스 전체를 보여 준다고 생각한다** — 게스트는 초대한 페이지와 그 하위 페이지만 봅니다 → 하위 페이지에 민감한 메모가 있으면 먼저 치우거나 권한을 따로 겁니다.
- **실수 ② 페이지 잠금을 권한 제어로 착각한다** — `Lock page`는 편집 권한이 있는 사람이 같은 메뉴에서 끌 수 있는 한 겹의 보호이고, 하위 페이지에는 걸리지 않습니다 → 「못 보게」 하려면 `Share`에서 권한을 낮춥니다.
- **실수 ③ 공유·연결 전에 페이지 본문을 확인하지 않는다** — 미지안 워크스페이스에서도 예전 페이지 본문에 업무메일 비밀번호 메모가 평문으로 남아 있던 것을 확인했습니다(2026-12-25) → 공유 전에 비밀번호·계좌·연락처를 지우고 볼트에 둡니다.
- **덤** — 무료 플랜에서 멤버를 한 명 더하면 블록 한도가 5,000 → 1,000 · 무료 플랜은 비회원 접근 요청을 끌 수 없다 · `Anyone on the web with link`는 로그인 없이도 열린다 · 페이지를 `Private`로 옮기면 그 페이지의 다른 사람 접근만 사라진다(하위 페이지는 그대로) · `Can edit content`는 DB 페이지에만 · DB의 `Can also create pages`와 페이지별 권한은 Business·Enterprise 기능.
- **한 줄 원칙** — 게스트는 페이지 단위, 잠금은 한 겹, 공유 전 본문 점검.

*(슬라이드 9는 실수 ③을 `공유 전 본문 점검 필수`로 줄여 적었고, 덤 목록과 2026-12-25 확인 날짜는 활자로 없습니다. 슬라이드 9 아래 주의 상자는 `무료 플랜 멤버 추가 시 5,000 → 1,000 블록 한도 축소`입니다.)*

---

## ③ 미지안 노션 화면으로 따라하기 — 내 사무소 공유·권한 세팅 5단계

![슬라이드 10 — 따라하기: 내 사무소 공유·권한 세팅 5단계](assets/posts/notion-19-sharing-permissions-accounts/slide-10.jpg)

*(**먼저 밝힐 사실** — 아래 다섯 단계는 노션 화면의 실제 메뉴 이름대로 적었지만, 10절의 `회의록` DB 공유 예시(`회의록` DB를 외부 감리원 한 명에게 `Can comment`로 공유)는 **이 글을 위한 가상 예시**입니다. `회의록` DB는 ⑱편의 「이 글을 위한 복사용 템플릿」을 전제로 한 가상의 DB이고, 감리원·권한 설정도 실제 사례가 아닙니다. 5절의 `일정관리` 공유 범위 제안도 **이 글을 위한 제안**입니다. 또한 워크스페이스의 멤버·게스트 수는 노션 API로 읽을 수 없어 확인하지 않았습니다.)*

| 단계 | 하는 일 | 실제 값·설정 |
| --- | --- | --- |
| STEP 01 멤버 확인 | `Settings` → `Members`·`Guests` | 지금 누가 있는지 먼저 본다 · 무료 플랜이면 사람 수가 블록 한도(1명 5,000 / 2명 이상 1,000)를 가른다 |
| STEP 02 페이지 공유 | `Share` → 이름·이메일 → 권한 → `Invite` | 권한 `Can view`·`Can comment`·`Can edit` · 외부 이메일은 `Skip for now`로 게스트 초대(무료 10명까지) |
| STEP 03 연결 | `•••` → `More` → `Connections` → `Add connections` | 연결 선택 · 안 쓰게 되면 `Disconnect` |
| STEP 04 잠금 | `•••` → `Lock page` / `Lock database` | 기준 문서는 `Lock page` · DB 구조는 `Lock database` — 자료는 계속 편집된다 |
| STEP 05 계정·2단계 | 전환 목록 → `Add another account` → `Settings` → `{이름}` → `Account security` → `Add verification method` | 다른 계정 로그인 · 인증 수단 등록 · 백업 코드 6개 보관 |

- **STEP 01 멤버 확인** — `Settings` → `Members`·`Guests`로 지금 누가 있는지 먼저 봅니다. 무료 플랜이면 사람 수가 블록 한도(1명 5,000 / 2명 이상 1,000)를 가릅니다.
- **STEP 02 페이지 공유** — 공유할 페이지 `Share` → 이름·이메일 → 권한(`Can view`·`Can comment`·`Can edit`) → `Invite`. 외부 이메일은 `Skip for now`로 게스트로 초대합니다(무료 10명까지).
- **STEP 03 연결** — 외부 도구에 맡길 페이지 `•••` → `More` → `Connections` → `Add connections` → 연결 선택. 안 쓰게 되면 `Disconnect`.
- **STEP 04 잠금** — 기준 문서는 `•••` → `Lock page`. DB 구조를 지킬 때는 `Lock database` — 자료는 계속 편집됩니다.
- **STEP 05 계정·2단계** — 전환 목록 → `Add another account`로 다른 계정 로그인 → `Settings` → `{이름}` → `Account security` → `Add verification method` → 백업 코드 6개 보관.
- **가상 예시** — `회의록` DB(⑱편의 이 글을 위한 복사용 템플릿)을 외부 감리원 한 명에게 `Can comment`로 공유하고, `Project` 하위 페이지는 게스트가 못 보게 권한을 확인합니다 — 공유 뒤에는 `Lock page`를 걸지 않고 댓글로만 받습니다. *(인물·DB 상태·권한은 모두 가상의 예시입니다.)*
- **한 줄 원칙** — 멤버 확인 → 페이지 공유 → 연결 → 잠금 → 2단계 인증, 다섯 단계면 끝.

*(슬라이드 10은 소스의 5단계(STEP 01~05)를 그대로 담았으나, `{이름}`·`2-step verification`·`Skip for now` 외부인 안내의 일부와 첫 가상 예시(`회의록` DB 공유)는 활자로 없습니다. 슬라이드 10의 `Settings → Members·Guests`는 무료 플랜 화면 이름(`Members`, 유료 플랜은 `People`)을 합쳐 적은 것입니다.)*

---

## ④ 복사용 템플릿 — 공유·권한 세팅 5줄 체크리스트

아래 다섯 줄을 그대로 복사해 내 사무소의 공유·권한 세팅을 점검합니다. *(5절의 `일정관리` 공유 범위 제안은 이 글을 위한 제안이고, ③절의 `회의록` DB 공유 예시는 이 글을 위한 가상 예시입니다.)*

- [ ] 1. `Settings` → `Members`·`Guests` — 멤버·게스트 목록 확인, 무료 플랜 블록 한도(1명 5,000 / 2명 이상 1,000) 확인
- [ ] 2. 공유할 페이지 `Share` → 권한(`Can view`·`Can comment`·`Can edit`·`Full access`) → `Invite`, 외부인은 `Skip for now`(게스트, 무료 10명)
- [ ] 3. 외부 도구는 `•••` → `More` → `Connections` → `Add connections` — 붙인 페이지만 본다
- [ ] 4. 기준 문서는 `•••` → `Lock page`, DB 구조는 `Lock database`(자료는 계속 편집)
- [ ] 5. 전환 목록 → `Add another account` · `Settings` → `{이름}` → `Account security` → `Add verification method` + 백업 코드 6개

![슬라이드 11 — 복사용 템플릿: 공유·권한 세팅 5줄 체크리스트](assets/posts/notion-19-sharing-permissions-accounts/slide-11.jpg)

*(슬라이드 11은 요약형입니다 — 1번은 `Settings → Members·Guests 확인 (무료 플랜 1명 5,000 / 2명 이상 1,000 블록 한도)`에 `멤버 추가 한도 주의`를 덧붙였고, 2번의 권한 예시는 `Full access/Can edit/Can comment/Can view` 네 개로 `Can edit content`가 빠져 있으며, 3번은 `•••`가 없고, 4번은 `(자료 편집 가능)`, 5번은 `Add another account 세팅 및 Add verification method + 백업 코드 6개 보관`으로 적혀 있습니다. 위 체크리스트는 소스 11절 원문대로 적었습니다.)*

다 됐다면: 결과물 — 권한 설정(공유 대상·권한 표 + 페이지 잠금 + 2단계 인증). 다섯 줄이면 내 사무소 권한이 끝나고, 다음 편은 이 설정을 세상에 공개합니다.

---

## ⑤ 체크리스트 — 스스로 확인

- [ ] 사람: 멤버(안) · 게스트(밖, 무료 10명) · 제한 멤버(유료 시트) · 연결(도구, 붙인 페이지와 하위 페이지) · 임시 멤버(Marketplace 컨설턴트) · 워크스페이스 소유자(최소 1명) — 실측: 최근 페이지 600개 편집 이력은 사람 1명(474)·연결 1개(126)뿐, 멤버·게스트 목록은 API로 확인 불가
- [ ] 권한 5단계: `Full access`(수정+공유) · `Can edit`(수정, 공유 불가) · `Can edit content`(DB 페이지 전용 — 행·값만) · `Can comment` · `Can view` / 일반 액세스 3단계: `Only people invited` · `Everyone at {워크스페이스}`(`Hide in search`) · `Anyone on the web with link`(`Link expires`)
- [ ] 상속: 하위 페이지는 부모 권한을 따름 · 따로 주려면 `Change and unlink` · 둘 이상은 넓은 쪽이 이김 · `Private`로 옮기면 그 페이지만 · `Can also create pages`·DB 페이지별 권한은 Business·Enterprise · 권한 요청은 `Inbox`
- [ ] 잠금: `Lock page`(모두 읽기 전용, `Locked`, `Unlock for me`/`Unlock for everyone`) · `Lock database`(보기·속성 구조만 잠금, 자료는 편집) · 편집 권한자는 같은 메뉴에서 해제 가능(실수 방지 한 겹) · 비재귀성·잠긴 페이지 댓글 허용은 제3자 가이드 근거
- [ ] 연결: 페이지 단위 · `•••` → `More` → `Connections` → `Add connections` · `Disconnect` · 새 연결은 접근 0에서 시작 · 자기 권한으로 동작 · 부모 위탁 시 하위 페이지 접근 따라옴 · 무료 플랜은 비회원 접근 요청을 끌 수 없음
- [ ] 계정: `Add another account` · Windows `Alt + Shift + 숫자`·`[ ]` · 로그인 토큰 90일 · `Log out`·`Log out all`·`Log out of all devices`
- [ ] 2단계 인증: 모든 플랜 · 최대 4수단(인증 앱 2 + 전화번호 2) · 백업 코드 6개(1회용, 재발급) · 비밀번호 변경 시 요구 · Enterprise만 게스트 MFA 강제 · 구글·SSO 로그인은 그 계정 인증을 따름
- [ ] 실수 3가지: 게스트=워크스페이스 전체로 오해 · 잠금을 권한 제어로 착각 · 공유 전 본문 점검 안 함
- [ ] 따라하기 5단계: 멤버 확인 → 페이지 공유 → 연결 → 잠금 → 2단계 인증 · `회의록` DB 공유는 **가상 예시** · `일정관리` 공유 범위는 **이 글을 위한 제안**
- [ ] 5줄 체크리스트: Members·Guests 확인 → Share·Invite(게스트 `Skip for now`) → 연결 → 잠금 → 계정 전환·2단계 인증

---

## 정리 — 다음 편 ⑳ 예고

- 사람: 멤버(안) · 게스트(밖, 무료 10명) · 연결(도구, 붙인 페이지와 하위 페이지) · 제한 멤버(유료).
- 권한: `Full access` · `Can edit` · `Can edit content`(DB 페이지) · `Can comment` · `Can view` / 일반 액세스 `Only people invited` · `Everyone at {워크스페이스}` · `Anyone on the web with link`.
- 잠금: `Lock page` — 편집 권한자는 해제 가능, 하위 페이지엔 따로 · `Lock database` — 보기·속성 구조 잠금, 자료는 편집.
- 계정: 전환 목록 `Add another account`(`Alt+Shift+숫자`, 90일 토큰) · `Log out of all devices` · 2단계 인증(인증 앱·문자, 백업 코드 6개).
- 미지안 실측: 워크스페이스 `미지안건축사사무소 워크스페이스` · `notion me` 연결 사용자 `미지안건축사사무소` · 페이지 편집 이력은 사람 1명·연결 1개.
- 결과물: 권한 설정 — 공유 대상·권한 표 + 페이지 잠금 + 2단계 인증.

![슬라이드 12 — 정리 및 다음 편 ⑳ 예고](assets/posts/notion-19-sharing-permissions-accounts/slide-12.jpg)

*(슬라이드 12는 4분면 요약으로 줄어 있고 미지안 실측 줄은 활자로 없습니다. 오른쪽 위 `02 [권한]` 계단 그림은 `Full access`·`Can edit`·`Can comment`·`Can view` 네 칸에 `General access`를 한 칸처럼 얹은 단순화라 `Can edit content`가 빠져 있습니다 — 권한 다섯 단계·일반 액세스 세 단계는 소스 4·12절과 슬라이드 4가 정확합니다. `2-Factor Authentication`은 영문 캡션입니다.)*

다음 편(⑳)은 **공개 페이지와 홈페이지**입니다 — 노션 공개 페이지, 홈페이지 시리즈·미니앱 연결. 노션 안에서 만든 것을 이제 세상에 공개합니다.

---

*슬라이드: 미지안건축사사무소 노션 워크스페이스 기준, 제미나이 노트북 제작. Notion은 Notion Labs, Inc.의 상표입니다.*
