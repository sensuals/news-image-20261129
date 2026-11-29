#!/usr/bin/env python3
"""Draw the news-image-20261129 entry: one broadsheet image summing up
Sunday 29 November 2026 in world news.

Deterministic: no network, no randomness, no timestamps. Running this
script twice writes byte-identical PNG files.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (247, 243, 234)
INK = (20, 20, 20)
MUTED = (90, 86, 76)
RED = (176, 30, 36)
NAVY = (27, 58, 92)
GOLD = (180, 138, 44)
CARD = (255, 255, 255)
RULE = (200, 192, 175)
LIGHT = (238, 233, 220)

DJ = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DJB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
DJSB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


F_TITLE = font(DJSB, 47)
F_DATE = font(DJB, 34)
F_DATE_SM = font(DJB, 15)
F_SUB = font(DJ, 14)
F_HERO_H = font(DJB, 21)
F_HERO_S = font(DJ, 14)
F_HERO_TAG = font(DJB, 12)
F_CARD_H = font(DJB, 16)
F_CARD_S = font(DJ, 12)
F_TAG = font(DJB, 11)
F_LIST = font(DJ, 13)
F_LIST_B = font(DJB, 13)
F_NUM = font(DJB, 27)
F_NUM_L = font(DJ, 12)
F_FOOT = font(DJ, 12)
F_FOOT_B = font(DJB, 12)
F_SEC = font(DJB, 15)


def wrap(text, fnt, width, draw):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, text, fnt, x, y, width, fill, spacing=3, max_lines=None):
    lines = wrap(text, fnt, width, d)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def rrect(d, box, radius, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def ballot_icon(d, cx, cy, s, color):
    # ballot box with a tick
    bw, bh = int(s * 1.15), int(s * 0.85)
    x0, y0 = cx - bw // 2, cy - bh // 2 + int(s * 0.08)
    rrect(d, (x0, y0, x0 + bw, y0 + bh), 4, fill=color)
    d.rectangle((x0 + 4, y0 + 4, x0 + bw - 4, y0 + 8), fill=(255, 255, 255))
    d.line((x0 + bw // 2 - 6, y0 + bh // 2 + 1, x0 + bw // 2 - 1,
            y0 + bh // 2 + 7, x0 + bw // 2 + 9, y0 + bh // 2 - 7),
           fill=(255, 255, 255), width=4)


def atom_icon(d, cx, cy, s, color):
    # nucleus + three orbit ellipses rotated 0/60/120 degrees, as polygons
    import math
    a, b = s // 2, int(s * 0.22)
    for deg in (0, 60, 120):
        th = math.radians(deg)
        pts = []
        for k in range(49):
            t = 2 * math.pi * k / 48
            x = a * math.cos(t)
            y = b * math.sin(t)
            pts.append((cx + x * math.cos(th) - y * math.sin(th),
                        cy + x * math.sin(th) + y * math.cos(th)))
        d.line(pts + [pts[0]], fill=color, width=3)
    d.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=color)


def tennis_icon(d, cx, cy, s, color):
    r = s // 2
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(196, 214, 74),
              outline=color, width=2)
    d.arc((cx - r + 4, cy - r, cx + 2, cy + r), 250, 110, fill=(255, 255, 255), width=3)
    d.arc((cx - 2, cy - r, cx + r - 4, cy + r), 290, 70, fill=(255, 255, 255), width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- top red rule ----
    d.rectangle((0, 0, W, 7), fill=RED)

    # ---- masthead ----
    d.text((24, 18), "THE WORLD IN ONE DAY", font=F_TITLE, fill=INK)
    d.text((24, 78), "Sunday 29 November 2026  •  30 stories  •  7 regions",
           font=F_SUB, fill=MUTED)
    # date badge, right
    bx0, bx1 = 800, 1000
    rrect(d, (bx0, 16, bx1, 96), 6, fill=RED)
    d.text((bx0 + 16, 24), "SUNDAY", font=F_DATE_SM, fill=(255, 255, 255))
    d.text((bx0 + 16, 44), "29 NOV", font=F_DATE, fill=(255, 255, 255))
    d.text((bx0 + 16, 78), "2026", font=F_DATE_SM, fill=(255, 220, 220))

    d.line((24, 108, 1000, 108), fill=RULE, width=2)
    d.line((24, 112, 1000, 112), fill=INK, width=1)

    # ---- hero row: 3 big stories ----
    heroes = [
        ("SPAIN  •  EUROPE", "Spain votes in a snap general election",
         "38.7m voters, 350 seats. Polls 09:00-20:00 CET; PP and Vox tipped for a majority.",
         ballot_icon, NAVY),
        ("TAIWAN  •  ASIA", "Taiwan votes nuclear power back",
         "Referendum passes: 7.43m yes, 4.56m no (62%). KMT takes 11 of 22 posts; count confirmed 29 Nov.",
         atom_icon, RED),
        ("BOLOGNA  •  SPORT", "Davis Cup final: Italy v Spain",
         "15:00 CET today. Holders Italy chase a fourth straight title; "
         "Alcaraz leads Spain into a 2025 final rematch.",
         tennis_icon, GOLD),
    ]
    hx, hy, hw, hh, hg = 24, 120, 317, 172, 10
    for i, (tag, head, sub, icon, color) in enumerate(heroes):
        x0 = hx + i * (hw + hg)
        rrect(d, (x0, hy, x0 + hw, hy + hh), 8, fill=CARD, outline=RULE, width=1)
        d.rectangle((x0, hy, x0 + hw, hy + 5), fill=color)
        icon(d, x0 + 34, hy + 46, 44, color)
        d.text((x0 + 66, hy + 16), tag, font=F_HERO_TAG, fill=color)
        y = draw_wrapped(d, head, F_HERO_H, x0 + 16, hy + 76, hw - 32, INK,
                         spacing=1, max_lines=2)
        draw_wrapped(d, sub, F_HERO_S, x0 + 16, y + 4, hw - 32, MUTED,
                     spacing=2, max_lines=3)

    # ---- 10 story cards ----
    cards = [
        ("MIDDLE EAST", "Netanyahu offers rival the PM chair first",
         "Unity talks: Eisenkot would serve first in a rotation.", RED),
        ("MIDDLE EAST", "Saudi Arabia intercepts Houthi missiles",
         "Missiles aimed at airport and energy sites were shot down.", RED),
        ("UNITED KINGDOM", "UK net migration falls to lowest since 1997",
         "Lowest in almost 30 years, figures published today show.", NAVY),
        ("ASIA", "China tests new Taiwan landing tactics",
         "Coastal drills reported today as Taiwan counts its vote.", NAVY),
        ("ASIA", "Erdogan approves Mecca defence pact",
         "Turkey joins the defence pact with Pakistan and Saudi Arabia.", NAVY),
        ("SOUTH ASIA", "India moves on delimitation bill",
         "Lok Sabha seat shares frozen until 2051 under the bill.", NAVY),
        ("AMERICAS", "Two planes clip wings at Reagan airport",
         "American Airlines jets touch wingtips taxiing; no injuries.", NAVY),
        ("TECH", "AI 'could break encryption maths', warn scientists",
         "AI may have cracked maths behind secret codes, Guardian says.", NAVY),
        ("SPORT", "Pant passes Stokes as six-hitting king",
         "Pant becomes the top six-hitter in Test championship history.", GOLD),
        ("SCIENCE", "African cities are sinking fast, satellites show",
         "Lagos and Alexandria sinking faster than thought, study finds.", GOLD),
    ]
    cx, cy, cw, chh, cg, rg = 24, 298, 482, 64, 12, 8
    for i, (tag, head, sub, color) in enumerate(cards):
        col, row = i % 2, i // 2
        x0 = cx + col * (cw + cg)
        y0 = cy + row * (chh + rg)
        rrect(d, (x0, y0, x0 + cw, y0 + chh), 6, fill=CARD, outline=RULE, width=1)
        d.rectangle((x0, y0 + 6, x0 + 5, y0 + chh - 6), fill=color)
        d.text((x0 + 14, y0 + 5), tag, font=F_TAG, fill=color)
        d.text((x0 + 14, y0 + 20), head, font=F_CARD_H, fill=INK)
        draw_wrapped(d, sub, F_CARD_S, x0 + 14, y0 + 39, cw - 28, MUTED,
                     spacing=1, max_lines=2)

    # ---- also list ----
    ay = 656
    d.text((24, ay), "ALSO ON 29 NOVEMBER", font=F_SEC, fill=INK)
    d.line((24, ay + 22, 1000, ay + 22), fill=RULE, width=1)
    also = [
        ("France", "Far-right vigilantes inflamed street unrest, officials say."),
        ("Brazil", "Brazilians duped into fighting for Russia, NYT reports."),
        ("Costa Rica", "Bars UN rapporteur Albanese from entering for an award."),
        ("Falklands", "Argentina fails to stop the oil drilling project."),
        ("United Kingdom", "50+ Labour MPs call for a new assisted-dying law."),
        ("Turkey", "Halk TV 'destroyed' by officials, its owner tells BBC."),
        ("Ukraine", "Zelensky questions the 'strange' Trump-Putin friendship."),
        ("Chess", "Gukesh v Sindarov, game 4 drawn; scores level 2-2."),
        ("Football", "Arsenal v Man City headline Sunday's Premier League."),
        ("Cricket", "Nathan Lyon dropped as Australia's top spinner."),
        ("Culture", "Catherine joins a cancer support group in a film."),
        ("Culture", "Actor and comedian PJ Gallagher dies aged 51."),
        ("Tech", "Gamers use AI and leaked files to clone GTA 6."),
        ("Space", "Hera gives a first close look at DART's hole in an asteroid."),
        ("United States", "No lead in water after the Iowa blast, EPA finds."),
        ("India", "Supreme Court clears the way for Hockey India elections."),
        ("India", "Railways opens bookings for the Ayodhya-Janakpur train."),
        ("United Kingdom", "Rape-myth jury directions now mandatory."),
    ]
    ly = ay + 30
    col_w = 482
    for i, (place, text) in enumerate(also):
        col, row = i % 2, i // 2
        x0 = 24 + col * (col_w + 12)
        y0 = ly + row * 21
        prefix = place + " — "
        pw = d.textlength(prefix, font=F_LIST_B)
        # trim with ellipsis so nothing ever runs past the column edge
        while text and d.textlength(text, font=F_LIST) > col_w - pw - 2:
            text = text[:-2]
        if text and d.textlength(text, font=F_LIST) > col_w - pw - 2:
            text = text[:-1] + "…"
        d.text((x0, y0), prefix, font=F_LIST_B, fill=RED)
        d.text((x0 + pw, y0), text, font=F_LIST, fill=INK)

    # ---- numbers strip ----
    ny = 882
    d.line((24, ny, 1000, ny), fill=RULE, width=1)
    stats = [
        ("38.7m", "voters in Spain"),
        ("7.43m", "yes votes, Taiwan"),
        ("62%", "back nuclear power"),
        ("350", "seats in play"),
        ("15:00", "Davis Cup final, CET"),
    ]
    sw = (1000 - 24) / 5
    for i, (num, lab) in enumerate(stats):
        x0 = 24 + i * sw
        d.text((x0 + 8, ny + 10), num, font=F_NUM, fill=RED)
        d.text((x0 + 8, ny + 44), lab, font=F_NUM_L, fill=MUTED)
        if i:
            d.line((x0, ny + 12, x0, ny + 56), fill=RULE, width=1)

    # ---- footer: date check + sources ----
    fy = 954
    d.line((24, fy, 1000, fy), fill=INK, width=2)
    d.text((24, fy + 10), "DATE CHECK", font=F_FOOT_B, fill=RED)
    d.text((24, fy + 28),
           "Every story above happened, or was first reported, on Sunday 29 November 2026.",
           font=F_FOOT, fill=INK)
    d.text((24, fy + 46),
           "Big stories from other days (LA quake, Myanmar strikes, NZ deadlock) were left out.",
           font=F_FOOT, fill=MUTED)
    d.text((560, fy + 10), "SOURCES", font=F_FOOT_B, fill=RED)
    d.text((560, fy + 28), "BBC, Reuters, AP, The Hindu, NYT,", font=F_FOOT, fill=INK)
    d.text((560, fy + 46), "Guardian, Al Jazeera, The Times, CNN.", font=F_FOOT, fill=INK)

    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
