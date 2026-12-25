"""Draws this cutscene's storyboard panels: board/shot_NN_start.png and shot_NN_end.png. Free.

    python3 draw.py            # renders the 3D plates first (stage.py), then draws
    python3 draw.py --no-3d    # reuses the plates in board/plates/

The room, guards and ships are the game's 3D models. Faces are the game's portraits.
The captain comes from the finished prologue movie (captain.py for his face, a1_krag_dead_weight/stills/shot_02.png for his back).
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
ART = ("CassianAdmiral", "Mirren", "Odessa", "Tobin", "HeroLeft", "HeroSword", "Hat")
EYES = {"CassianAdmiral": (290, 191), "Mirren": (270, 214), "Odessa": (279, 199), "Tobin": (290, 208), "HeroLeft": (280, 354)}
WHITE, CAPE, NAVY = "#e9e6dc", "#6d1426", "#20293c"


def shape(d, fill, w=5):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def line(d, colour=INK, w=5):
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def limb(d, colour, w):
    return line(d, INK, w + 9) + line(d, colour, w)


def put(name, x, y, s):
    """A cut-out with its eyes at (x, y)."""
    ex, ey = EYES[name]
    return f'<g transform="translate({x} {y}) scale({s}) translate({-ex} {-ey})"><use href="#{name}"/></g>'


def glow(x, y, r, name="lamp", a=1.0):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{name})" opacity="{a}"/>'


def zoom(svg, s, x=640, y=330):
    return f'<g transform="translate({x * (1 - s)} {y * (1 - s)}) scale({s})">{svg}</g>'


def plate(name, s=1.0, x=0, y=0, clip=""):
    return f'<rect width="1280" height="720" fill="#2a1d1a" opacity="{0 if clip or name == "gale" else 1}"/><g transform="translate({x} {y}) scale({s})"><g {clip}><use href="#{name}"/></g></g>'


def chain(x0, y0, x1, y1, link=16, w=7):
    n, a = max(2, int(math.hypot(x1 - x0, y1 - y0) / link)), math.degrees(math.atan2(y1 - y0, x1 - x0))
    out = ""
    for i in range(n + 1):
        ry = link * (.34 if i % 2 else .16)
        out += (f'<g transform="translate({x0 + (x1 - x0) * i / n} {y0 + (y1 - y0) * i / n}) rotate({a})"><ellipse rx="{link * .62}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="{w}"/>'
                f'<ellipse rx="{link * .62}" ry="{ry}" fill="none" stroke="#a7adb8" stroke-width="{w / 2}"/></g>')
    return out


def hat(x, y, w, turn=0):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({w / 430})"><use href="#Hat"/></g>'


def goblet(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})">{shape("M-20 -44 L20 -44 L12 -8 L5 0 L5 22 L20 32 L-20 32 L-5 22 L-5 0 L-12 -8Z", "#d9a441", 4)}{shape("M-20 -44 L20 -44 L18 -34 L-18 -34Z", "#5b0f1f", 3)}</g>'


def chair_hand(x, y, s, edge):
    """The one part of Cassian that shows before the chair turns: a white sleeve with a blue and gold cuff on the arm of the chair."""
    return (f'<clipPath id="arm{edge}"><path d="M{edge} 0 H1280 V720 H{edge}Z"/></clipPath><g clip-path="url(#arm{edge})"><g transform="translate({x} {y}) scale({s})">' + shape("M-70 14 L96 14 L96 44 L-70 44Z", CAPE) + limb("M-60 -22 L22 0", WHITE, 44) + shape("M12 -26 L48 -18 L44 26 L8 20Z", "#2b4a94", 4)
            + line("M46 -18 L42 26", "#f2b134", 7) + shape("M48 -14 C74 -18 98 -8 100 6 C100 18 72 22 46 20Z", "#d08c62", 4) + "</g></g>")


def admiral(x, y, s, cape=True, hand=""):
    """Cassian from the waist up. His portrait stops at the medals, so the coat and cape below are drawn."""
    bx, by = x - EYES["CassianAdmiral"][0] * s, y - EYES["CassianAdmiral"][1] * s
    p = lambda *q: " L".join(f"{bx + u * s:.0f} {by + v * s:.0f}" for u, v in q)
    back = shape("M" + p((30, 400), (-34, 560), (-60, 900), (590, 900), (556, 560), (486, 400)) + "Z", CAPE) if cape else ""
    coat = shape("M" + p((22, 492), (4, 640), (70, 900), (450, 900), (520, 640), (496, 492)) + "Z", WHITE) + shape("M" + p((190, 500), (180, 900), (352, 900), (360, 500)) + "Z", "#2b4a94")
    return back + coat + put("CassianAdmiral", x, y, s) + hand


def harness(x, y, s, power=1.0):
    """The Prime Core harness: a brass frame strapped across his chest, holding a glowing cyan core."""
    out = glow(x, y, 330 * s, "cyan", .95 * power)
    out += line(f"M{x - 150 * s} {y - 60 * s} L{x - 50 * s} {y - 10 * s} M{x + 150 * s} {y - 60 * s} L{x + 50 * s} {y - 10 * s}", INK, 28 * s) + line(f"M{x - 150 * s} {y - 60 * s} L{x - 50 * s} {y - 10 * s} M{x + 150 * s} {y - 60 * s} L{x + 50 * s} {y - 10 * s}", "#6b4529", 17 * s)
    out += f'<g transform="translate({x} {y}) scale({s})">' + shape("M-62 -50 L62 -50 L74 0 L62 52 L-62 52 L-74 0Z", "#b8863a") + '<circle r="42" fill="#0f3440" stroke="#141d36" stroke-width="6"/><circle r="33" fill="#49e8f4"/><circle r="17" fill="#eaffff"/>'
    return out + "".join(f'<circle cx="{u}" cy="{v}" r="6" fill="#f2d07a" stroke="{INK}" stroke-width="3"/>' for u in (-52, 52) for v in (-38, 40)) + "</g>"


def bolts(x, y, r, seed=1, n=7):
    rng, out = random.Random(seed), ""
    for i in range(n):
        a, d, px, py = 2 * math.pi * i / n + rng.uniform(-.3, .3), f"M{x} {y}", x, y
        for k in (.35, .55, .8, 1):
            px, py = x + r * k * math.cos(a + rng.uniform(-.25, .25)), y + r * k * math.sin(a + rng.uniform(-.25, .25))
            d += f" L{px:.0f} {py:.0f}"
        out += line(d, "#3fd8ee", 8) + line(d, "#f2ffff", 3)
    return out


def captain_back(end, y=150, s=.95, x=850):
    k = 1.08 if end else 1
    return f'<g transform="translate({x - 26 * (k - 1) / .08} {y}) scale({s * k})"><use href="#HeroSword"/></g>'


def the_room(end):
    room = plate("room") + chair_hand(840, 372, .5, 814) + hat(478, 334, 130, -4) + glow(545, 150, 420, "lamp", .5)
    return zoom(room, 1.07 if end else 1, 700, 330) + captain_back(end)


DESK = 'clip-path="url(#desk)"'


def the_chair(end):
    s = 1.5 if not end else 1.58
    x, y = 480 - 717 * s, 60 - 210 * s
    out = plate("desk_bg", s, x, y) + glow(480, 180, 620, "lamp", .45)
    if end:
        out += admiral(482, 222, 1.02)
    else:
        out += chair_hand(750, 400, 1.35, 698)
    return out + plate("desk_bg", s, x, y, DESK) + hat(24, 470, 290, -5)


def captain_face(size, x, y, cool=True):
    s = size
    p = lambda u, v: f"{x + (u - 280) * s:.0f} {y + (v - 354) * s:.0f}"
    left = shape(f"M{p(60, 342)} C{p(-40, 350)} {p(-110, 420)} {p(-130, 560)} L{p(-150, 1100)} L{p(300, 1100)} L{p(300, 400)}Z", "#1f232c")
    right = shape(f"M{p(600, 470)} C{p(680, 520)} {p(740, 620)} {p(770, 1100)} L{p(250, 1100)} L{p(300, 600)}Z", "#232836")
    body = left + right
    return plate("captain_bg", 1.25, -190, -110) + '<rect width="1280" height="720" fill="#101c3a" opacity=".32"/>' + glow(0, 330, 520, "lamp", .55) + body + put("HeroLeft", x, y, s)


def they_told_me(end):
    return zoom(captain_face(.86, 840, 292), 1.05 if end else 1, 840, 292)


def the_pardon(end):
    out = plate("window_bg", 1.12, -60, -60) + glow(420, 200, 640, "lamp", .5)
    return out + admiral(420 if not end else 450, 214 if not end else 218, 1.14 if not end else 1.28) + hat(800, 496, 280, 3)


def the_others(end):
    return zoom(captain_face(1.08, 810, 300), 1.1 if end else 1, 810, 300)


def the_gale(end):
    p = POINTS["gale"]
    out = '<g transform="translate(-300 -215) scale(1.02)"><use href="#sky"/></g>' + glow(330, 40, 380, "moon", .8)
    for a, b in (("left", "stern"), ("right", "bow"), ("left", "bow"), ("right", "stern")):
        out += chain(*p[a], *p[b], 17, 7) if (a, b) in (("left", "stern"), ("right", "bow")) else ""
    out += plate("gale")
    out += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity=".92"/>' for x, y, rx, ry, c in
                   ((180, 700, 330, 80, "#2c2f63"), (620, 716, 360, 74, "#383c78"), (1080, 700, 340, 84, "#2c2f63"), (420, 660, 120, 30, "#4a4f92"), (980, 640, 130, 28, "#4a4f92")))
    return zoom(out, 1.1 if end else 1, 640, 400)


def the_hold(end):
    out = f'<rect width="{W}" height="{H}" fill="#161a26"/>' + "".join(shape(f"M{x} -10 H{x + 100} V730 H{x}Z", "#241f22", 4) for x in range(-20, 1300, 106))
    out += shape("M-10 70 H1290 V118 H-10Z", "#33292a") + shape("M-10 600 H1290 V740 H-10Z", "#1d191c")
    out += glow(640, 300, 640 if end else 520, "cyan", 1 if end else .8)
    out += shape("M640 30 L716 120 L730 420 L640 540 L550 420 L564 120Z", "#2fd3e4") + shape("M640 30 L664 160 L652 420 L640 540 L596 410 L594 150Z", "#a7fbff", 3)
    out += f'<ellipse cx="640" cy="446" rx="150" ry="32" fill="none" stroke="{INK}" stroke-width="34"/><ellipse cx="640" cy="446" rx="150" ry="32" fill="none" stroke="#b8863a" stroke-width="22"/>'
    who = put("Tobin", 215, 270, .86) + put("Mirren", 1070, 286, .84) + put("Odessa", 460, 262, .8)
    body = shape("M20 520 L400 520 L420 760 L0 760Z", "#22335c") + shape("M850 536 L1262 536 L1280 760 L830 760Z", "#7a4a2b") + shape("M260 486 L610 486 L630 760 L240 760Z", "#6d6244")
    mouth = f'<g transform="translate(1070 286) scale(.84) translate(-270 -214)"><path d="M240 262 Q290 252 334 264 L330 296 Q312 324 284 324 Q258 316 240 284Z" fill="#efb48f"/><path d="M262 296 q26 -10 50 0" fill="none" stroke="#5a2f22" stroke-width="5" stroke-linecap="round"/></g>'
    irons = "".join(shape(f"M{x - 62} {y} q62 26 124 0 l0 26 q-62 26 -124 0Z", "#7b818d", 5) + chain(x + (50 if tx > x else -50), y + 16, tx, ty, 22, 9) for x, y, tx, ty in ((212, 442, 352, 96), (1042, 456, 792, 450), (452, 436, 566, 452)))
    return zoom(out + body + who + mouth + irons + glow(640, 300, 420, "cyan", .3), 1.05 if end else 1, 640, 300)


def the_barge(end):
    front = f'<g filter="url(#soft)">{shape("M-60 760 L-60 330 C60 250 210 280 262 400 L300 760Z", WHITE)}{shape("M-60 760 L-60 420 C0 440 60 560 80 760Z", CAPE)}{shape("M120 330 C190 270 300 300 322 372 L300 400 C250 350 190 350 130 384Z", "#d9a441")}' + "".join(line(f"M{150 + 24 * i} {378 - 4 * abs(3 - i)} L{148 + 26 * i} {470 - 5 * abs(3 - i)}", "#b8863a", 15) for i in range(7)) + "</g>"
    s = 1.36 if not end else 1.46
    return captain_face(s, 815, 262) + front


def the_harness(end):
    out = plate("window_bg", 1.3, -110, -130) + glow(420, 160, 640, "lamp", .3 if end else .5)
    if not end:
        grip = limb("M690 720 L668 600 L560 508", WHITE, 74) + shape("M584 480 L616 520 L584 552 L548 512Z", "#2b4a94") + f'<circle cx="545" cy="494" r="34" fill="#d08c62" stroke="{INK}" stroke-width="5"/>'
        return out + admiral(430, 176, 1.24) + grip + glow(470, 560, 130, "cyan", .5)
    grip = limb("M760 730 L742 600 L668 500", WHITE, 74) + shape("M690 470 L722 512 L690 544 L654 502Z", "#2b4a94") + f'<circle cx="650" cy="486" r="34" fill="#d08c62" stroke="{INK}" stroke-width="5"/>'
    open_coat = shape("M330 440 L590 440 L640 520 L618 760 L322 760 L300 520Z", "#1b2230") + shape("M590 440 L668 470 L640 760 L596 760Z", "#2b4a94") + shape("M330 440 L286 470 L300 760 L340 760Z", "#2b4a94")
    return out + admiral(430, 176, 1.24) + open_coat + harness(462, 500, .92) + bolts(462, 500, 190, 4) + grip + glow(440, 330, 300, "cyan", .55)


def the_offer(end):
    """The barge shot again, with the harness lighting his face from the left."""
    return zoom(the_barge(True), 1.1 if end else 1, 815, 262) + f'<rect width="{W}" height="{H}" fill="#06263f" opacity=".42"/>' + glow(330, 380, 760, "cyan", .85)


def closing(end):
    name = "closing_end" if end else "closing_start"
    x, y = POINTS[name]["Cassian"]
    m = y - POINTS[name]["Cassian_up"][1]
    hair = f'<ellipse cx="{x}" cy="{y - .06 * m}" rx="{.15 * m}" ry="{.2 * m}" fill="#8d929c" stroke="{INK}" stroke-width="4"/>' + shape(f"M{x - .17 * m} {y + .06 * m} L{x + .17 * m} {y + .06 * m} L{x + .2 * m} {y + .28 * m} L{x - .2 * m} {y + .28 * m}Z", "#2b4a94", 3)
    k = m / 1.0
    cape = shape(f"M{x - .26 * k} {y + .24 * k} L{x + .26 * k} {y + .24 * k} L{x + .4 * k} {y + 1.02 * k} L{x - .4 * k} {y + 1.02 * k}Z", CAPE, 4)
    room = plate(name) + '<g clip-path="url(#over_desk)">' + cape + hair + "</g>" + hat(478 if not end else 700, 334 if not end else 340, 130, -4) + glow(545, 150, 420, "lamp", .5)
    return room + captain_back(end)


def main():
    global POINTS
    plates = HERE / "plates"
    if "--no-3d" not in sys.argv:
        run = subprocess.run([BLENDER, "-b", "--factory-startup", "--python-exit-code", "1", "--python", str(HERE / "stage.py"), "--", str(plates)], capture_output=True, text=True)
        if run.returncode:
            sys.exit((run.stdout + run.stderr)[-3000:])
    subprocess.run([sys.executable, str(HERE / "captain.py")], check=True)
    POINTS = json.loads((plates / "points.json").read_text())
    data = lambda p, kind: f"data:image/{kind};base64,{base64.b64encode(p.read_bytes()).decode()}"
    art = f'<image id="sky" width="2048" height="1024" href="{data(HERE / "art/sky.jpg", "jpeg")}"/>'
    for n in ART:
        w, h = Image.open(HERE / f"art/{n}.png").size
        art += f'<image id="{n}" width="{w}" height="{h}" href="{data(HERE / f"art/{n}.png", "png")}"/>'
    art += "".join(f'<image id="{p.stem}" width="{W}" height="{H}" href="{data(p, "png")}"/>' for p in sorted(plates.glob("*.png")))
    grad = lambda name, stops: f'<radialGradient id="{name}">' + "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops) + "</radialGradient>"
    art += grad("lamp", [(0, "#ffd98a", .6), (.6, "#ffb347", .2), (1, "#ffb347", 0)]) + grad("cyan", [(0, "#8ffaff", .85), (.5, "#22c6d8", .4), (1, "#22c6d8", 0)]) + grad("moon", [(0, "#dfe6ff", .7), (1, "#8fa0ff", 0)])
    art += '<filter id="soft"><feGaussianBlur stdDeviation="5"/></filter>'
    art += '<clipPath id="desk"><path d="M-20 580 L0 577 L190 527 L560 543 L870 560 L1280 585 V720 H-20Z"/></clipPath>'
    art += '<clipPath id="over_desk"><path d="M0 0 H1280 V720 H920 V398 L500 378 L460 396 L460 720 H0Z"/></clipPath>'
    makers = [the_room, the_chair, they_told_me, the_pardon, the_others, the_gale, the_hold, the_barge, the_harness, the_offer, closing]
    frames = [(f"shot_{n:02d}_{side}.png", make(side == "end")) for n, make in enumerate(makers, 1) for side in ("start", "end")]
    page = f'<style>*{{margin:0}}svg{{display:block}}</style><svg width="0" height="0"><defs>{art}</defs></svg>'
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
