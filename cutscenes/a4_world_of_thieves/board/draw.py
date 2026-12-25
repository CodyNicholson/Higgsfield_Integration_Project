"""Draws this cutscene's storyboard panels: board/shot_NN_start.png and shot_NN_end.png, and the pictures the stills start from. Free.

    python3 draw.py            # renders the 3D plates first (stage.py), then draws
    python3 draw.py --no-3d    # reuses the plates in board/plates/
    python3 draw.py --no-3d 4 7    # only shots 4 and 7

The chamber, swords, slumped body and ships are the game's 3D models. Cassian's tired face was made for The Price of Power (its faces.py).
The captain comes from the finished prologue movie, the same cut-outs as the War Room movie. The three skies are the game's own.
"""
import base64
import json
import math
import os
import random
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BLENDER = os.environ.get("BLENDER", "/Applications/Blender.app/Contents/MacOS/Blender")
INK, W, H = "#141d36", 1280, 720
ART = ("CassianSlips", "HeroLeft", "HeroSword")
SKIES = ("sky", "ScrapWinds", "Jetstream", "SovereignStratum")
EYES = {"CassianSlips": (290, 191), "HeroLeft": (280, 354)}
WHITE, CAPE, BLUE, GOLD, BRASS, SKIN, NAVY = "#e9e6dc", "#6d1426", "#2b4a94", "#f2b134", "#b8863a", "#d08c62", "#232836"
CORE = {"wide": ((590, 20, 1010, 440), (780, 200, 560)), "core_bg": ((500, 30, 1220, 520), (840, 240, 720)), "core_near": ((270, 20, 1230, 560), (760, 260, 820)), "captain_bg": ((30, 20, 500, 480), (200, 230, 620))}
CLEAN = False  # True while drawing a reference for a still: the image model copies drawn cracks, lightning and smoke as hard shapes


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


def captain_face(s, x, y, cyan=.5, arm_up=False):
    p = lambda u, v: f"{x + (u - 280) * s:.0f} {y + (v - 354) * s:.0f}"
    left = shape(f"M{p(60, 342)} C{p(-40, 350)} {p(-110, 420)} {p(-130, 560)} L{p(-150, 1100)} L{p(300, 1100)} L{p(300, 400)}Z", "#1f232c")
    right = shape(f"M{p(600, 470)} C{p(680, 520)} {p(740, 620)} {p(770, 1100)} L{p(250, 1100)} L{p(300, 600)}Z", NAVY)
    out = chamber("captain_bg", .7, .3) + left + right + put("HeroLeft", x, y, s)
    return out + glow(120, 300, 900, "cyan", cyan)


def ring(x, y, s, turn=0, soft=False):
    """The piece of the brass ring that fell when the current burst. He leans on it in every shot."""
    flat = lambda d, c, w: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
    band = "M-345 300 C-352 40 -300 -120 -170 -190 C-40 -256 130 -226 236 -132"
    out = flat(band, INK, 74) + flat(band, "#94692c", 62) + flat("M-322 300 C-328 50 -280 -104 -158 -170 C-36 -232 120 -204 220 -114", "#5f431d", 16) + flat("M-370 300 C-378 30 -322 -140 -182 -213 C-44 -284 140 -252 256 -152", "#c99a4b", 8)
    out += shape("M212 -106 L262 -160 L292 -150 L276 -126 L306 -112 L268 -98 L272 -72 L238 -84Z", "#94692c")
    out += "".join(f'<path d="M{a} {b} L{c} {d}" stroke="{INK}" stroke-width="5"/>' for a, b, c, d in ((-376, 120, -314, 112), (-318, -100, -262, -66), (-140, -238, -118, -176), (70, -252, 60, -190)))
    blur = ' filter="url(#soft)"' if soft else ""
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})"{blur}>{out}</g>'


def smoke(seed, n, a):
    if CLEAN:
        return ""
    rng = random.Random(seed)
    return '<g filter="url(#haze)">' + "".join(f'<ellipse cx="{rng.uniform(-60, 1340):.0f}" cy="{rng.uniform(330, 660):.0f}" rx="{rng.uniform(140, 300):.0f}" ry="{rng.uniform(26, 62):.0f}" fill="#9fb9c9" opacity="{a}"/>' for _ in range(n)) + "</g>"


def slumped(x, y, s, power):
    """Him on the deck, from the 3D model with the tired portrait's head. (x, y) is where his neck goes."""
    p = POINTS["slump"]
    (hx, hy), (cx, cy) = p["Cassian"], p["Cassian_chest"]
    k = .47 * (hy - p["Cassian_up"][1]) / 330
    ex, ey = EYES["CassianSlips"]
    face = f'<g transform="translate({hx + 4} {hy - 26}) rotate(-7) scale({k}) translate({-ex} {-ey})"><g clip-path="url(#neck)"><use href="#CassianSlips"/></g></g>'
    return f'<g transform="translate({x} {y}) scale({s}) translate({-hx} {-hy})"><use href="#slump"/>{face}{harness(cx + 2, cy + 26, .62, power)}</g>'


def captain_back(x, y, s):
    return f'<g transform="translate({x} {y}) scale({s})"><use href="#HeroSword"/></g>'


def deck_swords():
    """His two curved swords, lying where he dropped them."""
    lie = lambda x, y, turn: f'<g transform="translate({x} {y}) scale(1 .42)">{saif(0, 0, turn, .5)}</g>'
    return lie(560, 640, 78) + lie(748, 575, -64)


def beaten(end, power=.3):
    room = chamber("wide", .5 if end else .8, .3 if end else .12, 7) + ring(318, 470, .8, 0) + deck_swords() + slumped(300, 366, .72, power)
    room += glow(310, 450, 190, "cyan", .3) + smoke(4, 7 if end else 12, .16 if end else .34)
    return zoom(room, 1.08 if end else 1, 420, 400) + captain_back(850 - (22 if end else 0), 140, 1.0 if end else .94) + ("" if end or CLEAN else tint("#dffaff", .22))


def tired(x, y, s, turn, power, light, plate="core_near", dark=.36):
    """Close on him, leaning back against the brass."""
    out = chamber(plate, light, dark, 9) + ring(x + 20, y + 175 * s, 1.15 * s, 0, True) + tint("#0a1030", .16)
    sleeves = limb(f"M{-262 * s} {330 * s} L{-300 * s} {760 * s}", WHITE, 92 * s) + limb(f"M{205 * s} {330 * s} L{250 * s} {760 * s}", WHITE, 84 * s)
    out += f'<g transform="translate({x} {y}) rotate({turn})">{sleeves}</g>'
    return out + cassian("CassianSlips", x, y, s, turn, cape=False, power=power, blades=False) + glow(x - 30, y + 330 * s, 420, "cyan", .3 + .3 * power)


def not_enough(end):
    return tired(450, 250 if end else 236, 1.16 if end else 1.08, -5 if end else -11, .4, .55, "core_bg", .3)


def was_it_worth_it(end):
    return zoom(captain_face(1.34, 800, 304, .4), 1.14 if end else 1, 790, 300)


def whole_sky(end):
    """Every layer of the sky in one picture: rust at the bottom, the blue jetstream across the middle, gold at the top."""
    band = lambda name, y, h, mask, src: f'<g mask="url(#{mask})"><svg x="0" y="{y}" width="1280" height="{h}" viewBox="{src}" preserveAspectRatio="none"><use href="#{name}"/></svg></g>'
    ship = lambda name, x, y, s, flip=1: f'<g transform="translate({x} {y}) scale({s * flip} {s}) translate(-640 -360)"><use href="#{name}"/></g>'
    out = band("ScrapWinds", 380, 340, "m_all", "300 180 1280 400") + band("Jetstream", 170, 330, "m_mid", "500 250 1100 330") + band("SovereignStratum", 0, 270, "m_top", "900 200 1100 360")
    out += glow(1010, 60, 330, "gold", .8) + ship("throne", 880, 92, .27) + ship("frigate", 520, 92, .13) + ship("frigate", 1130, 150, .1, -1)
    out += ship("runner", 330, 300, .24) + ship("runner", 700, 262, .13) + ship("runner", 1010, 330, .17)
    out += ship("scrap", 250, 498, .3) + ship("scrap_b", 1010, 506, .36) + ship("scrap", 620, 470, .12)
    out += tint("#1b1d12", .08)
    return zoom(out, 1.5 if end else 1, 860, 40)


def all_thieves(end):
    return tired(500, 268 if end else 262, 1.92 if end else 1.8, -4, .4, .45, dark=.42)


def every_last_one(end):
    """The same captain, but his eyes have dropped. The eyelids are drawn over the portrait."""
    out = captain_face(1.45, 790, 290 if end else 286, .3)
    p = lambda u, v: f"{790 + (u - 280) * 1.45:.0f} {(290 if end else 286) + (v - 354) * 1.45:.0f}"
    lid = lambda top, lash, c: f'<path d="{top(p)}" fill="{c}"/>' + line(lash(p), "#24130e", 9)
    lids = lid(lambda q: f"M{q(205, 344)} Q{q(214, 324)} {q(232, 331)} Q{q(250, 342)} {q(257, 362)} Q{q(228, 372)} {q(205, 344)}Z", lambda q: f"M{q(206, 346)} Q{q(222, 367)} {q(256, 362)}", "#a5745a")
    lids += lid(lambda q: f"M{q(312, 367)} Q{q(338, 338)} {q(377, 369)} Q{q(345, 388)} {q(312, 367)}Z", lambda q: f"M{q(312, 367)} Q{q(344, 388)} {q(377, 369)}", "#b9805a")
    return zoom(out + lids, 1.06 if end else 1, 790, 300)


def tired_of_running(end):
    """Over the captain's shoulder, down at deck height."""
    out = chamber("core_bg", .55, .32, 6) + ring(470, 520, 1.3, 0) + slumped(440, 300, 1.22, .4) + glow(440, 470, 300, "cyan", .3)
    return zoom(out, 1.05 if end else 1, 440, 300) + captain_back(765 - (16 if end else 0), 120, 1.75)


def the_coat(end):
    """His burnt hand on the white and gold coat."""
    out = tired(470, 170, 1.42, -8, .4, .45)
    wrist, hand = ((330, 560), (424, 508)) if end else ((330, 640), (440, 590))
    return zoom(out + arm([(120, 760), (230, 690), wrist], hand, 1.15, -30), 1.05 if end else 1, 470, 380)


def one_way(end):
    """Insert: the harness from The Price of Power, with its dial stuck at the top."""
    out = f'<rect width="1280" height="720" fill="{WHITE}"/>' + shape("M-20 -20 H330 L250 740 H-20Z", BLUE) + shape("M1300 -20 H1010 L1080 740 H1300Z", BLUE) + line("M330 -20 L250 740 M1010 -20 L1080 740", GOLD, 14)
    out += shape("M330 -20 H1010 L1080 740 H250Z", "#1b2230") + shape("M380 -20 H920 Q900 96 650 118 Q400 96 380 -20Z", "#d9a441") + limb("M300 210 L470 290 M1050 200 L900 280", "#6b4529", 54)
    out += shape("M400 210 L880 210 L960 350 L880 520 L400 520 L320 350Z", BRASS, 8) + f'<path d="M340 330 Q420 240 560 226 L520 300 L420 420Z M700 500 L880 470 L860 512 L700 514Z" fill="#2a1d14" opacity=".45"/>'
    out += "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="#f2d07a" stroke="{INK}" stroke-width="5"/>' for x, y in ((424, 238), (424, 492), (650, 236), (650, 494)))
    out += f'<circle cx="510" cy="362" r="118" fill="#0f3440" stroke="{INK}" stroke-width="10"/><circle cx="510" cy="362" r="94" fill="#2a9fb2"/><circle cx="510" cy="362" r="{44 if end else 30}" fill="#eaffff" opacity=".8"/>'
    out += "" if CLEAN else line("M452 300 L494 344 L480 384 L530 430 M494 344 L560 322", "#0f3440", 6)
    marks = "".join(f'<rect x="-6" y="-116" width="12" height="{26 if i < 6 else 34}" rx="4" fill="#8ffaff" stroke="{INK}" stroke-width="3" transform="rotate({-120 + 40 * i})"/>' for i in range(7))
    out += f'<g transform="translate(770 362)"><circle r="126" fill="#8a6227" stroke="{INK}" stroke-width="8"/>{marks}<g transform="rotate(118)"><circle r="74" fill="#d9a441" stroke="{INK}" stroke-width="7"/>{shape("M-13 40 L-13 -62 L0 -84 L13 -62 L13 40Z", "#7a1f1f")}</g></g>'
    dx, dy = (150, 130) if end else (0, 0)
    fingers = "".join(limb(f"M{1010 + 14 * i} {520 + 34 * i} L{846 + 6 * i} {390 + 34 * i}", SKIN, 34) for i in range(3))
    burns = line("M1096 600 L1050 566 L1016 560 M1060 600 L1040 566", "#8e2430", 9)
    out += f'<g transform="translate({dx} {dy})">' + limb("M1290 760 L1100 610", WHITE, 150) + shape("M1140 500 L1230 590 L1120 710 L1020 610Z", BLUE) + line("M1140 500 L1020 610", GOLD, 14) + shape("M985 500 Q1060 470 1112 540 Q1130 620 1050 650 Q980 640 962 580Z", SKIN) + fingers + burns + "</g>"
    return zoom(out + glow(510, 362, 420, "cyan", .45 if end else .3) + tint("#0a1030", .2), 1.04 if end else 1, 620, 362)


def only_a_test(end):
    return tired(520, 268 if end else 240, 1.4 if end else 1.34, 9 if end else -3, .25, .35, dark=.46)


def finish_it(end):
    return tired(560, 268 if end else 262, 2.6 if end else 2.35, -3 if end else 3, .35, .5, dark=.4)


def for_ria(end):
    """Looking up at him as he stands."""
    x, y, s = (780, 292, 1.26) if end else (800, 400, 1.16)
    out = captain_face(s, x, y, .55)
    return zoom(out, 1.03 if end else 1, 790, 300)


def she_drops(end):
    room = beaten(True, .3) if not end else ""
    if not end:
        return room
    out = chamber("wide", 1, .04, 16) + ring(318, 470, .8, 0) + deck_swords() + slumped(300, 366, .72, .3) + glow(780, 200, 700, "cyan", .9) + smoke(9, 6, .16)
    return f'<g transform="rotate(5 640 360)">{zoom(out, 1.16, 520, 380)}</g>' + f'<g transform="rotate(4 1000 700)">{captain_back(822, 138, 1.0)}</g>'


REFS = {"shot_01_ref.png": (1, False), "shot_02_ref.png": (2, False), "shot_03_ref.png": (3, False), "shot_04_ref.png": (4, False), "shot_05_ref.png": (5, False),
        "shot_07_ref.png": (7, False), "shot_08_ref.png": (8, False), "shot_09_ref.png": (9, False)}


def references(makers):
    """The same panels without drawn cracks, lightning or smoke. The prompt asks for those instead."""
    global CLEAN
    CLEAN = True
    out = [(name, makers[n - 1](end)) for name, (n, end) in REFS.items()]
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
    POINTS = json.loads((plates / "points.json").read_text())
    data = lambda p, kind: f"data:image/{kind};base64,{base64.b64encode(p.read_bytes()).decode()}"
    art = "".join(f'<image id="{n}" width="2048" height="1024" href="{data(HERE / f"art/{n}.jpg", "jpeg")}"/>' for n in SKIES)
    for n in ART:
        w, h = Image.open(HERE / f"art/{n}.png").size
        art += f'<image id="{n}" width="{w}" height="{h}" href="{data(HERE / f"art/{n}.png", "png")}"/>'
    art += "".join(f'<image id="{p.stem}" width="{W}" height="{H}" href="{data(p, "png")}"/>' for p in sorted(plates.glob("*.png")))
    grad = lambda name, stops: f'<radialGradient id="{name}">' + "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops) + "</radialGradient>"
    art += grad("cyan", [(0, "#8ffaff", .85), (.45, "#1fb4cc", .45), (1, "#0b5a78", 0)]) + grad("white", [(0, "#ffffff", 1), (.4, "#e6ffff", .8), (1, "#8ffaff", 0)]) + grad("gold", [(0, "#fff3c4", 1), (.4, "#f6c860", .6), (1, "#e09a30", 0)])
    fade = lambda name, stops: f'<linearGradient id="g_{name}" x1="0" y1="0" x2="0" y2="1">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + f'</linearGradient><mask id="{name}" maskUnits="userSpaceOnUse" x="0" y="0" width="1280" height="720"><rect width="1280" height="720" fill="url(#g_{name})"/></mask>'
    art += fade("m_all", [(0, "#fff"), (1, "#fff")]) + fade("m_mid", [(.23, "#000"), (.32, "#fff"), (.54, "#fff"), (.67, "#000")]) + fade("m_top", [(0, "#fff"), (.24, "#fff"), (.36, "#000")])
    art += '<filter id="haze"><feGaussianBlur stdDeviation="22"/></filter>'
    art += '<filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>'
    art += '<clipPath id="neck"><path d="M0 0 H512 V330 L392 330 L360 372 L300 440 L240 372 L140 300 L0 380Z"/></clipPath>'
    makers = [beaten, not_enough, was_it_worth_it, whole_sky, all_thieves, every_last_one, tired_of_running, the_coat, one_way, only_a_test, finish_it, for_ria, she_drops]
    frames = [(f"shot_{n:02d}_{side}.png", make(side == "end")) for n, make in enumerate(makers, 1) for side in ("start", "end")] + references(makers)
    only = {f"shot_{int(a):02d}" for a in sys.argv[1:] if a.isdigit()}
    frames = [f for f in frames if not only or f[0][:7] in only]

    def draw(batch):
        page = f'<style>*{{margin:0}}svg{{display:block}}</style><svg width="0" height="0"><defs>{art}</defs></svg>'
        page += "".join(f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="isolation:isolate">{svg}</svg>' for _, svg in batch)
        with tempfile.TemporaryDirectory() as temp:
            (Path(temp) / "page.html").write_text(page)
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={temp}/profile", f"--window-size={W},{H * len(batch)}",
                            f"--screenshot={temp}/all.png", f"file://{temp}/page.html"], check=True, capture_output=True, timeout=100)
            for i, (name, _) in enumerate(batch):
                subprocess.run(["magick", f"{temp}/all.png", "-crop", f"{W}x{H}+0+{i * H}", "+repage", "-depth", "8", str(OUT / name)], check=True)

    with ThreadPoolExecutor(3) as pool:  # Chrome can't draw them all on one page
        list(pool.map(draw, [frames[i:i + 6] for i in range(0, len(frames), 6)]))
    print(f"Drew {len(frames)} panels in {OUT}")


if __name__ == "__main__":
    main()
