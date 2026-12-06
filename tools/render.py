#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024 PNG).

One image, six stories, all verified as happening or first reported on
Sunday 6 December 2026. Code-drawn with PIL so every label stays legible.
Run:  python3 tools/render.py   (writes entry.png next to submit-repo root)
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (24, 28, 38)
NAVY = (18, 32, 62)
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)
GREY = (90, 96, 108)
CARD = (255, 255, 255)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning lines that fit `width` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_burst(d, cx, cy, r, colour):
    """Explosion / blast star."""
    import math
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=colour)


def draw_columns(d, cx, top, colour):
    """Parliament: pediment + three columns."""
    d.polygon([(cx - 52, top + 26), (cx + 52, top + 26), (cx, top)], fill=colour)
    d.rectangle([cx - 56, top + 26, cx + 56, top + 34], fill=colour)
    for dx in (-38, 0, 38):
        d.rectangle([cx + dx - 8, top + 38, cx + dx + 8, top + 92], fill=colour)
    d.rectangle([cx - 56, top + 92, cx + 56, top + 100], fill=colour)


def draw_tower(d, cx, top, colour):
    """Riyadh tower: cone-topped skyscraper."""
    d.polygon([(cx - 26, top + 96), (cx + 26, top + 96), (cx, top)], fill=colour)
    d.rectangle([cx - 26, top + 40, cx + 26, top + 96], fill=colour)
    d.ellipse([cx - 6, top + 8, cx + 6, top + 20], fill=colour)


def draw_cross(d, cx, cy, r, colour):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
    d.rectangle([cx - 9, cy - 30, cx + 9, cy + 30], fill=WHITE)
    d.rectangle([cx - 30, cy - 9, cx + 30, cy + 9], fill=WHITE)


def draw_drum(d, cx, cy, colour):
    """Ballot drum with a marble."""
    d.ellipse([cx - 46, cy - 12, cx + 46, cy + 14], fill=(168, 118, 186))
    d.rectangle([cx - 46, cy, cx + 46, cy + 44], fill=colour)
    d.ellipse([cx - 46, cy + 30, cx + 46, cy + 56], fill=colour)
    d.ellipse([cx - 14, cy - 44, cx + 14, cy - 16], fill=GOLD, outline=INK, width=3)


def draw_phone(d, cx, cy, colour):
    d.rounded_rectangle([cx - 34, cy - 52, cx + 34, cy + 52], radius=12,
                        fill=colour, outline=INK, width=3)
    d.rectangle([cx - 24, cy - 30, cx + 24, cy + 30], fill=WHITE)
    d.line([cx - 26, cy - 34, cx + 26, cy + 34], fill=(200, 40, 40), width=7)


# (tag, accent, headline, body, source, icon)
STORIES = [
    ("GAZA  ·  TOP STORY", (178, 34, 34),
     "HAMAS CHIEF KILLED IN GAZA STRIKE",
     "Israel says it killed Hamas armed-wing chief Nafiz Sobaih in an "
     "overnight Gaza City strike.",
     "Reuters / AP", "burst"),
    ("ISRAEL", (18, 32, 62),
     "EISENKOT'S MIDNIGHT DEADLINE",
     "He must tell the president he has a government, or seek two more weeks.",
     "Reuters / AP", "columns"),
    ("YEMEN  ·  SAUDI ARABIA", (146, 94, 8),
     "HOUTHI DRONE DOWNED; 8 KILLED",
     "The coalition downs a Houthi drone aimed at Riyadh; 8 die in Sanaa "
     "strikes, the Houthis say.",
     "IANS / Xinhua", "tower"),
    ("DR CONGO", (26, 110, 60),
     "EBOLA AID WORKERS KILLED",
     "Two workers moving Ebola supplies die in an armed attack, the WHO "
     "chief says.",
     "Reuters", "cross"),
    ("GAMBIA", (120, 58, 140),
     "BARROW LEADS EARLY COUNT",
     "The president leads with 49% of votes tallied in the marble-ballot "
     "vote; the result is due tonight.",
     "IEC count / AFP", "drum"),
    ("AUSTRALIA  ·  TECH", (14, 110, 150),
     "META CUTS 1.5M TEEN ACCOUNTS",
     "Meta removed 1,536,000 under-16 accounts in year one of Australia's "
     "social-media ban.",
     "Reuters", "phone"),
]

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 112], fill=NAVY)
d.rectangle([0, 112, W, 118], fill=GOLD)
f_kicker = font(BOLD, 26)
kick = "T H E   W O R L D   I N   O N E   D A Y"
d.text(((W - d.textlength(kick, font=f_kicker)) / 2, 12), kick,
       font=f_kicker, fill=GOLD)
f_date = font(BOLD, 56)
date = "SUNDAY 6 DECEMBER 2026"
d.text(((W - d.textlength(date, font=f_date)) / 2, 44), date,
       font=f_date, fill=WHITE)

# ---- story grid: 3 cols x 2 rows ----
M, GAP = 16, 14
TOP = 132
cw = (W - 2 * M - 2 * GAP) // 3
ch = (H - TOP - M - GAP) // 2
f_tag = font(BOLD, 19)
f_head = font(BOLD, 31)
f_body = font(REG, 22)
f_src = font(REG, 16)

for i, (tag, accent, head, body, src, icon) in enumerate(STORIES):
    x = M + (i % 3) * (cw + GAP)
    y = TOP + (i // 3) * (ch + GAP)
    d.rounded_rectangle([x, y, x + cw, y + ch], radius=10, fill=CARD)
    d.rectangle([x, y, x + cw, y + 8], fill=accent)
    # tag
    d.text((x + 18, y + 22), tag, font=f_tag, fill=accent)
    # icon
    cx, cy = x + cw // 2, y + 106
    if icon == "burst":
        draw_burst(d, cx, cy, 52, accent)
    elif icon == "columns":
        draw_columns(d, cx, cy - 48, accent)
    elif icon == "tower":
        draw_tower(d, cx, cy - 52, accent)
    elif icon == "cross":
        draw_cross(d, cx, cy, 46, accent)
    elif icon == "drum":
        draw_drum(d, cx, cy, accent)
    elif icon == "phone":
        draw_phone(d, cx, cy, accent)
    # headline
    lines = wrap(d, head, f_head, cw - 36)
    hy = y + 172
    for ln in lines:
        d.text((x + 18, hy), ln, font=f_head, fill=INK)
        hy += 36
    # body
    blines = wrap(d, body, f_body, cw - 36)
    by = hy + 8
    for ln in blines[:4]:
        d.text((x + 18, by), ln, font=f_body, fill=(52, 58, 70))
        by += 27
    # source
    d.text((x + 18, y + ch - 30), src, font=f_src, fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
