---
title: ⑦ 서류를 뽑는 일 — 보안문자만 넘기면 보고서와 노션까지
date: 2026-12-11
order: 7
category: AI·자동화
sub_category: 피클 실무
tags: 피클, Pickle, AI 비서, 정부24, 건축물대장, 전유부, 위반건축물, 업무 자동화
summary: 정부24에서 집합건축물대장 표제부와 전유부 3건을 발급받고, 면적 합산과 14쪽 사전검토 보고서·PPTX·구글 드라이브·노션 정리까지 한 흐름으로 끝낸 이야기입니다.
cover: assets/posts/pickle-gov24-document-issuance/cover.jpg
cover_alt: 서류를 뽑는 일 — 피클 활용 사례 7편 표지
slug: pickle-gov24-document-issuance
---

창이 하나 뜬다. 주소를 고르고, 호수를 고르고, 보안문자를 넣는다. 저장을 누른다. 그리고 다시 처음으로 돌아간다. 서류 한 장을 뽑는 일은 그렇게 같은 동작을 몇 번이고 되풀이하는 자리에 서 있다. 그 되풀이를 사람이 다 하지 않아도 된다면, 남는 것은 무엇인가.

[6편](/posts/pickle-bid-deadline-tracking/)에서는 공고가 캘린더와 아침 브리핑으로 이어지는 흐름을 적었다. 이번에는 사무실에서 하루에도 몇 번씩 여는 사이트, **정부24 서류 발급** 이야기다.

![표지 — ⑦ 서류를 뽑는 일](assets/posts/pickle-gov24-document-issuance/cover.jpg)

![슬라이드 1 — 표지: 정부24 창에서 서류와 면적 계산으로](assets/posts/pickle-gov24-document-issuance/slide-01.jpg)

## 단절

건축물대장 하나를 떼는 일은 간단해 보이지만, 집합건물로 들어가면 손이 여러 번 간다. 표제부를 먼저 보고, 위반 면적이 걸린 호실마다 전유부를 따로 발급받아야 한다. 주소 고르고, 동·호수 고르고, 보안문자 입력하고, PDF 저장하고, 다시 처음부터 다음 호수를 누른다.

![슬라이드 2 — 단절: 한 장인데 호실마다 갈라진다](assets/posts/pickle-gov24-document-issuance/slide-02.jpg)

![슬라이드 3 — 다섯 단계를 도는 순환](assets/posts/pickle-gov24-document-issuance/slide-03.jpg)

서류를 다 뽑고 나서도 일이 남는다. 전용면적과 공용면적, 위반 증축 면적을 더해 기준 면적(85㎡ 등)을 넘는지 계산해야 하고, 현장 사진과 묶어 검토 보고서를 만들고, 드라이브 폴더에 넣고 노션 일정표에도 연결해야 한다.

![슬라이드 4 — 뽑고 나서도 남는 일](assets/posts/pickle-gov24-document-issuance/slide-04.jpg)

## 연결

"402·403·501호 전유부도 발급받자." 이 한마디로 시작했다.

![슬라이드 5 — 연결: 한마디에서 시작](assets/posts/pickle-gov24-document-issuance/slide-05.jpg)

피클이 정부24 화면을 열어 주소와 호실 정보를 모두 채워 놓고, **사람만 풀 수 있는 자동입력방지문자(보안문자) 창만 제 휴대폰 화면으로 넘겨준다.** 저는 화면에 뜬 숫자 몇 글자만 입력하고 완료를 누른다. 그러면 피클이 PDF를 내려받아 다음 호실로 넘어간다.

![슬라이드 6 — 화면은 자동, 보안문자만 사람](assets/posts/pickle-gov24-document-issuance/slide-06.jpg)

이렇게 3개 호실 전유부 PDF가 모이자, 그 자리에서 전유면적·공용면적·위반 면적을 대조해 **어느 호실이 전용 85㎡ 기준을 얼마나 초과하는지** 바로 계산해 냈다. 이어진 한마디("사전검토 보고서 PDF로 만들어 줘", "노션에도 넣어 줘")로 **14쪽 사전검토 보고서 PDF와 PPTX**, **구글 드라이브 전용 폴더**, **노션 업무일지·일정관리 DB 연결**까지 한 번에 끝났다.

![슬라이드 7 — 면적 대조: 85㎡ 기준을 넘는 호실](assets/posts/pickle-gov24-document-issuance/slide-07.jpg)

![슬라이드 8 — 한마디 더: 네 갈래 결과물](assets/posts/pickle-gov24-document-issuance/slide-08.jpg)

## 실제로 부딪힌 벽 — 보안문자와 세움터

다만 이 과정에서 분명한 한계도 겪었다. 정부24에서는 호실 하나를 뽑을 때마다 **자동입력방지문자(식별번호)가 매번 뜨고**, 그걸 휴대폰 화면으로 넘겨받아 직접 입력하는 일이 생각보다 번거롭고 어려웠다.

![슬라이드 9 — 부딪힌 벽: 매번 새로 뜨는 보안문자](assets/posts/pickle-gov24-document-issuance/slide-09.jpg)

반면 건축 실무자들이 쓰는 **세움터**에서는 이런 번거로움 없이 클릭만으로 건축물대장을 발급받을 수 있다. 이번에는 정부24 경로로 진행하느라 보안문자 벽을 세 번이나 넘어야 했지만, 다음부터는 **세움터로 넘어가 발급받는 방식으로 보완해야 한다**는 숙제도 함께 남겼다.

![슬라이드 10 — 다음 길: 세움터에서는 클릭만으로](assets/posts/pickle-gov24-document-issuance/slide-10.jpg)

## 숫자로 보면

| 항목 | 수치 |
| --- | --- |
| 발급한 건축물대장 | 4건 (표제부 1 · 전유부 3) |
| 사람이 직접 한 일 | 보안문자 입력 3회 |
| 자동 생성된 결과물 | 14쪽 PDF + PPTX + 드라이브 폴더 + 노션 3곳 연결 |

![슬라이드 11 — 숫자로 보면: 4건 · 3회 · 14쪽 · 3곳](assets/posts/pickle-gov24-document-issuance/slide-11.jpg)

## 무엇이 달라졌나

예전 같으면 서류 발급에만 20분, 면적 계산과 보고서·폴더 정리에 한두 시간이 걸렸을 일이다. 이제는 **자동화할 수 있는 입력은 비서가 끝까지 밀고, 꼭 사람이 해야 하는 인증만 잠깐 건네받는다.** 서류를 뽑는 일과 그 서류로 판단하고 정리하는 일이 하나의 흐름으로 붙었다.

![슬라이드 12 — 마무리: 일곱 편이 이어지는 지도](assets/posts/pickle-gov24-document-issuance/slide-12.jpg)

건축주 입장에서 궁금한 점은 [무료 진단 신청](https://naver.me/GVVmRnxT)이나 이메일(mabc0320@gmail.com)로 언제든 문의하면 된다.
