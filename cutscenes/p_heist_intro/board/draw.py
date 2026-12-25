"""Draws the heist's storyboard panels. Free. Uses frames from the demo (heist.mp4), the game's portraits and simple shapes."""

import base64
import math
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
INK, W, H = "#0f1730", 1280, 720


def shape(d, fill, w=5, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def line(d, colour, w):
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 9}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linecap="round"/>'


def tint(colour, amount, mode="normal"):
    return f'<rect width="{W}" height="{H}" fill="{colour}" opacity="{amount}" style="mix-blend-mode:{mode}"/>'


def glow(x, y, r, name="amber", amount=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{name})" opacity="{amount}" style="mix-blend-mode:screen"/>'


def plate(name, x=0, y=0, w=1280, flip=False, css="", mask=""):
    """A crop of a demo frame, filling the panel."""
    turn = 'transform="translate(1280 0) scale(-1 1)"' if flip else ""
    return (f'<g {f"mask=\'url(#{mask})\'" if mask else ""}><svg width="{W}" height="{H}" viewBox="{x} {y} {w} {w * 9 / 16}">'
            f'<g {turn}><use href="#demo_{name}" style="filter:{css or "none"}"/></g></svg></g>')


def art(name, x, y, size, flip=False, css="", turn=0):
    side = -1 if flip else 1
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({side * size / 512} {size / 512}) translate(-256 -256)"><use href="#{name}" style="filter:{css or "none"}"/></g>'


def beam(x, y, angle, spread=7, length=1500, amount=.4):
    a, b = math.radians(angle - spread), math.radians(angle + spread)
    return (f'<path d="M{x} {y} L{x + length * math.cos(a)} {y + length * math.sin(a)} L{x + length * math.cos(b)} {y + length * math.sin(b)}Z" '
            f'fill="#ffc861" opacity="{amount}" style="mix-blend-mode:screen;filter:blur(5px)"/>')


def cloud(x, y, s, fill="#33476f"):
    return "".join(f'<circle cx="{x + a * s}" cy="{y + b * s}" r="{r * s}" fill="{fill}"/>' for a, b, r in [(-90, 14, 44), (-20, -12, 62), (60, 0, 54), (124, 20, 36), (20, 30, 60)])


def musket(x, y, length, turn):
    """Butt at (x, y), barrel along +x before turning."""
    k = length / 700
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})">' + shape("M150 -9 H700 V9 H150Z", "#8d97a8")
            + shape("M0 -34 L120 -22 L230 -16 L520 -12 V18 L230 22 L150 26 L10 40Z", "#8a5330") + shape("M190 -30 h54 v22 h-54Z", "#c99a3a", 4)
            + shape("M330 -16 h22 v38 h-22Z M470 -14 h22 v34 h-22Z", "#c99a3a", 4) + "</g>")


def guard(x, feet, s, lamp=False, rim="#ffb84a"):
    """A dark foreground silhouette with a warm edge."""
    d = "M-62 -560 Q0 -580 62 -560 L54 -430 L78 -414 L44 -404 L42 -350 L132 -300 L150 0 H-150 L-132 -300 L-42 -350 L-44 -404 L-60 -414 L-54 -430Z"
    out = f'<g transform="translate({x} {feet}) scale({s})"><path d="M96 -40 L118 -760" stroke="#0a1024" stroke-width="16"/><path d="{d}" fill="#0a1024" stroke="{rim}" stroke-width="5"/></g>'
    if lamp:
        lx, ly = x + 190 * s, feet - 190 * s
        out += glow(lx, ly, 420 * s) + shape(f"M{lx - 26 * s} {ly - 44 * s} h{52 * s} l{8 * s} {84 * s} h{-68 * s}Z", "#ffdf8a", 6) + line(f"M{lx} {ly - 90 * s} V{ly - 50 * s}", "#6d5632", 3)
    return out


def hand(x, y, s=1.0, closed=True):
    """Morrow's glove, green sleeve, gold cuff and lace, coming in from the right."""
    out = f'<g transform="translate({x} {y}) scale({s})">'
    out += shape("M190 -92 L620 -190 V150 L190 96Z", "#1f6b3c", 8) + shape("M160 -104 H214 V108 H160Z", "#e0ad3e", 7)
    out += shape("M108 -84 q16 -22 32 0 q14 -20 28 0 V92 q-14 20 -28 0 q-16 22 -32 0Z", "#f4efe2", 6)
    out += shape("M-10 -66 Q60 -96 122 -70 V70 Q60 92 6 66Z", "#5b3a24", 7)
    if closed:
        out += "".join(shape(f"M{-62 + 6 * i} {-58 + 32 * i} q-16 14 0 28 h78 q14 -14 0 -28Z", "#6a452b", 6) for i in range(4))
        return out + shape("M10 -78 Q-46 -104 -76 -74 q-6 20 16 24 L30 -40Z", "#6a452b", 6) + "</g>"
    out += "".join(shape(f"M10 {-60 + 34 * i} L{-120 - 14 * (i % 2)} {-86 + 46 * i} q-20 14 0 28 L10 {-32 + 34 * i}Z", "#6a452b", 6) for i in range(4))
    return out + shape("M40 -74 L-30 -150 q22 -18 38 0 L84 -76Z", "#6a452b", 6) + "</g>"


def prize(end):
    out = f'<rect width="{W}" height="{H}" fill="url(#night)"/>'
    out += '<g fill="#fff">' + "".join(f'<circle cx="{(i * 197) % 640}" cy="{(i * 83) % 330}" r="{1 + i % 2}" opacity=".7"/>' for i in range(40)) + "</g>"
    x, y, w = (240, 60, 1040) if not end else (330, 75, 950)
    out += plate("island", x, y, w, mask="left")
    out += glow(870, 520, 240, "cyan", .7)
    out += beam(660, 330, 200 if not end else 160) + beam(1180, 330, -40 if not end else -15)
    out += "".join(cloud(a, b, c, f) for a, b, c, f in [(80, 690, 1.6, "#2b3d63"), (420, 716, 1.5, "#33476f"), (760, 730, 1.5, "#2b3d63"), (1120, 722, 1.6, "#33476f")])
    ship = "brightness(.5) saturate(.75)"
    out += art("SovereignGale", 170, 450, 130, css=ship) + cloud(150, 540, .7, "#40557f") if not end else art("SovereignGale", 360, 390, 165, css="brightness(.36) saturate(.6)") + cloud(110, 640, 1.0, "#40557f")
    return out


def ropes(end):
    if not end:
        return plate("ropes1", 330, 60, 560, css="contrast(1.1) brightness(1.15)") + beam(40, 1000, -84, 5)
    return plate("ropes2", 330, 95, 780, css="contrast(1.1) brightness(1.15)") + beam(-300, 690, -1, 2.4, 2200, .75)


def landing(end):
    return plate("landing", *((170, 170, 860) if end else (80, 120, 1060)), css="contrast(1.12) brightness(1.2)")


def patrol(end):
    out = plate("patrol", 0, 30, 890, css=f"brightness({.68 if end else .62}) saturate(.75)") + tint("#1c3a86", .4, "multiply")
    if not end:
        return out + glow(330, 440, 560, amount=.85) + guard(40, 790, 1.12) + guard(300, 800, 1.05, lamp=True)
    out += glow(1130, 460, 420, amount=.8)
    arm = line("M640 400 Q520 330 360 372", "#1f6b3c", 58) + shape("M390 334 L352 340 V404 L394 398Z", "#e0ad3e") + shape("M354 338 Q290 330 268 362 Q276 402 352 402Z", "#5b3a24")
    return out + arm + guard(1010, 790, 1.08, lamp=True) + guard(1250, 800, 1.12)


def alcove(end):
    return plate("alcove", *((60, 120, 900) if end else (0, 0, 1280)), flip=True, css="contrast(1.05) saturate(1.1)") + tint("#ffb347", .06, "screen")


def lift(end):
    out = plate("keys2" if end else "keys1", 0, 0, 1280)
    return out + (musket(1085, 800, 800, -73) if end else musket(1090, 800, 800, -88))


def catch(end):
    out = f'<rect width="{W}" height="{H}" fill="#1a2340"/>'
    out += "".join(shape(f"M{x} 330 h360 L{x + 420 + (x - 500) * .4} 720 h-520Z", c, 6) for x, c in [(-380, "#575063"), (-10, "#6b5d5c"), (360, "#7a6656"), (730, "#6b5d5c"), (1100, "#4a4a63")])
    out += f'<path d="M-60 500 H1340" stroke="{INK}" stroke-width="7"/>' + shape("M-20 -20 H190 V330 H-20Z", "#5a3322", 8) + shape("M60 330 h70 v120 h-90Z", "#7a4a2c", 7)
    out += glow(300, 300, 720, amount=.7)
    if not end:
        return out + musket(1010, 130, 860, 158) + hand(1230, 330, .9, closed=False)
    out += f'<ellipse cx="560" cy="618" rx="470" ry="20" fill="{INK}" opacity=".55"/>'
    return out + musket(1130, 520, 960, 176) + hand(700, 545, 1.05) + "".join(f'<circle cx="{250 + 83 * i}" cy="{330 + (i * 71) % 190}" r="4" fill="#ffe2a0" opacity=".7"/>' for i in range(8))


def breath(end):
    out = plate("keys2", 0, 0, 1280, css="brightness(.95)") + f'<rect x="900" width="380" height="{H}" fill="#2a1d18" opacity=".55" style="filter:blur(50px)"/>'
    out += musket(1235, 760, 800, -101)
    out += art("Morrow", 1050, 480, 500, css="sepia(.18)") + glow(960, 330, 420, amount=.28)
    return out if end else out + tint("#14204a", .28, "multiply")


def lock(end):
    out = plate("lock", *((190, 60, 930) if end else (0, 0, 1280)))
    return out + (glow(640, 340, 560, "cyan", .5) if end else tint("#14204a", .3, "multiply"))


def opens(end):
    if not end:
        return plate("door1") + tint("#14204a", .25, "multiply")
    return plate("door2", css="brightness(1.25)") + glow(690, 330, 900, "gold") + glow(690, 330, 620, "gold")


def person(name, x, feet, size, coat, legs, flip=False):
    out = "".join(line(f"M{x + s * .15 * size} {feet - .45 * size} L{x + s * .18 * size} {feet}", legs, .16 * size) for s in (-1, 1))
    out += shape(f"M{x - .33 * size} {feet - 1.2 * size} H{x + .33 * size} L{x + .4 * size} {feet - .4 * size} H{x - .4 * size}Z", coat)
    return out + art(name, x, feet - 1.62 * size, size, flip, "sepia(.35) saturate(1.3) brightness(1.08)")


def gold(end):
    out = f'<rect width="{W}" height="{H}" fill="#3a2a1c"/>' + plate("gold", 0, 0, 1280, css="blur(7px) brightness(.55)")
    out += '<circle cx="640" cy="330" r="352" fill="#a8772f" stroke="#0f1730" stroke-width="8"/><circle cx="640" cy="330" r="300" fill="url(#hall)" stroke="#0f1730" stroke-width="8"/>'
    out += "".join(f'<circle cx="{640 + 326 * math.cos(i * math.pi / 12)}" cy="{330 + 326 * math.sin(i * math.pi / 12)}" r="9" fill="#e6bd62" stroke="#0f1730" stroke-width="4"/>' for i in range(24))
    out += shape("M340 640 L940 640 L1080 720 H200Z", "#c9973f")
    size, feet = (400, 1010) if end else (290, 800)
    out += person("Vane", 450, feet, size, "#2a3352", "#3b3027") + person("Morrow", 830, feet, size, "#1f6b3c", "#7d6b49")
    out += plate("gold", 0, 0, 1280, mask="piles")
    if end:
        out += shape("M610 560 l70 -16 l22 14 l-4 26 l-70 16 l-20 -14Z", "#ffd34f")
    return out + glow(640, 720, 900, "gold", .5 if end else .85) + ("" if end else tint("#ffe9a8", .22, "screen"))


def core(x, y, size, amount=.9):
    return glow(x, y, size * .95, "cyan", amount) + art("LiftCore", x, y, size, css="brightness(1.25) saturate(1.5)") + glow(x, y, size * .4, "cyan", amount * .6)


def cradle(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})">' + shape("M-90 0 L-70 46 H70 L90 0Z", "#a8772f") + shape("M-96 -10 a96 20 0 0 0 192 0 a96 20 0 0 0 -192 0Z", "#d9a441") + shape("M-60 -10 a60 11 0 0 0 120 0 a60 11 0 0 0 -120 0Z", "#6b4a1e", 4) + "</g>"


def cores(end):
    out = plate("gold", 560, 120, 560, css="blur(9px) brightness(.8)") + tint("#101a3a", .35, "multiply")
    out += shape("M-20 560 H760 V612 H-20Z", "#3a2a26", 7) + shape("M-20 612 H740 V740 H-20Z", "#271d22", 7)
    out += "".join(cradle(x, 548, .9) for x in (110, 320, 530)) + core(110, 420, 250) + core(320, 420, 250)
    out += art("Morrow", 960, 400, 700, css="brightness(.95)") + glow(790, 380, 520, "cyan", .75 if end else .4)
    if not end:
        return out + core(530, 420, 250)
    glove = shape("M610 420 Q650 330 700 352 Q726 372 712 440 L690 500 L620 480Z", "#5b3a24", 7)
    return out + core(560, 300, 270, 1) + line("M900 700 L720 460", "#1f6b3c", 74) + glove


def alarm(end):
    out = plate("gold", 330, 150, 700, css="blur(8px) brightness(.85)") + shape("M-20 470 H1300 V740 H-20Z", "#33262a", 8) + shape("M-20 470 H1300 V505 H-20Z", "#4a3732", 6)
    rise = 34 if end else 0
    out += shape("M330 540 L380 670 H740 L790 540Z", "#a8772f", 8) + shape("M320 520 a240 52 0 0 0 480 0 a240 52 0 0 0 -480 0Z", "#d9a441", 8) + shape("M390 520 a170 32 0 0 0 340 0 a170 32 0 0 0 -340 0Z", "#4a3216", 6)
    out += shape(f"M440 {518 - rise} v{rise + 6} a120 22 0 0 0 240 0 v-{rise + 6}Z", "#8a6428", 6) + shape(f"M440 {516 - rise} a120 22 0 0 0 240 0 a120 22 0 0 0 -240 0Z", "#f0c765", 6)
    lamp, tone = ("#ff3b2a", "red") if end else ("#ffc04a", "amber")
    out += shape("M930 560 H1090 V600 H930Z", "#a8772f", 7) + shape("M950 560 a60 64 0 0 1 120 0Z", lamp, 7) + glow(1010, 530, 620 if end else 220, tone, .95)
    return out + (tint("#ff2a1a", .3, "multiply") if end else "")


PANELS = [prize, ropes, landing, patrol, alcove, lift, catch, breath, lock, opens, gold, cores, alarm]


def main():
    def image(path):
        w, h = (1280, 720) if path.stem.startswith("demo_") else (512, 512)
        return f'<image id="{path.stem}" width="{w}" height="{h}" href="data:image/{"png" if path.suffix == ".png" else "jpeg"};base64,{base64.b64encode(path.read_bytes()).decode()}"/>'

    def fade(name, stops):
        return f'<radialGradient id="{name}">' + "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops) + "</radialGradient>"

    defs = "".join(image(p) for p in sorted((HERE / "art").glob("*.png")))
    defs += fade("amber", [(0, "#ffc861", .85), (.5, "#ff9d3a", .35), (1, "#ff8a2a", 0)]) + fade("cyan", [(0, "#8ffaff", .9), (.5, "#22c6d8", .35), (1, "#22c6d8", 0)])
    defs += fade("gold", [(0, "#fff6cf", 1), (.5, "#ffd46a", .75), (1, "#ffb84a", 0)]) + fade("red", [(0, "#ff5a40", .9), (.5, "#ff2a1a", .4), (1, "#ff2a1a", 0)])
    defs += fade("hall", [(0, "#33508f", 1), (1, "#111c3c", 1)])
    defs += '<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1733"/><stop offset="1" stop-color="#34497a"/></linearGradient>'
    defs += '<linearGradient id="side"><stop offset=".27" stop-color="#000"/><stop offset=".42" stop-color="#fff"/></linearGradient><mask id="left"><rect width="1280" height="720" fill="url(#side)"/></mask>'
    defs += '<filter id="soft"><feGaussianBlur stdDeviation="14"/></filter><mask id="piles"><g fill="#fff" filter="url(#soft)"><path d="M0 330 L250 350 L340 600 L330 720 H0Z"/><path d="M1280 330 L1010 350 L900 600 L910 720 H1280Z"/></g></mask>'

    def draw(job):
        name, svg = job
        with tempfile.TemporaryDirectory() as temp:
            page = Path(temp) / "page.html"
            page.write_text(f'<style>*{{margin:0}}svg{{display:block}}</style><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{defs}</defs>{svg}</svg>')
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={temp}/profile", f"--window-size={W},{H}",
                            f"--screenshot={HERE / name}", f"file://{page}"], check=True, capture_output=True, timeout=50)

    jobs = [(f"shot_{n:02d}_{side}.png", panel(side == "end")) for n, panel in enumerate(PANELS, 1) for side in ("start", "end")]
    with ThreadPoolExecutor(5) as pool:
        list(pool.map(draw, jobs))
    print(f"Drew {len(jobs)} panels in {HERE}")


if __name__ == "__main__":
    main()
