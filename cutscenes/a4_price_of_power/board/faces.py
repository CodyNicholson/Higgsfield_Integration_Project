"""Makes art/CassianUnleashed.png and art/CassianSlips.png from the game's portraits. Free.

    python3 faces.py

His two portraits share one pose, so they line up pixel for pixel. CassianSlips is the wild hair and burnt scar of the
second with the tired eyes and closed mouth of the first, for the moment his anger drops.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
ART = HERE / "art"
SOURCE = HERE.parents[3] / "Blender_Assets_Project/assets/textures/production/T_Portrait_CassianUnleashed_HQ.png"

im = Image.open(SOURCE).convert("RGB")
a = np.asarray(im).astype(int)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
# The backdrop: teal blue, its darker dots, the gold lines and the pale sparks, but only where it is joined to the edge.
back = (b > r + 28) & (g > r + 8) & (b - g < 78) & (a.max(2) < 200)
gold = (r > b + 40) & (r > 120)
spark = (g > r + 25) & (b > 150) & (g > 140)
grow = lambda m, n: np.asarray(Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.MaxFilter(n))) > 0
shrink = lambda m, n: ~grow(~m, n)
open_ = shrink(grow(back, 3), 3) | gold | spark
body = Image.new("L", im.size)  # never cut inside his face, collar or coat
ImageDraw.Draw(body).polygon([(150, 250), (150, 190), (165, 120), (210, 70), (280, 50), (340, 60), (372, 110), (372, 200), (352, 260), (392, 320), (362, 372), (430, 380), (478, 402), (497, 470), (497, 504), (8, 504), (8, 392), (60, 366), (140, 346), (152, 330)], fill=255)
open_ &= ~(np.asarray(body) > 0)
open_[:9], open_[503:], open_[:, :9], open_[:, 502:] = True, True, True, True
flood = Image.fromarray((open_ * 1).astype("uint8")).copy()
for y, x in [(0, 0), *np.argwhere(open_ & back)[::7]]:  # the outside, then each gap between the strands of hair
    if flood.getpixel((int(x), int(y))) == 1:
        before = np.asarray(flood) == 2
        ImageDraw.floodfill(flood, (int(x), int(y)), 2)
        new = (np.asarray(flood) == 2) & ~before
        if (new & back).sum() < 25:
            flood = Image.fromarray(np.where(new, 0, np.asarray(flood)).astype("uint8")).copy()
solid = grow(shrink(np.asarray(flood) != 2, 3), 3)
keep = Image.fromarray((solid * 1).astype("uint8")).copy()  # only the piece his nose is on
ImageDraw.floodfill(keep, (310, 240), 2)
alpha = Image.fromarray(((np.asarray(keep) == 2) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(.7))
wild = im.convert("RGBA")
wild.putalpha(alpha)
wild.save(ART / "CassianUnleashed.png")

calm = Image.open(ART / "CassianAdmiral.png").convert("RGBA")
mask = Image.new("L", im.size)
d = ImageDraw.Draw(mask)
d.polygon([(226, 172), (250, 158), (300, 150), (350, 158), (358, 190), (352, 214), (300, 216), (262, 214), (230, 206)], fill=255)  # eyes and brows
d.polygon([(262, 256), (300, 244), (334, 252), (346, 280), (340, 322), (300, 338), (258, 322), (248, 290)], fill=255)  # mouth and beard
slips = wild.copy()
slips.paste(calm, (0, 0), mask.filter(ImageFilter.GaussianBlur(3)))
slips.putalpha(alpha)
slips.save(ART / "CassianSlips.png")
