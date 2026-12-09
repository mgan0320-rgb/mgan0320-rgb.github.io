#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
미지안 건축사사무소 — 블로그·사례집 정적 사이트 생성기

사용법
------
    python3 build.py            # index.html, posts/*, sitemap.xml, robots.txt 생성

새 글 추가
----------
    content/posts/<파일명>.md 를 아래 형식으로 하나 더 만든 뒤 build.py 를 돌린다.
    이미지 파일은 assets/posts/<slug>/ 안에 넣고 본문에서 그 경로로 부른다.

    ---
    title: 글 제목
    date: 2026-12-09
    category: 위반건축물 양성화
    tags: 위반건축물, 양성화, 안산
    summary: 목록 카드에 보일 한 줄 요약
    cover: assets/posts/ansan-ildong-yangseonghwa/slide_01.jpg
    slug: ansan-ildong-yangseonghwa   (없으면 파일명에서 만든다)
    featured: true               (선택: 맨 앞 큰 카드로)
    ---

    ## 소제목
    본문 문단. **굵게**, *기울임*, `코드`, [링크](https://...) 지원.
    - 목록
    > 인용
    ![이미지 설명](assets/posts/..../slide_01.jpg)
"""

import html
import re
import shutil
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT_DIR = ROOT / "content" / "posts"

SITE = {
    "url": "https://mgan0320-rgb.github.io",
    "name": "미지안 건축사사무소",
    "name_en": "MIJIAN Architects",
    "tagline": "건축물 정기점검 · 위반건축물 양성화 · 건축 업무 노트",
    "description": "미지안 건축사사무소가 현장에서 정리한 건축물 정기점검, 위반건축물 양성화, "
                   "설계·감리 업무 노트를 사례집으로 쌓아 두는 공간입니다.",
    "owner": "서재원",
    "representative": "대표 서재원 건축사",
    "address": "경기도 성남시 분당구 구미동",
    "categories": ["전체", "위반건축물 양성화", "건축물 정기점검", "업무 노트"],
}


# ---------------------------------------------------------------- 유틸

def esc(text):
    return html.escape(text, quote=False)


def slugify(text):
    text = re.sub(r"[^\w가-힣\- ]", "", text).strip().lower()
    return re.sub(r"[\s_]+", "-", text) or "post"


def read_time(body):
    plain = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", body)
    plain = re.sub(r"[#>*`\-]", "", plain)
    chars = len(re.sub(r"\s", "", plain))
    return max(2, round(chars / 500))


def inline(text):
    """문단 한 줄 안의 인라인 표기 변환."""
    t = esc(text)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", t)
    return t


IMG_RE = re.compile(r"^!\[([^\]]*)\]\(([^)\s]+)\)$")


def render_markdown(body):
    """아주 작은 마크다운 렌더러 (제목·문단·목록·인용·이미지·구분선)."""
    out, buf = [], []

    def flush():
        if buf:
            out.append("<p>" + "<br />\n".join(buf) + "</p>")
            buf.clear()

    lines = body.split("\n")
    i = 0
    while i < len(lines):
        raw = lines[i]
        line = raw.rstrip()
        stripped = line.strip()

        if not stripped:
            flush()
            i += 1
            continue

        m = IMG_RE.match(stripped)
        if m:
            flush()
            alt, src = m.group(1), m.group(2)
            if not re.match(r"^(https?:)?//", src) and not src.startswith("/"):
                src = "/" + src.lstrip("./")
            caption = f"<figcaption>{inline(alt)}</figcaption>" if alt else ""
            out.append(
                '<figure class="post-figure">'
                f'<button class="figure-zoom" type="button" aria-label="이미지 크게 보기">'
                f'<img src="{src}" alt="{esc(alt)}" loading="lazy" decoding="async" /></button>'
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
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i].strip()):
                s = re.sub(r"^\d+\.\s+", "", lines[i].strip())
                items.append("<li>" + inline(s) + "</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue

        buf.append(inline(stripped))
        i += 1

    flush()
    return "\n".join(out)


# ---------------------------------------------------------------- 글 읽기

def parse_post(path):
    text = path.read_text(encoding="utf-8")
    meta, body = {}, text
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            for line in parts[1].strip().split("\n"):
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
            body = parts[2]

    title = meta.get("title", path.stem)
    slug = meta.get("slug") or slugify(path.stem)
    dt = meta.get("date") or date.today().isoformat()
    if re.match(r"^\d{4}-\d{2}-\d{2}$", dt):
        y, m, d = dt.split("-")
        display_date = f"{y}. {int(m)}. {int(d)}."
    else:
        display_date = dt

    tags = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
    category = meta.get("category", "업무 노트")
    cover = meta.get("cover", "")

    return {
        "title": title,
        "slug": slug,
        "date": dt,
        "display_date": display_date,
        "category": category,
        "tags": tags,
        "summary": meta.get("summary", ""),
        "cover": cover,
        "cover_alt": meta.get("cover_alt", title),
        "featured": meta.get("featured", "").lower() in ("true", "yes", "1"),
        "body": body.strip(),
        "html": render_markdown(body.strip()),
        "read_time": read_time(body),
        "url": f"{SITE['url']}/posts/{slug}/",
        "path": f"posts/{slug}/index.html",
    }


# ---------------------------------------------------------------- 템플릿

def head(title, description, canonical, og_image=None, extra=""):
    image = og_image or f"{SITE['url']}/assets/og-default.png"
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}" />
<link rel="canonical" href="{canonical}" />
<meta name="theme-color" content="#0f2a4a" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="{esc(SITE['name'])}" />
<meta property="og:title" content="{esc(title)}" />
<meta property="og:description" content="{esc(description)}" />
<meta property="og:image" content="{image}" />
<meta property="og:url" content="{canonical}" />
<meta property="og:locale" content="ko_KR" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{esc(title)}" />
<meta name="twitter:description" content="{esc(description)}" />
<meta name="twitter:image" content="{image}" />
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml" />
<link rel="preconnect" href="https://cdn.jsdelivr.net" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.css" />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&display=swap" />
<link rel="stylesheet" href="/assets/css/style.css" />
{extra}</head>
<body>
"""


LOGO = """<svg class="logo-mark" viewBox="0 0 32 32" aria-hidden="true">
  <path d="M4 27V5l12 9 12-9v22" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/>
  <path d="M11 27v-7h10v7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/>
</svg>"""


def header(current=""):
    nav = [
        ("/", "사례집"),
        ("/#about", "사무소 소개"),
        ("/#posts", "전체 글"),
    ]
    links = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a>'
        for href, label in nav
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
    return f"""<footer class="site-footer" id="about">
  <div class="wrap footer-inner">
    <div class="footer-brand">
      {LOGO}
      <div>
        <strong>{SITE['name']}</strong>
        <p>{SITE['tagline']}</p>
      </div>
    </div>
    <div class="footer-meta">
      <p><span class="label">대표</span> 서재원 건축사</p>
      <p><span class="label">소재지</span> {SITE['address']}</p>
      <p class="copy">&copy; {date.today().year} {SITE['name']}. All rights reserved.</p>
    </div>
  </div>
</footer>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
"""


def cover_thumb(post, eager=False):
    if post["cover"]:
        loading = "" if eager else ' loading="lazy"'
        return (f'<img src="{post["cover"]}" alt="{esc(post["cover_alt"])}"'
                f'{loading} decoding="async" />')
    return '<div class="thumb-empty" aria-hidden="true"></div>'


def card(post, extra_class=""):
    return f"""<article class="post-card {extra_class}" data-cat="{esc(post['category'])}">
  <a class="card-link" href="/{post['path'].rsplit('/', 1)[0]}/">
    <div class="card-thumb">{cover_thumb(post)}</div>
    <div class="card-body">
      <div class="card-meta">
        <span class="chip chip-{esc(post['category'].replace(' ', '-'))}">{esc(post['category'])}</span>
        <time datetime="{post['date']}">{post['display_date']}</time>
      </div>
      <h3 class="card-title">{esc(post['title'])}</h3>
      <p class="card-summary">{esc(post['summary'])}</p>
      <span class="card-more">사례 읽기 <span aria-hidden="true">&rarr;</span></span>
    </div>
  </a>
</article>"""


def build_index(posts):
    featured = next((p for p in posts if p["featured"]), posts[0] if posts else None)
    rest = [p for p in posts if not featured or p["slug"] != featured["slug"]]

    chips = "".join(
        f'<button class="filter{" is-active" if i == 0 else ""}" type="button" '
        f'data-filter="{esc(c)}">{esc(c)}</button>'
        for i, c in enumerate(SITE["categories"])
    )

    feat_html = ""
    if featured:
        feat_html = f"""<section class="featured" data-cat="{esc(featured['category'])}">
  <a class="featured-link" href="/{featured['path'].rsplit('/', 1)[0]}/">
    <div class="featured-thumb">{cover_thumb(featured, eager=True)}</div>
    <div class="featured-body">
      <div class="card-meta">
        <span class="chip chip-{esc(featured['category'].replace(' ', '-'))}">{esc(featured['category'])}</span>
        <span class="featured-flag">최신 사례</span>
      </div>
      <h2 class="featured-title">{esc(featured['title'])}</h2>
      <p class="featured-summary">{esc(featured['summary'])}</p>
      <time datetime="{featured['date']}">{featured['display_date']} · 읽는 시간 약 {featured['read_time']}분</time>
      <span class="featured-more">사례집 펼쳐 보기 <span aria-hidden="true">&rarr;</span></span>
    </div>
  </a>
</section>"""

    cards = "\n".join(card(p) for p in rest) if rest else (
        '<p class="empty">아직 이 분류에 글이 없습니다.</p>')

    body = header(current="/") + f"""
<main>
  <section class="hero">
    <div class="wrap">
      <p class="eyebrow">{SITE['tagline']}</p>
      <h1>현장에서 확인한 것들을,<br />하나씩 정리해 쌓아 둡니다.</h1>
      <p class="hero-lead">
        {SITE['name']}가 실제로 맡은 건축물 정기점검과 위반건축물 양성화 검토, 그 밖의 업무 기록을
        비식별화해 사례로 정리합니다. 건축주와 실무자가 같은 상황을 마주쳤을 때 참고할 수 있도록,
        숫자와 판단의 근거를 함께 남깁니다.
      </p>
      <div class="hero-stats">
        <div><strong>{len(posts)}</strong><span>정리한 사례</span></div>
        <div><strong>2026</strong><span>기록 시작</span></div>
        <div><strong>비식별</strong><span>개인정보 처리 원칙</span></div>
      </div>
    </div>
  </section>

  <section class="wrap section" id="posts">
    <div class="section-head">
      <h2>사례집</h2>
      <p>분류를 눌러 원하는 주제만 골라 볼 수 있습니다.</p>
    </div>
    <div class="filters" role="group" aria-label="분류 필터">{chips}</div>
    {feat_html}
    <div class="post-grid" id="post-grid">
      {cards}
    </div>
    <p class="empty" id="filter-empty" hidden>아직 이 분류에 글이 없습니다.</p>
  </section>

  <section class="wrap section about" id="about-info">
    <div class="about-grid">
      <div>
        <p class="eyebrow">About</p>
        <h2>미지안 건축사사무소</h2>
      </div>
      <div class="about-text">
        <p>
          미지안 건축사사무소는 경기도 성남시 분당구 구미동에 있는 건축사사무소입니다.
          건축물 정기점검과 관리계획서, 위반건축물 양성화 검토, 설계·감리, 공공 공모와 입찰 업무를
          함께 수행합니다.
        </p>
        <p>
          이 사례집은 그 과정에서 남긴 메모를 정리한 것입니다. 사례에 나오는 건축물과 소유자 정보는
          비식별화했으며, 수치와 규정 해석은 작성 시점(각 글 상단 날짜) 기준입니다.
          개별 건축물에 대한 최종 판단은 관할 행정청 협의와 현장 실측으로 확정됩니다.
        </p>
      </div>
    </div>
  </section>
</main>
""" + footer()

    (ROOT / "index.html").write_text(
        head(
            f"{SITE['name']} · 블로그·사례집",
            SITE["description"],
            SITE["url"] + "/",
            (SITE["url"] + "/" + featured["cover"]) if featured and featured["cover"] else None,
        ) + body,
        encoding="utf-8",
    )


def build_posts(posts):
    ordered = sorted(posts, key=lambda p: p["date"], reverse=True)
    for idx, post in enumerate(ordered):
        prev_post = ordered[idx + 1] if idx + 1 < len(ordered) else None
        next_post = ordered[idx - 1] if idx > 0 else None

        def nav_item(p, label, arrow):
            if not p:
                return '<span class="postnav-item is-empty"></span>'
            return (f'<a class="postnav-item" href="/{p["path"].rsplit("/", 1)[0]}/">'
                    f'<span class="postnav-label">{label}</span>'
                    f'<span class="postnav-title">{arrow} {esc(p["title"])}</span></a>')

        tags = "".join(f'<span class="tag">#{esc(t)}</span>' for t in post["tags"])

        body = header() + f"""
<main class="post-main">
  <article class="post">
    <div class="wrap wrap-narrow">
      <a class="back-link" href="/#posts"><span aria-hidden="true">&larr;</span> 사례집으로</a>
      <header class="post-header">
        <div class="card-meta">
          <span class="chip chip-{esc(post['category'].replace(' ', '-'))}">{esc(post['category'])}</span>
          <time datetime="{post['date']}">{post['display_date']}</time>
          <span class="read-time">약 {post['read_time']}분</span>
        </div>
        <h1 class="post-title">{esc(post['title'])}</h1>
        <p class="post-summary">{esc(post['summary'])}</p>
      </header>
    </div>

    <div class="wrap wrap-narrow">
      <div class="post-body">
        {post['html']}
      </div>
      {f'<div class="post-tags">{tags}</div>' if tags else ''}
      <p class="disclaimer">
        이 글은 {post['display_date']} 기준 사전검토 내용을 비식별화해 정리한 것입니다.
        최종 판단은 관할 행정청 협의, 현장 실측, 관련 법령·조례의 개정 여부에 따라 달라질 수 있습니다.
      </p>
      <nav class="post-nav" aria-label="다른 글">
        {nav_item(prev_post, '이전 글', '&larr;')}
        {nav_item(next_post, '다음 글', '&rarr;')}
      </nav>
    </div>
  </article>
</main>
""" + footer()

        target = ROOT / "posts" / post["slug"] / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            head(
                f"{post['title']} | {SITE['name']}",
                post["summary"] or SITE["description"],
                post["url"],
                (SITE["url"] + "/" + post["cover"]) if post["cover"] else None,
            ) + body,
            encoding="utf-8",
        )


def build_misc(posts):
    ordered = sorted(posts, key=lambda p: p["date"], reverse=True)
    urls = "".join(
        f"  <url><loc>{p['url']}</loc><lastmod>{p['date']}</lastmod>"
        f"<changefreq>monthly</changefreq><priority>0.8</priority></url>\n"
        for p in ordered
    )
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{SITE['url']}/</loc><lastmod>{ordered[0]['date'] if ordered else date.today().isoformat()}</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>
{urls}</urlset>
"""
    (ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")

    robots = f"""User-agent: *
Allow: /

Sitemap: {SITE['url']}/sitemap.xml
"""
    (ROOT / "robots.txt").write_text(robots, encoding="utf-8")

    (ROOT / ".nojekyll").write_text("", encoding="utf-8")

    notfound = head(
        f"페이지를 찾을 수 없습니다 | {SITE['name']}",
        SITE["description"],
        SITE["url"] + "/404.html",
    ) + header() + """
<main class="post-main">
  <div class="wrap wrap-narrow notfound">
    <p class="eyebrow">404</p>
    <h1>찾으시는 페이지가 없습니다.</h1>
    <p>주소가 바뀌었거나 아직 올리지 않은 글일 수 있습니다.</p>
    <a class="btn" href="/">사례집 첫 화면으로</a>
  </div>
</main>
""" + footer()
    (ROOT / "404.html").write_text(notfound, encoding="utf-8")


def main():
    posts = [parse_post(p) for p in sorted(CONTENT_DIR.glob("*.md"))]
    posts.sort(key=lambda p: p["date"], reverse=True)

    # 이전 빌드에서 만들어진 글 폴더 정리 (slug 가 바뀐 경우 대비)
    posts_dir = ROOT / "posts"
    keep = {p["slug"] for p in posts}
    if posts_dir.exists():
        for child in posts_dir.iterdir():
            if child.is_dir() and child.name not in keep:
                shutil.rmtree(child)

    build_index(posts)
    build_posts(posts)
    build_misc(posts)

    print(f"빌드 완료: 글 {len(posts)}편")
    for p in posts:
        print(f"  - {p['date']}  {p['title']}  ->  /{p['path'].rsplit('/', 1)[0]}/")


if __name__ == "__main__":
    main()
