---
title: ④ 로그인을 저장한다는 것
date: 2026-12-11
order: 4
category: AI·자동화
sub_category: 피클 실무
tags: 피클, Pickle, AI 비서, 금고, 보안 로그인, ChatGPT, 클로드, 제미나이, 정부24, 업무 자동화
summary: AI에게 일을 맡기려 할 때마다 "아이디를 입력하세요"에서 멈추던 문제를 해결한 이야기입니다. 비밀번호가 대화창을 거치지 않고 금고로 바로 들어가는 구조 덕분에, 관공서·쇼핑몰부터 여러 AI 도구까지 한 번에 이어 둘 수 있었습니다.
cover: assets/posts/pickle-vault-connections/cover.jpg
cover_alt: 로그인을 저장한다는 것 — 피클 활용 사례 4편 표지
slug: pickle-vault-connections
---

안녕하세요, 미지안 건축사사무소입니다.

[3편](/posts/pickle-notion-to-calendar/)에서 노션에 적은 일정이 5분 만에 구글 캘린더로 넘어가는 이야기를 적었습니다. 이번에는 그 모든 연결의 바탕이 되는 이야기, **아이디와 비밀번호를 안전하게 맡기는 금고** 이야기입니다.

![표지 — ④ 로그인을 저장한다는 것](assets/posts/pickle-vault-connections/cover.jpg)

![슬라이드 1 — 표지: 로그인을 저장한다는 것](assets/posts/pickle-vault-connections/slide-01.jpg)

## 단절

AI에게 일을 시키다가 가장 먼저 막히는 벽은 언제나 같습니다.

"먼저 로그인해 주세요."

![슬라이드 2 — 단절: 매번 같은 벽](assets/posts/pickle-vault-connections/slide-02.jpg)

서류 한 장을 뽑으려 해도, 예매를 하려 해도, 다른 AI 도구를 쓰려 해도 로그인 화면 앞에서 멈춥니다. 그렇다고 비밀번호를 채팅창에 그대로 적자니 찝찝합니다. 대화 기록에 평문으로 남기 때문입니다.

![슬라이드 3 — 찝찝함: 대화 기록에 평문으로 남는 비밀번호](assets/posts/pickle-vault-connections/slide-03.jpg)

결국 매번 사람이 직접 로그인해서 화면을 넘기다 보면 "내가 하는 게 빠르지" 하고 손에서 놓게 됩니다.

## 연결

피클에는 아이디와 비밀번호, 카드 정보를 따로 보관하는 **금고**가 있습니다.

![슬라이드 4 — 연결: 보안 카드 → 금고 → 사이트, 대화창은 거치지 않는다](assets/posts/pickle-vault-connections/slide-04.jpg)

핵심은 **비밀번호가 대화창을 지나가지 않는다**는 점입니다. 피클이 보안 로그인 카드를 띄우면 사용자가 거기에 입력하고, 그 값은 곧바로 암호화되어 금고로 들어갑니다. 피클은 그 사이트에 로그인할 수 있는 상태가 되지만, 실제 비밀번호 글자는 대화 내용에 남지 않습니다.

한 번만 금고에 넣어 두면 다음부터는 과정이 바뀝니다.

![슬라이드 5 — 한 번 입력해 두면 여러 문이 열린다](assets/posts/pickle-vault-connections/slide-05.jpg)

## 실제로 이어 둔 것들

지난 3주 동안 업무와 생활에 쓰는 사이트들을 하나씩 금고에 연결했습니다.

1. **관공서와 서류** — 정부24, 홈택스, 세움터. 등본이나 건축물대장 전유부를 발급받을 때 아이디와 공동인증·간편인증 경로만 이어 두어, 필요한 서류를 바로 뽑아 PDF와 검토 자료로 엮습니다.

![슬라이드 6 — 관공서: 정부24 · 홈택스 · 세움터에서 서류로](assets/posts/pickle-vault-connections/slide-06.jpg)

2. **생활과 구매** — 쿠팡, 예스24, 롯데시네마. 생필품 장바구니나 도서 리뷰 등록, 포인트·쿠폰 확인까지 그때그때 다시 로그인을 묻지 않습니다.

![슬라이드 7 — 생활: 장바구니 · 리뷰 · 쿠폰](assets/posts/pickle-vault-connections/slide-07.jpg)

3. **세 개의 AI 도구** — 제미나이(NotebookLM), 클로드, 그리고 오늘 확인을 마친 ChatGPT까지 연결해 두었습니다. 글·일정·코드 정리는 피클과 클로드가 맡고, 그림 중심 슬라이드는 제미나이 노트북이 만들고, 아이디어나 검토는 ChatGPT와 나누는 구조입니다.

![슬라이드 8 — AI 도구: 역할 분담](assets/posts/pickle-vault-connections/slide-08.jpg)

물론 모든 곳이 한 번에 열리지는 않습니다. 어떤 포털은 원격 브라우저 로그인을 자체 차단해 다른 우회 경로(메일 연동이나 붙여넣기 파일)를 쓰기도 하고, 보안문자가 뜨면 그 부분만 잠깐 화면을 넘겨 사람이 풀어 줍니다.

![슬라이드 9 — 예외: 우회로, 그리고 사람이 한 번](assets/posts/pickle-vault-connections/slide-09.jpg)

## 숫자로 보면

- **금고 연결 사이트**: 관공서·쇼핑·문화·AI 도구 **10곳**
- **대화창 노출 비밀번호**: **0건** (전용 보안 카드로만 입력)
- **연결된 AI 협업**: 피클 · 제미나이 · 클로드 · ChatGPT

![슬라이드 10 — 숫자로 보면: 10곳 · 0건 · 4개](assets/posts/pickle-vault-connections/slide-10.jpg)

## 무엇이 달라졌나

이제는 "로그인부터 해 달라"는 말이 줄었습니다. 한 번 금고를 열어 두면, 그다음부터는 "전유부 3건 뽑아 줘", "제미나이 노트북에서 슬라이드 만들어 줘"처럼 결과만 말하면 됩니다.

![슬라이드 11 — 변화: 결과만 말한다](assets/posts/pickle-vault-connections/slide-11.jpg)

다음 편(⑤)은 이렇게 연결된 두 메일함에서 **중복으로 예약돼 있던 메일 세 통을 찾아내 한 통으로 정리한 이야기**입니다.

![슬라이드 12 — 마무리: 다음 편 ⑤ 예약 메일](assets/posts/pickle-vault-connections/slide-12.jpg)
