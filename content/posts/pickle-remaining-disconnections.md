---
title: ⑩ 아직 남은 단절 — 네이버 막힘과 보안문자, 연결이 안 되는 벽
date: 2026-12-11
order: 10
category: AI·자동화
sub_category: 피클 실무
tags: 피클, Pickle, AI 비서, 네이버, 지메일, 정부24, 보안문자, 업무 자동화, 한계
summary: 모든 것이 한 번에 이어지지는 않습니다. 원격 로그인 차단 때문에 네이버에서 지메일로 옮기려는 고민, 정부24 보안문자의 벽 등 실제로 부딪힌 '아직 남은 단절'을 솔직하게 정리했습니다.
cover: assets/posts/pickle-remaining-disconnections/cover.jpg
cover_alt: 아직 남은 단절 — 피클 활용 사례 10편 표지
slug: pickle-remaining-disconnections
---

열 개의 문을 두드렸다. 아홉 개는 열렸고, 하나는 걸쇠가 걸려 있다. 어디까지 열리고 어디서 막히는지, 그 선을 적어 두는 것도 일이다.

[1편](/posts/pickle-daily-connection/)부터 [9편](/posts/pickle-daangn-resale/)까지 피클을 연결하며 편해진 일들을 적었다. 하지만 실무는 좋은 이야기만 있지 않는다. 시리즈의 마지막 열 번째 편에서는 **아직도 연결이 잘 안 되고 막히는 부분들**, 즉 **'아직 남은 단절'**을 솔직하게 적어 보려 한다.

![표지 — ⑩ 아직 남은 단절](assets/posts/pickle-remaining-disconnections/cover.jpg)

![슬라이드 1 — 표지: 막힌 관문을 돌아가는 우회로](assets/posts/pickle-remaining-disconnections/slide-01.jpg)

## 단절 1 — 네이버 로그인과 대용량 첨부파일

가장 자주 부딪히는 벽은 **네이버**이다. 메일 목록을 읽어 오는 것까지는 되는데, 막상 브라우저로 들어가 대용량 첨부파일을 내려받거나 블로그에 글을 올리려고 하면 **영수증 보안 확인**이나 **추가 인증**이 가로막는다.

![슬라이드 2 — 네이버 벽: 자물쇠와 보안 확인이 막는 브라우저](assets/posts/pickle-remaining-disconnections/slide-02.jpg)

결국 "네이버는 자꾸 막혀서 안 되겠다"는 결론에 이르렀고, 아예 주요 업무 메일과 예약 발송의 중심을 **지메일(Gmail)로 옮기는 쪽**을 고민하고 있다. 연결이 안 되는 도구를 억지로 붙잡기보다, 잘 이어지는 통로로 판을 옮기는 것도 실무의 선택이다.

![슬라이드 3 — 지메일로: 막힌 상자에서 열린 편지함으로](assets/posts/pickle-remaining-disconnections/slide-03.jpg)

## 단절 2 — 정부24의 보안문자, 세움터라는 우회로

[7편](/posts/pickle-gov24-document-issuance/)에서 다룬 정부24 서류 발급도 마찬가지다. 비서가 주소와 호실을 다 채워 놓아도 마지막 **자동입력방지문자(식별번호)**는 사람이 휴대폰으로 받아 직접 쳐야 한다. 한 건이면 괜찮지만, 여러 호실을 뽑을 때는 꽤 번거롭고 어렵다.

![슬라이드 4 — 보안문자: 마지막 여섯 칸은 사람이 직접](assets/posts/pickle-remaining-disconnections/slide-04.jpg)

결국 **클릭만으로 발급되는 세움터** 같은 다른 경로를 찾아 우회해야 한다.

![슬라이드 5 — 세움터: 닫힌 문 대신 열린 창구](assets/posts/pickle-remaining-disconnections/slide-05.jpg)

## 단절 3 — 앱 전용 서비스와 이미지 속 텍스트

![슬라이드 6 — 앱 전용: 웹은 막혀 있고 앱만 열린다](assets/posts/pickle-remaining-disconnections/slide-06.jpg)

당근마켓처럼 **웹에서는 글쓰기가 아예 막혀 있는 앱 전용 서비스**, 그리고 텍스트가 추출되지 않는 이미지 PDF나 손글씨 도면도 여전히 사람이 중간에서 한 번 손을 대거나 확인해야 한다.

![슬라이드 7 — 이미지 도면: 글자가 아니라 물음표만 나온다](assets/posts/pickle-remaining-disconnections/slide-07.jpg)

## 숫자로 보면

| 막힌 지점 | 부딪힌 이유 | 선택한 우회법 |
| --- | --- | --- |
| 네이버 웹 로그인·첨부 | 영수증·추가 보안 차단 | 지메일(Gmail) 중심으로 이동 |
| 정부24 전유부 발급 | 호실마다 보안문자 입력 | 세움터 등 다른 발급 경로 활용 |
| 앱 전용 플랫폼 | 웹 글쓰기·인증 미지원 | 초안만 받아 앱에 붙여넣기 |

![슬라이드 8 — 숫자로 보면: 3곳 · 3가지 · 1개월](assets/posts/pickle-remaining-disconnections/slide-08.jpg)

## 무엇이 달라졌나

모든 것을 AI가 100% 대신해 주는 시대는 아직 아니다. 하지만 한 달 동안 직접 부딪혀 보니 분명해진 것이 있다. **어디까지가 연결되고 어디서부터 막히는지 선이 보이기 시작했다**는 점이다. 막히는 곳은 억지로 뚫으려 애쓰기보다 잘 연결되는 서비스로 옮겨 타고, 사람은 꼭 필요한 판단과 마무리에만 힘을 쓰는 쪽으로 일하는 방식이 바뀌고 있다.

![슬라이드 9 — 보이는 선: 이어지는 길과 끊긴 길](assets/posts/pickle-remaining-disconnections/slide-09.jpg)
![슬라이드 10 — 옮겨 타기: 끊긴 다리 옆 돌다리로](assets/posts/pickle-remaining-disconnections/slide-10.jpg)
![슬라이드 11 — 사람의 몫: 판단과 마무리는 사람이](assets/posts/pickle-remaining-disconnections/slide-11.jpg)
![슬라이드 12 — 열 편: ①~⑩ 시리즈 완결 지도](assets/posts/pickle-remaining-disconnections/slide-12.jpg)

건축주 입장에서 궁금한 점은 [무료 진단 신청](https://naver.me/GVVmRnxT)이나 이메일(mabc0320@gmail.com)로 언제든 문의하면 된다.
