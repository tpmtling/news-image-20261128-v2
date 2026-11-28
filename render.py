#!/usr/bin/env python3
"""Render THE WORLD TODAY, issue No. 333: the world news of Saturday 28 November 2026.

Draws a one-page newspaper front page with Pillow primitives only. Run:
    python3 render.py            # writes entry.png next to this file
Deterministic: fixed coordinates, fixed fonts, no randomness, no timestamps.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (246, 241, 230)
INK = (26, 26, 26)
NAVY = (20, 36, 62)
RED = (179, 38, 30)
GREY = (90, 96, 104)
LIGHT_LINE = (198, 190, 172)
CARD = (255, 255, 255)
YELLOW = (242, 201, 76)
ORANGE = (242, 160, 60)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError:
        return ImageFont.load_default()


def serif_b(s):
    return font("DejaVuSerif-Bold.ttf", s)


def serif(s):
    return font("DejaVuSerif.ttf", s)


def sans_b(s):
    return font("DejaVuSans-Bold.ttf", s)


def sans(s):
    return font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Word-wrap text to fit max_w pixels; returns a list of lines."""
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None, align="left", width=None):
    """Draw lines starting at (x, y); returns y after the last line."""
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in lines:
        lx = x
        if align == "center" and width is not None:
            lx = x + (width - draw.textlength(line, font=fnt)) // 2
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hline(draw, x0, x1, y, fill=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def kunar_scene(draw, x, y, w, h):
    """Mountain valley at dusk: school building, smoke column, blast flash."""
    draw.rectangle([x, y, x + w, y + h], fill=(52, 58, 74))
    for i, c in enumerate([(58, 64, 80), (52, 58, 74), (46, 52, 68)]):
        draw.rectangle([x, y + i * h // 3, x + w, y + (i + 1) * h // 3], fill=c)
    # mountains
    draw.polygon([(x, y + h), (x + 200, y + 34), (x + 420, y + h)], fill=(38, 44, 58))
    draw.polygon([(x + 300, y + h), (x + 560, y + 18), (x + 830, y + h)], fill=(32, 38, 52))
    draw.polygon([(x + 660, y + h), (x + 830, y + 52), (x + w, y + h)], fill=(38, 44, 58))
    # snow caps
    draw.polygon([(x + 176, y + 58), (x + 200, y + 34), (x + 224, y + 58),
                  (x + 210, y + 52), (x + 200, y + 62), (x + 190, y + 52)],
                 fill=(226, 230, 236))
    draw.polygon([(x + 536, y + 42), (x + 560, y + 18), (x + 584, y + 42),
                  (x + 570, y + 36), (x + 560, y + 46), (x + 550, y + 36)],
                 fill=(226, 230, 236))
    # ground
    draw.rectangle([x, y + h - 46, x + w, y + h], fill=(24, 28, 38))
    # school building, left
    bx, by = x + 24, y + h - 118
    draw.rectangle([bx, by, bx + 210, y + h - 46], fill=(196, 178, 148))
    draw.rectangle([bx, by, bx + 210, by + 10], fill=(120, 40, 34))
    for wx in range(bx + 16, bx + 200, 34):
        draw.rectangle([wx, by + 24, wx + 20, by + 48], fill=YELLOW)
    # flag pole
    draw.line([(bx + 196, by - 34), (bx + 196, by)], fill=INK, width=3)
    draw.polygon([(bx + 196, by - 34), (bx + 224, by - 26), (bx + 196, by - 18)],
                 fill=RED)
    # depot shed, right of school
    sx = x + 300
    draw.rectangle([sx, y + h - 96, sx + 120, y + h - 46], fill=(120, 118, 110))
    draw.polygon([(sx - 8, y + h - 96), (sx + 60, y + h - 118), (sx + 128, y + h - 96)],
                 fill=(80, 78, 72))
    # explosion flash above the shed
    cx, cy = sx + 60, y + h - 110
    star = []
    for i in range(12):
        ang = math.radians(i * 30)
        r = 30 if i % 2 == 0 else 14
        star.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(star, fill=ORANGE)
    draw.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=YELLOW)
    # smoke column (kept inside the scene: top edge stays below y + 2)
    for ex, ey, er in [(cx - 24, cy - 26, 13), (cx + 4, cy - 38, 15),
                       (cx + 28, cy - 24, 12), (cx - 6, cy - 46, 13)]:
        draw.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(110, 112, 118))
    draw.ellipse([cx - 16, cy - 26, cx + 16, cy - 6], fill=(96, 98, 104))


def drone_scene(draw, x, y, w, h):
    """Night sky over a city: drones, searchlights, tracer fire."""
    draw.rectangle([x, y, x + w, y + h], fill=(16, 22, 38))
    for sx, sy in [(x + 30, y + 16), (x + 120, y + 40), (x + 210, y + 14),
                   (x + 260, y + 48), (x + 60, y + 56)]:
        draw.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # searchlight beams
    draw.polygon([(x + 40, y + h), (x + 180, y + 8), (x + 210, y + 8), (x + 90, y + h)],
                 fill=(60, 70, 92))
    draw.polygon([(x + w - 40, y + h), (x + w - 190, y + 8), (x + w - 160, y + 8),
                  (x + w - 90, y + h)], fill=(52, 62, 84))
    # tracer lines
    for tx, ty, tl in [(x + 30, y + 30, 46), (x + 150, y + 52, 60), (x + 240, y + 24, 40)]:
        draw.line([(tx, ty), (tx + tl, ty + 22)], fill=ORANGE, width=3)
        draw.ellipse([tx + tl - 3, ty + 19, tx + tl + 3, ty + 25], fill=YELLOW)
    # drone silhouettes (small quadcopters)
    for dx, dy in [(x + 70, y + 34), (x + 190, y + 58), (x + 250, y + 40)]:
        draw.rectangle([dx - 12, dy - 3, dx + 12, dy + 3], fill=(10, 10, 12))
        draw.line([(dx - 18, dy - 8), (dx + 18, dy - 8)], fill=(120, 120, 120), width=2)
        draw.line([(dx - 18, dy + 8), (dx + 18, dy + 8)], fill=(120, 120, 120), width=2)
        draw.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=RED)
    # rooftops
    base = y + h
    for bx, bw, bh in [(x + 8, 70, 34), (x + 88, 56, 48), (x + 154, 84, 28),
                       (x + 248, 60, 40)]:
        draw.rectangle([bx, base - bh, bx + bw, base], fill=(8, 10, 18))
        for wy in range(base - bh + 8, base - 6, 12):
            for wx in range(bx + 8, bx + bw - 6, 14):
                if (wx + wy) % 28 == 0:
                    draw.rectangle([wx, wy, wx + 4, wy + 5], fill=YELLOW)


def ballot_scene(draw, x, y, w, h):
    """A ballot box with a paper slip going in, on a pale background."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 236, 240))
    draw.ellipse([x + 20, y + 10, x + 110, y + 44], fill=(255, 255, 255))
    draw.ellipse([x + 180, y + 4, x + 280, y + 36], fill=(255, 255, 255))
    # table
    draw.rectangle([x, y + h - 22, x + w, y + h], fill=(176, 160, 132))
    # ballot box
    bx, by = x + w // 2 - 56, y + h - 64
    draw.rectangle([bx, by, bx + 112, y + h - 22], fill=NAVY)
    draw.rectangle([bx - 8, by - 10, bx + 120, by], fill=(20, 36, 62))
    draw.rectangle([bx + 38, by - 10, bx + 74, by - 3], fill=(8, 12, 22))
    draw.ellipse([bx + 44, by + 10, bx + 68, by + 34], fill=(255, 255, 255))
    draw.text((bx + 47, by + 10), "✓", font=sans_b(22), fill=RED)
    # paper slip above the slot
    draw.polygon([(bx + 42, by - 26), (bx + 74, by - 26), (bx + 70, by - 8),
                  (bx + 46, by - 8)], fill=(255, 255, 255))
    draw.line([(bx + 46, by - 20), (bx + 70, by - 20)], fill=GREY, width=2)
    draw.line([(bx + 47, by - 14), (bx + 69, by - 14)], fill=GREY, width=2)
    # small flags at the sides
    for fx in (x + 14, x + w - 34):
        draw.line([(fx + 10, y + 22), (fx + 10, y + 66)], fill=INK, width=2)
        draw.polygon([(fx + 10, y + 22), (fx + 30, y + 28), (fx + 10, y + 34)], fill=RED)


def parliament_scene(draw, x, y, w, h):
    """A state parliament house: dome, columns, lawn."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 226, 232))
    draw.ellipse([x + 30, y + 8, x + 120, y + 34], fill=(255, 255, 255))
    draw.ellipse([x + 190, y + 4, x + 280, y + 28], fill=(255, 255, 255))
    # lawn
    draw.rectangle([x, y + h - 18, x + w, y + h], fill=(96, 140, 92))
    # main block
    draw.rectangle([x + 30, y + 44, x + w - 30, y + h - 18], fill=(238, 232, 218))
    # dome
    cx = x + w // 2
    draw.pieslice([cx - 34, y + 6, cx + 34, y + 52], 180, 360, fill=(38, 58, 90))
    draw.rectangle([cx - 34, y + 28, cx + 34, y + 38], fill=(38, 58, 90))
    draw.line([(cx, y + 2), (cx, y + 8)], fill=INK, width=2)
    draw.ellipse([cx - 3, y - 2, cx + 3, y + 4], fill=YELLOW)
    # pediment
    draw.polygon([(x + 44, y + 62), (cx, y + 40), (x + w - 44, y + 62)], fill=(38, 58, 90))
    # columns
    for col in range(5):
        ccx = x + 52 + col * 48
        draw.rectangle([ccx, y + 66, ccx + 12, y + h - 26], fill=(255, 255, 255))
        draw.rectangle([ccx - 3, y + 62, ccx + 15, y + 67], fill=(255, 255, 255))
    # door
    draw.rectangle([cx - 14, y + h - 52, cx + 14, y + h - 18], fill=(58, 68, 82))


def missile_scene(draw, x, y, w, h):
    """Two missile trails crossing in a night sky, intercept burst."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 30, 48))
    for sx, sy in [(x + 12, y + 10), (x + 60, y + 26), (x + 92, y + 8)]:
        draw.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # rising missile trail
    draw.line([(x + 14, y + h - 6), (x + 52, y + 34)], fill=ORANGE, width=3)
    draw.polygon([(x + 48, y + 22), (x + 58, y + 40), (x + 52, y + 42),
                  (x + 44, y + 30)], fill=(226, 226, 226))
    # interceptor trail
    draw.line([(x + w - 12, y + h - 6), (x + w - 48, y + 30)], fill=(120, 165, 190), width=3)
    draw.polygon([(x + w - 56, y + 20), (x + w - 44, y + 38), (x + w - 50, y + 40),
                  (x + w - 60, y + 28)], fill=(226, 226, 226))
    # intercept burst
    cx, cy = x + w // 2, y + 30
    burst = []
    for i in range(10):
        ang = math.radians(i * 36)
        r = 22 if i % 2 == 0 else 10
        burst.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(burst, fill=YELLOW)
    draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 255, 255))
    # skyline
    base = y + h
    for bx, bw, bh in [(x + 6, 30, 22), (x + 40, 24, 32), (x + 68, 28, 18)]:
        draw.rectangle([bx, base - bh, bx + bw, base], fill=(10, 12, 20))
        draw.rectangle([bx + 8, base - bh + 5, bx + 12, base - bh + 9], fill=YELLOW)


def ship_scene(draw, x, y, w, h):
    """A tanker stopped on a grey-blue sea, seen from the side."""
    draw.rectangle([x, y, x + w, y + h], fill=(178, 205, 219))
    draw.ellipse([x + 12, y + 8, x + 70, y + 28], fill=(240, 244, 246))
    draw.ellipse([x + 60, y + 20, x + 104, y + 38], fill=(240, 244, 246))
    draw.rectangle([x, y + h // 2, x + w, y + h], fill=(46, 94, 122))
    draw.rectangle([x, y + h // 2, x + w, y + h // 2 + 5], fill=(120, 165, 190))
    # hull
    draw.polygon([(x + 8, y + 58), (x + w - 8, y + 58), (x + w - 26, y + 84),
                  (x + 26, y + 84)], fill=(52, 52, 58))
    draw.rectangle([x + 12, y + 40, x + w - 12, y + 58], fill=(140, 40, 34))
    for cx in range(x + 20, x + w - 30, 22):
        draw.rectangle([cx, y + 44, cx + 14, y + 54], fill=(226, 226, 226))
    # bridge tower
    draw.rectangle([x + w - 34, y + 22, x + w - 14, y + 40], fill=(255, 255, 255))
    draw.rectangle([x + w - 34, y + 28, x + w - 14, y + 32], fill=(58, 68, 82))
    # wake
    draw.line([(x + 8, y + 88), (x + 34, y + 88)], fill=(200, 220, 230), width=2)


def clinic_scene(draw, x, y, w, h):
    """A small clinic building with a red-cross sign, smoke behind it."""
    draw.rectangle([x, y, x + w, y + h], fill=(228, 226, 220))
    for ex, ey, er in [(x + 70, y + 16, 16), (x + 84, y + 30, 12), (x + 56, y + 30, 10)]:
        draw.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(150, 148, 142))
    # building
    draw.rectangle([x + 14, y + 34, x + w - 14, y + h - 8], fill=(255, 255, 255))
    draw.rectangle([x + 14, y + 34, x + w - 14, y + 42], fill=NAVY)
    # red cross sign
    cx = x + w // 2
    draw.rectangle([cx - 12, y + 48, cx + 12, y + 66], fill=RED)
    draw.rectangle([cx - 4, y + 44, cx + 4, y + 70], fill=RED)
    draw.rectangle([cx - 4, y + 44, cx + 4, y + 70], fill=RED)
    # windows and door
    draw.rectangle([x + 22, y + 72, x + 40, y + h - 8], fill=(178, 205, 219))
    draw.rectangle([x + w - 40, y + 72, x + w - 22, y + h - 8], fill=(178, 205, 219))
    draw.rectangle([cx - 10, y + 72, cx + 10, y + h - 8], fill=(58, 68, 82))


def card(draw, x, y, w, h, kicker, headline, body, art, art_h=100):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=LIGHT_LINE, width=2)
    art(draw, x + 8, y + 8, w - 16, art_h)
    ty = y + 8 + art_h + 8
    ty = text_block(draw, x + 12, ty, [kicker], sans_b(17), fill=RED)
    ty += 2
    ty = text_block(draw, x + 12, ty, wrap(draw, headline, serif_b(24), w - 24),
                    serif_b(24), leading=27)
    ty += 4
    text_block(draw, x + 12, ty, wrap(draw, body, sans(18), w - 24), sans(18), leading=22)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 154], fill=RED)
    text_block(d, 0, 18, ["THE WORLD TODAY"], serif_b(84), fill=(255, 255, 255),
               align="center", width=W)
    d.text((28, 108), "No. 333", font=sans(22), fill=(200, 210, 225))
    d.text((W - 28 - d.textlength("ONE PAGE  •  ONE DAY", font=sans(22)), 108),
           "ONE PAGE  •  ONE DAY", font=sans(22), fill=(200, 210, 225))
    d.text((W // 2 - d.textlength("SATURDAY 28 NOVEMBER 2026", font=sans_b(24)) // 2, 108),
           "SATURDAY 28 NOVEMBER 2026", font=sans_b(24), fill=YELLOW)

    # ---- lead art + headline ----
    kunar_scene(d, 28, 170, W - 56, 178)
    y = 356
    y = text_block(d, 28, y,
                   wrap(d, "BLAST BESIDE AFGHAN SCHOOL KILLS SEVEN PUPILS",
                        serif_b(40), W - 56), serif_b(40), leading=48)
    y += 6
    y = text_block(d, 28, y,
                   wrap(d, "A mining explosives depot blew up beside a middle school in "
                           "Kunar, injuring nearly 100 — officials blame negligence at the store.",
                        sans(24), W - 56), sans(24), leading=30)
    hline(d, 28, W - 28, 528, fill=INK, width=3)

    # ---- middle row: three stories ----
    my = 544
    cw = (W - 56 - 32) // 3
    chh = 272
    card(d, 28, my, cw, chh, "UKRAINE",
         "Russia claims record 1,246 drones downed",
         "Kyiv offers a Black Sea ceasefire.",
         drone_scene)
    card(d, 28 + cw + 16, my, cw, chh, "TAIWAN",
         "Taiwan votes as China sends warplanes",
         "Local polls and a nuclear vote.",
         ballot_scene)
    card(d, 28 + 2 * (cw + 16), my, cw, chh, "AUSTRALIA",
         "Liberals end 12 years of Labor in Victoria",
         "Jess Wilson to be first elected woman premier.",
         parliament_scene)

    # ---- bottom row: three stories (kicker + headline only) ----
    by = 824
    bh = 112
    bw = (W - 56 - 32) // 3
    bottom = [
        ("SAUDI ARABIA", "Riyadh intercepts Houthi missile", missile_scene),
        ("GULF OF OMAN", "US stops ship 'breaching Iran blockade'", ship_scene),
        ("GAZA", "Israel strike killed two MSF staff", clinic_scene),
    ]
    for i, (kick, head, art) in enumerate(bottom):
        x = 28 + i * (bw + 16)
        d.rectangle([x, by, x + bw, by + bh], fill=CARD, outline=LIGHT_LINE, width=2)
        art(d, x + 8, by + 8, 104, 96)
        tx = x + 122
        ty = by + 10
        ty = text_block(d, tx, ty, [kick], sans_b(15), fill=RED)
        text_block(d, tx, ty + 2, wrap(d, head, serif_b(18), bw - 134), serif_b(18), leading=22)

    # ---- footer strip ----
    fy = 948
    hline(d, 28, W - 28, fy, fill=INK, width=2)
    y = fy + 8
    y = text_block(d, 28, y,
                   wrap(d, "ALSO TODAY:  Germany passes a record €556bn budget  •  "
                           "Kenya cult leader guilty over 123 deaths  •  "
                           "Peru helicopter crash kills eight  •  "
                           "Hackers breach US Air Force cloud platform",
                        sans_b(18), W - 56), sans_b(18), leading=23)
    text_block(d, 28, y + 2,
               ["THE WORLD TODAY  •  SATURDAY 28 NOVEMBER 2026  •  THE WORLD IN ONE PAGE"],
               sans(15), fill=GREY, align="center", width=W - 56)

    img.save(OUT, "PNG")
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
