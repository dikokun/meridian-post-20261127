"""Flat-vector scene plates + miniature flags, drawn with Pillow.

Every scene fills its box (x, y, w, h) on the given ImageDraw. Shapes are
bold and few: the plates must survive being read at 300 px across.
No text inside scenes except the big datum plates passed in `tag`.
"""
import math

from PIL import Image, ImageDraw

# ---------------------------------------------------------------- scenes


def _sky(d, x, y, w, h, top, bot):
    steps = 24
    for i in range(steps):
        t = i / steps
        col = tuple(int(top[c] + (bot[c] - top[c]) * t) for c in range(3))
        d.rectangle([x, y + h * i // steps, x + w, y + h * (i + 1) // steps + 1],
                    fill=col)


def scene_seats(d, x, y, w, h, P, tag=None):
    """Parliament seat arc: 65 coalition vs 58 others + 7 kingmakers."""
    _sky(d, x, y, w, h, (24, 42, 74), (58, 84, 128))
    cx, cy = x + w // 2, y + int(h * 1.06)
    groups = [("coal", (150, 185, 235), 65), ("opp", (225, 80, 90), 58),
              ("king", P["gold"], 7)]
    total = 130
    start = 180.0
    # draw as concentric seat rows
    flat = []
    for name, col, n in groups:
        flat += [(name, col)] * n
    rows = 6
    per = math.ceil(total / rows)
    idx = 0
    for r in range(rows):
        rad = h * 0.84 - r * (h * 0.125)
        cnt = min(per, total - idx)
        for i in range(cnt):
            a = math.radians(start - (180.0 * (i + 0.5) / per))
            sx = cx + rad * math.cos(a)
            sy = cy - rad * math.sin(a)
            d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5],
                      fill=flat[idx][1])
            idx += 1
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(16, 28, 52))
    d.text((x + 8, y + h - 23), "65 OF 130 — 66 TO GOVERN",
           fill=(255, 255, 255), font=P["f_tag"])


def scene_ship(d, x, y, w, h, P, tag=None):
    """Bulk carrier at dusk, stern smoking, drone overhead."""
    _sky(d, x, y, w, h, (240, 166, 90), (196, 84, 60))
    sea = y + int(h * 0.68)
    d.rectangle([x, sea, x + w, y + h], fill=(30, 62, 96))
    for i in range(5):
        yy = sea + 6 + i * (h - (sea - y)) // 5
        d.line([x + (i * 37) % 60, yy, x + (i * 37) % 60 + w // 4, yy],
               fill=(70, 110, 150), width=2)
    hx, hy = x + int(w * 0.16), sea - int(h * 0.30)
    hw, hh = int(w * 0.62), int(h * 0.30)
    d.polygon([(hx, hy + hh), (hx + hw, hy + hh), (hx + hw - 14, hy + 6),
               (hx + 10, hy + 6)], fill=(38, 44, 54))
    d.rectangle([hx + 8, hy - 12, hx + 52, hy + 6], fill=(210, 210, 205))
    d.rectangle([hx + hw - 60, hy - 20, hx + hw - 30, hy + 6],
                fill=(150, 60, 46))
    # smoke from the stern (right end)
    for i, r in enumerate((7, 11, 16, 22)):
        d.ellipse([hx + hw - 26 + i * 13, hy - 26 - i * 13,
                   hx + hw - 26 + i * 13 + r, hy - 26 - i * 13 + r],
                  fill=(70, 66, 66))
    # drone silhouette top-left
    dx, dy = x + int(w * 0.13), y + int(h * 0.14)
    d.polygon([(dx, dy), (dx + 52, dy + 12), (dx, dy + 24), (dx + 12, dy + 12)],
              fill=(24, 24, 28))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(16, 28, 52))
    d.text((x + 8, y + h - 23), "PROPULSION DISABLED — CREW UNHARMED",
           fill=(255, 255, 255), font=P["f_tag"])


def scene_chart(d, x, y, w, h, P, tag=None):
    """Candlestick surge on a dark exchange floor."""
    d.rectangle([x, y, x + w, y + h], fill=(14, 26, 44))
    for gy in range(1, 5):
        yy = y + h * gy // 5
        d.line([x, yy, x + w, yy], fill=(34, 52, 80), width=1)
    n = 9
    cw = w / (n + 1.5)
    base = y + h * 0.82
    vals = [0.10, 0.16, 0.13, 0.22, 0.30, 0.27, 0.42, 0.55, 0.78]
    for i, v in enumerate(vals):
        cx = x + cw * (i + 0.8)
        top = base - v * h * 0.78
        col = (216, 49, 62) if i % 3 != 2 else (46, 190, 120)
        if i >= 6:
            col = (216, 49, 62)
        d.line([cx, top - 6, cx, base + 4], fill=col, width=3)
        d.rectangle([cx - cw * 0.28, top, cx + cw * 0.28,
                     base - v * h * 0.30], fill=col)
    pts = [(x + cw * (i + 0.8), base - v * h * 0.78) for i, v in enumerate(vals)]
    d.line(pts, fill=(245, 197, 66), width=3)
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(8, 16, 30))
    d.text((x + 8, y + h - 23), "CHIP STOCKS +19% — A RECORD DAY",
           fill=(255, 255, 255), font=P["f_tag"])


def scene_drones(d, x, y, w, h, P, tag=None):
    """Night sky over a city: drone silhouettes and tracer arcs."""
    _sky(d, x, y, w, h, (10, 16, 38), (44, 40, 74))
    for i in range(26):
        sx = x + (i * 53) % w
        sy = y + (i * 29) % int(h * 0.5)
        d.point((sx, sy), fill=(220, 220, 200))
    gy = y + int(h * 0.78)
    for i, bw in enumerate((0.16, 0.11, 0.2, 0.13, 0.17)):
        bx = x + int(w * (0.04 + i * 0.19))
        bh = int(h * (0.16 + (i % 3) * 0.05))
        d.rectangle([bx, gy - bh, bx + int(w * bw * 0.8), gy], fill=(16, 18, 30))
        for wy in range(2):
            d.rectangle([bx + 4, gy - bh + 5 + wy * 8, bx + 9,
                         gy - bh + 8 + wy * 8], fill=(245, 197, 66))
    d.rectangle([x, gy, x + w, y + h], fill=(12, 12, 22))
    for i in range(6):
        dx = x + int(w * (0.10 + i * 0.15))
        dy = y + int(h * (0.14 + (i % 3) * 0.10))
        d.polygon([(dx, dy), (dx + 30, dy + 7), (dx + 6, dy + 14)],
                  fill=(8, 8, 12))
        d.line([dx + 4, dy + 10, dx - 14, gy - 6], fill=(240, 120, 70),
               width=1)
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(16, 28, 52))
    d.text((x + 8, y + h - 23), "110 OF 155 DOWNED OR JAMMED",
           fill=(255, 255, 255), font=P["f_tag"])


def scene_wallst(d, x, y, w, h, P, tag=None):
    _sky(d, x, y, w, h, (70, 110, 160), (170, 196, 220))
    gy = y + h
    for i, (bw, bh) in enumerate([(0.13, 0.52), (0.10, 0.70), (0.15, 0.44),
                                  (0.09, 0.62), (0.14, 0.55), (0.11, 0.40)]):
        bx = x + int(w * (0.03 + i * 0.155))
        d.rectangle([bx, gy - int(h * bh), bx + int(w * bw), gy],
                    fill=(40, 54, 78))
        for r in range(4):
            for c in range(2):
                d.rectangle([bx + 4 + c * 9, gy - int(h * bh) + 6 + r * 11,
                             bx + 7 + c * 9, gy - int(h * bh) + 9 + r * 11],
                            fill=(250, 220, 130))
    # flag on the tallest tower
    fx, fy = x + int(w * 0.235), y + int(h * 0.06)
    d.line([fx, fy, fx, fy + 34], fill=(20, 20, 20), width=2)
    d.rectangle([fx, fy, fx + 30, fy + 18], fill=(178, 34, 52))
    for s in range(3):
        d.line([fx, fy + 4 + s * 6, fx + 30, fy + 4 + s * 6],
               fill=(255, 255, 255), width=2)
    d.rectangle([fx, fy, fx + 13, fy + 9], fill=(40, 54, 110))
    pts = [(x + w * 0.52, y + h * 0.86), (x + w * 0.66, y + h * 0.66),
           (x + w * 0.76, y + h * 0.72), (x + w * 0.94, y + h * 0.30)]
    d.line(pts, fill=(20, 130, 76), width=5)
    d.polygon([(x + w * 0.94, y + h * 0.30), (x + w * 0.865, y + h * 0.315),
               (x + w * 0.925, y + h * 0.40)], fill=(20, 130, 76))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(16, 28, 52))
    d.text((x + 8, y + h - 23), "S&P 500 +1.60% — 7,297.49",
           fill=(255, 255, 255), font=P["f_tag"])


def scene_scales(d, x, y, w, h, P, tag=None):
    d.rectangle([x, y, x + w, y + h], fill=(52, 44, 38))
    cx = x + w // 2
    top = y + int(h * 0.14)
    d.line([cx, top, cx, y + int(h * 0.74)], fill=P["gold"], width=5)
    d.line([x + w * 0.18, top + 8, x + w * 0.82, top + 8], fill=P["gold"],
           width=4)
    for sgn in (-1, 1):
        px = cx + sgn * int(w * 0.32)
        d.line([px, top + 8, px - 14, top + 34], fill=P["gold"], width=2)
        d.line([px, top + 8, px + 14, top + 34], fill=P["gold"], width=2)
        d.arc([px - 20, top + 26, px + 20, top + 48], 0, 180,
              fill=P["gold"], width=4)
    d.rectangle([cx - 26, y + int(h * 0.76), cx + 26, y + int(h * 0.82)],
                fill=P["gold"])
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(16, 28, 52))
    d.text((x + 8, y + h - 23), "123 FOLLOWERS — MANSLAUGHTER",
           fill=(255, 255, 255), font=P["f_tag"])


def scene_padlock(d, x, y, w, h, P, tag=None):
    d.rectangle([x, y, x + w, y + h], fill=(226, 230, 236))
    bx, by, bw, bh = x + w * 0.10, y + h * 0.12, w * 0.52, h * 0.62
    d.rectangle([bx, by, bx + bw, by + bh], fill=(255, 255, 255),
                outline=(90, 100, 115), width=2)
    d.rectangle([bx, by, bx + bw, by + 13], fill=(90, 100, 115))
    for i, ln in enumerate((0.85, 0.6, 0.7)):
        d.rectangle([bx + 8, by + 22 + i * 9, bx + bw * ln, by + 26 + i * 9],
                    fill=(178, 186, 198))
    d.rectangle([bx + 8, by + bh - 13, bx + 44, by + bh - 5],
                fill=P["crimson"])
    # padlock
    lx, ly = x + w * 0.70, y + h * 0.30
    d.arc([lx - 13, ly - 20, lx + 13, ly + 6], 180, 360, fill=(40, 44, 54),
          width=5)
    d.rectangle([lx - 19, ly, lx + 19, ly + 26], fill=(40, 44, 54))
    d.ellipse([lx - 3, ly + 8, lx + 3, ly + 14], fill=(255, 255, 255))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(16, 28, 52))
    d.text((x + 8, y + h - 23), "DWP SITES DOWN AS A PRECAUTION",
           fill=(255, 255, 255), font=P["f_tag"])


def scene_bundestag(d, x, y, w, h, P, tag=None):
    _sky(d, x, y, w, h, (96, 128, 168), (186, 204, 224))
    gy = y + h
    bx, bw = x + int(w * 0.10), int(w * 0.80)
    d.rectangle([bx, gy - int(h * 0.52), bx + bw, gy], fill=(196, 188, 172))
    d.rectangle([bx + bw * 0.30, gy - int(h * 0.72), bx + bw * 0.70,
                 gy - int(h * 0.52)], fill=(150, 168, 182))
    for i in range(8):
        d.rectangle([bx + 8 + i * (bw - 16) // 8, gy - int(h * 0.44),
                     bx + 12 + i * (bw - 16) // 8, gy - 6],
                    fill=(70, 84, 100))
    d.rectangle([bx, gy - int(h * 0.56), bx + bw, gy - int(h * 0.52)],
                fill=(120, 112, 100))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(16, 28, 52))
    d.text((x + 8, y + h - 23), "PASSED 317–260 FOR 2027",
           fill=(255, 255, 255), font=P["f_tag"])


def scene_eustars(d, x, y, w, h, P, tag=None):
    d.rectangle([x, y, x + w, y + h], fill=(28, 44, 110))
    cx, cy = x + w // 2, y + int(h * 0.42)
    for i in range(12):
        a = math.radians(i * 30 - 90)
        sx, sy = cx + int(52 * math.cos(a)), cy + int(52 * math.sin(a))
        d.polygon([(sx, sy - 5), (sx + 4, sy + 4), (sx - 4, sy + 4)],
                  fill=P["gold"])
    # long table with a struck-through paper
    ty = y + int(h * 0.70)
    d.rectangle([x + w * 0.12, ty, x + w * 0.88, ty + 8], fill=(120, 84, 50))
    d.rectangle([x + w * 0.40, ty - 16, x + w * 0.60, ty - 2],
                fill=(240, 238, 230))
    d.line([x + w * 0.42, ty - 14, x + w * 0.58, ty - 4], fill=P["crimson"],
           width=3)
    d.line([x + w * 0.58, ty - 14, x + w * 0.42, ty - 4], fill=P["crimson"],
           width=3)
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(16, 28, 52))
    d.text((x + 8, y + h - 23), "UKRAINE LOAN WAITS FOR DECEMBER",
           fill=(255, 255, 255), font=P["f_tag"])


def scene_skater(d, x, y, w, h, P, tag=None):
    d.rectangle([x, y, x + w, y + h], fill=(16, 22, 44))
    rink = y + int(h * 0.70)
    d.rectangle([x, rink, x + w, y + h], fill=(196, 220, 238))
    d.arc([x + w * 0.2, rink - 6, x + w * 0.95, rink + 44], 200, 340,
          fill=(120, 160, 200), width=2)
    d.ellipse([x + w*0.28, y + h*0.04, x + w*0.74, y + h*0.62], fill=(52, 66, 110))
    cx, cy = x + w // 2, y + int(h * 0.30)
    d.line([cx, cy, cx - 24, cy + 44], fill=(240, 240, 245), width=7)
    d.line([cx, cy + 4, cx + 38, cy - 12], fill=(240, 240, 245), width=6)
    d.line([cx - 24, cy + 44, cx - 44, cy + 76], fill=(240, 240, 245),
           width=6)
    d.line([cx - 24, cy + 44, cx + 18, cy + 64], fill=(240, 240, 245),
           width=6)
    d.ellipse([cx - 7, cy - 20, cx + 7, cy - 6], fill=(240, 220, 190))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(16, 28, 52))
    d.text((x + 8, y + h - 23), "SHORT PROGRAMME — NHK TROPHY",
           fill=(255, 255, 255), font=P["f_tag"])


def scene_plane(d, x, y, w, h, P, tag=None):
    _sky(d, x, y, w, h, (120, 150, 180), (200, 214, 228))
    gy = y + int(h * 0.82)
    d.rectangle([x, gy, x + w, y + h], fill=(90, 98, 110))
    px, py = x + int(w * 0.16), y + int(h * 0.30)
    pw = int(w * 0.62)
    d.polygon([(px, py + 16), (px + pw, py + 16), (px + pw - 16, py + 30),
               (px + 12, py + 30)], fill=(240, 242, 245))
    d.polygon([(px + pw - 30, py + 16), (px + pw + 6, py - 6),
               (px + pw + 12, py + 16)], fill=(178, 34, 52))
    d.polygon([(px + 12, py + 16), (px - 8, py - 2), (px + 16, py + 16)],
              fill=(178, 34, 52))
    for i in range(7):
        d.ellipse([px + 16 + i * 13, py + 20, px + 21 + i * 13, py + 25],
                  fill=(70, 90, 120))
    sx, sy = x + int(w * 0.60), y + int(h * 0.08)
    d.rectangle([sx, sy, sx + 64, sy + 15], outline=P["crimson"], width=2)
    d.text((sx + 5, sy + 2), "CANCELLED", fill=P["crimson"], font=P["f_tag"])
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(16, 28, 52))
    d.text((x + 8, y + h - 23), "ALL DEPARTURES CANCELLED",
           fill=(255, 255, 255), font=P["f_tag"])


def scene_vial(d, x, y, w, h, P, tag=None):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 208))
    cx = x + w // 2
    vy = y + int(h * 0.16)
    d.rectangle([cx - 9, vy, cx + 9, vy + 10], fill=(120, 124, 130))
    d.rectangle([cx - 15, vy + 10, cx + 15, vy + int(h * 0.52)],
                fill=(246, 248, 250), outline=(120, 124, 130), width=2)
    d.rectangle([cx - 15, vy + int(h * 0.30), cx + 15, vy + int(h * 0.52)],
                fill=(46, 150, 110))
    d.rectangle([cx - 2, vy + 16, cx + 2, vy + 26], fill=P["crimson"])
    d.rectangle([cx - 7, vy + 19, cx + 7, vy + 23], fill=P["crimson"])
    # syringe
    sx = cx + int(w * 0.22)
    d.line([sx, vy + 6, sx + 26, vy + 32], fill=(90, 94, 100), width=3)
    d.rectangle([sx + 18, vy + 24, sx + 34, vy + 40], fill=(200, 206, 214))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(16, 28, 52))
    d.text((x + 8, y + h - 23), "FIRST mRNA EBOLA TRIAL IN AFRICA",
           fill=(255, 255, 255), font=P["f_tag"])


def scene_boat(d, x, y, w, h, P, tag=None):
    _sky(d, x, y, w, h, (150, 180, 205), (205, 224, 238))
    sea = y + int(h * 0.60)
    d.rectangle([x, sea, x + w, y + h], fill=(52, 96, 138))
    bx, by = x + int(w * 0.18), sea - 8
    bw = int(w * 0.58)
    d.polygon([(bx, by), (bx + bw, by), (bx + bw - 18, by + 16),
               (bx + 14, by + 16)], fill=(120, 82, 48))
    d.line([bx + bw // 2, by, bx + bw // 2, by - 26], fill=(70, 52, 34),
           width=3)
    d.polygon([(bx + bw // 2, by - 26), (bx + bw // 2 + 20, by - 4),
               (bx + bw // 2, by - 4)], fill=(240, 238, 228))
    for i in range(4):
        fx = bx + 16 + i * 22
        d.ellipse([fx, by - 12, fx + 6, by - 6], fill=(60, 44, 32))
        d.line([fx + 3, by - 6, fx + 3, by + 1], fill=(60, 44, 32), width=3)
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(16, 28, 52))
    d.text((x + 8, y + h - 23), "SENT BACK ACROSS THE SEA BORDER",
           fill=(255, 255, 255), font=P["f_tag"])


SCENES = {
    "seats": scene_seats, "ship": scene_ship, "chart": scene_chart,
    "drones": scene_drones, "wallst": scene_wallst, "scales": scene_scales,
    "padlock": scene_padlock, "bundestag": scene_bundestag,
    "eustars": scene_eustars, "skater": scene_skater, "plane": scene_plane,
    "vial": scene_vial, "boat": scene_boat,
}

# ---------------------------------------------------------------- flags
# Simplified 18x12 flags: correct colour geometry at miniature size.

def _bands(d, x, y, w, h, cols, vertical=False):
    n = len(cols)
    for i, c in enumerate(cols):
        if vertical:
            d.rectangle([x + w * i // n, y, x + w * (i + 1) // n, y + h],
                        fill=c)
        else:
            d.rectangle([x, y + h * i // n, x + w, y + h * (i + 1) // n],
                        fill=c)


def flag(d, code, x, y, w=18, h=12):
    R, W, B, K, G, Y = ((178, 34, 52), (245, 245, 245), (38, 64, 140),
                        (20, 20, 20), (20, 120, 60), (245, 197, 66))
    if code == "DE":
        _bands(d, x, y, w, h, [K, (221, 0, 0), Y])
    elif code == "FR":
        _bands(d, x, y, w, h, [B, W, R], vertical=True)
    elif code == "ES":
        _bands(d, x, y, w, h, [R, Y, Y, R])
    elif code == "UA":
        _bands(d, x, y, w, h, [(50, 110, 180), Y])
    elif code == "JP":
        d.rectangle([x, y, x + w, y + h], fill=W)
        d.ellipse([x + w // 2 - 3, y + 3, x + w // 2 + 3, y + 9], fill=R)
    elif code == "CN":
        d.rectangle([x, y, x + w, y + h], fill=(222, 41, 16))
        d.ellipse([x + 2, y + 2, x + 5, y + 5], fill=Y)
    elif code == "IN":
        _bands(d, x, y, w, h, [(244, 140, 50), W, (20, 130, 60)])
        d.ellipse([x + w // 2 - 1, y + 5, x + w // 2 + 1, y + 7], fill=B)
    elif code == "PK":
        d.rectangle([x, y, x + w, y + h], fill=(1, 65, 28))
        d.rectangle([x, y, x + w // 4, y + h], fill=W)
        d.ellipse([x + w // 2, y + 3, x + w // 2 + 5, y + 8], fill=W)
    elif code == "ID":
        _bands(d, x, y, w, h, [R, W])
    elif code == "VN":
        d.rectangle([x, y, x + w, y + h], fill=(218, 37, 29))
        d.ellipse([x + w // 2 - 2, y + 4, x + w // 2 + 2, y + 8], fill=Y)
    elif code == "PH":
        _bands(d, x, y, w, h, [B, R])
        d.polygon([(x, y), (x + 7, y + h // 2), (x, y + h)], fill=W)
    elif code == "TW":
        d.rectangle([x, y, x + w, y + h], fill=(254, 0, 0))
        d.rectangle([x, y, x + w // 2, y + h // 2], fill=(0, 0, 149))
        d.ellipse([x + 3, y + 2, x + 7, y + 6], fill=W)
    elif code == "MX":
        _bands(d, x, y, w, h, [G, W, R], vertical=True)
        d.ellipse([x + w // 2 - 1, y + 5, x + w // 2 + 2, y + 8],
                  fill=(140, 100, 40))
    elif code == "BR":
        d.rectangle([x, y, x + w, y + h], fill=(0, 140, 60))
        d.polygon([(x + w // 2, y + 1), (x + w - 2, y + h // 2),
                   (x + w // 2, y + h - 1), (x + 2, y + h // 2)], fill=Y)
        d.ellipse([x + w // 2 - 2, y + h // 2 - 2, x + w // 2 + 2,
                   y + h // 2 + 2], fill=B)
    elif code == "US":
        for i in range(6):
            d.rectangle([x, y + i * 2, x + w, y + i * 2 + 1],
                        fill=R if i % 2 == 0 else W)
        d.rectangle([x, y, x + 8, y + 6], fill=B)
    elif code == "GB":
        d.rectangle([x, y, x + w, y + h], fill=(30, 40, 110))
        d.line([x, y, x + w, y + h], fill=W, width=2)
        d.line([x + w, y, x, y + h], fill=W, width=2)
        d.rectangle([x + w // 2 - 1, y, x + w // 2 + 2, y + h], fill=R)
        d.rectangle([x, y + h // 2 - 1, x + w, y + h // 2 + 2], fill=R)
    elif code == "AU":
        d.rectangle([x, y, x + w, y + h], fill=(0, 0, 90))
        d.rectangle([x, y, x + 8, y + 6], fill=(30, 40, 110))
        d.rectangle([x + 3, y, x + 5, y + 6], fill=R)
        d.rectangle([x, y + 2, x + 8, y + 4], fill=R)
        for sx, sy in ((12, 3), (15, 8), (11, 9)):
            d.point((x + sx, y + sy), fill=W)
    elif code == "NZ":
        d.rectangle([x, y, x + w, y + h], fill=(0, 0, 70))
        d.rectangle([x, y, x + 8, y + 6], fill=(30, 40, 110))
        d.rectangle([x + 3, y, x + 5, y + 6], fill=R)
        d.rectangle([x, y + 2, x + 8, y + 4], fill=R)
        for sx, sy in ((12, 2), (14, 5), (12, 8), (15, 10)):
            d.point((x + sx, y + sy), fill=R)
    elif code == "KE":
        _bands(d, x, y, w, h, [K, R, G])
        d.ellipse([x + w // 2 - 2, y + 1, x + w // 2 + 2, y + h - 1],
                  fill=R, outline=W)
    elif code == "UG":
        _bands(d, x, y, w, h, [K, Y, R, K, Y, R])
        d.ellipse([x + w // 2 - 2, y + 4, x + w // 2 + 2, y + 8], fill=W)
    elif code == "NG":
        _bands(d, x, y, w, h, [G, W, G], vertical=True)
    elif code == "ZA":
        d.rectangle([x, y, x + w, y + h], fill=(0, 120, 70))
        d.polygon([(x, y), (x + 8, y + h // 2), (x, y + h)], fill=(0, 0, 120))
        d.rectangle([x, y + h // 2 - 1, x + w, y + h // 2 + 2], fill=R)
    elif code == "SD":
        _bands(d, x, y, w, h, [R, W, K])
        d.polygon([(x, y), (x + 7, y + h // 2), (x, y + h)], fill=G)
    elif code == "LB":
        _bands(d, x, y, w, h, [R, W, R])
        d.ellipse([x + w // 2 - 1, y + 5, x + w // 2 + 1, y + 7], fill=G)
    elif code == "IR":
        _bands(d, x, y, w, h, [G, W, R])
        d.ellipse([x + w // 2 - 1, y + 5, x + w // 2 + 1, y + 7], fill=R)
    elif code == "PS":
        _bands(d, x, y, w, h, [K, W, G])
        d.polygon([(x, y), (x + 7, y + h // 2), (x, y + h)], fill=R)
    elif code == "QA":
        d.rectangle([x, y, x + w, y + h], fill=(138, 21, 56))
        d.rectangle([x, y, x + 4, y + h], fill=W)
    elif code == "CH":
        d.rectangle([x, y, x + w, y + h], fill=(218, 41, 29))
        d.rectangle([x + w // 2 - 1, y + 3, x + w // 2 + 1, y + 9], fill=W)
        d.rectangle([x + w // 2 - 3, y + 5, x + w // 2 + 3, y + 7], fill=W)
    elif code == "GL":
        d.rectangle([x, y, x + w, y + h], fill=(30, 90, 140))
        for a in range(0, 360, 45):
            sx = x + w // 2 + int(6 * math.cos(math.radians(a)))
            sy = y + h // 2 + int(4 * math.sin(math.radians(a)))
            d.point((sx, sy), fill=(245, 245, 245))
        d.ellipse([x + w // 2 - 2, y + h // 2 - 2, x + w // 2 + 2,
                   y + h // 2 + 2], fill=(245, 245, 245))
    else:  # generic: grey with code initial block
        d.rectangle([x, y, x + w, y + h], fill=(120, 124, 130))

BRIEF_FLAGS = {
    "GAZA": "PS", "HORMUZ": "IR", "TOKYO": "JP", "MADRID": "ES",
    "LUSAIL": "QA", "MELBOURNE": "AU", "MARSEILLE": "FR",
    "EAST DARFUR": "SD", "WALLDORF": "DE", "MADURAI": "IN", "PARIS": "FR",
    "CANARY ISLANDS": "ES", "MEXICO CITY": "MX", "KYIV": "UA",
    "NEW YORK": "US", "20+ COUNTRIES": "GL", "CHRISTCHURCH": "NZ",
    "WASHINGTON": "US", "CUPERTINO": "US", "SÃO PAULO": "BR",
    "TAIPEI": "TW", "MANILA": "PH", "HANOI": "VN", "ISLAMABAD": "PK",
    "BEIRUT": "LB", "JOHANNESBURG": "ZA", "PLATEAU STATE": "NG",
    "BOGOR": "ID", "MARIANA TRENCH": "GL", "GENEVA": "CH",
}
