---
title: [AI 실무 ⑩] 다섯 파일을 받아 압축을 풀고, 두 개를 더 설치한다 — 정기점검 자동화 프로그램 설치 안내
date: 2026-12-13
category: 건축물 정기점검
sub_category: 점검 AI
tags: 건축물 정기점검, 자동화, 설치 안내, SeleniumBasic, 크롬, 엑셀 매크로, PyInstaller, 트러블슈팅
summary: 받을 파일은 다섯 개입니다. 프로그램 압축 파일, 엑셀 두 개, 보고서 양식, 추가 설치 프로그램. 순서는 압축을 폴더에 풀고, SeleniumBasic(필수)과 크롬(선택)을 설치하는 것까지입니다. 압축을 풀면 파일 280개 132MB가 생기고, 그중 실행 파일은 옆의 폴더를 함께 읽습니다. 설치에서 막히는 곳은 대개 셋입니다.
cover: assets/posts/ai-practice-10-inspection-automation-install/cover.jpg
cover_alt: 다섯 파일을 받아 압축을 풀고, 두 개를 더 설치한다 표지
slug: ai-practice-10-inspection-automation-install
order: 10
---

안녕하세요, 미지안 건축사사무소입니다.

![표지 — 다섯 파일을 받아 압축을 풀고, 두 개를 더 설치한다](assets/posts/ai-practice-10-inspection-automation-install/cover.jpg)

![슬라이드 1 — 표지 — 다섯 파일을 받아 압축을 풀고, 두 개를 더 설치한다](assets/posts/ai-practice-10-inspection-automation-install/slide-01.jpg)

⑨편에서 프로그램이 무엇을 하는지 적었습니다. 이번 편은 그 프로그램을 **내 컴퓨터에 놓는 일**입니다. 설치라고 하면 겁이 나지만, 실제로 하는 일은 세 가지뿐입니다. **다섯 개를 받고, 압축을 풀고, 두 개를 더 설치합니다.**

받는 곳은 세 군데입니다. 프로그램 본체(①)는 아래 Drive 링크에서, 추가 설치 프로그램(⑤)은 [설치 안내 페이지(Notion)](https://app.notion.com/p/1cebc680d736807687bec64d8ea2369e)에서 받으시고, 엑셀 두 개(②③)와 보고서 양식(④)은 이 글에서 바로 내려받으실 수 있습니다. 이 글은 **무엇을 어떤 순서로 하는지**만 적었습니다.

## 1. 다운로드 다섯 개

![슬라이드 2 — 다운로드 다섯 개](assets/posts/ai-practice-10-inspection-automation-install/slide-02.jpg)

| 순서 | 파일 | 무엇 |
|---|---|---|
| ① | [자동화 프로그램(BLCM)](https://drive.google.com/file/d/1k8NGJC4XVF-zdBTQYzSqnNgW--azAeJx/view?usp=sharing) | 압축 파일(`260722-BLCM.zip`, 55MB). 프로그램 본체 |
| ② | 생애이력 자동화 엑셀 | 매크로가 든 엑셀. 버튼을 누르면 프로그램이 실행된다 |
| ③ | 사진분류 자동화 엑셀 | 매크로가 든 엑셀. 사진을 47개 폴더로 나눈다 |
| ④ | 보고서 양식 | 항목 47개 × 3줄짜리 표 |
| ⑤ | 추가 설치 프로그램 | 압축 파일. 실행 파일 두 개가 들어 있다 |

다섯 개를 **한 폴더에** 받아 두십시오. 나중에 ②의 엑셀이 ①의 실행 파일을 부르기 때문에, 어디에 무엇이 있는지 헷갈리지 않게 처음부터 자리를 정해 두는 편이 좋습니다.

②③④는 아래에서 바로 받으실 수 있습니다. ①은 55MB짜리 압축 파일이라 이 글에 붙이지 않고, Drive 링크로 걸었습니다.

**[생애이력 자동화 엑셀 내려받기 (XLSM, 32KB)](assets/files/inspection-lifecycle-macro.xlsm)** — 「자동입력 / 실행」 버튼이 든 엑셀입니다. 아이디·비밀번호 칸(C14·C15)에는 배포용 공용 계정이 미리 들어 있습니다. 그대로 두고 쓰시면 되고, 이 계정은 구글 시트의 허용 목록을 조회하고 사용 기록을 남기는 데 쓰입니다.

**[사진분류 자동화 엑셀 내려받기 (XLSM, 33KB)](assets/files/inspection-photoclass-macro.xlsm)** — 「사진분류」 버튼이 든 엑셀입니다. 이 파일도 아이디·비밀번호 칸(D1·D2)에 같은 공용 계정이 들어 있습니다.

**[보고서 양식 내려받기 (XLSX, 26KB)](assets/files/inspection-report-template.xlsx)** — 항목 47개 × 3줄, 142행짜리 표입니다.

## 2. 압축을 풀면 생기는 것

![슬라이드 3 — 압축을 풀면 생기는 것](assets/posts/ai-practice-10-inspection-automation-install/slide-03.jpg)

①의 압축 파일은 **55MB**입니다. 풀면 **파일 280개, 132MB**가 됩니다. 파일이 많다고 놀라지 마십시오. 대부분은 프로그램이 쓰는 라이브러리입니다.

풀면 `260707-BLCM`이라는 폴더가 하나 생기고, 그 안에 이런 것들이 들어 있습니다.

| 이름 | 무엇 |
|---|---|
| `BLCM.exe` | 실행 파일. 여기서부터 시작한다 |
| `config.json` | 무엇을 어디에 넣을지 적은 설정 |
| `scenario.json` | 47개 항목을 어떤 순서로, 어떤 값으로 누를지 적은 대본 |
| `logs` 폴더 | 실행할 때마다 기록이 쌓인다 |
| `_internal` 폴더 | 프로그램이 쓰는 파이썬과 라이브러리 |

`scenario.json`은 이 프로그램에서 가장 중요한 파일입니다. 47개 항목 각각에 대해 "이 칸은 이 값으로"라고 적혀 있는 대본입니다. ⑫편에서 이 파일이 실제로 몇 개의 칸을 지시하는지 세어 보겠습니다.

## 3. 왜 폴더째 풀어야 하나

![슬라이드 4 — 왜 폴더째 풀어야 하나](assets/posts/ai-practice-10-inspection-automation-install/slide-04.jpg)

여기서 한 번 실수하는 분이 많습니다. 압축을 풀고 **`BLCM.exe`만 바탕화면으로 꺼내서** 실행하는 경우입니다. 이러면 실행되지 않습니다.

이 프로그램은 실행 파일 하나로 끝나는 프로그램이 아닙니다. 실행 파일이 옆의 `_internal` 폴더에서 필요한 것들을 읽어 옵니다. 그래서 **실행 파일과 `_internal` 폴더는 항상 함께 있어야** 합니다.

폴더를 통째로 다른 곳으로 옮기는 것은 괜찮습니다. 하지만 폴더 안을 나누거나, 실행 파일만 따로 떼어 놓으면 안 됩니다.

## 4. 추가 설치 ① — SeleniumBasic 2.0.9.0 (필수)

![슬라이드 5 — 추가 설치 ①: SeleniumBasic 2.0.9.0 (필수)](assets/posts/ai-practice-10-inspection-automation-install/slide-05.jpg)

⑤의 압축을 풀면 실행 파일 두 개가 나옵니다. 그중 **`SeleniumBasic-2.0.9.0.exe`는 반드시 설치**해야 합니다.

이것이 하는 일은 한 줄입니다. **엑셀 매크로가 크롬을 부를 수 있게** 해 줍니다. ②의 엑셀에 있는 「자동입력 / 실행」 버튼은 매크로이고, 그 매크로가 크롬을 열고 프로그램을 띄웁니다. SeleniumBasic이 없으면 매크로가 그 줄에서 멈춥니다.

설치할 때 특별히 고를 것은 없습니다. 안내대로 다음을 누르면 됩니다.

## 5. 추가 설치 ② — ChromeSetup (선택)

![슬라이드 6 — 추가 설치 ②: ChromeSetup (선택)](assets/posts/ai-practice-10-inspection-automation-install/slide-06.jpg)

둘째는 **`ChromeSetup.exe`** 입니다. 크롬 설치 파일입니다. 이미 크롬을 쓰고 있다면 **건너뛰어도 됩니다.**

이 파일이 들어 있는 이유는 7장의 함정과 이어집니다. 크롬이 아예 없거나, 아주 오래된 버전이 깔려 있으면 프로그램이 크롬을 열지 못합니다. 그때 이 파일로 새로 설치하면 해결됩니다.

## 6. 설치 끝을 확인하는 방법

![슬라이드 7 — 설치 끝을 확인하는 방법](assets/posts/ai-practice-10-inspection-automation-install/slide-07.jpg)

설치가 끝났는지 확인하는 방법은 간단합니다. **② 생애이력 엑셀을 열고, 노란 버튼 「자동입력 / 실행」을 눌러 보십시오.**

실행 파일·보고서 파일·사진 폴더를 고르는 창이 차례로 뜨면 설치가 끝난 것입니다. 이 창에 무엇을 고르는지는 ⑫편에서 이어서 설명합니다. 지금은 **창이 뜨는 것**까지만 확인하면 됩니다.

## 7. 매크로를 허용한다

![슬라이드 8 — 매크로를 허용한다](assets/posts/ai-practice-10-inspection-automation-install/slide-08.jpg)

엑셀은 인터넷에서 받은 매크로 파일을 기본으로 막습니다. 노란 경고 띠가 뜨고 버튼이 눌리지 않으면, 파일을 열 때 나오는 안내에서 **매크로를 허용**하십시오. 허용하지 않으면 아무 일도 일어나지 않습니다.

## 8. 함정 ① — 검은 창이 켜졌다 꺼진다

![슬라이드 9 — 함정 ①: 검은 창이 켜졌다 꺼진다](assets/posts/ai-practice-10-inspection-automation-install/slide-09.jpg)

설치를 다 했는데 실행하자마자 **검은 창이 잠깐 떴다가 사라진다면**, 원인은 대개 크롬입니다. 구버전 크롬이 깔려 있을 때 이렇게 됩니다. ⑤의 `ChromeSetup.exe`로 크롬을 새로 설치하면 해결됩니다.

이 증상이 헷갈리는 이유는 **오류 메시지가 남지 않기** 때문입니다. 창이 사라지면 무엇이 잘못됐는지 알 수 없습니다. 그래서 프로그램 폴더의 `logs` 폴더를 열어 보는 습관이 좋습니다. 실행할 때마다 그 안에 기록이 남습니다.

## 9. 함정 ② — 폴더 안을 나눴을 때

![슬라이드 10 — 함정 ②: 폴더 안을 나눴을 때](assets/posts/ai-practice-10-inspection-automation-install/slide-10.jpg)

3장에서 적은 것과 같은 이야기입니다. `_internal` 폴더를 다른 곳으로 옮기거나, 실행 파일만 다른 폴더로 복사하면 프로그램이 라이브러리를 찾지 못합니다. **압축을 풀 때도, 옮길 때도 폴더째** 하십시오.

## 10. 설치 점검표

![슬라이드 11 — 설치 점검표](assets/posts/ai-practice-10-inspection-automation-install/slide-11.jpg)

다섯 줄로 정리했습니다. 이 다섯 줄이 모두 체크되면 설치가 끝난 것입니다.

- [ ] 다섯 파일을 한 폴더에 받았다
- [ ] 프로그램 압축을 폴더에 그대로 풀었다 (`_internal` 폴더가 함께 있다)
- [ ] `SeleniumBasic-2.0.9.0.exe`를 설치했다
- [ ] 엑셀에서 매크로를 허용하고 노란 버튼을 눌러 봤다
- [ ] 실행 파일·보고서·사진 폴더를 고르는 창이 떴다

## 11. 정리 — 설치에서 막히는 곳은 셋

![슬라이드 12 — 정리: 설치에서 막히는 곳은 셋](assets/posts/ai-practice-10-inspection-automation-install/slide-12.jpg)

설치 안내를 만들면서, 막히는 지점이 세 곳으로 모인다는 것을 알았습니다.

1. **압축을 풀지 않고 실행 파일만 꺼냈다** — `_internal`이 없어서 실행되지 않습니다.
2. **SeleniumBasic을 건너뛰었다** — 매크로가 크롬을 부르지 못합니다.
3. **크롬이 구버전이다** — 검은 창이 켜졌다 꺼집니다.

이 셋만 넘기면 나머지는 어렵지 않습니다. 다음 편은 **엑셀 두 개**입니다. 사진분류 엑셀의 47행과 보고서 양식의 142행이 어떻게 짝을 이루는지, 그 표를 채우는 시간이 왜 곧 보고서의 품질인지 적었습니다.

## 내려받기

이 글에서 말한 다섯 개입니다. 어디에 두어도 되지만, 압축을 푼 프로그램 폴더 옆에 두면 찾기 쉽습니다.

- **[자동화 프로그램(BLCM) 압축 파일 — 260722-BLCM.zip (Drive, 55MB)](https://drive.google.com/file/d/1k8NGJC4XVF-zdBTQYzSqnNgW--azAeJx/view?usp=sharing)** — 풀면 `260707-BLCM` 폴더가 생깁니다.
- **[생애이력 자동화 엑셀 (XLSM, 32KB)](assets/files/inspection-lifecycle-macro.xlsm)** — 아이디·비밀번호 칸(C14·C15)에 공용 계정이 들어 있습니다.
- **[사진분류 자동화 엑셀 (XLSM, 33KB)](assets/files/inspection-photoclass-macro.xlsm)** — 아이디·비밀번호 칸(D1·D2)에 공용 계정이 들어 있습니다.
- **[보고서 양식 (XLSX, 26KB)](assets/files/inspection-report-template.xlsx)** — 항목 47개 × 3줄, 142행.
- **[추가 설치 프로그램 (SeleniumBasic·ChromeSetup) — 설치 안내 페이지](https://app.notion.com/p/1cebc680d736807687bec64d8ea2369e)** — Notion 페이지에서 받으십시오.

읽어 주셔서 감사합니다.

---

*이 글은 내려받은 압축 파일과 엑셀 두 개, 보고서 양식, 프로그램 폴더의 `config.json`·`scenario.json`·`NOTICE.txt`, 그리고 설치 안내 페이지의 순서를 직접 열어 확인하고 적었습니다. 파일 280개·132MB·55MB와 `SeleniumBasic-2.0.9.0`의 이름은 압축 파일에서, 매크로 이름과 버튼은 엑셀 파일 안에서 확인했습니다. 프로그램 압축 파일(①)은 Drive 주소를, 추가 설치 프로그램(⑤)은 Notion 설치 안내 페이지 주소를 걸었고, 엑셀 두 개와 보고서 양식은 이 사이트에서 내려받을 수 있게 붙였습니다. 엑셀의 아이디·비밀번호 칸은 원본에 들어 있던 공용 계정 그대로 두었습니다. 원문에 없는 수치·날짜는 만들지 않았습니다.*
