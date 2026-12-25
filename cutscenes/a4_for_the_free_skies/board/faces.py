"""Cuts Ria and Lyra out of the game's portraits and gives them the serious faces this scene needs. Free.

    python3 faces.py

Ria's portrait has a wide grin. RiaSet closes her mouth, RiaLooks turns her eyes to the guns,
RiaHit adds a cut and soot.
LyraShock parts Lyra's lips. Everything else is the portrait, pixel for pixel.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
ART = HERE / "art"
PORTRAITS = HERE.parents[3] / "Blender_Assets_Project/assets/textures/production"


def framed(name, face):
    """The new face over the portrait's own backdrop, for the dialogue box."""
    out = Image.open(PORTRAITS / f"T_Portrait_{name}_HQ.png").convert("RGBA")
    out.alpha_composite(face)
    return out


def cut(name, gaps=()):
    """The backdrop is everything lighter than the ink outline that joins the top or side edges."""
    im = Image.open(PORTRAITS / f"T_Portrait_{name}_HQ.png").convert("RGB")
    a = np.asarray(im).astype(int)
    light = a.max(2) > 88
    light[:9], light[503:], light[:, :9], light[:, 503:] = True, False, False, False
    flood = Image.fromarray((light * 1).astype("uint8")).copy()
    for seed in [(20, 20), (490, 20), (20, 200), (490, 200), *gaps]:
        if flood.getpixel(seed) == 1:
            ImageDraw.floodfill(flood, seed, 2)
    solid = np.asarray(flood) != 2
    solid[:9], solid[503:], solid[:, :9], solid[:, 503:] = False, False, False, False
    keep = Image.fromarray((solid * 1).astype("uint8")).copy()
    ImageDraw.floodfill(keep, (300, 230), 2)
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


INK, LIP, SHADE = (28, 14, 20, 255), (160, 78, 52, 255), (150, 78, 48, 150)

if __name__ == "__main__":
    ria, lyra = cut("CaptainRia"), cut("Lyra")
    ImageDraw.Draw(lyra).polygon([(352, 503), (352, 420), (366, 380), (360, 330), (372, 250), (380, 150), (512, 150), (512, 503)], fill=(0, 0, 0, 0))  # her lyre
    bare = heal(ria, [[(240, 284), (252, 277), (262, 288), (300, 290), (328, 288), (337, 277), (344, 288), (336, 302), (326, 330), (308, 338), (284, 336), (258, 318), (241, 304)]])
    ink(bare, [([(271, 306), (286, 302), (301, 304), (314, 301), (324, 303), (314, 309), (300, 311), (284, 310)], LIP), ([(280, 317), (298, 321), (314, 317)], SHADE, 3),
               ([(268, 307), (286, 306), (302, 308), (316, 305), (326, 304)], INK, 2.6)]).save(ART / "RiaSet.png")
    mouth = [([(271, 306), (286, 302), (301, 304), (314, 301), (324, 303), (314, 309), (300, 311), (284, 310)], LIP), ([(280, 317), (298, 321), (314, 317)], SHADE, 3),
             ([(268, 308), (286, 306), (302, 308), (316, 305), (327, 305)], INK, 2.8)]
    eyes = []
    for x, y in ((265, 221), (338, 222)):  # her eyes cut to the left, at the guns
        eyes += [([(x - 10, y - 5), (x + 9, y - 6), (x + 10, y + 5), (x - 6, y + 8)], (238, 230, 218, 255)), ([(x - 14, y - 6), (x - 7, y - 9), (x - 1, y - 4), (x - 2, y + 5), (x - 9, y + 8), (x - 15, y + 3), (x - 14, y - 6)], (60, 34, 24, 255)),
                 ([(x - 11, y - 4), (x - 8, y - 4)], (250, 245, 235, 255), 3), ([(x - 20, y - 2), (x - 9, y - 10), (x + 4, y - 10), (x + 15, y - 4)], INK, 3)]
    ink(bare, mouth + eyes).save(ART / "RiaLooks.png")
    hurt = [([(222, 176), (232, 186), (229, 197)], (150, 24, 28, 255), 4), ([(229, 196), (224, 214), (226, 236), (221, 258)], (150, 24, 28, 255), 3)]
    soot = Image.new("RGBA", bare.size)
    for x, y, r in ((222, 268, 15), (244, 275, 10), (330, 258, 9), (290, 160, 12), (190, 330, 12), (300, 345, 10)):
        ImageDraw.Draw(soot).ellipse((x - r, y - r * .6, x + r, y + r * .6), fill=(40, 24, 24, 150))
    soot = soot.filter(ImageFilter.GaussianBlur(3))
    dirty = Image.alpha_composite(bare, soot)
    dirty.putalpha(bare.getchannel("A"))
    hit = ink(dirty, mouth + hurt)
    hit.save(ART / "RiaHit.png")
    framed("CaptainRia", hit).save(ART / "RiaBox.png")
    calm = heal(lyra, [[(273, 283), (290, 280), (314, 281), (334, 285), (337, 295), (328, 308), (308, 314), (290, 306), (274, 294)], [(242, 204), (246, 192), (264, 180), (288, 184), (306, 196), (304, 204), (286, 196), (262, 196)], [(322, 204), (326, 192), (342, 184), (357, 188), (360, 202), (344, 198)]])
    shock = ink(calm, [([(282, 295), (297, 288), (306, 290), (315, 287), (329, 294), (321, 305), (307, 309), (292, 306)], (158, 80, 66, 255)),
               ([(286, 296), (298, 293), (307, 294), (316, 292), (326, 295), (318, 300), (306, 302), (294, 300)], (48, 16, 24, 255)),
               ([(280, 298), (287, 294), (298, 293), (307, 294), (316, 292), (326, 294), (331, 298)], INK, 2), ([(298, 312), (307, 314), (316, 311)], INK, 1.8),
               ([(248, 203), (262, 197), (280, 190), (297, 182), (301, 187), (286, 197), (266, 202)], (52, 28, 26, 255)), ([(325, 186), (330, 183), (344, 191), (358, 202), (345, 199), (332, 193)], (52, 28, 26, 255))])
    shock.save(ART / "LyraShock.png")
    framed("Lyra", shock).save(ART / "LyraBox.png")
