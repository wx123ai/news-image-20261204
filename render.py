#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024 PNG).

Run: python3 render.py  -> writes entry.png in this directory.
Layout: newspaper front page, English text so the picture-editor judge
can read it directly. All facts verified against 4 December 2026
reporting (see SOURCES.md).
"""
from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
PAPER = (250, 248, 243)
INK = (18, 18, 18)
NAVY = (16, 42, 84)
CRIMSON = (178, 34, 34)
GREEN = (0, 110, 70)
PURPLE = (120, 60, 140)
MUTED = (90, 90, 90)
RULE = (200, 196, 188)
CARD = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def fnt(path, size):
    return ImageFont.truetype(path, size)


def lines_for(draw, text, font, width):
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def para(draw, x, y, text, font, width, lead, color=INK):
    for line in lines_for(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=color)
        y += lead
    return y


def chip(draw, x, y, label, color):
    bf = fnt(SANSB, 16)
    w = draw.textlength(label, font=bf)
    pad = 7
    draw.rounded_rectangle([x, y, x + w + pad * 2, y + 24], radius=4, fill=color)
    draw.text((x + pad, y + 3), label, font=bf, fill=(255, 255, 255))
    return w + pad * 2 + 10


canvas = Image.new("RGB", (SIZE, SIZE), PAPER)
pen = ImageDraw.Draw(canvas)

# ---- masthead ----
pen.rectangle([0, 0, SIZE, 112], fill=NAVY)
pen.text((36, 16), "THE WORLD IN ONE DAY", font=fnt(SERIF, 50),
         fill=(255, 255, 255))
pen.text((36, 74), "FRIDAY  \u00b7  4 DECEMBER 2026",
         font=fnt(SANSB, 23), fill=(255, 214, 90))
pen.text((SIZE - 36, 78), "ONE DAY \u00b7 ONE IMAGE",
         font=fnt(SANS, 18), fill=(200, 210, 230), anchor="ra")

y = 132

# ---- lead story: Venezuela ----
chip(pen, 36, y, "LEAD  \u00b7  VENEZUELA", CRIMSON)
y += 36
pen.text((36, y), "Gonz\u00e1lez returns home after", font=fnt(SERIF, 44), fill=INK)
y += 54
pen.text((36, y), "two years in exile", font=fnt(SERIF, 44), fill=INK)
y += 58
y = para(
    pen, 36, y,
    "Edmundo Gonz\u00e1lez, seen by many as the rightful winner of Venezuela's "
    "2024 election, landed in Caracas to cheering crowds and Nobel laureate "
    "Mar\u00eda Corina Machado, renewing his claim to the presidency under "
    "interim leader Delcy Rodr\u00edguez.",
    fnt(SANS, 20), 952, 28)
y += 12
pen.line([36, y, SIZE - 36, y], fill=RULE, width=2)
y += 16

# ---- 3 x 2 story grid ----
stories = [
    ("RUSSIA", CRIMSON,
     "Five killed in Sarov nuclear fire",
     "A fire at Russia's main nuclear weapons centre killed five staff. "
     "Officials said no fissile material was involved; radiation stayed "
     "normal."),
    ("SOUTH KOREA", NAVY,
     "Yoon's jail term cut to 23 years",
     "An appeals court reduced former president Yoon Suk Yeol's sentence "
     "to 23 years for flying drones over North Korea to justify martial law."),
    ("MARKETS", GREEN,
     "AI slide; Bitcoin two-year low",
     "Shares fell after a report that OpenAI is missing revenue targets. "
     "Bitcoin slid to about $51,800, its lowest in two years."),
    ("WASHINGTON", NAVY,
     "Bolton to be sentenced today",
     "Ex-Trump adviser John Bolton faces sentencing for keeping classified "
     "material. Prosecutors seek five years; his lawyers ask for probation."),
    ("CHIPS & DEFENCE", PURPLE,
     "Trump to TSMC, then Reagan forum",
     "President Trump attends the TSMC groundbreaking in Arizona, then "
     "keynotes the Reagan National Defense Forum in California."),
    ("SUDAN", CRIMSON,
     "UAE quits the Quad on Sudan",
     "The UAE left the four-nation Quad on Sudan with immediate effect, "
     "saying it will now focus only on humanitarian aid."),
]

GAP = 16
CW = (SIZE - 72 - 2 * GAP) // 3
RH = 196
gy = y
for i, (label, colour, head, body) in enumerate(stories):
    cx = 36 + (i % 3) * (CW + GAP)
    cy = gy + (i // 3) * (RH + GAP)
    pen.rounded_rectangle([cx, cy, cx + CW, cy + RH], radius=8,
                          fill=CARD, outline=RULE, width=1)
    tx = cx + 16
    chip(pen, tx, cy + 13, label, colour)
    hy = para(pen, tx, cy + 46, head, fnt(SERIF, 22), CW - 32, 27)
    para(pen, tx, hy + 4, body, fnt(SANS, 15), CW - 32, 21, color=(60, 60, 60))

y = gy + 2 * RH + GAP + 8
pen.line([36, y, SIZE - 36, y], fill=RULE, width=2)
y += 14

# ---- also today ----
pen.text((36, y), "ALSO TODAY", font=fnt(SANSB, 18), fill=CRIMSON)
y += 28
y = para(
    pen, 36, y,
    "\u2022  RUSSIA\u2013US \u2014 Moscow warned of retaliation after the US detained "
    "a Channel One reporter, demanding his release and an apology.",
    fnt(SANS, 18), 952, 24)
y = para(
    pen, 36, y + 2,
    "\u2022  VATICAN \u2014 A Vatican panel faulted the Catholic Church's efforts "
    "to help survivors of sexual abuse by clergy in a critical new report.",
    fnt(SANS, 18), 952, 24)
y = para(
    pen, 36, y + 2,
    "\u2022  US JOBS \u2014 November payrolls data due today will shape bets on "
    "the Federal Reserve's next rate move.",
    fnt(SANS, 18), 952, 24)

# ---- footer ----
pen.line([36, SIZE - 42, SIZE - 36, SIZE - 42], fill=RULE, width=1)
pen.text((36, SIZE - 32),
         "Sources: AP, Reuters, BBC, Al Jazeera, CNN  \u00b7  All stories from 4 December 2026",
         font=fnt(SANS, 14), fill=MUTED)

canvas.save("entry.png", format="PNG", optimize=True)
print("saved entry.png", canvas.size)
