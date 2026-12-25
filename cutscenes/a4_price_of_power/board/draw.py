"""Draws this cutscene's storyboard panels: board/shot_NN_start.png and shot_NN_end.png. Free.

    python3 draw.py            # renders the 3D plates first (stage.py), then draws
    python3 draw.py --no-3d    # reuses the plates in board/plates/

The chamber, swords and small figures are the game's 3D models. Cassian's faces are his two portraits (faces.py).
The captain comes from the finished prologue movie, the same cut-outs as the War Room movie.
"""
import base64
import json
import math
import os
import random
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BLENDER = os.environ.get("BLENDER", "/Applications/Blender.app/Contents/MacOS/Blender")
INK, W, H = "#141d36", 1280, 720
ART = ("CassianAdmiral", "CassianUnleashed", "CassianSlips", "HeroLeft", "HeroSword")
EYES = {"CassianAdmiral": (290, 191), "CassianUnleashed": (290, 191), "CassianSlips": (290, 191), "HeroLeft": (280, 354)}
WHITE, CAPE, BLUE, GOLD, BRASS, SKIN, NAVY = "#e9e6dc", "#6d1426", "#2b4a94", "#f2b134", "#b8863a", "#d08c62", "#232836"


def shape(d, fill, w=5):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def line(d, colour=INK, w=5):
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def limb(d, colour, w):
    return line(d, INK, w + 9) + line(d, colour, w)


def put(name, x, y, s, turn=0):
    """A cut-out with its eyes at (x, y)."""
    ex, ey = EYES[name]
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s}) translate({-ex} {-ey})"><use href="#{name}"/></g>'


def glow(x, y, r, name="cyan", a=1.0):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{name})" opacity="{a}" style="mix-blend-mode:screen"/>'


def zoom(svg, s, x=640, y=330):
    return f'<g transform="translate({x * (1 - s)} {y * (1 - s)}) scale({s})">{svg}</g>'


def tint(colour, a):
    return f'<rect x="-200" y="-200" width="1700" height="1200" fill="{colour}" opacity="{a}"/>'


CLEAN = False  # True while drawing a reference for a still: the image model copies drawn cracks, lightning and embers as straight lines


def bolts(x, y, r, seed=1, n=7, w=1.0):
    if CLEAN:
        return ""
    rng, out = random.Random(seed), ""
    for i in range(n):
        a, d, px, py = 2 * math.pi * i / n + rng.uniform(-.3, .3), f"M{x} {y}", x, y
        for k in (.3, .45, .62, .8, 1):
            px, py = x + r * k * math.cos(a + rng.uniform(-.25, .25)), y + r * k * math.sin(a + rng.uniform(-.25, .25))
            d += f" L{px:.0f} {py:.0f}"
        out += line(d, "#3fd8ee", 9 * w) + line(d, "#f2ffff", 3.4 * w)
    return out


def cracks(box, seed=3, n=6, w=1.0, light="#f4ffff"):
    """Fractures in the Lift-Core, inside box = (x0, y0, x1, y1)."""
    if CLEAN:
        return ""
    rng, (x0, y0, x1, y1), out = random.Random(seed), box, ""
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y0 + (y1 - y0) * .5)
        d, side = f"M{x:.0f} {y:.0f}", ""
        for k in range(5):
            x, y = min(x1, max(x0, x + rng.uniform(-.13, .13) * (x1 - x0))), min(y1, y + rng.uniform(.06, .15) * (y1 - y0))
            d += f" L{x:.0f} {y:.0f}"
            if k in (1, 3):
                side += f" M{x:.0f} {y:.0f} l{rng.uniform(-60, 60) * w:.0f} {rng.uniform(16, 46) * w:.0f}"
        out += line(d + side, "#0d4a5c", 9 * w) + line(d + side, light, 3.4 * w)
    return out


def storm():
    clouds = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity=".8"/>' for x, y, rx, ry, c in
                     ((60, 120, 300, 60, "#2a2450"), (1180, 90, 340, 70, "#2a2450"), (1000, 210, 260, 40, "#3a3168"), (120, 260, 260, 44, "#3a3168"), (1180, 330, 280, 50, "#231f45")))
    return f'<rect x="-200" y="-200" width="1700" height="1200" fill="#1a1838"/><g transform="translate(-300 -260)"><use href="#sky" opacity=".45"/></g>' + clouds + ("" if CLEAN else line("M1150 -10 L1120 80 L1165 120 L1110 230", "#cfe9ff", 5) + line("M40 -10 L70 90 L30 150", "#cfe9ff", 4))


CORE = {"wide": ((590, 20, 1010, 440), (780, 200, 560)), "core_bg": ((500, 30, 1220, 520), (840, 240, 720)), "core_near": ((270, 20, 1230, 560), (760, 260, 820)), "captain_bg": ((30, 20, 500, 480), (200, 230, 620))}


def chamber(name, power=.7, dark=.18, n=6, seed=3):
    box, (x, y, r) = CORE[name]
    scale = .8 if name == "wide" else 1.1
    return storm() + f'<use href="#{name}"/>' + cracks(box, seed, n + 3, scale) + glow(x, y, r, "cyan", power) + glow(x, y, r * .5, "cyan", power * .7) + tint("#0a1030", dark)


def saif(x, y, turn, s=1.0, name="saif", grip=(620, 610)):
    """A sword with its grip at (x, y), blade up at turn 0."""
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s}) translate({-grip[0]} {-grip[1]})"><use href="#{name}"/></g>'


def fist(x, y, s=1.0, turn=0):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})">' + shape("M-34 -30 Q0 -44 34 -28 Q44 0 34 28 Q0 42 -34 28 Q-44 0 -34 -30Z", SKIN) + line("M-12 -34 L-12 -4 M10 -36 L10 -6 M28 -28 L26 -4", INK, 3.5) + "</g>"


def arm(points, hand, s=1.0, turn=0):
    """A white sleeve with a blue and gold cuff, ending in a fist."""
    (x0, y0), (x1, y1) = points[-2], points[-1]
    a, (hx, hy) = math.atan2(y1 - y0, x1 - x0), hand
    cx, cy, n, t = x1, y1, (-math.sin(a), math.cos(a)), (math.cos(a), math.sin(a))
    q = lambda u, v: f"{cx + t[0] * u * s + n[0] * v * s:.0f} {cy + t[1] * u * s + n[1] * v * s:.0f}"
    return (limb("M" + " L".join(f"{x} {y}" for x, y in points), WHITE, 72 * s) + fist(hx, hy, s, turn)
            + shape(f"M{q(-34, -46)} L{q(14, -50)} L{q(14, 50)} L{q(-34, 46)}Z", BLUE) + line(f"M{q(14, -48)} L{q(14, 48)}", GOLD, 9 * s))


def hilts(x, y, s):
    """The two saifs crossed on his back, with only the grips showing over his shoulders."""
    return saif(x - 205 * s, y + 20 * s, 146, .62 * s) + saif(x + 175 * s, y + 36 * s, 214, .62 * s)


def harness(x, y, s, power=1.0, dial=0):
    out = glow(x, y, 330 * s, "cyan", .95 * power)
    straps = f"M{x - 150 * s} {y - 60 * s} L{x - 50 * s} {y - 10 * s} M{x + 150 * s} {y - 60 * s} L{x + 50 * s} {y - 10 * s}"
    out += line(straps, INK, 28 * s) + line(straps, "#6b4529", 17 * s)
    out += f'<g transform="translate({x} {y}) scale({s})">' + shape("M-62 -50 L62 -50 L74 0 L62 52 L-62 52 L-74 0Z", BRASS) + f'<circle r="42" fill="#0f3440" stroke="{INK}" stroke-width="6"/><circle r="33" fill="{"#49e8f4" if power > .4 else "#1f8ea0"}"/><circle r="17" fill="#eaffff" opacity="{min(1, .35 + power)}"/>'
    return out + "".join(f'<circle cx="{u}" cy="{v}" r="6" fill="#f2d07a" stroke="{INK}" stroke-width="3"/>' for u in (-52, 52) for v in (-38, 40)) + "</g>"


def cassian(face, x, y, s, turn=0, cape=True, power=.35, blades=True):
    """From the waist up. His portraits stop at the medals, so the coat, cape and harness below are drawn."""
    bx, by = -EYES[face][0] * s, -EYES[face][1] * s
    p = lambda *q: " L".join(f"{bx + u * s:.0f} {by + v * s:.0f}" for u, v in q)
    out = hilts(0, 0, s) if blades else ""
    if cape:
        out += shape("M" + p((30, 400), (-34, 560), (-60, 900), (590, 900), (556, 560), (486, 400)) + "Z", CAPE)
    out += shape("M" + p((22, 492), (4, 640), (70, 900), (450, 900), (520, 640), (496, 492)) + "Z", WHITE)
    out += shape("M" + p((178, 500), (160, 900), (372, 900), (372, 500)) + "Z", "#1b2230") + shape("M" + p((150, 500), (190, 500), (176, 900), (110, 900)) + "Z", BLUE) + shape("M" + p((352, 500), (420, 500), (450, 900), (380, 900)) + "Z", BLUE)
    out += put(face, 0, 0, s) + harness(-20 * s, 318 * s, .82 * s, power)
    return f'<g transform="translate({x} {y}) rotate({turn})">{out}</g>'


def small(name, face, x, y, s, head, turn=0, power=.6, blades=False):
    """A figure from the 3D model, with his portrait's head on it. (x, y) moves it; s grows it about its own feet."""
    hx, hy = POINTS[name]["Cassian"]
    up = hy - POINTS[name]["Cassian_up"][1]
    k = head * up / 330
    cx, cy = POINTS[name]["Cassian_chest"]
    back = saif(hx - 62, hy + 22, 146, .2) + saif(hx + 74, hy + 22, 214, .2) if blades else ""
    clip = 'clip-path="url(#neck)"'
    face_svg = f'<g transform="translate({hx + 6} {hy - .1 * up}) rotate({turn}) scale({k}) translate({-EYES[face][0]} {-EYES[face][1]})"><g {clip}><use href="#{face}"/></g></g>'
    return f'<g transform="translate({x} {y}) translate({hx} 640) scale({s}) translate({-hx} -640)">{back}<use href="#{name}"/>{face_svg}{harness(cx + 6, cy + 14, .3, power)}</g>'


def captain_back(x=850, y=150, s=.95):
    return f'<g transform="translate({x} {y}) scale({s})"><use href="#HeroSword"/></g>'


def its_over(end):
    room = chamber("wide", .9 if end else .65, .2, 8 if end else 5) + small("kneel", "CassianAdmiral", 120, -20, 1.45, .62, 12, blades=True)
    room += glow(370, 440, 150, "cyan", .6)
    return zoom(room, 1.07 if end else 1, 560, 330) + captain_back(850 - (26 if end else 0), 140, 1.0 if end else .94)


def its_over_ref():
    """What the still is made from. The image model copies drawn cracks and lightning as straight lines, so there are none, and his sword points down."""
    room = chamber("wide", .75, .12, -3) + saif(528, 452, 180, .36, "sabre", (640, 590)) + small("kneel_bare", "CassianAdmiral", 120, -20, 1.45, .62, 12, blades=True)
    return zoom(room + glow(370, 440, 150, "cyan", .6), 1, 560, 330) + captain_back(850, 140, .94)


def on_one_knee(end):
    out = chamber("core_bg", .7, .22) + glow(420, 330, 420, "cyan", .25)
    who = cassian("CassianAdmiral", 430, 262 if end else 318, 1.12, 0 if end else 13, power=.5)
    hand = arm([(150, 700), (250, 640), (330, 604)], (384, 588), 1.0, 20)
    sword = saif(800, 474, 180, 1.0, "sabre", (640, 590)) + arm([(600, 640), (700, 610), (768, 530)], (800, 478), .9, -10)
    return out + who + sword + hand


def captain_face(s, x, y, cyan=.5, arm_up=False):
    p = lambda u, v: f"{x + (u - 280) * s:.0f} {y + (v - 354) * s:.0f}"
    left = shape(f"M{p(60, 342)} C{p(-40, 350)} {p(-110, 420)} {p(-130, 560)} L{p(-150, 1100)} L{p(300, 1100)} L{p(300, 400)}Z", "#1f232c")
    right = shape(f"M{p(600, 470)} C{p(680, 520)} {p(740, 620)} {p(770, 1100)} L{p(250, 1100)} L{p(300, 600)}Z", NAVY)
    out = chamber("captain_bg", .7, .3) + left + right + put("HeroLeft", x, y, s)
    return out + glow(120, 300, 900, "cyan", cyan)


def he_listens(end):
    return zoom(captain_face(1.16, 800, 300), 1.08 if end else 1, 800, 300)


def the_key(end):
    out = chamber("core_near", .8, .25)
    s, y = (1.72, 236) if end else (1.6, 300)
    return out + cassian("CassianAdmiral", 480, y, s, 0 if end else 5, power=.6) + (bolts(446, y + 420, 200, 8, 6, .8) if end else "") + glow(430, 600, 520, "cyan", .55 if end else .3)


def the_dial(end):
    """Insert: the harness on his chest, and the brass dial at its side."""
    out = f'<rect width="1280" height="720" fill="{WHITE}"/>' + shape("M-20 -20 H330 L250 740 H-20Z", BLUE) + shape("M1300 -20 H1010 L1080 740 H1300Z", BLUE) + line("M330 -20 L250 740 M1010 -20 L1080 740", GOLD, 14)
    out += shape("M330 -20 H1010 L1080 740 H250Z", "#1b2230") + shape("M380 -20 H920 Q900 96 650 118 Q400 96 380 -20Z", "#d9a441")
    out += limb("M300 210 L470 290 M1050 200 L900 280", "#6b4529", 54)
    out += shape("M400 210 L880 210 L960 350 L880 520 L400 520 L320 350Z", BRASS, 8)
    out += "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="#f2d07a" stroke="{INK}" stroke-width="5"/>' for x, y in ((424, 238), (424, 492), (650, 236), (650, 494)))
    out += f'<circle cx="510" cy="362" r="118" fill="#0f3440" stroke="{INK}" stroke-width="10"/><circle cx="510" cy="362" r="94" fill="{"#49e8f4" if end else "#1f8ea0"}"/><circle cx="510" cy="362" r="{58 if end else 34}" fill="#eaffff" opacity="{1 if end else .6}"/>'
    marks = "".join(f'<rect x="-6" y="-116" width="12" height="{26 if i < 6 else 34}" rx="4" fill="{"#8ffaff" if end or i < 2 else "#5b4320"}" stroke="{INK}" stroke-width="3" transform="rotate({-120 + 40 * i})"/>' for i in range(7))
    turn = 118 if end else -78
    out += f'<g transform="translate(770 362)"><circle r="126" fill="#8a6227" stroke="{INK}" stroke-width="8"/>{marks}<g transform="rotate({turn})"><circle r="74" fill="#d9a441" stroke="{INK}" stroke-width="7"/>{shape("M-13 40 L-13 -62 L0 -84 L13 -62 L13 40Z", "#7a1f1f")}</g></g>'
    a = math.radians(turn)
    fingers = "".join(limb(f"M{1010 + 14 * i} {520 + 34 * i} L{846 + 6 * i} {(330 if end else 390) + 34 * i}", SKIN, 34) for i in range(3))
    out += limb("M1290 760 L1100 610", WHITE, 150) + shape("M1140 500 L1230 590 L1120 710 L1020 610Z", BLUE) + line("M1140 500 L1020 610", GOLD, 14) + shape("M985 500 Q1060 470 1112 540 Q1130 620 1050 650 Q980 640 962 580Z", SKIN) + fingers
    if end:
        out += bolts(510, 362, 620, 11, 9, 1.4) + glow(510, 362, 760, "cyan", 1)
    return zoom(out + glow(510, 362, 420, "cyan", .7 if end else .35) + ("" if end else tint("#0a1030", .22)), 1.05 if end else 1, 620, 362)


def full_current(end):
    x, y, s = 520, 250, 1.3
    if not end:
        return chamber("core_near", .8, .3) + cassian("CassianAdmiral", x, y, s, power=1) + bolts(494, 663, 200, 5, 7) + glow(494, 560, 520, "cyan", .7)
    rng = random.Random(2)
    embers = "".join(f'<path d="M{(u := rng.uniform(20, 1240)):.0f} {(v := rng.uniform(30, 560)):.0f} l{rng.uniform(8, 26):.0f} {rng.uniform(-14, 4):.0f} l{rng.uniform(-6, 10):.0f} {rng.uniform(8, 20):.0f}Z" fill="{rng.choice(["#c2263a", "#ff8a3c", "#6d1426"])}"/>' for _ in range(40))
    return chamber("core_near", 1, .05, 11) + glow(x, 300, 760, "cyan", .9) + bolts(x, 330, 760, 9, 12, 1.5) + cassian("CassianUnleashed", x, y, s, cape=False, power=1) + ("" if CLEAN else embers) + bolts(494, 663, 230, 6, 8, 1.0) + glow(494, 660, 330, "cyan", .8)


def he_braces(end):
    base = zoom(captain_face(1.16, 800, 300, 1.0), 1.06 if end else 1, 800, 300)
    if not end:
        return base
    guard = limb("M1290 700 L1010 560", "#232836", 150) + limb("M960 556 L520 452", SKIN, 88) + limb("M1010 566 L890 540", "#232836", 134) + shape("M838 468 L884 480 L856 604 L812 590Z", "#2c3346") + shape("M500 380 L590 408 L560 520 L470 492Z", "#4a3022") + shape("M400 372 Q470 340 506 392 L482 492 Q420 500 386 462 Q372 410 400 372Z", "#4a3022") + limb("M392 392 L352 410 M388 424 L346 442 M392 456 L356 472", SKIN, 26)
    return base + guard + bolts(-40, 300, 620, 14, 9, 1.3) + glow(0, 320, 900, "cyan", 1)


def to_the_bone(end):
    out = chamber("core_near", .9, .35, 8) + f'<g filter="url(#soft)">{cassian("CassianUnleashed", 300, 250, 1.2, cape=False, power=1, blades=False)}</g>' + tint("#0a1030", .25)
    out += saif(800, 340, 24, 1.55)
    out += limb("M430 800 L640 560", WHITE, 170) + shape("M560 520 L690 610 L760 520 L640 424Z", BLUE) + line("M640 424 L760 520", GOLD, 16)
    hand = shape("M668 470 Q640 380 706 300 Q770 232 860 268 Q930 310 912 396 Q890 470 806 500 Q730 520 668 470Z", SKIN, 7)
    hand += "".join(shape(f"M{722 + 6 * i} {286 + 48 * i} Q{800} {262 + 48 * i} {892 - 8 * i} {300 + 46 * i} Q{914 - 8 * i} {330 + 46 * i} {880 - 8 * i} {344 + 46 * i} Q{800} {322 + 48 * i} {728 + 6 * i} {336 + 46 * i}Z", SKIN, 6) for i in range(4))
    veins = "M600 560 L660 500 L650 440 L700 400 L690 340 L740 300 M650 440 L720 450 L760 430 M700 400 L770 390 L830 410 M690 340 L760 336 L850 352 M740 300 L800 290 L872 316"
    hand += line(veins, "#a8202c", 19 if end else 15) + line(veins, "#ffb27a", 9) + line(veins, "#f2ffff", 4)
    return zoom(out + hand + bolts(800, 360, 420 if end else 300, 21 if end else 20, 8, .9) + glow(780, 370, 420, "cyan", .75), 1.05 if end else 1, 780, 370)


def you_get_used_to_it(end):
    out = chamber("core_near", .9 if end else .55, .1 if end else .35, 9)
    s, y = (1.85, 246) if end else (1.75, 252)
    if end:
        out += bolts(500, 420, 820, 31, 12, 1.3)
    out += cassian("CassianUnleashed" if end else "CassianSlips", 500, y, s, cape=False, power=1 if end else .5, blades=False)
    return out + glow(480, 640, 520 if end else 420, "cyan", .7 if end else .45)


def cutlass(x, y, turn, s):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})">' + shape("M-12 -20 C-20 -160 0 -280 66 -390 C74 -260 58 -130 14 -20Z", "#c9d2dc") + line("M4 -40 C-2 -160 14 -250 52 -340", "#f4f8fb", 6) + shape("M-46 -22 Q0 -44 46 -22 Q50 40 14 58 L14 -8 L-46 -8Z", GOLD) + shape("M-10 -10 H12 V64 H-10Z", "#4a3022") + "</g>"


def guard_up(end):
    if not end:
        room = chamber("wide", 1, .12, 9) + bolts(380, 330, 560, 41, 11, 1) + small("lunge", "CassianUnleashed", 130, -10, 1.36, .7, power=1) + glow(380, 430, 260, "cyan", .55)
        return zoom(room, 1.03, 560, 330) + captain_back(840, 140, .96)
    out = chamber("wide", 1, .1, 11) + bolts(810, 236, 760, 51, 11, 1.4)
    out += f'<g transform="translate(905 318) scale(1.02)"><g clip-path="url(#no_sword)"><use href="#HeroSword"/></g></g>'
    out += limb("M1216 500 L1200 380 L1120 320", "#232836", 70) + limb("M1130 326 L1070 306", SKIN, 48) + cutlass(1040, 300, -74, .95) + shape("M1006 278 Q1040 254 1074 282 Q1086 318 1056 340 Q1018 342 1004 314Z", "#4a3022")
    out += cassian("CassianUnleashed", 390, 206, 1.16, 6, cape=False, power=1, blades=False)
    out += saif(640, 440, 30, .85) + arm([(150, 560), (330, 650), (560, 500)], (638, 442), 1.05, 40)
    out += saif(700, 226, 82, .66) + arm([(560, 480), (670, 400), (690, 300)], (700, 228), 1.0, 10)
    return out + glow(810, 236, 420, "cyan", .9) + glow(810, 236, 190, "white", 1)


REFS = {"shot_02_ref.png": (2, False), "shot_03_ref.png": (3, False), "shot_04_ref.png": (4, False), "shot_05_ref.png": (5, False), "shot_06_end_ref.png": (6, True),
        "shot_08_ref.png": (8, False), "shot_09_ref.png": (9, False), "shot_10_ref.png": (10, False), "shot_10_end_ref.png": (10, True)}


def references(makers):
    """The same panels without drawn cracks, lightning or embers. The prompt asks for those instead."""
    global CLEAN
    CLEAN = True
    out = [("shot_01_ref.png", its_over_ref())] + [(name, makers[n - 1](end)) for name, (n, end) in REFS.items()]
    CLEAN = False
    return out


def main():
    global POINTS
    OUT = Path(os.environ.get("BOARD_OUT", HERE))
    plates = HERE / "plates"
    if "--no-3d" not in sys.argv:
        run = subprocess.run([BLENDER, "-b", "--factory-startup", "--python-exit-code", "1", "--python", str(HERE / "stage.py"), "--", str(plates)], capture_output=True, text=True)
        if run.returncode:
            sys.exit((run.stdout + run.stderr)[-3000:])
        subprocess.run([sys.executable, str(HERE / "faces.py")], check=True)
    POINTS = json.loads((plates / "points.json").read_text())
    data = lambda p, kind: f"data:image/{kind};base64,{base64.b64encode(p.read_bytes()).decode()}"
    art = f'<image id="sky" width="2048" height="1024" href="{data(HERE / "art/sky.jpg", "jpeg")}"/>'
    for n in ART:
        w, h = Image.open(HERE / f"art/{n}.png").size
        art += f'<image id="{n}" width="{w}" height="{h}" href="{data(HERE / f"art/{n}.png", "png")}"/>'
    art += "".join(f'<image id="{p.stem}" width="{W}" height="{H}" href="{data(p, "png")}"/>' for p in sorted(plates.glob("*.png")))
    grad = lambda name, stops: f'<radialGradient id="{name}">' + "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops) + "</radialGradient>"
    art += grad("cyan", [(0, "#8ffaff", .85), (.45, "#1fb4cc", .45), (1, "#0b5a78", 0)]) + grad("white", [(0, "#ffffff", 1), (.4, "#e6ffff", .8), (1, "#8ffaff", 0)])
    art += '<filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>'
    art += '<clipPath id="neck"><path d="M0 0 H512 V330 L392 330 L360 372 L300 440 L240 372 L140 300 L0 380Z"/></clipPath>'
    art += '<clipPath id="no_sword"><path d="M0 0 H335 V235 H285 V640 H0Z"/></clipPath>'
    makers = [its_over, on_one_knee, he_listens, the_key, the_dial, full_current, he_braces, to_the_bone, you_get_used_to_it, guard_up]
    frames = [(f"shot_{n:02d}_{side}.png", make(side == "end")) for n, make in enumerate(makers, 1) for side in ("start", "end")] + references(makers)
    page = f'<style>*{{margin:0}}svg{{display:block}}</style><svg width="0" height="0"><defs>{art}</defs></svg>'
    page += "".join(f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="isolation:isolate">{svg}</svg>' for _, svg in frames)
    with tempfile.TemporaryDirectory() as temp:
        (Path(temp) / "page.html").write_text(page)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={temp}/profile", f"--window-size={W},{H * len(frames)}",
                        f"--screenshot={temp}/all.png", f"file://{temp}/page.html"], check=True, capture_output=True, timeout=50)
        for i, (name, _) in enumerate(frames):
            subprocess.run(["magick", f"{temp}/all.png", "-crop", f"{W}x{H}+0+{i * H}", "+repage", "-depth", "8", str(OUT / name)], check=True)
    print(f"Drew {len(frames)} panels in {OUT}")


if __name__ == "__main__":
    main()
