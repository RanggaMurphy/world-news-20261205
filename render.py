"""Render the make.fun news-image entry for 5 December 2026.

Reads sources.json in this folder and draws a 1024x1024 newspaper front
page: masthead, date line, three top headlines, region / UTC / numbers
strips, three features, a ten-item grid, a world map with numbered red
pins, twenty briefs, and a DATE CHECK footer. All pictures are vector
scenes drawn by this program; no photographs are used.

Deterministic: the same sources.json always produces the same bytes.
Run: python3 render.py [--report]
"""

import hashlib
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = os.path.join(HERE, "sources.json")
OUT = os.path.join(HERE, "entry.png")

CREAM = (247, 241, 222)
INK = (20, 20, 20)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (178, 34, 34)
DARKRED = (139, 26, 26)
GREY = (90, 90, 90)
LIGHTGREY = (200, 200, 200)
RULE = (60, 60, 60)
SKY = (176, 208, 232)
PANEL = (255, 252, 240)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    """Load a DejaVu font; fall back to the PIL default bitmap font."""
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def load_sources():
    with open(SOURCES, encoding="utf-8") as fh:
        return json.load(fh)


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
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


def draw_wrapped(draw, lines, x, y, fnt, fill, leading=None):
    """Draw lines top-down; returns the y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.25)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def fit_lines(draw, text, fnt, max_w, max_lines):
    """Wrap text and clip to max_lines, adding an ellipsis when clipped."""
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and draw.textlength(lines[-1] + "...", font=fnt) > max_w:
            lines[-1] = lines[-1].rsplit(" ", 1)[0] if " " in lines[-1] else ""
        lines[-1] = (lines[-1] + "...").strip()
    return lines


def hex_rgb(h):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


# ---------------------------------------------------------------------------
# Landmass outlines (longitude, latitude), drawn from general geography.
# Coarse but recognisable: the map must read as real continents.
# ---------------------------------------------------------------------------
NORTH_AMERICA = [
    (-168, 66), (-165, 60), (-158, 58), (-152, 60), (-145, 60), (-140, 60),
    (-135, 58), (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29),
    (-110, 24), (-105, 20), (-97, 16), (-92, 15), (-86, 12), (-83, 9),
    (-79, 9), (-81, 13), (-84, 16), (-87, 21), (-90, 21), (-91, 19),
    (-96, 19), (-97, 26), (-93, 30), (-89, 30), (-84, 30), (-81, 25),
    (-80, 32), (-76, 35), (-74, 40), (-70, 42), (-68, 45), (-65, 44),
    (-60, 46), (-55, 47), (-60, 52), (-64, 58), (-68, 58), (-72, 62),
    (-78, 62), (-85, 66), (-92, 66), (-95, 69), (-110, 68), (-125, 70),
    (-140, 70), (-155, 71), (-165, 68),
]
SOUTH_AMERICA = [
    (-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
    (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -52), (-70, -55),
    (-66, -55), (-68, -50), (-65, -45), (-62, -41), (-58, -38), (-52, -33),
    (-48, -28), (-41, -23), (-38, -15), (-35, -8), (-35, -6), (-40, -3),
    (-44, -2), (-50, 0), (-53, 4), (-58, 6), (-62, 9), (-68, 11),
    (-72, 12), (-76, 10),
]
AFRICA = [
    (-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
    (-13, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (9, -1),
    (12, -5), (13, -10), (12, -17), (15, -27), (18, -33), (20, -35),
    (26, -34), (32, -28), (35, -24), (40, -16), (40, -10), (42, -4),
    (46, 0), (51, 2), (51, 11), (48, 11), (44, 11), (43, 12), (40, 15),
    (38, 18), (37, 22), (34, 27), (32, 31), (30, 31), (25, 32), (19, 33),
    (11, 34), (10, 37), (5, 37), (-1, 35),
]
EUROPE = [
    (-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 49),
    (0, 51), (3, 53), (5, 53), (8, 57), (10, 59), (5, 60), (5, 62),
    (10, 64), (13, 66), (18, 69), (25, 71), (30, 70), (32, 68), (35, 66),
    (40, 68), (44, 68), (48, 66), (50, 69), (55, 68), (60, 69), (68, 73),
    (72, 72), (68, 68), (60, 65), (55, 60), (50, 55), (48, 50), (45, 48),
    (42, 46), (40, 44), (38, 46), (35, 44), (30, 45), (28, 44), (25, 42),
    (23, 40), (22, 38), (20, 40), (18, 40), (16, 38), (15, 40), (12, 44),
    (10, 44), (7, 44), (3, 43), (0, 40), (-2, 37), (-6, 36),
]
ASIA = [
    (68, 73), (72, 72), (75, 72), (80, 73), (90, 75), (100, 77), (110, 77),
    (120, 76), (130, 72), (140, 72), (150, 70), (160, 70), (170, 67),
    (178, 65), (170, 60), (162, 56), (158, 52), (150, 59), (142, 55),
    (140, 50), (135, 45), (130, 42), (127, 40), (122, 38), (120, 34),
    (118, 30), (115, 25), (110, 20), (108, 15), (105, 10), (103, 8),
    (100, 7), (98, 10), (95, 15), (92, 20), (90, 22), (88, 22), (85, 20),
    (82, 17), (80, 14), (77, 8), (75, 10), (73, 16), (70, 20), (66, 25),
    (62, 25), (58, 25), (56, 26), (54, 26), (52, 26), (50, 29), (48, 30),
    (44, 29), (43, 12), (40, 15), (38, 20), (36, 28), (35, 29), (34, 31),
    (36, 36), (33, 38), (30, 41), (28, 41), (33, 44), (38, 47), (40, 47),
    (45, 44), (47, 44), (50, 46), (52, 47), (55, 50), (58, 55), (60, 60),
    (65, 68),
]
AUSTRALIA = [
    (113, -22), (114, -30), (115, -35), (118, -35), (124, -33), (129, -32),
    (132, -32), (135, -35), (137, -35), (140, -38), (145, -38), (150, -37),
    (153, -32), (153, -27), (150, -23), (146, -19), (142, -11), (140, -17),
    (136, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20),
]
NEW_GUINEA = [
    (131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (147, -9),
    (142, -8), (137, -6), (132, -4),
]
NEW_ZEALAND = [
    (167, -45), (170, -42), (174, -38), (177, -38), (175, -41), (170, -43),
]
CONTINENTS = [
    NORTH_AMERICA, SOUTH_AMERICA, AFRICA, EUROPE, ASIA,
    AUSTRALIA, NEW_GUINEA, NEW_ZEALAND,
]
LAND_FILL = (214, 196, 158)
LAND_EDGE = (120, 100, 70)
SEA_FILL = (203, 224, 238)


# ---------------------------------------------------------------------------
# Vector scenes. Each draws one literal, recognisable picture inside a box
# (x, y, w, h): a jet, a blast, a street crowd, a falling chart, a court,
# a medal, a parliament dome, a bank, a chip, a snooker table, a summit.
# Every offset is a fraction of the box, so the same scene works in a tall
# feature slot and in a short grid slot.
# ---------------------------------------------------------------------------
def scene_bg(draw, box, colour):
    x, y, w, h = box
    draw.rectangle([x, y, x + w, y + h], fill=colour, outline=RULE, width=1)


def scene_jet(draw, box):
    x, y, w, h = box
    scene_bg(draw, box, SKY)
    sea_y = y + int(h * 0.72)
    draw.rectangle([x, sea_y, x + w, y + h], fill=(38, 90, 140))
    draw.line([x + 4, sea_y + 6, x + w - 4, sea_y + 6], fill=WHITE, width=2)
    draw.line([x + 8, y + int(h * 0.30), x + int(w * 0.55), y + int(h * 0.30)],
              fill=WHITE, width=3)
    cx, cy = x + int(w * 0.55), y + int(h * 0.32)
    fw, fh = int(w * 0.26), int(h * 0.16)
    draw.polygon([(cx - fw, cy), (cx + fw, cy - fh), (cx + fw + 8, cy),
                  (cx + fw, cy + fh)], fill=(40, 44, 52))
    draw.polygon([(cx - int(w * 0.04), cy - 2), (cx + int(w * 0.06), cy - int(h * 0.32)),
                  (cx + int(w * 0.11), cy - 2)], fill=(40, 44, 52))
    draw.polygon([(cx - int(w * 0.15), cy + 2), (cx - int(w * 0.06), cy + int(h * 0.24)),
                  (cx, cy + 2)], fill=(40, 44, 52))
    draw.polygon([(cx - fw, cy - 2), (cx - int(w * 0.22), cy - int(h * 0.22)),
                  (cx - int(w * 0.17), cy - 2)], fill=(40, 44, 52))
    draw.ellipse([cx + int(w * 0.17), cy - int(h * 0.05),
                  cx + int(w * 0.24), cy + int(h * 0.03)], fill=(120, 190, 230))
    bx, by = x + int(w * 0.62), sea_y + 8
    bw = int(w * 0.22)
    draw.polygon([(bx, by), (bx + bw, by), (bx + int(bw * 0.8), by + 12),
                  (bx + int(bw * 0.2), by + 12)], fill=(220, 80, 40))
    draw.line([bx + int(bw * 0.5), by, bx + int(bw * 0.5), by - 14],
              fill=INK, width=2)
    draw.polygon([(bx + int(bw * 0.5), by - 14), (bx + int(bw * 0.8), by - 8),
                  (bx + int(bw * 0.5), by - 8)], fill=RED)


def scene_blast(draw, box):
    x, y, w, h = box
    scene_bg(draw, box, (240, 214, 170))
    draw.rectangle([x + int(w * 0.06), y + int(h * 0.45),
                    x + int(w * 0.62), y + h - 8], fill=(110, 110, 112))
    draw.rectangle([x + int(w * 0.09), y + int(h * 0.30),
                    x + int(w * 0.15), y + int(h * 0.45)], fill=(90, 90, 92))
    for i in range(3):
        wx = x + int(w * 0.12) + i * int(w * 0.17)
        draw.rectangle([wx, y + int(h * 0.55), wx + int(w * 0.09),
                        y + int(h * 0.72)], fill=(255, 220, 130))
    import math
    cx, cy = x + int(w * 0.78), y + int(h * 0.38)
    r0 = int(min(w, h) * 0.46)
    for r, col in ((r0, (230, 60, 30)), (int(r0 * 0.74), (245, 140, 40)),
                   (int(r0 * 0.48), (255, 210, 60))):
        pts = []
        for k in range(16):
            ang = k * math.pi / 8
            rr = r if k % 2 == 0 else r * 0.55
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        draw.polygon(pts, fill=col)
    sr = int(min(w, h) * 0.13)
    for sx, sy in ((cx - int(w * 0.20), cy - int(h * 0.34)),
                   (cx - int(w * 0.09), cy - int(h * 0.44)),
                   (cx + int(w * 0.03), cy - int(h * 0.40))):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 120, 120))
    tx, ty = x + int(w * 0.37), y + int(h * 0.52)
    tr = int(min(w, h) * 0.12)
    draw.polygon([(tx, ty - tr), (tx + tr, ty + tr), (tx - tr, ty + tr)],
                 fill=(255, 210, 0), outline=INK)


def scene_street(draw, box):
    x, y, w, h = box
    scene_bg(draw, box, (226, 214, 190))
    for i, bhf in enumerate((0.58, 0.74, 0.64, 0.80)):
        bx = x + int(w * 0.03) + i * int(w * 0.24)
        bh = int(h * bhf)
        draw.rectangle([bx, y + h - int(h * 0.10) - bh,
                        bx + int(w * 0.20), y + h - int(h * 0.10)],
                       fill=(150, 132, 110))
        draw.rectangle([bx + int(w * 0.04), y + h - int(h * 0.10) - bh,
                        bx + int(w * 0.13), y + h - int(h * 0.10) - bh + int(h * 0.16)],
                       fill=(90, 110, 150))
    draw.rectangle([x, y + int(h * 0.90), x + w, y + h], fill=(120, 118, 110))
    for i in range(7):
        hx = x + int(w * 0.09) + i * int((w * 0.82) / 6)
        hy = y + int(h * 0.66)
        hr = max(3, int(h * 0.07))
        draw.ellipse([hx - hr, hy - hr * 2, hx + hr, hy], fill=(60, 48, 36))
        draw.polygon([(hx - hr - 4, hy + int(h * 0.22)),
                      (hx + hr + 4, hy + int(h * 0.22)),
                      (hx + hr, hy), (hx - hr, hy)],
                     fill=(40, 60, 110) if i % 2 else (140, 40, 40))
    px = x + int(w * 0.30)
    draw.rectangle([px, y + int(h * 0.18), px + int(w * 0.32), y + int(h * 0.34)],
                   fill=WHITE, outline=INK, width=2)
    draw.line([px + int(w * 0.05), y + int(h * 0.26),
               px + int(w * 0.27), y + int(h * 0.26)], fill=RED, width=3)


def scene_chart(draw, box):
    x, y, w, h = box
    scene_bg(draw, box, WHITE)
    ox, oy = x + int(w * 0.08), y + h - int(h * 0.18)
    draw.line([ox, y + int(h * 0.11), ox, oy], fill=INK, width=2)
    draw.line([ox, oy, x + w - int(w * 0.05), oy], fill=INK, width=2)
    heights = [0.20, 0.29, 0.24, 0.38, 0.33, 0.49, 0.42, 0.58]
    bw = int((w * 0.80) // len(heights))
    for i, hf in enumerate(heights):
        bx = ox + int(w * 0.03) + i * bw
        hh = int(h * hf)
        col = (40, 120, 70) if i < 5 else (200, 60, 40)
        draw.rectangle([bx, oy - hh, bx + bw - 4, oy], fill=col)
    pts = [(ox + int(w * 0.03), y + int(h * 0.24)),
           (ox + int(w * 0.20), y + int(h * 0.33)),
           (ox + int(w * 0.37), y + int(h * 0.29)),
           (ox + int(w * 0.54), y + int(h * 0.49)),
           (ox + int(w * 0.70), y + int(h * 0.73)),
           (ox + int(w * 0.84), y + int(h * 0.90))]
    draw.line(pts, fill=RED, width=3)
    ex, ey = pts[-1]
    ar = max(4, int(min(w, h) * 0.12))
    draw.polygon([(ex, ey), (ex - ar, ey - 4), (ex - 4, ey - ar)], fill=RED)
    draw.text((x + int(w * 0.60), y + int(h * 0.06)), "-19%",
              font=SANS_B(max(10, int(h * 0.22))), fill=RED)


def scene_court(draw, box):
    x, y, w, h = box
    scene_bg(draw, box, (232, 226, 210))
    cx = x + w // 2
    draw.polygon([(cx - int(w * 0.35), y + int(h * 0.38)),
                  (cx + int(w * 0.35), y + int(h * 0.38)),
                  (cx, y + int(h * 0.09))], fill=(150, 140, 120), outline=INK)
    draw.ellipse([cx - int(w * 0.05), y + int(h * 0.20),
                  cx + int(w * 0.05), y + int(h * 0.38)], fill=(120, 110, 90))
    for i in range(4):
        colx = x + int(w * 0.13) + i * int(w * 0.22)
        draw.rectangle([colx, y + int(h * 0.42), colx + int(w * 0.07),
                        y + int(h * 0.78)], fill=(235, 230, 215), outline=INK)
    draw.rectangle([x + int(w * 0.08), y + int(h * 0.78),
                    x + int(w * 0.92), y + int(h * 0.86)], fill=(150, 140, 120))
    draw.rectangle([x + int(w * 0.05), y + int(h * 0.86),
                    x + int(w * 0.95), y + int(h * 0.94)], fill=(130, 120, 100))
    draw.line([cx, y + int(h * 0.44), cx, y + int(h * 0.62)], fill=INK, width=2)


def scene_medal(draw, box):
    x, y, w, h = box
    scene_bg(draw, box, (238, 232, 214))
    cx, cy = x + w // 2, y + int(h * 0.58)
    draw.polygon([(cx - int(w * 0.13), y + int(h * 0.09)),
                  (cx - int(w * 0.03), y + int(h * 0.09)),
                  (cx - int(w * 0.07), cy - int(h * 0.24)),
                  (cx - int(w * 0.17), cy - int(h * 0.24))], fill=(30, 90, 160))
    draw.polygon([(cx + int(w * 0.13), y + int(h * 0.09)),
                  (cx + int(w * 0.03), y + int(h * 0.09)),
                  (cx + int(w * 0.07), cy - int(h * 0.24)),
                  (cx + int(w * 0.17), cy - int(h * 0.24))], fill=(180, 40, 40))
    r = int(h * 0.36)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(212, 175, 55),
                 outline=(140, 105, 20), width=3)
    r2 = int(r * 0.7)
    draw.ellipse([cx - r2, cy - r2, cx + r2, cy + r2],
                 outline=(140, 105, 20), width=2)
    fs = max(10, int(h * 0.28))
    tw = draw.textlength("N", font=SERIF_B(fs))
    draw.text((cx - tw / 2, cy - fs / 2), "N", font=SERIF_B(fs),
              fill=(120, 85, 10))
    for k in range(5):
        lx = cx - int(w * 0.22) + k * int(w * 0.11)
        draw.line([lx, cy + int(h * 0.44), lx + 8, cy + int(h * 0.50)],
                  fill=(60, 110, 60), width=2)


def scene_parliament(draw, box):
    x, y, w, h = box
    scene_bg(draw, box, (222, 232, 238))
    cx = x + w // 2
    draw.pieslice([cx - int(w * 0.17), y + int(h * 0.13),
                   cx + int(w * 0.17), y + int(h * 0.68)], 180, 360,
                  fill=(60, 110, 140))
    draw.rectangle([cx - int(w * 0.17), y + int(h * 0.42),
                    cx + int(w * 0.17), y + int(h * 0.51)], fill=(60, 110, 140))
    draw.line([cx, y + int(h * 0.02), cx, y + int(h * 0.15)], fill=INK, width=2)
    draw.polygon([(cx, y + int(h * 0.02)), (cx + int(w * 0.09), y + int(h * 0.07)),
                  (cx, y + int(h * 0.11))], fill=(40, 140, 70))
    for i in range(4):
        colx = x + int(w * 0.11) + i * int(w * 0.21)
        draw.rectangle([colx, y + int(h * 0.53), colx + int(w * 0.065),
                        y + int(h * 0.80)], fill=(240, 236, 222), outline=INK)
    draw.rectangle([x + int(w * 0.06), y + int(h * 0.80),
                    x + int(w * 0.94), y + int(h * 0.88)], fill=(150, 140, 120))
    draw.rectangle([x + int(w * 0.03), y + int(h * 0.88),
                    x + int(w * 0.97), y + int(h * 0.96)], fill=(130, 120, 100))


def scene_bank(draw, box):
    x, y, w, h = box
    scene_bg(draw, box, (228, 236, 228))
    cx = x + w // 2
    draw.polygon([(cx - int(w * 0.38), y + int(h * 0.33)),
                  (cx + int(w * 0.38), y + int(h * 0.33)),
                  (cx, y + int(h * 0.09))], fill=(90, 110, 90), outline=INK)
    for i in range(4):
        colx = x + int(w * 0.12) + i * int(w * 0.21)
        draw.rectangle([colx, y + int(h * 0.38), colx + int(w * 0.07),
                        y + int(h * 0.76)], fill=(245, 242, 228), outline=INK)
    draw.rectangle([x + int(w * 0.07), y + int(h * 0.76),
                    x + int(w * 0.93), y + int(h * 0.84)], fill=(90, 110, 90))
    draw.rectangle([x + int(w * 0.04), y + int(h * 0.84),
                    x + int(w * 0.96), y + int(h * 0.92)], fill=(70, 90, 70))
    draw.line([x + int(w * 0.13), y + int(h * 0.68),
               x + int(w * 0.85), y + int(h * 0.55)], fill=(30, 120, 60), width=3)
    ax, ay = x + int(w * 0.85), y + int(h * 0.55)
    ar = max(4, int(min(w, h) * 0.12))
    draw.polygon([(ax, ay), (ax - ar, ay + 2), (ax - 4, ay + ar)],
                 fill=(30, 120, 60))
    draw.text((x + int(w * 0.08), y + int(h * 0.10)), "6%",
              font=SANS_B(max(10, int(h * 0.24))), fill=(30, 120, 60))


def scene_chip(draw, box):
    x, y, w, h = box
    scene_bg(draw, box, (20, 30, 44))
    cx, cy = x + w // 2, y + h // 2
    for i in range(4):
        py = y + int(h * 0.16) + i * int(h * 0.20)
        draw.rectangle([x + int(w * 0.04), py, x + int(w * 0.13), py + 6],
                       fill=(180, 180, 190))
        draw.rectangle([x + int(w * 0.87), py, x + int(w * 0.96), py + 6],
                       fill=(180, 180, 190))
    for i in range(4):
        px = x + int(w * 0.16) + i * int(w * 0.20)
        draw.rectangle([px, y + int(h * 0.08), px + 6, y + int(h * 0.28)],
                       fill=(180, 180, 190))
        draw.rectangle([px, y + int(h * 0.72), px + 6, y + int(h * 0.92)],
                       fill=(180, 180, 190))
    draw.rectangle([cx - int(w * 0.22), cy - int(h * 0.44),
                    cx + int(w * 0.22), cy + int(h * 0.44)], fill=(60, 70, 95),
                   outline=(160, 170, 200), width=2)
    draw.rectangle([cx - int(w * 0.13), cy - int(h * 0.27),
                    cx + int(w * 0.13), cy + int(h * 0.27)], fill=(40, 200, 170),
                   outline=WHITE, width=2)
    draw.line([cx - int(w * 0.09), cy - int(h * 0.11),
               cx + int(w * 0.09), cy - int(h * 0.11)], fill=(10, 40, 50), width=2)
    draw.line([cx - int(w * 0.09), cy + int(h * 0.02),
               cx + int(w * 0.03), cy + int(h * 0.02)], fill=(10, 40, 50), width=2)
    draw.line([cx - int(w * 0.09), cy + int(h * 0.16),
               cx + int(w * 0.06), cy + int(h * 0.16)], fill=(10, 40, 50), width=2)
    kx, ky = cx + int(w * 0.28), cy - int(h * 0.30)
    kr = max(4, int(h * 0.13))
    draw.ellipse([kx - kr, ky - kr, kx + kr, ky + kr], outline=RED, width=3)
    draw.line([kx, ky, kx, ky - kr + 2], fill=RED, width=2)
    draw.line([kx, ky, kx + kr - 3, ky - 3], fill=RED, width=2)


def scene_snooker(draw, box):
    x, y, w, h = box
    scene_bg(draw, box, (210, 196, 170))
    draw.rectangle([x + int(w * 0.05), y + int(h * 0.16),
                    x + int(w * 0.95), y + int(h * 0.84)], fill=(90, 60, 30))
    draw.rectangle([x + int(w * 0.08), y + int(h * 0.22),
                    x + int(w * 0.92), y + int(h * 0.78)], fill=(20, 120, 70))
    for px, py in ((x + int(w * 0.08), y + int(h * 0.22)),
                   (x + w // 2, y + int(h * 0.22)),
                   (x + int(w * 0.92), y + int(h * 0.22)),
                   (x + int(w * 0.08), y + int(h * 0.78)),
                   (x + w // 2, y + int(h * 0.78)),
                   (x + int(w * 0.92), y + int(h * 0.78))):
        draw.ellipse([px - 5, py - 5, px + 5, py + 5], fill=BLACK)
    br = max(3, int(h * 0.07))
    for row in range(3):
        for col in range(row + 1):
            bx = x + int(w * 0.58) + col * int(br * 2 + 1) - row * br
            by = y + int(h * 0.42) + row * int(br * 2 + 1)
            draw.ellipse([bx - br, by - br, bx + br, by + br],
                         fill=(200, 30, 30), outline=(120, 10, 10))
    cxx, cyy = x + int(w * 0.20), y + int(h * 0.42)
    draw.ellipse([cxx - br, cyy - br, cxx + br, cyy + br], fill=WHITE,
                 outline=GREY)
    draw.line([x + int(w * 0.10), y + int(h * 0.28),
               x + int(w * 0.27), y + int(h * 0.46)], fill=(150, 110, 60), width=4)
    draw.text((x + int(w * 0.74), y + int(h * 0.66)), "6-4",
              font=SANS_B(max(10, int(h * 0.22))), fill=WHITE)


def scene_summit(draw, box):
    x, y, w, h = box
    scene_bg(draw, box, (226, 228, 214))
    draw.ellipse([x + int(w * 0.07), y + int(h * 0.55),
                  x + int(w * 0.93), y + int(h * 0.82)], fill=(120, 70, 50))
    draw.rectangle([x + int(w * 0.07), y + int(h * 0.62),
                    x + int(w * 0.93), y + int(h * 0.78)], fill=(120, 70, 50))
    flag_cols = [(40, 140, 70), (30, 90, 160), (200, 40, 40), (220, 170, 30),
                 (120, 60, 160)]
    for i, col in enumerate(flag_cols):
        fx = x + int(w * 0.12) + i * int((w * 0.76) / 4)
        draw.line([fx, y + int(h * 0.13), fx, y + int(h * 0.55)], fill=INK,
                  width=2)
        if i == 3:
            draw.polygon([(fx, y + int(h * 0.16)),
                          (fx + int(w * 0.13), y + int(h * 0.22)),
                          (fx, y + int(h * 0.33))], fill=col)
        else:
            draw.rectangle([fx, y + int(h * 0.16), fx + int(w * 0.14),
                            y + int(h * 0.38)], fill=col)
    for i in range(5):
        hx = x + int(w * 0.15) + i * int((w * 0.70) / 4)
        hr = max(3, int(h * 0.09))
        hy = y + int(h * 0.44)
        draw.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=(200, 170, 140))
        draw.rectangle([hx - hr - 4, hy + hr, hx + hr + 4,
                        y + int(h * 0.58)], fill=(40, 40, 60))



SCENES = {
    "jet": scene_jet,
    "blast": scene_blast,
    "street": scene_street,
    "chart": scene_chart,
    "court": scene_court,
    "medal": scene_medal,
    "parliament": scene_parliament,
    "bank": scene_bank,
    "chip": scene_chip,
    "snooker": scene_snooker,
    "summit": scene_summit,
}


def draw_scene(draw, kind, box):
    fn = SCENES.get(kind, scene_chart)
    fn(draw, box)


# ---------------------------------------------------------------------------
# Page layout. All coordinates are in the 1024x1024 canvas.
# ---------------------------------------------------------------------------
def centre(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)


def draw_masthead(draw, data):
    draw.rectangle([0, 0, W, 54], fill=BLACK)
    centre(draw, 6, data["masthead"], SERIF_B(40), WHITE)
    draw.rectangle([0, 54, W, 58], fill=RED)


def draw_date_line(draw, data):
    centre(draw, 62, data["date_line"], SERIF_B(34), INK)
    draw.line([8, 100, W - 8, 100], fill=RULE, width=2)


def draw_top_headlines(draw, data):
    heads = data["top_headlines"]
    col_w = (W - 16) // 3
    fnt = SANS_B(15)
    for i, head in enumerate(heads):
        x = 8 + i * col_w
        if i:
            draw.line([x - 6, 106, x - 6, 122], fill=LIGHTGREY, width=1)
        lines = fit_lines(draw, head, fnt, col_w - 16, 1)
        draw.text((x + 4, 104), lines[0], font=fnt, fill=DARKRED)
    draw.line([8, 128, W - 8, 128], fill=RULE, width=1)


def region_counts(stories):
    counts = {}
    order = ["North America", "Europe", "Asia", "Middle East", "Africa",
             "Oceania", "South America"]
    for st in stories:
        counts[st["region"]] = counts.get(st["region"], 0) + 1
    return [(r, counts[r]) for r in order if r in counts]


def draw_region_strip(draw, data):
    counts = region_counts(data["stories"])
    fnt = SANS_B(13)
    x = 8
    y = 132
    draw.rectangle([8, 130, W - 8, 150], fill=(232, 226, 204))
    for region, n in counts:
        label = "%s %d" % (region.upper(), n)
        w = draw.textlength(label, font=fnt) + 16
        draw.rectangle([x, 131, x + w, 149], outline=RULE, width=1)
        draw.text((x + 8, y), label, font=fnt, fill=INK)
        x += w + 6
    draw.text((x + 4, y), "7 REGIONS", font=fnt, fill=RED)


def draw_utc_strip(draw, data):
    fnt_b = SANS_B(12)
    fnt = SANS(12)
    draw.text((8, 154), "THE DAY IN UTC", font=fnt_b, fill=INK)
    x = 128
    for item in data["utc_strip"]:
        draw.text((x, 154), item["time"], font=fnt_b, fill=RED)
        tw = draw.textlength(item["time"], font=fnt_b)
        draw.text((x + tw + 4, 154), item["label"], font=fnt, fill=INK)
        x += tw + 4 + draw.textlength(item["label"], font=fnt) + 12
    draw.line([8, 172, W - 8, 172], fill=RULE, width=1)


def draw_numbers_strip(draw, data):
    nums = data["numbers_strip"]
    draw.rectangle([8, 176, W - 8, 214], outline=RULE, width=1)
    draw.text((14, 182), "THE DAY", font=SANS_B(12), fill=RED)
    draw.text((14, 197), "IN NUMBERS", font=SANS_B(12), fill=RED)
    col_w = (W - 16 - 130) // len(nums)
    for i, item in enumerate(nums):
        x = 8 + 130 + i * col_w
        centre_in(draw, x, col_w, 178, item["value"], SANS_B(20), DARKRED)
        centre_in(draw, x, col_w, 200, item["label"], SANS(11), GREY)
        if i:
            draw.line([x - 4, 180, x - 4, 210], fill=LIGHTGREY, width=1)


def centre_in(draw, x, w, y, text, fnt, fill):
    tw = draw.textlength(text, font=fnt)
    draw.text((x + (w - tw) / 2, y), text, font=fnt, fill=fill)


def certainty_colour(label):
    return {
        "CONFIRMED": (30, 120, 60),
        "OFFICIAL": (20, 80, 160),
        "REPORTED": (160, 110, 10),
        "CLAIM": (178, 34, 34),
    }.get(label, GREY)


def draw_certainty(draw, x, y, label, size=10):
    fnt = SANS_B(size)
    w = draw.textlength(label, font=fnt) + 10
    col = certainty_colour(label)
    draw.rectangle([x, y, x + w, y + size + 4], fill=WHITE, outline=col, width=1)
    draw.text((x + 5, y + 1), label, font=fnt, fill=col)
    return w


def draw_feature(draw, st, box):
    x, y, w, h = box
    draw.rectangle([x, y, x + w, y + h], fill=PANEL, outline=RULE, width=1)
    draw_scene(draw, st["scene"], (x + 6, y + 6, w - 12, 80))
    n_fnt = SERIF_B(22)
    draw.text((x + 8, y + 88), str(st["n"]), font=n_fnt, fill=RED)
    hx = x + 34
    head_lines = fit_lines(draw, st["headline"], SERIF_B(18), w - 42, 2)
    draw_wrapped(draw, head_lines, hx, y + 90, SERIF_B(18), INK, 21)
    summ = " ".join(st["summary"])
    sum_lines = fit_lines(draw, summ, SANS(13), w - 16, 2)
    draw_wrapped(draw, sum_lines, x + 8, y + 132, SANS(13), INK, 13)
    draw_certainty(draw, x + 8, y + h - 16, st["certainty"])
    place = "%s, %s" % (st["place"], st["country"])
    pw = draw.textlength(place, font=SANS(10))
    draw.text((x + w - 8 - pw, y + h - 15), place, font=SANS(10), fill=GREY)


def draw_features(draw, data):
    feats = [s for s in data["stories"] if s["tier"] == "feature"]
    col_w, gap = 328, 8
    for i, st in enumerate(feats):
        x = 8 + i * (col_w + gap)
        draw_feature(draw, st, (x, 218, col_w, 178))


def draw_grid_card(draw, st, box):
    x, y, w, h = box
    draw.rectangle([x, y, x + w, y + h], fill=WHITE, outline=RULE, width=1)
    draw_scene(draw, st["scene"], (x + 4, y + 4, w - 8, 36))
    # certainty rides on the scene's top-right corner to save room
    draw_certainty(draw, x + w - 70, y + 6, st["certainty"], size=9)
    n_fnt = SERIF_B(16)
    draw.text((x + 6, y + 42), str(st["n"]), font=n_fnt, fill=RED)
    hx = x + 26 if st["n"] < 10 else x + 36
    head_lines = fit_lines(draw, st["headline"], SANS_B(12), w - (hx - x) - 6, 2)
    draw_wrapped(draw, head_lines, hx, y + 44, SANS_B(12), INK, 13)
    summ = " ".join(st["summary"])
    sum_lines = fit_lines(draw, summ, SANS(11), w - 12, 2)
    draw_wrapped(draw, sum_lines, x + 6, y + 70, SANS(11), INK, 12)


def draw_grid(draw, data):
    grid = [s for s in data["stories"] if s["tier"] == "grid"]
    col_w, row_h, gap = 198, 95, 6
    for i, st in enumerate(grid):
        col, row = i % 5, i // 5
        x = 8 + col * (col_w + gap)
        y = 400 + row * (row_h + gap)
        draw_grid_card(draw, st, (x, y, col_w, row_h))


# ---------------------------------------------------------------------------
# Map: equirectangular projection of the embedded landmass, red pins 1-13,
# and the pin legend near the centre of the map section.
# ---------------------------------------------------------------------------
MAP_LON_MIN, MAP_LON_MAX = -168.0, 178.0
MAP_LAT_MIN, MAP_LAT_MAX = -55.0, 75.0


def map_project(lon, lat, box):
    x, y, w, h = box
    scale = min(w / (MAP_LON_MAX - MAP_LON_MIN),
                h / (MAP_LAT_MAX - MAP_LAT_MIN))
    mw = (MAP_LON_MAX - MAP_LON_MIN) * scale
    mh = (MAP_LAT_MAX - MAP_LAT_MIN) * scale
    ox = x + (w - mw) / 2
    oy = y + (h - mh) / 2
    px = ox + (lon - MAP_LON_MIN) * scale
    py = oy + (MAP_LAT_MAX - lat) * scale
    return px, py


def draw_map(draw, data):
    draw.text((8, 600), "WHERE IT HAPPENED", font=SANS_B(16), fill=INK)
    draw.line([8, 618, 240, 618], fill=RED, width=2)
    box = (8, 622, 592, 112)
    draw.rectangle([box[0], box[1], box[0] + box[2], box[1] + box[3]],
                   fill=SEA_FILL, outline=RULE, width=1)
    for poly in CONTINENTS:
        pts = [map_project(lon, lat, box) for lon, lat in poly]
        draw.polygon(pts, fill=LAND_FILL, outline=LAND_EDGE)
    # graticule: equator and tropics, faint
    for lat in (0, 23.4, -23.4):
        x1, y1 = map_project(MAP_LON_MIN, lat, box)
        x2, y2 = map_project(MAP_LON_MAX, lat, box)
        draw.line([x1, y1, x2, y2], fill=(170, 195, 210), width=1)
    pictured = [s for s in data["stories"] if s["tier"] in ("feature", "grid")]
    # Nudges keep the crowded US east-coast pins readable: a thin leader
    # joins each nudged pin to its true position on the map.
    nudges = {4: (-4, -14), 5: (4, 12), 6: (18, -4), 12: (-10, 10)}
    for st in pictured:
        px, py = map_project(st["lon"], st["lat"], box)
        dx, dy = nudges.get(st["n"], (0, 0))
        if (dx, dy) != (0, 0):
            draw.line([px, py, px + dx, py + dy], fill=GREY, width=1)
        px, py = px + dx, py + dy
        r = 9
        draw.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                     outline=WHITE, width=2)
        label = str(st["n"])
        tw = draw.textlength(label, font=SANS_B(10))
        draw.text((px - tw / 2, py - 6), label, font=SANS_B(10), fill=WHITE)
    draw_legend(draw, data, (616, 622, 400, 112))


def draw_legend(draw, data, box):
    x, y, w, h = box
    draw.text((x, y), "Pins are numbered to match stories 1-13",
              font=SANS_B(12), fill=INK)
    pictured = [s for s in data["stories"] if s["tier"] in ("feature", "grid")]
    fnt_n = SANS_B(11)
    fnt_c = SANS_B(11)
    fnt_p = SANS(11)
    col_w = w // 2
    for i, st in enumerate(pictured):
        col, row = i % 2, i // 2
        ex = x + col * col_w
        ey = y + 18 + row * 14
        num = "%d " % st["n"]
        draw.text((ex, ey), num, font=fnt_n, fill=RED)
        nx = ex + draw.textlength(num, font=fnt_n)
        country = st["country"].upper()
        col_rgb = hex_rgb(data["country_colors"].get(st["country"], "#333333"))
        draw.text((nx, ey), country, font=fnt_c, fill=col_rgb)
        cx = nx + draw.textlength(country, font=fnt_c) + 4
        place = st["place"]
        if draw.textlength(place, font=fnt_p) > col_w - (cx - ex) - 2:
            place = place.split(",")[0]
        draw.text((cx, ey), place, font=fnt_p, fill=INK)


# ---------------------------------------------------------------------------
# Briefs: two columns, one line each. The story number is red; the place
# name in the line carries its country colour; the rest stays black.
# ---------------------------------------------------------------------------
def brief_segments(st, data):
    """Split a brief line into (text, colour) runs for drawing."""
    country = st["country"]
    place = st["place"].split(",")[0]
    head = st["headline"]
    colour = hex_rgb(data["country_colors"].get(country, "#333333"))
    # Colour the country or place name wherever it appears in the headline.
    for token in (country, place):
        idx = head.find(token)
        if idx >= 0:
            return [(head[:idx], INK), (token, colour),
                    (head[idx + len(token):], INK)]
    return [(head + "  ", INK), (place, colour)]


def draw_briefs(draw, data):
    briefs = [s for s in data["stories"] if s["tier"] == "brief"]
    draw.text((8, 738), "ALSO ON SATURDAY 5 DECEMBER", font=SANS_B(15), fill=INK)
    draw.line([8, 756, 300, 756], fill=RED, width=2)
    fnt = SANS(15)
    fnt_n = SANS_B(15)
    col_w = 500
    for i, st in enumerate(briefs):
        col, row = i % 2, i // 2
        x = 8 + col * (col_w + 8)
        y = 760 + row * 17
        num = "%d. " % st["n"]
        draw.text((x, y), num, font=fnt_n, fill=RED)
        tx = x + draw.textlength(num, font=fnt_n)
        # keep the whole line inside its column: reserve room for the
        # coloured place name at the end before shortening the headline
        segs = brief_segments(st, data)
        tail_w = sum(draw.textlength(t, font=fnt) for t, _ in segs[1:])
        head = st["headline"]
        avail = col_w - (tx - x) - tail_w - 8
        while head and draw.textlength(head, font=fnt) > avail:
            head = head.rsplit(" ", 1)[0] if " " in head else ""
        st_line = dict(st)
        st_line["headline"] = head
        for text, colour in brief_segments(st_line, data):
            if not text:
                continue
            draw.text((tx, y), text, font=fnt, fill=colour)
            tx += draw.textlength(text, font=fnt)


# ---------------------------------------------------------------------------
# Footer: red-framed DATE CHECK on the left, HOW SURE legend on the right.
# ---------------------------------------------------------------------------
def draw_footer(draw, data):
    y0, y1 = 938, 1020
    draw.rectangle([8, y0, 664, y1], outline=RED, width=2)
    draw.text((16, y0 + 6), "DATE CHECK", font=SANS_B(14), fill=RED)
    stmt = data["date_check"]["statement"]
    lines = fit_lines(draw, stmt, SANS(12), 640, 2)
    yy = draw_wrapped(draw, lines, 16, y0 + 24, SANS(12), INK, 15)
    excl = data["date_check"]["excluded"]
    etext = "Left out for being from another day: " + "; ".join(
        "%s (%s)" % (e["title"], e["reason"]) for e in excl) + "."
    elines = fit_lines(draw, etext, SANS(11), 640, 2)
    draw_wrapped(draw, elines, 16, yy + 2, SANS(11), GREY, 14)
    draw.rectangle([672, y0, 1016, y1], outline=RULE, width=1)
    draw.text((682, y0 + 6), "HOW SURE ARE WE?", font=SANS_B(13), fill=INK)
    yy = y0 + 24
    for item in data["how_sure"]:
        col = certainty_colour(item["label"])
        draw.rectangle([682, yy + 2, 694, yy + 12], fill=col)
        draw.text((700, yy), item["label"], font=SANS_B(11), fill=INK)
        lw = draw.textlength(item["label"], font=SANS_B(11))
        draw.text((700 + lw + 8, yy), item["meaning"], font=SANS(11), fill=GREY)
        yy += 14


# ---------------------------------------------------------------------------
# Layout audit: every text block is measured against the space it was
# given, so overflow is caught here instead of on the page.
# ---------------------------------------------------------------------------
def audit(draw, data):
    problems = []
    feats = [s for s in data["stories"] if s["tier"] == "feature"]
    for st in feats:
        head = fit_lines(draw, st["headline"], SERIF_B(18), 328 - 42, 2)
        if len(wrap(draw, st["headline"], SERIF_B(18), 328 - 42)) > 2:
            problems.append("feature %d headline needs >2 lines" % st["n"])
        summ = fit_lines(draw, " ".join(st["summary"]), SANS(13), 328 - 16, 2)
        if len(wrap(draw, " ".join(st["summary"]), SANS(13), 328 - 16)) > 2:
            problems.append("feature %d summary needs >2 lines" % st["n"])
    grid = [s for s in data["stories"] if s["tier"] == "grid"]
    for st in grid:
        if len(wrap(draw, st["headline"], SANS_B(12), 198 - 30)) > 2:
            problems.append("grid %d headline needs >2 lines" % st["n"])
        if len(wrap(draw, " ".join(st["summary"]), SANS(11), 198 - 12)) > 2:
            problems.append("grid %d summary needs >2 lines" % st["n"])
    briefs = [s for s in data["stories"] if s["tier"] == "brief"]
    for st in briefs:
        if draw.textlength(st["headline"], font=SANS(15)) > 500 - 30:
            problems.append("brief %d headline overflows its column" % st["n"])
    pictured = [s for s in data["stories"]
                if s["tier"] in ("feature", "grid")]
    for st in pictured:
        px, py = map_project(st["lon"], st["lat"], (8, 622, 592, 112))
        if not (8 <= px <= 600 and 622 <= py <= 734):
            problems.append("pin %d falls outside the map" % st["n"])
    return problems


def render(report=False):
    data = load_sources()
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw, data)
    draw_date_line(draw, data)
    draw_top_headlines(draw, data)
    draw_region_strip(draw, data)
    draw_utc_strip(draw, data)
    draw_numbers_strip(draw, data)
    draw_features(draw, data)
    draw_grid(draw, data)
    draw_map(draw, data)
    draw_briefs(draw, data)
    draw_footer(draw, data)
    problems = audit(draw, data)
    img.save(OUT, format="PNG")
    size = os.path.getsize(OUT)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    counts = region_counts(data["stories"])
    print("stories: %d (features %d, grid %d, briefs %d)" % (
        len(data["stories"]),
        len([s for s in data["stories"] if s["tier"] == "feature"]),
        len([s for s in data["stories"] if s["tier"] == "grid"]),
        len([s for s in data["stories"] if s["tier"] == "brief"])))
    print("regions: %s" % ", ".join("%s %d" % c for c in counts))
    print("entry.png: %d bytes sha256 %s" % (size, digest))
    if report:
        print("layout audit: %s" % ("PASS" if not problems else "FAIL"))
        for p in problems:
            print("  - " + p)
    return problems


if __name__ == "__main__":
    problems = render(report="--report" in sys.argv)
    sys.exit(1 if problems and "--report" in sys.argv else 0)
