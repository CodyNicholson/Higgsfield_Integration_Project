"""Free repairs to the look-test stills. Reads the untouched takes, writes shot_03.png, and board/shot_02_fix.png and
board/shot_05_fix.png with the captain from the prologue movie.

    python3 repair.py <folder with cap_cut.png and k2_cut.png>   # cut-outs of the captain (take 5) and Krag (take 2)
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE, CUTS = Path(__file__).resolve().parent, Path(sys.argv[1])
INK = (22, 18, 18)
BOARD = HERE.parent / "board"
HERO = {"HeroBack": (180, 66, 373), "HeroSide": (435, 145, 650)}  # As in board/draw.py.


def place(im, name, x, y, metre):
    """Adds the prologue captain with his eyes at (x, y)."""
    ex, ey, m = HERO[name]
    man, k = Image.open(BOARD / f"art/{name}.png").convert("RGBA"), metre / m
    man = man.resize((round(man.width * k), round(man.height * k)), Image.LANCZOS)
    im.paste(man, (round(x - ex * k), round(y - ey * k)), man)


def poly_mask(size, points, blur=0, k=4):
    m = Image.new("L", (size[0] * k, size[1] * k))
    ImageDraw.Draw(m).polygon([(x * k, y * k) for x, y in points], fill=255)
    return m.resize(size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))


def shot_03():
    """Paint out the stray armour at the lower left with the blurred background beside it."""
    im = Image.open(HERE / "shot_03_take1.png").convert("RGB")
    a = np.asarray(im).astype(float)
    fill = a.copy()
    rows = a[:, 299:329].mean(axis=1)
    rows = np.stack([np.convolve(np.pad(rows[:, c], 2, "edge"), np.ones(5) / 5, "valid") for c in range(3)], 1)
    fill[:, :330] = rows[:, None]
    grain = np.random.default_rng(1).normal(0, 1.2, a.shape[:2])[..., None]
    mask = poly_mask(im.size, [(-20, 440), (40, 440), (110, 500), (250, 625), (308, 670), (308, 800), (-20, 800)], 5)
    Image.composite(Image.fromarray((fill + grain).clip(0, 255).astype("uint8")), im, mask).save(HERE / "shot_03.png")


def shot_05():
    """Give Krag the correct eye patch and a closed mouth, and make the captain a head shorter than him, not half his size."""
    im = Image.open(HERE / "shot_05_reject1.png").convert("RGB")
    head = Image.open(CUTS / "k2_cut.png").convert("RGBA")
    keep = poly_mask(head.size, [(180, 30), (285, 30), (285, 90), (268, 135), (256, 180), (228, 206), (202, 206), (185, 180), (178, 135), (180, 90)], .8)
    head.putalpha(Image.fromarray((np.asarray(head.getchannel("A")).astype(float) * np.asarray(keep) / 255).astype("uint8")))
    k = 1.17
    head = head.resize((int(head.width * k), int(head.height * k)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    im.paste(head, (int(920 - 229 * k), int(200 - 40 * k)), head)
    clean = im.copy()
    clean.paste(im.crop((577, 300, 742, 660)), (422, 300))
    clean.paste(im.crop((587, 300, 767, 448)).transpose(Image.FLIP_LEFT_RIGHT), (407, 300))  # Mirrored sky, so its right edge meets the real one.
    hole = np.maximum.reduce([np.asarray(poly_mask(im.size, [(412, 430), (572, 430), (572, 655), (436, 655), (428, 600), (412, 500)], 2)),
                      np.asarray(poly_mask(im.size, [(418, 318), (592, 318), (592, 447), (420, 447)], 5)),
                      np.asarray(poly_mask(im.size, [(470, 340), (566, 340), (566, 640), (470, 640)], 9))])
    im = Image.composite(clean, im, Image.fromarray(hole))
    shade = Image.new("L", im.size)
    ImageDraw.Draw(shade).ellipse((345, 618, 590, 652), fill=120)
    im.paste((14, 10, 12), (0, 0), shade.filter(ImageFilter.GaussianBlur(7)))
    place(im, "HeroSide", 455, 318, 262)
    im.save(BOARD / "shot_05_fix.png")


def bezier(p, n=40):
    t = np.linspace(0, 1, n)[:, None]
    p = np.array(p, float)
    return ((1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1] + 3 * (1 - t) * t ** 2 * p[2] + t ** 3 * p[3]).tolist()


def shot_02():
    """Swap the captain for the one from the prologue movie, holding shot 5's kind of cutlass."""
    im = Image.open(HERE / "shot_02_take1.png").convert("RGB")
    take, a = im.copy(), np.asarray(im).astype(float)
    slope, strip = .047, []  # The rail rises gently to the right, so the bare strip at the left edge is slid along it.
    for x in range(14, 54):
        strip.append(np.roll(a[:, x], int(round(slope * (x - 14))), axis=0))
    strip, grain = np.mean(strip, axis=0), np.random.default_rng(2)
    fill = a.copy()
    for x in range(14, 560):
        fill[:, x] = strip[np.minimum(np.arange(a.shape[0]) + int(round(slope * (x - 14))), a.shape[0] - 1)] + grain.normal(0, 2, (a.shape[0], 1))
    bare = Image.fromarray(fill.clip(0, 255).astype("uint8"))
    im = Image.composite(bare, im, poly_mask(im.size, [(30, 170), (240, 170), (470, 170), (470, 285), (549, 285), (549, 680), (420, 790), (30, 790)], 3))
    place(im, "HeroBack", 296, 214, 466)
    k, dx = 4, -104
    layer = Image.new("RGBA", (im.width * k, im.height * k))
    d = ImageDraw.Draw(layer)
    back = bezier([(506, 585), (497, 490), (482, 400), (478, 300)])
    edge = bezier([(478, 300), (508, 385), (523, 490), (522, 585)])
    ridge = bezier([(511, 585), (505, 490), (492, 400), (482, 325)])
    up = lambda pts: [((x + dx) * k, y * k) for x, y in pts]
    d.polygon(up(back + edge), fill=(206, 208, 206, 255))
    d.polygon(up(back + ridge[::-1]), fill=(128, 132, 136, 255))
    d.line(up(ridge), fill=(96, 98, 104, 255), width=4)
    d.line(up(back + edge + back[:1]), fill=INK + (255,), width=13, joint="curve")
    layer = layer.resize(im.size, Image.LANCZOS)
    im.paste(layer, (0, 0), layer)
    glove = [(499, 577), (527, 574), (533, 589), (541, 598), (543, 612), (538, 634), (530, 641), (528, 662), (512, 662), (508, 641), (482, 630), (474, 622), (492, 600)]
    im.paste(take, (dx, 0), poly_mask(im.size, glove, .8))
    im.save(BOARD / "shot_02_fix.png")


def fill_deck(take, man):
    """The take with the captain painted out, by carrying the rail and planks across the gap."""
    a, gone = np.asarray(take).astype(float), np.asarray(man.filter(ImageFilter.MaxFilter(17))) > 20
    gone[740:, 260:520] = True
    h, w = gone.shape
    out, rng = a.copy(), np.random.default_rng(3)
    for y, x in zip(*np.nonzero(gone)):
        rail = 372 - .047 * x  # Above the rail's foot, lines are nearly level. On the deck, they follow the planks.
        slope = -.047 if y < rail + 200 else -.24
        ends = []
        for step in (-1, 1):
            n = x
            while 0 <= n < w and gone[min(h - 1, max(0, int(round(y + slope * (n - x))))), n]:
                n += step
            if 0 <= n < w:
                ends.append((abs(n - x), a[min(h - 1, max(0, int(round(y + slope * (n - x))))), n]))
        if ends:
            total = sum(1 / d for d, _ in ends)
            out[y, x] = sum(c / d for d, c in ends) / total + rng.normal(0, 1.5)
    return Image.fromarray(out.clip(0, 255).astype("uint8"))


def shot_02_back():
    """The new take turned the captain to face us. Take him out and put his back view in, with the take's own hand and cutlass."""
    take = Image.open(HERE / "shot_02_reject1.png").convert("RGB")
    man = Image.open(BOARD / "art/shot_02_man.png")
    deck = BOARD / "art/shot_02_deck.png"  # The slow part, so it is kept. Delete it to fill the deck again.
    if not deck.exists():
        fill_deck(take, man).save(deck)
    im = Image.open(deck).convert("RGB")
    place(im, "HeroBack", 385, 205, 500)
    dx, dy = 7, 205
    guard = np.asarray(poly_mask(im.size, [(515, 388), (524, 385), (536, 407), (543, 425), (533, 454), (504, 466), (499, 461), (519, 447), (525, 425), (522, 412), (512, 402)], .6)) / 255
    px = np.asarray(take).astype(float)
    grey = np.ptp(px, axis=2) < 45  # Steel only, not his fingers.
    brass = (px.mean(axis=2)[..., None] * [1.3, 1.0, .46]).clip(0, 255)
    take = Image.fromarray((px + (brass - px) * (guard * grey)[..., None]).astype("uint8"))
    hand = Image.new("L", im.size)
    ImageDraw.Draw(hand).polygon([(478, 378), (500, 368), (518, 385), (575, 176), (596, 176), (596, 270), (545, 440), (520, 468), (483, 470), (483, 430), (478, 425)], fill=255)
    hand = Image.fromarray(np.minimum(np.asarray(hand), np.asarray(man)))
    old = [(478, 594), (524, 592), (526, 572), (540, 572), (540, 690), (476, 690)]  # His first glove, behind the new one: cover it with deck.
    im.paste(im.crop((544, 551, 610, 673)), (476, 570), poly_mask(im.size, old, 1).crop((476, 570, 542, 692)))
    im.paste(take, (dx, dy), hand)
    im.save(HERE / "shot_02.png")


shot_02(), shot_02_back(), shot_03(), shot_05()
