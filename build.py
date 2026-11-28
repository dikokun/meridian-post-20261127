"""Render the one-page world-news image for Friday 27 November 2026.

Usage: python3 build.py [A|B|C|all] [outdir]
Variants share the slate and the scene library; each has its own brand,
palette and masthead treatment. Output: entry-<variant>.png, 1024x1024.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mapdata
import scenes
import slate

W = H = 1024
M = 16  # page margin

FONT_FILES = {
    "serif_black": "NotoSerifDisplay-Black.ttf",
    "serif_bold": "NotoSerif-Bold.ttf",
    "serif": "NotoSerif-Regular.ttf",
    "serif_it": "NotoSerif-Italic.ttf",
    "arch9": "Archivo-900.ttf",
    "arch8": "Archivo-800.ttf",
    "arch7": "Archivo-700.ttf",
    "inter": "Inter-400.ttf",
    "inter5": "Inter-500.ttf",
    "inter6": "Inter-600.ttf",
    "inter7": "Inter-700.ttf",
}
_cache = {}


def F(name, size):
    key = (name, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(
            os.path.join(HERE, "fonts", FONT_FILES[name]), size)
    return _cache[key]


CONF_COL = {
    "OFFICIAL": (27, 42, 74),
    "REPORTED": (20, 110, 70),
    "ON RECORD": (112, 60, 140),
    "CLAIM": (196, 138, 20),
}
REGION_COL = {
    "EUROPE": (37, 84, 150), "ASIA": (178, 34, 52),
    "AMERICAS": (20, 130, 76), "MIDDLE EAST": (196, 138, 20),
    "AFRICA": (140, 90, 30), "WORLD": (90, 90, 96),
    "OCEANIA": (20, 120, 140), "SOUTH ASIA": (220, 110, 30),
}

VARIANTS = {
    "A": dict(brand="THE MERIDIAN POST", bg=(247, 241, 227),
              ink=(24, 26, 34), navy=(24, 38, 68), navy_lt=(90, 130, 190),
              crimson=(178, 34, 52), gold=(201, 162, 39),
              band=(24, 38, 68), band_tx=(247, 241, 227),
              card=(255, 253, 247), rule=(24, 26, 34)),
    "B": dict(brand="THE DAYBOOK", bg=(243, 234, 216),
              ink=(26, 22, 20), navy=(40, 34, 30), navy_lt=(120, 110, 100),
              crimson=(122, 30, 30), gold=(168, 124, 44),
              band=(18, 16, 14), band_tx=(243, 234, 216),
              card=(252, 248, 238), rule=(26, 22, 20)),
    "C": dict(brand="FIRST EDITION", bg=(251, 250, 246),
              ink=(16, 16, 18), navy=(16, 16, 18), navy_lt=(110, 110, 116),
              crimson=(200, 16, 46), gold=(16, 16, 18),
              band=(16, 16, 18), band_tx=(251, 250, 246),
              card=(255, 255, 255), rule=(16, 16, 18)),
}


def text_w(d, s, font):
    return d.textlength(s, font=font)


def fit_font(d, s, name, start, min_size, max_w):
    size = start
    while size > min_size and text_w(d, s, F(name, size)) > max_w:
        size -= 1
    return F(name, size)


def wrap(d, s, font, max_w):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if text_w(d, trial, font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def chip(d, x, y, label, fill, tx=(255, 255, 255), font_name="arch8",
         size=10, pad=6):
    f = F(font_name, size)
    w = int(text_w(d, label, f)) + pad * 2
    d.rounded_rectangle([x, y, x + w, y + size + 7], 3, fill=fill)
    d.text((x + pad, y + 3), label, font=f, fill=tx)
    return w


def plate(scene_key, w, h, P):
    """Render a scene at 2x and downscale for smooth edges."""
    img = Image.new("RGB", (w * 2, h * 2), (255, 255, 255))
    dd = ImageDraw.Draw(img)
    P2 = dict(P)
    P2["f_tag"] = F("arch8", 17)
    # scale-aware shim: draw with doubled coordinates via a fresh draw on
    # the 2x canvas using the same code but a scaled box
    scenes.SCENES[scene_key](dd, 0, 0, w * 2, h * 2, P2)
    return img.resize((w, h), Image.LANCZOS)


def conf_chip(d, x, y, conf):
    return chip(d, x, y, conf, CONF_COL[conf], size=8, pad=4)


def story_card(img, d, story, x, y, w, h, P, hero=False):
    d.rectangle([x, y, x + w, y + h], fill=P["card"],
                outline=(178, 170, 152), width=1)
    # header strip: number + place, confidence chip right
    d.rectangle([x, y, x + w, y + (20 if hero else 15)], fill=P["navy"])
    nf = F("arch9", 13 if hero else 10)
    d.text((x + 6, y + (3 if hero else 2)), str(story["n"]), font=nf,
           fill=(255, 255, 255))
    num_w = text_w(d, str(story["n"]), nf)
    pf = F("arch8", 11 if hero else 9)
    d.text((x + 6 + num_w + (7 if hero else 6), y + (4 if hero else 3)),
           story["place"], font=pf, fill=(255, 255, 255))
    cw = int(text_w(d, story["conf"], F("arch8", 8))) + 8
    conf_chip(d, x + w - cw - 4, y + (4 if hero else 2), story["conf"])
    art_y = y + (20 if hero else 15)
    art_h = 106 if hero else 48
    img.paste(plate(story["scene"], w - 2, art_h, P), (x + 1, art_y))
    ty = art_y + art_h + 3
    bf = F("arch7", 9 if hero else 8)
    d.text((x + 7, ty), f"{story['region']} · {story['beat']}",
           font=bf, fill=P["crimson"])
    ty += 13 if hero else 11
    hf = fit_font(d, story["headline"], "serif_bold",
                  25 if hero else 14, 12, w - 14)
    for line in wrap(d, story["headline"], hf, w - 14)[:2]:
        d.text((x + 7, ty), line, font=hf, fill=P["ink"])
        ty += int(hf.size * 1.08)
    ty += 1
    df = F("inter", 12 if hero else 10)
    pitch = 15 if hero else 11
    for line in wrap(d, story["deck"], df, w - 14)[:3]:
        d.text((x + 7, ty), line, font=df, fill=(52, 54, 60))
        ty += pitch
    sf = F("inter5", 9 if hero else 8)
    d.text((x + 7, y + h - (14 if hero else 12)), story["source"],
           font=sf, fill=(110, 106, 96))


def draw_map(d, x, y, w, h, P, pictured):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214),
                outline=(178, 170, 152), width=1)
    d.text((x + 7, y + 4), "WHERE IT HAPPENED", font=F("arch8", 10),
           fill=P["ink"])
    d.text((x + w - 118, y + 4), "pins = pictured stories",
           font=F("inter", 8), fill=(110, 106, 96))
    gx, gy = x + 8, y + 20
    gw, gh = w - 16, h - 28
    cell_w = gw / mapdata.COLS
    cell_h = gh / mapdata.ROWS
    r = max(1.1, min(cell_w, cell_h) * 0.42)
    for ri, row in enumerate(mapdata.GRID):
        for ci, ch in enumerate(row):
            if ch == "#":
                cx = gx + (ci + 0.5) * cell_w
                cy = gy + (ri + 0.5) * cell_h
                d.ellipse([cx - r, cy - r, cx + r, cy + r],
                          fill=(168, 158, 128))
    for st in pictured:
        px = gx + (st["lon"] + 180) / 360 * gw
        py = gy + (78 - st["lat"]) / 138 * gh
        pr = 7 if st["n"] < 10 else 7.5
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=P["crimson"],
                  outline=(255, 255, 255), width=1)
        label = str(st["n"])
        f = F("arch8", 8 if st["n"] < 10 else 7)
        tw = text_w(d, label, f)
        d.text((px - tw / 2, py - 4), label, font=f, fill=(255, 255, 255))


def render(variant):
    P = dict(VARIANTS[variant])
    img = Image.new("RGB", (W, H), P["bg"])
    d = ImageDraw.Draw(img)
    P["f_tag"] = F("arch8", 10)

    # ---- top band
    d.rectangle([0, 0, W, 28], fill=P["band"])
    d.text((M, 6), f"{P['brand']} — THE WORLD IN ONE DAY",
           font=F("arch8", 12), fill=P["band_tx"])
    right = "44 STORIES · 7 REGIONS · ALL FROM THIS ONE DAY"
    d.text((W - M - text_w(d, right, F("arch8", 12)), 6), right,
           font=F("arch8", 12), fill=P["band_tx"])

    # ---- date
    date = "Friday 27 November 2026"
    df = fit_font(d, date, "serif_black", 92, 40, W - 2 * M)
    d.text(((W - text_w(d, date, df)) / 2, 32), date, font=df,
           fill=P["ink"])
    # ---- kicker
    kf = fit_font(d, slate.KICKER, "serif_it", 19, 11, W - 2 * M)
    d.text(((W - text_w(d, slate.KICKER, kf)) / 2, 122), slate.KICKER,
           font=kf, fill=P["crimson"])
    d.line([M, 148, W - M, 148], fill=P["rule"], width=2)

    # ---- region chips
    cx = M
    cy = 154
    total_w = sum(int(text_w(d, f"{r} {n}", F("arch8", 10))) + 14
                  for r, n in slate.REGION_COUNTS) + 6 * 6
    cx = (W - total_w) / 2
    for region, n in slate.REGION_COUNTS:
        cx += chip(d, cx, cy, f"{region} {n}", REGION_COL[region],
                   size=10) + 6
    # ---- stat strip
    sy = 182
    d.rectangle([M, sy, W - M, sy + 40], fill=P["navy"])
    col_w = (W - 2 * M) / 6
    for i, (num, label) in enumerate(slate.STATS):
        sx = M + i * col_w + 10
        d.text((sx, sy + 4), num, font=F("arch9", 17),
               fill=(255, 255, 255))
        lf = fit_font(d, label.upper(), "arch7", 8, 6, col_w - 16)
        d.text((sx, sy + 27), label.upper(), font=lf,
               fill=(198, 204, 216))
        if i:
            d.line([M + i * col_w, sy + 6, M + i * col_w, sy + 34],
                   fill=(70, 84, 116), width=1)
    # ---- timeline
    ty = 228
    d.text((M, ty + 2), "THE DAY IN UTC", font=F("arch8", 10),
           fill=P["crimson"])
    tx = M + 108
    for t, label in slate.TIMELINE:
        d.text((tx, ty + 2), t, font=F("arch8", 10), fill=P["ink"])
        tx += text_w(d, t, F("arch8", 10)) + 4
        lf = fit_font(d, label, "inter6", 10, 8, 96)
        d.text((tx, ty + 2), label, font=lf, fill=(52, 54, 60))
        tx += text_w(d, label, lf) + 12
    d.line([M, 248, W - M, 248], fill=P["rule"], width=1)

    # ---- heroes
    hy = 250
    hero_h = 248
    gap = 7
    hw = int((W - 2 * M - 2 * gap) / 3)
    for i, st in enumerate(slate.HEROES):
        story_card(img, d, st, M + i * (hw + gap), hy, hw, hero_h, P,
                   hero=True)
    # ---- mids
    my = hy + hero_h + 6
    mid_h = 142
    mw = int((W - 2 * M - 4 * gap) / 5)
    for i, st in enumerate(slate.MIDS):
        row, col = divmod(i, 5)
        story_card(img, d, st, M + col * (mw + gap),
                   my + row * (mid_h + 6), mw, mid_h, P)
    # ---- ALSO + map
    ay = my + 2 * mid_h + 14
    d.line([M, ay - 6, W - M, ay - 6], fill=P["rule"], width=1)
    d.text((M, ay), "ALSO ON FRIDAY 27 NOVEMBER", font=F("arch8", 11),
           fill=P["ink"])
    briefs = slate.BRIEFS
    cols = [briefs[i::3] for i in range(3)]
    col_x = [M, M + 246, M + 492]
    col_wd = 240
    bf = F("inter", 9)
    for ci, col in enumerate(cols):
        by = ay + 18
        for (n, place, region, head, src, conf) in col:
            stripe = CONF_COL[conf]
            d.rectangle([col_x[ci], by + 1, col_x[ci] + 3, by + 10],
                        fill=stripe)
            scenes.flag(d, scenes.BRIEF_FLAGS[place], col_x[ci] + 6, by,
                        16, 11)
            line = f"{n} {place.title()} — {head}"
            lf = fit_font(d, line, "inter", 9, 7, col_wd - 26)
            d.text((col_x[ci] + 26, by), line, font=lf, fill=P["ink"])
            by += 11.3
    map_x = M + 738
    draw_map(d, map_x, ay, W - M - map_x, 138, P,
             slate.HEROES + slate.MIDS)
    # ---- DATE CHECK
    dy = ay + 146
    d.rectangle([M, dy, W - M, dy + 58], outline=P["crimson"], width=1)
    d.text((M + 8, dy + 4), "DATE CHECK", font=F("arch8", 10),
           fill=P["crimson"])
    intro = ("Every story above happened, or was first reported, on Friday "
             "27 November 2026. Left out, because they belong to other days:")
    d.text((M + 92, dy + 5), intro, font=F("inter", 9),
           fill=(52, 54, 60))
    items = slate.DATE_CHECK
    for i, (head, clause) in enumerate(items):
        col, row = divmod(i, 2)
        ix = M + 8 + col * 246
        iy = dy + 19 + row * 20
        hf = fit_font(d, head, "inter6", 9, 7, 238)
        d.text((ix, iy), "✕ " + head, font=hf, fill=P["ink"])
        cf = fit_font(d, clause, "inter", 8, 6, 238)
        d.text((ix, iy + 10), clause, font=cf, fill=(110, 60, 40))
    # ---- footer
    fy = dy + 62
    legend = ("HOW SURE — OFFICIAL: an authority's own count, ruling or "
              "statement · REPORTED: carried by the named wire · ON RECORD: "
              "a named person said it · CLAIM: one side's account · Scenes "
              "are drawn illustrations, not photographs")
    lf = fit_font(d, legend, "inter", 9, 7, W - 2 * M)
    d.text((M, fy), legend, font=lf, fill=(110, 106, 96))
    return img


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    outdir = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..",
                                                                "out")
    os.makedirs(outdir, exist_ok=True)
    for v in (["A", "B", "C"] if which == "all" else [which]):
        img = render(v)
        path = os.path.join(outdir, f"entry-{v}.png")
        img.save(path)
        print(path, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
