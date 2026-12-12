#!/usr/bin/env python3
"""Generate unified placeholder images for the six exhibition rooms.

Style: warm paper background, thin geometric line-work, room number and
clear PLACEHOLDER labelling. Every image is explicitly marked so real photos
can replace them later without confusion.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont

MEDIA = "/Users/tangming/个人网站/media"
PAPER   = (243, 237, 226)
INK     = (56, 53, 45)
FAINT   = (56, 53, 45, 60)
ACCENT  = (177, 80, 47)

FONT = "/System/Library/Fonts/Hiragino Sans GB.ttc"

def font(size, bold=False):
    try:
        return ImageFont.truetype(FONT, size, index=1 if bold else 0)
    except Exception:
        try:
            return ImageFont.truetype(FONT, size)
        except Exception:
            return ImageFont.load_default()

def base(w, h, dark=False):
    img = Image.new("RGB", (w, h), PAPER if not dark else (22, 22, 20))
    return img, ImageDraw.Draw(img)

def grid(d, w, h, step=48, col=FAINT):
    for x in range(0, w, step):
        d.line([(x, 0), (x, h)], fill=col, width=1)
    for y in range(0, h, step):
        d.line([(0, y), (w, y)], fill=col, width=1)

def label(d, w, h, num, txt_cn, dark=False):
    ink = (239, 233, 218) if dark else INK
    f_big = font(int(w * 0.16), bold=True)
    f_sm  = font(int(w * 0.028))
    d.text((w * 0.5, h * 0.5 - 6), num, font=f_big, fill=ink, anchor="mm")
    d.text((w * 0.5, h * 0.5 + int(w * 0.10)), "PLACEHOLDER", font=f_sm,
           fill=ACCENT, anchor="mm")
    d.text((w * 0.5, h * 0.5 + int(w * 0.145)), txt_cn, font=f_sm,
           fill=ink, anchor="mm")

def frame(d, w, h, m=40):
    d.rectangle([m, m, w - m, h - m], outline=FAINT, width=1)

def save(img, name):
    p = os.path.join(MEDIA, name)
    img.save(p, "WEBP", quality=88)
    print(name, img.size, os.path.getsize(p) // 1024, "KB")

def work_img(w, h, num):
    img, d = base(w, h)
    grid(d, w, h)
    # isometric frame
    cx, cy = w * 0.5, h * 0.46
    s = min(w, h) * 0.30
    for k, rot in enumerate([0, 0.42, -0.42]):
        a = math.radians(rot)
        pts = []
        for ang in (a, a + math.pi / 2, a + math.pi, a + 3 * math.pi / 2):
            pts.append((cx + s * math.cos(ang) * 0.62, cy + s * math.sin(ang)))
        d.line(pts + [pts[0]], fill=INK, width=2, joint="curve")
    label(d, w, h, num, "实践与作品 · 占位图，待替换真实照片")
    save(img, f"work-{num}.webp")

def film_img(w, h, num):
    img, d = base(w, h, dark=True)
    grid(d, w, h, step=56, col=(239, 233, 218, 26))
    cx, cy = w * 0.5, h * 0.46
    s = min(w, h) * 0.30
    d.rectangle([cx - s * 0.7, cy - s * 0.5, cx + s * 0.7, cy + s * 0.5],
                outline=(213, 163, 94), width=2)
    d.rectangle([cx - s * 0.7, cy - s * 0.5, cx + s * 0.7, cy - s * 0.5 + 14],
                fill=(213, 163, 94, 60), outline=None)
    label(d, w, h, num, "思想与创作 · 占位图，待替换真实静帧")
    save(img, f"film-{num}.webp")

def city_img(w, h, num):
    img, d = base(w, h)
    grid(d, w, h)
    # street lines
    for ang, off in [(28, 0.2), (28, 0.8), (-34, 0.3), (-34, 0.7)]:
        a = math.radians(ang)
        x0 = off * w
        d.line([(x0, h), (x0 + w * 0.5 * math.cos(a), h - h * 0.62)],
               fill=INK, width=2)
    for y in (0.62, 0.68, 0.74):
        d.line([(0, h * y), (w, h * y)], fill=INK, width=2)
    label(d, w, h, num, "城市观察 · 占位图，待替换真实街拍")
    save(img, f"city-{num}.webp")

def places_img(w, h, num):
    img, d = base(w, h)
    grid(d, w, h)
    cx, cy = w * 0.5, h * 0.44
    s = min(w, h) * 0.26
    d.ellipse([cx - s, cy - s * 0.72, cx + s, cy + s * 0.72], outline=INK, width=2)
    d.line([(cx + s * 0.9, cy - s * 0.5), (cx + s * 1.5, cy - s * 0.1)],
           fill=INK, width=2)
    label(d, w, h, num, "值得发现的地方 · 占位图，待替换真实照片")
    save(img, f"places-{num}.webp")

def archive_img(w, h, num):
    img, d = base(w, h)
    grid(d, w, h)
    cx, cy = w * 0.5, h * 0.45
    s = min(w, h) * 0.26
    # three stacked frames of different ratios
    d.rectangle([cx - s, cy - s * 0.62, cx + s * 1.1, cy + s * 0.62], outline=INK, width=2)
    d.rectangle([cx - s * 0.75, cy - s * 0.5, cx + s * 0.75, cy + s * 0.36],
                outline=FAINT, width=1)
    d.rectangle([cx - s * 0.4, cy - s * 0.3, cx + s * 0.4, cy + s * 0.18],
                outline=FAINT, width=1)
    label(d, w, h, num, "个人收藏 · 占位图，待替换真实作品")
    save(img, f"archive-{num}.webp")

work_img(1600, 900, "1")
work_img(1600, 900, "2")
film_img(1600, 900, "1")
city_img(1600, 900, "1")
city_img(1600, 900, "2")
places_img(1600, 1000, "1")
places_img(1600, 1000, "2")
places_img(1600, 1000, "3")
archive_img(1200, 1200, "1")
archive_img(900, 1200, "2")
archive_img(1600, 900, "3")
print("done")
