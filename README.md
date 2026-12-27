# 미지안 건축사사무소 — 블로그·사례집

경기도 성남시 분당구 구미동, 미지안 건축사사무소가 현장에서 정리한 기록을 쌓아 두는 사례집입니다.
GitHub Pages로 서비스되며, 빌드 도구 없이 **순수 정적 HTML/CSS**와 **파이썬 표준 라이브러리만 쓰는 생성기**(`build.py`)로 만들어집니다.
외부 프레임워크나 CI 빌드가 없기 때문에 GitHub 쪽에서 깨질 요소가 없습니다.

- 주소: https://mgan0320-rgb.github.io/
- 첫 사례: [`/posts/ansan-ildong-yangseonghwa/`](https://mgan0320-rgb.github.io/posts/ansan-ildong-yangseonghwa/) — 안산시 상록구 일동 다세대주택 양성화 사전검토

## 구성

| 주소 | 내용 |
|---|---|
| `/` | 홈 — 슬로건, 주요 실적, 최신 사례, 사업 영역 |
| `/about/` | 미지안 소개 — 이름의 의미(美知安), 인사말, 실적 숫자, 연혁, 수상·평가, 사무소 개요 |
| `/blog/` | 사례·블로그 — 6개 대분류 + 2단 세부 탭 필터 + 분류 안내 + 글 목록 |
| `/contact/` | 무료 진단·문의 — 네이버 무료 진단 신청 링크, 이메일 |
| `/posts/<slug>/` | 글 상세 |

사무소 정보(주소·이메일·진단 링크)와 분류 목록은 `build.py` 맨 위 `SITE` 에서 고친다.

## 새 글 올리는 방법 (3단계)

1. `content/posts/` 에 마크다운 파일을 하나 만든다. (예: `2026-12-10-…​.md`)
2. 이미지가 있으면 `assets/posts/ansan-ildong-yangseonghwa/` 폴더에 넣는다.
3. 아래를 실행하고 커밋·푸시하면 1~2분 뒤 사이트에 반영된다.

```bash
python3 build.py
git add -A && git commit -m "새 사례: …" && git push
```

`build.py`가 알아서 만드는 것: `index.html`(목록·필터), `posts/ansan-ildong-yangseonghwa/index.html`, `sitemap.xml`, `robots.txt`, `404.html`.
`posts/` 안의 폴더는 생성물이므로 직접 고치지 않는다. 내용은 항상 `content/posts/*.md` 를 고친다.

### 글 파일 형식

```markdown
---
title: 글 제목
date: 2026-12-10
category: 위반건축물 양성화        # 아래 6개 대분류 중 하나
# 위반건축물 양성화 / 건축물 정기점검 / 해체·석면 / 설계·실무 / AI·자동화 / 학술·연구 아카이브
# sub_category: 사례·보고서         # 세부 탭이 있는 대분류(건축물 정기점검 / 해체·석면 / 설계·실무 / AI·자동화 / 학술·연구 아카이브)만 SUB_TABS 값 중 하나 (위반건축물 양성화는 이 줄을 뺀다)
tags: 위반건축물, 양성화, 이행강제금
summary: 목록 카드에 보일 한 줄 요약 (2~3문장 권장)
cover: assets/posts/ansan-ildong-yangseonghwa/cover.jpg   # 목록 대표 이미지
slug: ansan-ildong-yangseonghwa                    # 주소가 된다. 없으면 파일명에서 만든다
featured: true                          # 선택: 맨 위 큰 카드로
---

## 소제목
본문. **굵게**, *기울임*, `코드`, [링크](https://example.com) 사용 가능.

- 목록 항목
- 목록 항목

> 인용 / 안내 박스

![이미지 설명(캡션으로 표시됩니다)](/assets/posts/ansan-ildong-yangseonghwa/slide_01.jpg)
```

본문 이미지는 클릭하면 화면 가득 크게 열리고, ←/→ 키나 좌우 버튼으로 글 안의 이미지를 순서대로 넘겨 볼 수 있다.

### 분류를 늘리려면

`build.py` 맨 위 `CATEGORY_ROWS` 에 `(이름, 안내 한 줄)` 을 넣고 `CAT_KEY` 에 키를 더한 뒤, `assets/css/style.css` 의 `.chip-<키>` 색을 하나 더 넣으면 된다. 세부 탭은 같은 곳의 `SUB_TABS` 에 대분류별 `sub_category` 이름 목록으로 정한다. 필터 칩·분류 안내·글 수는 `SITE["categories"]` 가지를 그대로 따라가고 글 수는 빌드할 때 자동으로 세어, 글이 없는 분류는 "준비 중"으로 보인다. 세부 탭이 있는 대분류의 글에 `sub_category` 가 없거나 `SUB_TABS` 에 없는 값이면 `build.py` 가 멈춘다.

## 폴더 구조

```
build.py                     정적 생성기 (표준 라이브러리만 사용)
content/posts/*.md           원고 (여기가 유일한 원본)
assets/css/style.css         디자인
assets/js/site.js            분류 필터 · 이미지 라이트박스
assets/posts/ansan-ildong-yangseonghwa/…        글별 이미지
assets/og-default.png        기본 Open Graph 이미지
assets/favicon.svg
index.html, posts/, sitemap.xml, robots.txt, 404.html   ← build.py 생성물
```

## 원칙

- 사례는 **비식별화**해서 올린다. 소유자 이름·연락처·주민등록번호·상세 번지는 쓰지 않고, 건물은 "안산시 상록구 일동 다세대주택"처럼 동 단위로 표기한다.
- 수치와 규정 해석은 글 상단 작성일 기준임을 본문 끝의 안내 문구로 밝힌다.
- 한 글에는 한 사례만. 현장 사진·도면은 저작권과 초상권을 확인한 뒤 넣는다.
