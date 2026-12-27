---
title: "[입찰 공고 자동화 ③] 건축 설계공모 — 다섯 곳에서 찾고, 한 줄로 모은다"
date: 2026-12-10
category: AI·자동화
sub_category: 설계공모·LLM
tags: 업무 자동화, 설계공모, 건축HUB, 프로젝트 서울, 대한건축사협회, 노션, AI 활용
summary: 입찰 공고 자동화 시리즈 세 번째, 건축 설계공모입니다. 건축HUB·나라장터·프로젝트 서울·대한건축사협회·부산 다섯 출처에서 공모를 찾아 같은 사업은 한 행으로 합치고, 원문으로 검증하고, 참여를 검토하기로 한 것만 참가등록·작품접수 마감 두 일정으로 달력에 올리는 규칙을 정리했습니다.
cover: assets/posts/bid-auto-03-design-competition/cover.jpg
cover_alt: 입찰 공고 자동화 시리즈 3편 건축 설계공모 표지
slug: bid-auto-03-design-competition
---

안녕하세요, 미지안 건축사사무소입니다.

입찰 공고 자동화 시리즈 세 번째는 **건축 설계공모**입니다. 나라장터와 K-apt는 한 사이트에서 찾으면 되지만, 설계공모는 올라오는 곳이 여러 곳입니다. 그래서 공모는 '찾기'보다 **'모으기'**가 일이었습니다.

![표지 — 건축 설계공모](assets/posts/bid-auto-03-design-competition/cover.jpg)

![그림 1 — 시리즈 지도](assets/posts/bid-auto-03-design-competition/fig-01.jpg)

## 주요 출처 다섯 곳

![캡처 1 — 건축HUB 설계공모 정보서비스](assets/posts/bid-auto-03-design-competition/capture-01.jpg)

![슬라이드 2 — 주요 출처 다섯 곳](assets/posts/bid-auto-03-design-competition/slide-02.jpg)

| 출처 | 고른 이유 |
|---|---|
| 건축HUB | 공공 건축 설계공모의 공식 등록처 |
| 나라장터 | 공모가 입찰 공고로도 게시되는 경우 |
| 프로젝트 서울 | 서울시 공모 |
| 대한건축사협회 | 건축계 소식과 공모 안내 |
| 부산 설계공모 | 부산시 공모 |

기준은 두 가지였습니다. **중복이 적을 것**, 그리고 **공식 원문(공고문·지침서)을 확인할 수 있을 것**. 이 출처 목록은 처음에 Gemini와 대화하면서 정리했고, 그 내용을 ChatGPT가 다시 검토해 노션의 운영 규칙으로 옮겼습니다. 한 AI의 결과를 다른 AI가 검토한 셈입니다.

## 모을 때 지키는 네 가지

1. **같은 사업은 한 행.** 같은 공모가 건축HUB와 나라장터에 함께 올라오는 일이 흔합니다. 노션 공고관리 데이터베이스에는 사업마다 한 행만 두고, 어디서 발견했는지는 누적해 적습니다. 이를 위해 중복키, 공고차수, 공식 식별자, 발견 링크, 공식 문서 근거 칸을 따로 두었습니다.
2. **원문으로 검증.** 공고문과 지침서, 최신 정정 공고를 열어 날짜와 자격을 확인합니다. 날짜가 불확실하면 추정하지 않습니다.
3. **마감은 둘로.** 참가등록 마감과 작품접수 마감은 서로 다른 행동입니다. 달력에도 따로 올립니다.
4. **실패와 '공고 없음'은 다르다.** 어느 출처 검색이 실패한 날을 '공고 없음'으로 적지 않습니다. 다음 실행에서 그 구간을 보완합니다.

![슬라이드 3 — 규칙 첫째, 같은 사업은 한 줄로](assets/posts/bid-auto-03-design-competition/slide-03.jpg)

![슬라이드 4 — 규칙 둘째, 원문으로 검증합니다](assets/posts/bid-auto-03-design-competition/slide-04.jpg)

![슬라이드 5 — 규칙 셋째, 마감은 둘로 나눕니다](assets/posts/bid-auto-03-design-competition/slide-05.jpg)

![슬라이드 6 — 규칙 넷째, 검색 실패와 빈 공고는 다릅니다](assets/posts/bid-auto-03-design-competition/slide-06.jpg)

첫 실행에서는 최근 30일과 진행 중인 공모를 모두 확인해 **검토 후보 63건**을 한 번에 정리했고, 그 뒤로는 최근 7일의 신규·정정·취소만 봅니다.

![슬라이드 7 — 첫 실행은 넓게, 이후는 신규만](assets/posts/bid-auto-03-design-competition/slide-07.jpg)

## 모두 달력에 올리지 않는다

![슬라이드 8 — 모두 달력에 올리지 않습니다](assets/posts/bid-auto-03-design-competition/slide-08.jpg)

공모는 많고, 실제로 참여할 것은 적습니다. 그래서 달력에는 **사람이 '검토중' 또는 '참여'로 정한 공모만** 올립니다. 이렇게 정한 공모는 참가등록 마감과 작품접수 마감, 두 개의 일정이 됩니다.

아직 검토하지 않은 공모는 달력 대신 **일일 브리핑**에 '참여 검토 필요'로 올라옵니다. 당선작이나 결과 발표 소식은 모집 공고와 섞이지 않게 따로 적습니다.

![슬라이드 9 — 당선작 소식은 따로 적습니다](assets/posts/bid-auto-03-design-competition/slide-09.jpg)

## 마치며

설계공모 자동화에서 AI에게 맡긴 것은 **찾고, 합치고, 원문을 확인하는 일**입니다. 참여할지 말지는 여전히 건축사가 정합니다. 다만 그 판단을 할 때 눈앞에 놓인 것이 "흩어진 다섯 개의 게시판"이 아니라 **"검증된 한 장의 표"**라는 점이 달라졌습니다.

![슬라이드 10 — 인공지능의 일과 사람의 일](assets/posts/bid-auto-03-design-competition/slide-10.jpg)

![슬라이드 11 — 판단이 쉬워진 이유](assets/posts/bid-auto-03-design-competition/slide-11.jpg)

![슬라이드 12 — 정리, 흩어진 게시판에서 한 장의 표로](assets/posts/bid-auto-03-design-competition/slide-12.jpg)

다음 편은 마지막 갈래인 K아파트, 그리고 세 갈래를 매일 아침 하나로 묶는 **통합 브리핑**입니다.
