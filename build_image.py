#!/usr/bin/env python3
"""Build entry.png v2: the one-day world-news infographic for Sunday 29 November 2026.

Composites the Gemini Pro background illustration (assets/background.jpg:
dark navy, gold line world map, flat news icons, no text, no people) with
crisp PIL-rendered text, so every date, name and number is pixel-accurate.
Pillow only; output is a 1024x1024 PNG, well under the 1 MiB gate limit.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
WHITE = (245, 247, 250)
GREY = (205, 216, 228)     # summary text
GOLD = (232, 184, 75)      # header accent
CARD_EDGE = (120, 150, 190)  # card border

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("EUROPE / SPAIN", "Spain votes right",
     "PP takes 132 seats, Vox 52 \u2014 a 186-seat majority. "
     "S\u00e1nchez concedes; Feij\u00f3o to be PM.",
     (74, 144, 217)),
    ("UKRAINE", "Zelensky offers ceasefire",
     "Kyiv ready to halt fighting on the current front line "
     "and turn to diplomacy. Trump calls it \u201cprogress\u201d.",
     (232, 197, 71)),
    ("MIDDLE EAST / GULF", "Gulf on edge",
     "US disables a ship breaching its Iran blockade; Houthis "
     "threaten Saudi ports; Pakistan to send troops to Riyadh.",
     (224, 120, 64)),
    ("LATIN AMERICA", "Floods kill 34 in Ecuador",
     "El Ni\u00f1o rains flood coastal Ecuador and northern Peru; "
     "34 dead in Ecuador.",
     (76, 175, 125)),
    ("AFRICA", "Uganda trials mRNA Ebola vaccine",
     "Africa\u2019s first trial of an mRNA vaccine against the "
     "Bundibugyo Ebola strain begins.",
     (214, 69, 90)),
    ("ASIA", "Taiwan votes under pressure",
     "Taiwan holds elections amid Chinese military pressure.",
     (155, 126, 217)),
]

# ---- base: Gemini background, slightly dimmed for text contrast ----
img = Image.open("assets/background.jpg").convert("RGBA")
base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
base.alpha_composite(img)
dim = Image.new("RGBA", (W, H), (6, 14, 30, 45))
base.alpha_composite(dim)
d = ImageDraw.Draw(base)

# ---- header band (dark, so the title reads over the icon strip) ----
band = Image.new("RGBA", (W, 182), (8, 18, 38, 205))
base.alpha_composite(band, (0, 0))
d = ImageDraw.Draw(base)
title_f = font(FONT_BOLD, 62)
date_f = font(FONT_BOLD, 44)
d.text((40, 28), "THE WORLD IN ONE DAY", font=title_f, fill=WHITE)
d.text((40, 96), "SUNDAY 29 NOVEMBER 2026", font=date_f, fill=GOLD)
d.line([(40, 168), (984, 168)], fill=GOLD, width=4)

# ---- story grid: 2 cols x 3 rows, semi-opaque panels over the map ----
MARGIN = 40
GAP = 18
COL_W = (W - 2 * MARGIN - GAP) // 2          # 453
ROW_H = 252
TOP = 186
tag_f = font(FONT_BOLD, 21)
head_f = font(FONT_BOLD, 33)
sum_f = font(FONT_REG, 22)

for i, (region, headline, summary, colour) in enumerate(STORIES):
    col, row = i % 2, i // 2
    x0 = MARGIN + col * (COL_W + GAP)
    y0 = TOP + row * (ROW_H + GAP)
    x1, y1 = x0 + COL_W, y0 + ROW_H
    panel = Image.new("RGBA", (COL_W, ROW_H), (10, 24, 46, 218))
    mask = Image.new("L", (COL_W, ROW_H), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, COL_W, ROW_H], radius=14, fill=255)
    base.paste(panel, (x0, y0), mask)
    d = ImageDraw.Draw(base)
    d.rounded_rectangle([x0, y0, x1, y1], radius=14, outline=CARD_EDGE, width=2)
    # region tag pill (dark text on the yellow pill for contrast)
    tag_w = int(d.textlength(region, font=tag_f)) + 28
    d.rounded_rectangle([x0 + 20, y0 + 18, x0 + 20 + tag_w, y0 + 52],
                        radius=17, fill=colour)
    tag_fill = (10, 25, 48) if colour == (232, 197, 71) else (255, 255, 255)
    d.text((x0 + 34, y0 + 24), region, font=tag_f, fill=tag_fill)
    # headline (up to 2 lines)
    head_lines = wrap(d, headline, head_f, COL_W - 40)
    hy = y0 + 64
    for line in head_lines[:2]:
        d.text((x0 + 20, hy), line, font=head_f, fill=WHITE)
        hy += 38
    # summary (up to 3 lines)
    sum_lines = wrap(d, summary, sum_f, COL_W - 40)
    sy = hy + 6
    for line in sum_lines[:3]:
        d.text((x0 + 20, sy), line, font=sum_f, fill=GREY)
        sy += 29

# ---- footer ----
foot_f = font(FONT_REG, 18)
footer = "29 November 2026 \u2014 Sources: Reuters, AP, Al Jazeera, Kyiv Independent"
d.text((40, 992), footer, font=foot_f, fill=GREY)

out = base.convert("RGB")
out.save("entry.png", format="PNG", optimize=True)
print("saved entry.png", out.size)
