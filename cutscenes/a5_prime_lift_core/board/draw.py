"""Draws this cutscene's storyboard panels: board/shot_NN_start.png and shot_NN_end.png. Free.

    python3 draw.py            # renders the hall, ship and figures (stage.py) and the faces (faces.py) first, then draws
    python3 draw.py --no-3d    # reuses the plates in board/plates/ and the faces in board/art/

The hall and the Sun-Throne are the game's 3D models. Faces are the game's portraits, and the captain comes from the finished prologue movie.
The Emperor is always on the left, the captain and Rachit on the right.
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
ART = ("Emperor", "EmperorShut", "EmperorLit", "EmperorAscendant", "RachitStop", "HeroLeft", "HeroSword")
EYES = {"Emperor": (297, 200), "EmperorShut": (297, 200), "EmperorLit": (297, 200), "EmperorAscendant": (255, 230), "RachitStop": (220, 213), "HeroLeft": (280, 354)}
IVORY, GOLD, NAVY, RED = "#ece4d0", "#e0a93a", "#232836", "#86181e"
POINTS = json.loads((HERE / "plates/points.json").read_text()) if (HERE / "plates/points.json").exists() else {}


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


def bolt(points, w=5, seed=1):
    """Lightning through the points: gold edge, white middle, with a few forks."""
    rng, path = random.Random(seed), []
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        for i in range(6):
            t = i / 6
            path.append((x0 + (x1 - x0) * t + rng.uniform(-16, 16) * (i > 0), y0 + (y1 - y0) * t + rng.uniform(-16, 16) * (i > 0)))
    path.append(points[-1])
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in path)
    for x, y in path[3::4]:
        d += f" M{x:.0f} {y:.0f} l{rng.uniform(-60, 60):.0f} {rng.uniform(20, 60):.0f} l{rng.uniform(-30, 30):.0f} {rng.uniform(20, 50):.0f}"
    return line(d, "#3fd4ee", w * 3).replace("/>", ' opacity=".45"/>') + line(d, "#ffe08a", w * 1.6) + line(d, "#fffdf0", w * .8)


def sky(dark=0.0, shift=0):
    """The calm gold and blue Stratum. dark turns it into the hurricane."""
    out = f'<g transform="translate({-420 + shift} -330) scale(1.05 1.3)"><use href="#sky"/></g>'
    if dark:
        out += tint("#101a3c", .78 * dark) + '<g filter="url(#haze)">'
        for i in range(9):
            r = 250 + 105 * i
            out += f'<ellipse cx="{560 + shift}" cy="90" rx="{r}" ry="{r * .34:.0f}" fill="none" stroke="{("#2c3a6b", "#46588f", "#1b2650")[i % 3]}" stroke-width="{44 + 5 * i}" stroke-dasharray="{r * 1.3:.0f} {r * .22:.0f}" stroke-dashoffset="{i * 170}" opacity="{.8 * dark}"/>'
        out += "</g>"
    return out


def plate(name, extra=""):
    return f'<use href="#{name}" {extra}/>'


def hall(name, dark=0.0, soft=False, core=0.0, at=(465, 260, 330)):
    room = plate(name, f'style="filter:brightness({1 - .5 * dark:.2f}) saturate({1 - .25 * dark:.2f})"' if dark else "")
    out = sky(dark) + (f'<g filter="url(#soft)">{room}</g>' if soft else room)
    return out + (glow(*at, "cyan", core) if core else "")


def figure(name, face, s, dy=0, dx=0):
    """A small figure from stage.py with the real face on it."""
    who = "EmperorAscendant" if "ascendant" in name else "Emperor"
    x, y, _ = POINTS[name][who]
    return plate(name) + put(face, x + dx, y + dy, s)


def heroes():
    """The captain with his cutlass out, and Rachit, from behind. They are mid-fight."""
    rachit = f'<g transform="translate(1150 744) scale(.84) translate(-625 -735)"><use href="#rachit_back"/></g>'
    return rachit + f'<g transform="translate(735 226) scale(.78)"><use href="#HeroSword"/></g>'


def debris(seed, n, box=(40, 60, 1240, 600)):
    rng = random.Random(seed)
    return "".join(f'<path d="M{rng.uniform(box[0], box[2]):.0f} {rng.uniform(box[1], box[3]):.0f} l{rng.uniform(10, 30):.0f} {rng.uniform(-14, 4):.0f} l{rng.uniform(-4, 14):.0f} {rng.uniform(10, 24):.0f} l{rng.uniform(-26, -10):.0f} {rng.uniform(-4, 8):.0f}Z" fill="{rng.choice(["#e9e4d6", "#bdb8ac", "#e0a93a"])}" stroke="{INK}" stroke-width="3"/>' for _ in range(n))


def enough(end):
    out = hall("hall", core=.35 if end else .2) + figure("emperor", "Emperor", .27, -6)
    out += heroes()
    return zoom(out, 1.05 if end else 1, 420, 380)


def do_it_myself(end):
    out = hall("hall_left", soft=True, core=.45 if end else .25, at=(860, 250, 420)) + tint("#1b2a55", .12)
    return zoom(out + put("Emperor", 470, 312, 1.38), 1.08 if end else 1, 470, 330)


def the_palm(end):
    """His gold glove flat on the Core. The light runs up the arm to him, not out of it."""
    facets = [((-40, -40), (520, -40), (430, 330), (-40, 250), "#2aa7b4"), ((520, -40), (1000, -40), (930, 380), (430, 330), "#46c9d2"), ((1000, -40), (1320, -40), (1320, 420), (930, 380), "#2391a2"),
              ((-40, 250), (430, 330), (480, 760), (-40, 760), "#1b7f90"), ((430, 330), (930, 380), (880, 760), (480, 760), "#33b3bf"), ((930, 380), (1320, 420), (1320, 760), (880, 760), "#176f80")]
    out = "".join(shape("M" + " L".join(f"{x} {y}" for x, y in f[:4]) + "Z", f[4], 5) for f in facets)
    out += shape("M-40 596 L1320 640 L1320 760 L-40 760Z", GOLD, 7) + line("M-40 626 L1320 672", "#8a5f1a", 6)
    out += glow(700, 300, 620 if end else 330, "cyan", 1 if end else .7) + (glow(700, 300, 330, "white", 1) if end else "")
    sleeve = shape("M-60 330 L330 262 L352 420 L-60 560Z", IVORY, 7) + line("M-40 380 L320 306 M-40 470 L330 378", "#b9ab8c", 5)
    cuff = shape("M318 244 L404 236 L424 420 L338 436Z", GOLD, 7) + line("M344 250 L364 424 M382 244 L402 416", "#8a5f1a", 5)
    fingers = "".join(limb(d, "#d39a2e", w) for d, w in (("M560 262 L770 176", 40), ("M580 292 L826 248", 42), ("M580 324 L820 322", 40), ("M560 352 L764 392", 36), ("M520 380 L600 474", 40)))
    palm = shape("M404 262 L560 236 Q616 262 612 330 Q606 392 540 398 L416 398Z", "#d39a2e", 7) + line("M470 270 L560 262 M470 330 L580 326 M470 380 L548 376", "#8a5f1a", 4)
    out += sleeve + fingers + palm + cuff
    if end:
        out += bolt([(720, 300), (520, 320), (370, 330), (180, 400), (-20, 450)], 5, 3) + bolt([(700, 250), (480, 262), (340, 290), (-20, 380)], 4, 8) + glow(330, 340, 430, "gold", .75)
    return zoom(out, 1.04 if end else 1, 640, 320)


def get_ready(end):
    s, x, y = 1.28, 800, 300
    p = lambda u, v: f"{x + (u - 280) * s:.0f} {y + (v - 354) * s:.0f}"
    left = shape(f"M{p(60, 342)} C{p(-40, 350)} {p(-110, 420)} {p(-130, 560)} L{p(-150, 1100)} L{p(300, 1100)} L{p(300, 400)}Z", "#1f232c")
    right = shape(f"M{p(600, 470)} C{p(680, 520)} {p(740, 620)} {p(770, 1100)} L{p(250, 1100)} L{p(300, 600)}Z", NAVY)
    out = hall("hall_right", .25, soft=True) + left + right + put("HeroLeft", x, y, s)
    return zoom(out + glow(-40, 330, 900, "cyan", 1 if end else .55), 1.09 if end else 1, x, y)


def corvus_stop(end):
    out = hall("hall_right", .5 if end else .35, soft=True) + put("RachitStop", 850 if end else 880, 262, 1.6 if end else 1.54)
    x, y = (0, 0) if end else (110, 60)
    hand = "".join(limb(d, "#b9774c", w) for d, w in (("M470 470 L428 336", 32), ("M500 452 L484 306", 34), ("M536 452 L542 306", 34), ("M570 466 L600 334", 30), ("M470 540 L388 478", 34)))
    hand += shape("M446 470 Q520 430 592 468 Q604 540 566 592 L490 596 Q446 548 446 470Z", "#b9774c", 6) + line("M474 520 Q520 498 572 516 M494 560 Q524 530 530 486", "#7d4a2c", 4)
    sleeve = shape("M470 590 L590 576 L960 800 L640 860Z", RED, 7) + shape("M462 582 L598 562 L622 612 L486 640Z", GOLD, 6)
    out += f'<g transform="translate({x} {y})">{sleeve}<g transform="translate(1040 0) scale(-1 1)">{hand}</g></g>'
    return out + glow(-40, 330, 1000, "cyan", 1 if end else .6) + (glow(40, 330, 420, "gold", .7) if end else "")


def the_sky_turns(end):
    out = sky(1 if end else .12)
    k = 1.2 if end else 1.26
    dim = 'style="filter:brightness(.62)"' if end else ""
    out += f'<g transform="translate(640 410) scale({k}) translate(-645 -465)">{plate("sun_throne", dim)}</g>'
    tip = (627, 410 - 152 * k)
    if end:
        out += bolt([(560, -20), (610, 90), tip], 7, 5) + glow(*tip, 420, "cyan", 1) + glow(*tip, 170, "white", 1) + bolt([(1130, -10), (1090, 130), (1150, 260)], 4, 9) + bolt([(120, -10), (170, 120), (110, 250)], 4, 12)
    else:
        out += glow(*tip, 170, "cyan", .9)
    return out


def eyes_open(end):
    out = hall("hall_left", 1 if end else .6, soft=True, core=1 if end else .6, at=(900, 260, 520))
    out += put("EmperorLit" if end else "EmperorShut", 600, 292, 2.05)
    if end:
        out += glow(560, 290, 150, "gold", .8) + glow(690, 290, 130, "gold", .8) + bolt([(1290, 60), (1040, 120), (850, 90)], 4, 2) + bolt([(1290, 520), (1080, 470), (930, 500)], 4, 7)
    return zoom(out, 1.05 if end else 1, 600, 292)


def ascends(end):
    out = hall("hall_low", 1 if end else .8, core=1, at=(610, 260, 470 if end else 330))
    if end:
        out += glow(600, 250, 330, "white", .9) + figure("ascendant_low", "EmperorAscendant", .5, 2)
        out += bolt([(560, 120), (380, 40), (200, -20)], 6, 3) + bolt([(700, 160), (930, 90), (1120, -20)], 6, 4) + bolt([(470, 420), (300, 560), (170, 700)], 5, 6) + bolt([(720, 430), (900, 560), (1060, 690)], 5, 11) + debris(3, 26)
    else:
        out += figure("emperor_low", "EmperorLit", .35, -4) + bolt([(620, 250), (570, 60), (640, -20)], 4, 6) + debris(5, 7, (120, 460, 1160, 640))
    return out


def one_will(end):
    out = hall("hall_left", 1, soft=True, core=1, at=(880, 220, 560)) + bolt([(80, -10), (130, 160), (60, 330)], 6, 21) + bolt([(1190, -10), (1120, 190), (1200, 420)], 6, 14)
    out += put("EmperorAscendant", 560, 314, 1.5) + debris(8 if end else 9, 14, (700, 40, 1240, 560))
    return zoom(out + (glow(560, 280, 620, "gold", .4) if end else ""), 1.07 if end else 1, 560, 314)


def stand_against(end):
    out = hall("hall", 1, core=1, at=(465, 220, 520)) + glow(385, 180, 260, "white", .7) + figure("ascendant", "EmperorAscendant", .4, 2)
    out += bolt([(350, 100), (200, 30), (60, -20)], 5, 3) + bolt([(470, 160), (640, 60), (800, -20)], 5, 4) + debris(12, 22)
    out += heroes()
    if end:
        out += bolt([(440, 470), (600, 560), (720, 640)], 5, 17) + glow(430, 300, 700, "cyan", .35)
    return zoom(out, 1.05 if end else 1, 560, 330)


def main():
    OUT = Path(os.environ.get("BOARD_OUT", HERE))
    plates = HERE / "plates"
    if "--no-3d" not in sys.argv:
        run = subprocess.run([BLENDER, "-b", "--factory-startup", "--python-exit-code", "1", "--python", str(HERE / "stage.py"), "--", str(plates)], capture_output=True, text=True)
        if run.returncode:
            sys.exit((run.stdout + run.stderr)[-3000:])
        subprocess.run([sys.executable, str(HERE / "faces.py")], check=True)
        POINTS.update(json.loads((plates / "points.json").read_text()))
    data = lambda p, kind: f"data:image/{kind};base64,{base64.b64encode(p.read_bytes()).decode()}"
    art = f'<image id="sky" width="2048" height="1024" href="{data(HERE / "art/sky.jpg", "jpeg")}"/>'
    for n in ART:
        w, h = Image.open(HERE / f"art/{n}.png").size
        art += f'<image id="{n}" width="{w}" height="{h}" href="{data(HERE / f"art/{n}.png", "png")}"/>'
    art += "".join(f'<image id="{p.stem}" width="{W}" height="{H}" href="{data(p, "png")}"/>' for p in sorted(plates.glob("*.png")))
    grad = lambda name, stops: f'<radialGradient id="{name}">' + "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops) + "</radialGradient>"
    art += grad("cyan", [(0, "#8ffaff", .85), (.45, "#1fb4cc", .45), (1, "#0b5a78", 0)]) + grad("gold", [(0, "#fff0b8", .9), (.4, "#f2b134", .5), (1, "#8a5a10", 0)]) + grad("white", [(0, "#ffffff", 1), (.4, "#dffbff", .7), (1, "#8fe6f4", 0)])
    art += '<filter id="soft"><feGaussianBlur stdDeviation="5"/></filter><filter id="haze" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>'
    makers = [enough, do_it_myself, the_palm, get_ready, corvus_stop, the_sky_turns, eyes_open, ascends, one_will, stand_against]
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
