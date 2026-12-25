#!/usr/bin/env python3
"""Turns a cutscene's shot list and panels into storyboard.html, plus moving panels for an animatic. Never spends credits.

Needs board/shot_NN_start.png and shot_NN_end.png for each shot, and a "board" note on each shot in cutscene.json.
"""

import base64
import html
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import cutscene
from cutscene import CONFIG, CutsceneError, length, load, run, tails

E = html.escape


def panels(folder, shot):
    paths = [folder / "board" / f"shot_{shot['id']:02d}_{side}.png" for side in ("start", "end")]
    for path in paths:
        if not path.exists():
            raise CutsceneError(f"Missing panel {path}")
    return paths


def move(folder, shot, tail):
    """One moving panel per shot: hold the first, blend to the last, with the planned push or pull."""
    cutscene.camera_move(*panels(folder, shot), shot["board"], shot["duration"] + tail, folder / "board" / f"shot_{shot['id']:02d}.mp4")


def picture(path, width=880):
    jpg = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={width}:-1", "-q:v", "4", "-f", "mjpeg", "-"], capture_output=True, check=True).stdout
    return "data:image/jpeg;base64," + base64.b64encode(jpg).decode()


def clock(seconds):
    return f"{int(seconds // 60)}:{seconds % 60:05.2f}"


def frame(src, side, shot, label):
    arrows = "".join(
        f'<path d="{d}" class="halo"/><path d="{d}" marker-end="url(#tip)" class="arrow"/>'
        for where, d, _ in shot["board"].get("arrows", []) if where == side)
    notes = ", ".join(text for where, _, text in shot["board"].get("arrows", []) if where == side)
    return (f'<figure><div class="frame"><img src="{src}" alt="Shot {shot["id"]} {side}: {E(shot["board"][side])}"><svg viewBox="0 0 1280 720">{arrows}</svg></div>'
            f'<figcaption><b>{label}</b> {E(shot["board"][side])}{f" <i>Arrow: {E(notes)}.</i>" if notes else ""}</figcaption></figure>')


def questions(folder):
    text = (folder / "brief.md").read_text(encoding="utf-8")
    found = re.search(r"## Open questions\n(.*?)(\n## |\Z)", text, re.S)
    items = re.findall(r"^\d+\. \*\*(.+?)\*\*\s*(.*?)\s*\*Suggested:\*\s*(.+)$", found.group(1), re.M) if found else []
    return "".join(f"<li><b>{E(q)}</b><p>{E(body)}</p><p class='pick'>Suggested: {E(pick)}</p></li>" for q, body, pick in items)


def facts(folder):
    lines = (folder / "brief.md").read_text(encoding="utf-8").split("\n## ")[0]
    code = lambda t: re.sub(r"`(.+?)`", r"<code>\1</code>", E(t))
    return "".join(f"<dt>{E(k)}</dt><dd>{code(v)}</dd>" for k, v in re.findall(r"^- \*\*(.+?):\*\* (.+)$", lines, re.M))


def table(folder, title):
    """An optional table in brief.md."""
    text = (folder / "brief.md").read_text(encoding="utf-8")
    found = re.search(r"## " + title + r"\n(.*?)(\n## |\Z)", text, re.S)
    rows = [[E(cell.strip()) for cell in row.strip("|").split("|")] for row in re.findall(r"^\|.*\|$", found.group(1), re.M)] if found else []
    if not rows:
        return ""
    head, body = rows[0], rows[2:]
    cells = lambda row, tag: "<tr>" + "".join(f"<{tag}>{c}</{tag}>" for c in row) + "</tr>"
    return f'<section><h2>{title}</h2><div class="scroll"><table>{cells(head, "th")}{"".join(cells(r, "td") for r in body)}</table></div></section>'


def soundtrack(scene):
    total, rows, at = length(scene), [], 0
    x = lambda t: 150 + t / total * 830
    marks = ""
    for shot in scene["shots"]:
        marks += f'<rect x="{x(at):.1f}" y="0" width="{x(at + shot["duration"]) - x(at):.1f}" height="26" class="slot"/><text x="{x(at) + 6:.1f}" y="18">{shot["id"]}</text><line x1="{x(at):.1f}" x2="{x(at):.1f}" y1="26" y2="HH" class="tick"/>'
        at += shot["duration"]
    names = {}
    for cue in scene.get("cues") or []:
        names.setdefault("voices" if "vo_" in cue["file"] else cue["file"].split("/")[-1].rsplit(".", 1)[0].removeprefix("temp_").removesuffix("_long").replace("_", " "), []).append(cue)
    for name, cues in names.items():
        y = 34 + 24 * len(rows)
        bars = "".join(f'<rect x="{x(c["at"]):.1f}" y="{y}" width="{max(5, x(c["at"] + c.get("seconds", 3 if name == "voices" else 1)) - x(c["at"])):.1f}" height="16" rx="3" class="{"temp" if c.get("temp") else "bar"}"/>' for c in cues)
        rows.append(f'<text x="0" y="{y + 13}">{E(name)}</text>{bars}')
    tall = 40 + 24 * len(rows)
    return f'<div class="scroll"><svg class="sound" viewBox="0 0 990 {tall}">{marks.replace("HH", str(tall))}{"".join(rows)}</svg></div>'


def join_row(join, before, after):
    pair = "".join(f'<img src="{p}" alt="">' for p in (before, after) if p)
    watch = f'<p class="watch"><b>Watch for:</b> {E(join["watch"])}</p>' if join.get("watch") else ""
    return (f'<div class="join"><div class="pair">{pair}</div><div><h3>{E(join["type"])}</h3><p>{E(join["picture"])}</p>'
            f'<p><b>Sound:</b> {E(join["sound"])}</p>{watch}</div></div>')


def page(folder, scene, prices):
    shots, total, at, body, strip = scene["shots"], length(scene), 0, "", ""
    art = {s["id"]: [picture(p) for p in panels(folder, s)] for s in shots}
    small = {s["id"]: [picture(p, 300) for p in panels(folder, s)] for s in shots}
    captions = scene.get("captions") or []
    faces = {c["portrait"]: f'<img src="{picture(cutscene.reference(c["portrait"]), 120)}" alt="">' for c in captions if c.get("portrait")}
    for i, shot in enumerate(shots):
        b, end = shot["board"], at + shot["duration"]
        body += join_row(b["join"], small[shots[i - 1]["id"]][1] if i else None, small[shot["id"]][0])
        said = "".join(f'<div class="say">{faces.get(c.get("portrait"), "")}<div><b>{E(c.get("speaker") or "")}</b> {E(c["text"])}</div>'
                       f'<span>{clock(c["start"])} to {clock(c["end"])}</span></div>' for c in captions if at <= c["start"] < end)
        spec = CONFIG["models"][shot.get("tier", "standard")]
        rows = [("Camera", f'{b["size"]}. {b["why"]}'), ("Light", b["light"]), ("Sound", b["sound"]), ("Eye goes to", b["eye"]),
                ("Feeling", b["emotion"]), ("Viewer learns", b["gives"]), ("Details", "; ".join(b["details"]))]
        prompts = [("Still", shot["still"])] + ([("Last frame", shot["end_still"])] if shot.get("end_still") else []) + [("Motion", shot["motion"])]
        body += (f'<article id="s{shot["id"]}"><header><span class="num">{shot["id"]}</span><div><h2>{E(shot["name"].capitalize())}</h2>'
                 f'<p>{clock(at)} to {clock(end)} · {shot["duration"]:g} s · {E(b["function"])}</p></div></header>'
                 f'<div class="frames">{frame(art[shot["id"]][0], "start", shot, "First frame.")}{frame(art[shot["id"]][1], "end", shot, "Last frame.")}</div>'
                 + (said if said else '<p class="line none">No dialogue</p>')
                 + "<dl>" + "".join(f"<dt>{k}</dt><dd>{E(v)}</dd>" for k, v in rows) + "</dl>"
                 f'<details><summary>Prompts, model and references</summary>{"".join(f"<h4>{k}</h4><p>{E(v)}</p>" for k, v in prompts)}'
                 f'<h4>Model</h4><p>{spec["model"]}, {prices.get(shot["id"], "price not checked")}</p><h4>References</h4><p>{", ".join(shot["refs"])}</p></details></article>')
        strip += f'<a href="#s{shot["id"]}" style="flex:{shot["duration"]}"><img src="{small[shot["id"]][0]}" alt=""><span>{shot["id"]} · {shot["duration"]:g}s</span></a>'
        at = end
    body += join_row(scene["board_end"], small[shots[-1]["id"]][1], None)
    plan = folder / "board" / "plan.svg"
    asks = questions(folder)
    return f"""<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Storyboard: {E(scene['title'])}</title>
<style>{STYLE}</style><svg width="0" height="0" style="position:absolute"><defs><marker id="tip" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="3.4" markerHeight="3.4" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#fff"/></marker></defs></svg>
<main><h1>{E(scene['title'])}</h1><p class="lead">{len(shots)} shots, {total:g} seconds. {E(prices.get('total', ''))}</p>
<nav class="strip">{strip}</nav>
{f'<section><h2>Open questions</h2><ol class="asks">{asks}</ol></section>' if asks else ''}
{table(folder, "Budget")}
{table(folder, "What gets better")}
<section><h2>The scene</h2><dl class="facts">{facts(folder)}</dl></section>
{f'<section><h2>Who stands where</h2><p>Seen from above. No camera crosses a red line, so nobody swaps sides between shots.</p><div class="scroll plan">{plan.read_text()}</div></section>' if plan.exists() else ''}
<section><h2>Shots and joins</h2>{body}</section>
<section><h2>Sound</h2><p>Solid bars can ship as they are. Dashed bars are placeholders to replace.</p>{soundtrack(scene)}</section></main></html>"""


STYLE = """
:root{--ink:#141d36;--paper:#f7f3ec;--card:#fff;--soft:#5b6278;--rule:#d9d2c5;--red:#a3141f}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.5 "Avenir Next",Avenir,"Segoe UI",sans-serif}
main{max-width:1080px;margin:0 auto;padding:36px 20px 80px}h1{font-size:38px;line-height:1.1;margin:0}h2{font-size:24px;margin:0 0 8px}h3{font-size:18px;margin:0 0 4px}h4{margin:12px 0 2px;font-size:14px;color:var(--soft)}p{margin:0 0 8px}
.lead{font-size:18px;color:var(--soft);margin:8px 0 20px}section{margin-top:44px}
.strip{display:flex;gap:4px;overflow-x:auto}.strip a{min-width:86px;color:inherit;text-decoration:none;font-size:13px}.strip img{width:100%;height:76px;object-fit:cover;display:block;border:2px solid var(--ink)}
.asks{padding-left:24px}.asks li{padding:10px 0;border-bottom:1px solid var(--rule)}.asks p{margin:2px 0;max-width:75ch}.pick{color:var(--red);font-weight:600}
dl{display:grid;grid-template-columns:130px 1fr;gap:4px 16px;margin:14px 0}dt{font-weight:600}dd{margin:0;max-width:75ch}code{font-size:14px;background:#ece5d8;padding:1px 4px}
article{background:var(--card);border:2px solid var(--ink);padding:18px;margin:0}article header{display:flex;gap:14px;align-items:center;margin-bottom:12px}article header h2{margin:0}article header p{margin:0;color:var(--soft)}
.num{font-size:26px;font-weight:700;background:var(--ink);color:#fff;width:46px;height:46px;display:grid;place-items:center}
.frames{display:grid;grid-template-columns:1fr 1fr;gap:12px}figure{margin:0}.frame{position:relative}.frame img{width:100%;display:block;border:2px solid var(--ink)}.frame svg{position:absolute;inset:0;width:100%;height:100%}
.halo{fill:none;stroke:var(--ink);stroke-width:24;stroke-linecap:round}.arrow{fill:none;stroke:#fff;stroke-width:12}figcaption{font-size:14px;margin-top:6px}figcaption i{color:var(--soft)}
.say{display:flex;gap:14px;align-items:center;background:#1f2e57;color:#f8efd9;border:2px solid #f2b134;border-radius:8px;padding:8px;margin-top:10px;font:18px/1.35 Arial,sans-serif}.say img{width:62px;border:2px solid #f2b134;border-radius:4px}.say div{flex:1}.say b{display:block;color:#f2b134;font-size:15px}.say span{font-size:13px;opacity:.8}\ntable{border-collapse:collapse;width:100%;min-width:560px}th,td{text-align:left;vertical-align:top;padding:8px 14px 8px 0;border-bottom:1px solid var(--rule)}\n.line{font-size:19px;margin:14px 0 0;padding:10px 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule)}.line span{font-size:14px;color:var(--soft);display:inline-block;margin-right:14px}.none{color:var(--soft);font-size:15px}
summary{cursor:pointer;font-weight:600}details p{max-width:85ch}
.join{display:grid;grid-template-columns:310px 1fr;gap:20px;padding:22px 18px;align-items:center}.pair{display:flex;gap:0}.pair img{width:50%;border:2px solid var(--ink)}.pair img:only-child{margin:0 auto}.watch{color:var(--red)}.join p{font-size:15px;margin:0 0 4px}
.scroll{overflow-x:auto}.plan svg{width:100%;min-width:640px;max-width:860px;display:block}.sound{width:100%;min-width:760px;font-size:13px}.sound text{fill:var(--ink)}.slot{fill:#fff;stroke:var(--ink)}.tick{stroke:var(--rule)}.bar{fill:#1d5fa8}.temp{fill:#fff;stroke:#1d5fa8;stroke-width:2;stroke-dasharray:4 3}
@media(max-width:700px){.frames,.join{grid-template-columns:1fr}dl{grid-template-columns:1fr}dt{margin-top:6px}h1{font-size:30px}}
"""


def live_prices(folder, scene):
    jobs = cutscene.missing_jobs(folder, scene)
    with ThreadPoolExecutor(6) as pool:
        costs = list(pool.map(lambda job: cutscene.estimate(job[3]), jobs))
    each = {s["id"]: sum(c for job, c in zip(jobs, costs) if job[0]["id"] == s["id"]) for s in scene["shots"]}
    return {**{n: f"{c:g} credits left to spend" if c else "ready, free" for n, c in each.items()},
            "total": f"What is left to make costs {sum(costs):g} credits, before retakes."}


def main(argv):
    if not argv:
        raise CutsceneError("Usage: python3 tools/storyboard.py <id> [--offline]")
    folder, scene = load(argv[0])
    missing = [str(s["id"]) for s in scene["shots"] if not s.get("board")]
    if missing or not scene.get("board_end"):
        raise CutsceneError(f"cutscene.json needs board_end and a board note on every shot. Missing on: {', '.join(missing) or 'board_end'}")
    prices = {} if "--offline" in argv else live_prices(folder, scene)
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda pair: move(folder, *pair), zip(scene["shots"], tails(scene))))
    (folder / "storyboard.html").write_text(page(folder, scene, prices), encoding="utf-8")
    print(f"Wrote {folder / 'storyboard.html'}\nNow: python3 tools/cutscene.py build {scene['id']} --animatic")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except CutsceneError as error:
        sys.exit(str(error))
