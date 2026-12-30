---
title: "[피클 실무] EPUB 2.0 4권(총 793쪽·도해 120장) 오류 0건 자동 변환기 — 서문 통일부터 book.epub 전수 검증까지"
date: 2026-12-24
order: 41
category: AI·자동화
sub_category: 피클 실무
tags: EPUB, EPUB 2.0, 부크크, 전자책, 자동 변환기, Python, 도해, 서문 통일, 미리보기 PDF, XHTML, OPF, NCX, 검증
summary: 전자책 네 권의 서문이 서로 다르고 그림도 보완해야 했다. 120장 도해를 넣어 EPUB 네 파일로 만들면서 PDF와 쪽수가 어떻게 달라졌는지 기록했다.
cover: assets/posts/pickle-epub2-4vols-793pages-auto-build/cover.jpg
cover_alt: EPUB 2.0 4권 793쪽, 오류 0건 자동 변환기
slug: pickle-epub2-4vols-793pages-auto-build
---

전자책 네 권의 서문이 서로 다르고 그림도 보완해야 했다. 120장 도해를 넣어 EPUB 네 파일로 만들면서 PDF와 쪽수가 어떻게 달라졌는지 기록했다.

2026년 12월 24일, 두 권 더 만들고 나니 1~3권의 서문이 따로 놀았다. 내가 그림판 참고 PDF를 보내며 말했다. **"4번 기준으로 서문도 통일하고, 그림을 보완해서 진행하자."** 그날 오후 4권의 원고를 **EPUB 2.0 네 파일**로 바꾸고, 파이썬 검증기로 전수 점검해 **오류 0·경고 0**을 확인했다. 이 글은 그 **자동 변환기**의 기록이다.

> **근거 안내.** 이 글은 2026-12-24 전자책 4권 2차 보완(그림·서문·EPUB 2.0)과 제4권 제목·표지 변경 재빌드 작업의 로컬 산출물(`work/bookk-series-20261224/`)과 검증 보고서를 근거로 썼다. 쪽수·용량은 실제 파일에서 확인한 값이다. 계정·이메일·관리용 URL은 싣지 않았다. 2차 보완 시점의 미리보기 PDF 합계는 201+221+168+203=**793쪽**이고, 제4권을 제목·표지 변경으로 다시 빌드한 뒤 **204쪽**이 되어 현재 합계는 **794쪽**이다.

![표지 — EPUB 2.0 4권 793쪽, 오류 0건 자동 변환기](assets/posts/pickle-epub2-4vols-793pages-auto-build/cover.jpg)

![슬라이드 1 — EPUB 2.0 4권 793쪽, 오류 0건 자동 변환기](assets/posts/pickle-epub2-4vols-793pages-auto-build/slide-01.jpg)

## 1. 왜 EPUB 2.0인가

부크크 전자책 심사에 올리는 파일은 **리플로우 EPUB**이다. PDF가 아니다. 그런데 EPUB에는 버전이 있고, 버전마다 요구하는 구조가 다르다. 부크크 제출용으로 정한 형식은 **EPUB 2.0**이다.

- 패키지 문서(OPF) `version="2.0"`
- 목차 `toc.ncx` (NCX)
- 본문 문서 XHTML 1.1
- `mimetype` 파일이 ZIP의 **첫 엔트리, 무압축**
- 이미지와 CSS 포함

이 조건을 손으로 맞추는 대신, 마크다운 원고를 그대로 읽어 EPUB으로 뽑는 **빌더**를 만들었다.

![슬라이드 2 — 목표: 부크크 제출용 EPUB 2.0](assets/posts/pickle-epub2-4vols-793pages-auto-build/slide-02.jpg)

## 2. 4권의 규모

2차 보완 뒤의 네 권이다.

| 권 | 제목 | 미리보기 PDF | 도해 |
| --- | --- | ---: | ---: |
| 제1권 | 건축물 정기점검 × AI 실무 | 201쪽 | 30장 |
| 제2권 | 건축물 해체공사 × AI 실무 | 221쪽 | 26장 |
| 제3권 | 건축사를 위한 클로드 업무 자동화 | 168쪽 | 17장 |
| 제4권 | 건축사를 위한 피클 업무 자동화 실무 | 203쪽 → 204쪽 | 47장 |
| **합계** | | **793쪽(2차) / 794쪽(현재)** | **120장** |

제4권은 그 뒤 제목을 두 줄로 바꾸고 새 3D 표지를 입혀 다시 빌드했다. 그때 쪽수가 203쪽에서 **204쪽**으로 한 쪽 늘었다. 그래서 이 글의 제목·요약에는 2차 시점의 **793쪽**을 쓰고, 현재 값은 794쪽이라고 함께 적는다.

![슬라이드 3 — 4권의 규모](assets/posts/pickle-epub2-4vols-793pages-auto-build/slide-03.jpg)

## 3. 서문 「네 권」 통일

1~3권은 각 권을 만들 때마다 서문을 따로 썼다. 제4권이 나오면서 서문이 세 가지 문안이 됐다. 그래서 **제4권의 「네 권」 문안을 기준**으로 잡고, 1~3권의 시리즈 서문을 같은 문안으로 바꿨다.

- 서문 제목: **「시리즈 서문 — 건축사의 AI 실무 시리즈를 내며」**
- 1~3권의 '제N권 들어가는 글'은 그대로 두었다
- 제1권의 차례·본문 제목도 함께 손봤다
- 판권지의 "그림은 싣지 않았고" 문장은 2차 보완 내용에 맞게 고쳤다

서문이 같아지자 네 권이 **한 벌**로 읽혔다.

![슬라이드 4 — 서문 「네 권」 통일](assets/posts/pickle-epub2-4vols-793pages-auto-build/slide-04.jpg)

## 4. 장 머리 도해 120장

각 장의 원문은 홈페이지 공개 슬라이드(제미나이 노트북 도해)이다. 그 가운데 **첫 본문 슬라이드를 장 머리 대표 도해**로 한 장씩 뽑아 넣었다.

| 권 | 삽입 | 방식 |
| --- | ---: | --- |
| 제1권 | 30 / 30장 | 원문 슬라이드 `slide-02` |
| 제2권 | 26 / 26장 | 원문 슬라이드 `slide-02` |
| 제3권 | 17 / 22장 | 자체 집필 5개 장은 그림 없음 |
| 제4권 | 47 / 47장 | `slide-02` 중심, 겹치면 다른 장 |

- 가로 **1000px**, JPEG 품질 80으로 맞췄다
- 캡션은 슬라이드의 alt 문구를 정리해 `그림 N-M. 캡션` 형식으로 달았다
- 삽입 위치는 각 장 제목 바로 아래다

![슬라이드 5 — 장 머리 도해 120장](assets/posts/pickle-epub2-4vols-793pages-auto-build/slide-05.jpg)

## 5. 그림 없는 장

그림이 없는 장도 있다. 제3권의 **4·19·20·21·22장**은 홈페이지 글이 아니라 책에서 새로 쓴 장(6칸 프롬프트·실습 체크리스트·프롬프트 8종·교차검토·다음 편 예고)이라 원문 슬라이드가 없다.

이런 경우를 빼면, 대부분의 장은 그림이 한 장씩 붙는다. 제4권 45장은 제1권 24장과 같은 원문을 쓰기 때문에, 같은 그림이 반복되지 않도록 다른 슬라이드(`slide-09`)를 골랐다. 슬라이드 PDF만 남은 10개 장은 PDF 둘째 쪽을 1.6배로 렌더한 뒤 1000px로 줄여 썼다.

![슬라이드 6 — 그림 없는 장](assets/posts/pickle-epub2-4vols-793pages-auto-build/slide-06.jpg)

## 6. 변환기 6단계

작업은 여섯 스크립트로 나눴다.

| 순서 | 스크립트 | 하는 일 | 산출 |
| ---: | --- | --- | --- |
| 1 | `select_figures.py` | 장별 원문 slug → 대표 슬라이드 선정 | `figures.json` |
| 2 | `make_figures.py` | 1000px JPEG로 저장, 캡션 정리 | `images/fig-*.jpg` |
| 3 | `insert_figures.py` | 장 제목 아래 그림 줄 삽입 | `manuscript.md` |
| 4 | `build_preview.py` | 마크다운 → A5 PDF 조판 | `preview.pdf` |
| 5 | `build_epub.py` | 마크다운 → EPUB 2.0 | `book.epub` |
| 6 | `validate_epub.py` | EPUB 구조 전수 검증 | `validation_report.txt` |

원천은 각 권의 `manuscript.md`이고, 그림 줄은 원고 조각(`_book/`·`chapters/`·`_parts/`)에도 함께 넣어 다시 조립해도 유지되게 했다.

![슬라이드 7 — 변환기 6단계](assets/posts/pickle-epub2-4vols-793pages-auto-build/slide-07.jpg)

## 7. EPUB 2.0 빌더가 하는 일

`epub2_builder.py`는 마크다운 원고를 읽어 EPUB 2.0 ZIP을 만든다.

- **mimetype** — 첫 엔트리, 무압축(ZIP_STORED)
- **META-INF/container.xml** → `OEBPS/content.opf`
- **content.opf** — OPF version 2.0, 메타·manifest·spine
- **toc.ncx** — chapter navPoint, `playOrder` 연속
- **XHTML 1.1 문서** — 권별 35~62개
- **CSS 1개**, 이미지 `images/*.jpg`

메타는 지은이 `서재원`, 펴낸곳 `미지안 건축사사무소`, 언어 `ko`, 고유 식별자 `urn:uuid`, 발행일 2026-12-24이다. 제목은 권별로 `VOL_META`에 둔다. 제4권 제목을 바꿀 때도 이 표 한 곳만 고치면 OPF·NCX·표지 대체 텍스트까지 함께 바뀌었다.

![슬라이드 8 — EPUB 2.0 빌더가 하는 일](assets/posts/pickle-epub2-4vols-793pages-auto-build/slide-08.jpg)

## 8. 검증 — 오류 0 · 경고 0

마크다운 원고와 변환된 파일의 목차, 도해, 글자 깨짐을 대조한다. 오류 0이라는 검수 결과와 실제 출간 상태는 분리해 확인한다.

이 환경에는 `epubcheck`와 `java`가 없어서, 같은 항목을 확인하는 **파이썬 전수 검증기**를 만들었다.

| 검사 항목 | 내용 |
| --- | --- |
| ZIP | `mimetype` 첫 엔트리·무압축 |
| 컨테이너 | `META-INF/container.xml` → OPF |
| OPF | version 2.0, 필수 메타(제목·저자·언어·식별자) |
| manifest·spine | manifest ↔ ZIP 파일, spine ↔ 문서 일치 |
| NCX | playOrder 연속, content src 존재 |
| XHTML | 전수 XML 파싱, CSS 링크·img src·alt |
| 서문 | 「네 권」 문구 포함 |

결과는 네 권 모두 **오류 0·경고 0**이었다.

![슬라이드 9 — 검증: 오류 0 · 경고 0](assets/posts/pickle-epub2-4vols-793pages-auto-build/slide-09.jpg)

## 9. 미리보기 PDF

EPUB과 함께 A5(148×210mm) 미리보기 PDF도 다시 빌드했다.

- Noto Sans KR 본문, A5 판형
- **2-pass 빌드**로 차례 쪽 번호를 자동 계산(장 제목 43개 매핑, `page_map drift: 0`)
- 표지에 크림 모눈 배경·남색 테두리
- 그림 아래 캡션은 **주황 굵은 `그림 N-M.`** + 회색 제목
- 4권 용량은 약 2.7~4.2MB

한글 글꼴 커버리지도 전수 검사해 미커버 문자(이모지 3종)는 PDF에서 기호로 치환했다.

![슬라이드 10 — 미리보기 PDF](assets/posts/pickle-epub2-4vols-793pages-auto-build/slide-10.jpg)

## 10. 숫자로 보면

| 권 | 도해 | 미리보기 PDF | book.epub | EPUB 검증 |
| --- | ---: | ---: | ---: | --- |
| 제1권 | 30/30장 | 201쪽 · 3.5MB | 2.23MB · XHTML 45 | 오류 0·경고 0 |
| 제2권 | 26/26장 | 221쪽 · 3.6MB | 2.23MB · XHTML 40 | 오류 0·경고 0 |
| 제3권 | 17/22장 | 168쪽 · 2.7MB | 1.65MB · XHTML 35 | 오류 0·경고 0 |
| 제4권 | 47/47장 | 204쪽 · 4.2MB | 2.55MB · XHTML 62 | 오류 0·경고 0 |
| **합계** | **120장** | **794쪽** | **4종** | **ALL OK** |

- EPUB 이미지: 권별 17~47장(대표 도해 + 표지)
- NCX navPoint: 44·39·34·61
- 비식별 금지 토큰: 원고 4권 모두 **0건**
- EPUB 내부 표지 md5 = 새 표지 파일과 일치(제4권)

![슬라이드 11 — 숫자로 보면](assets/posts/pickle-epub2-4vols-793pages-auto-build/slide-11.jpg)

## 11. 3차 보완 — 제목·표지 변경 재빌드

2차 보완 뒤 제4권은 제목을 두 줄로 바꾸고 새 3D 표지를 입혔다. 다시 빌드할 때 제목을 고칠 자리는 일곱 곳이었다.

- `manuscript.md`의 YAML title·표지 블록·판권지 제목·맺음 꼴인용
- 원고 조각 `_parts/00_front.md`·`_parts/06_back.md`
- `epub2_builder.py`의 `VOL_META` (OPF·NCX·cover.xhtml·XHTML title)
- `build_preview.py`의 문서 제목과 러닝 푸터

새 표지(1480×2100)로 다시 빌드한 `book.epub`은 2.55MB, 문서 62·그림 47·navPoint 61이었고, EPUB 내부 표지의 md5가 새 표지 파일과 일치했다. 이때 `preview.pdf`가 203쪽에서 **204쪽**으로 늘었다. 검증은 다시 **오류 0·경고 0**, 이전 표지는 백업으로 남겼다.

![슬라이드 12 — 남은 것](assets/posts/pickle-epub2-4vols-793pages-auto-build/slide-12.jpg)

## 12. 남은 것

- **공식 epubcheck 미실행** — Java가 없어 파이썬 검증기로 대신했다. 제출 전에 공식 도구가 있는 환경에서 한 번 더 돌려 보면 좋다.
- **이모지 3종(✏️❓📷)** — 제2권 본문에 남아 있다. EPUB 2.0 뷰어에서 깨질 수 있어 텍스트로 바꿀지 결정이 필요하다.
- **부크크 에디터 변환 확인** — 마크다운 표·코드 블록이 부크크 화면에서 그대로 유지되는지는 실제 업로드 화면에서 확인해야 한다.
- **표지 최종본** — 부크크 로고 자리를 비워 둔 3D 표지 5종을 별도로 만들었고, 심사 제출 순서에 맞춰 적용한다.

자동 변환기는 원고를 고칠 때마다 **같은 명령 한 줄**로 다시 만들 수 있다. 사람이 손대는 것은 서문 문안과 캡션 정도로 줄었다.
