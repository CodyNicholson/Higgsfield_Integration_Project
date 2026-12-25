"""Draws this cutscene's storyboard panels: board/shot_NN_start.png and shot_NN_end.png. Free.

    python3 draw.py            # renders the ships and decks (stage.py) and the faces (faces.py) first, then draws
    python3 draw.py --no-3d    # reuses the plates in board/plates/ and the faces in board/art/

Ships and decks are the game's 3D models. Faces are the game's portraits, and the captain comes from the finished prologue movie.
"""
import base64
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
ART = ("CassianAdmiral", "HeroLeft", "RiaSet", "RiaLooks", "RiaHit", "LyraShock")
EYES = {"CassianAdmiral": (290, 191), "HeroLeft": (280, 354), "RiaSet": (300, 221), "RiaLooks": (300, 221), "RiaHit": (300, 221), "LyraShock": (300, 214)}
WHITE, CAPE, BLUE, GOLD, BRASS, SKIN, NAVY = "#e9e6dc", "#6d1426", "#2b4a94", "#f2b134", "#b8863a", "#d08c62", "#232836"
TAN, WOOD = "#b9774c", "#6b4529"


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


def ship(name, x, y, s, turn=0, dark=0):
    """A plate with its middle at (x, y). dark pushes it back into the storm."""
    haze = f' style="filter:brightness({1 - dark:.2f}) saturate({1 - dark * .6:.2f})"' if dark else ""
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s}) translate(-640 -360)"{haze}><use href="#{name}"/></g>'


def storm(shift=0):
    clouds = "".join(f'<ellipse cx="{x + shift}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity=".85"/>' for x, y, rx, ry, c in
                     ((80, 110, 320, 60, "#2a2450"), (1160, 80, 360, 70, "#2a2450"), (980, 190, 280, 42, "#3a3168"), (160, 250, 280, 46, "#3a3168"), (1180, 330, 300, 50, "#231f45")))
    return f'<rect x="-200" y="-200" width="1700" height="1200" fill="#1a1838"/><g transform="translate(-300 -60) scale(1 1.95)"><use href="#sky" opacity=".6"/></g>' + clouds + line(f"M{1050 + shift} -10 L{1022 + shift} 70 L{1062 + shift} 104 L{1012 + shift} 200", "#cfe9ff", 5)


def sea(y=560, seed=1):
    """The cloud floor, in front of anything falling into it."""
    rng, out = random.Random(seed), ""
    for row, colour in enumerate(("#3a3168", "#2a2450", "#1d1a3c")):
        out += "".join(f'<ellipse cx="{x + rng.uniform(-40, 40):.0f}" cy="{y + row * 52 + rng.uniform(-14, 14):.0f}" rx="{rng.uniform(130, 210):.0f}" ry="{rng.uniform(36, 56):.0f}" fill="{colour}"/>' for x in range(-60, 1400, 150))
        out += f'<rect x="-200" y="{y + row * 52}" width="1700" height="400" fill="{colour}"/>'
    return out


def burst(x, y, r, seed=1):
    rng, out = random.Random(seed), glow(x, y, r * 2.3, "fire", .9)
    for k, colour in ((1, "#c2381a"), (.76, "#ff8a2c"), (.5, "#ffd24a"), (.26, "#fffbe0")):
        n = 13
        pts = [(x + r * k * (1.12 if i % 2 else .68) * rng.uniform(.86, 1.14) * math.cos(math.pi * i / n), y + r * k * (1.12 if i % 2 else .68) * rng.uniform(.86, 1.14) * math.sin(math.pi * i / n)) for i in range(2 * n)]
        out += f'<path d="M{" L".join(f"{u:.0f} {v:.0f}" for u, v in pts)}Z" fill="{colour}" stroke="{INK}" stroke-width="{5 if k == 1 else 0}" stroke-linejoin="round"/>'
    return out


def smoke(points, seed=1, colours=("#17162b", "#2c2944", "#443f5e")):
    """Puffs with an inked edge. points: (x, y, r)."""
    rng = random.Random(seed)
    puffs = [(x + rng.uniform(-.3, .3) * r, y + rng.uniform(-.3, .3) * r, r * rng.uniform(.5, .85)) for x, y, r in points for _ in range(6)]
    out = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r + 4:.0f}" fill="{INK}"/>' for x, y, r in puffs)
    for i, colour in enumerate(colours):
        out += "".join(f'<circle cx="{x - r * .16 * i:.0f}" cy="{y - r * .18 * i:.0f}" r="{r * (1 - .25 * i):.0f}" fill="{colour}"/>' for x, y, r in puffs)
    return out


def flames(x, y, s, seed=1, turn=0):
    rng, out = random.Random(seed), glow(x, y - 30 * s, 210 * s, "fire", .8)
    for k, colour in ((1, "#d6451c"), (.68, "#ff9a2e"), (.38, "#ffe27a")):
        d = f"M{-90 * k * s:.0f} 0"
        for i in range(5):
            u = (-90 + 36 * i) * k * s
            d += f" Q{u - 6 * s:.0f} {-60 * k * s:.0f} {u + 18 * k * s:.0f} {-rng.uniform(95, 165) * k * s:.0f} Q{u + 26 * k * s:.0f} {-50 * k * s:.0f} {u + 36 * k * s:.0f} {-26 * k * s:.0f}"
        out += f'<g transform="translate({x} {y}) rotate({turn})">' + shape(d + f" L{90 * k * s:.0f} 0Z", colour, 5 if k == 1 else 0) + "</g>"
    return out


def shell(x, y, length=300, rise=0, w=1.0):
    """A cannonball flying right, with its streak behind it."""
    return line(f"M{x - length} {y - rise} L{x} {y}", "#ff9a2e", 13 * w) + line(f"M{x - length * .7} {y - rise * .7} L{x} {y}", "#ffe9a8", 6 * w) + f'<circle cx="{x}" cy="{y}" r="{13 * w}" fill="#2a2a34" stroke="{INK}" stroke-width="4"/>'


def embers(seed=1, n=30, box=(20, 30, 1240, 600)):
    rng = random.Random(seed)
    return "".join(f'<path d="M{rng.uniform(box[0], box[2]):.0f} {rng.uniform(box[1], box[3]):.0f} l{rng.uniform(6, 18):.0f} {rng.uniform(-10, 2):.0f} l{rng.uniform(-6, 8):.0f} {rng.uniform(6, 14):.0f}Z" fill="{rng.choice(["#ffd24a", "#ff8a3c", "#c2381a"])}"/>' for _ in range(n))


def wheel(x, y, r, turn=0):
    spokes = "".join(line(f"M{x + r * .16 * math.cos(a):.0f} {y + r * .16 * math.sin(a):.0f} L{x + r * 1.24 * math.cos(a):.0f} {y + r * 1.24 * math.sin(a):.0f}", c, w) for c, w in ((INK, 30), (WOOD, 19)) for a in (math.radians(turn + 45 * i) for i in range(8)))
    ring = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>' for c, w in ((INK, 48), ("#8a5a34", 36), ("#b98050", 8)))
    return spokes + ring + f'<circle cx="{x}" cy="{y}" r="{r * .2}" fill="{BRASS}" stroke="{INK}" stroke-width="7"/>'


def mirror(svg, x):
    return f'<g transform="translate({2 * x} 0) scale(-1 1)">{svg}</g>'


def ready_line(end):
    """Ria leads the free fleet across the storm. The Gale fills the left."""
    out = storm() + sea(610)
    out += ship("free_b", 1130 if end else 1090, 150, .2, 0, .4) + ship("free_a", 1010 if end else 960, 236, .24, 0, .3) + ship("free_b", 1210 if end else 1180, 290, .22, 0, .3)
    out += ship("gale", 340 if end else 310, 316 if end else 326, .82 if end else .72)
    return out + ship("runner", 1030 if end else 930, 452 if end else 462, .44 if end else .4)


def shoot_her_down(end):
    back = storm() + f'<g filter="url(#soft)">{ship("quarterdeck", 700, 330, 1.25)}</g>' + tint("#0a1030", .3)
    who = cassian("CassianAdmiral", 500, 262, 1.22, power=.4)
    return zoom(back + who + glow(1300, 260, 520, "pale", .35), 1.09 if end else 1, 500, 262)


def broadside(end):
    out = storm(-60) + ship("gale_guns", 560, 330, 1.12)
    if end:
        muzzles = [(345, 351), (492, 333), (598, 322), (695, 313), (785, 306), (345, 464), (492, 453), (598, 437), (695, 428), (345, 564), (482, 553), (586, 541), (684, 530)]
        out += smoke([(x + 44, y, 56) for x, y in muzzles], 4, ("#8f8aa4", "#c9c4d4", "#ece8ee"))
        out += "".join(burst(x + 22, y, 46, i) for i, (x, y) in enumerate(muzzles)) + "".join(shell(x + 330 + 60 * (i % 3), y + 6, 230, 4) for i, (x, y) in enumerate(muzzles[::2]))
        out += glow(800, 420, 760, "fire", .55)
    return zoom(out, 1.03 if end else 1)


def ria_at_the_helm(end):
    back = storm() + f'<g filter="url(#soft)">{ship("helm", 560, 250, 1.3)}</g>' + tint("#0a1030", .2)
    who = put("RiaLooks" if end else "RiaSet", 660, 270, 1.6)
    out = back + who + wheel(1010, 660, 210, 20 if end else 4) + limb("M760 760 L880 650", "#d8c7a0", 84) + fist(918, 610, 1.15, -30)
    if end:
        out += glow(-60, 330, 1000, "fire", 1) + glow(60, 330, 420, "fire", .8)
    return zoom(out, 1.05 if end else 1, 660, 270)


def hit(end):
    if not end:
        return storm() + sea(610) + ship("free_a", 1130, 170, .22, 0, .35) + ship("runner", 700, 330, .98) + shell(190, 300, 320, 20) + shell(300, 400, 340, 26) + shell(90, 460, 260, 16)
    out = storm() + sea(610) + smoke([(430, 120, 90), (330, 40, 110), (220, -20, 120), (540, 190, 70)], 3) + ship("runner_hit", 730, 340, .98)
    return out + smoke([(700, 330, 60), (560, 400, 50)], 5) + burst(640, 360, 118, 2) + burst(520, 180, 74, 7) + flames(820, 440, .8, 3, 12) + flames(560, 240, .7, 4, 12) + embers(4, 40)


def for_the_free_skies(end):
    back = f'<g transform="rotate(9 640 360)">{storm()}<g filter="url(#soft)">{ship("helm", 560, 250, 1.35)}</g></g>' + tint("#3a1410", .35)
    back += smoke([(1120, 130, 120), (1010, 20, 120), (150, 60, 110)], 6) + flames(1110, 770, 2.9, 2) + flames(120, 760, 2.7, 5) + flames(380, 770, 2.0, 8)
    who = f'<g transform="rotate({0 if end else 5} 660 300)">{put("RiaHit", 660, 272 if end else 300, 1.62)}</g>'
    out = back + who + wheel(1010, 690, 210, 32) + limb("M760 790 L880 670", "#d8c7a0", 84) + fist(918, 632, 1.15, -30) + embers(9, 46)
    return zoom(out + glow(1000, 560, 760, "fire", .55), 1.08 if end else 1, 660, 280)


def she_falls(end):
    x, y, s = (840, 520, .46) if end else (690, 340, 1.05)
    trail = [(x - (60 + 95 * i) * (s + .25), y - (70 + 105 * i) * (s + .3), (52 + 15 * i) * (s + .45)) for i in range(6)]
    out = storm() + ship("free_a", 1100, 130, .2, 0, .35) + ship("free_b", 1190, 210, .17, 0, .4) + smoke(trail, 11)
    out += ship("runner_fall", x, y, s) + flames(x - 60 * s, y - 20 * s, 1.1 * s, 3, 30) + flames(x + 70 * s, y - 130 * s, .8 * s, 6, 30) + embers(12, 26, (x - 260, y - 300, x + 160, y + 80))
    return out + sea(560 if end else 610) + (glow(840, 600, 330, "fire", .7) if end else "")


def rail(y=600):
    """The captain's own deck. Players choose his ship, so only a rail and some rigging ever show."""
    posts = "".join(shape(f"M{x} {y} h26 v260 h-26Z", WOOD) for x in range(-20, 1400, 150))
    ropes = line("M1180 -20 L1010 620", INK, 13) + line("M1180 -20 L1010 620", "#8a6a48", 6) + line("M1300 60 L1180 620", INK, 13) + line("M1300 60 L1180 620", "#8a6a48", 6)
    return ropes, posts + shape(f"M-40 {y - 24} H1340 V{y + 16} H-40Z", "#8a5a34", 6) + line(f"M-40 {y - 10} H1340", "#b98050", 5)


def ria_no(end):
    ropes, bar = rail(640)
    who = mirror(put("LyraShock", 760, 270, 1.55), 760)
    out = storm() + ropes + tint("#0a1030", .1) + who + bar + limb("M560 760 L500 660", WHITE, 74) + fist(480, 616, 1.05, 6)
    out += glow(-40, 480, 900, "fire", .45 if end else .95)
    return zoom(out + (embers(15, 14, (0, 60, 420, 560)) if end else ""), 1.08 if end else 1, 740, 280)


def the_gale_ahead(end):
    out = storm() + sea(600) + ship("gale_ahead", 470, 320, .98 if end else .84, 0, 0 if end else .25)
    puffs = [(120, 200, 120), (60, 400, 130), (900, 180, 100), (1010, 360, 120), (860, 520, 100)] if end else [(300, 250, 150), (480, 420, 150), (700, 260, 140), (180, 460, 140), (860, 440, 130)]
    out += f'<g opacity=".9">{smoke(puffs, 21)}</g>' + embers(17, 30)
    ropes, bar = rail(646)
    return out + ropes + bar


def lets_finish_this(end):
    s, x, y = 1.32, 800, 306
    p = lambda u, v: f"{x + (u - 280) * s:.0f} {y + (v - 354) * s:.0f}"
    left = shape(f"M{p(60, 342)} C{p(-40, 350)} {p(-110, 420)} {p(-130, 560)} L{p(-150, 1100)} L{p(300, 1100)} L{p(300, 400)}Z", "#1f232c")
    right = shape(f"M{p(600, 470)} C{p(680, 520)} {p(740, 620)} {p(770, 1100)} L{p(250, 1100)} L{p(300, 600)}Z", NAVY)
    out = storm() + rail()[0] + tint("#0a1030", .2) + left + right + put("HeroLeft", x, y, s)
    return zoom(out + glow(-60, 420, 860, "fire", .3 if end else .75) + embers(19, 12, (0, 60, 420, 600)), 1.1 if end else 1, x, y)


def main():
    OUT = Path(os.environ.get("BOARD_OUT", HERE))
    plates = HERE / "plates"
    if "--no-3d" not in sys.argv:
        run = subprocess.run([BLENDER, "-b", "--factory-startup", "--python-exit-code", "1", "--python", str(HERE / "stage.py"), "--", str(plates)], capture_output=True, text=True)
        if run.returncode:
            sys.exit((run.stdout + run.stderr)[-3000:])
        subprocess.run([sys.executable, str(HERE / "faces.py")], check=True)
    data = lambda p, kind: f"data:image/{kind};base64,{base64.b64encode(p.read_bytes()).decode()}"
    art = f'<image id="sky" width="2048" height="1024" href="{data(HERE / "art/sky.jpg", "jpeg")}"/>'
    for n in ART:
        w, h = Image.open(HERE / f"art/{n}.png").size
        art += f'<image id="{n}" width="{w}" height="{h}" href="{data(HERE / f"art/{n}.png", "png")}"/>'
    art += "".join(f'<image id="{p.stem}" width="{W}" height="{H}" href="{data(p, "png")}"/>' for p in sorted(plates.glob("*.png")))
    grad = lambda name, stops: f'<radialGradient id="{name}">' + "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops) + "</radialGradient>"
    art += grad("cyan", [(0, "#8ffaff", .85), (.45, "#1fb4cc", .45), (1, "#0b5a78", 0)]) + grad("fire", [(0, "#ffd890", .9), (.4, "#f07a24", .5), (1, "#7a2410", 0)]) + grad("pale", [(0, "#dfe6ff", .8), (1, "#6a74c0", 0)])
    art += '<filter id="soft"><feGaussianBlur stdDeviation="5"/></filter>'
    makers = [ready_line, shoot_her_down, broadside, ria_at_the_helm, hit, for_the_free_skies, she_falls, ria_no, the_gale_ahead, lets_finish_this]
    frames = [(f"shot_{n:02d}_{side}.png", make(side == "end")) for n, make in enumerate(makers, 1) for side in ("start", "end")]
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
