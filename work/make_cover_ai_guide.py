#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AI 건축·업무 활용 카테고리 표지 생성 (기존 표지와 같은 스타일: 1600x1000 네이비)."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT_PATH = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
W, H = 1600, 1000
c1, c2 = "#0e2b45", "#2b5f7e"
OUT = Path(__file__).resolve().parent.parent / "assets/posts/ai-markdown-github-website-guide/cover.jpg"

img = Image.new("RGB", (W, H), c1)
d = ImageDraw.Draw(img)
for x in range(W):
    t = x / W
    d.line(
        [(x, 0), (x, H)],
        fill=tuple(
            int(int(c1[i:i + 2], 16) * (1 - t) + int(c2[i:i + 2], 16) * t)
            for i in (1, 3, 5)
        ),
    )

f_eyebrow = ImageFont.truetype(FONT_PATH, 34)
f_title = ImageFont.truetype(FONT_PATH, 64)
f_foot = ImageFont.truetype(FONT_PATH, 30)

pad = 120
d.text((pad, 150), "AI 건축·업무 활용", font=f_eyebrow, fill="#9fc0dd")
d.line([(pad, 215), (pad + 90, 215)], fill="#9fc0dd", width=3)

rows = ["건축사가 AI·마크다운·GitHub로", "회사 홈페이지와 사례집", "직접 만든 과정"]
y = 330
for row in rows:
    d.text((pad, y), row, font=f_title, fill="#ffffff")
    y += 92

d.text((pad, H - 150), "미지안 건축사사무소", font=f_foot, fill="#c9dced")
d.text((pad, H - 105), "MIJIAN Architects · 건축물 정리 기록",
       font=ImageFont.truetype(FONT_PATH, 24), fill="#87a8c6")

OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT, "JPEG", quality=88, optimize=True)
print("saved", OUT, img.size)
