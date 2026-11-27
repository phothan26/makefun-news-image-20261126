#!/usr/bin/env python3
"""Draw THE WORLD — Thursday 26 November 2026 in one image.

A 1024x1024 broadsheet front page: one lead panel plus five cards,
all drawn flat with Pillow. No network, no fonts beyond DejaVu.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
TEAL = (15, 61, 62)
TEAL_LT = (31, 93, 94)
RED = (179, 64, 46)
GOLD = (200, 155, 60)
SEA = (46, 111, 138)
CREAM = (247, 242, 231)
MUTED = (74, 74, 74)
LINE = (15, 61, 62)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(d, x, y, lines, fnt, fill, leading):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(d, x, y, text, color):
    f = font(SANS_B, 15)
    d.text((x, y), text, font=f, fill=color)
    return y + 22


def headline(d, x, y, text, fnt, max_w, fill, leading):
    lines = wrap(d, text, fnt, max_w)
    return draw_text_block(d, x, y, lines, fnt, fill, leading)


def body(d, x, y, text, max_w, fill=INK, size=17):
    f = font(SANS, size)
    lines = wrap(d, text, f, max_w)
    return draw_text_block(d, x, y, lines, f, fill, size + 5)


def card(d, x, y, w, h, edge=LINE, fill=PAPER):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=fill, outline=edge, width=2)


def illu_starmind(d, x, y, w, h):
    # Orbit ellipse with satellite dots above a dark sky.
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(18, 32, 48))
    cx, cy = x + w // 2, y + h // 2 + 6
    d.ellipse([cx - 120, cy - 34, cx + 120, cy + 34], outline=(120, 170, 190), width=2)
    d.ellipse([cx - 90, cy - 22, cx + 90, cy + 22], outline=(80, 130, 155), width=2)
    for px, py in ((cx - 108, cy - 8), (cx - 62, cy - 24), (cx + 4, cy - 32), (cx + 78, cy - 18), (cx + 112, cy + 6), (cx - 30, cy + 26)):
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(240, 220, 140))
    d.ellipse([cx - 16, cy + 26, cx + 16, cy + 58], fill=(46, 111, 138))
    d.ellipse([cx - 16, cy + 26, cx + 16, cy + 58], outline=(120, 170, 190), width=2)


def illu_colombia(d, x, y, w, h):
    # Shopfront awning stripes over a warm street.
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(240, 224, 196))
    stripe = w // 8
    for i in range(8):
        if i % 2 == 0:
            d.rectangle([x + i * stripe, y, x + (i + 1) * stripe - 1, y + 26], fill=RED)
    d.rectangle([x, y + 26, x + w - 1, y + 30], fill=INK)
    d.rectangle([x + 24, y + 42, x + w - 24, y + h - 12], fill=(250, 244, 230), outline=INK, width=2)
    d.line([x + 24, y + h // 2 + 8, x + w - 24, y + h // 2 + 8], fill=INK, width=2)


def illu_potato(d, x, y, w, h):
    # Grey regolith with sprouting potato tubers.
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(203, 199, 192))
    for px, py, pr in ((70, 52, 26), (150, 40, 22), (230, 56, 28), (310, 44, 20), (390, 54, 24)):
        d.ellipse([x + px - pr, y + py - pr // 2, x + px + pr, y + py + pr // 2], fill=(196, 164, 110), outline=(120, 90, 50), width=2)
        d.line([x + px, y + py - pr // 2, x + px - 8, y + py - pr - 14], fill=(60, 120, 60), width=4)
        d.line([x + px, y + py - pr // 2, x + px + 8, y + py - pr - 12], fill=(60, 120, 60), width=4)
    for dx, dy in ((30, 12), (120, 70), (200, 14), (280, 68), (360, 12), (440, 70)):
        d.ellipse([x + dx - 3, y + dy - 3, x + dx + 3, y + dy + 3], fill=(120, 116, 110))


def illu_haiti(d, x, y, w, h):
    # Hospital cross with a pulse line.
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(226, 238, 236))
    cx, cy = x + 64, y + h // 2
    d.rectangle([cx - 10, cy - 26, cx + 10, cy + 26], fill=RED)
    d.rectangle([cx - 26, cy - 10, cx + 26, cy + 10], fill=RED)
    pts = [(x + 130, cy + 12), (x + 170, cy + 12), (x + 185, cy - 16), (x + 200, cy + 22), (x + 215, cy - 6), (x + 230, cy + 12), (x + w - 20, cy + 12)]
    d.line(pts, fill=TEAL, width=4, joint="curve")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead band.
    d.rectangle([0, 0, W - 1, 95], fill=TEAL)
    d.text((24, 14), "THE WORLD", font=font(SERIF_B, 58), fill=CREAM)
    d.text((24, 76), "SIX STORIES · ONE DAY", font=font(SANS_B, 13), fill=(200, 220, 210))
    date = "THURSDAY 26 NOVEMBER 2026"
    df = font(SANS_B, 22)
    d.text((W - 24 - d.textlength(date, font=df), 22), date, font=df, fill=CREAM)
    d.line([W - 24 - d.textlength(date, font=df), 62, W - 24, 62],
           fill=(200, 220, 210), width=2)

    # ---- Lead panel: Starmind (promoted) ----
    lx, ly, lw, lh = 24, 108, 976, 280
    d.rectangle([lx, ly, lx + lw - 1, ly + lh - 1], fill=TEAL, outline=TEAL, width=2)
    tx = lx + 20
    kicker(d, tx, ly + 14, "SPACE · TECH", GOLD)
    y = headline(d, tx, ly + 40, "FCC CLEARS 1M SATELLITES",
                 font(SERIF_B, 44), 620, CREAM, 50)
    y = body(d, tx, y + 6, "SpaceX's Starmind wins the first-ever US nod for data centres in space.",
             620, fill=CREAM, size=19)
    body(d, tx, y + 2, "First satellite due by 2033; full build-out by 2040.",
         620, fill=(214, 228, 222), size=19)
    illu_starmind(d, lx + 680, ly + 40, 276, 200)

    # ---- Row 2: three cards ----
    ry, rh = 400, 236
    cards2 = [
        (24, 317, "ASIA · COURTS", "MALAYSIA SUES GOOGLE FOR $146M",
         "Regulator files two suits over YouTube gambling and scam content.",
         "600m ringgit sought; 74,703 cases flagged in 2026.", None, TEAL_LT),
        (353, 317, "TRADE · SHIPPING", "SEABORNE TRADE STALLS AS COSTS RISE",
         "UNCTAD: zero growth in 2026 as four chokepoints strain shipping.",
         "12.3bn tonnes moved in 2025; spot rates doubled since January.", None, TEAL_LT),
        (682, 318, "AMERICAS · RESCUE", "CARTAGENA SIEGE ENDS AS ALL HOSTAGES FREED",
         "17-hour standoff at an Éxito supermarket after a botched robbery.",
         "One gunman killed; president hails a 'flawless' rescue.", illu_colombia, TEAL_LT),
    ]
    for x, w, kick, head, l1, l2, illu, kcol in cards2:
        card(d, x, ry, w, rh)
        kicker(d, x + 14, ry + 10, kick, kcol)
        y = headline(d, x + 14, ry + 34, head, font(SERIF_B, 25), w - 28, INK, 29)
        y = body(d, x + 14, y + 4, l1, w - 28, size=15)
        body(d, x + 14, y + 2, l2, w - 28, size=15)

    # ---- Row 3: two wide cards ----
    ry3, rh3 = 648, 328
    cards3 = [
        (24, 482, "SCIENCE · SPACE FOOD", "MOON-DIRT POTATOES MATCH EARTH YIELDS",
         "Oregon State grows spuds in simulated lunar soil with worm compost.",
         "A 30% vermicompost mix yields as much as Earth soil.", illu_potato),
        (518, 482, "CARIBBEAN · HEALTH", "HAITI'S HOSPITALS ON THE BRINK",
         "4.9 million need health care; only a quarter of facilities fully open.",
         "WHO chief visits Port-au-Prince, pledges $1m in equipment.", illu_haiti),
    ]
    for x, w, kick, head, l1, l2, illu in cards3:
        card(d, x, ry3, w, rh3)
        kicker(d, x + 16, ry3 + 12, kick, TEAL_LT)
        y = headline(d, x + 16, ry3 + 38, head, font(SERIF_B, 30), w - 32, INK, 35)
        y = body(d, x + 16, y + 6, l1, w - 32, size=17)
        body(d, x + 16, y + 2, l2, w - 32, size=17)
        illu(d, x + 16, ry3 + rh3 - 96, w - 32, 80)

    # Footer.
    d.text((24, 990), "Drawn in code · The World in one image",
           font=font(SANS, 13), fill=MUTED)
    src = "Sources: UN News · Reuters · AP · WHO · FCC · Oregon State · MCMC · UNCTAD"
    d.text((W - 24 - d.textlength(src, font=font(SANS, 13)), 990), src,
           font=font(SANS, 13), fill=MUTED)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
