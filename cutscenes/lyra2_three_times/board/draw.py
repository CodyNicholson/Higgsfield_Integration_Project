"""Builds storyboard panels (shot_NN_start.png / _end.png), clean layout refs (shot_NN_ref.png),
and Juno's dialogue-box portrait (art/JunoBox.png) from the approved Unity 3D plates. 100% free.

    python3 draw.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
PLATES = HERE / "plates"
ART = HERE / "art"
MODELS = HERE.parents[2] / "bible" / "models"
PORTRAITS = HERE.parents[3] / "Blender_Assets_Project" / "assets" / "textures" / "production"

W, H = 1280, 720
CROP_TOP, CROP_BOT = 100, 568  # Exact clean scene band: excludes top letterbox, SKIP button, and bottom dialogue bar.

# Mapping: Higgsfield shot id (1..13) -> (start plate, end plate, ref plate or None if editing an earlier still)
SHOTS = {
    1:  ("shot_00_15.png", "shot_00_95.png", "shot_00_55.png"),
    2:  ("shot_01_15.png", "shot_01_95.png", "shot_01_55.png"),
    3:  ("shot_02_15.png", "shot_02_95.png", "shot_02_55.png"),
    4:  ("shot_03_55.png", "shot_04_95.png", "shot_04_55.png"),
    5:  ("shot_06_15.png", "shot_06_95.png", None),             # edits shot_02 still
    6:  ("shot_07_15.png", "shot_07_95.png", "shot_07_55.png"),
    7:  ("shot_08_55.png", "shot_09_95.png", "shot_09_55.png"),
    8:  ("shot_10_15.png", "shot_10_95.png", None),             # edits shot_06 still
    9:  ("shot_11_55.png", "shot_12_55.png", "shot_12_55.png"),
    10: ("shot_13_15.png", "shot_13_95.png", "shot_13_55.png"),
    11: ("shot_14_15.png", "shot_14_95.png", "shot_14_15.png"),
    12: ("shot_15_15.png", "shot_15_55.png", None),             # edits shot_01 still (clean sky, no drawn lightning!)
    13: ("shot_16_15.png", "shot_16_95.png", "shot_16_55.png"),
}

# Which character reference inset(s) go on the rough layout _ref.png (never adds text!).
REF_INSETS = {
    2:  [("lyra_portrait", "tl")],
    4:  [("lyra_portrait", "tl")],
    6:  [("lyra_portrait", "tl")],
    7:  [("juno_front", "tr")],
    10: [("lyra_portrait", "tl"), ("juno_front", "tr")],
}


def clean_frame(plate_name):
    """Crops out Unity UI/letterbox and expands the full-width 1280x468 scene seamlessly to 1280x720."""
    src = Image.open(PLATES / plate_name).convert("RGB").crop((0, CROP_TOP, W, CROP_BOT))
    band_h = CROP_BOT - CROP_TOP  # 468
    pad_top = (H - band_h) // 2   # 126
    pad_bot = H - band_h - pad_top

    canvas = Image.new("RGB", (W, H))
    top_strip = src.crop((0, 0, W, 24)).resize((W, pad_top + 12), Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(10))
    bot_strip = src.crop((0, band_h - 24, W, band_h)).resize((W, pad_bot + 12), Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(10))
    canvas.paste(top_strip, (0, 0))
    canvas.paste(bot_strip, (0, pad_top + band_h - 12))
    canvas.paste(src, (0, pad_top))

    # Blend the top and bottom seams softly over a wide band so the storyboard panels look seamless.
    blur = canvas.filter(ImageFilter.GaussianBlur(14))
    mask = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(mask)
    d.rectangle((0, 0, W, pad_top + 18), fill=255)
    d.rectangle((0, pad_top + band_h - 18, W, H), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(22))
    return Image.composite(blur, canvas, mask)


def make_inset(kind, size=210):
    if kind == "lyra_portrait":
        im = Image.open(PORTRAITS / "T_Portrait_LyraTempest_HQ.png").convert("RGBA")
        # Crop slightly inside its black border so it sits cleanly inside our thin gold collage box.
        w, h = im.size
        im = im.crop((14, 14, w - 14, h - 14)).resize((size, size), Image.Resampling.LANCZOS)
    elif kind == "juno_front":
        full = Image.open(MODELS / "JunoTack_front.png").convert("RGBA")
        fw, fh = full.size
        # Tight head-and-upper-torso crop showing bandana, curls, harness, rope sling, forearm wraps.
        crop = full.crop((int(fw * 0.14), int(fh * 0.02), int(fw * 0.86), int(fh * 0.74)))
        bg = Image.new("RGBA", crop.size, (40, 48, 72, 255))
        bg.alpha_composite(crop)
        im = bg.resize((size, size), Image.Resampling.LANCZOS)
    else:
        raise ValueError(kind)

    framed = Image.new("RGBA", (size + 8, size + 8), (242, 177, 52, 255))
    framed.paste(im, (4, 4))
    return framed


def make_juno_box():
    """Creates a clean 512x512 comic-framed Juno Tack dialogue portrait on a muted storm backdrop."""
    ART.mkdir(parents=True, exist_ok=True)
    full = Image.open(MODELS / "JunoTack_front.png").convert("RGBA")
    fw, fh = full.size
    crop = full.crop((int(fw * 0.24), int(fh * 0.03), int(fw * 0.76), int(fh * 0.55)))
    size = 512
    # Vertical storm gradient background matching other game portraits
    bg = Image.new("RGBA", (size, size))
    dr = ImageDraw.Draw(bg)
    for y in range(size):
        k = y / (size - 1)
        r = int(42 + 24 * k)
        g = int(58 + 26 * k)
        b = int(96 + 22 * k)
        dr.line((0, y, size, y), fill=(r, g, b, 255))
    # Subtle soft radial glow behind Juno
    glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((70, 60, 442, 432), fill=(116, 152, 188, 95))
    glow = glow.filter(ImageFilter.GaussianBlur(42))
    bg.alpha_composite(glow)
    face = crop.resize((size - 24, size - 24), Image.Resampling.LANCZOS)
    bg.alpha_composite(face, (12, 24))
    # Clean dark navy comic frame
    ImageDraw.Draw(bg).rectangle((0, 0, size - 1, size - 1), outline=(14, 18, 34, 255), width=14)
    out = ART / "JunoBox.png"
    bg.convert("RGB").save(out)
    print(f"Wrote {out.relative_to(HERE.parent)}")


def main():
    make_juno_box()
    for sid, (p_start, p_end, p_ref) in SHOTS.items():
        s_img = clean_frame(p_start)
        e_img = clean_frame(p_end)
        s_img.save(HERE / f"shot_{sid:02d}_start.png")
        e_img.save(HERE / f"shot_{sid:02d}_end.png")
        if p_ref:
            r_img = clean_frame(p_ref).convert("RGBA")
            for kind, corner in REF_INSETS.get(sid, []):
                inset = make_inset(kind, 196)
                iw, ih = inset.size
                x = 20 if "l" in corner else W - iw - 20
                y = 20 if "t" in corner else H - ih - 20
                r_img.alpha_composite(inset, (x, y))
            r_img.convert("RGB").save(HERE / f"shot_{sid:02d}_ref.png")
        print(f"Shot {sid:02d}: start={p_start}, end={p_end}, ref={p_ref or 'edit earlier still'}")


if __name__ == "__main__":
    main()
