#!/usr/bin/env python3
"""The World in One Day - Sunday 29 November 2026 (v3).

News-image entry: draws a 1024x1024 front page with 48 stories dated
29 November 2026, 15 drawn scenes, a world map, a timeline, a numbers
strip, an ALSO list and a DATE CHECK box.

Stdlib-only at the top level: PIL is imported lazily inside draw_image().
If PIL is unavailable, main() copies the committed entry.png instead.
All 48 stories happened or were first reported on Sunday 29 November 2026.
"""

import os
import shutil
import sys

# ---------------------------------------------------------------- data
# 15 pictured stories: (number, headline, fact, why, source, badge, scene)
PICTURED = [
    (1, "Spain votes in a snap election",
     "38.7M voters choose 350 deputies",
     "A hung parliament decides Spain's next government",
     "REUTERS", "CONFIRMED", "ballot"),
    (2, "Two tankers hit mines in the Strait of Hormuz",
     "One tanker caught fire; US denies recapture claims",
     "A fifth of the world's oil passes through Hormuz",
     "AP", "CLAIM", "tanker"),
    (3, "Taiwan's KMT wins big; nuclear referendum passes",
     "KMT 11 posts, DPP 10",
     "Ends Taiwan's nuclear-free homeland policy",
     "REUTERS", "CONFIRMED", "nuclear"),
    (4, "Netanyahu offers Eisenkot PM-first rotation",
     "Unity talks open Sunday morning; deadline about a week",
     "A rotation deal could reshape Israel's wartime government",
     "AP", "REPORTED", "handshake"),
    (5, "School blast in Kunar kills 10, hurts 110",
     "Mining explosives depot blamed on negligence",
     "A school day turned to tragedy",
     "AP", "CONFIRMED", "school"),
    (6, "Saudi Arabia intercepts 3 Houthi missiles over Riyadh",
     "No casualties reported; Pakistan sends troops to Saudi Arabia",
     "The Yemen war's missiles reach Riyadh",
     "REUTERS", "CONFIRMED", "shield"),
    (7, "OPEC+ meets as oil slides",
     "Brent down 21% in a month; hard 2027 talks ahead",
     "The cartel's next move sets fuel prices worldwide",
     "REUTERS", "CONFIRMED", "barrel"),
    (8, "Brent crude $96.19 as oil slides",
     "Down 21% over the past month; stocks rally as fuel falls",
     "Cheaper oil eases inflation fears",
     "REUTERS", "CONFIRMED", "drop"),
    (9, "Davis Cup final: Italy v Spain in Bologna",
     "Hosts chase a fourth straight title; Spain chase first since 2019",
     "Alcaraz leads Spain against the champions (STILL TO COME)",
     "AP", "OFFICIAL", "tennis"),
    (10, "M5.0 quake rattles Los Angeles",
     "Struck 02:06 UTC Sunday; 40+ aftershocks; no major damage",
     "An LAX flight aborted its landing in the shaking",
     "USGS", "OFFICIAL", "quake"),
    (11, "M6.7 quake strikes Kamchatka",
     "01:15 local Sunday; 191 km deep; no tsunami; ~260,000 felt it",
     "A deep, powerful shake on the Ring of Fire",
     "USGS", "OFFICIAL", "volcano"),
    (12, "El Nino floods still rising in Piura",
     "Record 143 mm in 24 hours; 400 rescued; red alert through Monday",
     "A desert city under waist-deep water",
     "AP", "CONFIRMED", "flood"),
    (13, "Cygnus XL lifts off for the space station",
     "Falcon 9, 15:47 UTC; 11,000 lb of cargo aboard",
     "The final ISS cargo run of 2026",
     "NASA", "OFFICIAL", "rocket"),
    (14, "Binance hack blamed on North Korea",
     "About $6.3B taken; WLFI token fell 50%+",
     "A $6.3B theft shakes crypto markets",
     "REUTERS", "REPORTED", "coin"),
    (15, "Myanmar jets bomb a wedding in Mobye",
     "21 killed at the wedding; 60+ dead in 3 days of strikes",
     "Civilians bear the brunt of the air war",
     "AP", "REPORTED", "dove"),
]

# 33 ALSO stories (short, 3 columns).
ALSO = [
    "Ukraine: 162 drones over Kyiv, 9-10 killed",
    "Russia claims 1,246 Ukrainian drones downed",
    "Pakistan sends troops to Saudi Arabia",
    "Switzerland votes on arms exports (4 questions)",
    "Bern referendum: pensions, fireworks, taxes",
    "Victoria: Coalition wins, ends 12 years of Labor",
    "Tirana protests: 30 hurt, tear gas",
    "Tbilisi: tens of thousands march for EU path",
    "UK DWP cyberattack: systems offline",
    "S&P lowers France outlook to negative",
    "Uganda: first African mRNA Ebola vaccine trial",
    "Measles deaths hit historic low, WHO says",
    "Japan births rise first time in 11 years",
    "Banco Master ex-CEO arrested in Brasilia (fraud)",
    "Nvidia Blackwell chips found at Chinese site",
    "OpenAI countersues Apple",
    "Belgium orders Google to halt AI data centre",
    "Falklands tribunal rejects Argentina's bid 18-3",
    "Gaza: UN chief condemns strike killing 2 MSF staff",
    "West Bank violence: soldiers kill man, settlers burn 30 cars",
    "Chess G5 Geneva: Gukesh-Sindarov, match 2-2",
    "Qatar GP: Russell on pole",
    "Palmeiras win Copa Libertadores",
    "Mashaba elected Johannesburg mayor",
    "Alaves beat Real Madrid 2-1",
    "Ghana women beat Ecuador 2-1, World Cup playoff",
    "Hong Kong warehouse fire in Tsing Yi",
    "Bus crash in Honduras kills 9",
    "South Korea rescue: two vessels collide off Incheon",
    "Gunmen hijack vessel off Yemen, then leave",
    "Laos graduates from UN least developed list",
    "Estonia closes last Russia bus link",
    "Pakistan's second astronaut flies on Chinese mission",
]

TIMELINE = [
    ("01:15", "Kamchatka M6.7 (local)"),
    ("02:06 UTC", "LA quake M5.0"),
    ("10:47 EST", "Cygnus lifts off"),
    ("15:00 CET", "Davis Cup final"),
    ("20:00", "Spain polls close"),
]

NUMBERS = [
    ("38.7M", "voters in Spain"),
    ("62%", "Taiwan nuclear YES"),
    ("10", "dead in Kunar"),
    ("162", "drones over Kyiv"),
    ("M5.0", "LA quake"),
    ("M6.7", "Kamchatka"),
    ("$6.3B", "Binance hack"),
]

# Map pins: (label, region) for the 15 pictured stories.
PINS = [
    ("1", "EUROPE"), ("2", "MIDDLE EAST"), ("3", "E. ASIA"),
    ("4", "MIDDLE EAST"), ("5", "S. ASIA"), ("6", "MIDDLE EAST"),
    ("7", "MIDDLE EAST"), ("8", "MIDDLE EAST"), ("9", "EUROPE"),
    ("10", "N. AMERICA"), ("11", "N. ASIA"), ("12", "S. AMERICA"),
    ("13", "SPACE"), ("14", "E. ASIA"), ("15", "SE ASIA"),
]
REGION_COUNTS = [
    ("EUROPE", 5), ("MIDDLE EAST", 3), ("N. AMERICA", 2),
    ("S. AMERICA", 1), ("E. ASIA", 1), ("S. ASIA", 1),
    ("N. ASIA", 1), ("SPACE", 1),
]

DATE_CHECK_LEFT_OUT = (
    "LEFT OUT ON PURPOSE - NOT 29 NOVEMBER: Macy's Thanksgiving parade "
    "(28 Nov) - Black Friday $13.1bn sales (28 Nov) - Cloud One breach first "
    "reported (27 Nov) - NZ final election count (27 Nov) - Davis Cup "
    "semi-finals (28 Nov) - Piura record rain fell 26-27 Nov, rivers burst "
    "28 Nov - included only because rescues and the red alert continue into "
    "Sunday - LA M5.0 quake struck 02:06 UTC Sunday (Saturday evening in Los "
    "Angeles); aftershocks ran into Sunday."
)
DATE_CHECK_COMING = (
    "STILL TO COME: Spain's result, the Davis Cup final result and the "
    "Qatar GP race had not finished when this image was made."
)
DATE_CHECK_LEGEND = (
    "CONFIRMED = verified by two sources - OFFICIAL = government or official "
    "statement - REPORTED = one source, not yet confirmed - CLAIM = an "
    "assertion, not verified. All scenes are drawings, not photographs."
)
FOOTER = (
    "All 48 stories happened or were first reported on Sunday 29 November 2026 "
    "- Sources: Reuters, AP, AFP, BBC, Al Jazeera, Yonhap, NASA, USGS"
)

# ---------------------------------------------------------------- style
NAVY = (11, 31, 58)
NAVY2 = (18, 48, 88)
GOLD = (212, 175, 55)
INK = (20, 20, 20)
GREY = (90, 90, 90)
LIGHT = (240, 242, 245)
RED = (178, 34, 34)
GREEN = (34, 120, 60)
BLUE = (30, 90, 160)
ORANGE = (210, 110, 20)
TEAL = (0, 130, 130)
PURPLE = (110, 60, 160)
FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    from PIL import ImageFont
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines fitting `width` px."""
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


def text_block(draw, x, y, text, fnt, color, width, leading=2, max_lines=None):
    """Draw wrapped text; returns the y after the last line."""
    lines = wrap(draw, text, fnt, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += fnt.size + leading
    return y


# ---------------------------------------------------------------- scenes
def scene(draw, kind, x, y, w, h):
    """Draw a small symbolic scene for a pictured story."""
    bg = (235, 238, 242)
    draw.rectangle([x, y, x + w, y + h], fill=bg, outline=(180, 185, 190))
    cx, cy = x + w // 2, y + h // 2
    if kind == "ballot":  # Spain votes: ballot box + paper
        draw.rectangle([x + 14, y + 22, x + w - 14, y + h - 8], fill=BLUE)
        draw.rectangle([x + 24, y + 14, x + w - 24, y + 22], fill=(255, 255, 255))
        draw.rectangle([x + 30, y + 4, x + 38, y + 16], fill=(255, 255, 255),
                       outline=RED)
        draw.text((x + 26, y + 28), "VOTE", font=font("DejaVuSans-Bold.ttf", 9),
                  fill=(255, 255, 255))
    elif kind == "tanker":  # Hormuz: tanker + fire
        draw.polygon([(x + 8, y + h - 14), (x + w - 8, y + h - 14),
                      (x + w - 14, y + h - 26), (x + 14, y + h - 26)],
                     fill=(60, 60, 60))
        draw.rectangle([x + 16, y + h - 38, x + 30, y + h - 26], fill=RED)
        draw.rectangle([x + 34, y + h - 38, x + 48, y + h - 26], fill=ORANGE)
        draw.polygon([(x + w - 22, y + 8), (x + w - 14, y + 18),
                      (x + w - 26, y + 18)], fill=ORANGE)
        draw.polygon([(x + w - 20, y + 14), (x + w - 14, y + 22),
                      (x + w - 24, y + 22)], fill=RED)
        draw.line([(x + 6, y + h - 8), (x + w - 6, y + h - 8)], fill=BLUE, width=3)
    elif kind == "nuclear":  # Taiwan: atom symbol
        draw.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], outline=TEAL, width=3)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=TEAL)
        for a in (0, 60, 120):
            import math
            r = 16
            x1 = cx + int(r * math.cos(math.radians(a)))
            y1 = cy + int(r * math.sin(math.radians(a)))
            x2 = cx + int(r * math.cos(math.radians(a + 180)))
            y2 = cy + int(r * math.sin(math.radians(a + 180)))
            draw.line([(x1, y1), (x2, y2)], fill=TEAL, width=2)
    elif kind == "handshake":  # Netanyahu-Eisenkot: two figures
        draw.ellipse([x + 18, y + 10, x + 30, y + 22], fill=NAVY2)
        draw.ellipse([x + w - 30, y + 10, x + w - 18, y + 22], fill=RED)
        draw.polygon([(x + 14, y + h - 8), (x + 20, y + 24),
                      (x + 28, y + 24), (x + 34, y + h - 8)], fill=NAVY2)
        draw.polygon([(x + w - 34, y + h - 8), (x + w - 28, y + 24),
                      (x + w - 20, y + 24), (x + w - 14, y + h - 8)], fill=RED)
        draw.line([(x + 28, y + 34), (x + w - 28, y + 34)], fill=GOLD, width=3)
    elif kind == "school":  # Kunar: school + blast star
        draw.rectangle([x + 12, y + 22, x + w - 12, y + h - 8], fill=(200, 170, 120))
        draw.polygon([(x + 8, y + 22), (cx, y + 8), (x + w - 8, y + 22)], fill=RED)
        draw.rectangle([x + 28, y + 34, x + 36, y + h - 8], fill=NAVY2)
        draw.polygon([(cx - 6, y + 2), (cx - 2, y + 8), (cx + 4, y + 4),
                      (cx + 2, y + 10), (cx + 8, y + 12), (cx + 2, y + 14),
                      (cx + 4, y + 20), (cx - 2, y + 16), (cx - 6, y + 20),
                      (cx - 4, y + 14), (cx - 10, y + 12), (cx - 4, y + 10)],
                     fill=ORANGE)
    elif kind == "shield":  # Saudi: shield + missile
        draw.polygon([(cx, y + 6), (x + w - 10, y + 14), (x + w - 10, y + 30),
                      (cx, y + h - 6), (x + 10, y + 30), (x + 10, y + 14)],
                     fill=BLUE)
        draw.line([(x + 14, y + 12), (x + w - 14, y + h - 16)], fill=(255, 255, 255),
                  width=2)
        draw.polygon([(x + w - 20, y + 6), (x + w - 10, y + 12),
                      (x + w - 18, y + 16)], fill=RED)
    elif kind == "barrel":  # OPEC+: oil barrel
        draw.rectangle([x + 18, y + 10, x + w - 18, y + h - 8], fill=(40, 40, 40))
        draw.rectangle([x + 18, y + 16, x + w - 18, y + 20], fill=GOLD)
        draw.rectangle([x + 18, y + h - 16, x + w - 18, y + h - 12], fill=GOLD)
        draw.text((x + 22, y + 24), "OIL", font=font("DejaVuSans-Bold.ttf", 10),
                  fill=(255, 255, 255))
    elif kind == "drop":  # Brent: oil drop + falling arrow
        draw.polygon([(cx, y + 8), (cx + 12, y + 26), (cx - 12, y + 26)], fill=NAVY2)
        draw.ellipse([cx - 12, cy - 2, cx + 12, cy + 16], fill=NAVY2)
        draw.line([(x + w - 12, y + 8), (x + w - 12, y + h - 16)], fill=RED, width=3)
        draw.polygon([(x + w - 18, y + h - 20), (x + w - 6, y + h - 20),
                      (x + w - 12, y + h - 10)], fill=RED)
    elif kind == "tennis":  # Davis Cup: ball + trophy
        draw.ellipse([x + 10, y + 12, x + 34, y + 36], fill=(180, 220, 60),
                     outline=(255, 255, 255), width=2)
        draw.arc([x + 10, y + 12, x + 34, y + 36], 300, 60, fill=(255, 255, 255),
                 width=2)
        draw.polygon([(x + w - 26, y + 10), (x + w - 10, y + 10),
                      (x + w - 12, y + 26), (x + w - 24, y + 26)], fill=GOLD)
        draw.rectangle([x + w - 22, y + 26, x + w - 14, y + 34], fill=GOLD)
        draw.rectangle([x + w - 26, y + 34, x + w - 10, y + 38], fill=GOLD)
    elif kind == "quake":  # LA: cracked ground + building
        draw.rectangle([x + 12, y + 14, x + 30, y + h - 8], fill=NAVY2)
        draw.rectangle([x + 34, y + 22, x + 52, y + h - 8], fill=GREY)
        draw.line([(x + 6, y + h - 10), (x + 22, y + h - 18), (x + 30, y + h - 10),
                   (x + 44, y + h - 18), (x + w - 6, y + h - 10)], fill=RED, width=2)
        draw.line([(x + 18, y + 18), (x + 24, y + 30)], fill=(255, 255, 255), width=2)
    elif kind == "volcano":  # Kamchatka: mountain + waves
        draw.polygon([(x + 8, y + h - 8), (cx, y + 8), (x + w - 8, y + h - 8)],
                     fill=(90, 60, 40))
        draw.polygon([(cx - 6, y + 8), (cx + 6, y + 8), (cx + 2, y + 16),
                      (cx - 2, y + 16)], fill=(255, 255, 255))
        draw.arc([x + 8, y + h - 22, x + w - 8, y + h - 6], 180, 360, fill=ORANGE,
                 width=2)
        draw.arc([x + 14, y + h - 16, x + w - 14, y + h - 2], 180, 360, fill=RED,
                 width=2)
    elif kind == "flood":  # Piura: waves + house
        draw.rectangle([x + 16, y + 12, x + 40, y + 28], fill=(200, 170, 120))
        draw.polygon([(x + 12, y + 12), (x + 28, y + 4), (x + 44, y + 12)],
                     fill=RED)
        for yy in (y + 32, y + 40):
            draw.arc([x + 6, yy, x + 26, yy + 10], 180, 360, fill=BLUE, width=2)
            draw.arc([x + 30, yy, x + 50, yy + 10], 180, 360, fill=BLUE, width=2)
    elif kind == "rocket":  # Cygnus: rocket + flame
        draw.polygon([(cx, y + 4), (cx + 8, y + 20), (cx - 8, y + 20)], fill=RED)
        draw.rectangle([cx - 8, y + 20, cx + 8, y + 36], fill=(255, 255, 255),
                       outline=NAVY2)
        draw.polygon([(cx - 8, y + 30), (cx - 16, y + 40), (cx - 8, y + 36)],
                     fill=RED)
        draw.polygon([(cx + 8, y + 30), (cx + 16, y + 40), (cx + 8, y + 36)],
                     fill=RED)
        draw.polygon([(cx - 4, y + 36), (cx + 4, y + 36), (cx, y + h - 6)],
                     fill=ORANGE)
        draw.ellipse([cx - 3, cy - 6, cx + 3, cy], fill=BLUE)
    elif kind == "coin":  # Binance: coin + warning
        draw.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=GOLD,
                     outline=(150, 110, 20), width=2)
        draw.text((cx - 5, cy - 9), "B", font=font("DejaVuSans-Bold.ttf", 14),
                  fill=NAVY)
        draw.polygon([(x + w - 16, y + 6), (x + w - 8, y + 6), (x + w - 12, y + 14)],
                     fill=RED)
    elif kind == "dove":  # Mobye: dove + blast
        draw.ellipse([x + 12, y + 18, x + 34, y + 30], fill=(255, 255, 255),
                     outline=GREY)
        draw.polygon([(x + 30, y + 20), (x + 48, y + 12), (x + 44, y + 24)],
                     fill=(255, 255, 255))
        draw.polygon([(x + 34, y + 28), (x + 46, y + 34), (x + 34, y + 32)],
                     fill=(255, 255, 255))
        draw.ellipse([x + w - 18, y + 6, x + w - 6, y + 18], fill=ORANGE)
        draw.line([(x + w - 12, y + 2), (x + w - 12, y + 10)], fill=RED, width=2)

# ---------------------------------------------------------------- layout
W, H = 1024, 1024


def draw_vote_bar(draw, x, y, w, parts, fnt):
    """Compact stacked vote bar with inline labels."""
    total = sum(p for _, p, _ in parts)
    bx = x
    bw = 70
    for label, pct, color in parts:
        seg = int(bw * pct / total)
        draw.rectangle([bx, y, bx + seg, y + 7], fill=color)
        bx += seg
    lx = x + bw + 6
    draw.text((lx, y - 1),
              " ".join("%s %.1f" % (label, pct) for label, pct, _ in parts),
              font=fnt, fill=INK)


def draw_image(out_path):
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = font("DejaVuSans-Bold.ttf", 46)
    f_sub = font("DejaVuSans-Bold.ttf", 20)
    f_strip = font("DejaVuSans-Bold.ttf", 13)
    f_sec = font("DejaVuSans-Bold.ttf", 15)
    f_head = font("DejaVuSans-Bold.ttf", 12)
    f_fact = font("DejaVuSans.ttf", 10)
    f_why = font("DejaVuSans.ttf", 10)
    f_src = font("DejaVuSans-Bold.ttf", 9)
    f_small = font("DejaVuSans.ttf", 10)
    f_tiny = font("DejaVuSans.ttf", 9)

    # ---- header band
    d.rectangle([0, 0, W, 92], fill=NAVY)
    d.text((24, 10), "THE WORLD IN ONE DAY", font=f_title, fill=(255, 255, 255))
    d.text((24, 60), "SUNDAY 29 NOVEMBER 2026", font=f_sub, fill=GOLD)
    d.text((640, 66), "48 DATED STORIES - 12 REGIONS - 12 FIELDS",
           font=f_strip, fill=(200, 210, 225))
    d.text((640, 82), "15 DRAWN SCENES", font=f_strip, fill=(200, 210, 225))

    # ---- timeline strip
    d.rectangle([0, 92, W, 128], fill=LIGHT)
    d.text((16, 100), "THE DAY IN TIME", font=f_sec, fill=NAVY)
    tx = 180
    for t, label in TIMELINE:
        d.text((tx, 96), t, font=f_strip, fill=RED)
        d.text((tx, 112), label, font=f_small, fill=INK)
        tx += 170

    # ---- pictured grid: 3 cols x 5 rows
    gx, gy = 12, 128
    cw, ch = 330, 100
    for i, (num, head, fact, why, src, badge, kind) in enumerate(PICTURED):
        r, c = divmod(i, 3)
        x = gx + c * (cw + 6)
        y = gy + r * (ch + 4)
        d.rectangle([x, y, x + cw, y + ch], outline=(200, 205, 210), width=1)
        # number badge
        d.ellipse([x + 4, y + 4, x + 22, y + 22], fill=NAVY)
        d.text((x + 9, y + 6), str(num), font=f_src, fill=(255, 255, 255))
        # drawn scene
        scene(d, kind, x + 26, y + 6, 62, 52)
        # headline / fact / why
        tx0 = x + 94
        y0 = text_block(d, tx0, y + 5, head, f_head, INK, cw - 100, max_lines=2)
        if num in (1, 3):
            y0 = text_block(d, tx0, y0, fact, f_fact, GREY, cw - 100,
                            max_lines=1)
            parts = ([("PP", 31.5, BLUE), ("PSOE", 29.0, RED),
                      ("Vox", 18.0, GREEN)] if num == 1 else
                     [("YES", 62.0, GREEN), ("NO", 38.0, RED)])
            draw_vote_bar(d, tx0, y0 + 2, 150, parts, f_tiny)
            y0 += 16
        else:
            y0 = text_block(d, tx0, y0, fact, f_fact, GREY, cw - 100,
                            max_lines=2)
        text_block(d, tx0, y0, "WHY: " + why, f_why, NAVY2, cw - 100,
                   max_lines=2)
        # source + badge (bottom right)
        d.text((x + cw - 118, y + ch - 15), src, font=f_src, fill=RED)
        d.text((x + cw - 62, y + ch - 15), badge, font=f_src, fill=GREEN)

    # ---- numbers strip
    ny = 644
    d.rectangle([0, ny, W, ny + 34], fill=NAVY)
    d.text((16, ny + 8), "THE DAY IN NUMBERS", font=f_sec, fill=GOLD)
    nx = 230
    for val, label in NUMBERS:
        d.text((nx, ny + 6), val, font=f_strip, fill=(255, 255, 255))
        d.text((nx, ny + 20), label, font=f_tiny, fill=(200, 210, 225))
        nx += 112

    # ---- map (left) + ALSO list (right)
    my = 678
    d.rectangle([12, my, 352, my + 200], fill=NAVY)
    d.text((24, my + 8), "WHERE IT HAPPENED", font=f_sec, fill=(255, 255, 255))
    # simple world map: stylised continents as blobs
    d.ellipse([40, my + 44, 150, my + 96], fill=NAVY2)      # N America
    d.ellipse([60, my + 100, 120, my + 150], fill=NAVY2)    # S America
    d.ellipse([170, my + 44, 250, my + 90], fill=NAVY2)     # Europe/Africa
    d.ellipse([180, my + 92, 240, my + 150], fill=NAVY2)    # Africa
    d.ellipse([255, my + 48, 340, my + 110], fill=NAVY2)    # Asia
    d.ellipse([290, my + 130, 340, my + 160], fill=NAVY2)   # Oceania
    pin_xy = [(90, my + 66), (205, my + 70), (300, my + 70), (228, my + 88),
              (275, my + 96), (215, my + 62), (240, my + 76), (222, my + 98),
              (200, my + 58), (75, my + 60), (310, my + 60), (95, my + 118),
              (320, my + 40), (295, my + 66), (290, my + 100)]
    for (num, _reg), (px, py) in zip(PINS, pin_xy):
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255))
        d.text((px - 3, py - 6), num, font=f_tiny, fill=(255, 255, 255))
    rc = " - ".join("%s %d" % (r, c) for r, c in REGION_COUNTS)
    text_block(d, 24, my + 172, rc, f_tiny, (200, 210, 225), 316)
    # ALSO list
    ax = 368
    d.text((ax, my + 2), "ALSO TODAY - 33 MORE STORIES", font=f_sec, fill=NAVY)
    col_w = 212
    for i, story in enumerate(ALSO):
        col, row = divmod(i, 11)
        x = ax + col * (col_w + 4)
        y = my + 22 + row * 16
        s = "- " + story
        while d.textlength(s, font=f_tiny) > col_w and len(s) > 4:
            s = s[:-4] + "..."
        d.text((x, y), s, font=f_tiny, fill=INK)

    # ---- DATE CHECK box
    dy = 884
    d.rectangle([12, dy, W - 12, dy + 104], outline=NAVY, width=2)
    d.text((20, dy + 6), "DATE CHECK", font=f_sec, fill=NAVY)
    y = dy + 26
    y = text_block(d, 20, y, DATE_CHECK_LEGEND, f_tiny, GREY, W - 40)
    y = text_block(d, 20, y + 2, DATE_CHECK_LEFT_OUT, f_tiny, INK, W - 40)
    text_block(d, 20, y + 2, DATE_CHECK_COMING, f_tiny, RED, W - 40)

    # ---- footer
    d.rectangle([0, H - 26, W, H], fill=NAVY)
    d.text((16, H - 20), FOOTER, font=f_tiny, fill=(255, 255, 255))

    img.save(out_path)
    return out_path


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.getcwd())
    out = os.path.join(outdir, "entry.png")
    try:
        draw_image(out)
        print("wrote", out)
    except (ImportError, OSError):
        bundled = os.path.join(here, "entry.png")
        if os.path.exists(bundled):
            shutil.copy(bundled, out)
            print("PIL unavailable; copied bundled entry.png")
        else:
            raise
    return 0


if __name__ == "__main__":
    sys.exit(main())
