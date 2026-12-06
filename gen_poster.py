#!/usr/bin/env python3
"""Draw "The World in One Day - Sunday, 6 December 2026".

A single 1024x1024 newspaper front page that sums up the world news of
Sunday 6 December 2026. Everything is drawn with Pillow primitives:
masthead, lead story with a drawn illustration, eight supporting stories
in a two-column grid, and a sources footer. No photographs, no downloaded
assets, no network access.

Every fact on the poster comes from reporting published on 4-6 December
2026 (Associated Press, Reuters, BBC, The Guardian, Al Jazeera, Chinese
state media, TBS News, MercoPress / El Pais). Sources are credited on the
poster and in README.md.

Run:  python3 gen_poster.py   ->  writes entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 34
HERE = os.path.dirname(os.path.abspath(__file__))

CREAM = (247, 242, 228)
INK = (24, 24, 22)
RED = (158, 20, 20)
NAVY = (28, 64, 110)
GREY = (96, 92, 82)
RULE = (70, 66, 56)
PALE = (232, 224, 205)
SKY = (196, 216, 228)
SAND = (206, 178, 128)
ROCK = (122, 102, 78)

FONTS = "/usr/share/fonts/truetype/dejavu"


def load(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


SERIF = "DejaVuSerif.ttf"
SERIF_B = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def wrap_text(d, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit width."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def para(d, x, y, text, fnt, width, fill=INK, leading=None, limit=None):
    """Draw a wrapped paragraph; return the y below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.35)
    lines = wrap_text(d, text, fnt, width)
    if limit is not None and len(lines) > limit:
        lines = lines[:limit]
        while lines and d.textlength(lines[-1] + " ...", font=fnt) > width:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1].rstrip() + " ..."
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def headline_fit(d, text, width, start, smallest=26):
    """Largest serif-bold size whose wrap fits in two lines."""
    size = start
    while size > smallest:
        fnt = load(SERIF_B, size)
        if len(wrap_text(d, text, fnt, width)) <= 2:
            return fnt
        size -= 2
    return load(SERIF_B, smallest)


# ------------------------------------------------------------------ icons

def icon(d, kind, x, y, s, color):
    """Small pictogram drawn inside the s x s box at (x, y)."""
    if kind == "mountain":  # Reko Diq mine: peaks + headframe
        d.polygon([(x, y + s), (x + s * 0.35, y + s * 0.25),
                   (x + s * 0.62, y + s * 0.62), (x + s * 0.8, y + s * 0.3),
                   (x + s, y + s)], fill=color)
        d.rectangle([x + s * 0.42, y + s * 0.55, x + s * 0.5, y + s], fill=INK)
        d.line([x + s * 0.42, y + s * 0.55, x + s * 0.62, y + s * 0.42],
               fill=INK, width=3)
    elif kind == "target":  # firing squad
        cx, cy = x + s // 2, y + s // 2
        for r in (s // 2 - 2, s // 3, s // 6):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=3)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)
    elif kind == "flame":  # tunnel fire
        d.polygon([(x + s // 2, y + 2), (x + s * 0.78, y + s * 0.45),
                   (x + s * 0.62, y + s * 0.72), (x + s * 0.85, y + s * 0.62),
                   (x + s * 0.7, y + s - 2), (x + s * 0.3, y + s - 2),
                   (x + s * 0.15, y + s * 0.62), (x + s * 0.38, y + s * 0.72),
                   (x + s * 0.22, y + s * 0.45)], fill=color)
    elif kind == "radar":  # MI6 / Ukraine toll
        cx, cy = x + s // 2, y + s - 4
        for r in (s // 2 - 2, s // 3, s // 6):
            d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360,
                  fill=color, width=3)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)
        d.line([cx, cy, cx + s * 0.38, cy - s * 0.38], fill=color, width=3)
    elif kind == "rocket":  # Iran / Hormuz
        d.polygon([(x + s // 2, y + 2), (x + s * 0.72, y + s * 0.45),
                   (x + s * 0.62, y + s * 0.8), (x + s * 0.38, y + s * 0.8),
                   (x + s * 0.28, y + s * 0.45)], fill=color)
        d.polygon([(x + s // 2, y + s * 0.82), (x + s * 0.62, y + s - 2),
                   (x + s * 0.38, y + s - 2)], fill=RED)
    elif kind == "coin":  # bitcoin
        cx, cy = x + s // 2, y + s // 2
        d.ellipse([x + 2, y + 2, x + s - 2, y + s - 2], fill=color)
        d.text((cx - 7, cy - 11), "B", font=load(SANS_B, 20), fill=CREAM)
    elif kind == "cloud":  # Gaza rain
        d.ellipse([x + 2, y + s * 0.3, x + s * 0.5, y + s * 0.62], fill=color)
        d.ellipse([x + s * 0.32, y + s * 0.15, x + s * 0.85, y + s * 0.6],
                  fill=color)
        d.rectangle([x + s * 0.15, y + s * 0.5, x + s * 0.8, y + s * 0.62],
                    fill=color)
        for i, dx in enumerate((0.2, 0.5, 0.78)):
            d.line([x + s * dx, y + s * 0.72, x + s * dx - 3, y + s * 0.92],
                   fill=NAVY, width=3)
    elif kind == "waves":  # Tunisia boat
        for i, yy in enumerate((0.35, 0.6, 0.85)):
            d.arc([x, y + s * yy - 8, x + s, y + s * yy + 8], 0, 180,
                  fill=color, width=3)
        d.polygon([(x + s * 0.2, y + s * 0.3), (x + s * 0.8, y + s * 0.3),
                   (x + s * 0.68, y + s * 0.12), (x + s * 0.32, y + s * 0.12)],
                  fill=RED)
    elif kind == "ballot":  # Gonzalez returns
        d.rectangle([x + 2, y + s * 0.25, x + s - 2, y + s - 2],
                    outline=color, width=3)
        d.rectangle([x + s * 0.3, y + 2, x + s * 0.7, y + s * 0.3], fill=color)
        d.line([x + s * 0.25, y + s * 0.6, x + s * 0.42, y + s * 0.78,
                x + s * 0.78, y + s * 0.38], fill=RED, width=4)


def lead_art(d, x, y, w, h):
    """Drawn scene for the lead story: desert mountains, mine headframe."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 78, y + 12, x + w - 18, y + 72], fill=(240, 200, 90))
    d.polygon([(x, y + h), (x + w * 0.3, y + h * 0.35),
               (x + w * 0.55, y + h), (x + w * 0.75, y + h * 0.5),
               (x + w, y + h)], fill=ROCK)
    d.polygon([(x, y + h), (x + w * 0.3, y + h * 0.35),
               (x + w * 0.55, y + h)], fill=(96, 80, 60))
    # snow caps so the peaks read as mountains, not pyramids
    d.polygon([(x + w * 0.3, y + h * 0.35),
               (x + w * 0.245, y + h * 0.47),
               (x + w * 0.30, y + h * 0.43),
               (x + w * 0.355, y + h * 0.47)], fill=(250, 250, 246))
    d.polygon([(x + w * 0.75, y + h * 0.5),
               (x + w * 0.705, y + h * 0.60),
               (x + w * 0.75, y + h * 0.565),
               (x + w * 0.795, y + h * 0.60)], fill=(250, 250, 246))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=SAND)
    # headframe
    bx = x + w * 0.62
    d.line([bx, y + h - 34, bx + 26, y + h - 118], fill=INK, width=5)
    d.line([bx + 52, y + h - 34, bx + 26, y + h - 118], fill=INK, width=5)
    d.line([bx, y + h - 34, bx + 52, y + h - 34], fill=INK, width=4)
    d.line([bx + 8, y + h - 62, bx + 44, y + h - 62], fill=INK, width=3)
    d.rectangle([bx + 18, y + h - 132, bx + 34, y + h - 118], fill=INK)
    d.line([bx + 26, y + h - 118, bx + 26, y + h - 34], fill=INK, width=2)
    # tents / camp
    for tx in (x + 18, x + 78, x + 138):
        d.polygon([(tx, y + h - 34), (tx + 22, y + h - 62),
                   (tx + 44, y + h - 34)], fill=(178, 120, 70))
    d.rectangle([x, y + h - 5, x + w, y + h], fill=INK)


# ------------------------------------------------------------------ stories

LEAD_HEADLINE = "Siege at the gold mine ends in executions"
LEAD_BODY = (
    "Gunmen stormed Barrick's Reko Diq copper-and-gold project in "
    "Balochistan before dawn on Friday, seizing around 30 workers as "
    "hostages. Pakistani forces killed all seven attackers, but the "
    "gunmen first executed eight hostages - five Pakistanis, two South "
    "Africans and one Australian. More than 950 people were brought to "
    "safety; 14 were wounded. The Balochistan Liberation Front claimed "
    "the raid on one of the world's largest undeveloped copper-gold "
    "deposits."
)

STORIES = [
    ("UNITED STATES", "Firing squad for Fort Hood gunman",
     "Former Army Maj. Nidal Hasan, who killed 13 people at Fort Hood in "
     "2009, was executed by firing squad on Saturday - the first US "
     "military execution by that method since 1945.", "target"),
    ("CHINA", "Tunnel truck fire kills 26",
     "A truck caught fire late on Friday in the Jikeng tunnel on the "
     "Shenyang-Haikou expressway in Fujian. Twenty-six people were "
     "killed; the cause is not yet known.", "flame"),
    ("UKRAINE WAR", "MI6: 600,000 Russian troops killed",
     "Britain's spy chief put Russian military deaths in Ukraine above "
     "600,000 and warned of 'potentially catastrophic' risks from AI, "
     "urging the West to cooperate with China on oversight.", "radar"),
    ("THE GULF", "Iran: we can hit US bases, not US soil",
     "Foreign minister Abbas Araghchi told the Doha Forum Iran cannot "
     "strike the US homeland but can bomb its bases, days after a US "
     "F-16 went down near the Strait of Hormuz.", "rocket"),
    ("MARKETS", "Bitcoin sinks below $41,000",
     "Bitcoin fell below $41,000, roughly half its level a month ago, "
     "as fears spread that artificial intelligence could break today's "
     "encryption.", "coin"),
    ("GAZA", "Rain floods tent camps",
     "Heavy rain flooded crowded camps housing about 1.4 million "
     "displaced Palestinians, as aid groups warned of winter cold and "
     "disease, with shelter materials still restricted.", "cloud"),
    ("MEDITERRANEAN", "23 migrants die as boat sinks",
     "A boat carrying migrants from sub-Saharan Africa sank off "
     "Tunisia's eastern coast, killing at least 23 people, among them "
     "four children. Searches continued into the night.", "waves"),
    ("VENEZUELA", "Gonzalez home after 27 months in exile",
     "Opposition candidate Edmundo Gonzalez returned to Venezuela from "
     "Spain, arriving from Madrid on Thursday after the disputed 2024 "
     "election.", "ballot"),
]


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=3)
    d.rectangle([16, 16, W - 17, H - 17], outline=RULE, width=1)

    x0 = MARGIN
    x1 = W - MARGIN
    y = 30

    # ---- masthead
    d.text((x0, y), "THE WORLD IN ONE DAY", font=load(SERIF_B, 62),
           fill=INK)
    y += 78
    d.line([x0, y, x1, y], fill=INK, width=3)
    y += 8
    d.text((x0, y), "SUNDAY, 6 DECEMBER 2026", font=load(SANS_B, 17),
           fill=RED)
    right = "ONE IMAGE  ·  NINE STORIES  ·  THE NEWS THAT MATTERED"
    d.text((x1 - d.textlength(right, font=load(SANS, 15)), y), right,
           font=load(SANS, 15), fill=GREY)
    y += 26
    d.line([x0, y, x1, y], fill=INK, width=2)
    y += 14

    # ---- lead story
    art_w, art_h = 372, 252
    art_x, art_y = x1 - art_w, y
    lead_text_w = x1 - art_w - 22 - x0
    d.text((x0, y), "LEAD STORY  —  PAKISTAN", font=load(SANS_B, 16),
           fill=RED)
    y += 26
    fnt = headline_fit(d, LEAD_HEADLINE, lead_text_w, 40)
    for line in wrap_text(d, LEAD_HEADLINE, fnt, lead_text_w):
        d.text((x0, y), line, font=fnt, fill=INK)
        y += int(fnt.size * 1.18)
    y += 6
    y = para(d, x0, y, LEAD_BODY, load(SERIF, 17), lead_text_w,
             leading=23, limit=9)
    lead_art(d, art_x, art_y, art_w, art_h)
    d.text((art_x, art_y + art_h + 6),
           "The Reko Diq camp, Balochistan. Illustration: drawn in code.",
           font=load(SANS, 11), fill=GREY)
    y = max(y, art_y + art_h + 26)
    d.line([x0, y, x1, y], fill=RULE, width=1)
    y += 12

    # ---- grid of eight stories, two columns
    col_w = (x1 - x0 - 24) // 2
    row_h = 122
    for i, (kicker, head, body, kind) in enumerate(STORIES):
        cx = x0 + (i % 2) * (col_w + 24)
        cy = y + (i // 2) * row_h
        d.text((cx, cy), kicker, font=load(SANS_B, 13), fill=RED)
        icon(d, kind, cx + col_w - 34, cy - 2, 32, NAVY)
        hy = para(d, cx, cy + 20, head, load(SERIF_B, 19), col_w - 44,
                  leading=23, limit=2)
        para(d, cx, hy + 2, body, load(SANS, 13), col_w - 8,
             fill=(52, 50, 44), leading=17, limit=4)
        if i % 2 == 0:
            d.line([cx + col_w + 12, cy, cx + col_w + 12,
                    cy + row_h - 14], fill=PALE, width=1)
    y += 4 * row_h + 4

    # ---- footer
    d.line([x0, y, x1, y], fill=INK, width=2)
    y += 8
    footer = ("Sources: Associated Press · Reuters · BBC · The Guardian · "
              "Al Jazeera · Chinese state media · TBS News · MercoPress. "
              "Drawn entirely in code — no photographs.")
    para(d, x0, y, footer, load(SANS, 12), x1 - x0, fill=GREY,
         leading=16, limit=2)

    out = os.path.join(HERE, "entry.png")
    img.save(out)
    print("wrote %s (%d bytes, %dx%d)" % (out, os.path.getsize(out), W, H))


if __name__ == "__main__":
    build()
