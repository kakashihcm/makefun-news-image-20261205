#!/usr/bin/env python3
"""Draw entry.png: an illustrated front page summing up Saturday 5 December 2026.

Deterministic: pure Pillow shapes and DejaVu text, no randomness, no network.
Layout follows what wins these one-day contests: the date named big, one
dominant drawn lead scene, then many sourced stories across continents, each
with its own small scene and a short label that reads at thumbnail size.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 246, 236)
INK = (24, 24, 28)
RED = (178, 34, 34)
NAVY = (18, 42, 74)
SKY = (168, 205, 232)
SEA = (38, 96, 140)
SAND = (222, 196, 150)
GREY = (96, 96, 102)
GOLD = (212, 160, 32)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_w, leading=1.12):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def kicker(draw, x, y, label, color=RED):
    draw.rectangle([x, y + 2, x + 10, y + 16], fill=color)
    draw.text((x + 16, y), label.upper(), font=font(SANS_B, 15), fill=color)


def masthead(draw):
    draw.rectangle([0, 0, W, 118], fill=NAVY)
    draw.text((36, 14), "THE WORLD TODAY", font=font(SERIF_B, 54), fill=(255, 255, 255))
    draw.text((38, 78), "Saturday, 5 December 2026", font=font(SANS_B, 30), fill=GOLD)
    draw.text((700, 30), "13 stories", font=font(SANS_B, 26), fill=(255, 255, 255))
    draw.text((700, 64), "6 continents", font=font(SANS_B, 26), fill=(255, 255, 255))
    draw.rectangle([0, 118, W, 126], fill=RED)


def lead_scene(draw, box):
    """F-16 down near the Strait of Hormuz; a drone boat rescues the pilot."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=SKY)
    sea_y = y0 + int((y1 - y0) * 0.62)
    draw.rectangle([x0, sea_y, x1, y1], fill=SEA)
    # coastlines either side of the strait
    draw.polygon([(x0, sea_y), (x0 + 150, sea_y - 46), (x0 + 210, sea_y)], fill=SAND)
    draw.polygon([(x1, sea_y), (x1 - 170, sea_y - 58), (x1 - 235, sea_y)], fill=SAND)
    draw.text((x0 + 18, sea_y - 40), "IRAN", font=font(SANS_B, 17), fill=INK)
    draw.text((x1 - 92, sea_y - 52), "OMAN", font=font(SANS_B, 17), fill=INK)
    # sun and waves
    draw.ellipse([x0 + 250, y0 + 12, x0 + 300, y0 + 62], fill=(248, 205, 84))
    for i in range(9):
        wx = x0 + 26 + i * 66
        draw.arc([wx, sea_y + 58 + (i % 3) * 22, wx + 44, sea_y + 78 + (i % 3) * 22],
                 0, 180, fill=(190, 220, 240), width=3)
    # falling jet with smoke trail
    jx, jy = x0 + 290, y0 + 62
    for i in range(6):
        r = 7 + i * 3
        cx, cy = jx - 36 - i * 26, jy - 6 - i * 8
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 122, 128))
    draw.polygon([(jx - 58, jy + 16), (jx + 66, jy - 8), (jx + 40, jy + 14),
                  (jx + 58, jy + 34), (jx + 6, jy + 26), (jx - 20, jy + 42),
                  (jx - 34, jy + 24)], fill=(52, 58, 68))
    draw.polygon([(jx - 52, jy + 14), (jx - 78, jy - 16), (jx - 40, jy - 2)], fill=(52, 58, 68))
    draw.ellipse([jx + 18, jy - 2, jx + 44, jy + 12], fill=(150, 200, 230))
    # parachute and pilot
    px, py = x0 + 440, y0 + 58
    draw.pieslice([px - 46, py - 34, px + 46, py + 34], 180, 360, fill=RED)
    for dx in (-42, -14, 14, 42):
        draw.line([(px + dx, py - 4), (px, py + 52)], fill=INK, width=2)
    draw.ellipse([px - 8, py + 50, px + 8, py + 66], fill=(240, 200, 160))
    draw.line([(px, py + 66), (px, py + 92)], fill=INK, width=6)
    draw.line([(px, py + 92), (px - 14, py + 116)], fill=INK, width=5)
    draw.line([(px, py + 92), (px + 14, py + 116)], fill=INK, width=5)
    # unmanned drone boat below
    bx, by = px - 70, sea_y + 14
    draw.polygon([(bx, by), (bx + 150, by), (bx + 128, by + 30), (bx + 22, by + 30)],
                 fill=(30, 34, 40))
    draw.rectangle([bx + 52, by - 26, bx + 98, by], fill=(70, 78, 88))
    draw.line([(bx + 75, by - 26), (bx + 75, by - 52)], fill=INK, width=4)
    draw.ellipse([bx + 69, by - 60, bx + 81, by - 48], fill=RED)
    draw.text((bx + 18, by + 36), "DRONE BOAT", font=font(SANS_B, 15), fill=(255, 255, 255))
    # tanker waiting in the strait
    tx, ty = x0 + 36, sea_y + 30
    draw.polygon([(tx, ty), (tx + 190, ty), (tx + 168, ty + 26), (tx + 18, ty + 26)],
                 fill=(90, 40, 36))
    draw.rectangle([tx + 140, ty - 30, tx + 172, ty], fill=(240, 240, 240))
    for i in range(4):
        draw.rectangle([tx + 16 + i * 32, ty - 12, tx + 40 + i * 32, ty], fill=(200, 90, 60))


def icon_flame(draw, cx, cy, s=1.0):
    draw.polygon([(cx, cy - 26 * s), (cx + 16 * s, cy + 6 * s), (cx + 8 * s, cy + 24 * s),
                  (cx - 8 * s, cy + 24 * s), (cx - 16 * s, cy + 6 * s)], fill=(232, 110, 30))
    draw.polygon([(cx, cy - 8 * s), (cx + 8 * s, cy + 12 * s), (cx - 8 * s, cy + 12 * s)],
                 fill=(248, 205, 84))


def icon_atom(draw, cx, cy):
    draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=NAVY)
    for ang in (0, 60, 120):
        draw.arc([cx - 30, cy - 13, cx + 30, cy + 13], ang, ang + 180, fill=RED, width=3)
        draw.arc([cx - 30, cy - 13, cx + 30, cy + 13], ang + 180, ang + 360, fill=RED, width=3)


def icon_flag(draw, cx, cy, colors):
    draw.line([(cx - 22, cy - 28), (cx - 22, cy + 30)], fill=INK, width=4)
    band = 40 // len(colors)
    for i, c in enumerate(colors):
        draw.rectangle([cx - 22, cy - 28 + i * band, cx + 26, cy - 28 + (i + 1) * band], fill=c)


def icon_peak(draw, cx, cy):
    draw.polygon([(cx - 34, cy + 26), (cx - 6, cy - 26), (cx + 16, cy + 26)], fill=(90, 110, 130))
    draw.polygon([(cx - 2, cy + 26), (cx + 20, cy - 16), (cx + 38, cy + 26)], fill=(70, 92, 112))
    draw.polygon([(cx - 13, cy - 12), (cx - 6, cy - 26), (cx + 1, cy - 12)], fill=(255, 255, 255))


def icon_boat(draw, cx, cy):
    draw.polygon([(cx - 36, cy + 8), (cx + 36, cy + 8), (cx + 24, cy + 26), (cx - 24, cy + 26)],
                 fill=(90, 60, 40))
    draw.line([(cx, cy + 8), (cx, cy - 30)], fill=INK, width=4)
    draw.polygon([(cx + 3, cy - 28), (cx + 3, cy + 4), (cx + 28, cy + 4)], fill=(240, 240, 240))
    draw.arc([cx - 40, cy + 24, cx - 4, cy + 40], 0, 180, fill=SEA, width=3)
    draw.arc([cx + 2, cy + 24, cx + 38, cy + 40], 0, 180, fill=SEA, width=3)


def icon_shield(draw, cx, cy):
    draw.polygon([(cx, cy - 30), (cx + 26, cy - 20), (cx + 26, cy + 8), (cx, cy + 32),
                  (cx - 26, cy + 8), (cx - 26, cy - 20)], fill=(36, 92, 160))
    draw.polygon([(cx, cy - 20), (cx + 16, cy - 14), (cx + 16, cy + 4), (cx, cy + 22),
                  (cx - 16, cy + 4), (cx - 16, cy - 14)], fill=GOLD)


def icon_chart(draw, cx, cy, up=True):
    draw.line([(cx - 32, cy + 28), (cx + 34, cy + 28)], fill=GREY, width=3)
    draw.line([(cx - 32, cy + 28), (cx - 32, cy - 30)], fill=GREY, width=3)
    pts = [(cx - 26, cy + 16), (cx - 8, cy + 2), (cx + 8, cy + 10), (cx + 28, cy - 20)] if up \
        else [(cx - 26, cy - 18), (cx - 8, cy - 2), (cx + 8, cy - 10), (cx + 28, cy + 16)]
    draw.line(pts, fill=RED if not up else (30, 140, 70), width=5)
    draw.ellipse([pts[-1][0] - 5, pts[-1][1] - 5, pts[-1][0] + 5, pts[-1][1] + 5], fill=INK)


def icon_chess(draw, cx, cy):
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                draw.rectangle([cx - 28 + c * 14, cy - 28 + r * 14,
                                cx - 14 + c * 14, cy - 14 + r * 14], fill=INK)
    draw.rectangle([cx - 28, cy - 28, cx + 28, cy + 28], outline=INK, width=3)


def icon_tent(draw, cx, cy):
    draw.polygon([(cx - 36, cy + 26), (cx, cy - 26), (cx + 36, cy + 26)], fill=(120, 130, 140))
    draw.polygon([(cx - 12, cy + 26), (cx, cy - 2), (cx + 12, cy + 26)], fill=(60, 66, 74))
    for dx in (-26, 0, 26):
        draw.line([(cx + dx, cy - 34), (cx + dx - 6, cy - 20)], fill=SEA, width=3)


def icon_scales(draw, cx, cy):
    draw.line([(cx, cy - 30), (cx, cy + 26)], fill=INK, width=4)
    draw.line([(cx - 32, cy - 22), (cx + 32, cy - 22)], fill=INK, width=4)
    for dx in (-32, 32):
        draw.line([(cx + dx, cy - 22), (cx + dx - 12, cy + 2)], fill=INK, width=2)
        draw.line([(cx + dx, cy - 22), (cx + dx + 12, cy + 2)], fill=INK, width=2)
        draw.arc([cx + dx - 14, cy - 4, cx + dx + 14, cy + 16], 0, 180, fill=GOLD, width=4)
    draw.line([(cx - 16, cy + 30), (cx + 16, cy + 30)], fill=INK, width=5)


def story_card(draw, box, tag, headline, sub, icon):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(255, 255, 255), outline=(210, 202, 186), width=2)
    icon(draw, x0 + 46, y0 + 46)
    kicker(draw, x0 + 92, y0 + 8, tag)
    y = text_block(draw, (x0 + 92, y0 + 30), headline, font(SERIF_B, 19), INK, x1 - x0 - 104,
                   leading=1.08)
    text_block(draw, (x0 + 14, y0 + 96), sub, font(SANS, 15), (52, 52, 58),
               x1 - x0 - 28, leading=1.1)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    masthead(draw)

    # Lead story, left
    kicker(draw, 36, 140, "Middle East · Iran war")
    y = text_block(draw, (36, 164), "F-16 DOWN NEAR HORMUZ — DRONE BOAT RESCUES PILOT",
                   font(SERIF_B, 40), INK, 604)
    lead_scene(draw, (36, y + 8, 640, 486))
    text_block(draw, (36, 494),
               "US jet lost over the strait; pilot ejected off Oman and was picked up "
               "by an unmanned boat. Trump: pilot 'in good shape'. Cause investigated.",
               font(SANS, 17), (52, 52, 58), 604)

    # Right column: three big stories
    right = [
        ("Indonesia", "PAPUA RIOTS: TOLL RISES TO 62",
         "69 injured, 11,000 displaced after anniversary unrest.",
         lambda d, cx, cy: icon_flame(d, cx, cy, 1.1)),
        ("Russia", "BLAST AT SAROV NUCLEAR CENTRE KILLS 5",
         "Powder charge blew up in munitions shop. No radiation leak.",
         icon_atom),
        ("Diplomacy", "PUTIN SKIPS TRUMP'S FLORIDA G20",
         "Lavrov to lead Russia at 14–15 Dec Doral summit.",
         lambda d, cx, cy: icon_flag(d, cx, cy, [(255, 255, 255), (36, 72, 160), RED])),
    ]
    ry = 140
    for tag, head, sub, icon in right:
        story_card(draw, (656, ry, 988, ry + 138), tag, head, sub, icon)
        ry += 148

    # Bottom grid: nine more stories, every continent
    grid = [
        ("Europe · Economy", "LAGARDE TO CHAIR WEF DAVOS",
         "Outgoing ECB chief takes over Davos forum in March.",
         icon_peak),
        ("China", "TUNNEL FIRE IN FUJIAN KILLS 26",
         "Truck blaze trapped vehicles in Jikeng tunnel.",
         lambda d, cx, cy: icon_flame(d, cx, cy, 0.95)),
        ("Korea", "KIM HOME FROM CHINA, TIES AT 'NEW LEVEL'",
         "Leader returns from Beijing as alliance deepens.",
         lambda d, cx, cy: icon_flag(d, cx, cy, [(36, 72, 160), (255, 255, 255), RED])),
        ("Ukraine war", "EU SENDS €1.8BN FOR AIR DEFENCE",
         "New military financing as Kyiv hits Crimea bases.",
         icon_shield),
        ("United States", "FIRST MILITARY EXECUTION SINCE 1961",
         "Court won't halt firing-squad execution of Nidal Hasan.",
         icon_scales),
        ("Mediterranean", "MIGRANT BOAT SINKS OFF TUNISIA, 23 DEAD",
         "Latest deadly crossing as winter seas turn rough.",
         icon_boat),
        ("India · Markets", "RBI HIKES RATE TO 6%",
         "Repo rate up 50 points; onion prices tumble 41%.",
         lambda d, cx, cy: icon_chart(d, cx, cy, up=True)),
        ("Gaza", "WINTER STORM FLOODS SHELTERS",
         "71 schools destroyed; displaced families face floods.",
         icon_tent),
        ("Sport & nature", "CHESS KINGS DRAW; CHEETAH CUBS BORN",
         "Gukesh–Sindarov draw; cubs lift India's cheetahs to 66.",
         icon_chess),
    ]
    col_w, row_h, gx, gy = 309, 130, 36, 580
    for i, (tag, head, sub, icon) in enumerate(grid):
        cx = gx + (i % 3) * (col_w + 12)
        cy = gy + (i // 3) * (row_h + 8)
        story_card(draw, (cx, cy, cx + col_w, cy + row_h), tag, head, sub, icon)

    draw.text((36, 1000), "Saturday, 5 December 2026 · drawn front page · sources: Reuters, AP, AFP, WSJ",
              font=font(SANS, 14), fill=GREY)
    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    build()
