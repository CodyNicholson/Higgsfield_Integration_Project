"""Cuts the Emperor and Rachit out of the game's portraits and makes the faces this scene needs. Free.

    python3 faces.py

EmperorShut closes his eyes. EmperorLit opens them, glowing gold, with a hairline crack of light on his brow.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
ART = HERE / "art"
PORTRAITS = HERE.parents[3] / "Blender_Assets_Project/assets/textures/production"


def cut(name, seeds, ink=88, nose=(300, 230)):
    """The backdrop is everything lighter than the ink outline that joins the top or side edges."""
    im = Image.open(PORTRAITS / f"T_Portrait_{name}_HQ.png").convert("RGB")
    a = np.asarray(im).astype(int)
    light = a.max(2) > ink
    light[:9], light[503:], light[:, :9], light[:, 503:] = True, False, False, False
    flood = Image.fromarray((light * 1).astype("uint8")).copy()
    for seed in seeds:
        if flood.getpixel(seed) == 1:
            ImageDraw.floodfill(flood, seed, 2)
    solid = np.asarray(flood) != 2
    solid[:9], solid[503:], solid[:, :9], solid[:, 503:] = False, False, False, False
    keep = Image.fromarray((solid * 1).astype("uint8")).copy()
    ImageDraw.floodfill(keep, nose, 2)
    alpha = Image.fromarray(((np.asarray(keep) == 2) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(.7))
    out = im.convert("RGBA")
    out.putalpha(alpha)
    return out


def heal(im, spots):
    """Fills polygons with the skin around them, then puts a little halftone-free grain back."""
    mask = Image.new("L", im.size)
    for spot in spots:
        ImageDraw.Draw(mask).polygon(spot, fill=255)
    hole = np.asarray(mask) > 0
    a = np.asarray(im.convert("RGB")).astype(float)
    a[hole] = a[np.asarray(mask.filter(ImageFilter.MaxFilter(7))) > 0][~hole[np.asarray(mask.filter(ImageFilter.MaxFilter(7))) > 0]].mean(0)
    for _ in range(1500):
        soft = (np.roll(a, 1, 0) + np.roll(a, -1, 0) + np.roll(a, 1, 1) + np.roll(a, -1, 1)) / 4
        a[hole] = soft[hole]
    out = Image.fromarray(a.clip(0, 255).astype("uint8")).convert("RGBA")
    out.putalpha(im.getchannel("A"))
    return out


def ink(im, marks):
    """Draws at four times the size, so the lines come out smooth. marks: (points, colour, width) or (points, colour)."""
    k = 4
    layer = Image.new("RGBA", (im.width * k, im.height * k))
    d = ImageDraw.Draw(layer)
    for points, colour, *width in marks:
        pts = [(x * k, y * k) for x, y in curve(points)]
        if width:
            d.line(pts, fill=colour, width=int(width[0] * k), joint="curve")
        else:
            d.polygon(pts, fill=colour)
    return Image.alpha_composite(im, layer.resize(im.size, Image.LANCZOS))


def curve(p, steps=10):
    """A smooth line through every point."""
    p = [p[0], *p, p[-1]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(steps):
            t = i / steps
            out.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    return out + [p[-1]]


CORNERS = [(20, 20), (490, 20), (20, 200), (490, 200)]
INK = (28, 14, 20, 255)


def clear(im, corners):
    for corner in corners:
        ImageDraw.Draw(im).polygon(corner, fill=(0, 0, 0, 0))
    return im


def ascendant():
    """Lightning crosses his outline, so he is cut by a rough shape, minus the blue backdrop inside it."""
    im = Image.open(PORTRAITS / "T_Portrait_EmperorAscendant_HQ.png").convert("RGB")
    a = np.asarray(im).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    blue = (b > r + 50) & (b > g + 40) & (b > 90)
    rough = Image.new("L", im.size)
    ImageDraw.Draw(rough).polygon([(140, 160), (150, 95), (185, 50), (250, 26), (330, 30), (440, 30), (458, 60), (420, 110), (432, 150), (400, 178), (424, 205), (392, 225), (400, 258), (352, 270), (338, 300), (392, 306), (452, 326), (500, 392), (503, 503), (9, 503), (9, 350), (62, 306), (112, 310), (160, 330), (168, 280), (150, 215)], fill=255)
    solid = (np.asarray(rough) > 0) & ~blue
    keep = Image.fromarray((solid * 1).astype("uint8")).copy()
    ImageDraw.floodfill(keep, (250, 290), 2)
    out = im.convert("RGBA")
    out.putalpha(Image.fromarray(((np.asarray(keep) == 2) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(.8)))
    return out


def glowing(im, marks, blur=5):
    """Light: the marks drawn soft and wide first, then sharp."""
    halo = ink(Image.new("RGBA", im.size), [(pts, (255, 196, 70, 255), *[w * 3 for w in width]) for pts, _, *width in marks]).filter(ImageFilter.GaussianBlur(blur))
    alpha = im.getchannel("A")
    out = ink(Image.alpha_composite(Image.alpha_composite(im, halo), halo), marks)
    out.putalpha(alpha)
    return out


if __name__ == "__main__":
    emperor = clear(cut("Emperor", CORNERS), [[(0, 280), (60, 400), (30, 408), (0, 420)], [(512, 400), (450, 442), (478, 460), (512, 500)]])
    emperor.save(ART / "Emperor.png")
    ascendant().save(ART / "EmperorAscendant.png")
    bare = heal(emperor, [[(232, 200), (240, 191), (256, 189), (272, 195), (281, 203), (270, 207), (246, 207)], [(320, 202), (328, 194), (342, 191), (354, 197), (356, 204), (344, 208), (326, 208)]])
    lids = [([(234, 200), (246, 206), (262, 208), (280, 204)], INK, 2.6), ([(321, 204), (334, 208), (346, 207), (355, 202)], INK, 2.6), ([(238, 193), (254, 189), (272, 194)], (150, 100, 80, 255), 1.4), ([(326, 195), (341, 192), (353, 197)], (150, 100, 80, 255), 1.4)]
    ink(bare, lids).save(ART / "EmperorShut.png")
    lit = [([(238, 201), (248, 194), (262, 195), (276, 203), (260, 205), (246, 205)], (255, 246, 200, 255)), ([(324, 203), (334, 196), (346, 197), (353, 202), (342, 206), (330, 206)], (255, 246, 200, 255)),
           ([(322, 150), (315, 160), (319, 168), (310, 177)], (255, 246, 200, 255), 1.6), ([(319, 168), (328, 176)], (255, 246, 200, 255), 1.2)]
    glowing(emperor, lit).save(ART / "EmperorLit.png")
    rachit = clear(cut("Rachit", CORNERS, 62, (230, 250)), [[(0, 440), (28, 470), (50, 512), (0, 512)]])
    red, dark, gold = (134, 24, 30, 255), (92, 14, 22, 255), (214, 160, 56, 255)
    ink(rachit, [([(168, 344), (268, 340), (290, 420), (262, 512), (150, 512), (150, 400)], (122, 72, 48, 255)), ([(196, 392), (262, 372), (272, 440), (258, 512), (186, 512)], (232, 226, 214, 255)),
                 ([(160, 322), (172, 342), (192, 360), (216, 370), (242, 366), (262, 350), (276, 326), (262, 318), (220, 336), (180, 322)], (24, 18, 18, 255)),
                 ([(150, 380), (178, 372), (214, 440), (222, 512), (120, 512), (118, 420)], red), ([(178, 372), (214, 440), (222, 512)], gold, 6), ([(178, 372), (214, 440), (222, 512)], INK, 1.5), ([(272, 370), (258, 430), (246, 512), (300, 512), (310, 400)], red),
                 ([(272, 370), (258, 430), (246, 512)], gold, 6), ([(208, 398), (224, 420), (236, 396)], INK, 2)]).save(ART / "RachitStop.png")
