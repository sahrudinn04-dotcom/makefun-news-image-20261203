#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page.

Reads stories.json next to this file and writes entry.png (JPEG bytes,
1024x1024) next to it. Every word on the page comes from stories.json, so
the layout code never needs to change when the stories do. Run twice and
the output bytes are identical: no timestamps, no randomness, fixed fonts,
fixed JPEG quality.

    python3 render.py
"""

import json
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SIZE = 1024
PAPER = (248, 244, 236)
INK = (26, 26, 26)
NAVY = (22, 35, 63)
RED = (176, 42, 42)
GOLD = (201, 154, 46)
GREY = (90, 90, 90)
RULE = (216, 210, 196)
SKY = (214, 228, 240)
BUILDING = (44, 62, 96)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_BOLD = font("DejaVuSerif-Bold.ttf", 62)
SERIF_HEAD = font("DejaVuSerif-Bold.ttf", 38)
SERIF_GRID = font("DejaVuSerif-Bold.ttf", 25)
SANS = font("DejaVuSans.ttf", 19)
SANS_SMALL = font("DejaVuSans.ttf", 15)
SANS_KICKER = font("DejaVuSans-Bold.ttf", 16)
SANS_DATE = font("DejaVuSans.ttf", 20)
SANS_FOOT = font("DejaVuSans.ttf", 13)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        line = words[0]
        for word in words[1:]:
            trial = line + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                line = trial
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def tracked(draw, cx, y, text, fnt, fill, tracking=6):
    """Draw text centred on cx with extra space between letters."""
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking


def skyline(draw, box):
    """A flat, abstract city skyline inside box — decoration, not a photo."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=SKY)
    draw.rectangle([x0, y1 - 26, x1, y1], fill=(120, 140, 165))
    heights = [58, 96, 74, 118, 84, 104, 66, 90]
    bw = (x1 - x0) // len(heights)
    for i, h in enumerate(heights):
        bx0 = x0 + i * bw + 3
        bx1 = x0 + (i + 1) * bw - 3
        draw.rectangle([bx0, y1 - 26 - h, bx1, y1 - 26], fill=BUILDING)
        if i % 2 == 0:
            draw.rectangle([bx0 + 6, y1 - 26 - h - 12, bx1 - 6, y1 - 26 - h], fill=BUILDING)
    draw.ellipse([x1 - 74, y0 + 16, x1 - 34, y0 + 56], fill=(244, 196, 90))


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text.upper(), font=SANS_KICKER, fill=color)
    return y + 24


def source_line(draw, x, y, source):
    draw.text((x, y), "Source: " + source, font=SANS_SMALL, fill=GREY)
    return y + 20


def main():
    with open(os.path.join(HERE, "stories.json"), encoding="utf-8") as fh:
        stories = json.load(fh)

    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    draw = ImageDraw.Draw(img)

    # Outer frame.
    draw.rectangle([14, 14, SIZE - 15, SIZE - 15], outline=INK, width=3)
    draw.rectangle([20, 20, SIZE - 21, SIZE - 21], outline=RULE, width=1)

    # Masthead band.
    draw.rectangle([21, 21, SIZE - 21, 148], fill=NAVY)
    draw.text((SIZE // 2, 34), stories["masthead"], font=SERIF_BOLD,
              fill=(255, 255, 255), anchor="ma")
    draw.line([(SIZE // 2 - 180, 112), (SIZE // 2 + 180, 112)], fill=GOLD, width=2)
    tracked(draw, SIZE // 2, 120, stories["dateline"], SANS_DATE, GOLD)
    draw.rectangle([21, 148, SIZE - 21, 154], fill=RED)

    # Lead story: text left, skyline right.
    lead = stories["lead"]
    lx, ly = 44, 178
    ly = kicker(draw, lx, ly, "Lead — " + lead["kicker"])
    text_w = 560
    for line in wrap(draw, lead["headline"], SERIF_HEAD, text_w):
        draw.text((lx, ly), line, font=SERIF_HEAD, fill=INK)
        ly += 46
    ly += 8
    for line in wrap(draw, lead["summary"], SANS, text_w):
        draw.text((lx, ly), line, font=SANS, fill=INK)
        ly += 26
    ly += 6
    source_line(draw, lx, ly, lead["source"])
    skyline(draw, [636, 178, 980, 372])
    draw.text((636, 380), "The world today — 3 December 2026",
              font=SANS_SMALL, fill=GREY)

    # Divider between lead and grid.
    draw.line([(44, 428), (980, 428)], fill=INK, width=2)
    draw.line([(44, 432), (980, 432)], fill=RULE, width=1)

    # Four grid stories, two by two.
    grid = stories["grid"]
    cell_w, cell_h = 448, 240
    origins = [(44, 452), (532, 452), (44, 712), (532, 712)]
    for idx, (story, (ox, oy)) in enumerate(zip(grid, origins), start=2):
        # Number badge.
        draw.ellipse([ox, oy, ox + 30, oy + 30], fill=NAVY)
        num = str(idx)
        tw = draw.textlength(num, font=SANS_KICKER)
        draw.text((ox + 15 - tw / 2, oy + 6), num, font=SANS_KICKER,
                  fill=(255, 255, 255))
        y = kicker(draw, ox + 42, oy + 4, story["kicker"])
        for line in wrap(draw, story["headline"], SERIF_GRID, cell_w):
            draw.text((ox, y), line, font=SERIF_GRID, fill=INK)
            y += 31
        y += 4
        for line in wrap(draw, story["summary"], SANS_SMALL, cell_w):
            draw.text((ox, y), line, font=SANS_SMALL, fill=INK)
            y += 20
        source_line(draw, ox, y + 2, story["source"])
        if idx == 2:
            draw.line([(512, 452), (512, 952)], fill=RULE, width=1)
        if idx in (2, 3):
            draw.line([(44, 692), (980, 692)], fill=RULE, width=1)

    # Footer.
    draw.line([(44, 968), (980, 968)], fill=INK, width=1)
    foot = stories["footer"]
    fw = draw.textlength(foot, font=SANS_FOOT)
    draw.text(((SIZE - fw) / 2, 978), foot, font=SANS_FOOT, fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, format="JPEG", quality=88, optimize=False)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
