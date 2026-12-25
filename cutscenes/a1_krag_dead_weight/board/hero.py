"""Builds the captain from the finished prologue movie's own pictures, so he looks the same here. Free.

    python3 hero.py    # writes art/HeroBack, HeroSide and HeroFace.png, and bible/characters/CaptainHeist.png

art/heist/ holds the cut-outs: his back (heist shot 11), a fighting stance (shot 9) and a close-up (HeistPair).
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

ART = Path(__file__).resolve().parent / "art"
BIBLE = Path(__file__).resolve().parents[3] / "bible/characters/CaptainHeist.png"
INK, K = (20, 16, 18, 255), 4


def curve(*p):
    t, p = np.linspace(0, 1, 40)[:, None], np.array(p, float)
    return ((1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1] + 3 * (1 - t) * t ** 2 * p[2] + t ** 3 * p[3]).tolist()


def erase(im, points):
    """Clears a polygon from the cut-out."""
    mask = Image.new("L", im.size, 255)
    ImageDraw.Draw(mask).polygon(points, fill=0)
    im.putalpha(Image.fromarray(np.minimum(np.asarray(im.getchannel("A")), np.asarray(mask.filter(ImageFilter.GaussianBlur(1))))))


def cutlass(size, hilt, tip, bend, width):
    """A curved, broad blade with a brass hand guard, drawn at four times the size for smooth ink lines."""
    im = Image.new("RGBA", (size[0] * K, size[1] * K))
    d, h, t = ImageDraw.Draw(im), np.array(hilt, float), np.array(tip, float)
    along, side = t - h, np.array([-(t - h)[1], (t - h)[0]]) / np.hypot(*(t - h))
    at = lambda f, off: h + along * f + side * off
    back = curve(at(0, -width / 2), at(.35, bend - width * .5), at(.7, bend * .9 - width * .5), t)
    edge = curve(t, at(.72, bend + width * .75), at(.35, bend + width * .55), at(0, width / 2))
    ridge = curve(at(0, -width * .1), at(.35, bend - width * .12), at(.7, bend - width * .05), at(.93, bend * .25))
    big = lambda pts: [(x * K, y * K) for x, y in pts]
    d.polygon(big(back + edge), fill=(204, 208, 206, 255))
    d.polygon(big(back + ridge[::-1]), fill=(128, 134, 138, 255))
    d.line(big(ridge), fill=(92, 96, 102, 255), width=int(K * width * .07))
    d.line(big(back + edge + back[:1]), fill=INK, width=int(K * width * .17), joint="curve")
    return im.resize(size, Image.LANCZOS)


def back():
    im = Image.open(ART / "heist/back_cut.png").convert("RGBA")
    im.putalpha(im.getchannel("A").filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(.7)))  # Trims the vault's gold rim light.
    a = np.asarray(im).astype(float)
    a[..., :3] = a[..., :3] * [.93, 1.0, .98] + [0, 3, 2]  # Takes the vault's gold light off him.
    return Image.fromarray(a.clip(0, 255).astype("uint8"))


def side(rear):
    src = Image.open(ART / "heist/side_cut.png").convert("RGBA")
    erase(src, [(228, 550), (243, 558), (300, 664), (146, 664)])
    im = Image.new("RGBA", (760, 1020))
    ox, oy = 40, 60
    k = 650 / 373
    for box, x, y in (((62, 505, 134, 700), 28, 590), ((146, 548, 232, 700), 312, 640)):
        boot = rear.crop(box)
        im.alpha_composite(boot.resize((int(boot.width * k), int(boot.height * k)), Image.LANCZOS), (x, y + oy - 20))
    blade = cutlass(im.size, (ox + 500, oy + 262), (ox + 640, oy - 40), 24, 36)
    im.alpha_composite(blade)
    im.alpha_composite(src, (ox, oy))
    d = ImageDraw.Draw(im)
    guard = curve((ox + 478, oy + 250), (ox + 548, oy + 240), (ox + 562, oy + 330), (ox + 478, oy + 338))
    d.line(guard, fill=INK, width=14, joint="curve")
    d.line(guard, fill=(190, 146, 66, 255), width=8, joint="curve")
    return im


rear = back()
fighter = side(rear)
close = Image.open(ART / "heist/face_cut.png").convert("RGBA")
erase(close, [(326, 505), (420, 505), (420, 690), (372, 690), (372, 600), (326, 540)])
close = ImageEnhance.Brightness(close).enhance(1.12)
for name, im in (("HeroBack", rear), ("HeroSide", fighter), ("HeroFace", close)):
    im.save(ART / f"{name}.png")
sheet = Image.new("RGB", (1680, 900), (206, 208, 200))
for im, h, x in ((rear, 840, 40), (fighter, 850, 440), (close.crop((0, 0, 410, 500)), 800, 1010)):
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    sheet.paste(im, (x, 880 - h), im)
sheet.save(BIBLE)
