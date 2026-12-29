---
title: 건축사의 노션 플러스 ⑩ — 「Not shared」가 뜰 때 1분 점검표
date: 2026-12-30
category: AI·자동화
sub_category: 노션 20편
tags: 건축사의 노션, 노션, Notion, 노션 플러스, Not shared, 연결(Connections), not_found, invalid_input, 워크스페이스, 페이지 ID, 데이터베이스 ID, 상속, 1분 점검표, 따라하기, 건축사 사무소, 교육 시리즈
summary: `내 회의` DB가 링크에서 1분 29초 만에 열린 실제 사례와 `○○ 업무일정 v.02` 미공유 보기 4개 실측(2026-12-30), 연결 상속 규칙·ID 구분·6단계 점검표.
cover: assets/posts/notion-plus-10-not-shared-checklist/cover.jpg
cover_alt: 건축사의 노션 플러스 ⑩ — 「Not shared」가 뜰 때 1분 점검표 표지
slug: notion-plus-10-not-shared-checklist
---

안녕하세요, 미지안 건축사사무소입니다.

![표지 — 건축사의 노션 플러스 ⑩ 「Not shared」가 뜰 때 1분 점검표](assets/posts/notion-plus-10-not-shared-checklist/cover.jpg)

*(표지의 왼쪽 위 `플러스 10 / 13` 배지는 그림 장식이고, 오른쪽 아래 `Gemini Notebook` 워터마크는 본편 ①~⑳편과 플러스 ①~⑨과 같습니다.)*

## 플러스 ⑨에 이어 여는 「노션 20편 플러스」 ⑩ — 「Not shared」가 뜰 때 1분 점검표

[1편](/posts/notion-01-first-setup/)부터 [⑳편](/posts/notion-20-public-pages-homepage/)까지 「건축사의 노션 20편」이 세팅 → DB → 매일 여는 시스템 → 자동화 → 현장 → 복제·공유·공개 순으로 이어졌고, 그 뒤를 이어 [플러스 ①](/posts/notion-plus-01-ai-record-dbs/)에서 AI별 기록 DB 7곳을, [플러스 ②](/posts/notion-plus-02-my-links-clipping/)에서 크롬 웹 클리핑 `My Links` 29행을, [플러스 ③](/posts/notion-plus-03-content-cms-trivia/)에서 글감 DB 110행의 콘텐츠 CMS를, [플러스 ④](/posts/notion-plus-04-inspection-records-52/)에서 정기점검 기록 52행 → 이슈 49편을, [플러스 ⑤](/posts/notion-plus-05-5ai-chatroom-db/)에서 5-AI 단톡방 대화 로그·공용 규칙 DB를, [플러스 ⑥](/posts/notion-plus-06-v02-dashboard-4zones/)에서 ○○ 업무일정 v.02 오피스 대시보드 4구역을, [플러스 ⑦](/posts/notion-plus-07-ai-delkko-30-log/)에서 AI델꼬 '내 AI 업무방' 대화 30건을, [플러스 ⑧](/posts/notion-plus-08-snapshot-backup/)에서 날짜별 통째 스냅샷 백업(v.02 사본 4장)을, [플러스 ⑨](/posts/notion-plus-09-export-zip-copy/)에서 노션 통째로 복사하기(zip 433MB)를 꺼내 보았습니다. 이번 **「노션 20편 플러스」 10 / 13**은 **연결 점검 편 — 「Not shared」가 뜰 때 1분 점검표** 입니다. [⑲편](/posts/notion-19-sharing-permissions-accounts/)에서 사무소 안팎의 열쇠(공유·권한·계정)를 나눠 썼다면 — 이번 편은 그 열쇠가 노션 API·자동화 연결(Connection)에 꽂히지 않아 `not_found`(「Not shared」)가 뜰 때, 실제 사례 두 건으로 6단계 1분 점검표를 만듭니다. 큰 비유는 **「열리지 않는 도면함 — 열쇠(연결)가 맞는지, 문패(Connections)에 이름이 올랐는지, 어느 사무실 건물(워크스페이스)인지부터 본다」**입니다.

- **편 번호** — 「노션 20편 플러스」 10 / 13 — 본편 20편을 마치고 여는 열 번째 플러스 편 · 연결 점검 편.
- **이 편의 목표** — 노션 연결(Connection)에 페이지·데이터베이스가 맡겨지지 않아 `not_found`(「Not shared」)가 뜰 때, 실제 사례 두 건으로 6단계 1분 점검표를 만든다.
- **결과물(2026-12-30 05:15 KST 실측)** — `내 회의` DB **21행**(12-23~12-29) · `○○ 업무일정 v.02` DB 보기 **7개** 중 연결로 읽힘 **3** · 미공유 **4** · 링크 → 열림 **1분 29초**.
- **한 줄 원칙** — 「없다」가 아니라 「맡겨지지 않았다」 — 1분 점검표로 먼저 공유(Connections)를 본다.
- **실측 시각** — 이 글의 모든 수치는 **2026-12-30 01:47~01:48 KST**(`내 회의` 링크 해결 이력)와 **2026-12-30 05:15 KST** `notion` CLI 재실측(`내 회의` 21행 · `○○ 업무일정 v.02` 보기 7개 · `일정관리` 709행 · `Project` 53행), 그리고 **노션 공식 도움말(2026-12-30 확인)** 입니다. 행 수는 날에 따라 변할 수 있습니다.
- **편 수 기준** — 슬라이드는 **12-30 05:15 실측 스냅샷**을 기준으로 박혀 있고, 이 글을 빌드한 시점의 홈페이지는 **430편 → 431편 · 노션 20편 탭 29 → 30편 · AI·자동화 201 → 202편**입니다.
- **가상 예시** — 이 글에는 가상 예시가 없습니다. 모든 수치와 이름은 노션 API 실측값과 노션 공식 도움말입니다.

**한 편의 공통 순서** — ① 건축사 상황 → ② 핵심 기능 → ③ 미지안 노션 화면으로 따라하기 → ④ 복사용 템플릿 → ⑤ 체크리스트.

---

## ① 건축사 상황 — 왜 「없음」이 아니라 「안 보임」인가: 404는 두 가지를 같은 얼굴로 답한다

### 사무소 서재 — 연결에 맡기지 않은 페이지는 「없는 페이지」처럼 404로 답한다

![슬라이드 2 — 왜 「없음」이 아니라 「안 보임」인가: 404는 두 가지를 같은 얼굴로 답한다](assets/posts/notion-plus-10-not-shared-checklist/slide-02.jpg)

*(슬라이드 2의 진단도 — 위 상자 「404 object_not_found」와 사슬·자물쇠로 잠근 문, 그 아래 「(공유된 페이지 중에 없거나, 삭제됐다)」, 왼쪽 「not_found / 안 보임 / (이 연결에 맡겨지지 않음 / 새 연결은 접근 권한 0에서 시작)」, 오른쪽 「invalid_input / 이름이 다름 / (데이터베이스 ID를 페이지로 부름)」, 맨 아래 띠 「"없다"가 아니라 "내게 맡겨지지 않았다" — 먼저 공유(Connections)를 본다.」는 소스 2절 그대로입니다. 슬라이드 2에는 「Not shared」의 정의, 실측 문구 원문("not found among the pages shared with this connection, or it was deleted"), 노션 API가 404로 답하는 공식 문장, 새 연결은 페이지 접근 0에서 시작한다는 공식 문장, 검색에도 안 나온다는 점, 브라우저 안내 「이 페이지에 대한 사용 권한 없음」(2026-12-21 실측), `invalid_input` 원문("Provided ID … is a database, not a page"), 01:47~01:48 `내 회의` 실측 흐름이 활자로 없습니다.)*

- **「Not shared」** — 노션 연결(Connection)에 그 페이지가 맡겨지지 않아 「공유된 페이지 중에 없다」고 답하는 상태 — 이 점검표가 부르는 이름.
- **실측 문구(`notion` CLI, 2026-12-30 01:47)** — `not_found` — "not found among the pages shared with this connection, or it was deleted"(이 연결에 공유된 페이지 중에 없거나, 삭제됐다).
- **공식 사실** — 노션 API는 페이지가 없을 때와 연결에 접근 권한이 없을 때 똑같이 **404 `object_not_found`** 로 답한다 — "Returns a 404 if the page doesn't exist, or if the connection doesn't have access to the page".
- **공식 사실** — 새 연결은 페이지 접근 0에서 시작한다 — "A newly created connection has no page access by default".
- **원리** — 연결은 `Connections`에 붙은 페이지와 그 하위 페이지만 본다 — 맡기지 않은 페이지는 「없는 페이지」처럼 답한다.
- **검색에도 안 나온다** — 검색은 연결에 공유된 페이지·데이터소스의 제목만 찾는다 — 안 맡긴 페이지는 검색 결과 0.
- **화면 안내(2026-12-21 실측)** — 브라우저로 열면 「이 페이지에 대한 사용 권한 없음」 — 사람은 이 문구를 보고, 자동화는 `not_found`를 받는다.
- **두 번째 얼굴 `invalid_input`** — "Provided ID … is a database, not a page"(데이터베이스 ID를 페이지로 불렀다) — 안 보임이 아니라 「부르는 이름이 다름」이다.
- **실측** — 2026-12-30 01:47~01:48 `내 회의` — 링크를 열었더니 `not_found` → 연결을 추가한 뒤 다시 부르니 `invalid_input`("is a database, not a page") → 그제야 열렸다.
- **한 줄 원칙** — 「없다」가 아니라 「내게 맡겨지지 않았다」 — 먼저 공유(Connections)를 본다.

---

## ② 핵심 기능 — `내 회의` DB 1분 29초 · `○○ 업무일정 v.02` 보기 3/7 실측, 연결 추가·상속 규칙·ID 구분·워크스페이스·6단계 점검표·요청 문구

### 사례 1 — `내 회의` DB, 링크에서 1분 29초에 열렸다

![슬라이드 3 — 실제 사례 ①: 내 회의 DB, 링크에서 1분 29초에 열렸다](assets/posts/notion-plus-10-not-shared-checklist/slide-03.jpg)

*(슬라이드 3의 타임라인 — `01:47:19: 링크 수신` → `01:47:21: not_found` → `01:47:25: 연결 추가 안내 (이후 1분 23초 대기)` → `01:48:42: 링크 재수신` → `01:48:44: invalid_input (데이터베이스 식별)` → `01:48:48: 21행 열림! (Total 1분 29초 / 재수신 후 6초)`, 오른쪽 위 카드 「제목 '내 회의' / 속성 '회의 이름·날짜·참석자'」, 맨 아래 띠 「페이지가 아니라 데이터베이스였다 — not_found 다음의 invalid_input이 오히려 「열렸다」는 신호.」는 소스 3절 그대로입니다. 슬라이드 3에는 01:47:23의 `?v=` 값을 데이터소스 ID로 넣어 확인한 `not_found`, 01:47:25 안내 문구 전문, 01:47:53(25초 뒤) 재확인 `not_found`, 01:48:48 `databases inspect`의 data source `43f5c17c…`와 속성 `회의 이름`·`날짜`·`참석자`, 01:48:51 `data-sources query` 21행(12-23~12-29)이 활자로 없습니다.)*

- **2026-12-30 01:47:19 KST** — 사용자가 노션 링크 `…/p/43f5c17ca3a780d1bbf6c05cf01750b9?v=43f5c17ca3a780abb7bd000c47c16d8e`를 보냈다.
- **01:47:21** `pages inspect` → `not_found` · **01:47:23** 링크의 `?v=` 값을 데이터소스 ID로 넣어 확인 → `not_found`.
- **01:47:25 안내** — 「오른쪽 위 ⋯ → 연결(Connections)에서 Pickle을 추가해 주시면 바로 열어서 회의록 DB를 훑어볼게요!」
- **01:47:53 (25초 뒤)** — 다시 확인 → 아직 `not_found`.
- **01:48:42** — 사용자가 같은 링크를 다시 보냈다 → **01:48:44** `pages inspect` → `invalid_input`: "Provided ID … is a database, not a page." — **열렸다**.
- **01:48:48** `databases inspect` → 제목 `내 회의` · data source `43f5c17c-a3a7-8043-a1a1-000b75e5197c` · 속성 `회의 이름`·`날짜`·`참석자`.
- **01:48:51** `data-sources query` → **21행**(12-23~12-29).
- **시계** — 링크 01:47:19 → 열림 01:48:48 = **1분 29초** · 안내 01:47:25 → 열림 01:48:48 = 1분 23초 · 링크를 다시 보낸 01:48:42 → 열림 = **6초**.
- **한 줄 원칙** — 페이지가 아니라 데이터베이스였다 — `not_found` 다음의 `invalid_input`이 오히려 「열렸다」는 신호.

### 사례 2 — `○○ 업무일정 v.02` DB 보기 7개, 연결로 읽힌 3 · 미공유 4

![슬라이드 4 — 실제 사례 ②: ○○ 업무일정 v.02 DB 보기 7개, 연결로 읽힌 3 · 미공유 4](assets/posts/notion-plus-10-not-shared-checklist/slide-04.jpg)

*(슬라이드 4의 나무 — 맨 위 「○○ 업무일정 v.02」 아래 왼쪽 보라 상자 「연결로 읽힌 3」(일정관리 709행 · Project 53행 · New database 0행)과 오른쪽 점선 상자 「미공유 4」(오피스 아래 1 · 프로젝트 콜아웃 1 · 오늘/월별 할 일 1 · 날짜 미지정 1, 위쪽에 Untitled), 오른쪽 화살표 상자 「→ Open source database → Add connections」, 맨 아래 띠 「페이지 공유는 닿지 않는다 — 연결된 보기는 원본 DB를 따로 맡긴다.」는 소스 4절 그대로입니다. 슬라이드 4에는 세 보기의 data source ID(`30c5c17c…` · `c615c17c…` · `4e85c17c…`), 미공유 4개의 원래 보기 이름(`● 오피스` 아래, `● 프로젝트` 콜아웃 안, `● 오늘/월별 할 일` 왼쪽 콜아웃 안, `★날짜 미지정 할일` 토글 안)과 `databases inspect` 응답 `ok`에 `data_sources: []`라는 실측, 노션 공식 도움말 인용, 캘린더 두 번째 탭 `Project`와 오른쪽 토글 `월별 할일` 안 `일정관리` 보기는 원본 data source가 공유돼 있어 읽힌다는 대조, 실무 기준 「제목이 있고 data source가 붙은 보기」가 활자로 없습니다.)*

- **2026-12-30 05:15 KST 실측** — `○○ 업무일정 v.02` 페이지 한 장의 데이터베이스 보기 **7개**.
- **연결로 읽힌 보기 3** — `일정관리` data source `30c5c17c-a3a7-8313-8f81-074519660bce` **709행** · `Project` data source `c615c17c-a3a7-8381-a5c3-87e511fbc9c5` **53행** · `New database` data source `4e85c17c-a3a7-83af-9830-072dc9751e77` **0행**.
- **연결에 공유되지 않은 보기 4** — 제목 `Untitled` · 데이터소스 0개 — `● 오피스` 아래 1 · `● 프로젝트` 콜아웃 안 1 · `● 오늘/월별 할 일` 왼쪽 콜아웃 1 · `★날짜 미지정 할일` 토글 안 1.
- **실측** — 그 4개 보기를 `databases inspect`로 부르면 응답은 `ok`인데 `data_sources: []` — 행·속성을 하나도 못 읽는다.
- **왜** — 페이지 한 장을 공유해도 그 안의 **연결된 보기(linked view)** 가 가리키는 원본 데이터베이스는 따로다 — 노션 공식 도움말: 연결된 데이터소스는 원본 데이터베이스의 접근 수준을 따른다("every linked data source will respect the access level of the original database").
- **대조** — 같은 페이지에서 캘린더 두 번째 탭 `Project`와 오른쪽 토글 `월별 할일` 안 `일정관리` 보기는 원본 data source가 공유돼 있어 읽힌다.
- **손보는 법** — 보기 이름 옆 `•••` → `Open source database`(원본 DB 열기) → 원본 DB를 연결에 `Add connections` · 안 쓰는 보기면 정리한다.
- **실무 기준** — 자동화가 읽어야 하는 보기는 「제목이 있고 data source가 붙은 보기」 — 실측 수치 3 / 7.
- **한 줄 원칙** — 페이지 공유는 닿지 않는다 — 연결된 보기는 원본 DB를 따로 맡긴다.

### 사례 3 — 연결(Connections) 추가 위치: `•••` → `More` → `Connections` → `Add connections`

![슬라이드 5 — 연결(Connections) 추가 위치: ••• → More → Connections → Add connections](assets/posts/notion-plus-10-not-shared-checklist/slide-05.jpg)

*(슬라이드 5의 세 칸 — 「페이지 우측 상단 ••• 클릭」 → 「More → Connections 그룹 진입」 → 「Add connections (팝업에서 검색·선택)」, 오른쪽 아래 상자 「대안 경로: 개발자 포털 → Content access → Edit access」, 맨 아래 띠 「클릭 세 번. 연결은 사람 권한이 아니라 연결 자기 권한으로 움직인다.」는 소스 5절 그대로입니다. 슬라이드 5에는 절차의 ④ 「이제 그 페이지 ••• 메뉴에 연결 이름이 보인다」, 새 UI 이름 `•••` → `Connections` → `+ Add connection`과 「이 페이지와 모든 하위 페이지에 접근」 확인, 끊기 `Disconnect`, 워크스페이스 연결 관리 `Settings` → `Connections` · 새 연결 찾기 `Settings` → `Browse connections`, 2026-12-21 실측(`…` 메뉴 `연결` 검색칸에 `pickle` → `결과 없음`), 공식 문장 「페이지를 맡긴 사람이 워크스페이스를 떠나도 연결의 접근은 남는다」, 같은 연결을 두 번 붙일 필요는 없다는 점이 활자로 없습니다.)*

- **절차(노션 공식 도움말, 2026-12-30 확인)** — ① 페이지 오른쪽 위 `•••` → `More` ② `Connections` 그룹에서 `Add connections` ③ 팝업에서 연결을 검색·선택 ④ 이제 그 페이지 `•••` 메뉴에 연결 이름이 보인다.
- **새 UI 이름** — `•••` → `Connections` → `+ Add connection` · 선택한 뒤 「이 페이지와 모든 하위 페이지에 접근」을 확인한다.
- **끊기** — 연결 이름에 마우스를 올려 `Disconnect`.
- **다른 길** — 개발자 포털 → 해당 연결 → `Content access` 탭 → `Edit access` → 페이지·DB 선택 (연결 소유자·워크스페이스 소유자).
- **워크스페이스 연결 관리** — `Settings` → `Connections` · 새 연결 찾기: `Settings` → `Browse connections`.
- **실측(2026-12-21)** — 사용자 화면의 `…` 메뉴 `연결` 검색칸에 `pickle` → `결과 없음` · 그 아래 `연결 관리`·`개발자 포털` — 새 워크스페이스에 연결이 아직 설치되지 않은 상태였다.
- **공식 사실** — 연결은 사람이 아니라 연결 자기 권한으로 움직인다 — 페이지를 맡긴 사람이 워크스페이스를 떠나도 연결의 접근은 남는다.
- **같은 연결을 두 번 붙일 필요는 없다** — 페이지에 이미 붙어 있으면 `•••` 메뉴에 연결 이름이 보인다.
- **한 줄 원칙** — 페이지 `•••` → `More` → `Connections` → `Add connections` — 클릭 세 번.

### 사례 4 — 상위 페이지 공유 상속 규칙: 부모 한 장이면 자식 전부, 단 연결된 보기 원본은 따로

![슬라이드 6 — 상위 페이지 공유 상속 규칙: 부모 한 장이면 자식 전부, 단 연결된 보기 원본은 따로](assets/posts/notion-plus-10-not-shared-checklist/slide-06.jpg)

*(슬라이드 6의 나무 — 「부모 페이지 공유 (Add connections)」 아래 「하위 페이지 (Child)」 4장이 「모든 하위 페이지 자동 접근」으로 이어지고, 오른쪽 점선 상자 「예외」에 「① 연결된 보기 원본 (데이터베이스 접근은 별도)」·「② 다른 워크스페이스 (연결은 한 워크스페이스 전용)」, 맨 아래 띠 「부모 한 장이면 자식 전부 — 연결된 보기 원본과 다른 워크스페이스는 예외.」는 소스 6절 그대로입니다. 슬라이드 6에는 노션 공식 문장 "Access is inherited. Sharing a parent page with the connection grants access to all of its child pages as well", 확인 문구 "Confirm the connection can access the page and all of its child pages", 「내리기만 한다」(자식에서 부모로 올라가지 않고 옆 페이지로도 번지지 않는다 · 새 최상위 페이지는 다시 `Add connections`), 실측 하위 페이지 `정기점검`·`○○(피클)`이 읽힌다는 점, 실무 규칙 「공유할 부모 1장」, `내 회의` DB처럼 데이터베이스를 전체 페이지로 열어 맡기면 21행이 열린다는 실측 안내가 활자로 없습니다.)*

- **공식 사실** — 부모 페이지를 연결에 공유하면 그 하위 페이지 전부에 접근이 생긴다 — "Access is inherited. Sharing a parent page with the connection grants access to all of its child pages as well"(2026-12-30 확인).
- **확인 문구** — "Confirm the connection can access the page and all of its child pages".
- **내리기만 한다** — 자식에서 부모로 올라가지 않고, 옆 페이지로도 번지지 않는다 — 새 최상위 페이지는 다시 `Add connections`.
- **실측** — `○○ 업무일정 v.02` 아래 하위 페이지 `정기점검`·`○○(피클)`은 연결로 읽힌다 — 페이지 한 장이 아래로 이어진다.
- **예외 ① 연결된 보기** — 페이지 안의 연결된 보기는 원본 데이터베이스의 접근 수준을 따른다 — 원본이 연결에 없으면 빈 보기 (사례 ②의 4개).
- **예외 ② 다른 워크스페이스** — 연결은 한 워크스페이스 전용이다 — 워크스페이스가 바뀌면 그 워크스페이스에서 다시 맡긴다 (사례 6).
- **실무 규칙** — 자동화에 맡기는 단위는 「페이지 한 장」보다 「공유할 부모 1장」 — 대시보드 한 장을 맡기면 그 아래 하위 페이지가 따라온다.
- **실측 안내** — `내 회의` DB처럼 데이터베이스를 전체 페이지로 열어 `•••` → `Connections`에서 맡기면 그 DB의 행 전부가 열린다 (21행).
- **한 줄 원칙** — 부모 한 장이면 자식 전부 — 연결된 보기 원본과 다른 워크스페이스는 예외.

### 사례 5 — 페이지 ID vs 데이터베이스 ID: `?v=` 앞이 DB, 뒤는 보기, 데이터소스는 링크 밖

![슬라이드 7 — 페이지 ID vs 데이터베이스 ID: ?v= 앞이 DB, 뒤는 보기, 데이터소스는 링크 밖](assets/posts/notion-plus-10-not-shared-checklist/slide-07.jpg)

*(슬라이드 7의 확대 도면 — `…/p/[32-char ID]?v=[32-char ID]`에서 `?v=` 앞을 「데이터베이스 ID (DB) — 페이지 URL의 핵심 데이터베이스 식별자 (32자)」, 뒤를 「보기 ID (View ID, DB ID가 아닙니다) — 특정 보기 필터/정렬 상태 식별」로 가르고, 왼쪽 아래 팁 「DB ID를 페이지로 부르면 invalid_input, 보기 ID를 데이터소스로 부르면 not_found.」, 오른쪽 아래 상자 「데이터소스 ID (databases inspect 결과) — 링크 외부에 별도 존재, DB의 원본 소스 식별자」, 맨 아래 띠 「?v= 앞이 DB, 뒤는 보기, 데이터소스는 링크 밖 — 링크에 ?v=가 없으면 페이지다.」는 소스 7절 그대로입니다. 슬라이드 7에는 32자리 16진수(하이픈 8-4-4-4-12 형식), 데이터소스 ID를 찾는 길(DB 메뉴 `Manage data sources` → `Copy data source ID`), 2025-09-03 API 이후 데이터베이스는 데이터소스를 담는 그릇이라는 공식 사실, `내 회의` 실제 링크와 세 ID(DB ID `43f5c17c-a3a7-80d1-bbf6-c05cf01750b9` · 보기 ID `43f5c17c-a3a7-80ab-b7bd-000c47c16d8e` · 데이터소스 ID `43f5c17c-a3a7-8043-a1a1-000b75e5197c`), 실수 두 가지의 시각(01:47:23)이 활자로 없습니다.)*

- **32자리 16진수**(하이픈 8-4-4-4-12 형식) — **링크의 어디에 있느냐**로 갈린다.
- **페이지 ID** — 링크 맨 끝 32자리 (`/p/<32자리>`).
- **데이터베이스 ID** — 전체 페이지로 연 DB 링크에서 `?v=` **앞** 32자리.
- **보기(view) ID** — `?v=` **뒤** 32자리 — DB ID가 아니다.
- **데이터소스 ID** — 링크에 없다 — `databases inspect` 결과의 `data_sources[].id` 또는 DB 메뉴 `Manage data sources` → `Copy data source ID`.
- **공식 사실(2025-09-03 API 이후)** — 데이터베이스는 하나 이상의 데이터소스를 담는 그릇이다 — 행을 읽고 쓰는 열쇠는 데이터소스 ID다.
- **실측(`내 회의` 링크, 2026-12-30 01:48)** — 링크 `…/p/43f5c17ca3a780d1bbf6c05cf01750b9?v=43f5c17ca3a780abb7bd000c47c16d8e`.
- **같은 링크에서 갈라낸 세 ID** — DB ID `43f5c17c-a3a7-80d1-bbf6-c05cf01750b9` · 보기 ID `43f5c17c-a3a7-80ab-b7bd-000c47c16d8e` · 데이터소스 ID `43f5c17c-a3a7-8043-a1a1-000b75e5197c`.
- **실측 실수 두 가지** — ① DB ID를 `pages inspect`에 넣으면 `invalid_input` — "Provided ID … is a database, not a page" ② 보기 ID를 `data-sources inspect`에 넣으면 `not_found` (01:47:23).
- **한 줄 원칙** — `?v=` 앞이 DB, 뒤는 보기, 데이터소스는 링크 밖 — 링크에 `?v=`가 없으면 페이지다.

### 사례 6 — 워크스페이스 전환·중복 연결 점검: 같은 페이지 이름도 워크스페이스가 다르면 남

![슬라이드 8 — 워크스페이스 전환·중복 연결 점검: 같은 페이지 이름도 워크스페이스가 다르면 남](assets/posts/notion-plus-10-not-shared-checklist/slide-08.jpg)

*(슬라이드 8의 두 건물 — 왼쪽 「옛 워크스페이스」는 문에 빨간 X와 `not_found`(연결 끊김 접근 불가), 가운데 「notion me (지금 연결된 사용자·워크스페이스 이름 확인)」, 오른쪽 「새 워크스페이스 - ○○건축사사무소」는 「○○ 업무일정 v.02」 문이 열려 「정상 연결 · 활성 워크스페이스」, 아래 상자 「실무 팁: 안 쓰는 옛 연결은 Disconnect 처리, 자동화 ID 업데이트 필수.」, 맨 아래 띠 「페이지 이름이 같아도 워크스페이스가 다르면 남 — notion me와 워크스페이스 이름부터.」는 소스 8절 그대로입니다. 슬라이드 8에는 12-21 18:01 `not_found` → 브라우저 「이 페이지에 대한 사용 권한 없음」 → 그날 캡처 `연결` 검색칸 `pickle` `결과 없음` → 연결 카드(`connected notion`)에도 `not_found`, 12-22 09:33~35 사용자 캡처(옛 워크스페이스 vs 새 워크스페이스, "현재 선택한 페이지가 없습니다"), 09:36:52 `notion (○○건축사사무소 워크스페이스)` 연결 성공 → `○○ 업무일정 v.02`·`○○(일정 및 업무일지)`·업무일지 조회 OK, 점검 ③ 계정 전환(`Add another account` · Windows `Alt + Shift + 숫자`), 12-22 09:51 5분 동기화 재가동이 활자로 없습니다.)*

- **2026-12-21 18:01** — 새 워크스페이스의 `○○ 업무일정 v.02` 링크 → `not_found` · 브라우저로 열면 「이 페이지에 대한 사용 권한 없음」.
- **그날 화면 캡처** — `…` 메뉴 `연결`에 `pickle` 검색 → `결과 없음` · 연결 카드로 다시 연결(`connected notion`)에도 `not_found` — 연결이 옛 워크스페이스에 붙어 있었다.
- **2026-12-22 09:33~35 사용자 캡처** — 계정 목록 맨 위 옛 워크스페이스(옛 계정)·맨 아래 새 워크스페이스(새 계정) — 새 워크스페이스를 골랐는데 "현재 선택한 페이지가 없습니다".
- **2026-12-22 09:36:52** — `notion (○○건축사사무소 워크스페이스)` 연결 성공 → `○○ 업무일정 v.02`·`○○(일정 및 업무일지)`·업무일지 조회 OK.
- **점검 ① 워크스페이스** — `notion me`로 지금 연결된 사용자·워크스페이스 이름을 확인한다 — 실측 연결 사용자 `○○건축사사무소` · 워크스페이스 `○○건축사사무소 워크스페이스`.
- **점검 ② 중복 연결** — 연결은 워크스페이스마다 따로 생긴다 — 옛 워크스페이스와 새 워크스페이스에 같은 이름의 연결이 둘 다 있으면 지금 어느 쪽이 붙었는지 이름으로 가린다 · 새 워크스페이스 쪽만 쓰고 안 쓰는 것은 `Disconnect`.
- **점검 ③ 계정 전환** — 왼쪽 아래 워크스페이스 이름 → `Add another account`로 한 번 로그인해 두면 클릭 한 번으로 오간다 · Windows `Alt + Shift + 숫자`.
- **실무** — 자동화·예약이 옛 ID를 들고 있으면 워크스페이스를 옮긴 날부터 조용히 `not_found` — 새 워크스페이스에서 받은 ID로 바꾼다(2026-12-22 09:51 5분 동기화 재가동).
- **한 줄 원칙** — 페이지 이름이 같아도 워크스페이스가 다르면 남 — `notion me`와 워크스페이스 이름부터.

### 사례 7 — 1분 점검표: 「Not shared」가 뜨면 여섯 단계 플로우차트

![슬라이드 9 — 1분 점검표: 「Not shared」가 뜨면 여섯 단계 플로우차트](assets/posts/notion-plus-10-not-shared-checklist/slide-09.jpg)

*(슬라이드 9의 워터폴 — STEP 01 「문구 갈래 (not_found → STEP 4 / invalid_input → DB로 다시 부르기)」 5초 → STEP 02 「ID 확인 (?v= 유무로 DB와 보기 구분)」 10초 → STEP 03 「워크스페이스 확인 (notion me)」 10초 → STEP 04 「연결 추가 (Add connections)」 10초 → STEP 05 「상속·원본 확인 (부모/연결된 보기 원본)」 10초 → STEP 06 「재조회 (열리면 끝, 안되면 Disconnect 후 반복)」 10초, 맨 아래 띠 「문구 → ID → 워크스페이스 → 연결 → 원본 → 재조회.」는 소스 9절 그대로입니다. 슬라이드 9에는 STEP 1의 `object_not_found`(404) 갈래, 시간 합계 5 + 10 + 10 + 10 + 10 + 10 = 1분, `내 회의` 실측 대입(STEP 1 `not_found` → STEP 4 연결 추가 → 6초 뒤 STEP 1 `invalid_input` → STEP 2에서 DB로 다시 → 21행)이 활자로 없습니다.)*

- **STEP 1 (5초) 문구 갈래** — `not_found`(안 보임 → STEP 4로) / `invalid_input`("is a database, not a page" → 데이터베이스로 다시 부른다) / `object_not_found`(404).
- **STEP 2 (10초) ID 확인** — 링크에 `?v=`가 있으면 DB ID는 앞 32자리 · 없으면 페이지 ID — 보기 ID·데이터소스 ID를 섞지 않았나.
- **STEP 3 (10초) 워크스페이스 확인** — `notion me` — 지금 연결된 워크스페이스가 이 페이지가 있는 곳인가.
- **STEP 4 (10초) 연결 확인·추가** — 페이지 `•••` → `More` → `Connections` → `Add connections` → 연결 선택.
- **STEP 5 (10초) 상속·원본** — 하위 페이지면 부모가 맡겨졌나 · 연결된 보기면 원본 DB가 맡겨졌나.
- **STEP 6 (10초) 1분 안에 다시 조회** — 열리면 끝 · 안 되면 `Disconnect` → `Add connections` 다시 · 그래도 안 되면 자동화를 다시 돌린다.
- **시간 합계** — 5 + 10 + 10 + 10 + 10 + 10 = **1분** — 1분 점검표.
- **실측 대입** — 2026-12-30 `내 회의` — STEP 1에서 `not_found` → STEP 4에서 연결 추가 → 6초 뒤 STEP 1의 `invalid_input`(데이터베이스였다) → STEP 2에서 DB로 다시 → 21행.
- **한 줄 원칙** — 문구 → ID → 워크스페이스 → 연결 → 원본 → 재조회 — 여섯 단계, 1분.

### 사례 8 — 팀원에게 보낼 요청 문구 템플릿: 링크와 세 클릭을 한 문장으로

![슬라이드 10 — 팀원에게 보낼 요청 문구 템플릿: 링크와 세 클릭을 한 문장으로](assets/posts/notion-plus-10-not-shared-checklist/slide-10.jpg)

*(슬라이드 10의 말풍선 네 개 — CASE A 「링크가 not_found일 때」: "오른쪽 위 ••• → More → Connections → Add connections에서 'Pickle'을 추가해 주세요. 부모 페이지에 붙이면 하위도 열립니다." · CASE B 「데이터베이스 (?v=)」: "보내 주신 링크는 데이터베이스예요. ••• → More → Connections → Add connections에서 연결을 추가해 주세요." · CASE C 「연결된 보기」: "보기 이름 옆 ••• → Open source database로 원본 DB를 연 다음 연결해 주세요." · CASE D 「워크스페이스 변경」: "새 워크스페이스로 바꾼 뒤 ••• → Connections → Add connections에서 연결을 추가해 주세요.", 아래 경고 상자 「⚠ (이메일·비밀번호 요구 금지)」, 맨 아래 띠 「링크 + 세 클릭을 한 문장으로 — 요청은 짧을수록 빨리 열린다.」는 소스 10절 그대로입니다. 슬라이드 10에는 2026-12-30 01:47:25 실제로 보낸 문구 전문, 다시 보낸 01:48:42 → 6초 뒤 열림, 「요청하지 말 것: 이메일·비밀번호·권한 등급 — 연결에는 초대나 권한 등급이 아니라 `Connections` 등록만 필요하다」, 한 문장 공식이 활자로 없습니다.)*

- **문구 A (링크가 `not_found`일 때)** — 「보내 주신 노션 링크가 제 연결에 아직 안 열려요(not_found). 노션에서 그 페이지 오른쪽 위 ••• → More → Connections → Add connections에서 'Pickle'을 추가해 주세요. 부모 페이지에 붙이면 하위 페이지도 함께 열립니다.」
- **문구 B (링크 주소에 `?v=`가 붙어 있을 때 — 데이터베이스)** — 「보내 주신 링크는 데이터베이스예요. 그 화면에서 ••• → More → Connections → Add connections로 연결을 추가해 주세요.」
- **문구 C (연결된 보기일 때)** — 「이 보기는 다른 DB의 연결된 보기예요. 보기 이름 옆 ••• → Open source database로 원본 DB를 연 다음, 그 페이지에서 연결을 추가해 주세요.」
- **문구 D (워크스페이스가 바뀌었을 때)** — 「새 워크스페이스에는 연결이 아직 없어요. 노션 왼쪽 아래에서 새 워크스페이스로 바꾼 뒤 ••• → Connections → Add connections로 연결을 추가해 주세요.」
- **실측 문구(2026-12-30 01:47:25, 실제로 보낸 말)** — 「보내 주신 링크 페이지가 피클 연결에 아직 안 열려 있어요(not_found). 노션에서 그 페이지 오른쪽 위 ⋯ → 연결(Connections)에서 Pickle을 추가해 주시면 바로 열어서 회의록 DB를 훑어볼게요!」
- **그 뒤** — 사용자가 연결을 추가하고 링크를 다시 보낸 01:48:42 → **6초** 뒤 열림 — 요청 문구 한 통이면 끝.
- **요청하지 말 것** — 이메일·비밀번호·권한 등급 — 연결에는 초대나 권한 등급이 아니라 `Connections` 등록만 필요하다.
- **한 문장 공식** — 「링크가 제 연결에 아직 안 열려요」 + `•••` → `More` → `Connections` → `Add connections` + 「부모에 붙이면 하위 페이지도」.
- **한 줄 원칙** — 링크 + 세 클릭을 한 문장으로 — 요청은 짧을수록 빨리 열린다.

### 실전 운영 수치·실행 기록 — 숫자로 보는 「Not shared」 1분 점검표

- **`내 회의` DB** — database `43f5c17c-a3a7-80d1-bbf6-c05cf01750b9` · data source `43f5c17c-a3a7-8043-a1a1-000b75e5197c` · 속성 `회의 이름`(title) · `날짜`(date) · `참석자`(people) · **21행**(12-23~12-29).
- **1분 29초 타임라인(12-30 01:47~01:48 KST)** — 01:47:19 링크 수신 → 01:47:21 `pages inspect` `not_found` → 01:47:23 `?v=` 값을 데이터소스로 `not_found` → 01:47:25 연결 추가 안내 → 01:47:53 재확인 `not_found` → 01:48:42 링크 재수신 → 01:48:44 `pages inspect` `invalid_input`("is a database, not a page") → 01:48:48 `databases inspect` 성공 → 01:48:51 `data-sources query` 21행. 링크 01:47:19 → 열림 01:48:48 = **1분 29초** · 안내 01:47:25 → 열림 1분 23초 · 재수신 01:48:42 → 열림 **6초**.
- **`내 회의` 링크의 세 ID** — DB ID `43f5c17c-a3a7-80d1-bbf6-c05cf01750b9` · 보기 ID `43f5c17c-a3a7-80ab-b7bd-000c47c16d8e`(`?v=` 뒤) · 데이터소스 ID `43f5c17c-a3a7-8043-a1a1-000b75e5197c`.
- **`○○ 업무일정 v.02` 페이지**(`fb65c17c-a3a7-82b5-bcc1-817b4107eb52`)(2026-12-30 05:15 KST) — 블록 트리에서 DB 보기 **7개** — 연결로 읽힌 3: `일정관리` data source `30c5c17c-a3a7-8313-8f81-074519660bce` **709행** · `Project` data source `c615c17c-a3a7-8381-a5c3-87e511fbc9c5` **53행** · `New database` data source `4e85c17c-a3a7-83af-9830-072dc9751e77` **0행** / 미공유 4: 제목 `Untitled` · data_sources `[]` — `● 오피스` 아래 · `● 프로젝트` 콜아웃 안 · `● 오늘/월별 할 일` 왼쪽 콜아웃 안 · `★날짜 미지정 할일` 토글 안.
- **워크스페이스 전환 이력** — 12-21 18:01 새 `○○ 업무일정 v.02` 링크 `not_found` → 브라우저 「이 페이지에 대한 사용 권한 없음」 → `연결` 검색 `pickle` `결과 없음` → `connected notion` 카드에도 `not_found` → 12-22 09:33~35 옛 워크스페이스 vs 새 워크스페이스 캡처("현재 선택한 페이지가 없습니다") → 09:36:52 `notion (○○건축사사무소 워크스페이스)` 연결 성공 → 09:51 5분 동기화 재가동.
- **`notion me`(05:15)** — 연결 사용자 `21bd872b-594c-81a7-9ba7-0002fedbdcd9` · 워크스페이스 `7e75c17c-a3a7-81d7-9ef8-000379579fb1`(이름은 `○○건축사사무소`로 가림).
- **1분 점검표 시간** — 5 + 10 + 10 + 10 + 10 + 10 = **1분** · STEP 1 문구 갈래만 5초, 나머지 다섯 단계 10초씩.
- **복구 창** — 휴지통 30일 → 삭제됨 30일 → 영구 삭제.
- **한 줄 원칙** — 없어 보이면 먼저 「맡겨졌나」를 본다 — 1분이면 열린다.

---

## ③ 미지안 노션 화면으로 따라하기 — 연결 점검·복구 5단계

![슬라이드 11 — 따라하기: 연결 점검·복구 5단계 체크리스트](assets/posts/notion-plus-10-not-shared-checklist/slide-11.jpg)

*(슬라이드 11의 계단 — 왼쪽 위 RECOVERY PLAN 상자 「복구: 휴지통 30일 → 삭제됨 30일 → 영구 삭제」, 계단 다섯 칸 STEP 01 「ID 갈래 (?v= 구분)」 → STEP 02 「워크스페이스 (이 페이지가 있는 곳인가)」 → STEP 03 「연결 추가 (••• → More → Connections → Add connections)」 → STEP 04 「상속·원본 (부모 한 장, 원본 DB 따로)」 → STEP 05 「재조회·정리 (안 쓰는 연결 Disconnect)」, 맨 아래 띠 「ID → 워크스페이스 → 연결 → 원본 → 재확인 — 다섯 단계, 1분.」은 소스 11절 그대로입니다. 슬라이드 11에는 STEP 03의 대안 경로(개발자 포털 `Content access` → `Edit access`), STEP 05의 「옛 워크스페이스 ID를 쓰는 자동화는 새 ID로 바꾼다」, 복구 순서의 출처(notion.com/help/duplicate-delete-and-restore-content), 다 됐다면의 실측(`내 회의` 21행 · `일정관리` 709행 · `Project` 53행)이 활자로 없습니다.)*

| 단계 | 하는 일 | 실제 값·설정 |
| --- | --- | --- |
| STEP 01 ID 갈래 | 링크에서 `?v=` 앞 32자리(DB ID)와 `?v=` 뒤(보기 ID), 링크 밖의 데이터소스 ID를 구분한다 | 실측: `내 회의` DB ID `43f5c17c…` · 보기 ID `43f5c17c…` · 데이터소스 ID `43f5c17c…` |
| STEP 02 워크스페이스 | `notion me`로 연결된 워크스페이스 이름을 확인한다 — 이 페이지가 그 워크스페이스에 있나 | 실측: 연결 사용자 `○○건축사사무소` · 워크스페이스 `○○건축사사무소 워크스페이스` |
| STEP 03 연결 추가 | 페이지·DB `•••` → `More` → `Connections` → `Add connections` → 연결 선택 (다른 길: 개발자 포털 `Content access` → `Edit access`) | 실측: 01:47:25 안내 → 01:48:42 링크 재수신 → 01:48:48 21행 열림 |
| STEP 04 상속·원본 | 하위 페이지면 부모 페이지 한 장, 연결된 보기면 원본 DB를 따로 맡긴다 | 실측: `○○ 업무일정 v.02` 보기 7개 중 3 읽힘 · 미공유 4 |
| STEP 05 재조회·정리 | 1분 안에 다시 조회 · 안 쓰는 연결은 `Disconnect` · 옛 워크스페이스 ID를 쓰는 자동화는 새 ID로 바꾼다 | 실측: 재수신 후 6초 · 12-22 09:51 5분 동기화 재가동 |

- **STEP 01 ID 갈래** — 링크에서 `?v=` 앞 32자리(DB ID)와 `?v=` 뒤(보기 ID), 링크 밖의 데이터소스 ID를 구분한다.
- **STEP 02 워크스페이스** — `notion me`로 연결된 워크스페이스 이름을 확인한다 — 이 페이지가 그 워크스페이스에 있나.
- **STEP 03 연결 추가** — 페이지·DB `•••` → `More` → `Connections` → `Add connections` → 연결 선택 (다른 길: 개발자 포털 `Content access` → `Edit access`).
- **STEP 04 상속·원본** — 하위 페이지면 부모 페이지 한 장, 연결된 보기면 원본 DB를 따로 맡긴다.
- **STEP 05 재조회·정리** — 1분 안에 다시 조회 · 안 쓰는 연결은 `Disconnect` · 옛 워크스페이스 ID를 쓰는 자동화는 새 ID로 바꾼다.
- **복구 순서** — `not_found` → 위 5단계 → 그래도 안 되면 삭제 여부 확인 — 휴지통 30일 → 삭제됨 30일 → 영구 삭제(notion.com/help/duplicate-delete-and-restore-content).
- **다 됐다면** — 결과물 — 연결된 페이지에서 행이 읽힌다 (실측 `내 회의` 21행 · `일정관리` 709행 · `Project` 53행).
- **한 줄 원칙** — ID → 워크스페이스 → 연결 → 원본 → 재확인 — 다섯 단계, 1분.

---

## ④ 복사용 템플릿 — 「Not shared」 1분 점검표 5줄 체크리스트

아래 다섯 줄을 그대로 복사해 내 사무소의 「Not shared」 점검을 합니다. *(이 글에는 가상 예시가 없고, 모든 값은 실측입니다.)*

- [ ] 1. ID 갈래 — 링크에서 `?v=` 앞 32자리(DB ID)와 `?v=` 뒤(보기 ID), 링크 밖의 데이터소스 ID를 구분한다
- [ ] 2. 워크스페이스 — `notion me`로 연결된 워크스페이스 이름을 확인한다 — 이 페이지가 그 워크스페이스에 있나
- [ ] 3. 연결 추가 — 페이지·DB `•••` → `More` → `Connections` → `Add connections` → 연결 선택 (다른 길: 개발자 포털 `Content access` → `Edit access`)
- [ ] 4. 상속·원본 — 하위 페이지면 부모 페이지 한 장, 연결된 보기면 원본 DB를 따로 맡긴다
- [ ] 5. 재조회·정리 — 1분 안에 다시 조회 · 안 쓰는 연결은 `Disconnect` · 옛 워크스페이스 ID를 쓰는 자동화는 새 ID로 바꾼다

다 됐다면: 결과물 — 연결된 페이지에서 행이 읽힌다 (실측 `내 회의` 21행 · `일정관리` 709행 · `Project` 53행). 다섯 줄이면 「Not shared」가 떠도 1분 안에 열립니다.

---

## ⑤ 체크리스트 — 스스로 확인

- [ ] 「Not shared」 — 연결(Connection)에 페이지가 맡겨지지 않은 상태 · 노션 API는 페이지 없음과 접근 권한 없음을 똑같이 404 `object_not_found`로 답한다 · 새 연결은 페이지 접근 0에서 시작 · 검색에도 안 나온다 · 브라우저는 「이 페이지에 대한 사용 권한 없음」(2026-12-21 실측)
- [ ] 두 얼굴 — `not_found`(안 보임 — 이 연결에 맡겨지지 않음) vs `invalid_input`("is a database, not a page" — 데이터베이스 ID를 페이지로 부름) · 01:47~01:48 `내 회의` 실측 흐름: `not_found` → 연결 추가 → `invalid_input` → 열림
- [ ] 사례 ① `내 회의` DB — 01:47:19 링크 수신 → 01:47:21 `not_found` → 01:47:23 `?v=` 값을 데이터소스로 확인 `not_found` → 01:47:25 연결 추가 안내 → 01:47:53 재확인 `not_found` → 01:48:42 링크 재수신 → 01:48:44 `invalid_input` → 01:48:48 `databases inspect` 성공 → 01:48:51 `data-sources query` **21행**(12-23~12-29) · 1분 29초 · 재수신 후 6초 · 안내 후 1분 23초
- [ ] `내 회의` DB — 제목 `내 회의` · 속성 `회의 이름`(title)·`날짜`(date)·`참석자`(people) · data source `43f5c17c-a3a7-8043-a1a1-000b75e5197c` · **21행**
- [ ] 사례 ② `○○ 업무일정 v.02` — DB 보기 7개 · 연결로 읽힌 3: `일정관리` 709행 · `Project` 53행 · `New database` 0행 / 미공유 4: 제목 `Untitled` · data_sources 0개 — `● 오피스` 아래 1 · `● 프로젝트` 콜아웃 안 1 · `● 오늘/월별 할 일` 왼쪽 콜아웃 1 · `★날짜 미지정 할일` 토글 안 1 · `databases inspect` 응답은 `ok`인데 `data_sources: []`
- [ ] 연결된 보기 — 원본 데이터베이스의 접근 수준을 따른다("every linked data source will respect the access level of the original database") · 대조: 캘린더 두 번째 탭 `Project`와 오른쪽 토글 `월별 할일` 안 `일정관리` 보기는 원본 data source가 공유돼 있어 읽힘 · 손보는 법: `•••` → `Open source database` → `Add connections`
- [ ] 연결 추가 — `•••` → `More` → `Connections` → `Add connections` → 검색·선택 · 새 UI `•••` → `Connections` → `+ Add connection` · 끊기 `Disconnect` · 다른 길: 개발자 포털 `Content access` → `Edit access` · 워크스페이스 관리 `Settings` → `Connections` · `Settings` → `Browse connections` · 12-21 실측 `pickle` 검색 `결과 없음`
- [ ] 공식 사실 — 연결은 연결 자기 권한으로 움직이고, 맡긴 사람이 워크스페이스를 떠나도 접근이 남는다 · 같은 연결을 두 번 붙일 필요는 없다
- [ ] 상속 규칙 — 부모 페이지를 공유하면 하위 페이지 전부에 접근("Access is inherited. Sharing a parent page with the connection grants access to all of its child pages as well") · 확인 문구 "Confirm the connection can access the page and all of its child pages" · 내리기만 한다(자식→부모 안 올라감 · 옆으로 안 번짐 · 새 최상위 페이지는 다시 `Add connections`) · 예외 ① 연결된 보기 원본 ② 다른 워크스페이스 · 실측 하위 페이지 `정기점검`·`○○(피클)` 읽힘
- [ ] ID 구분 — 페이지 ID: 링크 맨 끝 32자리(`/p/<32자리>`) · DB ID: `?v=` 앞 32자리 · 보기 ID: `?v=` 뒤 32자리 · 데이터소스 ID: 링크 밖(`databases inspect`의 `data_sources[].id` 또는 DB 메뉴 `Manage data sources` → `Copy data source ID`) · 실측 `내 회의` 세 ID: DB `43f5c17c-a3a7-80d1-bbf6-c05cf01750b9` · 보기 `43f5c17c-a3a7-80ab-b7bd-000c47c16d8e` · 데이터소스 `43f5c17c-a3a7-8043-a1a1-000b75e5197c`
- [ ] 실수 두 가지 — ① DB ID를 `pages inspect`에 넣으면 `invalid_input` ② 보기 ID를 `data-sources inspect`에 넣으면 `not_found`(01:47:23) · 2025-09-03 API 이후 데이터베이스는 하나 이상의 데이터소스를 담는 그릇 · 행을 읽고 쓰는 열쇠는 데이터소스 ID
- [ ] 워크스페이스 — 12-21 18:01 `not_found` → 화면 「이 페이지에 대한 사용 권한 없음」 → `pickle` 검색 `결과 없음` → 연결 카드(`connected notion`)에도 `not_found` · 12-22 09:33~35 캡처(옛 워크스페이스 vs 새 워크스페이스, "현재 선택한 페이지가 없습니다") · 09:36:52 `notion (○○건축사사무소 워크스페이스)` 연결 성공 · 09:51 5분 동기화 재가동
- [ ] 점검 — ① 워크스페이스: `notion me`(실측 연결 사용자 `○○건축사사무소` · 워크스페이스 `○○건축사사무소 워크스페이스`) ② 중복 연결: 워크스페이스마다 따로 생긴다, 안 쓰는 것은 `Disconnect` ③ 계정 전환: `Add another account` · Windows `Alt + Shift + 숫자`
- [ ] 1분 점검표 — STEP 1(5초) 문구 갈래 → STEP 2(10초) ID 확인 → STEP 3(10초) 워크스페이스 확인(`notion me`) → STEP 4(10초) 연결 확인·추가 → STEP 5(10초) 상속·원본 → STEP 6(10초) 1분 안에 다시 조회 · 합계 5 + 10 + 10 + 10 + 10 + 10 = 1분 · 실측 대입: `내 회의` STEP 1 `not_found` → STEP 4 연결 추가 → 6초 뒤 `invalid_input` → STEP 2 DB로 다시 → 21행
- [ ] 요청 문구 A(링크 `not_found`)·B(데이터베이스 `?v=`)·C(연결된 보기)·D(워크스페이스 변경) · 실측 문구(01:47:25) 전문 · 다시 보낸 01:48:42 → 6초 뒤 열림 · 요청하지 말 것: 이메일·비밀번호·권한 등급
- [ ] 복구 순서 — `not_found` → 위 5단계 → 그래도 안 되면 삭제 여부 확인 — 휴지통 30일 → 삭제됨 30일 → 영구 삭제(notion.com/help/duplicate-delete-and-restore-content)
- [ ] 따라하기 5단계: ID 갈래 → 워크스페이스 → 연결 추가 → 상속·원본 → 재조회·정리 · 다 됐다면: `내 회의` 21행 · `일정관리` 709행 · `Project` 53행
- [ ] 편 수: 슬라이드 12-30 05:15 스냅샷 vs 빌드 시점 430 → 431편 · 노션 20편 29 → 30편 · AI·자동화 201 → 202편

---

## 정리 — 1분 29초에 열린 `내 회의` DB · 다음 편 플러스 ⑪

![슬라이드 12 — 정리: 1분 29초에 열린 내 회의 DB · 다음 편 플러스 ⑪](assets/posts/notion-plus-10-not-shared-checklist/slide-12.jpg)

*(슬라이드 12의 두 상자 — METRICS // 01 「21행 / 1분 29초 / 보기 3/7 열림」과 RULES // 02 「연결은 페이지 단위, 워크스페이스마다 따로, 부모 한 장이면 자식 전부.」, 가운데 보라 띠 「넥스트 스텝 — 플러스 ⑪ — 무료·Plus·Business 한도 실전표 — 2026-12 기준 크레딧·자동화·파일 제한」, 왼쪽 아래 「Notion은 Notion Labs, Inc.의 상표입니다.」 각주, 맨 아래 띠 「없어 보이면 먼저 「맡겨졌나」를 본다 — 1분이면 열린다.」는 소스 12절 그대로입니다. 슬라이드 12에는 2026-12-30 05:15 KST 실측 상세(`내 회의` 링크 01:47:19 → 열림 01:48:48 = 1분 29초 · 연결 추가 뒤 재조회 6초 · 21행(12-23~12-29)), `○○ 업무일정 v.02` 보기 7개 중 연결로 읽힘 3(`일정관리` 709행 · `Project` 53행 · `New database` 0행) / 미공유 4(제목 `Untitled`), 순서(`not_found` → ① ID 갈래 ② 워크스페이스 ③ `•••` → `More` → `Connections` → `Add connections` ④ 상속·원본 ⑤ 재조회)가 활자로 없습니다.)*

- **실측(2026-12-30 05:15 KST)** — `내 회의` DB — 링크 01:47:19 → 열림 01:48:48 = **1분 29초** · 연결 추가 뒤 재조회 **6초** · **21행**(12-23~12-29).
- **`○○ 업무일정 v.02` DB 보기 7개** — 연결로 읽힘 **3**(`일정관리` 709행 · `Project` 53행 · `New database` 0행) / 미공유 **4**(제목 `Untitled`).
- **규칙** — 연결은 페이지 단위 · 부모 한 장이면 하위 페이지 전부 · 연결된 보기는 원본 DB 따로 · 워크스페이스마다 연결 따로.
- **순서** — `not_found` → ① ID 갈래 ② 워크스페이스 ③ `•••` → `More` → `Connections` → `Add connections` ④ 상속·원본 ⑤ 재조회.
- **다음 편 플러스 ⑪** — 「무료·Plus·Business 한도 실전표 — 2026-12 기준 크레딧·자동화·파일 제한」.

## 「노션 20편」과 「노션 20편 플러스」 — 시리즈 읽는 순서

「건축사의 노션 20편」은 건축사사무소 실무자가 노션을 처음 켜는 날부터 공개 페이지까지 가는 연재 20편이고, 그 탭에 **「노션 20편 플러스」 13편**이 차례로 이어집니다. 본편 1~20편 전체 목록과 6부 지도(초급 ①~④ · 중급 ⑤~⑧ · 고급 ⑨~⑪ · 활용 ⑫~⑭ · 심화 ⑮~⑰ · 응용 ⑱~⑳)는 [⑳편](/posts/notion-20-public-pages-homepage/)에 한 줄로 정리해 두었습니다. 시리즈 입구는 홈페이지 `AI·자동화` 아래 **`노션 20편` 세부 탭**이고, 이 편이 다루는 곳은 `내 회의` DB, `○○ 업무일정 v.02` 페이지와 그 데이터베이스 보기 7개, 그리고 그 페이지들의 연결(Connections) 설정입니다.

**「노션 20편 플러스」 10 / 13 — 이 편이 여는 자리**
- 본편에서 이어지는 편: [④ 단축키 20 · 검색 · 버전 기록](/posts/notion-04-shortcuts-search-history/) · [⑤ 데이터베이스 첫걸음](/posts/notion-05-database-basics/) · [⑭ 자동화 연결](/posts/notion-14-automation-connections/) · [⑯ 회의록·현장 기록·보고서](/posts/notion-16-meeting-notes-reports/) · [⑲ 공유·권한·계정 분리](/posts/notion-19-sharing-permissions-accounts/) · [⑳ 공개 페이지와 홈페이지](/posts/notion-20-public-pages-homepage/)
- 같은 소재의 피클 실무 기록: [피클 사례 ㉜ 새 노션 워크스페이스 전환 — 5분 캘린더 동기화와 예약 감시 4개 교체](/posts/pickle-notion-workspace-switch/) · [노션 일정 51건에서 대시보드 5단 구조까지 — 매일 8시 동기화 예약, 기록 규칙, 프로젝트 26건 개편](/posts/notion-schedule-51-dashboard-reorg-1128-1212/)
- 플러스 ① — [노션 AI 기록 DB 7곳](/posts/notion-plus-01-ai-record-dbs/)
- 플러스 ② — [노션 웹 클리핑(My Links)으로 건축AI 도구 22종 노트 → 홈페이지 22편](/posts/notion-plus-02-my-links-clipping/)
- 플러스 ③ — [노션을 콘텐츠 CMS로 — 「오늘의 5분 잡학」 글감 DB 110행, 하루 3회 자동 게시](/posts/notion-plus-03-content-cms-trivia/)
- 플러스 ④ — [정기점검 기록 52행 — 4년치 정기점검 이슈 49건 카드를 기록에서 글로](/posts/notion-plus-04-inspection-records-52/)
- 플러스 ⑤ — [노션을 5-AI 회의실로 — 5-AI 단톡방 대화 로그·공용 규칙 DB 설계](/posts/notion-plus-05-5ai-chatroom-db/)
- 플러스 ⑥ — [○○ 업무일정 v.02 오피스 대시보드 해부(4구역)](/posts/notion-plus-06-v02-dashboard-4zones/)
- 플러스 ⑦ — [AI델꼬 '내 AI 업무방' 대화 30건을 노션에 — 매일 21시 자동 저장 예약](/posts/notion-plus-07-ai-delkko-30-log/)
- 플러스 ⑧ — [날짜별 통째 스냅샷 백업 — 업무일정-BACK UP 아래 v.02 사본 4장](/posts/notion-plus-08-snapshot-backup/)
- 플러스 ⑨ — [노션 통째로 복사하기 — 강의 노션 zip 433MB에서 페이지 132·DB 143·행 1,192](/posts/notion-plus-09-export-zip-copy/)
- 플러스 ⑩ — 외부 공유·복구 시나리오 — 「Not shared」가 뜰 때 1분 점검표 (이 글)
- 플러스 ⑪ — 무료·Plus·Business 한도 실전표 — 2026-12 기준 크레딧·자동화·파일 제한 (다음 편)

**마무리 — 없어 보이면 먼저 「맡겨졌나」를 본다 — 21행은 1분 29초에 열렸다** — 2026-12-30 01:47:19, 보내온 링크를 열었더니 `not_found`였습니다. 「없는 페이지」가 아니라 연결에 **맡겨지지 않은 페이지**였지요. 오른쪽 위 `•••` → `More` → `Connections` → `Add connections`에서 `Pickle`을 추가해 달라고 한 줄 보냈더니, 01:48:42 같은 링크가 다시 왔고 6초 뒤 `invalid_input`("is a database, not a page") — 페이지가 아니라 데이터베이스였다는 신호와 함께 `내 회의` DB 21행이 열렸습니다. 링크부터 열림까지 **1분 29초**. 같은 워크스페이스의 `○○ 업무일정 v.02`에서는 DB 보기 7개 중 3개(`일정관리` 709행 · `Project` 53행 · `New database` 0행)만 읽혔고, `Untitled` 보기 4개는 「연결된 보기」의 원본 DB가 따로라 맡겨지지 않았습니다. 연결은 페이지 단위, 부모 한 장이면 자식 전부, 연결된 보기는 원본 DB 따로, 워크스페이스마다 연결 따로 — 「Not shared」가 뜨면 문구 → ID → 워크스페이스 → 연결 → 원본 → 재조회, 여섯 단계 1분이면 열립니다.

---

*슬라이드: 미지안건축사사무소 노션 워크스페이스 기준, 제미나이 노트북 제작. Notion은 Notion Labs, Inc.의 상표입니다.*
