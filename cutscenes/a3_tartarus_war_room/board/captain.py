"""Makes art/HeroLeft.png: the captain turned to the left, from the finished prologue movie (heist shot 8, one second in). Free.

    python3 captain.py

He was not mirrored, so his strap and headband knot stay on the correct sides. The movie frame has a lantern beside him and an
open mouth, so this takes the orange off his coat and closes the mouth.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ART = Path(__file__).resolve().parent / "art"
im = Image.open(ART / "heist/face_left_cut.png").convert("RGBA")
a = np.asarray(im).astype(float)
rgb = a[..., :3]

# Lantern light turned one side of his coat tan. Put it back to navy.
light = rgb.mean(2)
mask = Image.new("L", im.size)
ImageDraw.Draw(mask).polygon([(384, 545), (402, 490), (430, 436), (466, 418), (512, 440), (580, 452), (662, 515), (662, 682), (330, 682), (352, 630)], fill=255)
soft = np.asarray(mask.filter(ImageFilter.GaussianBlur(3))).astype(float)[..., None] / 255
navy = np.stack([light * .40 + 4, light * .46 + 6, light * .58 + 10], 2)
a[..., :3] = rgb * (1 - soft) + navy * soft
a[:, :14, 3] = 0  # a sliver of the guard's chair
im = Image.fromarray(a.clip(0, 255).astype("uint8"))

# Close the mouth: skin over it, then one firm line and the shadow under the lower lip.
skin = Image.new("RGBA", im.size)
d = ImageDraw.Draw(skin)
d.polygon([(224, 468), (262, 458), (320, 478), (318, 505), (270, 512), (226, 494)], fill=(203, 142, 104, 255))
im.alpha_composite(skin.filter(ImageFilter.GaussianBlur(5)))
d = ImageDraw.Draw(im)
d.line([(232, 484), (258, 481), (284, 487), (312, 493)], fill=(52, 26, 24, 255), width=4, joint="curve")
d.line([(250, 503), (272, 507), (292, 506)], fill=(150, 92, 68, 255), width=4, joint="curve")
im.save(ART / "HeroLeft.png")

# His old pirate hat, for the map table: cut from his portrait, without the head under it.
hat = Image.open(ART / "CassianPirate.png").convert("RGBA").crop((40, 0, 470, 215))
keep = Image.new("L", hat.size)
ImageDraw.Draw(keep).polygon([(0, 215), (0, 0), (430, 0), (430, 160), (372, 184), (330, 158), (300, 140), (240, 134), (190, 146), (150, 168), (112, 186), (66, 215)], fill=255)
hat.putalpha(Image.fromarray(np.minimum(np.asarray(hat.getchannel("A")), np.asarray(keep.filter(ImageFilter.GaussianBlur(1))))))
hat.save(ART / "Hat.png")
