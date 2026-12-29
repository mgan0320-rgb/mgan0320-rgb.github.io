---
title: ⑤ 예약 메일 세 통이 한 통이 되기까지
date: 2026-12-11
order: 5
category: AI·자동화
sub_category: 피클 실무
tags: 피클, Pickle, AI 비서, 예약 메일, 지메일, 네이버 메일, 중복 정리, 업무 자동화
summary: 같은 날 같은 시각에 네이버 메일과 지메일 양쪽에 걸려 있던 예약 발송 메일. 첨부 파일 개수까지 비교해 중복을 막고, 발송 전날 재점검과 당일 발송 확인 예약까지 걸어 둔 이야기입니다.
cover: assets/posts/pickle-scheduled-mail-dedup/cover.jpg
cover_alt: 예약 메일 세 통이 한 통이 되기까지 — 피클 활용 사례 5편 표지
slug: pickle-scheduled-mail-dedup
---

아침 여덟 시. 같은 편지가 받은편지함에 두 통, 세 통 내려앉는다. 보낸 이는 한 사람인데, 어느 메일함에 걸어 두었는지가 기억나지 않는다. 실수는 늘 그렇게 조용히 겹친다.

[4편](/posts/pickle-vault-connections/)에서 금고로 여러 서비스와 AI 도구를 이어 둔 이야기를 적었다. 이번 편은 메일함이 연결되어 있었기 때문에 사고를 막을 수 있었던 실제 경험, **예약 메일 중복 정리** 이야기다.

![표지 — ⑤ 예약 메일 세 통이 한 통이 되기까지](assets/posts/pickle-scheduled-mail-dedup/cover.jpg)

![슬라이드 1 — 표지: 세 통, 한 통](assets/posts/pickle-scheduled-mail-dedup/slide-01.jpg)

## 단절

마감 날짜에 맞춰 메일을 미리 예약해 두는 일이 잦다.

![슬라이드 2 — 단절: 같은 8시](assets/posts/pickle-scheduled-mail-dedup/slide-02.jpg)

그런데 메일함을 여러 개 쓰다 보면 어느 쪽에 예약을 걸어 두었는지 헷갈린다. 네이버 메일에 걸어 둔 것을 깜빡하고 지메일에서 다시 예약을 건다. 혹은 수정본을 보내려고 새로 예약해 두고 기존 예약을 지우지 않는다.

그대로 두면 같은 수신자에게 같은 날 아침 8시에 메일이 두 통, 세 통 날아간다. 첨부 파일이 빠진 옛날 버전이 같이 갈 수도 있다.

![슬라이드 3 — 위험: 두 통, 세 통](assets/posts/pickle-scheduled-mail-dedup/slide-03.jpg)

## 연결

지메일과 네이버 메일 예약함이 한눈에 들어오니, 피클이 먼저 이상한 점을 발견한다.

![슬라이드 4 — 연결: 예약함 2개를 한눈에](assets/posts/pickle-scheduled-mail-dedup/slide-04.jpg)

12월 초, 다가오는 발송 일정을 점검하던 중 **같은 수신자에게 같은 날 아침 8시로 걸린 예약 메일**이 여러 통 겹쳐 있는 것을 찾아냈다. 한 번은 발송 당일 아침에, 또 한 번은 크리스마스 아침 8시 발송 건을 미리 보면서였다.

![슬라이드 5 — 발견: 겹친 예약](assets/posts/pickle-scheduled-mail-dedup/slide-05.jpg)

## 피클이 비교해 준 것

단순히 "중복이 있다"에서 멈추지 않고, 어느 쪽을 남겨야 하는지 판단할 재료를 한꺼번에 꺼내 보여 주었다.

![슬라이드 6 — 비교 기준: 수신자·시각·본문·첨부](assets/posts/pickle-scheduled-mail-dedup/slide-06.jpg)

1. **내용과 첨부 파일 대조** — 네이버 예약함에는 첨부 파일 **6개**가 모두 붙어 있는 완성본이 있었고, 지메일 예약함에는 첨부가 빠졌거나 본문이 다른 버전이 걸려 있었다.

![슬라이드 7 — 비교 결과: 완성본은 하나](assets/posts/pickle-scheduled-mail-dedup/slide-07.jpg)

2. **선택 카드로 한 번에 결정** — "지메일 예약을 취소할까요, 네이버 예약을 남길까요?"를 선택 버튼으로 띄워 주었다. 서술형으로 길게 답할 필요 없이 버튼 한 번으로 "첨부 6개짜리 1통만 남기자"고 정했다.

![슬라이드 8 — 결정: 터치 1번](assets/posts/pickle-scheduled-mail-dedup/slide-08.jpg)

3. **발송 전날과 당일 확인까지 예약** — 불필요한 예약 메일을 지운 뒤, 발송 전날 저녁 6시에 중복이 다시 생기지 않았는지 점검하고, 발송 당일 오전 8시 10분에 실제로 나갔는지 확인하는 알림까지 걸어 두었다.

![슬라이드 9 — 정리: 한 통만](assets/posts/pickle-scheduled-mail-dedup/slide-09.jpg)

## 숫자로 보면

- **점검 대상**: 네이버 메일 · 지메일 **2개 예약함**
- **비교 기준**: 수신자 · 발송 시각 · 본문 · **첨부 파일 개수(5개 vs 6개)**
- **결정 방식**: 선택 카드 **터치 1번**
- **사후 안전장치**: 전날 18:00 재점검 + 당일 08:10 발송 확인

![슬라이드 10 — 안전장치: 전날·당일 두 번 확인](assets/posts/pickle-scheduled-mail-dedup/slide-10.jpg)

![슬라이드 11 — 숫자로 보면: 2 · 6 · 1](assets/posts/pickle-scheduled-mail-dedup/slide-11.jpg)

## 무엇이 달라졌나

예전에는 예약 버튼을 누른 뒤에도 "혹시 두 번 가는 거 아닌가", "첨부 다 넣었나" 싶어 메일함을 다시 뒤졌다. 이제는 여러 메일함에 흩어진 예약을 피클이 먼저 대조하고, 차이점만 짚어 준다.

지금까지 다섯 편에 걸쳐 메일·녹취·노션·금고·예약 메일까지 실제 연결 사례를 정리했다. 경험이 쌓일수록 다음 연결이 자연스럽게 보인다.

![슬라이드 12 — 마무리: 다섯 편 완성](assets/posts/pickle-scheduled-mail-dedup/slide-12.jpg)
