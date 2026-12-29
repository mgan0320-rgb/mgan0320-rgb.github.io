---
title: "[피클 실무] 정적 홈페이지 뉴스레터 doPost 오류 진단과 재배포 검증 — no-cors의 거짓 성공을 뚫기까지"
date: 2026-12-24
order: 37
category: AI·자동화
sub_category: 피클 실무
tags: 피클, 뉴스레터, 구독, Google Apps Script, doPost, no-cors, getSheetByName, openById, 재배포, 홈페이지
summary: 2026년 12월 24일, 홈페이지 구독 폼은 "확인 메일을 보냈습니다"라고 떴지만 시트에는 행이 없고 메일도 오지 않았습니다. no-cors fetch는 응답을 읽지 못해 실패해도 성공 문구를 띄웁니다. 응답 본문에서 getSheetByName 오류를 찾아내고, 편집기에서 고친 코드가 웹앱 배포에 반영되지 않았다는 원인을 확인한 뒤 새 버전으로 재배포해 시트 기록·확인 메일까지 검증한 기록입니다.
cover: assets/posts/pickle-newsletter-dopost-redeploy-fix/cover.jpg
cover_alt: 정적 홈페이지 뉴스레터 doPost 오류 진단과 재배포 검증 — no-cors의 거짓 성공을 뚫기까지
slug: pickle-newsletter-dopost-redeploy-fix
---

이메일을 넣는다. 동의를 체크한다. 구독 버튼을 누른다. 화면은 밝게 답한다. 확인 메일을 보냈다고. 시트를 열면, 아무 일도 없었다. 그러면 성공은 어디에 적혀 있었던 것인가.

2026년 12월 24일, 홈페이지에 새 글 알림 뉴스레터 구독란을 붙이고 **직접 구독 신청을 해 봤다**. 화면에는 "확인 메일을 보냈습니다"가 떴다. 그런데 시트에는 행이 하나도 없었고, 메일함에도 아무것도 오지 않았다. 이 글은 그 **보이지 않던 오류를 찾아 고치기까지**의 기록이다.

> **근거 안내.** 이 글은 2026-12-24 뉴스레터 구독 테스트·재테스트 기록(`work/monetization-test-20261224/`, `work/newsletter-retest-20261224/result.md`)을 근거로 썼다. 웹앱 주소의 토큰, 시트 ID, 확인 토큰, 신청한 이메일 주소는 `○○`로 가리거나 빼고 적지 않았다. 시각은 한국시간(KST)이다.

![표지 — 정적 홈페이지 뉴스레터 doPost 오류 진단과 재배포 검증](assets/posts/pickle-newsletter-dopost-redeploy-fix/cover.jpg)

![슬라이드 1 — 정적 홈페이지 뉴스레터 doPost 오류 진단](assets/posts/pickle-newsletter-dopost-redeploy-fix/slide-01.jpg)

## 1. 증상 — 화면은 성공, 실제는 0건

그날 오후, 구독란에 이메일을 넣고 개인정보 동의를 체크한 뒤 「구독하기」를 눌렀다. 화면은 이렇게 답했다.

> "확인 메일을 보냈습니다. 메일의 [구독 확인] 버튼을 누르면 구독이 완료됩니다. (스팸함도 확인해 주세요)"

그런데 세 곳을 확인해 보니 아무 일도 일어나지 않았다.

| 확인한 곳 | 결과 |
| --- | --- |
| 시트 `구독자` 탭 | 머리줄 1행뿐 — 0명 |
| 받은편지함 | 확인 메일 0통 |
| 스팸함 | 0통 |

**화면의 성공 문구는 성공의 근거가 아니었다.**

![슬라이드 2 — 증상: 화면은 성공, 실제는 0건](assets/posts/pickle-newsletter-dopost-redeploy-fix/slide-02.jpg)

## 2. 왜 화면은 성공처럼 보이나

원인은 구독 스크립트가 서버로 요청을 보내는 방식에 있었다. 브라우저에서 Apps Script 웹앱으로 요청을 보낼 때는 **`fetch(api, { method: 'POST', mode: 'no-cors' })`** 를 쓴다. 교차 출처라서 응답을 읽을 수 없기 때문이다.

- `no-cors`에서 브라우저는 **응답 본문을 읽지 못한다**
- 그런데도 `fetch`는 **성공·실패와 무관하게 `then()`으로** 넘어간다
- `catch()`는 **네트워크 자체가 끊겼을 때만** 불린다

그래서 서버가 오류를 내도 화면에는 `then()` 안의 문구가 뜬다. "확인 메일을 보냈습니다"는 **보냈다는 뜻이 아니라, 요청을 보내 봤다는 뜻**이었다.

![슬라이드 3 — 왜 화면은 성공처럼 보이나](assets/posts/pickle-newsletter-dopost-redeploy-fix/slide-03.jpg)

## 3. 진짜 오류 잡기 — 응답 본문

화면 문구로는 알 수 없으니, 서버의 **응답 본문을 직접** 읽었다. 구독 처리에는 같은 주소로 10분에 한 번만 접수하는 캐시(`sub:이메일`, 600초)가 있어서, 첫 신청이 캐시에 걸린 뒤 **16:03:53에 다시 보낸 POST**에서 응답 본문을 받았다.

응답은 이랬다.

| 항목 | 값 |
| --- | --- |
| HTTP 상태 | 200 |
| 페이지 제목 | Error |
| 오류 | `TypeError: Cannot read properties of null (reading 'getSheetByName') (line 219)` |

오류는 홈페이지가 아니라 **Apps Script 서버 쪽**에서 나고 있었다. `HTTP 200`이라는 숫자에 속으면 안 된다. Apps Script는 오류 페이지도 200으로 돌려준다.

![슬라이드 4 — 진짜 오류 잡기: 응답 본문](assets/posts/pickle-newsletter-dopost-redeploy-fix/slide-04.jpg)

## 4. 원인 — 구버전이 응답하고 있었다

코드를 보면 이유가 분명했다.

- **12-21** 편집기에서 시트를 직접 여는 방식(`SHEET_ID` 상수 + `SpreadsheetApp.openById(SHEET_ID)`)으로 고쳤다
- 그 상태에서 편집기에서 돌린 `setup`·`testSendToMe`는 **성공**했다
- 그러나 **웹앱 배포(`/exec`)는 12-18 버전 그대로**였다 — 신청자 POST는 구버전 코드(컨테이너 시트를 여는 `getActiveSpreadsheet()`)를 타고 있었다

**편집기 저장과 웹앱 배포는 다른 단계다.** 편집기에서 고친 코드는 편집기에서 실행하면 새 코드로, 방문자의 요청은 **배포된 버전**으로 실행된다.

![슬라이드 5 — 원인: 구버전이 응답하고 있었다](assets/posts/pickle-newsletter-dopost-redeploy-fix/slide-05.jpg)

## 5. 왜 getActiveSpreadsheet가 null인가

`SpreadsheetApp.getActiveSpreadsheet()`는 **시트에 붙어 있는(컨테이너 결합) 스크립트**에서만 시트를 돌려준다. 시트 바깥에서 만든 독립 스크립트에는 붙어 있는 시트가 없으므로 **`null`**이 된다. 그 위에서 `getSheetByName`을 부르면, 그제야 오류가 나는 것이다.

- 독립 스크립트 → `getActiveSpreadsheet()` → `null`
- `openById(SHEET_ID)` → 시트 ID로 **직접 연다**
- 구독자 명단 시트 ID는 편집기 코드에는 들어 있었지만, **배포 버전에는 없었다**

그래서 코드만 고쳐서는 부족했고, **배포 버전을 새로 만들어야** 했다.

![슬라이드 6 — 왜 getActiveSpreadsheet가 null인가](assets/posts/pickle-newsletter-dopost-redeploy-fix/slide-06.jpg)

## 6. 해결 — 새 버전 배포 (3클릭)

고치는 방법은 편집기가 아니라 **배포 관리**에서 이뤄졌다.

1. Apps Script 프로젝트를 연다
2. **배포 → 배포 관리 → 연필(수정) 아이콘**
3. **버전: 새 버전** 선택 → **배포**

이때 **기존 `/exec` 주소는 그대로 유지**된다. 홈페이지에 박아 둔 주소를 바꿀 필요가 없다. 코드는 이미 새 코드였으니, 버전만 올려 주면 끝이다.

![슬라이드 7 — 해결: 새 버전 배포 (3클릭)](assets/posts/pickle-newsletter-dopost-redeploy-fix/slide-07.jpg)

## 7. 재테스트 — POST가 302로 바뀌었다

새 버전 배포 뒤, **16:46:00**에 구독 요청을 다시 보냈다. 이번에는 응답 모양이 완전히 달랐다.

| 항목 | 이전 | 이후 |
| --- | --- | --- |
| 요청 | `action=subscribe`, `email`, `website`, `page` (form-urlencoded) | 같음 |
| 응답 | HTTP 200 · Error 페이지 | **HTTP 302** → `script.googleusercontent.com/macros/echo…` |

정상 실행되면 Apps Script가 ContentService 출력을 돌려주기 위해 리다이렉트를 보낸다. **302는 정상 실행의 신호**였고, `getSheetByName` 오류는 다시 나오지 않았다. 웹앱의 GET 상태 확인(**16:47:11**)도 HTTP 200, "미지안 건축사사무소 새 글 알림 웹앱이 동작 중입니다."였다.

![슬라이드 8 — 재테스트: POST가 302로 바뀌었다](assets/posts/pickle-newsletter-dopost-redeploy-fix/slide-08.jpg)

## 8. 시트에 행 하나가 생겼다

가장 중요한 확인은 시트였다. `구독자` 탭을 다시 읽으니 **머리줄 아래에 행 하나**가 새로 생겼다.

| 열 | 값 |
| --- | --- |
| 이메일 | ○○ (테스트로 신청한 주소) |
| 상태 | **확인 대기** |
| 신청일 | 2026. 12. 24 오후 4:46:03 |
| 확인일 | (비어 있음) |
| 토큰 | ○○ |
| 신청 페이지 | `/` |

열 구성은 `이메일 · 상태 · 신청일 · 확인일 · 토큰 · 신청 페이지` 여섯 개다. 토큰은 확인 링크에 쓰이는 값이라 이 글에는 싣지 않았다.

![슬라이드 9 — 시트에 행 하나가 생겼다](assets/posts/pickle-newsletter-dopost-redeploy-fix/slide-09.jpg)

## 9. 확인 메일 도착 — 16:46:02

시트 기록과 **같은 초**에 확인 메일이 도착했다.

| 항목 | 값 |
| --- | --- |
| 제목 | [미지안 건축사사무소] 새 글 알림 구독 확인 |
| 발신 | "미지안 건축사사무소" |
| 시각 | 2026-12-24 16:46:02 KST |
| 위치 | 받은편지함 (스팸 아님) |
| 본문 | "새 글 알림 구독을 확인해 주세요" + [구독 확인] 버튼 |
| 링크 | 같은 웹앱 주소 `?action=confirm&token=○○` |

메일에는 수신 거부 링크가 없다. 수신 거부는 매일 요약 메일 하단에만 붙는 설계다. 확인 메일에는 **구독 확인 버튼 하나**만 둔다.

![슬라이드 10 — 확인 메일 도착: 16:46:02](assets/posts/pickle-newsletter-dopost-redeploy-fix/slide-10.jpg)

## 10. 확인 링크를 누르면 — 구독중

메일의 [구독 확인] 버튼을 누르자 시트의 상태가 바뀌었다.

| 상태 | 확인일 |
| --- | --- |
| 확인 대기 → **구독중** | 2026. 12. 24 |

이 구조는 **이중 확인**이다. 신청만으로는 구독이 되지 않고, 메일의 확인 링크를 눌러야 `구독중`이 된다. 남의 이메일 주소로 함부로 구독시킬 수 없게 하는 장치다. 같은 주소로 다시 신청하면 **10분 캐시**에 걸려 한 번만 처리된다.

![슬라이드 11 — 확인 링크를 누르면: 구독중](assets/posts/pickle-newsletter-dopost-redeploy-fix/slide-11.jpg)

## 11. 숫자로 보면

| 항목 | 값 |
| --- | ---: |
| 오류 응답을 잡은 시각 | 16:03:53 |
| 재테스트 POST | 16:46:00 (HTTP 302) |
| 시트 기록 | 16:46:03 (확인 대기) |
| 확인 메일 | 16:46:02 |
| 구독중 전환 | 2026-12-24 |
| 같은 주소 재신청 캐시 | 10분 (600초) |

![슬라이드 12 — 남은 것: 자동 발송과 저장소 동기화](assets/posts/pickle-newsletter-dopost-redeploy-fix/slide-12.jpg)

## 12. 남은 것 — 자동 발송과 저장소 동기화

- **매일 09:00 자동 발송 트리거** — `checkNewPosts`가 등록됐는지는 아직 확인하지 못했다. 첫 자동 메일이 오는지 지켜본다.
- **저장소 동기화** — 저장소의 `tools/newsletter/Code.gs`가 12-18 구버전(`getActiveSpreadsheet`)이었다. 12-24에 `SHEET_ID`·`openById` 전환만 반영하고, "웹앱 재배포 검증 완료 · 실제 배포본 전체와 추후 대조 권장"이라는 주석을 남겼다. 실제 배포본 전체와는 추후 한 번 더 대조할 예정이다.
- **no-cors 문구는 성공의 근거로 쓰지 않는다** — 이번에 얻은 가장 큰 교훈이다. 화면 문구 대신 **시트 행·메일 도착·리다이렉트**로 확인한다.

정적 홈페이지에서 폼 하나가 동작하는지는 **화면이 아니라 뒤쪽 기록**으로 확인해야 한다. 그 차이를 확인하는 데 걸린 시간은 한 시간 남짓이었다. 고친 것은 코드 한 줄과 **배포 버전 하나**였다.
