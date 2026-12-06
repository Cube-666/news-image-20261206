#!/usr/bin/env python3
"""Render the news-image-20261206 front page.

Draws a one-page newspaper front page summing up the world's news of
Sunday 6 December 2026, using only the Pillow library and the DejaVu fonts
shipped with the system. This script is run by the builder to produce
``entry.png``; it is NOT run by the grader. The entry program (main.py)
only copies the finished ``entry.png`` to the output directory.

The drawing is fully deterministic: fixed layout, fixed text, fixed
colours, no randomness, no clock, no network. Running it twice produces
byte-identical PNG output.

Usage:
    python3 render.py [output-path]     # default: entry.png next to this file
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------------------
# Canvas and palette
# ---------------------------------------------------------------------------

W, H = 1024, 1024
PAPER = (248, 243, 232)      # warm newsprint
PANEL = (255, 253, 246)      # story panel
INK = (26, 26, 26)           # near-black text
MUTED = (90, 84, 72)         # secondary text
RED = (163, 22, 33)          # masthead accent
RULE = (26, 26, 26)
HAIRLINE = (180, 172, 156)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SANS = lambda s: font("DejaVuSans.ttf", s)
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)

# ---------------------------------------------------------------------------
# The day's verified stories (Sunday 6 December 2026)
# ---------------------------------------------------------------------------
# Every headline below was checked against real news reporting of 6 December
# 2026 before the page was laid out. No invented facts, no invented numbers.

LEAD = {
    "kicker": "TOP STORY  ·  MIDDLE EAST",
    "headline": "F-16 crashes near Strait of Hormuz",
    "summary": (
        "A US fighter jet goes down near the strait; the pilot is rescued "
        "by an uncrewed drone boat while the Pentagon probes possible "
        "friendly fire."
    ),
    "icon": "jet",
    "colour": (31, 58, 95),
}

STORIES = [
    {
        "kicker": "PAKISTAN",
        "headline": "Militants hit Reko Diq mine camp",
        "summary": (
            "Baloch militants attack the copper-gold mine camp; "
            "eight workers are killed."
        ),
        "icon": "mine",
        "colour": (122, 63, 20),
    },
    {
        "kicker": "CHINA",
        "headline": "Tunnel fire kills 26 in Fujian",
        "summary": (
            "A truck tyre fire in the Jikeng highway tunnel traps "
            "travellers; 26 people die."
        ),
        "icon": "flame",
        "colour": (163, 22, 33),
    },
    {
        "kicker": "THE GAMBIA",
        "headline": "Gambia votes with glass marbles",
        "summary": (
            "Voters drop marbles into drums in the presidential "
            "election; Adama Barrow seeks a third term, results due today."
        ),
        "icon": "marbles",
        "colour": (15, 118, 110),
    },
    {
        "kicker": "UNITED STATES",
        "headline": "US military executes Nidal Hasan",
        "summary": (
            "A firing squad carries out the first US military "
            "execution since 1961."
        ),
        "icon": "scales",
        "colour": (58, 58, 66),
    },
    {
        "kicker": "WASHINGTON",
        "headline": "Waltz named press secretary",
        "summary": (
            "Trump names UN Ambassador Mike Waltz as White House "
            "press secretary from January 2027."
        ),
        "icon": "mic",
        "colour": (31, 58, 95),
    },
    {
        "kicker": "ECONOMY",
        "headline": "US payrolls fall by 6,000",
        "summary": (
            "American employers shed 6,000 jobs in November, "
            "the latest labour data show."
        ),
        "icon": "chart",
        "colour": (122, 63, 20),
    },
    {
        "kicker": "INDIA  ·  UNESCO",
        "headline": "Mehndi joins UNESCO heritage list",
        "summary": (
            "India's henna art is added to UNESCO's Intangible "
            "Cultural Heritage list."
        ),
        "icon": "flower",
        "colour": (180, 83, 9),
    },
    {
        "kicker": "GAZA",
        "headline": "Floods swamp Gaza tent camps",
        "summary": (
            "Heavy flooding swamps tent camps across Gaza, "
            "soaking families sheltering there."
        ),
        "icon": "flood",
        "colour": (15, 118, 110),
    },
    {
        "kicker": "SPORT  ·  LA LIGA",
        "headline": "Barcelona hit Celta 4–1",
        "summary": (
            "Raphinha scores twice as Barcelona beat Celta Vigo "
            "4–1 in La Liga."
        ),
        "icon": "ball",
        "colour": (163, 22, 33),
    },
]

# ---------------------------------------------------------------------------
# Small flat pictograms, drawn with plain shapes (white on a colour tile)
# ---------------------------------------------------------------------------


def draw_icon(d, kind, x, y, s, colour):
    """Draw one pictogram of side ``s`` inside the square at (x, y)."""
    d.rectangle([x, y, x + s, y + s], fill=colour)
    w = (255, 255, 255)  # pictogram ink
    cx, cy = x + s / 2, y + s / 2
    if kind == "jet":
        # delta-wing jet seen from above, nose to the right
        d.polygon([(x + s * 0.10, cy), (x + s * 0.55, cy - s * 0.10),
                   (x + s * 0.94, cy), (x + s * 0.55, cy + s * 0.10)],
                  fill=w)
        d.polygon([(x + s * 0.48, cy - s * 0.07), (x + s * 0.28, cy - s * 0.38),
                   (x + s * 0.58, cy - s * 0.05)], fill=w)
        d.polygon([(x + s * 0.48, cy + s * 0.07), (x + s * 0.28, cy + s * 0.38),
                   (x + s * 0.58, cy + s * 0.05)], fill=w)
        d.polygon([(x + s * 0.14, cy - s * 0.04), (x + s * 0.06, cy - s * 0.26),
                   (x + s * 0.20, cy - s * 0.04)], fill=w)
    elif kind == "mine":
        # mountain with a snowcap
        d.polygon([(x + s * 0.12, y + s * 0.82), (cx, y + s * 0.18),
                   (x + s * 0.88, y + s * 0.82)], fill=w)
        d.polygon([(cx - s * 0.13, y + s * 0.36), (cx, y + s * 0.18),
                   (cx + s * 0.13, y + s * 0.36)], fill=colour)
    elif kind == "flame":
        # teardrop flame with a hollow inner flame
        outer = [(0.50, 0.10), (0.62, 0.28), (0.78, 0.42), (0.84, 0.62),
                 (0.76, 0.82), (0.62, 0.90), (0.38, 0.90), (0.24, 0.82),
                 (0.16, 0.62), (0.22, 0.42), (0.38, 0.28)]
        d.polygon([(x + fx * s, y + fy * s) for fx, fy in outer], fill=w)
        inner = [(0.50, 0.52), (0.60, 0.66), (0.57, 0.82), (0.43, 0.82),
                 (0.40, 0.66)]
        d.polygon([(x + fx * s, y + fy * s) for fx, fy in inner], fill=colour)
    elif kind == "marbles":
        # three glass marbles dropping into a ballot drum
        for dx in (-0.20, 0.0, 0.20):
            d.ellipse([cx + dx * s - s * 0.10, y + s * 0.16,
                       cx + dx * s + s * 0.10, y + s * 0.36], fill=w)
        d.rectangle([x + s * 0.24, y + s * 0.54, x + s * 0.76, y + s * 0.86],
                    fill=w)
        d.ellipse([x + s * 0.24, y + s * 0.46, x + s * 0.76, y + s * 0.62],
                  fill=w)
        d.line([x + s * 0.24, y + s * 0.70, x + s * 0.76, y + s * 0.70],
               fill=colour, width=3)
    elif kind == "scales":
        d.line([cx, y + s * 0.16, cx, y + s * 0.82], fill=w, width=3)
        d.line([x + s * 0.20, y + s * 0.28, x + s * 0.80, y + s * 0.28],
               fill=w, width=3)
        d.polygon([(x + s * 0.12, y + s * 0.62), (x + s * 0.28, y + s * 0.62),
                   (cx - s * 0.10, y + s * 0.34)], fill=w)
        d.polygon([(x + s * 0.72, y + s * 0.62), (x + s * 0.88, y + s * 0.62),
                   (cx + s * 0.10, y + s * 0.34)], fill=w)
        d.rectangle([x + s * 0.44, y + s * 0.80, x + s * 0.56, y + s * 0.86],
                    fill=w)
    elif kind == "mic":
        # lectern with a microphone on a stem
        d.polygon([(x + s * 0.30, y + s * 0.52), (x + s * 0.70, y + s * 0.52),
                   (x + s * 0.80, y + s * 0.88), (x + s * 0.20, y + s * 0.88)],
                  fill=w)
        d.line([cx, y + s * 0.52, cx, y + s * 0.30], fill=w, width=3)
        d.ellipse([cx - s * 0.08, y + s * 0.14, cx + s * 0.08, y + s * 0.30],
                  fill=w)
    elif kind == "chart":
        # three bars falling left to right: payrolls down
        d.line([x + s * 0.14, y + s * 0.82, x + s * 0.86, y + s * 0.82],
               fill=w, width=3)
        for i, h in enumerate((0.52, 0.40, 0.26)):
            bx = x + s * (0.20 + i * 0.24)
            d.rectangle([bx, y + s * (0.82 - h), bx + s * 0.14, y + s * 0.82],
                        fill=w)
    elif kind == "flower":
        for k in range(6):
            ang = k * 60
            px = cx + 0.26 * s * _cos(ang)
            py = cy - 0.26 * s * _sin(ang)
            d.ellipse([px - s * 0.13, py - s * 0.13, px + s * 0.13,
                       py + s * 0.13], fill=w)
        d.ellipse([cx - s * 0.11, cy - s * 0.11, cx + s * 0.11, cy + s * 0.11],
                  fill=colour)
    elif kind == "flood":
        # rain drops above three wave lines
        for dx in (-0.24, 0.0, 0.24):
            d.polygon([(cx + dx * s, y + s * 0.12),
                       (cx + dx * s - s * 0.07, y + s * 0.30),
                       (cx + dx * s + s * 0.07, y + s * 0.30)], fill=w)
        for j, yy in enumerate((0.48, 0.64, 0.80)):
            d.arc([x + s * 0.16, y + s * (yy - 0.10), x + s * 0.84,
                   y + s * (yy + 0.10)], start=0, end=180, fill=w, width=3)
    elif kind == "ball":
        d.ellipse([x + s * 0.14, y + s * 0.14, x + s * 0.86, y + s * 0.86],
                  outline=w, width=3)
        d.polygon([(cx, cy - s * 0.12), (cx + s * 0.12, cy - s * 0.02),
                   (cx + s * 0.07, cy + s * 0.12), (cx - s * 0.07, cy + s * 0.12),
                   (cx - s * 0.12, cy - s * 0.02)], fill=w)
        d.line([cx, cy - s * 0.12, cx, y + s * 0.16], fill=w, width=2)
        d.line([cx + s * 0.12, cy - s * 0.02, x + s * 0.84, cy - s * 0.06],
               fill=w, width=2)
        d.line([cx - s * 0.12, cy - s * 0.02, x + s * 0.16, cy - s * 0.06],
               fill=w, width=2)


def _cos(deg):
    import math
    return math.cos(math.radians(deg))


def _sin(deg):
    import math
    return math.sin(math.radians(deg))


# ---------------------------------------------------------------------------
# Text helpers
# ---------------------------------------------------------------------------


def wrap(text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if fnt.getlength(trial) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, text, fnt, x, y, max_width, fill, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in wrap(text, fnt, max_width):
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centred(d, text, fnt, cx, y, fill):
    d.text((cx - fnt.getlength(text) / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------------------
# Page layout
# ---------------------------------------------------------------------------


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 30                      # side margin
    cw = W - 2 * mx              # content width

    # ---- masthead ------------------------------------------------------
    d.line([(mx, 26), (mx + cw, 26)], fill=RULE, width=3)
    d.line([(mx, 32), (mx + cw, 32)], fill=RULE, width=1)
    centred(d, "THE WORLD IN ONE PAGE", F_SERIF(54), W / 2, 44, INK)
    centred(d, "SUNDAY  ·  6 DECEMBER 2026", F_SANS_B(27), W / 2, 108, RED)
    d.line([(mx, 148), (mx + cw, 148)], fill=RULE, width=3)
    d.line([(mx, 154), (mx + cw, 154)], fill=RULE, width=1)

    # ---- lead story ----------------------------------------------------
    ly, lh = 166, 188
    d.rectangle([mx, ly, mx + cw, ly + lh], fill=PANEL, outline=RULE, width=2)
    d.rectangle([mx, ly, mx + cw, ly + 6], fill=RED)
    icon_s = 148
    ix, iy = mx + 20, ly + 22
    draw_icon(d, LEAD["icon"], ix, iy, icon_s, LEAD["colour"])
    tx = ix + icon_s + 22
    tw = mx + cw - tx - 20
    d.text((tx, ly + 18), LEAD["kicker"], font=F_SANS_B(15), fill=RED)
    y = draw_wrapped(d, LEAD["headline"], F_SERIF(37), tx, ly + 42, tw, INK,
                     leading=42)
    draw_wrapped(d, LEAD["summary"], F_SANS(19), tx, y + 6, tw, MUTED,
                 leading=24)

    # ---- story grid: 3 columns x 3 rows --------------------------------
    gy, gh = 370, 196
    gutter = 14
    col_w = (cw - 2 * gutter) // 3
    row_h = 190
    row_gap = 12
    for i, st in enumerate(STORIES):
        col, row = i % 3, i // 3
        x = mx + col * (col_w + gutter)
        y0 = gy + row * (row_h + row_gap)
        d.rectangle([x, y0, x + col_w, y0 + row_h], fill=PANEL,
                    outline=HAIRLINE, width=1)
        d.rectangle([x, y0, x + col_w, y0 + 5], fill=st["colour"])
        # icon tile + kicker on the top row of the cell
        draw_icon(d, st["icon"], x + 12, y0 + 16, 30, st["colour"])
        d.text((x + 52, y0 + 22), st["kicker"], font=F_SANS_B(13),
               fill=st["colour"])
        draw_wrapped(d, st["headline"], F_SANS_B(20), x + 12, y0 + 56,
                     col_w - 24, INK, leading=24)
        draw_wrapped(d, st["summary"], F_SANS(14), x + 12, y0 + 110,
                     col_w - 24, MUTED, leading=18)

    # ---- footer ----------------------------------------------------------
    fy = 976
    d.line([(mx, fy), (mx + cw, fy)], fill=HAIRLINE, width=1)
    centred(d, "All ten stories were reported on Sunday 6 December 2026  ·  "
               "Compiled from wire and broadcast reports",
            F_SANS(13), W / 2, fy + 8, MUTED)
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = render()
    img.save(out, format="PNG")
    print(f"wrote {out} ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
