---
title: [피클 사례 ㉚] 잠금화면 학습 앱, 플레이스토어 등록 — 개인 vs 조직 개발자 계정
date: 2026-12-23
order: 30
category: AI·자동화
sub_category: 피클 실무
tags: 피클, Pickle, 플레이스토어, Google Play Console, 개발자 계정, 개인 계정, 조직 계정, D-U-N-S, 비공개 테스트, 앱 등록
summary: 잠금화면에 문내가 뜬다. 답을 누르면 결과가 나온다. 앞서 디버그 APK로 만든 퀴즈 앱의 기본 형태를 내 폰에서 돌려 봤다. 12월 21일에는 다른 사람도 플레이스토어에서 받아 쓸 수 있게 하려면 무엇부터 준비해야 할지 궁금했다.
cover: assets/posts/playstore-personal-vs-org-account/cover.jpg
cover_alt: 잠금화면 학습 앱, 플레이스토어 등록 — 개인 vs 조직 개발자 계정 표지
slug: playstore-personal-vs-org-account
---

잠금화면에 문내가 뜬다. 답을 누르면 결과가 나온다. 앞서 디버그 APK로 만든 퀴즈 앱의 기본 형태를 내 폰에서 돌려 봤다. 12월 21일에는 다른 사람도 플레이스토어에서 받아 쓸 수 있게 하려면 무엇부터 준비해야 할지 궁금했다.

[㉔편](/posts/pickle-daily-tools-srt-apk/)에서 잠금화면 위에 문제를 띄우는 퀴즈 앱을 만들어 폰에서 돌려 봤다. 그때는 **디버그 APK**였다. 그렇다면 다음 질문은 이것이다. **"이 앱을 플레이스토어에 올릴 수 있나?"** 이번 ㉚편은 12월 21일 그 질문에서 출발해, **개인 개발자 계정과 조직(법인) 개발자 계정**을 비교한 기록이다. 앱 빌드 과정은 되풀이하지 않고 **스토어 등록의 관문**만 다룬다.

> 이 글은 2026-12-21 대화 「잠금화면 학습 앱 사례」에서 화제를 가져와, **2026-12-23** Google Play Console 공식 도움말 문서를 직접 확인해 썼다. 정책은 바뀔 수 있으므로 등록 전 공식 문서를 다시 확인해야 한다. 출처 링크는 글 끝에 모아 두었다.

![표지 — 잠금화면 학습 앱, 플레이스토어 등록](assets/posts/playstore-personal-vs-org-account/cover.jpg)

![슬라이드 1 — 잠금화면 학습 앱, 플레이스토어 등록](assets/posts/playstore-personal-vs-org-account/slide-01.jpg)

## 단절 — 폰에서 돌았다고 스토어에 올라가진 않는다

내 폰에 설치해 확인하는 과정과 다른 사람에게 배포하는 과정에는 필요한 일이 다르다. 먼저 개인과 조직 개발자 계정 가운데 어느 쪽으로 등록할지 살폈다.

앱이 내 폰에서 돌아가는 것과, 플레이스토어에 올라가 누구나 받을 수 있는 것은 다른 문이다. 그 문 앞에 서면 가장 먼저 마주하는 것이 **Play Console 개발자 계정**이다. 그리고 계정을 만들 때 **개인(personal)** 과 **조직(organization)** 중 하나를 골라야 한다.

이 선택이 뒤의 모든 관문을 바꾼다. 등록비는 같지만, 준비해야 할 서류와 기다려야 할 기간이 달라진다.

![슬라이드 2 — 단절: 폰에서 돌았다고 스토어에 올라가진 않는다](assets/posts/playstore-personal-vs-org-account/slide-02.jpg)

## 연결 — 두 계정 유형, 그리고 공식 문서에서 확인한 것

당시 공식 도움말에서 확인한 것은 등록비와 테스트 또는 조직 확인 절차였다. 계정의 이름만 다를 것으로 생각하고 준비했다면 실제 등록 일정에서 막힐 수 있었다.

Google의 도움말은 두 계정 유형을 이렇게 설명한다.

- **개인 계정** — 학생, 취미, 아마추어 개발자처럼 개인 용도
- **조직 계정** — 사업·상업·전문·정부 활동을 하는 조직·기업

두 유형 모두 **핵심 기능은 같고, 수익화도 가능**한다.

![슬라이드 3 — 두 갈래: 개인 vs 조직](assets/posts/playstore-personal-vs-org-account/slide-03.jpg)

### 등록비 — US$25, 1회

등록비는 개인·조직 모두 **US$25, 1회**이다. 신용카드·체크카드로 낼 수 있고 **선불카드는 받지 않는다**. 등록비를 내고 나서 계정 유형을 고른다.

![슬라이드 4 — 등록비: US$25, 1회](assets/posts/playstore-personal-vs-org-account/slide-04.jpg)

### 개인 계정의 관문 — 12명 · 14일

2023년 11월 13일 이후에 만든 **개인 계정**에는 테스트 요건이 붙는다. 프로덕션에 올리기 전에 **비공개 테스트(closed test)**를 돌려야 하고, 조건은 이렇다.

- **최소 12명**의 테스터가 비공개 테스트에 참여
- **최소 14일** 동안 **연속으로** 참여 유지
- 조건을 채우면 대시보드에서 **프로덕션 액세스** 신청
- 신청서에는 비공개 테스트·앱·출시 준비도에 대한 문답

14일은 하루라도 끊기면 다시 세야 한다. 테스터가 중간에 나갔다 다시 들어오면, 그 앞의 기간은 이어지지 않는다.

![슬라이드 5 — 개인 계정의 관문: 12명 · 14일](assets/posts/playstore-personal-vs-org-account/slide-05.jpg)

### 개인 계정 — 기기 확인 · 전화번호

개인 계정에는 두 가지가 더 붙는다.

- **기기 확인** — Play Console 모바일 앱으로 실제 Android 기기에 접근할 수 있는지 확인
- **한국 개인 계정은 개발자 전화번호 필수** — 없으면 게시가 막힌다

![슬라이드 6 — 개인 계정: 기기 확인 · 전화번호](assets/posts/playstore-personal-vs-org-account/slide-06.jpg)

### 조직 계정의 관문 — D-U-N-S 번호

조직 계정은 **D-U-N-S 번호**가 필수다. Dun & Bradstreet에서 발급하며 **무료**이다. 대신 발급에 **최대 30일**이 걸릴 수 있고, **유효한 D-U-N-S 번호가 없으면 조직 계정을 만들 수 없다**. 2024년 2월부터 신규 조직 계정에는 **웹사이트 확인**도 추가됐다.

![슬라이드 7 — 조직 계정의 관문: D-U-N-S 번호](assets/posts/playstore-personal-vs-org-account/slide-07.jpg)

### 조직 계정 — 신원 확인 서류

조직 계정의 신원 확인에는 세 가지가 필요하다.

- **D-U-N-S 번호**
- **정부 발급 신분증**
- **조직 문서**(사업자등록증 등)

조직 계정 정보로는 조직명·주소·전화번호·웹사이트, 담당자 연락처, 개발자 이메일·전화번호 등이 필요하다.

![슬라이드 8 — 조직 계정: 신원 확인 서류](assets/posts/playstore-personal-vs-org-account/slide-08.jpg)

### 조직 계정 — 공개되는 정보

조직 계정은 Google Play에 **법적 이름·D-U-N-S 번호·법적 주소·개발자 이메일·전화번호**가 표시된다. 개인 계정은 법적 이름·국가·개발자 이메일이 표시되고, 수익화하는 경우 전체 주소가 표시된다.

![슬라이드 9 — 조직 계정: 웹사이트 확인 · 공개 정보](assets/posts/playstore-personal-vs-org-account/slide-09.jpg)

### 한 장으로 비교

| 항목 | 개인 계정 | 조직 계정 |
| --- | --- | --- |
| 대상 | 학생·취미·개인 개발자 | 사업·상업·전문·정부 활동 |
| 등록비 | US$25 1회 | US$25 1회 |
| D-U-N-S | 필요 없음 | **필수**(무료, 최대 30일) |
| 신원 확인 | 정부 발급 신분증 | D-U-N-S + 정부 신분증 + 조직 문서 |
| 웹사이트 확인 | 선택 | 신규 조직 계정은 필요 |
| 비공개 테스트 12명·14일 | 2023-11-13 이후 개인 계정만 해당 | 해당 없음 |
| 기기 확인 | 필요 | 해당 없음 |
| 공개 표시 | 법적 이름·국가·개발자 이메일 | + D-U-N-S·주소·전화번호 |

![슬라이드 10 — 비교: 개인 vs 조직](assets/posts/playstore-personal-vs-org-account/slide-10.jpg)

## 실제로 있었던 일 — 어느 쪽이 시간을 줄일 수 있는가

사무소 명의로 앱을 공개하려면 필요한 조직 정보를 미리 준비해야 한다. 개인으로 등록하는 쪽에도 별도로 준비해 둘 테스트 일정이 있었다.

12월 21일 대화의 결론은 **사무소 명의의 조직 계정이 효율적**이라는 것이었다. 공식 문서로 다시 대조해 보아도 이유는 분명하다.

- **테스트 요건은 개인 계정에만 적용된다.** 공식 문서는 2023년 11월 13일 이후에 만든 개인 계정에 12명·14일 비공개 테스트를 요구한다.
- **개인 계정은 서류가 가볍다.** 대신 12명을 모아 14일을 연속으로 유지해야 하고, 기기 확인·개인 전화번호 요건도 붙는다.
- **조직 계정은 D-U-N-S가 먼저다.** 무료이지만 최대 30일이 걸린다. 서류(조직 문서)도 준비해야 하고, 웹사이트 확인도 거쳐야 한다.
- **등록비는 같다.** 어느 쪽이든 US$25 1회다.

사무소의 사업으로 앱을 내는 경우라면, **D-U-N-S 발급 기간을 먼저 확보**해 두고 조직 계정으로 가는 쪽이 순서상 맞다. 개인 계정으로 시작한다면 **테스터 12명을 미리 모아 14일을 세는 일정**이 먼저다.

## 숫자로 보면

- **US$25** — 1회 등록비 (개인·조직 같음)
- **12명** — 개인 신규 계정의 비공개 테스트 최소 인원
- **14일** — 연속 참여 유지 기간
- **2023-11-13** — 이 날짜 이후 개인 계정에 테스트 요건
- **30일** — D-U-N-S 발급 최대 소요
- **3종** — 조직 계정 확인 서류 (D-U-N-S·신분증·조직 문서)
- **2종** — 계정 유형

![슬라이드 11 — 숫자로 보면](assets/posts/playstore-personal-vs-org-account/slide-11.jpg)

## 무엇이 달라졌나 — 스토어의 첫 관문은 계정 유형이다

기본 앱의 형태를 만드는 데는 11분이 걸렸다는 기록이 있다. 실제 배포 준비는 별도로 일정에 올려야 한다. 등록이 완료된 기록은 아니므로 신청 전에 현재 조건을 다시 확인하겠다.

앱 아이콘과 설명 문구를 다듬기 전에, 먼저 정해야 하는 것이 **계정 유형**이다. 같은 US$25여도, 개인은 12명·14일의 테스트 관문을 지나야 하고, 조직은 D-U-N-S와 서류를 먼저 준비해야 한다.

㉔편에서 앱의 뼈대가 만들어지는 데는 11분이 걸렸다. 그런데 스토어 문을 여는 준비는 **D-U-N-S 발급에만 최대 30일**이 걸릴 수 있다. 앱을 만드는 시간과 스토어에 올리는 시간은 이렇게 다르다.

![슬라이드 12 — 정리: 계정 유형부터 정한다](assets/posts/playstore-personal-vs-org-account/slide-12.jpg)

### 출처 (2026-12-23 확인)

- [Get started with Play Console — Play Console Help](https://support.google.com/googleplay/android-developer/answer/6112435)
- [Choose a developer account type — Play Console Help](https://support.google.com/googleplay/android-developer/answer/13634885)
- [App testing requirements for new personal developer accounts — Play Console Help](https://support.google.com/googleplay/android-developer/answer/14151465)
- [Required information to create a Play Console developer account — Play Console Help](https://support.google.com/googleplay/android-developer/answer/13628312)
- [Verify your developer identity information — Play Console Help](https://support.google.com/googleplay/android-developer/answer/10841920)
- [Device verification requirements for new developer accounts — Play Console Help](https://support.google.com/googleplay/android-developer/answer/14316361)
