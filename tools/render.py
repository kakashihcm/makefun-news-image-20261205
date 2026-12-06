#!/usr/bin/env python3
"""Draw entry.png: one illustrated front page for Saturday 5 December 2026.

29 dated stories on a single 1024x1024 sheet: a big drawn lead scene, twelve
smaller scene cards, a world-map strip whose pins carry the story numbers, a
date-check band separating what happened on the day from what was only
reported on it, and sixteen sourced briefs. Pure Pillow shapes and DejaVu
text — no randomness, no network — so every run writes identical bytes.
"""
import math

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 246, 236)
CARD = (255, 255, 255)
EDGE = (212, 203, 187)
INK = (25, 25, 30)
BODY = (54, 54, 60)
RED = (176, 32, 34)
NAVY = (17, 41, 73)
GOLD = (214, 162, 34)
GREY = (98, 98, 104)
SKY = (170, 206, 233)
SEA = (37, 95, 139)
SAND = (223, 197, 151)
OCEAN = (207, 229, 243)
LAND = (233, 223, 197)
COAST = (182, 170, 141)
CREAM = (247, 237, 201)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, label, size=14):
    draw.rectangle([x, y + 2, x + 9, y + 2 + size], fill=RED)
    draw.text((x + 15, y), label.upper(), font=font(SANS_B, size), fill=RED)


def right_text(draw, x_right, y, text, fnt, fill):
    draw.text((x_right - draw.textlength(text, font=fnt), y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- masthead

def masthead(draw):
    draw.rectangle([0, 0, W, 98], fill=NAVY)
    draw.rectangle([0, 98, W, 104], fill=RED)
    draw.text((36, 8), "THE WORLD IN ONE DAY", font=font(SERIF_B, 45),
              fill=(255, 255, 255))
    draw.text((38, 62), "Saturday, 5 December 2026", font=font(SANS_B, 28), fill=GOLD)
    right_text(draw, 988, 16, "29 dated stories", font(SANS_B, 25), (255, 255, 255))
    right_text(draw, 988, 50, "5 continents", font(SANS_B, 25), (255, 255, 255))


# ---------------------------------------------------------------- lead scene

def lead_scene(draw, box):
    """Story 1: an F-16 down near Hormuz; an unmanned boat rescues the pilot."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=SKY)
    sea_y = y0 + 124
    draw.rectangle([x0, sea_y, x1, y1], fill=SEA)
    # the two shores of the strait
    draw.polygon([(x0, sea_y), (x0 + 132, sea_y - 42), (x0 + 196, sea_y)], fill=SAND)
    draw.polygon([(x1, sea_y), (x1 - 152, sea_y - 54), (x1 - 218, sea_y)], fill=SAND)
    draw.text((x0 + 16, sea_y - 38), "IRAN", font=font(SANS_B, 16), fill=INK)
    draw.text((x1 - 84, sea_y - 50), "OMAN", font=font(SANS_B, 16), fill=INK)
    # sun and wave marks
    draw.ellipse([x0 + 238, y0 + 10, x0 + 284, y0 + 56], fill=(249, 206, 85))
    for i in range(9):
        wx = x0 + 24 + i * 64
        wy = sea_y + 38 + (i % 3) * 12
        draw.arc([wx, wy, wx + 42, wy + 12], 0, 180, fill=(191, 221, 241), width=3)
    # the jet, nose down, trailing smoke
    jx, jy = x0 + 268, y0 + 56
    for i in range(6):
        r = 4 + i * 2
        cx, cy = jx - 40 - i * 24, jy - 14 - i * 6
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(121, 123, 129))
    hull = [(jx - 62, jy - 2), (jx + 70, jy + 16), (jx + 30, jy + 20),
            (jx + 44, jy + 38), (jx + 8, jy + 28), (jx - 18, jy + 42),
            (jx - 30, jy + 20), (jx - 52, jy + 16)]
    draw.polygon(hull, fill=(51, 57, 67))
    draw.polygon([(jx - 56, jy), (jx - 80, jy - 26), (jx - 40, jy - 8)],
                 fill=(51, 57, 67))
    draw.ellipse([jx + 26, jy + 8, jx + 52, jy + 20], fill=(151, 201, 231))
    # pilot under a red canopy
    px, py = x0 + 428, y0 + 52
    draw.pieslice([px - 44, py - 32, px + 44, py + 32], 180, 360, fill=RED)
    for dx in (-40, -13, 13, 40):
        draw.line([(px + dx, py - 4), (px, py + 48)], fill=INK, width=2)
    draw.ellipse([px - 8, py + 46, px + 8, py + 62], fill=(241, 201, 161))
    draw.line([(px, py + 62), (px, py + 86)], fill=INK, width=6)
    draw.line([(px, py + 86), (px - 13, py + 108)], fill=INK, width=5)
    draw.line([(px, py + 86), (px + 13, py + 108)], fill=INK, width=5)
    # unmanned rescue boat waiting below
    bx, by = px - 66, sea_y + 12
    draw.polygon([(bx, by), (bx + 142, by), (bx + 122, by + 28), (bx + 20, by + 28)],
                 fill=(29, 33, 39))
    draw.rectangle([bx + 50, by - 24, bx + 94, by], fill=(69, 77, 87))
    draw.line([(bx + 72, by - 24), (bx + 72, by - 48)], fill=INK, width=4)
    draw.ellipse([bx + 66, by - 56, bx + 78, by - 44], fill=RED)
    draw.text((bx + 16, by + 34), "DRONE BOAT", font=font(SANS_B, 14),
              fill=(255, 255, 255))
    # a tanker holding station in the strait
    tx, ty = x0 + 34, sea_y + 28
    draw.polygon([(tx, ty), (tx + 182, ty), (tx + 162, ty + 24), (tx + 16, ty + 24)],
                 fill=(91, 41, 37))
    draw.rectangle([tx + 134, ty - 28, tx + 164, ty], fill=(241, 241, 241))
    for i in range(4):
        draw.rectangle([tx + 14 + i * 30, ty - 11, tx + 36 + i * 30, ty],
                       fill=(201, 91, 61))


# ---------------------------------------------------------------- icons

def icon_flame(draw, cx, cy):
    draw.polygon([(cx, cy - 25), (cx + 15, cy + 6), (cx + 8, cy + 23),
                  (cx - 8, cy + 23), (cx - 15, cy + 6)], fill=(233, 111, 31))
    draw.polygon([(cx, cy - 7), (cx + 8, cy + 12), (cx - 8, cy + 12)],
                 fill=(249, 206, 85))


def icon_atom(draw, cx, cy):
    for tilt in (0, 60, 120):
        a = math.radians(tilt)
        pts = []
        for step in range(37):
            t = math.radians(step * 10)
            ex, ey = 28 * math.cos(t), 11 * math.sin(t)
            pts.append((cx + ex * math.cos(a) - ey * math.sin(a),
                        cy + ex * math.sin(a) + ey * math.cos(a)))
        draw.line(pts, fill=RED, width=3)
    draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=NAVY)


def icon_drum(draw, cx, cy):
    # Gambia's ballot drum, with a marble dropping in
    draw.ellipse([cx - 5, cy - 30, cx + 5, cy - 20], fill=NAVY)
    draw.line([(cx, cy - 18), (cx, cy - 12)], fill=GREY, width=2)
    draw.polygon([(cx - 24, cy - 10), (cx + 24, cy - 10), (cx + 19, cy + 26),
                  (cx - 19, cy + 26)], fill=(36, 92, 160))
    draw.ellipse([cx - 24, cy - 16, cx + 24, cy - 4], fill=(70, 130, 190))
    draw.ellipse([cx - 7, cy - 13, cx + 7, cy - 7], fill=INK)
    draw.rectangle([cx - 21, cy + 4, cx + 21, cy + 10], fill=GOLD)


def icon_shield(draw, cx, cy):
    draw.polygon([(cx, cy - 29), (cx + 25, cy - 19), (cx + 25, cy + 8),
                  (cx, cy + 31), (cx - 25, cy + 8), (cx - 25, cy - 19)],
                 fill=(35, 91, 159))
    draw.polygon([(cx, cy - 19), (cx + 15, cy - 13), (cx + 15, cy + 4),
                  (cx, cy + 21), (cx - 15, cy + 4), (cx - 15, cy - 13)], fill=GOLD)


def icon_peak(draw, cx, cy):
    draw.polygon([(cx - 30, cy + 25), (cx - 6, cy - 25), (cx + 13, cy + 25)],
                 fill=(91, 111, 131))
    draw.polygon([(cx - 2, cy + 25), (cx + 17, cy - 15), (cx + 34, cy + 25)],
                 fill=(71, 93, 113))
    draw.polygon([(cx - 13, cy - 11), (cx - 6, cy - 25), (cx + 1, cy - 11)],
                 fill=(255, 255, 255))


def icon_scales(draw, cx, cy):
    draw.line([(cx, cy - 29), (cx, cy + 25)], fill=INK, width=4)
    draw.line([(cx - 31, cy - 21), (cx + 31, cy - 21)], fill=INK, width=4)
    for dx in (-31, 31):
        draw.line([(cx + dx, cy - 21), (cx + dx - 11, cy + 2)], fill=INK, width=2)
        draw.line([(cx + dx, cy - 21), (cx + dx + 11, cy + 2)], fill=INK, width=2)
        draw.arc([cx + dx - 13, cy - 4, cx + dx + 13, cy + 15], 0, 180,
                 fill=GOLD, width=4)
    draw.line([(cx - 15, cy + 29), (cx + 15, cy + 29)], fill=INK, width=5)


def icon_boat(draw, cx, cy):
    draw.polygon([(cx - 32, cy + 8), (cx + 32, cy + 8), (cx + 21, cy + 25),
                  (cx - 21, cy + 25)], fill=(91, 61, 41))
    draw.line([(cx, cy + 8), (cx, cy - 29)], fill=INK, width=4)
    draw.polygon([(cx + 3, cy - 27), (cx + 3, cy + 4), (cx + 25, cy + 4)],
                 fill=(241, 241, 241))
    draw.arc([cx - 34, cy + 23, cx - 4, cy + 38], 0, 180, fill=SEA, width=3)
    draw.arc([cx + 2, cy + 23, cx + 32, cy + 38], 0, 180, fill=SEA, width=3)


def icon_mine(draw, cx, cy):
    draw.polygon([(cx - 32, cy + 26), (cx - 4, cy - 24), (cx + 24, cy + 26)],
                 fill=(122, 96, 70))
    draw.polygon([(cx - 12, cy + 26), (cx - 4, cy + 2), (cx + 4, cy + 26)],
                 fill=(52, 42, 34))
    draw.line([(cx + 10, cy - 22), (cx + 26, cy - 4)], fill=INK, width=4)
    draw.arc([cx + 4, cy - 30, cx + 34, cy - 2], 200, 320, fill=GREY, width=4)
    for dx, dy in ((-22, 18), (14, 20), (22, 12)):
        draw.ellipse([cx + dx - 4, cy + dy - 4, cx + dx + 4, cy + dy + 4], fill=GOLD)


def icon_asteroid(draw, cx, cy):
    draw.arc([cx - 32, cy - 15, cx + 32, cy + 15], 15, 165, fill=GREY, width=3)
    draw.ellipse([cx - 19, cy - 19, cx + 19, cy + 19], fill=(150, 138, 124))
    for dx, dy, r in ((-8, -6, 5), (7, 3, 6), (-2, 10, 4)):
        draw.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r],
                     fill=(118, 106, 94))
    draw.arc([cx - 32, cy - 15, cx + 32, cy + 15], 195, 345, fill=GREY, width=3)
    draw.rectangle([cx + 20, cy - 30, cx + 32, cy - 18], fill=NAVY)
    draw.line([(cx + 26, cy - 30), (cx + 26, cy - 38)], fill=INK, width=3)
    draw.ellipse([cx + 23, cy - 42, cx + 29, cy - 36], fill=RED)


def icon_pill(draw, cx, cy):
    # a two-tone capsule: generic medicine, a fraction of the old price
    draw.pieslice([cx - 32, cy - 13, cx - 6, cy + 13], 90, 270, fill=RED)
    draw.rectangle([cx - 19, cy - 13, cx, cy + 13], fill=RED)
    draw.rectangle([cx, cy - 13, cx + 19, cy + 13], fill=(255, 255, 255))
    draw.pieslice([cx + 6, cy - 13, cx + 32, cy + 13], 270, 90, fill=(255, 255, 255))
    draw.arc([cx - 32, cy - 13, cx - 6, cy + 13], 90, 270, fill=INK, width=2)
    draw.arc([cx + 6, cy - 13, cx + 32, cy + 13], 270, 90, fill=INK, width=2)
    draw.line([(cx - 19, cy - 13), (cx + 19, cy - 13)], fill=INK, width=2)
    draw.line([(cx - 19, cy + 13), (cx + 19, cy + 13)], fill=INK, width=2)
    draw.line([(cx, cy - 13), (cx, cy + 13)], fill=INK, width=2)


def icon_dachshund(draw, cx, cy):
    brown, dark = (146, 92, 52), (104, 62, 34)
    draw.line([(cx - 26, cy - 4), (cx - 34, cy - 18)], fill=dark, width=5)
    draw.rounded_rectangle([cx - 28, cy - 8, cx + 16, cy + 12], 9, fill=brown)
    draw.ellipse([cx + 10, cy - 18, cx + 30, cy + 4], fill=brown)
    draw.polygon([(cx + 26, cy - 6), (cx + 38, cy - 2), (cx + 26, cy + 3)], fill=brown)
    draw.ellipse([cx + 12, cy - 16, cx + 23, cy + 6], fill=dark)
    draw.ellipse([cx + 34, cy - 6, cx + 39, cy - 1], fill=INK)
    for dx in (-20, -9, 5, 14):
        draw.line([(cx + dx, cy + 10), (cx + dx, cy + 24)], fill=dark, width=5)
    draw.rectangle([cx - 8, cy - 10, cx, cy + 12], fill=RED)


# ---------------------------------------------------------------- story cards

def story_card(draw, box, tag, headline, sub, icon, head_size, sub_size):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=CARD, outline=EDGE, width=2)
    icon(draw, x0 + 36, y0 + (y1 - y0) // 2)
    tx = x0 + 74
    kicker(draw, tx, y0 + 7, tag, size=12)
    y = text_block(draw, tx, y0 + 25, headline, font(SERIF_B, head_size), INK,
                   x1 - tx - 10, head_size + 3)
    text_block(draw, tx, y + 2, sub, font(SANS, sub_size), BODY,
               x1 - tx - 10, sub_size + 2)


RIGHT_RAIL = [
    ("2 · Indonesia", "PAPUA RIOTS: 62 DEAD",
     "69 injured, ~11,000 displaced; fake news blamed (AP/AFP)", icon_flame),
    ("3 · Russia", "SAROV BLAST KILLS 5",
     "Powder charge at nuclear centre; no leak (AP)", icon_atom),
    ("14 · Gambia", "MARBLE VOTE IN GAMBIA",
     "Barrow seeks 3rd term vs Darboe, Bensouda (AP)", icon_drum),
    ("17 · Ukraine", "KYIV DOWNS 25 MISSILES",
     "123 drones too; Kaniv dam hit, 4 dead (Reuters)", icon_shield),
]

GRID = [
    ("5 · Europe", "LAGARDE TO CHAIR WEF",
     "Elected unanimously Fri; starts March (Reuters)", icon_peak),
    ("6 · China", "FUJIAN TUNNEL FIRE KILLS 26",
     "Truck fire in Jikeng tunnel (CCTV/Al Jazeera)", icon_flame),
    ("9 · United States", "HASAN EXECUTED AT FORT HOOD",
     "First US military execution since 1961 (AP)", icon_scales),
    ("10 · Tunisia", "BOAT SINKS OFF TUNISIA, 23 DEAD",
     "Migrant boat lost in winter seas", icon_boat),
    ("16 · Pakistan", "MINE ATTACK: 8 DEAD",
     "~30 hostages; ~950 rescued (AP)", icon_mine),
    ("23 · Space", "CHINA SAMPLES ASTEROID",
     "Tianwen-2, 30 m from Kamoalewa", icon_asteroid),
    ("24 · Zambia", "HIV PREVENTION REACHES ZAMBIA",
     "190,000 people, ~$40/yr (Global Fund)", icon_pill),
    ("29 · Croatia", "DACHSHUND PARADE, ZAGREB",
     "Hundreds of dogs parade (AP)", icon_dachshund),
]

BRIEFS = [
    ["4", "PUTIN SKIPS G20 — Lavrov leads Russia in Florida 14–15 Dec",
     "7", "KIM HOME FROM CHINA — ties at a 'new level' after Beijing trip",
     "8", "EU €1.8BN AIR DEFENCE — Kyiv strikes Crimea bases",
     "11", "INDIA RBI +50BP TO 6% — onion prices −41% in a month",
     "12", "GAZA STORM — floods swamp shelters, 71 schools destroyed",
     "13", "CHESS DRAW; CHEETAHS — Gukesh–Sindarov; 4 cubs, total 66"],
    ["15", "HOUTHI MISSILE — intercepted over Riyadh; pier hit, none hurt (Reuters)",
     "18", "CLAIM/DISPUTED — Iran says seized US vessel; CENTCOM denies (WSJ)",
     "19", "UNVERIFIED — Iran claims tankers hit mines in Hormuz; none named (Reuters)",
     "20", "DOHA FORUM — frustration at unclear US–Iran exit; FM warns (AP)",
     "21", "MI6 WARNING — Metreweli flags AI risks, Russian activity (AP)"],
    ["22", "WALTZ NAMED — White House press secretary from 1 Jan (AP)",
     "25", "COGNITION $78BN — raises $3bn+; Devin coding agent at Citi",
     "26", "US JOBS — Nov payrolls −6,000, unemployment 4.0% (BLS)",
     "27", "ZAPORIZHZHIA DRONE — wounds 6 by Christmas tree (Kyiv Post)",
     "28", "BOLTON SENTENCED — 6 months over classified memoir (AP)"],
]


# ---------------------------------------------------------------- world map

MAP_X, MAP_Y = 44, 484          # plot origin inside the strip
LON_SCALE, LAT_SCALE = 936 / 350, 68 / 120


def px(lon, lat):
    return (MAP_X + (lon + 168) * LON_SCALE, MAP_Y + (72 - lat) * LAT_SCALE)


NORTH_AMERICA = [(-166, 62), (-158, 71), (-140, 70), (-128, 70), (-115, 68),
                 (-100, 69), (-90, 69), (-82, 66), (-78, 62), (-76, 58),
                 (-65, 52), (-60, 47), (-66, 45), (-70, 42), (-74, 40),
                 (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-89, 30),
                 (-94, 29), (-97, 26), (-97, 21), (-94, 18), (-90, 20),
                 (-87, 16), (-83, 10), (-79, 9), (-83, 14), (-90, 14),
                 (-95, 16), (-97, 16), (-102, 18), (-105, 21), (-109, 23),
                 (-113, 29), (-117, 33), (-121, 35), (-124, 41), (-124, 47),
                 (-129, 53), (-140, 60), (-152, 60), (-162, 58)]
SOUTH_AMERICA = [(-79, 9), (-72, 12), (-64, 10), (-55, 6), (-50, 0), (-44, -3),
                 (-35, -8), (-39, -14), (-40, -21), (-48, -26), (-52, -33),
                 (-58, -38), (-65, -41), (-65, -45), (-68, -50), (-69, -54),
                 (-71, -54), (-74, -48), (-73, -40), (-72, -32), (-70, -24),
                 (-70, -18), (-75, -15), (-79, -8), (-81, -4), (-80, 1), (-77, 5)]
AFRICA = [(-6, 35), (0, 36), (10, 37), (11, 34), (20, 32), (30, 31), (33, 28),
          (35, 24), (38, 21), (40, 16), (43, 12), (51, 11), (48, 5), (42, -2),
          (40, -8), (38, -18), (35, -24), (32, -28), (27, -34), (20, -35),
          (17, -32), (15, -27), (13, -18), (12, -10), (9, -2), (9, 4), (4, 6),
          (-2, 5), (-8, 5), (-13, 8), (-17, 12), (-17, 16), (-16, 21),
          (-15, 26), (-10, 30)]
EURASIA = [(-9, 37), (-9, 43), (-2, 44), (-1, 46), (-5, 48), (-2, 50), (2, 51),
           (5, 53), (8, 54), (8, 57), (10, 59), (5, 59), (5, 61), (10, 64),
           (14, 67), (18, 69), (25, 71), (32, 70), (40, 68), (50, 69),
           (60, 69), (70, 72), (80, 73), (90, 75), (100, 77), (110, 74),
           (120, 73), (130, 72), (140, 72), (150, 70), (160, 70), (170, 67),
           (178, 66), (178, 64), (162, 60), (156, 51), (142, 50), (140, 40),
           (135, 35), (129, 33), (122, 31), (120, 26), (114, 22), (108, 16),
           (105, 9), (103, 2), (100, 6), (98, 10), (94, 17), (91, 22),
           (88, 22), (85, 19), (80, 13), (77, 8), (73, 16), (70, 21),
           (66, 25), (61, 25), (57, 27), (52, 26), (50, 29), (48, 30),
           (50, 26), (55, 24), (59, 22), (55, 17), (48, 14), (44, 12),
           (40, 20), (36, 28), (34, 31), (30, 36), (27, 37), (23, 36),
           (19, 40), (15, 38), (12, 44), (8, 44), (3, 43), (0, 39),
           (-2, 37), (-6, 36)]
AUSTRALIA = [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33),
             (130, -32), (135, -35), (138, -36), (140, -38), (145, -38),
             (150, -37), (153, -30), (153, -25), (150, -22), (146, -19),
             (143, -15), (142, -11), (141, -13), (142, -17), (140, -18),
             (136, -15), (135, -12), (132, -11), (129, -14), (126, -14),
             (122, -17), (118, -20)]
PAPUA = [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (147, -9),
         (142, -8), (137, -7), (132, -4)]
ISLANDS = [(-3, 54, 7, 10), (138, 37, 12, 6), (105, -2, 14, 5), (113, -3, 12, 5),
           (121, -2, 10, 5), (172, -42, 8, 10), (-42, 72, 16, 7)]

# story number -> (lon, lat), nudged apart where stories cluster
PINS = {1: (52, 25), 2: (138, -4), 3: (43, 55), 5: (5, 50), 6: (118, 26),
        9: (-98, 31), 10: (9, 32), 14: (-15, 13), 16: (66, 31), 17: (31, 50),
        18: (44, 18), 19: (60, 17), 24: (28, -14), 29: (21, 44)}

CONTINENT_LABELS = [("NORTH AMERICA", -107, 55), ("EUROPE", -20, 48),
                    ("AFRICA", 16, 4), ("ASIA", 95, 52), ("OCEANIA", 134, -27)]


def world_map(draw):
    draw.rectangle([36, 464, 988, 556], fill=OCEAN, outline=EDGE, width=2)
    draw.text((48, 468), "WHERE IT HAPPENED", font=font(SANS_B, 13), fill=NAVY)
    right_text(draw, 976, 468, "pins match the story numbers",
               font(SANS, 12), GREY)
    for shape in (NORTH_AMERICA, SOUTH_AMERICA, AFRICA, EURASIA, AUSTRALIA, PAPUA):
        draw.polygon([px(lon, lat) for lon, lat in shape], fill=LAND, outline=COAST)
    for lon, lat, rx, ry in ISLANDS:
        cx, cy = px(lon, lat)
        draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=LAND, outline=COAST)
    label_font = font(SANS_B, 11)
    for name, lon, lat in CONTINENT_LABELS:
        cx, cy = px(lon, lat)
        draw.text((cx - draw.textlength(name, font=label_font) / 2, cy),
                  name, font=label_font, fill=(92, 104, 118))
    pin_font = font(SANS_B, 10)
    for num, (lon, lat) in PINS.items():
        cx, cy = px(lon, lat)
        draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                     outline=(255, 255, 255), width=1)
        label = str(num)
        draw.text((cx - draw.textlength(label, font=pin_font) / 2, cy - 6),
                  label, font=pin_font, fill=(255, 255, 255))


# ---------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    masthead(draw)

    # Lead story, left
    kicker(draw, 36, 112, "1 · Middle East — Iran war")
    text_block(draw, 36, 132, "F-16 DOWN NEAR HORMUZ — DRONE BOAT RESCUES PILOT",
               font(SERIF_B, 33), INK, 600, 37)
    lead_scene(draw, (36, 212, 636, 412))
    text_block(draw, 36, 420,
               "Pilot ejected off Oman Fri, rescued by an unmanned boat, "
               "'in good shape'. Iran claims friendly fire. (AP/Reuters)",
               font(SANS, 15), BODY, 600, 18)

    # Right rail: four scene cards
    ry = 112
    for tag, head, sub, icon in RIGHT_RAIL:
        story_card(draw, (652, ry, 988, ry + 80), tag, head, sub, icon, 16, 12)
        ry += 88

    world_map(draw)

    # Date-check band: what happened on the day vs what was reported on it
    draw.rectangle([36, 564, 988, 590], fill=CREAM, outline=GOLD, width=2)
    draw.text((48, 569),
              "DATE CHECK — Sat 5 Dec: 26 stories · Fri 4 Dec, reported Sat: "
              "F-16 (1), Papua (2), Lagarde (5) · Ahead: G20 14–15 Dec (4)",
              font=font(SANS_B, 13), fill=(92, 70, 14))

    # Eight more scene cards, four across
    for i, (tag, head, sub, icon) in enumerate(GRID):
        cx = 36 + (i % 4) * 241
        cy = 598 + (i // 4) * 96
        story_card(draw, (cx, cy, cx + 230, cy + 88), tag, head, sub, icon, 13, 11)

    # Sixteen briefs in three columns
    kicker(draw, 36, 790, "More of the day — 16 briefs")
    right_text(draw, 988, 791, "unconfirmed claims marked as reported",
               font(SANS, 12), GREY)
    for col, briefs in enumerate(BRIEFS):
        bx = 36 + col * 320
        by = 812
        for num, text in zip(briefs[::2], briefs[1::2]):
            draw.text((bx, by), num + ".", font=font(SANS_B, 13), fill=RED)
            by = text_block(draw, bx + 28, by, text, font(SANS, 13), BODY,
                            284, 14) + 3

    draw.text((36, 1004),
              "Saturday, 5 December 2026 · 29 stories, 5 continents · "
              "drawn front page · sources: AP, Reuters, AFP, WSJ, BBC, CCTV",
              font=font(SANS, 13), fill=GREY)
    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    build()
