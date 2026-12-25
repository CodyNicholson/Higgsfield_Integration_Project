"""Draws this cutscene's storyboard panels: board/shot_NN_start.png and shot_NN_end.png. Free.

    python3 draw.py            # poses the 3D models first (stage.py), then draws
    python3 draw.py --no-3d    # reuses the plates in board/plates/

Krag, the deck and the ship are the game's 3D models, with Krag's portrait for his face.
The captain comes from the finished prologue movie (hero.py), so he looks the same in both.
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
EYES = {"Krag": (286, 205)}  # Where the eyes are in each 512 px portrait.
WIDTH = {"Krag": 1.36}  # How many metres of body a portrait spans.


def shape(d, fill, w=5):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def line(d, colour=INK, w=5):
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def sky(x=-420, y=-200, w=2200):
    return f'<use href="#sky" transform="translate({x} {y}) scale({w / 2048})"/>'


def plate(name):
    return f'<use href="#{name}"/>'


def face(name, x, y, size, turn=0):
    """A portrait with its eyes at (x, y)."""
    ex, ey = EYES[name]
    s = size / 512
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s}) translate({-ex} {-ey})"><use href="#{name}"/></g>'


HERO = {"HeroBack": (180, 66, 373), "HeroSide": (435, 145, 650), "HeroFace": (305, 123, 734)}  # Eyes x and y, and pixels per metre.


def hero(name, x, y, metre, turn=0):
    """The captain, with his eyes at (x, y)."""
    ex, ey, m = HERO[name]
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({metre / m}) translate({-ex} {-ey})"><use href="#{name}"/></g>'


def on_body(shot, name, turn=0, dx=0, dy=0, k=1.0):
    x, y, metre = HEADS[shot][name]
    return face(name, x + dx * metre, y + dy * metre, WIDTH[name] * metre * k, turn)


def puffs(circles, fill, shade):
    out = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="8"/>' for x, y, r in circles)
    out += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>' for x, y, r in circles)
    return out + "".join(f'<circle cx="{x + r * .18}" cy="{y + r * .22}" r="{r * .7}" fill="{shade}"/>' for x, y, r in circles)


def chain(x0, y0, x1, y1, link=26):
    n = int(math.hypot(x1 - x0, y1 - y0) / link)
    a = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return "".join(f'<g transform="translate({x0 + (x1 - x0) * i / n} {y0 + (y1 - y0) * i / n}) rotate({a})"><ellipse rx="{link * .62}" ry="{link * (.34 if i % 2 else .16)}" fill="none" stroke="{INK}" stroke-width="10"/>'
                   f'<ellipse rx="{link * .62}" ry="{link * (.34 if i % 2 else .16)}" fill="none" stroke="#8d929c" stroke-width="5"/></g>' for i in range(n + 1))


def sparks(x, y, r, seed=1):
    rng, out = random.Random(seed), f'<circle cx="{x}" cy="{y}" r="{r * .9}" fill="url(#ember)"/>'
    for i in range(18):
        a, k = rng.uniform(0, 2 * math.pi), rng.uniform(.45, 1.15)
        out += line(f"M{x + r * .2 * math.cos(a)} {y + r * .2 * math.sin(a)} L{x + r * k * math.cos(a)} {y + r * k * math.sin(a)}", rng.choice(["#ffe37a", "#ff9a2b", "#fff6d8"]), rng.choice([3, 5, 7]))
    return out + f'<circle cx="{x}" cy="{y}" r="{r * .16}" fill="#fffbe6"/>'


def splinters(x, y, r, seed=2):
    rng, out = random.Random(seed), ""
    for i in range(15):
        a, k = rng.uniform(-math.pi * .97, -math.pi * .03), rng.uniform(.4, 1.1)
        px, py, t = x + r * k * math.cos(a), y + r * k * math.sin(a), rng.uniform(0, 180)
        out += f'<g transform="translate({px} {py}) rotate({t})">{shape("M-26 -5 L24 -8 L32 2 L-20 7Z", rng.choice(["#7a4526", "#94603a", "#4b4f5a"]), 4)}</g>'
    return puffs([(x - .5 * r, y, .13 * r), (x - .2 * r, y - 6, .17 * r), (x + .15 * r, y - 4, .15 * r), (x + .5 * r, y, .12 * r)], "#6f6550", "#857a60") + out


def bay_glow(x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#ember)" opacity=".75"/>'


def exterior(end):
    s, dx, dy = (1.1, -60, -30) if end else (1.0, 0, 0)
    out = f'<g transform="translate({dx} {dy}) scale({s})">' + sky(-560, -330, 2300)
    out += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#2d3216" stroke-width="16" opacity=".6"/>' for x, y, rx, ry in ((640, 690, 780, 130), (640, 700, 520, 80), (640, 706, 270, 40)))
    out += chain(735, 478, 1330, 760, 24) + plate("maw")
    return out + puffs([(470, 170, 26), (440, 130, 34), (395, 92, 42), (335, 58, 50), (260, 20, 58)], "#4a4a42", "#5d5d52") + "</g>"


def meeting(end):
    n = "wide_end" if end else "wide_start"
    return sky() + plate(n) + bay_glow(1180, 520, 330) + on_body(n, "Krag") + (hero("HeroBack", 190, 262, 520) if end else hero("HeroBack", 262, 252, 440))


def krag_close(end):
    size = 860 if end else 780
    return sky(-700, -260, 2600) + plate("krag_bg") + face("Krag", 800 if end else 815, 285, size) + bay_glow(1240, 760, 420)


def captain_close(end):
    size = 900 if end else 840
    return sky(-300, -260, 2600) + plate("captain_bg") + hero("HeroFace", 470 if end else 455, 262, size * 2)


def slam(end):
    if end:
        x, y, m = HEADS["slam_end"]["Krag"]
        return sky() + plate("slam_end") + hero("HeroSide", 225, 372, 200, -4) + on_body("slam_end", "Krag", -14, 0, .02) + splinters(x - 1.5 * m, y + 1.33 * m, 170) + bay_glow(1250, 640, 260)
    return sky() + plate("slam_start") + hero("HeroSide", 420, 364, 200) + on_body("slam_start", "Krag", -5) + bay_glow(1250, 640, 260)


def clash(end):
    out = sky() + plate("clash") + on_body("clash", "Krag", -4) + hero("HeroSide", 500, 322, 380, 3)
    return out + sparks(640, 265, 190 if end else 120, 5 if end else 1) + bay_glow(1240, 700, 300)


def taunt(end):
    s = 1.06 if end else 1.0
    return f'<g transform="translate({-760 * (s - 1)} {-260 * (s - 1)}) scale({s})">' + sky(-600, -240, 2500) + plate("taunt") + on_body("taunt", "Krag") + bay_glow(1240, 760, 420) + "</g>"


def square_off(end):
    s = 1.0 if end else 1.08
    return f'<g transform="translate({-640 * (s - 1)} {-330 * (s - 1)}) scale({s})">' + sky(-420, -250, 2200) + plate("square_off") + hero("HeroSide", 235, 322, 188) + on_body("square_off", "Krag") + bay_glow(1190, 590, 330) + "</g>"


def main():
    global HEADS
    plates = HERE / "plates"
    if "--no-3d" not in sys.argv:
        run = subprocess.run([BLENDER, "-b", "--factory-startup", "--python-exit-code", "1", "--python", str(HERE / "stage.py"), "--", str(plates)], capture_output=True, text=True)
        if run.returncode:
            sys.exit((run.stdout + run.stderr)[-3000:])
    subprocess.run([sys.executable, str(HERE / "hero.py")], check=True)
    HEADS = json.loads((plates / "heads.json").read_text())
    data = lambda p, kind: f"data:image/{kind};base64,{base64.b64encode(p.read_bytes()).decode()}"
    art = f'<image id="sky" width="2048" height="1024" href="{data(HERE / "art/sky.jpg", "jpeg")}"/>'
    art += "".join(f'<image id="{n}" width="512" height="512" href="{data(HERE / f"art/{n}.png", "png")}"/>' for n in EYES)
    for n in HERO:
        w, h = Image.open(HERE / f"art/{n}.png").size
        art += f'<image id="{n}" width="{w}" height="{h}" href="{data(HERE / f"art/{n}.png", "png")}"/>'
    art += "".join(f'<image id="{p.stem}" width="{W}" height="{H}" href="{data(p, "png")}"/>' for p in sorted(plates.glob("*.png")))
    art += '<radialGradient id="ember"><stop offset="0" stop-color="#ff8a2a" stop-opacity=".7"/><stop offset=".6" stop-color="#ff6a1f" stop-opacity=".25"/><stop offset="1" stop-color="#ff6a1f" stop-opacity="0"/></radialGradient>'
    makers = [exterior, meeting, krag_close, captain_close, slam, clash, taunt, square_off]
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
