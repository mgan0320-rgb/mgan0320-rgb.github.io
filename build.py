#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
미지안 건축사사무소 — 블로그·사례집 정적 사이트 생성기

사용법
------
    python3 build.py

만들어지는 것
    index.html               홈
    blog/index.html          사례·블로그 목록 (분류 필터)
    about/index.html         미지안 소개
    contact/index.html       무료 진단·문의
    posts/<slug>/index.html  글 상세
    sitemap.xml, robots.txt, 404.html

새 글 추가
----------
    content/posts/<파일명>.md 하나를 추가하고 build.py 를 돌린다.
    이미지는 assets/posts/<slug>/ 에 넣고 본문에서 그 경로로 부른다.

    ---
    title: 글 제목
    date: 2026-12-09
    category: 위반건축물 양성화
    tags: 위반건축물, 양성화, 안산
    summary: 목록 카드에 보일 한 줄 요약
    cover: assets/posts/<slug>/cover.jpg
    slug: ansan-ildong-yangseonghwa   (없으면 파일명에서 만든다)
    featured: true                     (선택: 목록 맨 위 큰 카드)
    ---

    ## 소제목
    본문. **굵게**, *기울임*, `코드`, [링크](https://...)
    - 목록
    > 인용
    ![이미지 설명](assets/posts/<slug>/slide_01.jpg)

    ```python
    # 삼중 백틱 코드 블록 (언어 이름은 선택)
    print("그대로 <pre><code> 로 변환된다")
    ```
"""

import hashlib
import html
import json
import re
import shutil
import unicodedata
from collections import Counter
from datetime import date
from pathlib import Path
from string import Template
from urllib.parse import quote

# 같은 날짜 글의 노출 순서(order)를 지정하지 않은 글에 쓰는 값. 정렬 시 맨 뒤로 간다.
NO_ORDER = 10 ** 6

ROOT = Path(__file__).resolve().parent
CONTENT_DIR = ROOT / "content" / "posts"
CSS_FILE = ROOT / "assets" / "css" / "style.css"
JS_FILE = ROOT / "assets" / "js" / "site.js"


def asset_version(path):
    """파일 내용 해시를 쿼리로 붙여, 브라우저·CDN에 옛 CSS/JS가 남지 않게 한다."""
    try:
        return hashlib.sha1(path.read_bytes()).hexdigest()[:10]
    except OSError:
        return date.today().strftime("%Y%m%d")


CSS_VER = asset_version(CSS_FILE)
JS_VER = asset_version(JS_FILE)
UI_JS_VER = asset_version(ROOT / "assets" / "js" / "ui.js")
HOME_JS_VER = asset_version(ROOT / "assets" / "js" / "home.js")

# 분류는 (이름, 안내 한 줄) 순서대로 쓰인다. 이름이 곧 글의 category 값이고 칩·필터 문구가 된다.
# 순서를 바꾸면 목록의 필터 칩과 분류 안내 순서가 함께 바뀐다.
# 2026-12-27: 10개 대분류를 6개 대분류 + 2단 세부 탭 구조로 재편했다.
CATEGORY_ROWS = [
    ("위반건축물 양성화", "「특별조치법」 요건 사전검토와 양성화 대행 사례"),
    ("건축물 정기점검", "정기점검 사례·보고서와 점검 AI·자동화 기록"),
    ("해체·석면", "해체계획서·해체공사 감리, 학교 석면텍스 교체 설계·감리 기록"),
    ("설계·실무", "설계 VE, 대가·법규·설계 제안 등 설계 실무 기록"),
    ("AI·자동화", "피클·클로드로 사무소 업무를 자동화한 기록, LLM·건축AI 도구 탐구"),
    ("학술·연구 아카이브", "학회 논문·석사학위논문·정책연구와 BF 실무·연구 기록"),
]

# ---- 2단 세부 탭 ----
# 대분류는 그대로 두고 그 분류 안에서만 세부 분야로 한 번 더 나눈다.
# 모든 글은 front matter 에 `category:` 와 `sub_category:` 를 직접 적는다.
# 세부 탭이 있는 분류의 글에 세부분류가 없거나 목록에 없는 값이면 build.py 가 멈춘다(분류 빠뜨림 방지).
SUB_TABS = {
    "건축물 정기점검": ["사례·보고서", "점검 AI"],
    "해체·석면": ["해체계획서", "해체·공사 감리", "석면 감리", "석면 설계", "해체 도구·AI"],
    "설계·실무": ["설계 VE", "대가·법규·설계 제안"],
    "AI·자동화": ["피클 실무", "설계공모·LLM", "클로드랑 친해지기", "노션 20편", "건축AI 도구 탐구", "건축사 AI 지침서"],
    "학술·연구 아카이브": ["BF 실무·연구", "학술논문", "정책·학위"],
}
AI_CATEGORY = "AI·자동화"
RESEARCH_CATEGORY = "학술·연구 아카이브"


def sub_filters_html():
    """2단 세부 탭 버튼 묶음. 홈과 /blog/ 가 같은 문구를 쓴다.

    버튼마다 어느 대분류의 탭인지 data-cat 으로 적어 두고, 화면 스크립트가
    고른 대분류의 버튼만 보여 준다(대분류를 바꾸면 탭 묶음이 바뀐다).
    """
    buttons = ['<button type="button" value="" data-cat="" aria-pressed="true">전체</button>']
    for cat, names in SUB_TABS.items():
        buttons += [
            f'<button type="button" value="{esc(name)}" data-cat="{esc(cat)}" aria-pressed="false" hidden>{esc(name)}</button>'
            for name in names
        ]
    return '<span class="sub-label" aria-hidden="true">세부 분야</span>' + "".join(buttons)


def sub_tabs_json():
    return json.dumps(SUB_TABS, ensure_ascii=False)


def check_subcategories(posts):
    """세부 탭이 있는 분류의 글마다 세부분류가 하나씩 있는지 빌드 때 확인한다."""
    problems = []
    known = {name for name, _ in CATEGORY_ROWS}
    for post in posts:
        cat = post["category"]
        if cat not in known:
            problems.append(f'{post["slug"]}: category "{cat}" 는 CATEGORY_ROWS 에 없는 이름입니다.')
            continue
        if cat not in SUB_TABS:
            if post["sub_category"]:
                problems.append(
                    f'{post["slug"]}: 세부 탭이 없는 분류({cat})인데 sub_category "{post["sub_category"]}" 가 있습니다.'
                )
            continue
        if not post["sub_category"]:
            problems.append(
                f'{post["slug"]}: 세부분류가 없습니다. '
                f'front matter 에 sub_category 를 적어 주세요(가능한 값: {" / ".join(SUB_TABS[cat])}).'
            )
        elif post["sub_category"] not in SUB_TABS[cat]:
            problems.append(
                f'{post["slug"]}: sub_category "{post["sub_category"]}" 는 [{cat}] 세부 탭에 없습니다.'
            )
    if problems:
        raise SystemExit("세부분류 점검 실패:\n  - " + "\n  - ".join(problems))
    for cat, names in SUB_TABS.items():
        counts = {name: sum(1 for p in posts if p["category"] == cat and p["sub_category"] == name) for name in names}
        total = sum(counts.values())
        detail = " · ".join(f"{name} {n}편" for name, n in counts.items())
        print(f"{cat} 세부분류: 전체 {total}편 — {detail}")


SITE = {
    "url": "https://mgan0320-rgb.github.io",
    "name": "미지안 건축사사무소",
    "name_en": "MIGIAN Architects",
    "slogan": "원칙으로 짓고, 공정하게 지킵니다",
    "tagline": "건축물 정기점검 · 위반건축물 양성화 · VE · 감리",
    "description": "미지안 건축사사무소 · 건축물 정기점검, 위반건축물 양성화, 해체·석면, 설계 VE 실무 사례와 무료 진단 안내.",
    "owner": "서재원",
    "representative": "대표 서재원 건축사",
    "address": "경기도 성남시 분당구 탄천상로 164, A동 4층 457호",
    "address_short": "경기도 성남시 분당구 탄천상로 164, A동 4층",
    "email": "mabc0320@gmail.com",
    "tel": "070-8211-0324",
    "fax": "050-4492-0175",
    "biz_no": "880-07-01549",
    "founded": "2020년 3월 18일",
    "diagnosis_url": "https://naver.me/GVVmRnxT",
    "categories": ["전체"] + [name for name, _ in CATEGORY_ROWS],
}

# ---- analytics (홈페이지 조회수·좋아요 · Google Apps Script) ----
# 웹앱을 배포한 뒤 아래 api 에 /exec 주소를 넣고 build.py 를 다시 돌리면
# 글 하단 위젯과 /admin/ 화면이 한꺼번에 켜진다. 비워 두면 둘 다 꺼진 채로 빌드된다.
ANALYTICS = {
    "api": "https://script.google.com/macros/s/AKfycbwRKzUuE5sNax-oNYPv0hBkZxpwt5H_dAfH4GJberMAfh_AMcUUxgr0klE0w_OW4I67QQ/exec",
}


# ---- 새 글 알림 구독 (Google Apps Script · tools/newsletter/Code.gs) ----
# 구독용 웹앱을 배포한 뒤 아래 api 에 /exec 주소를 넣고 build.py 를 다시 돌리면
# 모든 페이지 하단에 이메일 구독란이 켜진다. 비워 두면 RSS 구독 안내만 보인다.
SUBSCRIBE = {
    "api": "https://script.google.com/macros/s/AKfycbwQsVpqv9F2nGbdpYj7b9c396LDDlEGfI_2cxMQsrQ2xZ5PS4mgJWjMMJNrkx_kJswt/exec",
}


def subscribe_api():
    return SUBSCRIBE.get("api", "").strip()


def subscribe_form_html(title=None, lead=None):
    """새 글 알림 구독 폼. subscribe.js 가 .subscribe-form · input[name] 을 읽어 Code.gs 로 보낸다."""
    api = subscribe_api()
    if not api:
        return '<p class="sub-notice">이메일 구독은 곧 열립니다. 지금은 <a href="/feed.xml">RSS</a>로 새 글을 받아 보실 수 있습니다.</p>'
    head_html = ""
    if title:
        head_html += f'<h3 class="sub-title">{esc(title)}</h3>'
    if lead:
        head_html += f'<p class="sub-lead">{esc(lead)}</p>'
    return f'''<form class="subscribe-form sub-form" data-api="{esc(api)}" novalidate>
  {head_html}
  <div class="sub-row subscribe-row">
    <label class="sr" for="subscribe-email">이메일 주소</label>
    <input id="subscribe-email" name="email" type="email" inputmode="email" autocomplete="email" maxlength="120" placeholder="이메일 주소" required />
    <input class="subscribe-trap" name="website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true" />
    <button class="btn btn-orange" type="submit">구독하기</button>
  </div>
  <label class="sub-agree subscribe-agree">
    <input name="agree" type="checkbox" required />
    <span>개인정보 수집·이용에 동의합니다. 이메일 주소는 새 글 안내에만 씁니다.</span>
  </label>
  <p class="sub-msg subscribe-msg" role="status" aria-live="polite"></p>
  <p class="sub-note">언제든 메일 하단 링크로 구독을 해지하실 수 있습니다. <a href="/feed.xml">RSS로 구독하기</a></p>
</form>'''


def subscribe_band():
    """내부 페이지 본문 끝에 붙는 '새 글 알림' 띠(짙은 남색). 이메일 구독 + RSS."""
    form = subscribe_form_html()
    return f'''<section class="subscribe" id="subscribe" aria-labelledby="subscribe-title" data-bg="#0f2d52"><div class="wrap subscribe-inner">
  <div class="subscribe-copy">
    <p class="eyebrow eyebrow--light">NEWSLETTER · 새 글 알림</p>
    <h2 id="subscribe-title">새 사례가 올라오면<br />메일로 알려 드립니다.</h2>
    <p>양성화·정기점검·해체감리 실무와 건축 업무에 AI를 붙이는 기록입니다. 새 글이 있는 날에만, 하루 한 번 묶어서 보내 드립니다.</p>
  </div>
  <div class="subscribe-box cta-panel">
    {form}
  </div>
</div></section>'''


# ---- 전자책 시리즈 안내 배너 (홈·글 상세 하단) ----
# 부크크 출간 준비 중인 책이다. 구매 링크는 심사·출간 뒤에 넣는다.
EBOOK_CTA = {
    "eyebrow": "부크크 출간 준비 중",
    "title": "📚 미지안 AI 실무 전자책 5권 시리즈",
    "lead": "건축 실무에 AI를 붙여 온 기록을 권별로 묶었습니다. 지금은 부크크 출간 준비(심사 대기) 중이며, "
            "<strong>출간 소식과 새 실무 사례는 아래 뉴스레터로 가장 먼저 보내드립니다.</strong>",
    "books": [
        ("총론", "건축사 AI 에이전트 협업의 기술", "14,900원 예정"),
        ("1권", "건축물 정기점검 × AI 실무", "14,900원 예정"),
        ("2권", "건축물 해체공사 × AI 실무", "14,900원 예정"),
        ("3권", "건축사를 위한 클로드 업무 자동화", "12,900원 예정"),
        ("4권", "건축사를 위한 피클 업무 자동화 실무", "14,900원 예정"),
    ],
    "note": "정가와 출간 일정은 부크크 심사 결과에 따라 달라질 수 있습니다.",
}


def ebook_cta():
    """전자책 5권 시리즈 + 뉴스레터 구독·강의 문의 버튼이 담긴 카드형 배너."""
    books = "".join(
        f'<li><span class="ebook-no">{esc(no)}</span>'
        f'<span class="ebook-name">{esc(name)}</span>'
        f'<span class="ebook-price">{esc(price)}</span></li>'
        for no, name, price in EBOOK_CTA["books"]
    )
    # 배너 버튼 클릭은 기존 조회수·반응 백엔드(ANALYTICS)의 이벤트 스키마(event_type: view)를 그대로 쓴다.
    # subscribe.js 가 이 data-analytics-api 를 읽어 가상 슬러그(ebook-cta-newsletter / ebook-cta-contact)로 보낸다.
    api_attr = f' data-analytics-api="{esc(analytics_api())}"' if analytics_api() else ''
    return f'''<section class="ebook-cta" aria-labelledby="ebook-cta-title"{api_attr}><div class="shell">
  <div class="ebook-card">
    <p class="rubric"><span class="dot"></span>{esc(EBOOK_CTA["eyebrow"])}</p>
    <h2 id="ebook-cta-title">{esc(EBOOK_CTA["title"])}</h2>
    <p class="ebook-lead">{EBOOK_CTA["lead"]}</p>
    <ol class="ebook-list">{books}</ol>
    <div class="ebook-actions">
      <a class="ebook-btn is-primary" href="#subscribe" data-ebook-subscribe data-cta-slug="ebook-cta-newsletter">출간 알림 뉴스레터 구독</a>
      <a class="ebook-btn" href="/contact/" data-ebook-contact data-cta-slug="ebook-cta-contact">강의·컨설팅 문의</a>
    </div>
    <p class="ebook-note">{esc(EBOOK_CTA["note"])}</p>
  </div>
</div></section>'''


def analytics_api():
    return ANALYTICS.get("api", "").strip()


# ---- 한문제 7종 (피클 미니앱) 안내 배너 (홈, 전자책 배너 바로 위) ----
# 소개 페이지는 /hanmunje/ (hanmunje/index.html, 직접 관리하는 정적 페이지).
HANMUNJE_URL = "/hanmunje/"


def hanmunje_band():
    """홈의 전자책·강의 배너 위에 붙는 '한문제 7종 → /hanmunje/' 띠."""
    return f'''<section class="hanmunje-band" aria-labelledby="hanmunje-band-title"><div class="shell">
  <div class="hanmunje-card">
    <div class="hanmunje-copy">
      <p class="rubric"><span class="dot"></span>피클 미니앱 · 미지안 디지털랩</p>
      <h2 id="hanmunje-band-title">한문제 7종</h2>
      <p>소방공무원 597 · 소방설비기사 586 · 소방시설관리사 1,380 · 건축기사 563 · 공인중개사 1,692 · 산업안전기사 586 · 운전면허 50문항, 모두 합쳐 5,454문항·그림 262장 + SVG 도안 28종 — 설치·가입 없이 브라우저에서도 바로 풀어 봅니다.</p>
    </div>
    <a class="hanmunje-btn" href="{HANMUNJE_URL}">한문제 7종 <i aria-hidden="true">&rarr;</i></a>
  </div>
</div></section>'''


def post_widget(post):
    """글 하단 조회수·좋아요 위젯. 배포 주소가 없으면 아무 것도 넣지 않는다."""
    api = analytics_api()
    if not api:
        return ""
    return f'''<section class="post-react" data-api="{esc(api)}" data-slug="{esc(post['slug'])}" data-title="{esc(post['title'])}">
  <div class="post-react-inner">
    <span class="post-react-views" aria-live="polite">
      <span class="post-react-ico" aria-hidden="true">&#128065;</span>
      <span class="post-react-num" data-role="views">0</span>
      <span class="post-react-lbl">읽음</span>
    </span>
    <button class="post-react-heart" type="button" data-role="heart" aria-pressed="false">
      <span class="post-react-ico" aria-hidden="true">&#10084;&#65039;</span>
      <span class="post-react-lbl">좋아요</span>
      <span class="post-react-num" data-role="hearts">0</span>
    </button>
  </div>
</section>'''


def post_comments(post):
    """글 하단 댓글 영역. 배포 주소가 없으면 아무 것도 넣지 않는다."""
    api = analytics_api()
    if not api:
        return ""
    uid = post["slug"]
    return f'''<section class="post-comments" data-api="{esc(api)}" data-slug="{esc(uid)}" data-title="{esc(post['title'])}">
  <div class="post-comments-head">
    <h2 class="post-comments-title">댓글 <span class="post-comments-count" data-role="count">0</span></h2>
    <p class="post-comments-note">이름을 비워 두면 익명으로 남습니다. 글과 관련된 이야기를 남겨 주세요.</p>
  </div>
  <form class="comment-form" data-role="form" autocomplete="off">
    <div class="comment-field">
      <label class="comment-label" for="comment-author-{uid}">이름 <span>선택</span></label>
      <input class="comment-input" id="comment-author-{uid}" type="text" maxlength="30" placeholder="익명" data-role="author" />
    </div>
    <div class="comment-field">
      <label class="comment-label" for="comment-body-{uid}">댓글</label>
      <textarea class="comment-input comment-textarea" id="comment-body-{uid}" rows="3" maxlength="1000" placeholder="댓글을 남겨 주세요 (1,000자까지)" data-role="content" required></textarea>
    </div>
    <div class="comment-form-foot">
      <span class="comment-msg" data-role="message" role="status"></span>
      <button class="comment-submit" type="submit" data-role="submit">등록</button>
    </div>
  </form>
  <ol class="comment-list" data-role="list"></ol>
  <p class="comment-empty" data-role="empty">아직 댓글이 없습니다. 첫 댓글을 남겨 보세요.</p>
</section>'''


def page_admin():
    """관리자 대시보드(/admin/). content/admin.html 템플릿에 배포 주소만 채워 넣는다."""
    template = ROOT / "content" / "admin.html"
    if not template.exists():
        return
    page = template.read_text(encoding="utf-8")
    page = page.replace("__API_URL__", esc(analytics_api()))
    page = page.replace("__CSS_VER__", CSS_VER)
    target = ROOT / "admin" / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page, encoding="utf-8")



CAT_KEY = {
    "위반건축물 양성화": "perm",
    "건축물 정기점검": "check",
    "해체·석면": "demo",
    "설계·실무": "design",
    "AI·자동화": "ai",
    "학술·연구 아카이브": "etc",
}

STATS = [
    ("133", "건", "건축물 정기점검", "2020.3 ~ 2026.10 누적"),
    ("41", "건", "학교 석면 설계·감리", "경기도 초·중·고 및 병설유치원"),
    ("26", "곳", "경기도 점검 수행 시·군", "업무시설·공동주택·의료·교육시설"),
    ("15", "건", "위반건축물 양성화", "양성화·사전검토 포함"),
    ("15", "건", "해체·공사 감리", "해체공사·허가권자 지정 감리"),
    ("15", "건", "건축사 업무대행", "성남시 등"),
    ("7", "건", "설계 VE", "설계 단계 원가·대안 검토"),
    ("4", "회", "경진대회 최우수상", "2020 이사장상 · 2023 · 2025 · 2026 장관상"),
]

SERVICES = [
    ("01", "관리·점검", ["건축물 정기점검", "건축물 관리계획서 수립", "관리자 컨설팅"]),
    ("02", "학교·공공시설", ["석면 해체·제거 설계", "설계 VE", "시설개선 설계"]),
    ("03", "감리", ["석면해체작업 감리", "건축물 해체공사 감리", "허가권자 지정 공사감리"]),
    ("04", "인허가·법규", ["건축사 업무대행", "용도변경", "위반건축물 양성화", "해체계획서"]),
]

# 소개·문의 페이지가 쓰는 여섯 분야. 이름은 CATEGORY_ROWS(홈의 분류)와 같은 값을 그대로 쓴다.
FIELDS = [
    ("위반건축물 양성화", "「특별조치법」 요건 사전검토, 이행강제금·면적 산수, LH 피해주택 양성화 대행"),
    ("건축물 정기점검", "정기점검·관리계획서 수립, 점검 보고서 검토와 점검 AI·자동화"),
    ("해체·석면", "해체계획서·해체공사 감리, 학교 석면텍스 교체 설계와 석면해체 감리"),
    ("설계·실무", "설계 VE, 설계 대가·법규 Q&A, 설계 제안서 정리"),
    ("AI·자동화", "피클·클로드로 사무소 업무 자동화, 설계공모·LLM·건축AI 도구 탐구"),
    ("학술·연구 아카이브", "학회 논문·석사학위논문·정책연구, BF 인증 실무와 연구"),
]


def contact_band():
    """내부 페이지 끝에 붙는 문의 띠. 홈의 contact 섹션과 같은 문구·같은 번호를 쓴다."""
    return f'''<section class="cta contact-cta" aria-labelledby="contact-cta-title" data-bg="#0f2d52">
  <div class="wrap cta-grid cta-grid--single">
    <div class="cta-copy">
      <p class="eyebrow eyebrow--light">CONTACT · 문의</p>
      <h2 id="contact-cta-title">건축물 검토를 의뢰하려면</h2>
      <p class="cta-lead">정기점검과 감리는 사무소로 문의해 주시기 바랍니다. 위반건축물 양성화는 무료 사전진단을 신청하실 수 있습니다.</p>
      <div class="cta-actions">
        <a class="btn btn-orange btn-lg" href="{SITE['diagnosis_url']}" target="_blank" rel="noopener">양성화 무료 진단 신청
          <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3.5 10h12M10.8 4.6 16.2 10l-5.4 5.4"/></svg>
        </a>
        <a class="btn btn-ghost" href="tel:{SITE['tel']}">전화 문의 · {SITE['tel']}</a>
      </div>
    </div>
  </div>
</section>'''


# ---------------------------------------------------------------- 유틸

def esc(text):
    # 제목·요약은 content="…" 속성에도 들어가므로 큰따옴표까지 엔티티로 바꾼다.
    return html.escape(text, quote=False).replace('"', "&quot;")


def cat_key(category):
    return CAT_KEY.get(category, "etc")


def read_time(body):
    plain = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", body)
    plain = re.sub(r"[#>*`\-]", "", plain)
    return max(2, round(len(re.sub(r"\s", "", plain)) / 500))


def plain(text):
    """마크다운 기호를 걷어낸 순수 텍스트(중복 판정용)."""
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"[*`>#]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def inline(text):
    t = esc(text)
    # 인라인 코드는 다른 서식보다 먼저 떼어 둔다. 그래야 코드 안의 `**` `[]()` 가 해석되지 않고 그대로 보인다.
    codes = []

    def stash(m):
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"

    t = re.sub(r"`([^`]+)`", stash, t)
    def _link(m):
        label, href = m.group(1), m.group(2)
        # 글 주소가 /posts/<slug>/ 이므로 상대 경로(assets/files/…)는 루트 기준으로 바꿔야 열린다.
        if not re.match(r"^(https?:|mailto:|tel:|#|/)", href):
            href = "/" + href.lstrip("./")
        return f'<a href="{href}">{label}</a>'

    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", _link, t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", t)
    t = re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{codes[int(m.group(1))]}</code>", t)
    return t


IMG_RE = re.compile(r"^!\[([^\]]*)\]\(([^)\s]+)\)$")
FENCE_OPEN_RE = re.compile(r"^(```+|~~~+)\s*([\w+#.\-]*)\s*$")
FENCE_CLOSE_RE = re.compile(r"^(```+|~~~+)\s*$")


def render_markdown(body, title=""):
    out, buf = [], []

    def flush():
        if buf:
            out.append("<p>" + "<br />\n".join(buf) + "</p>")
            buf.clear()

    lines = body.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        stripped = line.strip()

        if not stripped:
            flush()
            i += 1
            continue

        m = FENCE_OPEN_RE.match(stripped)
        if m:
            # 삼중 백틱 코드 블록: 안쪽은 마크다운을 해석하지 않고 그대로 <pre><code> 로 넣는다.
            flush()
            fence, lang = m.group(1), m.group(2)
            code_lines = []
            i += 1
            while i < len(lines):
                close = FENCE_CLOSE_RE.match(lines[i].strip())
                if close and close.group(1)[0] == fence[0] and len(close.group(1)) >= len(fence):
                    i += 1
                    break
                code_lines.append(lines[i].rstrip("\n"))
                i += 1
            code = "\n".join(code_lines).strip("\n")
            code_cls = f' class="language-{esc(lang)}"' if lang else ""
            label = f'<span class="code-lang">{esc(lang)}</span>' if lang else ""
            out.append(
                '<div class="code-block">'
                + label
                + f'<pre><code{code_cls}>{html.escape(code, quote=False)}</code></pre>'
                + "</div>"
            )
            continue

        # 마크다운 표(| a | b | / | --- | --- |) → 표 블록
        if stripped.startswith("|") and i + 1 < len(lines):
            sep = lines[i + 1].strip()
            if re.match(r"^\|[\s:|-]+\|$", sep) and "-" in sep:
                flush()

                def _cells(row):
                    row = row.strip()
                    if row.startswith("|"):
                        row = row[1:]
                    if row.endswith("|"):
                        row = row[:-1]
                    return [c.strip() for c in row.split("|")]

                head = _cells(stripped)
                i += 2
                rows = []
                while i < len(lines) and lines[i].strip().startswith("|"):
                    rows.append(_cells(lines[i]))
                    i += 1
                thead = "".join(f"<th>{inline(c)}</th>" for c in head)
                tbody = "".join(
                    "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>"
                    for row in rows
                )
                # 첫 열 머리글이 '날짜'인 표는 날짜 칸이 줄바꿈되지 않게 date-col 클래스를 붙인다.
                table_class = "info-table post-table"
                if head and head[0].strip().startswith("날짜"):
                    table_class += " date-col"
                out.append(
                    f'<div class="table-wrap"><table class="{table_class}">'
                    f"<thead><tr>{thead}</tr></thead><tbody>{tbody}</tbody></table></div>"
                )
                continue

        m = IMG_RE.match(stripped)
        if m:
            flush()
            alt, src = m.group(1), m.group(2)
            if not re.match(r"^(https?:)?//", src) and not src.startswith("/"):
                src = "/" + src.lstrip("./")
            caption = f"<figcaption>{inline(alt)}</figcaption>" if alt else ""
            img_alt = esc(alt)
            # 수집 이미지의 기본 대체문구("이미지 01")는 캡션을 붙이지 않고 글 제목으로 설명한다.
            if re.fullmatch(r"이미지\s*\d+", alt.strip()):
                caption = ""
                img_alt = esc(f"{title} 본문 이미지 {alt.strip().split()[-1]}")
            out.append(
                '<figure class="post-figure">'
                '<button class="figure-zoom" type="button" aria-label="이미지 크게 보기">'
                f'<img src="{src}" alt="{img_alt}" loading="lazy" decoding="async" /></button>'
                f"{caption}</figure>"
            )
            i += 1
            continue

        if re.match(r"^---+\s*$", stripped):
            flush()
            out.append("<hr />")
            i += 1
            continue

        m = re.match(r"^(#{2,4})\s+(.*)$", stripped)
        if m:
            flush()
            level = len(m.group(1))
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
            continue

        if stripped.startswith(">"):
            flush()
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(inline(lines[i].strip()[1:].strip()))
                i += 1
            out.append("<blockquote><p>" + "<br />".join(quote) + "</p></blockquote>")
            continue

        if re.match(r"^[-*]\s+", stripped):
            flush()
            items = []
            while i < len(lines):
                s = lines[i].strip()
                if re.match(r"^[-*]\s+", s):
                    items.append("<li>" + inline(re.sub(r"^[-*]\s+", "", s)) + "</li>")
                    i += 1
                elif s and not re.match(r"^(#|>|!\[|---)", s) and items:
                    items[-1] = items[-1][:-5] + " " + inline(s) + "</li>"
                    i += 1
                else:
                    break
            out.append("<ul>" + "".join(items) + "</ul>")
            continue

        if re.match(r"^\d+\.\s+", stripped):
            flush()
            items = []
            # 이미지나 다른 목록이 사이에 끼어 번호 목록이 끊겨도 시작 번호를 이어 간다.
            start_num = int(re.match(r"^(\d+)\.", stripped).group(1))
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i].strip()):
                s = re.sub(r"^\d+\.\s+", "", lines[i].strip())
                items.append("<li>" + inline(s) + "</li>")
                i += 1
            start_attr = f' start="{start_num}"' if start_num != 1 else ""
            out.append(f"<ol{start_attr}>" + "".join(items) + "</ol>")
            continue

        buf.append(inline(stripped))
        i += 1

    flush()
    return "\n".join(out)


def unquote_value(value):
    """머리말 값 전체를 감싼 큰따옴표를 벗긴다. 문장 속 따옴표는 그대로 둔다."""
    if re.fullmatch(r'"(?:[^"\\]|\\.)*"', value):
        return value[1:-1].replace('\\"', '"')
    return value


def parse_post(path):
    text = path.read_text(encoding="utf-8")
    meta, body = {}, text
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            for line in parts[1].strip().split("\n"):
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = unquote_value(v.strip())
            body = parts[2]

    title = meta.get("title", path.stem)
    slug = meta.get("slug") or re.sub(r"[\s_]+", "-", path.stem.lower())
    dt = meta.get("date") or date.today().isoformat()
    if re.match(r"^\d{4}-\d{2}-\d{2}$", dt):
        y, m, d = dt.split("-")
        display_date = f"{y}. {int(m)}. {int(d)}."
    else:
        display_date = dt

    # order: 같은 날짜 안에서의 노출 순서(①→⑥ 등). 적지 않은 글은 이 값이 없어
    # 같은 날짜의 order 지정 글들 뒤에 놓인다(기존 파일명 순서 유지).
    try:
        order = int(meta["order"]) if meta.get("order") else NO_ORDER
    except ValueError:
        order = NO_ORDER

    tags = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
    category = meta.get("category", "건축물 정기점검")
    # 세부분류: front matter 의 sub_category 값을 쓴다(빌드 때 누락·오타 검사).
    sub_category = meta.get("sub_category", "").strip()
    summary = meta.get("summary", "")
    story, _, supplement = body.partition("\n<!-- supplement -->\n")
    # 요약문이 본문 첫머리와 같은 말이면(수집 원문 그대로인 경우) 상세 화면에서는 한 번만 보여 준다.
    show_summary = bool(summary) and plain(summary)[:50] not in plain(body)[:800]

    if category == "위반건축물 양성화":
        disclaimer = (
            "이 글은 {d} 기준 사전검토 내용을 비식별화해 정리한 것입니다. "
            "최종 판단은 관할 행정청 협의, 현장 실측, 관련 법령·조례의 개정 여부에 따라 달라질 수 있습니다."
        )
    else:
        disclaimer = (
            "이 글은 {d} 기준으로 정리한 기록입니다. "
            "본문에서 안내한 외부 링크·자료는 해당 기관의 최신 안내를 함께 확인해 주세요."
        )

    # 글별 안내 문구를 직접 적은 경우 그것을 쓴다(분류 기본 문구보다 우선).
    if meta.get("disclaimer"):
        disclaimer = meta["disclaimer"]

    return {
        "title": title,
        "slug": slug,
        "date": dt,
        "display_date": display_date,
        "order": order,
        "category": category,
        "cat_key": cat_key(category),
        "sub_category": sub_category,
        "tags": tags,
        "summary": summary,
        "show_summary": show_summary,
        "disclaimer": disclaimer,
        "cover": meta.get("cover", ""),
        "cover_alt": meta.get("cover_alt", title),
        "featured": meta.get("featured", "").lower() in ("true", "yes", "1"),
        "body": body.strip(),
        "html": render_markdown(story.strip(), title),
        "supplement": render_markdown(supplement.strip(), title),
        "thumb_alt": meta.get("thumb_alt"),
        "supplement_open": bool(meta.get("supplement_open")),
        "supplement_title": meta.get("supplement_title", "참고 자료"),
        "read_time": read_time(story),
        "url": f"{SITE['url']}/posts/{slug}/",
        "path": f"posts/{slug}/index.html",
        "href": f"/posts/{slug}/",
    }


def post_sort_key(p):
    """최신 날짜 우선으로 정렬하되, 같은 날짜 안에서는 order가 작은 글이 먼저 오게 한다.

    order를 적지 않은 글(NO_ORDER)은 같은 날짜의 order 지정 글들 뒤에 놓이고,
    그 안에서는 기존처럼 파일명 순서를 그대로 지킨다(정렬이 안정 정렬이기 때문).
    """
    return (p["date"], -p["order"])


def assign_numbers(posts):
    """3단 게시글 번호(A안, 2027-01-01): 오래된 글 = 1번, 최신 글 = 마지막 번호.

    posts 는 최신 글이 앞에 오도록 정렬된 목록(post_sort_key, reverse=True)이어야 한다.
    - no_all: 전체 글에서의 번호
    - no_cat: 같은 대분류 안에서의 번호
    - no_sub: 같은 대분류·세부 분야 안에서의 번호(세부 분야가 없는 분류는 None)
    최신 글이 마지막 번호를 받으므로 새 글이 올라와도 기존 글의 번호는 밀리지 않는다.
    """
    total = len(posts)
    for i, post in enumerate(posts):
        post["no_all"] = total - i
        post["no_cat"] = None
        post["no_sub"] = None
    groups = {}
    for post in posts:
        groups.setdefault(("no_cat", post["category"]), []).append(post)
        if post["sub_category"]:
            groups.setdefault(("no_sub", post["category"], post["sub_category"]), []).append(post)
    for key, rows in groups.items():
        n = len(rows)
        field = key[0]
        for i, post in enumerate(rows):
            post[field] = n - i
    return posts


# ---------------------------------------------------------------- 공통 템플릿

# ---- 검색엔진 등록·구조화 데이터 (Google Search Console + Naver Search Advisor + JSON-LD) ----
# 확인 메타태그는 소유권 확인이 끝난 뒤에도 지우지 않는다(지우면 확인이 풀린다).
GOOGLE_SITE_VERIFICATION = "CPSnRluv2YkHwpxY9lZZl_7kvQIeuLdchBEMHU2-Y2I"
NAVER_SITE_VERIFICATION = "af997c3e3bae9db9b397706ecbfd350166b986b0"

STRUCTURED_DATA = {
    "@context": "https://schema.org",
    "@type": "ArchitecturalFirm",
    "@id": f"{SITE['url']}/#organization",
    "name": SITE["name"],
    "alternateName": SITE["name_en"],
    "url": f"{SITE['url']}/",
    "logo": f"{SITE['url']}/assets/favicon.svg",
    "image": f"{SITE['url']}/assets/og-default.png",
    "description": SITE["description"],
    "telephone": SITE["tel"],
    "email": SITE["email"],
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "탄천상로 164, A동 4층 457호",
        "addressLocality": "성남시 분당구",
        "addressRegion": "경기도",
        "addressCountry": "KR",
    },
    "founder": {"@type": "Person", "name": SITE["owner"], "jobTitle": "건축사"},
    "foundingDate": "2020-03-18",
    "areaServed": {"@type": "Country", "name": "대한민국"},
    "knowsAbout": [name for name, _ in FIELDS],
    "hasOfferCatalog": {
        "@type": "OfferCatalog",
        "name": "미지안 건축사사무소 서비스",
        "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": name}}
            for name, _ in FIELDS
        ],
    },
}

STRUCTURED_DATA_HTML = (
    '<script type="application/ld+json">'
    + json.dumps(STRUCTURED_DATA, ensure_ascii=False, separators=(",", ":"))
    + "</script>"
)


def head(title, description, canonical, og_image=None, stylesheet="style.css"):
    css_version = CSS_VER if stylesheet == "style.css" else asset_version(ROOT / "assets/css" / stylesheet)
    image = og_image or f"{SITE['url']}/assets/og-default.png"
    meta_desc = description if len(description) <= 80 else description[:77].rstrip() + "..."
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{esc(title)}</title>
<meta name="description" content="{esc(meta_desc)}" />
<link rel="canonical" href="{canonical}" />
<meta name="google-site-verification" content="{GOOGLE_SITE_VERIFICATION}" />
<meta name="naver-site-verification" content="{NAVER_SITE_VERIFICATION}" />
<meta name="theme-color" content="#0a2547" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="{esc(SITE['name'])}" />
<meta property="og:title" content="{esc(title)}" />
<meta property="og:description" content="{esc(meta_desc)}" />
<meta property="og:image" content="{image}" />
<meta property="og:url" content="{canonical}" />
<meta property="og:locale" content="ko_KR" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{esc(title)}" />
<meta name="twitter:description" content="{esc(meta_desc)}" />
<meta name="twitter:image" content="{image}" />
{STRUCTURED_DATA_HTML}
<link rel="alternate" type="application/rss+xml" title="{esc(SITE['name'])} 새 글" href="{SITE['url']}/feed.xml" />
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml" />
<link rel="preconnect" href="https://cdn.jsdelivr.net" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.css" />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&display=swap" />
<link rel="stylesheet" href="/assets/css/{stylesheet}?v={css_version}" />
</head>
<body>
"""


LOGO = """<svg class="logo-mark" viewBox="8 8 84 88" aria-hidden="true"><defs><clipPath id="mgl-t"><path d="M29.22 32.00 L50.00 20.00 L70.78 32.00 L50.00 44.00 Z"></path></clipPath><clipPath id="mgl-l"><path d="M32.68 49.20 L45.15 82.00 L20.21 67.60 Z"></path></clipPath><clipPath id="mgl-r"><path d="M78.41 55.60 L78.31 57.33 L78.03 59.13 L77.56 60.99 L76.92 62.86 L76.11 64.71 L75.16 66.53 L74.07 68.26 L72.86 69.89 L71.56 71.38 L70.19 72.71 L68.77 73.86 L67.32 74.80 L65.87 75.53 L64.45 76.02 L63.08 76.27 L61.78 76.29 L60.57 76.05 L59.48 75.58 L58.53 74.87 L57.72 73.94 L57.08 72.81 L56.61 71.49 L56.33 70.02 L56.24 68.40 L56.33 66.67 L56.61 64.87 L57.08 63.01 L57.72 61.14 L58.53 59.29 L59.48 57.47 L60.57 55.74 L61.78 54.11 L63.08 52.62 L64.45 51.29 L65.87 50.14 L67.32 49.20 L68.77 48.47 L70.19 47.98 L71.56 47.73 L72.86 47.71 L74.07 47.95 L75.16 48.42 L76.11 49.13 L76.92 50.06 L77.56 51.19 L78.03 52.51 L78.31 53.98 Z"></path></clipPath></defs><g clip-path="url(#mgl-t)"><path d="M29.22 32.00 L50.00 20.00 L70.78 32.00 L50.00 44.00 Z" fill="#D9DFF0"></path><path d="M29.22 44.80 L50.00 32.80 L70.78 44.80 L50.00 56.80 Z" fill="#8C9CD2" stroke="#2747A8" stroke-width="4.4" stroke-linejoin="round"></path><path d="M29.22 32.00 L29.22 44.80 M50.00 20.00 L50.00 32.80 M70.78 32.00 L70.78 44.80 M50.00 44.00 L50.00 56.80" fill="none" stroke="#2747A8" stroke-width="4.4" stroke-linecap="round"></path></g><g clip-path="url(#mgl-l)"><path d="M32.68 49.20 L45.15 82.00 L20.21 67.60 Z" fill="#D9DFF0"></path><path d="M43.76 42.80 L56.24 75.60 L31.29 61.20 Z" fill="#8C9CD2" stroke="#2747A8" stroke-width="4.4" stroke-linejoin="round"></path><path d="M32.68 49.20 L43.76 42.80 M45.15 82.00 L56.24 75.60 M20.21 67.60 L31.29 61.20" fill="none" stroke="#2747A8" stroke-width="4.4" stroke-linecap="round"></path></g><g clip-path="url(#mgl-r)"><path d="M78.41 55.60 L78.31 57.33 L78.03 59.13 L77.56 60.99 L76.92 62.86 L76.11 64.71 L75.16 66.53 L74.07 68.26 L72.86 69.89 L71.56 71.38 L70.19 72.71 L68.77 73.86 L67.32 74.80 L65.87 75.53 L64.45 76.02 L63.08 76.27 L61.78 76.29 L60.57 76.05 L59.48 75.58 L58.53 74.87 L57.72 73.94 L57.08 72.81 L56.61 71.49 L56.33 70.02 L56.24 68.40 L56.33 66.67 L56.61 64.87 L57.08 63.01 L57.72 61.14 L58.53 59.29 L59.48 57.47 L60.57 55.74 L61.78 54.11 L63.08 52.62 L64.45 51.29 L65.87 50.14 L67.32 49.20 L68.77 48.47 L70.19 47.98 L71.56 47.73 L72.86 47.71 L74.07 47.95 L75.16 48.42 L76.11 49.13 L76.92 50.06 L77.56 51.19 L78.03 52.51 L78.31 53.98 Z" fill="#D9DFF0"></path><path d="M67.32 49.20 L67.23 50.93 L66.94 52.73 L66.48 54.59 L65.84 56.46 L65.03 58.31 L64.07 60.13 L62.98 61.86 L61.78 63.49 L60.48 64.98 L59.10 66.31 L57.68 67.46 L56.24 68.40 L54.79 69.13 L53.37 69.62 L51.99 69.87 L50.69 69.89 L49.49 69.65 L48.40 69.18 L47.44 68.47 L46.64 67.54 L45.99 66.41 L45.53 65.09 L45.25 63.62 L45.15 62.00 L45.25 60.27 L45.53 58.47 L45.99 56.61 L46.64 54.74 L47.44 52.89 L48.40 51.07 L49.49 49.34 L50.69 47.71 L51.99 46.22 L53.37 44.89 L54.79 43.74 L56.24 42.80 L57.68 42.07 L59.10 41.58 L60.48 41.33 L61.78 41.31 L62.98 41.55 L64.07 42.02 L65.03 42.73 L65.84 43.66 L66.48 44.79 L66.94 46.11 L67.23 47.58 Z" fill="#8C9CD2" stroke="#2747A8" stroke-width="4.4" stroke-linejoin="round"></path></g><path d="M29.22 32.00 L50.00 20.00 L70.78 32.00 L50.00 44.00 Z M32.68 49.20 L45.15 82.00 L20.21 67.60 Z M78.41 55.60 L78.31 57.33 L78.03 59.13 L77.56 60.99 L76.92 62.86 L76.11 64.71 L75.16 66.53 L74.07 68.26 L72.86 69.89 L71.56 71.38 L70.19 72.71 L68.77 73.86 L67.32 74.80 L65.87 75.53 L64.45 76.02 L63.08 76.27 L61.78 76.29 L60.57 76.05 L59.48 75.58 L58.53 74.87 L57.72 73.94 L57.08 72.81 L56.61 71.49 L56.33 70.02 L56.24 68.40 L56.33 66.67 L56.61 64.87 L57.08 63.01 L57.72 61.14 L58.53 59.29 L59.48 57.47 L60.57 55.74 L61.78 54.11 L63.08 52.62 L64.45 51.29 L65.87 50.14 L67.32 49.20 L68.77 48.47 L70.19 47.98 L71.56 47.73 L72.86 47.71 L74.07 47.95 L75.16 48.42 L76.11 49.13 L76.92 50.06 L77.56 51.19 L78.03 52.51 L78.31 53.98 Z" fill="none" stroke="#2747A8" stroke-width="3" stroke-linejoin="round"></path><path d="M50 12L84.64 32L84.64 72L50 92L15.36 72L15.36 32Z M15.36 32L50 52L84.64 32 M50 52L50 92" fill="none" stroke="#2747A8" stroke-width="5" stroke-linejoin="round"></path></svg>"""

NAV = [
    ("/", "홈", "home"),
    ("/about/", "미지안 소개", "about"),
    ("/blog/", "사례·블로그", "blog"),
    ("/contact/", "무료 진단·문의", "contact"),
    ("/admin/", "관리자", "admin"),
]


def header(current=""):
    links = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if key == current else ""}>{label}</a>'
        for href, label, key in NAV
    )
    return f"""<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/">
      {LOGO}
      <span class="brand-text">
        <strong>{SITE['name']}</strong>
        <span class="brand-en">{SITE['name_en']}</span>
      </span>
    </a>
    <nav class="site-nav">{links}</nav>
  </div>
</header>"""


def footer():
    return f"""<footer class="site-footer">
  <div class="wrap footer-inner">
    <div class="footer-brand">
      {LOGO}
      <div>
        <strong>{SITE['name']}</strong>
        <p>{SITE['slogan']}</p>
      </div>
    </div>
    <div class="footer-meta">
      <p><span class="label">대표</span> 서재원 건축사</p>
      <p><span class="label">전화</span> <a href="tel:{SITE['tel']}">{SITE['tel']}</a></p>
      <p><span class="label">소재지</span> {SITE['address']}</p>
      <p><span class="label">이메일</span> <a href="mailto:{SITE['email']}">{SITE['email']}</a></p>
      <p class="copy">&copy; {date.today().year} {SITE['name']}. All rights reserved.</p>
    </div>
  </div>
</footer>
<script src="/assets/js/site.js?v={JS_VER}" defer></script>
</body>
</html>
"""


def cover_thumb(post, eager=False):
    if post["cover"]:
        loading = "" if eager else ' loading="lazy"'
        return (f'<img src="/{post["cover"]}" alt="{esc(post["cover_alt"])}"'
                f'{loading} decoding="async" />')
    return '<div class="thumb-empty" aria-hidden="true"></div>'


def card(post):
    return f"""<article class="post-card" data-cat="{esc(post['category'])}">
  <a class="card-link" href="{post['href']}">
    <div class="card-thumb">{cover_thumb(post)}</div>
    <div class="card-body">
      <div class="card-meta">
        <span class="chip chip-{post['cat_key']}">{esc(post['category'])}</span>
        <time datetime="{post['date']}">{post['display_date']}</time>
      </div>
      <h3 class="card-title">{esc(post['title'])}</h3>
      <p class="card-summary">{esc(post['summary'])}</p>
      <span class="card-more">사례 읽기 <span aria-hidden="true">&rarr;</span></span>
    </div>
  </a>
</article>"""


def stats_grid(items):
    cells = "".join(
        f'<div class="stat"><div class="stat-value">{num}<span class="stat-unit">{unit}</span></div>'
        f'<div class="stat-label">{label}</div><div class="stat-note">{note}</div></div>'
        for num, unit, label, note in items
    )
    return f'<div class="stats">{cells}</div>'


def services_grid():
    cards = ""
    for num, name, items in SERVICES:
        lis = "".join(f"<li>{esc(x)}</li>" for x in items)
        cards += f"""<div class="service-card">
  <span class="service-num">{num}</span>
  <h3>{esc(name)}</h3>
  <ul>{lis}</ul>
</div>"""
    return f'<div class="services">{cards}</div>'


def cta_band(title="귀하의 건축물, 양성화가 가능한지 먼저 확인해 보세요.",
             text="도면·대장 검토만으로 가능성과 예상 비용의 큰 틀을 먼저 정리해 드립니다."):
    return f"""<section class="cta-band">
  <div class="wrap cta-inner">
    <div>
      <h2>{esc(title)}</h2>
      <p>{esc(text)}</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-primary" href="{SITE['diagnosis_url']}" target="_blank" rel="noopener">무료 진단 신청</a>
      <a class="btn btn-ghost" href="mailto:{SITE['email']}">이메일 문의</a>
    </div>
  </div>
</section>"""


def page_hero(eyebrow, title, lead):
    """내부 페이지 머리. 홈 첫 화면과 같은 rubric(점 + 영문 라벨)·큰 제목·리드를 쓴다."""
    return f"""<section class="page-hero"><div class="shell">
  <p class="rubric"><span class="dot"></span>{esc(eyebrow)}</p>
  <h1>{title}</h1>
  <p class="lead">{lead}</p>
</div></section>"""


# ---------------------------------------------------------------- 홈

SEARCH_BUTTON_HTML = (
    '<button class="head-search" id="search-open" type="button" aria-haspopup="dialog" '
    'aria-controls="search-panel" aria-label="기록 검색">'
    '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.6 15.6 21 21"/></svg>'
    '<span>검색</span></button>'
)
SEARCH_LINK_HTML = (
    '<a class="head-search" href="/blog/#find-record" aria-label="기록 검색">'
    '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.6 15.6 21 21"/></svg>'
    '<span>검색</span></a>'
)


def field_layout(body, home_path="", current="", notice="", home=False, subscribe=True):
    """메인·내부 페이지가 함께 쓰는 틀(머리·본문·구독 띠·푸터).

    home=True 이면 홈의 투명 머리글(표지 위)과 검색 버튼을 쓴다. 내부 페이지는
    흰 바탕 고정 머리글에 검색은 /blog/ 로 보낸다.
    """
    header = Template((ROOT / "content/field-header.html").read_text(encoding="utf-8"))
    footer = Template((ROOT / "content/field-footer.html").read_text(encoding="utf-8"))

    def mark(key):
        return ' aria-current="page"' if key == current else ""

    if home:
        head_class, head_attr = " is-over", ' data-transparent data-bg="#071d3a"'
        records_href, search_control = "#records", SEARCH_BUTTON_HTML
    else:
        head_class, head_attr = " is-solid", ""
        records_href, search_control = "/blog/", SEARCH_LINK_HTML

    header_html = header.substitute(
        home_path=home_path, notice=notice, head_class=head_class, head_attr=head_attr,
        records_href=records_href, search_control=search_control,
        blog_current=mark("blog"), practice_current=mark("practice"),
        about_current=mark("about"), contact_current=mark("contact"),
        records_current=mark("blog"), tel=esc(SITE["tel"]), email=esc(SITE["email"]),
    )
    footer_html = footer.substitute(
        email=esc(SITE["email"]), address=esc(SITE["address"]), tel=esc(SITE["tel"]),
        year=date.today().year, ui_ver=UI_JS_VER, home_path=home_path,
    )
    tail = subscribe_band() if subscribe else ""
    sub_script = (
        f'<script src="/assets/js/subscribe.js?v={asset_version(ROOT / "assets/js/subscribe.js")}" defer></script>'
        if subscribe_api() else ""
    )
    return header_html + body + tail + sub_script + footer_html + "</body></html>"


def thumb_for(post):
    if post["cover"]:
        return "/" + post["cover"]
    post_dir = ROOT / "assets/posts" / post["slug"]
    if post_dir.exists():
        for name in ("slide_01.jpg", "slide-01.jpg", "slide_01.png"):
            if (post_dir / name).exists():
                return f"/assets/posts/{post['slug']}/{name}"
        imgs = sorted(list(post_dir.glob("*.jpg")) + list(post_dir.glob("*.png")))
        if imgs:
            return f"/assets/posts/{post['slug']}/{imgs[0].name}"
    return None


def thumb_html(post, alt=None):
    src = thumb_for(post)
    if src:
        return f'<img src="{src}" alt="{esc(post.get("thumb_alt") or alt or post["title"])}" loading="lazy" decoding="async">'
    return (
        '<div class="thumb-fallback" aria-hidden="true">'
        f'<span>{esc(post["category"])}</span>'
        f'<strong>{esc(post["title"])}</strong>'
        '</div>'
    )


def record_card(post, topic, title, place, summary, badge, extra=False):
    """홈 '과거와 현재의 기록' 카드 한 장. extra 는 대분류를 골랐을 때만 드러나는 카드다(「전체」 기본 화면에는 숨김)."""
    extra_attr = ' data-extra="1" hidden' if extra else ""
    place_html = f'<p class="record-place">{esc(place)}</p>' if place else ""
    no_sub = post["no_sub"] if post["no_sub"] is not None else ""
    return f"""<article class="record-card" data-topic="{esc(topic)}" data-subtopic="{esc(post['sub_category'])}" data-no-all="{post['no_all']}" data-no-cat="{post['no_cat']}" data-no-sub="{no_sub}"{extra_attr}>
  <a class="record-link" href="{post['href']}">
    <div class="record-thumb">{thumb_html(post, title)}</div>
    <div class="record-body">
      <div class="record-meta"><span class="post-no" data-role="no">#{post['no_all']}</span><span class="record-topic">{esc(topic)}</span><span class="record-badge">{esc(badge)}</span></div>
      <h3 class="record-title">{esc(title)}</h3>
      {place_html}
      <p class="record-summary">{esc(summary)}</p>
    </div>
  </a>
</article>"""


SERVICE_PILLARS = [
    ("01", "위반건축물 양성화", "건축사 업무대행, 용도변경, 무료 사전진단.", "위반건축물 양성화", "w3"),
    ("02", "건축물 정기점검", "정기점검, 관리계획서 수립, 점검 AI.", "건축물 정기점검", "w3"),
    ("03", "해체·석면 설계·감리", "석면 해체·제거 설계, 해체·석면 감리, 해체계획서.", "해체·석면", "w2"),
    ("04", "설계·VE", "설계 VE, 시설개선 설계, 대가·법규·설계 제안.", "설계·실무", "w2"),
    ("05", "건축사의 AI", "피클·클로드·노션. AI를 사무소 일에 붙인 기록과 도구 탐구.", "AI·자동화", "w2"),
]

# 홈 아카이브 첫 화면에 보이는 카드 수(home.js 의 PAGE 와 맞춘다 — 모바일 8, 데스크톱 12)
HOME_PAGE_SIZE = 12


def page_home(posts):
    """홈(v3): 남색 듀오톤 표지 → 사명·숫자 3칸 → 주요 업무 5갈래 → 440편 기록 → 문의·구독 밴드."""
    counts = Counter(p["category"] for p in posts)
    total = len(posts)
    categories = list(dict.fromkeys(SITE["categories"][1:] + [p["category"] for p in posts]))
    entries = json.loads((ROOT / "content/home-notes.json").read_text(encoding="utf-8"))
    entries_by_slug = {e["slug"]: e for e in entries}
    by_slug = {post["slug"]: post for post in posts}

    # --- 상단 공지 띠: 가장 최근에 올린 기록
    latest = posts[0]
    notice = (
        '<div class="notice" id="notice" role="region" aria-label="새 기록 안내"><div class="wrap notice-in">'
        '<p class="notice-txt"><span class="notice-tag">NEW</span>'
        f'<a class="notice-link" href="{latest["href"]}">{esc(latest["title"])}</a></p>'
        '<button class="notice-close" id="notice-close" type="button" aria-label="공지 닫기"><span>닫기</span>'
        '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 3.5l9 9M12.5 3.5l-9 9"/></svg></button>'
        "</div></div>"
    )

    # --- 사명 + 숫자 3칸 (실제 글 수로 계산)
    stats = [
        (total, "현장·실무 기록"),
        (counts.get("건축물 정기점검", 0), "건축물 정기점검"),
        (counts.get("해체·석면", 0), "해체·석면 설계·감리"),
    ]
    stat_cards = "".join(
        f'<div class="stat" role="listitem"><p class="stat-n"><span class="stat-num">{n}</span>'
        f'<span class="stat-plus" aria-hidden="true">+</span></p><p class="stat-k">{esc(k)}</p></div>'
        for n, k in stats
    )
    note_order = [c for c in ["위반건축물 양성화", "설계·실무", "AI·자동화", "학술·연구 아카이브"] if c in categories]
    note_order += [c for c in categories if c not in note_order and c not in ("건축물 정기점검", "해체·석면")]
    short_name = {"위반건축물 양성화": "양성화"}
    today = date.today()
    stats_note = (
        " · ".join(f"{short_name.get(c, c)} {counts.get(c, 0)}" for c in note_order)
        + f"을 더해 공개 기록 {total}편({today.year}. {today.month}. {today.day}. 기준)입니다."
    )

    # --- 주요 업무 카드 5개: 누르면 그 분류로 아카이브가 걸러진다
    svc_cards = ""
    for no, name, desc, axis, w in SERVICE_PILLARS:
        svc_cards += (
            f'<li class="svc-cell svc-cell--{w}"><a class="svc-card" href="#records" data-axis="{esc(axis)}">'
            f'<span class="svc-no">{no}</span>'
            '<span class="svc-arrow" aria-hidden="true"><svg viewBox="0 0 20 20"><path d="M3.5 10h12M10.8 4.6 16.2 10l-5.4 5.4"/></svg></span>'
            f'<h3 class="svc-name">{esc(name)}</h3><p class="svc-desc">{esc(desc)}</p>'
            f'<span class="svc-count">기록 <b>{counts.get(axis, 0)}</b>편</span></a></li>'
        )

    # --- 분류 탭
    tabs_html = f'<button type="button" class="tab" data-topic="" aria-pressed="true">전체 <span class="tab-n">{total}</span></button>'
    for cat in categories:
        tabs_html += (
            f'<button type="button" class="tab" data-topic="{esc(cat)}" aria-pressed="false">'
            f'{esc(cat)} <span class="tab-n">{counts.get(cat, 0)}</span></button>'
        )

    # --- 기록 카드: 홈 대표 기록(home-notes.json)을 먼저, 나머지는 최신순
    records = []
    seen = set()

    def add_record(post, entry=None):
        title = (entry or {}).get("title") or post["title"]
        place = (entry or {}).get("place") or post["category"]
        summary = (entry or {}).get("finding") or post["summary"] or ""
        records.append({
            "post": post,
            "title": title,
            "place": place,
            "sum": summary,
            "img": thumb_for(post) or "",
            "alt": post["cover_alt"] or title,
            "no_sub": post["no_sub"] if post["no_sub"] is not None else "",
        })

    for e in entries:
        post = by_slug.get(e["slug"])
        if post is None or post["slug"] in seen:
            continue
        seen.add(post["slug"])
        add_record(post, entries_by_slug.get(post["slug"]))
    for post in posts:
        if post["slug"] in seen:
            continue
        seen.add(post["slug"])
        add_record(post)

    cards_html = []
    for i, r in enumerate(records):
        p = r["post"]
        hidden = " hidden" if i >= HOME_PAGE_SIZE else ""
        if r["img"]:
            media = (
                f'<img src="{esc(r["img"])}" alt="{esc(r["alt"])}" width="1600" height="1000" '
                f'loading="{"eager" if i < 3 else "lazy"}" decoding="async">'
            )
        else:
            media = (
                '<div class="thumb-fallback" aria-hidden="true">'
                f'<span>{esc(p["category"])}</span><strong>{esc(r["title"])}</strong></div>'
            )
        place_html = f'<p class="rec-place">{esc(r["place"])}</p>' if r["place"] and r["place"] != p["category"] else ""
        cards_html.append(
            f'<article class="rec" data-topic="{esc(p["category"])}" data-sub="{esc(p["sub_category"])}" '
            f'data-no-all="{p["no_all"]}" data-no-cat="{p["no_cat"]}" data-no-sub="{r["no_sub"]}" '
            f'data-title="{esc(r["title"])}" data-place="{esc(r["place"])}" data-sum="{esc(r["sum"])}" '
            f'data-img="{esc(r["img"])}" data-href="{esc(p["href"])}"{hidden}>'
            f'<a class="rec-link" href="{p["href"]}">'
            f'<div class="rec-media">{media}</div>'
            f'<div class="rec-body"><p class="rec-top"><span class="rec-cat">{esc(p["category"])}</span>'
            f'<span class="rec-no">#{p["no_all"]}</span></p>'
            f'<h3 class="rec-title">{esc(r["title"])}</h3>{place_html}</div></a></article>'
        )

    sub_form = subscribe_form_html("새 기록 받아보기", "새 글이 올라오는 날에만, 하루 한 번 묶어서 보내 드립니다.")
    body = Template((ROOT / "content/home.html").read_text(encoding="utf-8")).substitute(
        total=total,
        stat_cards=stat_cards,
        stats_note=esc(stats_note),
        svc_cards=svc_cards,
        tabs=tabs_html,
        records="\n".join(cards_html),
        extras=hanmunje_band() + ebook_cta(),
        tel=esc(SITE["tel"]),
        email=esc(SITE["email"]),
        address=esc(SITE["address"]),
        sub_form=sub_form,
        sub_tabs=sub_tabs_json(),
        home_js_ver=HOME_JS_VER,
    )
    intro = head(
        f"{SITE['name']} · 건축물 정기점검과 현장 기록", SITE["description"],
        SITE["url"] + "/", SITE["url"] + "/assets/field/factory-09.jpg",
        stylesheet="home.css",
    )
    (ROOT / "index.html").write_text(
        intro + field_layout(body, "", "", notice=notice, home=True, subscribe=False),
        encoding="utf-8",
    )


# ---------------------------------------------------------------- 사례·블로그 목록

def page_blog(posts):
    entries = json.loads((ROOT / "content/home-notes.json").read_text(encoding="utf-8"))
    titles = {e["slug"]: e["title"] for e in entries}
    categories = list(dict.fromkeys(SITE["categories"][1:] + [p["category"] for p in posts]))
    filters = '<button type="button" value="" aria-pressed="true">전체</button>' + "".join(
        f'<button type="button" value="{esc(c)}" aria-pressed="false">{esc(c)}</button>' for c in categories
    )
    groups = {"현장 사례·점검 자료": [], "사무소 작업 노트": [], "학술·연구 아카이브": []}
    for post in posts:
        category = post["category"]
        if category == AI_CATEGORY:
            group = "사무소 작업 노트"
        elif category == RESEARCH_CATEGORY:
            group = "학술·연구 아카이브"
        else:
            group = "현장 사례·점검 자료"
        title = titles.get(post["slug"], post["title"])
        keywords = " ".join([post["title"], post["summary"], *post["tags"]])
        no_sub = post["no_sub"] if post["no_sub"] is not None else ""
        groups[group].append(f"""<article class="library-item" data-category="{esc(category)}" data-subcat="{esc(post['sub_category'])}" data-no-all="{post['no_all']}" data-no-cat="{post['no_cat']}" data-no-sub="{no_sub}" data-keywords="{esc(keywords)}">
  <a href="{post['href']}">
    <div class="library-thumb">{thumb_html(post, title)}</div>
    <div class="library-info">
      <div class="library-meta"><span class="post-no" data-role="no">#{post['no_all']}</span><span class="meta">{esc(category)}</span><time datetime="{post['date']}">{post['display_date']}</time></div>
      <strong>{esc(title)}</strong>
      <p class="library-summary">{esc(post['summary'])}</p>
    </div>
  </a></article>""")
    sections = "".join(
        f'<section class="library-group"><h2>{label}</h2><div class="library-list">{"".join(rows)}</div></section>'
        for label, rows in groups.items() if rows
    )
    body = Template((ROOT / "content/library.html").read_text(encoding="utf-8")).substitute(
        filters=filters, sub_filters=sub_filters_html(), sub_tabs=sub_tabs_json(), total=len(posts), groups=sections,
    )
    intro = head(
        f"사례와 작업 노트 | {SITE['name']}", SITE["description"], SITE["url"] + "/blog/",
        stylesheet="home.css",
    )
    target = ROOT / "blog/index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(intro + field_layout(body, "/", "blog"), encoding="utf-8")




# ---------------------------------------------------------------- 미지안 소개

TIMELINE = [
    ("2020", ["3월 사무소 개설신고", "정기점검 첫 수행", "석면 감리 착수", "최우수상 · 이사장상"]),
    ("2021", ["해체공사 감리 착수", "성남시 건축사 업무 대행", "수리초 설계공모 공동수급"]),
    ("2022", ["VE 검토 첫 수행", "석면감리인 평가 '양호'", "학교 석면 설계 확대"]),
    ("2023", ["최우수상 · 국토교통부 장관상", "학교 시설개선 설계"]),
    ("2024", ["정기점검 연 40건", "석면감리인 공모전 장려"]),
    ("2025", ["경기도 허가권자 지정 공사감리자 명부 등재", "최우수상 · 국토교통부 장관상"]),
    ("2026", ["LH 피해주택 위반건축물 양성화", "AI 점검 체계 구축", "논문·BF 연구 아카이브 공개", "최우수상 · 국토교통부 장관상"]),
]

AWARDS = [
    ("2020.12", "우수 건축물관리점검기관 경진대회 최우수상", "한국시설안전공단 이사장 (현 국토안전관리원)"),
    ("2022.12", "석면해체작업 감리인 평가 '양호'", "한국환경공단"),
    ("2023.11", "우수 건축물관리점검기관 경진대회 최우수상", "국토교통부 장관"),
    ("2024.12", "석면해체작업 감리인 발전방향 공모전 장려", "한국환경공단"),
    ("2025.12", "건축물관리제도 이행 우수기관 경진대회 최우수(기술향상)", "국토교통부 장관"),
    ("2026", "건축물관리제도 이행 우수기관 경진대회 최우수상", "국토교통부 장관"),
]

# 미지안 친구들 — 소개 페이지 캐릭터 섹션 (2027-01-01 동물 9명 · 2안)
# (파일 이름, 이름, 동물 · 직함, 성격, 하는 일, 한마디, 그림 설명)
# 공개 페이지에는 직원 실명을 넣지 않는다 — 직함만 쓴다.
FRIENDS = [
    ("01-miji", "미지", "토끼 · 대표 건축사",
     "새 아이디어가 떠오르면 끝까지 파고듭니다. 원칙은 지키고, 재미있는 일은 놓치지 않습니다.",
     "전체 방향을 잡고 아홉 친구의 일을 나눕니다.",
     "“한번 해 보자.”",
     "라일락색 목도리를 하고 도면 두루마리를 든 크림빛 토끼 미지"),
    ("02-poni", "포니", "조랑말 · 실장",
     "가만히 있기보다 먼저 나가서 확인하는 행동파입니다.",
     "현장을 뛰며 도면과 실제가 맞는지 줄자로 직접 잽니다.",
     "“제가 먼저 가 볼게요!”",
     "노란 안전조끼를 입고 줄자를 든 갈색 조랑말 포니"),
    ("03-sori", "혜리", "아기 소 · 과장",
     "꼼꼼하고 차분합니다. 복잡한 일도 순서대로 정리합니다.",
     "서류와 일정을 챙기고 빠진 곳을 찾아냅니다.",
     "“잠깐요, 순서대로 합시다.”",
     "클립보드와 펜을 든 점박이 아기 소 혜리"),
    ("04-dami", "희야", "닭 · 대리",
     "작지만 빈틈없는 숫자 감각을 가졌습니다.",
     "계약서와 세금계산서, 비용 내역을 맞춥니다.",
     "“그럼 이거 먼저 맞춰 둘게요.”",
     "계산기를 든 크림빛 닭 희야"),
    ("05-moa", "피크", "다람쥐 · 비서",
     "밝고 부지런합니다. 시키기 전에 먼저 할 일을 적습니다.",
     "메일과 일정, 마감, 자잘한 확인 일을 미리 챙깁니다.",
     "“제가 할게요!”",
     "메모지와 연필을 든 다람쥐 피크, 라일락색 목도리를 하고 있다"),
    ("06-geuri", "므즈", "비버 · 디자이너·기록자",
     "말한 것을 눈앞의 결과물로 바로 만들어 옵니다.",
     "카드와 영상, 그림을 만들고 작업 기록을 남깁니다.",
     "“만들어 볼게요.”",
     "파란 베레모와 앞치마를 하고 팔레트와 태블릿을 든 비버 므즈"),
    ("07-piti", "지우", "올빼미 · 연구·검토 담당",
     "근거를 소중히 여깁니다. 모르는 것은 모른다고 솔직히 말합니다.",
     "자료와 기준을 찾아 함께 읽고 놓친 부분을 살핍니다.",
     "“우리 함께 답을 찾아볼까요?”",
     "보라색 목도리를 하고 돋보기와 도면 두루마리를 든 올빼미 지우"),
    ("08-yeoul", "여울", "수달 · 자문역",
     "호기심이 많고 꼼꼼합니다. 그럴듯해 보여도 한 번 더 재 봅니다.",
     "근거를 조약돌처럼 모아 두고, 판단의 반대편을 짚어 줍니다.",
     "“여기까지는 확인했고, 여기부터는 더 봐야 합니다.”",
     "다림추와 조약돌 주머니를 멘 수달 여울"),
    ("09-mina", "미나", "별빛 여우 · 일러스트레이터",
     "호기심이 많고 그림 감각이 뛰어납니다.",
     "복잡한 내용을 한눈에 보는 슬라이드와 그림으로 바꿉니다.",
     "“이걸 한 장의 그림으로 보여 드릴까요?”",
     "별무늬 목도리를 하고 펜과 그림 카드를 든 별빛 여우 미나"),
]


def page_about(posts):
    meaning = [
        ("美", "아름다울 미", "오래 보아도 좋은 건축, 도시에 어울리는 건축"),
        ("知", "알 지", "법과 현장을 아는 전문성, 미리 살피는 점검"),
        ("安", "편안할 안", "쓰는 사람이 편안한 기능, 누구나 쓰기 쉬운 공간"),
    ]
    meaning_html = "".join(
        f'<div class="meaning-card"><span class="meaning-hanja">{h}</span>'
        f'<h3>{esc(s)}</h3><p>{esc(d)}</p></div>'
        for h, s, d in meaning
    )

    timeline_html = "".join(
        f'<div class="tl-item"><div class="tl-year">{y}</div><ul>'
        + "".join(f"<li>{esc(x)}</li>" for x in items)
        + "</ul></div>"
        for y, items in TIMELINE
    )

    award_rows = "".join(
        f"<tr><td class=\"mono\">{when}</td><td>{esc(what)}</td><td>{esc(who)}</td></tr>"
        for when, what, who in AWARDS
    )

    counts = Counter(p["category"] for p in posts)
    field_rows = "".join(
        f'<div><dt>{esc(name)}</dt><dd>{esc(desc)}'
        f'<a class="field-link" href="/blog/?cat={quote(name)}">기록 {counts.get(name, 0)}편 보기 '
        f'<span aria-hidden="true">↗</span></a></dd></div>'
        for name, desc in FIELDS
    )
    field_names = " · ".join(name for name, _ in FIELDS)

    def friend_card(item):
        slug, name, role, nature, work, quote, alt = item
        return (
            f'<li class="friend-card">'
            f'<img class="friend-sheet" src="/assets/friends/{slug}.jpg?v=270101a" width="800" height="800" '
            f'alt="{esc(alt)}" loading="lazy" decoding="async">'
            f'<div class="friend-body">'
            f'<div class="friend-head"><h3 class="friend-name">{esc(name)}</h3></div>'
            f'<p class="friend-role">{esc(role)}</p>'
            f'<dl class="friend-facts">'
            f'<div><dt>성격</dt><dd>{esc(nature)}</dd></div>'
            f'<div><dt>하는 일</dt><dd>{esc(work)}</dd></div>'
            f'<div><dt>한마디</dt><dd>{esc(quote)}</dd></div>'
            f'</dl>'
            f'</div></li>'
        )

    friend_cards = "".join(friend_card(item) for item in FRIENDS)
    friends_html = f"""<section class="band friends-band" aria-labelledby="friends-title"><div class="shell section">
  <div class="section-head"><div>
    <h2 id="friends-title">미지안 친구들</h2>
    <p>도면을 그리고, 현장을 뛰고, 꼼꼼하게 검토하는 아홉 친구입니다.</p>
  </div></div>
  <p class="friends-intro">미지안 건축사사무소의 식구들을 닮은 아홉 친구가 있습니다. 도면을 그리고, 현장을 뛰고, 하나하나 검토하고, 그림으로 설명합니다. 오늘도 미지안에서 일하고 있습니다.</p>
  <figure class="friends-lineup">
    <img src="/assets/friends/lineup.jpg?v=270101a" width="1344" height="756" alt="미지안 친구들 아홉 명이 나란히 선 모습 — 토끼 미지, 조랑말 포니, 아기 소 혜리, 닭 희야, 다람쥐 피크, 비버 므즈, 올빼미 지우, 수달 여울, 별빛 여우 미나" loading="lazy" decoding="async">
    <figcaption>왼쪽부터 미지 · 포니 · 혜리 · 희야 · 피크 · 므즈 · 지우 · 여울 · 미나</figcaption>
  </figure>
  <ul class="friends-grid">{friend_cards}</ul>
  <p class="friends-note">왼쪽부터 미지 · 포니 · 혜리 · 희야 · 피크 · 므즈 · 지우 · 여울 · 미나 — 미지안에서 함께 일하는 아홉 친구입니다.</p>
</div></section>

"""

    body = page_hero(
        "About Migian",
        "원칙으로 짓고, 공정하게 지킵니다",
        "미지안(美知安)은 아름다움과 앎, 그리고 편안함을 담은 이름입니다. "
        "2020년 3월 문을 연 뒤 건축물의 안전과 가치를 지키는 일에서 AI 에이전트 활용까지 여섯 분야의 일을 해 왔습니다.",
    ) + "<main>" + f"""
<section class="band"><div class="shell">
  <div class="letter">
    <div class="letter-side">
      <p class="rubric">인사말</p>
      <h2>원칙을 지키고<br />공정하게 살핍니다</h2>
      <span class="rule-short"></span>
    </div>
    <div class="letter-body">
      <p class="letter-lead">안녕하세요. 미지안 건축사사무소 대표 건축사 서재원입니다.</p>
      <p>미지안(美知安)의 세 글자에는 저의 일 기준이 담겨 있습니다.
        <strong>美</strong>는 오래 보아도 좋은 건축, <strong>知</strong>는 법과 현장을 아는 전문성,
        <strong>安</strong>은 쓰는 사람이 편안한 공간입니다. 이름에 담은 이 뜻을 매년의 현장에서
        다시 확인하며 일해 왔습니다.</p>
      <p>반칙하지 않고, 원칙을 지키고, 공정하게 일하는 것. 2020년 3월 문을 연 뒤로 건축물 정기점검과
        관리계획서, 위반건축물 양성화, 해체계획서, 해체공사 감리와 석면 감리, 석면 설계, 설계 VE까지
        건축물의 생애를 따라 일해 왔습니다.</p>
      <p>2025년부터는 점검·검토 업무에 AI를 붙이는 일을 해 왔고, 그렇게 남긴 판단과 실수를 가리지 않고
        이 사이트의 <strong>AI·자동화</strong>, <strong>학술·연구 아카이브</strong>에 기록으로
        쌓고 있습니다. 도구는 바뀌어도 기준은 그대로입니다.</p>
      <p>맡겨 주신 건물 하나하나를 내 가족이 쓰는 건물처럼 정직하고 꼼꼼하게 살피겠습니다.
        작은 의문도 편하게 문의해 주시기 바랍니다.</p>
      <p class="letter-sign">미지안건축사사무소 대표 건축사 <strong>서재원</strong></p>
    </div>
  </div>
</div></section>

<section class="shell section">
  <div class="section-head"><div>
    <h2>이름의 의미</h2>
    <p>美知安, 건축의 세 가지 요소를 담았습니다.</p>
  </div></div>
  <div class="meaning-grid">{meaning_html}</div>
  <div class="meaning-notes">
    <p><strong>미지(未知)</strong> · 아무도 가지 않은 길을 먼저 엽니다</p>
    <p><strong>원칙(原則)</strong> · 반칙 없이, 공정하게 살핍니다</p>
  </div>
</section>

{friends_html}
<section class="band"><div class="shell section">
  <div class="section-head"><div>
    <h2>숫자로 보는 미지안</h2>
    <p>2020년 3월부터 2026년 10월까지 수행(착수) 기준입니다.</p>
  </div></div>
  {stats_grid(STATS)}
</div></section>

<section class="shell section">
  <div class="section-head"><div>
    <h2>연혁</h2>
    <p>2020년부터 한 해씩 넓혀 온 길입니다.</p>
  </div></div>
  <div class="timeline">{timeline_html}</div>
</section>

<section class="band"><div class="shell section">
  <div class="section-head"><div>
    <h2>수상 · 평가</h2>
    <p>건축물관리 경진대회 최우수상 4회를 포함한 외부 기관의 평가입니다.</p>
  </div></div>
  <div class="table-wrap">
    <table class="info-table">
      <thead><tr><th>시기</th><th>내용</th><th>수여·주관</th></tr></thead>
      <tbody>{award_rows}</tbody>
    </table>
  </div>
</div></section>

<section class="shell section">
  <div class="section-head"><div>
    <h2>사업 영역</h2>
    <p>홈에서 안내하는 여섯 분야를 그대로 모았습니다. 분야의 이름을 누르시면 그 분야의 기록으로 이동하실 수 있습니다.</p>
  </div></div>
  <dl class="field-list">{field_rows}</dl>
</section>

<section class="band"><div class="shell section">
  <div class="section-head"><div>
    <h2>사무소 개요</h2>
    <p>방문 상담은 사전에 전화나 이메일로 시간을 정해 주시기 바랍니다.</p>
  </div></div>
  <div class="table-wrap">
    <table class="info-table info-table-2col">
      <tbody>
        <tr><th>상호</th><td>{SITE['name']} ({SITE['name_en']})</td></tr>
        <tr><th>대표</th><td>건축사 서재원</td></tr>
        <tr><th>개설신고</th><td>{SITE['founded']} (건축사사무소 개설신고)</td></tr>
        <tr><th>사업자등록번호</th><td>{SITE['biz_no']}</td></tr>
        <tr><th>소재지</th><td>{SITE['address']}</td></tr>
        <tr><th>주요 업무</th><td>{esc(field_names)}</td></tr>
        <tr><th>대표전화</th><td><a href="tel:{SITE['tel']}">{SITE['tel']}</a></td></tr>
        <tr><th>팩스</th><td>{SITE['fax']}</td></tr>
        <tr><th>이메일</th><td><a href="mailto:{SITE['email']}">{SITE['email']}</a></td></tr>
      </tbody>
    </table>
  </div>
</div></section>

{contact_band()}
</main>
"""

    target = ROOT / "about" / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        head(
            f"미지안 소개 | {SITE['name']}",
            "원칙으로 짓고 공정하게 지킵니다. 미지안건축사사무소의 이름 뜻, 인사말, 연혁, "
            "건축물관리 경진대회 최우수상 4회와 여섯 분야의 실적을 소개합니다.",
            SITE["url"] + "/about/",
            SITE["url"] + "/assets/og-about.jpg",
            stylesheet="home.css",
        ) + field_layout(body, "/", "about"),
        encoding="utf-8",
    )


# ---------------------------------------------------------------- 무료 진단·문의

def page_contact(posts):
    steps = [
        ("01", "문의", "무료 진단 신청 링크나 이메일, 전화로 건축물 정보를 알려 주시기 바란다."),
        ("02", "자료 검토", "건축물대장·도면·이행강제금 내역 등 기초 자료를 확인한다."),
        ("03", "사전검토 의견", "가능성, 예상 절차, 비용의 큰 틀을 정리해 드린다."),
        ("04", "관할청 협의", "필요한 경우 관할 행정청 사전협의로 방향을 확정한다."),
    ]
    steps_html = "".join(
        f'<div class="step"><span class="step-num">{n}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>'
        for n, t, d in steps
    )

    prep = [
        "건축물대장(표제부·전유부)과 토지이용계획확인서",
        "원 건축허가·사용승인 도면 (가능하면 CAD 포함)",
        "이행강제금 고지서·납부내역 등 과거 부과 기록",
        "현재 실내·증축부 현황 사진",
        "소유권 및 공동주택 공용부분 관련 자료",
    ]
    prep_html = "".join(f"<li>{esc(x)}</li>" for x in prep)
    field_rows = "".join(
        f"<div><dt>{esc(name)}</dt><dd>{esc(desc)}</dd></div>" for name, desc in FIELDS
    )

    body = page_hero(
        "Free diagnosis",
        "무료 진단·문의",
        "위반건축물 양성화부터 정기점검, 해체계획서와 감리, VE, AI 업무까지 — 지금 상태에서 무엇이 "
        "가능한가. 먼저 확인해 드린다. 도면과 건축물대장만 있어도 방향을 가늠할 수 있다.",
    ) + "<main>" + f"""
<section class="band"><div class="shell section">
  <div class="contact-grid">
    <a class="contact-card contact-card-main" href="{SITE['diagnosis_url']}" target="_blank" rel="noopener">
      <p class="rubric"><span class="dot"></span>무료 진단 신청</p>
      <h2>위반건축물 양성화<br />무료 진단 신청하기</h2>
      <p>건축물 정보와 궁금한 점을 남겨 주시면 검토 후 연락드린다.</p>
      <span class="primary">신청 페이지로 이동 <i aria-hidden="true">↗</i></span>
    </a>
    <div class="contact-side">
      <div class="contact-card">
        <p class="rubric">전화</p>
        <h3><a href="tel:{SITE['tel']}">{SITE['tel']}</a></h3>
        <p>평일 09:00~18:00. 통화가 어려우면 문자나 이메일로 남겨 주시기 바란다.</p>
      </div>
      <div class="contact-card">
        <p class="rubric">이메일</p>
        <h3><a href="mailto:{SITE['email']}">{SITE['email']}</a></h3>
        <p>자료를 첨부해 보내 주시면 더 정확하게 검토할 수 있다.</p>
      </div>
      <div class="contact-card">
        <p class="rubric">사무소</p>
        <h3>{SITE['address_short']}</h3>
        <p>방문 상담은 사전에 전화나 이메일로 시간을 정해 주시기 바란다.</p>
      </div>
    </div>
  </div>
</div></section>

<section class="shell section">
  <div class="section-head"><div>
    <h2>이렇게 진행됩니다</h2>
    <p>문의부터 사전검토 의견까지, 보통 자료가 갖춰지면 일주일 안에 정리해 드린다.</p>
  </div></div>
  <div class="steps">{steps_html}</div>
</section>

<section class="band"><div class="shell section">
  <div class="section-head"><div>
    <h2>미리 준비해 주시면 좋은 자료</h2>
    <p>모두 없어도 괜찮다. 있는 것부터 확인한다.</p>
  </div></div>
  <ul class="prep-list">{prep_html}</ul>
  <div class="table-wrap" style="margin-top:32px">
    <table class="info-table info-table-2col">
      <tbody>
        <tr><th>상호</th><td>{SITE['name']} ({SITE['name_en']})</td></tr>
        <tr><th>대표</th><td>건축사 서재원</td></tr>
        <tr><th>소재지</th><td>{SITE['address']}</td></tr>
        <tr><th>대표전화</th><td><a href="tel:{SITE['tel']}">{SITE['tel']}</a></td></tr>
        <tr><th>팩스</th><td>{SITE['fax']}</td></tr>
        <tr><th>이메일</th><td><a href="mailto:{SITE['email']}">{SITE['email']}</a></td></tr>
        <tr><th>업무 시간</th><td>평일 09:00~18:00 (토·일·공휴일 휴무)</td></tr>
      </tbody>
    </table>
  </div>
</div></section>

<section class="shell section">
  <div class="section-head"><div>
    <h2>이런 일을 합니다</h2>
    <p>홈의 여섯 분야다. 해당되는 일이 있으면 편하게 문의해 주시기 바란다.</p>
  </div></div>
  <dl class="field-list">{field_rows}</dl>
</section>

{contact_band()}
</main>
"""

    target = ROOT / "contact" / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        head(
            f"무료 진단·문의 | {SITE['name']}",
            "위반건축물 양성화 무료 진단 신청과 상담 안내. 대표전화 "
            + SITE['tel'] + ", 이메일 " + SITE['email'] + " 로 문의하실 수 있습니다.",
            SITE["url"] + "/contact/",
            stylesheet="home.css",
        ) + field_layout(body, "/", "contact"),
        encoding="utf-8",
    )


# ---------------------------------------------------------------- 글 상세

def with_toc(body_html):
    """글 본문 h2 에 목차용 앵커(id)를 달고, 목차 항목 목록을 돌려준다."""
    headings = []

    def repl(match):
        inner = match.group(1)
        label = re.sub(r"<[^>]+>", "", inner).strip()
        hid = f"sec{len(headings) + 1}"
        headings.append((hid, label))
        return f'<h2 id="{hid}">{inner}</h2>'

    return re.sub(r"<h2>(.*?)</h2>", repl, body_html, flags=re.S), headings


def toc_html(headings):
    """소제목이 세 개 이상일 때만 목차를 붙인다(짧은 글에는 방해가 된다)."""
    if len(headings) < 3:
        return ""
    links = "".join(f'<li><a href="#{hid}">{label}</a></li>' for hid, label in headings)
    return (
        '<nav class="post-toc" aria-label="이 글의 목차">'
        "<p>이 글의 목차</p>"
        f"<ol>{links}</ol>"
        "</nav>"
    )


def page_posts(posts):
    ordered = sorted(posts, key=post_sort_key, reverse=True)
    # 이전/다음 글: 날짜 오름차순, 같은 날짜는 order 오름차순(①→②)으로 이어 붙인다.
    # 목록은 최신 날짜가 위로 오므로, 같은 날짜 안에서는 목록을 내려가는 순서가 곧 읽는 순서다.
    chrono = sorted(posts, key=lambda p: (p["date"], p["order"]))
    position = {p["slug"]: i for i, p in enumerate(chrono)}

    for post in ordered:
        idx = position[post["slug"]]
        prev_post = chrono[idx - 1] if idx > 0 else None
        next_post = chrono[idx + 1] if idx + 1 < len(chrono) else None

        def nav_item(p, label, arrow):
            if not p:
                return '<span class="postnav-item is-empty"></span>'
            is_next = label == '다음 글'
            icon = f'<span class="postnav-arrow" aria-hidden="true">{arrow}</span>'
            text = (f'<span class="postnav-text"><span class="postnav-label">{label}</span>'
                    f'<span class="postnav-title">{esc(p["title"])}</span></span>')
            return (f'<a class="postnav-item {"is-next" if is_next else "is-prev"}" href="{p["href"]}">'
                    + (text + icon if is_next else icon + text) + '</a>')

        tags = "".join(f'<span class="tag">#{esc(t)}</span>' for t in post["tags"])
        if post["supplement"]:
            # 본문과 자료를 나누되, 종전 목차 주소(#sec1 등)는 자료의 같은 항목을 가리킨다.
            notes, sections = with_toc(post["supplement"])
            headings = []
            # supplement_open 을 켠 글은 접지 않고 그림과 설명을 그대로 펼친다.
            body_html = (
                post["html"] + "<hr />" + toc_html(sections) + notes
            ) if post["supplement_open"] else (
                post["html"]
                + '<hr /><details class="post-supplement">'
                + '<summary style="cursor:pointer;padding:.8em 0;font-weight:700">'
                + esc(post["supplement_title"]) + '</summary>'
                + toc_html(sections) + notes + '</details>'
            )
        else:
            body_html, headings = with_toc(post["html"])

        # 차례 페이지가 있는 글은 위아래에서 그 차례로 돌아간다. 노션 연재는 /notion/, 나머지는 분야별 차례다.
        hub = next((h for h in HUBS if h["category"] == post["category"]), None)
        hub_link = (
            (NOTION_URL, "노션 33편 차례") if notion_no(post)
            else (hub["url"], hub["name"] + " 차례") if hub else None
        )
        back_url, back_label = hub_link or ("/blog/", "사례·작업 노트")
        back_link = f'<a class="back-link" href="{back_url}"><span aria-hidden="true">&larr;</span> {back_label}</a>'
        series_link = (
            f'      <p><a class="ghost" href="{back_url}">{back_label} 보기 <span aria-hidden="true">&rarr;</span></a></p>\n'
            if hub_link else ""
        )

        # 3단 게시글 번호(A안): 전체 · 대분류 · 세부 분야.
        no_parts = [f'<span>전체 <b>#{post["no_all"]}</b></span>',
                    f'<span>{esc(post["category"])} <b>#{post["no_cat"]}</b></span>']
        if post["sub_category"] and post["no_sub"] is not None:
            no_parts.append(f'<span>{esc(post["sub_category"])} <b>#{post["no_sub"]}</b></span>')
        post_nos = '<p class="post-nos">' + '<span class="sep" aria-hidden="true">·</span>'.join(no_parts) + '</p>'

        body = f"""
<main class="post-main">
  <article class="post-article">
    <header class="post-head"><div class="shell">
      {back_link}
      <p class="rubric"><span class="dot"></span>{esc(post['category'])}<span class="slash">/</span><time datetime="{post['date']}">{esc(post['display_date'])}</time></p>
      <h1 class="post-title">{esc(post['title'])}</h1>
      {f'<p class="post-summary">{esc(post["summary"])}</p>' if post['show_summary'] else ''}
      <p class="post-meta"><span>약 {post['read_time']}분</span><span>{SITE['name']}</span></p>
      {post_nos}
    </div></header>

    <div class="post-wrap">
      {toc_html(headings)}
      <div class="post-body">
        {body_html}
      </div>
{series_link}      <nav class="post-nav" aria-label="다른 글">
        {nav_item(prev_post, '이전 글', '&larr;')}
        {nav_item(next_post, '다음 글', '&rarr;')}
      </nav>
      {f'<div class="post-tags">{tags}</div>' if tags else ''}
      {post_widget(post)}
      {post_comments(post)}
      <p class="disclaimer">
        {post['disclaimer'].format(d=post['display_date'])}
      </p>
      {ebook_cta()}
    </div>
  </article>
</main>
<script>try{{localStorage.setItem('mijian_interest_cat',{json.dumps(post['category'], ensure_ascii=False)});}}catch(_){{}}</script>
<script src="/assets/js/site.js?v={JS_VER}" defer></script>
"""

        if post["supplement"]:
            body = body.replace("\n      \n", "\n\n")
        target = ROOT / "posts" / post["slug"] / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            head(
                f"{post['title']} | {SITE['name']}",
                post["summary"] or SITE["description"],
                post["url"],
                (SITE["url"] + "/" + post["cover"]) if post["cover"] else None,
                stylesheet="home.css",
            ) + field_layout(body, "/", "blog"),
            encoding="utf-8",
        )


# ---------------------------------------------------------------- 노션 33편 차례 (/notion/)

NOTION_URL = "/notion/"
NOTION_SLUG = re.compile(r"^notion-(plus-)?(\d\d)-")
# (앵커, 이름, 첫 편, 끝 편, 한 줄 소개)
NOTION_PARTS = [
    ("part-1", "초급", 1, 4, "노션을 처음 켜고 페이지를 만든다"),
    ("part-2", "중급", 5, 8, "일정과 기록을 표에 적는다"),
    ("part-3", "고급", 9, 11, "매일 열어 볼 화면을 만든다"),
    ("part-4", "활용", 12, 14, "AI와 달력을 노션에 잇는다"),
    ("part-5", "심화", 15, 17, "프로젝트와 회의, 견적을 적는다"),
    ("part-6", "응용", 18, 20, "양식을 복사하고 남에게 보여 준다"),
]


def notion_no(post):
    """연재 글이면 (플러스인가, 편 번호), 아니면 None."""
    m = NOTION_SLUG.match(post["slug"])
    return (bool(m[1]), int(m[2])) if m else None


def page_notion(posts):
    """본편 20편과 플러스 13편을 편 번호 순서로 모은 차례. 제목과 그림은 글에서 가져온다."""
    series = {notion_no(p): p for p in posts if notion_no(p)}
    main_nos = sorted(n for plus, n in series if not plus)
    plus_nos = sorted(n for plus, n in series if plus)
    covered = [n for _, _, a, b, _ in NOTION_PARTS for n in range(a, b + 1)]
    if main_nos != covered:
        raise SystemExit(f"노션 차례: 본편 번호가 6부와 맞지 않습니다. {main_nos}")

    def row(plus, n):
        p = series[(plus, n)]
        title = p["title"].split(" — ", 1)[-1]
        topic = re.sub(r"^건축사의 노션( 플러스)? [①-⑳]( —)? ", "", p.get("thumb_alt") or "")
        small = f"assets/notion-hub/{p['slug']}.webp"
        src = "/" + small if (ROOT / small).exists() else thumb_for(p)
        return (
            f'<li><a href="{p["href"]}"><span class="nh-no">{n}</span>'
            f'<img src="{src}" alt="" width="400" height="250" loading="lazy" decoding="async">'
            f'<span><strong>{esc(title)}</strong><span class="nh-topic">{esc(topic)}</span></span></a></li>'
        )

    def part(anchor, name, note, plus, nos):
        return (
            f'<section class="nh-part" id="{anchor}"><div class="nh-part-head"><h2>{name}</h2><p>{note}</p></div>'
            f'<ol class="nh-list">{"".join(row(plus, n) for n in nos)}</ol></section>'
        )

    total = len(main_nos) + len(plus_nos)
    plus_note = "내가 노션을 쓰며 남긴 기록을 하나씩 열어 본다"
    maps = "".join(
        f'<li><a href="#{k}"><strong>{name}</strong><span>{a}~{b}편. {note}</span></a></li>'
        for k, name, a, b, note in NOTION_PARTS
    ) + f'<li><a href="#plus"><strong>플러스</strong><span>1~{plus_nos[-1]}편. {plus_note}</span></a></li>'
    sections = "".join(
        part(k, name, note, False, range(a, b + 1)) for k, name, a, b, note in NOTION_PARTS
    ) + part("plus", "플러스", plus_note, True, plus_nos)
    body = f"""
<main class="post-main">
  <header class="nh-hero"><div class="shell">
    <a class="back-link" href="/blog/"><span aria-hidden="true">&larr;</span> 사례·작업 노트</a>
    <h1>건축사의 노션 {total}편</h1>
    <p class="nh-lead">건축사사무소에서 노션을 쓰는 법을 차례로 적었다. 본편이 {len(main_nos)}편이고 플러스가 {len(plus_nos)}편이다. 처음이라면 1편부터 읽는다. 찾는 것이 있으면 아래에서 고른다.</p>
    <div class="nh-actions">
      <a class="primary" href="{series[(False, 1)]['href']}">1편부터 읽기 <i aria-hidden="true">&rarr;</i></a>
      <a class="ghost" href="#plus">플러스 {len(plus_nos)}편 보기</a>
    </div>
  </div></header>
  <nav class="nh-map" aria-labelledby="nh-map-title"><div class="shell">
    <h2 id="nh-map-title">무엇부터 볼까</h2>
    <ul>{maps}</ul>
  </div></nav>
  <div class="shell">{sections}</div>
</main>
"""
    css = f'<link rel="stylesheet" href="/assets/css/notion.css?v={asset_version(ROOT / "assets/css/notion.css")}" />\n</head>'
    intro = head(
        f"건축사의 노션 {total}편 차례 | {SITE['name']}",
        f"건축사사무소에서 노션을 쓰는 법 {total}편을 1편부터 차례로 모았다. 본편 {len(main_nos)}편과 플러스 {len(plus_nos)}편이다.",
        SITE["url"] + NOTION_URL,
        f"{SITE['url']}/{series[(False, 1)]['cover']}",
        stylesheet="home.css",
    ).replace("</head>", css, 1)
    target = ROOT / "notion/index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(intro + field_layout(body, "/", "blog"), encoding="utf-8")


# ---------------------------------------------------------------- 분야별 차례 (/inspection/ · /ai/)
# 묶음과 순서는 content/hubs.json 에 적는다. 새 글이 묶음에 없으면 맨 끝 '새로 올린 글'에 저절로 들어간다.

HUBS = json.loads((ROOT / "content/hubs.json").read_text(encoding="utf-8"))
HUB_NO = re.compile(r"#(\d+)\]|[①-⑳㉑-㉟㊱-㊿]")


def hub_no(title):
    """제목 앞머리의 편 번호(#01, ①, ㉑ …). 없으면 None."""
    m = HUB_NO.search(re.split(r"(?<=\]) ", title)[0] if title.startswith("[") else title[:1])
    if not m:
        return None
    return int(m[1]) if m[1] else int(unicodedata.numeric(m[0]))


def hub_groups(hub, posts):
    """hubs.json 의 묶음마다 글을 순서대로 담는다. 한 글은 한 묶음에만 들어간다."""
    left = {p["slug"]: p for p in posts if p["category"] == hub["category"]}
    notion = [left.pop(p["slug"]) for p in posts if p["slug"] in left and notion_no(p)]
    title_of = lambda p: p["title"].strip('"')
    groups = []
    for part in hub["parts"]:
        if part.get("notion"):
            groups.append((part, notion))
            continue
        rows = [left.pop(s) for s in part.get("slugs", []) if s in left]
        if "prefix" in part:
            rows += [left.pop(s) for s in sorted(s for s in left if s.startswith(part["prefix"]))]
        if "numbered" in part:
            found = [p for p in left.values() if re.search(part["numbered"], title_of(p))]
            rows += [left.pop(p["slug"]) for p in sorted(found, key=lambda p: hub_no(title_of(p)) or 0)]
        groups.append((part, rows))
    if left:
        rest = sorted(left.values(), key=post_sort_key, reverse=True)
        groups.append(({"id": "new", "name": "새로 올린 글", "note": "아직 묶음에 넣지 않은 글이다"}, rest))
    return groups


def page_hub(hub, posts):
    groups = hub_groups(hub, posts)
    by_slug = {p["slug"]: p for p in posts}
    total = sum(len(rows) for _, rows in groups)

    def row(p, numbered):
        full = p["title"].strip('"')
        no = hub_no(full)
        bare = re.sub(r"^(\[[^\]]*\]|[①-⑳])\s*", "", full)
        title, _, topic = bare.partition(" — ")
        small = f"assets/hub-thumbs/{p['slug']}.webp"
        src = "/" + small if (ROOT / small).exists() else thumb_for(p)
        num = f'<span class="nh-no">{no if no is not None else ""}</span>' if numbered else ""
        sub = f'<span class="nh-topic">{esc(topic)}</span>' if topic else ""
        return (
            f'<li><a href="{p["href"]}">{num}'
            f'<img src="{src}" alt="" width="400" height="250" loading="lazy" decoding="async">'
            f'<span><strong>{esc(title)}</strong>{sub}</span></a></li>'
        )

    def section(part, rows):
        note = part["note"] + (". " + part["extra"] if part.get("extra") else "")
        top = (f'<section class="nh-part" id="{part["id"]}"><div class="nh-part-head">'
               f'<h2>{part["name"]} <small>{len(rows)}편</small></h2><p>{note}</p></div>')
        if part.get("notion"):
            return top + f'<p class="nh-go"><a class="primary" href="{NOTION_URL}">노션 {len(rows)}편 차례 보기 <i aria-hidden="true">&rarr;</i></a></p></section>'
        # 한 묶음에서 번호가 겹치면(여러 연재가 섞이면) 번호를 보이지 않는다.
        nos = [n for n in (hub_no(p["title"].strip('"')) for p in rows) if n is not None]
        numbered = len(nos) > len(rows) / 2 and len(set(nos)) == len(nos)
        return top + (f'<ol class="nh-list{"" if numbered else " no-num"}">'
                      + "".join(row(p, numbered) for p in rows) + "</ol></section>")

    groups = [(part, rows) for part, rows in groups if rows]
    maps = "".join(
        f'<li><a href="#{part["id"]}"><strong>{part["name"]}</strong><span>{len(rows)}편. {part["note"]}</span></a></li>'
        for part, rows in groups
    )
    first, first_label = hub["first"]
    second, second_label = hub["second"]
    h1 = hub["h1"].format(n=total)
    body = f"""
<main class="post-main hub-wide">
  <header class="nh-hero"><div class="shell">
    <a class="back-link" href="/blog/"><span aria-hidden="true">&larr;</span> 사례·작업 노트</a>
    <h1>{h1}</h1>
    <p class="nh-lead">{hub['lead']}</p>
    <div class="nh-actions">
      <a class="primary" href="{by_slug[first]['href']}">{first_label} <i aria-hidden="true">&rarr;</i></a>
      <a class="ghost" href="#{second}">{second_label}</a>
    </div>
  </div></header>
  <nav class="nh-map" aria-labelledby="nh-map-title"><div class="shell">
    <h2 id="nh-map-title">무엇부터 볼까</h2>
    <ul>{maps}</ul>
    <div class="nh-find" hidden><label for="nh-q">제목에서 찾기</label>
      <input id="nh-q" type="search" autocomplete="off"><p role="status" aria-live="polite"></p></div>
  </div></nav>
  <div class="shell">{"".join(section(part, rows) for part, rows in groups)}</div>
</main>
<script src="/assets/js/hub.js?v={asset_version(ROOT / 'assets/js/hub.js')}" defer></script>
"""
    css = f'<link rel="stylesheet" href="/assets/css/notion.css?v={asset_version(ROOT / "assets/css/notion.css")}" />\n</head>'
    intro = head(
        f"{h1} 차례 | {SITE['name']}", hub["desc"].format(n=total), SITE["url"] + hub["url"],
        SITE["url"] + thumb_for(by_slug[first]), stylesheet="home.css",
    ).replace("</head>", css, 1)
    target = ROOT / hub["url"].strip("/") / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(intro + field_layout(body, "/", "blog"), encoding="utf-8")


# ---------------------------------------------------------------- 기타 파일

def write_feed(ordered, limit=60):
    """feed.xml (RSS 2.0). RSS 리더 구독과 새 글 알림 메일 발송(Apps Script)이 함께 읽는다."""
    from email.utils import format_datetime
    from datetime import datetime, timedelta, timezone
    kst = timezone(timedelta(hours=9))

    def rfc822(d):
        try:
            y, m, dd = (int(x) for x in str(d)[:10].split("-"))
            return format_datetime(datetime(y, m, dd, 9, 0, tzinfo=kst))
        except ValueError:
            return format_datetime(datetime.now(kst))

    def x(text):
        return html.escape(str(text or ""), quote=False)

    items = []
    for p in ordered[:limit]:
        image = f'\n    <enclosure url="{x(SITE["url"] + "/" + p["cover"])}" type="image/jpeg" length="0" />' if p.get("cover") else ""
        items.append(f"""  <item>
    <title>{x(p['title'])}</title>
    <link>{x(p['url'])}</link>
    <guid isPermaLink="true">{x(p['url'])}</guid>
    <pubDate>{rfc822(p['date'])}</pubDate>
    <category>{x(p['category'])}</category>
    <description>{x(p['summary'])}</description>{image}
  </item>""")
    last = rfc822(ordered[0]["date"]) if ordered else rfc822(date.today().isoformat())
    (ROOT / "feed.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n<channel>\n'
        f"  <title>{x(SITE['name'])} · 사례와 작업 노트</title>\n"
        f"  <link>{SITE['url']}/blog/</link>\n"
        f'  <atom:link href="{SITE["url"]}/feed.xml" rel="self" type="application/rss+xml" />\n'
        f"  <description>{x(SITE['description'])}</description>\n"
        "  <language>ko</language>\n"
        f"  <lastBuildDate>{last}</lastBuildDate>\n"
        + "\n".join(items) + "\n</channel>\n</rss>\n",
        encoding="utf-8",
    )


def page_misc(posts):
    ordered = sorted(posts, key=post_sort_key, reverse=True)
    last = ordered[0]["date"] if ordered else date.today().isoformat()

    entries = [
        (f"{SITE['url']}/", last, "1.0"),
        (f"{SITE['url']}/blog/", last, "0.9"),
        (f"{SITE['url']}/about/", last, "0.7"),
        (f"{SITE['url']}/contact/", last, "0.7"),
        (f"{SITE['url']}{HANMUNJE_URL}", last, "0.7"),
        (f"{SITE['url']}{NOTION_URL}", last, "0.7"),
        *((SITE["url"] + hub["url"], last, "0.7") for hub in HUBS),
    ]
    body_urls = "".join(
        f"  <url><loc>{u}</loc><lastmod>{m}</lastmod><priority>{pr}</priority></url>\n"
        for u, m, pr in entries
    )
    post_urls = "".join(
        f"  <url><loc>{p['url']}</loc><lastmod>{p['date']}</lastmod>"
        f"<changefreq>monthly</changefreq><priority>0.8</priority></url>\n"
        for p in ordered
    )
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{body_urls}{post_urls}</urlset>\n",
        encoding="utf-8",
    )

    write_feed(ordered)

    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nDisallow: /admin/\n\nSitemap: {SITE['url']}/sitemap.xml\n",
        encoding="utf-8",
    )

    (ROOT / ".nojekyll").write_text("", encoding="utf-8")

    notfound = head(
        f"페이지를 찾을 수 없습니다 | {SITE['name']}",
        SITE["description"],
        SITE["url"] + "/404.html",
        stylesheet="home.css",
    ) + field_layout(f"""
<main class="post-main">
  <div class="shell notfound">
    <p class="rubric"><span class="dot"></span>404</p>
    <h1>찾으시는 페이지가 없습니다.</h1>
    <p>주소가 바뀌었거나 아직 올리지 않은 글일 수 있습니다. 사례·작업 노트에서 다시 찾아보시거나
      사무소로 문의해 주시기 바랍니다.</p>
    <div class="notfound-actions">
      <a class="primary" href="/">홈으로 <i aria-hidden="true">&rarr;</i></a>
      <a class="ghost" href="/blog/">사례·작업 노트</a>
      <a class="ghost" href="/contact/">문의하기</a>
    </div>
  </div>
</main>
""", "/", "")
    (ROOT / "404.html").write_text(notfound, encoding="utf-8")


# 주소를 바꾼 글: 옛 주소로 들어오면 새 주소로 보낸다
MOVED = {
    "ve-agok1-school": "ve-yongin-school",
    "ve-shinchang-middle-school": "ve-asan-middle-school",
    "ve-tanhyeon-sports-center": "ve-goyang-sports-center",
    "ve-wangsuk2-middle-school": "ve-namyangju-middle-school",
    "haeche-plan-daegu-cgv": "haeche-plan-daegu-complex",
}


def write_moved(posts_dir):
    for old, new in MOVED.items():
        url = f"/posts/{new}/"
        d = posts_dir / old
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(
            '<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8">'
            '<title>주소가 바뀌었습니다</title><meta name="robots" content="noindex">'
            f'<link rel="canonical" href="{SITE["url"].rstrip("/")}{url}">'
            f'<meta http-equiv="refresh" content="0; url={url}"></head>'
            f'<body><p>글의 주소가 바뀌었습니다. <a href="{url}">새 주소로 가기</a></p></body></html>\n',
            encoding="utf-8")


def main():
    posts = [parse_post(p) for p in sorted(CONTENT_DIR.glob("*.md"))]
    posts.sort(key=post_sort_key, reverse=True)
    assign_numbers(posts)
    check_subcategories(posts)

    posts_dir = ROOT / "posts"
    keep = {p["slug"] for p in posts}
    if posts_dir.exists():
        for child in posts_dir.iterdir():
            if child.is_dir() and child.name not in keep:
                shutil.rmtree(child)

    write_moved(posts_dir)

    page_home(posts)
    page_blog(posts)
    page_about(posts)
    page_contact(posts)
    page_posts(posts)
    page_notion(posts)
    for hub in HUBS:
        page_hub(hub, posts)
    page_misc(posts)
    page_admin()

    print(f"빌드 완료: 글 {len(posts)}편")
    for p in posts:
        print(f"  - {p['date']}  [{p['category']}]  {p['title']}  ->  {p['href']}")


if __name__ == "__main__":
    main()
