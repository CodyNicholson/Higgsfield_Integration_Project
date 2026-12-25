"""Draws this cutscene's storyboard panels: board/shot_NN_start.png and shot_NN_end.png. Free; uses the game's
portraits, with bodies from its 3D models (bible/models/, made by tools/model_refs.py). The First Mate is the exception: he is the
back view from the finished heist movie (art/HeroBack.png, made by a1_krag_dead_weight/board/hero.py)."""

import base64
import math
import random
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
INK, W, H = "#141d36", 1280, 720
MODELS = HERE.parents[2] / "bible/models"
BODIES = ("CassianPirate_front", "Mirren_front", "Tobin_front")
COAT = {"CassianPirate": "#7d1f33", "Mirren": "#7a4a2b", "Tobin": "#22335c", "Morrow": "#1f6b3c", "Odessa": "#6d6244"}


def shape(d, fill, w=5):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def line(d, colour=INK, w=5):
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def limb(d, colour, w):
    return line(d, INK, w + 9) + line(d, colour, w)


def puffs(circles, fill, shade=None):
    out = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="9"/>' for x, y, r in circles)
    out += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>' for x, y, r in circles)
    if shade:
        out += "".join(f'<circle cx="{x + r * .18}" cy="{y + r * .22}" r="{r * .72}" fill="{shade}"/>' for x, y, r in circles)
    return out


def cloud(x, y, s, fill="#ffe3bd", shade="#f7c6a0"):
    return puffs([(x - 70 * s, y + 10 * s, 38 * s), (x, y - 14 * s, 56 * s), (x + 72 * s, y + 8 * s, 42 * s), (x + 20 * s, y + 24 * s, 44 * s)], fill, shade)


def sky(horizon=330):
    out = f'<rect width="{W}" height="{H}" fill="url(#sky)"/><circle cx="90" cy="{horizon - 70}" r="230" fill="url(#sun)"/>'
    for i, x in enumerate(range(-40, 1400, 150)):
        out += f'<ellipse cx="{x}" cy="{horizon + 25 + 14 * (i % 3)}" rx="150" ry="34" fill="#f8c3ab"/>'
    return out + f'<rect y="{horizon + 40}" width="{W}" height="{H}" fill="#f3a898"/>'


def body(model, x, feet, size, top=440):
    """A 3D model from `top` (in its own 1100x1200 picture) down to its boots. The clip leaves its arms out; ours hold the cups."""
    s = 1.2 * size / 737
    clip = f"{model}_{x}_{feet}"
    return (f'<clipPath id="{clip}"><path d="M400 {top} H700 V640 L765 760 V1200 H335 V760 L400 640Z"/></clipPath>'
            f'<g transform="translate({x - 550 * s * 1.35} {feet - 1177 * s}) scale({s * 1.35} {s})"><g clip-path="url(#{clip})"><use href="#{model}"/></g></g>')


# Tobin's portrait shows only the sweater; his model wears a navy greatcoat open over it.
GREATCOAT = shape("M-8 516 L-6 442 Q50 388 140 350 Q156 362 160 384 L150 516Z", "#22335c") + shape("M494 516 L484 466 Q440 402 354 366 Q338 374 336 396 L352 516Z", "#22335c")


def person(name, x, feet, size, flip=False, arm="", mouth=""):
    """Portrait head and shoulders on the 3D model's body. `size` is the portrait's height."""
    extra = mouth + (GREATCOAT if name == "Tobin" else "")
    return body(f"{name}_front", x, feet, size) + face(name, x - size / 2, feet - 2.15 * size, size, flip, extra) + arm


def face(name, x, y, size, flip=False, extra=""):
    turn = f"translate({x + size} {y}) scale({-size / 512} {size / 512})" if flip else f"translate({x} {y}) scale({size / 512})"
    return f'<g transform="{turn}"><use href="#{name}"/>{extra}</g>'


def first_mate(x, feet, height, arm="low"):
    """The player's captain, only ever seen from behind. In his picture, his right hand is at (267, 383)."""
    s = height / 690
    out = ""
    if arm == "up":  # Hide the arm that hangs down, and draw one raised against the blast.
        out = '<clipPath id="no_arm"><path d="M-10 -10 H310 V150 H246 L240 300 L252 385 L262 470 L310 720 H-10Z"/></clipPath><g clip-path="url(#no_arm)"><use href="#HeroBack"/></g>'
        out += limb("M302 112 L282 34", "#d99a75", 26) + limb("M236 152 L306 118", "#1f2a3c", 44) + limb("M286 46 L280 16", "#3f3327", 32)
    else:
        out = '<use href="#HeroBack"/>' + tankard(284, 384, 1.25)
    return f'<g transform="translate({x - 150 * s} {feet - 695 * s}) scale({s})">{out}</g>'


def tankard(x, y, s=1.0, turn=0):
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({s})">' + line("M24 -14 q26 16 0 34", INK, 14) + line("M24 -14 q26 16 0 34", "#aeb6c2", 6)
            + shape("M-24 -28 L24 -28 L28 30 L-28 30Z", "#aeb6c2") + shape("M-26 -34 q13 -16 26 -4 q14 -14 26 4 l0 8 l-52 0Z", "#fff4da", 4) + "</g>")


def wheel(x, y, r):
    spokes = "".join(line(f"M{x} {y} L{x + 1.28 * r * math.cos(a)} {y + 1.28 * r * math.sin(a)}", "#6b4425", 9) for a in [i * math.pi / 4 + .2 for i in range(8)])
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="24"/>{spokes}'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#9a6536" stroke-width="13"/><circle cx="{x}" cy="{y}" r="{r * .2}" fill="#d9a441" stroke="{INK}" stroke-width="5"/>')


def lantern(x, y):
    return line(f"M{x} {y} L{x} {y + 120}", INK, 9) + f'<circle cx="{x}" cy="{y}" r="44" fill="#ffd873" opacity=".45"/>' + shape(f"M{x - 13} {y - 16} h26 l5 34 h-36Z", "#ffcf4d")


def pennant(x, y, wind, s=1.0):
    d = "M0 0 C60 -34 110 34 190 -8 L176 22 L196 48 C116 84 62 20 0 52Z" if wind else "M0 0 C14 60 -8 120 10 190 L-14 172 L-40 196 C-54 120 -36 60 -48 0Z"
    return line(f"M{x} {y - 40} L{x} {y + 60 * s}", INK, 9) + f'<g transform="translate({x} {y}) scale({s})">{shape(d, "#c4202c")}</g>'


def blast(x, y, r, seed=1):
    rng = random.Random(seed)
    def star(k, n, jag, fill):
        pts = []
        for i in range(2 * n):
            rad = r * k * (1 if i % 2 else jag) * rng.uniform(.88, 1.1)
            a = math.pi * i / n
            pts.append(f"{x + rad * math.cos(a):.0f} {y + rad * math.sin(a):.0f}")
        return shape("M" + " L".join(pts) + "Z", fill)
    return star(1, 13, .7, "#e8481f") + star(.74, 12, .72, "#ff9a2b") + star(.46, 11, .74, "#ffe37a") + f'<circle cx="{x}" cy="{y}" r="{r * .2}" fill="#fffbe6"/>'


def smoke(points, dark="#2a2a35", shade="#3e3d4b"):
    return puffs(points, dark, shade)


def smoke_wall(seed, keep_left=0):
    rng = random.Random(seed)
    circles = [(x + rng.uniform(-40, 40), y + rng.uniform(-40, 40), rng.uniform(95, 150)) for y in range(-20, 780, 130) for x in range(keep_left, 1360, 140)]
    return smoke(circles) + '<circle cx="830" cy="400" r="330" fill="url(#glow)"/>'


def flames(x, y, w, h, seed=3):
    rng, out = random.Random(seed), ""
    for k, colour in ((1, "#e8481f"), (.7, "#ff9a2b"), (.4, "#ffe37a")):
        d, n = f"M{x - w * k / 2} {y}", 5
        for i in range(n):
            a = x - w * k / 2 + w * k * i / n
            d += f" Q{a + w * k / n * .1} {y - h * k * rng.uniform(.3, .6)} {a + w * k / n / 2} {y - h * k * rng.uniform(.75, 1.05)} Q{a + w * k / n * .9} {y - h * k * .4} {a + w * k / n} {y - h * k * .12}"
        out += shape(d + f" L{x + w * k / 2} {y}Z", colour, 4)
    return out


def deck(wind=True, hatch=True):
    out = sky(300) + cloud(1120, 130, 1.0) + cloud(330, 120, .8) + cloud(840, 215, .55)
    out += line("M480 -10 L90 330", "#4a3222", 6) + line("M700 -10 L1190 330", "#4a3222", 6)
    out += shape("M-10 250 H1290 V292 H-10Z", "#a5202c") + shape("M-10 292 H1290 V454 H-10Z", "#5b3a25")
    out += lantern(300, 196) + lantern(1010, 196)
    out += shape("M210 330 L1070 330 L1120 372 L160 372Z", "#c98b4e") + shape("M160 372 H1120 V452 H160Z", "#6b4529")
    out += "".join(line(f"M{x} 374 V450", "#4e301c", 3) for x in range(240, 1100, 86))
    out += shape("M-10 452 H1290 V730 H-10Z", "#d39553")
    out += "".join(line(f"M{640 + k * 62} 454 L{640 + k * 170} 730", "#a66c37", 4) for k in range(-12, 13))
    out += shape("M52 -10 H116 V600 H52Z", "#7a4b2b")
    out += pennant(880, 60, wind)
    if hatch:
        out += shape("M930 478 L1120 478 L1172 552 L948 552Z", "#8a5a30") + line("M1020 480 L1052 550", "#5b3a25", 4) + f'<circle cx="1050" cy="530" r="9" fill="none" stroke="{INK}" stroke-width="5"/>'
    return out


def toast(wind, cups):
    up = lambda x, y, side, colour, s=1.0: limb(f"M{x} {y} L{x + side * 46 * s} {y - 34 * s} L{x + side * 40 * s} {y - 128 * s}", colour, 26 * s) + tankard(x + side * 40 * s, y - 150 * s, .95 * s, side * 8)
    low = lambda x, y, side, colour, s=1.0: limb(f"M{x} {y} L{x + side * 40 * s} {y + 54 * s} L{x + side * 14 * s} {y + 62 * s}", colour, 26 * s) + tankard(x + side * 4 * s, y + 52 * s, .9 * s)
    pose = up if cups else low
    return (deck(wind) + wheel(745, 268, 58)
            + person("CassianPirate", 610, 352, 118, arm=pose(575, 238, -1, COAT["CassianPirate"], .72))
            + person("Tobin", 255, 588, 190, arm=pose(196, 394, -1, COAT["Tobin"]))
            + first_mate(440, 632, 455)
            + person("Mirren", 815, 590, 190, arm=up(870, 406, 1, "#f1e4c6")))


def tobin(end):
    sail = shape("M700 -20 C760 200 740 420 690 610 L1180 640 C1130 420 1150 180 1210 -20Z", "#f3dcb4") + line("M860 -10 C900 200 880 420 860 610 M1030 -10 C1040 200 1030 430 1030 620", "#d3ad7c", 5)
    eyes = ""
    if end:  # smile gone: a flat mouth under the moustache
        eyes = '<path d="M240 285 q28 -5 56 0 l-5 17 q-24 6 -46 0Z" fill="#cf8f6a"/><path d="M248 297 q22 -5 42 0" fill="none" stroke="#5a2f22" stroke-width="4" stroke-linecap="round"/>'
    return sky(520) + cloud(560, 160, 1.1) + sail + pennant(640, 60, False, 1.7) + shape("M-10 560 H1290 V730 H-10Z", "#5b3a25") + shape("M-10 530 H1290 V575 H-10Z", "#a5202c") + face("Tobin", 10, 20, 740, extra=GREATCOAT + eyes)


GRIM = ('<path d="M248 262 q32 8 68 -4 l-4 24 q-28 10 -58 2Z" fill="#b0726a"/>'
        '<path d="M250 272 q32 -4 62 -4" fill="none" stroke="#2b1c22" stroke-width="5" stroke-linecap="round"/>')


def cassian_toast(end):
    out = sky(560) + cloud(1080, 170, 1.4) + cloud(160, 120, .9) + line("M900 -10 L1260 560", "#4a3222", 8) + lantern(1120, 420)
    out += shape("M-10 590 H1290 V640 H-10Z", "#a5202c") + shape("M-10 636 H1290 V730 H-10Z", "#5b3a25") + wheel(905, 520, 150)
    arm = (limb("M330 560 L236 430 L262 190", COAT["CassianPirate"], 92) + f'<circle cx="264" cy="150" r="42" fill="#e0a27c" stroke="{INK}" stroke-width="6"/>' + tankard(268, 100, 2.1, 6) if end
           else limb("M330 610 L236 640 L262 520", COAT["CassianPirate"], 92) + f'<circle cx="270" cy="488" r="40" fill="#e0a27c" stroke="{INK}" stroke-width="6"/>' + tankard(278, 448, 2.0))
    body = shape("M300 640 L820 640 L850 740 L270 740Z", COAT["CassianPirate"])
    if end:
        return out + arm + body + face("CassianPirate", 250, 70, 620)
    return out + body + face("CassianPirate", 250, 100, 620) + arm


def the_blast(end):
    if end:
        return deck(False, False) + smoke_wall(5, 60)
    flying = tankard(330, 330, .95, -60) + tankard(560, 470, .95, 70) + tankard(720, 150, .7, 130)
    planks = "".join(f'<g transform="translate({x} {y}) rotate({a})">{shape("M-60 -13 H60 V13 H-60Z", "#8a5a30")}</g>' for x, y, a in ((800, 330, 30), (1010, 210, -50), (1210, 330, 20), (905, 180, 75)))
    tilt = lambda s, x, y, a: f'<g transform="rotate({a} {x} {y})">{s}</g>'
    return (deck(False, False) + wheel(745, 268, 58) + person("CassianPirate", 620, 352, 118, arm=limb("M655 240 L720 268", COAT["CassianPirate"], 18))
            + tilt(person("Tobin", 215, 596, 190), 215, 596, -13)
            + tilt(first_mate(425, 640, 455, "up"), 425, 640, -9)
            + blast(1030, 440, 270) + planks + flying + smoke([(1130, 190, 70), (1210, 120, 90), (1050, 110, 60), (1270, 240, 80)]))


PISTOL = shape("M0 0 L-250 -14 L-252 14 L-60 34 L-20 42 L26 118 L70 104 L46 20Z", "#7a4b2b") + shape("M-40 -6 L-290 -22 L-290 4 L-40 16Z", "#b9bec9") + shape("M-26 -8 L-8 -46 L18 -34 L10 -4Z", "#d9a441", 4)


def morrow(end):
    out = sky(520) + cloud(260, 170, 1.2) + shape("M-10 545 H1290 V588 H-10Z", "#a5202c") + shape("M-10 586 H1290 V730 H-10Z", "#5b3a25")
    out += '<circle cx="1120" cy="640" r="430" fill="url(#glow)"/>' + flames(1130, 740, 420, 330) + flames(700, 740, 160, 150, 8)
    hero = face("Morrow", 560, 60, 660, True) + shape("M560 716 L1220 716 V740 H560Z", COAT["Morrow"])
    gun = limb("M720 640 L600 560 L540 470", COAT["Morrow"], 84) + f'<g transform="translate(532 452) scale(.66)">{PISTOL}</g>' + f'<circle cx="548" cy="478" r="42" fill="#5a3d2b" stroke="{INK}" stroke-width="6"/>'
    if end:
        return out + smoke([(60, 80, 90), (150, 20, 80), (20, 190, 60), (1240, 60, 90), (1150, 10, 70)]) + hero + gun
    back = smoke([(560, 120, 130), (720, 60, 120), (1000, 40, 130), (1200, 160, 140), (420, 260, 150), (1230, 330, 110)])
    behind = smoke([(80, 120, 150), (240, 60, 150), (60, 330, 150), (100, 560, 180), (400, 160, 120), (330, 330, 120), (200, 420, 120)])
    front = smoke([(330, 610, 130), (180, 640, 120), (520, 660, 120), (430, 520, 62), (620, 590, 70), (700, 730, 110), (1000, 740, 100), (1230, 700, 110)])
    return out + back + behind + hero + gun + front + '<circle cx="830" cy="430" r="330" fill="url(#glow)" opacity=".55"/>'


def cassian_close(end):
    out = sky(560) + cloud(1050, 200, 1.6) + shape("M-10 600 H1290 V730 H-10Z", "#5b3a25") + shape("M-10 566 H1290 V612 H-10Z", "#a5202c") + wheel(1010, 560, 170)
    out += smoke([(1180, 80, 100), (1260, 180, 90), (1060, 30, 80)] if not end else [(1120, 90, 120), (1240, 220, 120), (980, 30, 100), (1270, 390, 100)])
    lids = ""
    if end:  # eyes drop to the deck
        lids = "".join(f'<path d="M{x - 20} {y - 9} q20 -10 40 0 l-2 15 q-18 6 -36 0Z" fill="#c98663"/><path d="M{x - 19} {y + 5} q19 8 37 0" stroke="#141d36" stroke-width="5" fill="none"/>' for x, y in ((259, 199), (327, 196)))
    return out + face("CassianPirate", 90, 10, 760, extra=GRIM + lids) + f'<circle cx="980" cy="430" r="{520 if end else 330}" fill="url(#glow)" opacity="{.95 if end else .6}"/>'


def lift_core(end):
    out = f'<rect width="{W}" height="{H}" fill="#12303f"/>' + "".join(shape(f"M{x} -10 H{x + 62} V730 H{x}Z", "#1c4456") for x in range(-20, 1300, 124))
    out += line("M-10 90 H1290", "#8a5a2b", 34) + line("M-10 90 H1290", "#c98b3c", 18) + line("M560 -10 V260 H700", "#8a5a2b", 34) + line("M560 -10 V260 H700", "#c98b3c", 18)
    out += shape("M-10 640 H1290 V730 H-10Z", "#4b3524")
    out += shape("M50 170 H290 V650 H50Z", "#58606d") + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#2d333d"/>' for x in (72, 268) for y in range(200, 640, 70)) + wheel(170, 400, 62)
    out += f'<g transform="translate(172 400) rotate(38)">{shape("M-104 -13 H92 V13 H-104Z", "#c9ced6")}{shape("M84 -28 L128 -28 L116 0 L128 28 L84 28Z", "#c9ced6")}</g>'
    out += '<circle cx="960" cy="360" r="430" fill="url(#cyan)"/>' + shape("M960 40 L1100 170 L1120 480 L960 660 L800 480 L820 170Z", "#39e6f2") + shape("M960 40 L1000 200 L980 470 L960 660 L890 470 L880 190Z", "#a7fbff", 3)
    if end:
        return out + blast(800, 380, 640, 4) + "".join(f'<g transform="translate({x} {y}) rotate({a})">{shape("M0 -46 L18 0 L0 46 L-16 0Z", "#6ff3fb")}</g>' for x, y, a in ((250, 120, 30), (1190, 110, -40), (330, 610, 80), (1180, 620, 50), (640, 60, 10)))
    out += line("M890 160 L950 260 L900 330 L980 430 L930 520", "#ffffff", 7) + line("M950 260 L1050 300", "#ffffff", 6)
    out += f'<ellipse cx="960" cy="520" rx="260" ry="54" fill="none" stroke="{INK}" stroke-width="44"/><ellipse cx="960" cy="520" rx="260" ry="54" fill="none" stroke="#c98b3c" stroke-width="30"/>' + flames(960, 735, 560, 240, 6)
    arm = limb("M610 610 L726 500 L702 340", "#6d6244", 48) + shape("M676 210 h52 l12 86 h-76Z", "#ffcf4d") + line("M702 208 q0 -34 0 -34", INK, 8) + '<circle cx="702" cy="256" r="90" fill="#ffd873" opacity=".35"/>'
    return out + shape("M330 640 L720 640 L740 740 L310 740Z", COAT["Odessa"]) + face("Odessa", 290, 170, 480) + arm


def ship(name, x, y, size, turn=0):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({size / 256}) translate(-128 -128)"><use href="#{name}"/></g>'


def exterior(end):
    out = sky(420) + cloud(1130, 470, 1.3) + cloud(120, 610, 1.6) + cloud(560, 650, 1.1) + cloud(1220, 640, 1.2)
    bank = cloud(130, 210, 2.0, "#fff0d6", "#f5cbb0") + cloud(330, 260, 1.5, "#fff0d6", "#f5cbb0")
    if end:
        column = smoke([(812, 405, 34), (790, 350, 42), (822, 295, 50), (780, 230, 58), (820, 160, 68), (770, 85, 78), (830, 10, 90)])
        return out + bank + ship("ArmadaFrigate", 330, 150, 300) + ship("ArmadaFrigate", 560, 235, 220) + column + ship("SovereignGale", 810, 480, 210, 17) + blast(800, 462, 52, 2)
    bank = cloud(130, 230, 2.5, "#fff0d6", "#f5cbb0") + cloud(370, 300, 1.8, "#fff0d6", "#f5cbb0")
    return out + ship("ArmadaFrigate", 340, 170, 330) + ship("ArmadaFrigate", 500, 275, 230) + bank + ship("SovereignGale", 850, 400, 640, 6) + blast(800, 380, 235, 9)


PANELS = {1: (toast(True, False), toast(False, True)), 2: (tobin(False), tobin(True)), 3: (cassian_toast(False), cassian_toast(True)),
          4: (the_blast(False), the_blast(True)), 5: (morrow(False), morrow(True)), 6: (cassian_close(False), cassian_close(True)),
          7: (lift_core(False), lift_core(True)), 8: (exterior(False), exterior(True))}


def main():
    art = ""
    for p in sorted((HERE / "art").glob("*.png")):
        w, h = (300, 700) if p.stem == "HeroBack" else (256, 256) if p.stem in ("SovereignGale", "ArmadaFrigate") else (512, 512)
        art += f'<image id="{p.stem}" width="{w}" height="{h}" href="data:image/png;base64,{base64.b64encode(p.read_bytes()).decode()}"/>'
    art += "".join(f'<image id="{m}" width="1100" height="1200" href="data:image/png;base64,{base64.b64encode((MODELS / f"{m}.png").read_bytes()).decode()}"/>' for m in BODIES)
    def grad(name, stops, kind="radialGradient", extra=""):
        return f'<{kind} id="{name}" {extra}>' + "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops) + f"</{kind}>"
    defs = (grad("sky", [(0, "#f0a765", 1), (.45, "#f7bd8c", 1), (1, "#f3a898", 1)], "linearGradient", 'x1="0" y1="0" x2="0" y2="1"')
            + grad("sun", [(0, "#fff3c4", 1), (.4, "#ffe09a", .8), (1, "#ffd58a", 0)]) + grad("glow", [(0, "#ff8a2a", .75), (.6, "#ff6a1f", .3), (1, "#ff6a1f", 0)])
            + grad("cyan", [(0, "#7ff8ff", .8), (1, "#22c6d8", 0)]))
    frames = [(f"shot_{n:02d}_{side}.png", svg) for n, pair in PANELS.items() for side, svg in zip(("start", "end"), pair)]
    page = f'<style>*{{margin:0}}svg{{display:block}}</style><svg width="0" height="0"><defs>{defs}{art}</defs></svg>'
    page += "".join(f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{svg}</svg>' for _, svg in frames)
    with tempfile.TemporaryDirectory() as temp:
        (Path(temp) / "page.html").write_text(page)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={temp}/profile", f"--window-size={W},{H * len(frames)}",
                        f"--screenshot={temp}/all.png", f"file://{temp}/page.html"], check=True, capture_output=True, timeout=50)
        for i, (name, _) in enumerate(frames):
            subprocess.run(["magick", f"{temp}/all.png", "-crop", f"{W}x{H}+0+{i * H}", "+repage", "-depth", "8", str(HERE / name)], check=True)
    print(f"Drew {len(frames)} panels in {HERE}")


if __name__ == "__main__":
    main()
