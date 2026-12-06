#!/usr/bin/env python3
"""Render the 1024x1024 front-page image for news-image-20261206.

Draws a newspaper front page with four panels summing up Sunday
6 December 2026: tankers ablaze in the Strait of Hormuz, the tunnel
blaze in China, the attack on a Pakistan gold mine, and the F-16
downed near Iran. Pure Pillow, fixed coordinates, no randomness:
two runs produce byte-identical PNGs.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (17, 17, 17)
RED = (178, 28, 28)
MUTED = (90, 84, 70)
PANEL_BG = (255, 253, 246)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def flame(draw, x, y, s):
    """A stylised flame tongue rooted at (x, y), scaled by s."""
    pts = [
        (x, y),
        (x - 0.45 * s, y - 0.55 * s),
        (x - 0.18 * s, y - 1.15 * s),
        (x + 0.05 * s, y - 0.75 * s),
        (x + 0.30 * s, y - 1.35 * s),
        (x + 0.42 * s, y - 0.60 * s),
        (x + 0.48 * s, y - 0.25 * s),
    ]
    draw.polygon(pts, fill=(232, 90, 20))
    inner = [
        (x, y),
        (x - 0.22 * s, y - 0.35 * s),
        (x - 0.08 * s, y - 0.75 * s),
        (x + 0.12 * s, y - 0.45 * s),
        (x + 0.24 * s, y - 0.85 * s),
        (x + 0.26 * s, y - 0.30 * s),
    ]
    draw.polygon(inner, fill=(250, 200, 60))


def smoke(draw, x, y, r, tone):
    for dx, dy, rr in ((-r, -r // 2, r), (0, -r, int(r * 1.15)), (r, -r // 2, r), (0, -r * 2, int(r * 0.9))):
        draw.ellipse([x + dx - rr, y + dy - rr, x + dx + rr, y + dy + rr], fill=tone)


def tanker(draw, x, y, w, h, hull, deck):
    draw.rectangle([x, y, x + w, y + h * 0.55], fill=hull)
    draw.rectangle([x + w * 0.68, y - h * 0.45, x + w * 0.86, y], fill=deck)
    draw.rectangle([x + w * 0.72, y - h * 0.62, x + w * 0.82, y - h * 0.45], fill=deck)
    draw.rectangle([x, y + h * 0.55, x + w, y + h * 0.62], fill=(140, 30, 30))
    for i in range(5):
        cx = x + w * (0.12 + i * 0.17)
        draw.rectangle([cx, y + h * 0.12, cx + w * 0.07, y + h * 0.42], fill=(220, 220, 210))


def panel_hormuz(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(16, 32, 54))
    draw.ellipse([x + w - 70, y + 18, x + w - 10, y + 78], fill=(240, 190, 90))
    for i in range(4):
        yy = y + h - 58 + i * 12
        draw.line([x + 8, yy, x + w - 8, yy], fill=(38, 62, 92), width=3)
    tanker(draw, x + 30, y + h - 108, 150, 58, (30, 30, 34), (200, 200, 190))
    tanker(draw, x + 210, y + h - 96, 170, 50, (44, 44, 48), (200, 200, 190))
    tanker(draw, x + 380, y + h - 118, 90, 62, (24, 24, 28), (190, 190, 180))
    for fx in (x + 70, x + 260, x + 420):
        flame(draw, fx, y + h - 108, 46)
    smoke(draw, x + 130, y + 96, 22, (120, 120, 118))
    smoke(draw, x + 330, y + 78, 26, (105, 105, 103))


def panel_tunnel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(64, 58, 52))
    draw.rectangle([x, y, x + w, y + 26], fill=(52, 47, 42))
    cx, cy = x + w // 2, y + h
    draw.pieslice([cx - 190, cy - 250, cx + 190, cy + 40], 180, 360, fill=(12, 10, 10))
    draw.arc([cx - 190, cy - 250, cx + 190, cy + 40], 180, 360, fill=(150, 140, 125), width=6)
    draw.ellipse([cx - 72, cy - 128, cx + 72, cy - 6], fill=(240, 120, 30))
    draw.ellipse([cx - 42, cy - 92, cx + 42, cy - 6], fill=(250, 200, 70))
    draw.polygon([(x + 40, y + h), (cx - 70, cy - 60), (cx + 70, cy - 60), (x + w - 40, y + h)], fill=(72, 68, 62))
    draw.line([cx, cy - 60, cx, y + h], fill=(220, 200, 120), width=4)
    for dz in (0, 44, 88):
        draw.line([cx, y + h - dz - 26, cx, y + h - dz - 8], fill=(220, 200, 120), width=4)
    smoke(draw, cx - 120, y + 60, 20, (140, 132, 120))
    smoke(draw, cx + 110, y + 80, 24, (130, 122, 110))


def panel_mine(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(232, 214, 170))
    draw.polygon([(x, y + h), (x + 150, y + 40), (x + 300, y + h)], fill=(150, 110, 70))
    draw.polygon([(x + 220, y + h), (x + 380, y + 70), (x + w, y + h)], fill=(120, 88, 56))
    draw.polygon([(x + 150, y + 40), (x + 132, y + 70), (x + 168, y + 70)], fill=(245, 240, 225))
    draw.rectangle([x + 30, y + h - 110, x + w - 30, y + h], fill=(96, 70, 44))
    draw.pieslice([x + w // 2 - 70, y + h - 150, x + w // 2 + 70, y + h - 10], 180, 360, fill=(20, 16, 12))
    draw.rectangle([x + 60, y + h - 34, x + 150, y + h - 14], fill=(210, 170, 90))
    draw.rectangle([x + 330, y + h - 30, x + 400, y + h - 12], fill=(180, 60, 40))
    for sx in (x + 90, x + 260, x + 430):
        draw.ellipse([sx - 8, y + 40, sx + 8, y + 56], fill=(255, 240, 180))
        draw.line([sx, y + 56, sx, y + 92], fill=(255, 240, 180), width=3)


def panel_jet(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(126, 168, 208))
    draw.rectangle([x, y + h - 78, x + w, y + h], fill=(24, 52, 88))
    for i in range(3):
        yy = y + h - 62 + i * 18
        draw.line([x + 10, yy, x + w - 10, yy], fill=(58, 96, 140), width=3)
    jx, jy = x + w // 2, y + 108
    draw.polygon([(jx - 150, jy + 8), (jx + 60, jy - 12), (jx + 150, jy), (jx + 60, jy + 16)], fill=(40, 44, 52))
    draw.polygon([(jx - 40, jy - 8), (jx - 105, jy - 52), (jx - 55, jy - 8)], fill=(40, 44, 52))
    draw.polygon([(jx - 40, jy + 12), (jx - 105, jy + 56), (jx - 50, jy + 14)], fill=(40, 44, 52))
    draw.polygon([(jx + 60, jy - 10), (jx + 78, jy - 30), (jx + 92, jy - 8)], fill=(52, 56, 64))
    draw.ellipse([jx - 178, jy - 4, jx - 150, jy + 8], fill=(250, 190, 60))
    draw.ellipse([jx - 196, jy - 2, jx - 172, jy + 6], fill=(250, 120, 40))
    bx, by = x + w - 130, y + h - 52
    draw.polygon([(bx, by), (bx + 80, by), (bx + 66, by + 20), (bx + 12, by + 20)], fill=(220, 90, 40))
    draw.rectangle([bx + 30, by - 16, bx + 44, by], fill=(220, 90, 40))
    draw.line([bx - 40, by + 26, bx + 110, by + 26], fill=(200, 220, 240), width=3)
    draw.ellipse([x + 70, y + 40, x + 130, y + 80], fill=(245, 245, 240))
    draw.ellipse([x + 110, y + 55, x + 180, y + 95], fill=(245, 245, 240))


PANELS = [
    {
        "tag": "STRAIT OF HORMUZ",
        "art": panel_hormuz,
        "headline": "FIVE TANKERS ABLAZE IN THE STRAIT OF HORMUZ",
        "body": "Iran's Revolutionary Guards say five tankers caught fire after explosions while using an 'unauthorised route' through the strait.",
    },
    {
        "tag": "CHINA",
        "art": panel_tunnel,
        "headline": "TUNNEL BLAZE KILLS 26 IN CHINA",
        "body": "A truck caught fire in the Jikeng tunnel on the Shenyang-Haikou expressway in Fujian, trapping drivers inside.",
    },
    {
        "tag": "PAKISTAN",
        "art": panel_mine,
        "headline": "EIGHT KILLED IN ATTACK ON PAKISTAN GOLD MINE",
        "body": "Militants struck a Barrick mining camp in Balochistan; Australian and South African nationals are among the dead.",
    },
    {
        "tag": "UNITED STATES",
        "art": panel_jet,
        "headline": "US PROBES FRIENDLY FIRE AFTER F-16 GOES DOWN",
        "body": "The jet crashed near the Strait of Hormuz on Friday; the pilot was rescued by an unmanned boat.",
    },
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    title = font(SERIF_B, 62)
    d.text((W // 2, 52), "THE WORLD IN ONE DAY", font=title, fill=INK, anchor="mm")
    d.line([24, 96, W - 24, 96], fill=RED, width=4)
    sub = font(SANS_B, 22)
    d.text((W // 2, 122), "SUNDAY, 6 DECEMBER 2026", font=sub, fill=MUTED, anchor="mm")

    # 2x2 grid
    gx, gy = 16, 140
    pw, ph = 490, 424
    gut = 12
    head_f = font(SANS_B, 25)
    body_f = font(SANS, 16)
    tag_f = font(SANS_B, 14)
    for i, p in enumerate(PANELS):
        px = gx + (i % 2) * (pw + gut)
        py = gy + (i // 2) * (ph + gut)
        d.rectangle([px, py, px + pw, py + ph], fill=PANEL_BG, outline=(200, 192, 172), width=2)
        art_h = 246
        p["art"](d, px + 2, py + 2, pw - 4, art_h)
        d.rectangle([px + 2, py + 2, px + 130, py + 30], fill=RED)
        d.text((px + 12, py + 16), p["tag"], font=tag_f, fill=(255, 255, 255), anchor="lm")
        ty = py + art_h + 14
        for line in wrap(d, p["headline"], head_f, pw - 28):
            d.text((px + 14, ty), line, font=head_f, fill=INK)
            ty += 30
        ty += 4
        for line in wrap(d, p["body"], body_f, pw - 28):
            d.text((px + 14, ty), line, font=body_f, fill=(50, 46, 38))
            ty += 21

    d.line([24, H - 26, W - 24, H - 26], fill=RED, width=2)
    foot = font(SANS, 14)
    d.text((W // 2, H - 12), "Four stories that defined the day  ·  make.fun news-image", font=foot, fill=MUTED, anchor="mm")

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
