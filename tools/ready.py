#!/usr/bin/env python3
"""The shoot queue: which cutscenes are ready to make when credits arrive. Never spends credits.

python3 tools/ready.py           list every cutscene and rewrite cutscenes/QUEUE.md
python3 tools/ready.py <id>      check one, and write its SHOOT.md when nothing is missing
Add --offline to skip live prices.
"""

import re
import sys
from datetime import date

import cutscene
from cutscene import CutsceneError, command_line, job_name, length, load, missing_jobs, price_all, waits_for

RETAKES = 0.35  # the heist spent about a third more than one take of everything


def spoken(text):
    """Compares lines by their words, so dashes and curly quotes don't matter."""
    return " ".join(re.findall(r"[a-z0-9']+", text.lower().replace("\u2019", "'")))


def script_text():
    path = cutscene.ROOT / cutscene.CONFIG["game"]["unity_project"] / "script.md"
    return spoken(path.read_text(encoding="utf-8")) if path.exists() else None


def package_problems(folder, scene):
    """Everything still missing before the first credit is spent."""
    problems = []
    script = script_text()
    if script is None:
        problems.append("can't find the game's script.md to compare lines with")
    for shot in scene["shots"]:
        name, label = f"shot_{shot['id']:02d}", f"shot {shot['id']}"
        if not shot.get("board"):
            problems.append(f"{label}: no board note")
        problems += [f"{label}: no panel board/{name}_{side}.png" for side in ("start", "end") if not (folder / "board" / f"{name}_{side}.png").exists()]
        for key, use in (("check", "what to look for in a take"), ("fallback", "what to do if takes keep failing or credits run out")):
            if not shot.get(key):
                problems.append(f"{label}: no '{key}' ({use})")
        for prefix in ["First frame:"] + (["Last frame:"] if shot.get("end_still") else []) + (["Clip:"] if shot.get("tier") != "camera" else []):
            if shot.get("check") and not any(c.startswith(prefix) for c in shot["check"]):
                problems.append(f"{label}: no '{prefix}' line in 'check'")
        for key in ("refs", "end_refs"):
            if len(shot.get(key, [])) > 1:
                problems.append(f"{label}: {key} has {len(shot[key])} pictures. Use one: several gave doubled people and wrong faces")
        if shot.get("end_still") and "end_refs" not in shot:
            problems.append(f"{label}: has an end_still but no end_refs")
        if cutscene.QUOTED.search(shot.get("motion", "")):
            problems.append(f"{label}: motion quotes a spoken line, but movies have no voices yet")
    for cue in (scene.get("cues") or []) + ([scene["music"]] if scene.get("music") else []):
        if cue.get("temp"):
            problems.append(f"sound {cue['file']} is a placeholder")
        if not (folder / cue["file"]).exists():
            problems.append(f"sound {cue['file']} is missing")
    if not scene.get("cues") and not scene.get("music"):
        problems.append("no sound listed")
    for caption in scene.get("captions") or []:
        if script and not caption.get("new_line") and spoken(caption["text"]) not in script:
            problems.append(f"line not in the game's script any more: \"{caption['text']}\". Update it, or mark it \"new_line\": true")
    brief = folder / "brief.md"
    if not brief.exists():
        problems.append("no brief.md")
    elif re.search(r"^\d+\. ", brief.read_text(encoding="utf-8").partition("## Open questions")[2].partition("\n## ")[0], re.M):
        problems.append("brief.md still has open questions")
    return problems + batch_problems(folder, scene)


def batch_problems(folder, scene):
    """Every paid job sits in one batch, after the pictures it needs."""
    batches = scene.get("batches") or []
    if not batches:
        return ["no batches: split the paid jobs into groups you can afford one at a time"]
    problems = [f"batch '{b.get('name')}': no '{key}'" for b in batches for key in ("name", "goal", "stop") if not b.get(key)]
    listed = [name for b in batches for name in b["jobs"]]
    problems += [f"batches: '{name}' is listed twice" for name in sorted(set(listed)) if listed.count(name) > 1]
    jobs = {job_name(j): j for j in missing_jobs(folder, scene)}
    problems += [f"batches: '{name}' is in no batch" for name in jobs if name not in listed]
    made = set()
    for name in listed:
        if name in jobs:
            late = [w for w in waits_for(jobs[name][3]) if w not in made]
            if late:
                problems.append(f"batches: '{name}' comes before {', '.join(late)}, which it needs")
            made.add(jobs[name][2].name)
        elif name.split(" ", 1)[0] not in {str(s["id"]) for s in scene["shots"]}:
            problems.append(f"batches: '{name}' matches no shot")
    return problems


def state(folder, scene):
    """Worked out from the files, so it can't go stale. Returns (state, problems, jobs left)."""
    jobs = missing_jobs(folder, scene)
    if not jobs:
        return "Made", [], jobs
    problems = package_problems(folder, scene)
    started = any(p.suffix in (".png", ".mp4") for name in ("stills", "shots") for p in (folder / name).glob("shot_*"))
    return "Shooting" if started else "Draft" if problems else "Ready", problems, jobs


def shoot_sheet(folder, scene, jobs, prices):
    """SHOOT.md: the whole job as steps, with nothing left to decide."""
    left, cost = {job_name(j): j for j in jobs}, {job_name(j): p for j, p in zip(jobs, prices)}
    known = None not in prices
    credits = lambda names: f"{sum(cost[n] for n in names):g} credits" if known else "price not checked"
    total = sum(prices) if known else 0
    out = [f"# Shoot sheet: {scene['title']}", "",
           f"Written by `python3 tools/ready.py {scene['id']}` on {date.today()}. Don't edit it by hand: change `cutscene.json` and run that again.", "",
           f"- **Movie:** {len(scene['shots'])} shots, {length(scene):g} seconds",
           f"- **Left to make:** {len(jobs)} paid jobs" + (f", {total:g} credits for one take each. Allow about {total * (1 + RETAKES):.0f} with retakes" if known else ""),
           f"- **Storyboard:** {'approved ' + scene['queue']['approved'] if (scene.get('queue') or {}).get('approved') else '**not approved yet.** Show the user `storyboard.html` and the animatic first'}", "",
           "## Before you start", "",
           f"1. Run `python3 tools/ready.py {scene['id']}` again. It catches script lines, prices and files that changed while this waited.",
           "2. Run `higgsfield workspace status` for the balance, and only start a batch it covers.",
           "3. Show the user the batch below, with its price, and wait for a yes. One yes covers one batch, one take each. Ask again for retakes.",
           "4. Run every command from the project folder.", "",
           "For each job: run the command, download the result to the file named, open it, and go through its checks. "
           "Rename a rejected take, such as `shot_02_reject1.png`. Never delete one. Log every job in `brief.md`, good or bad.", ""]
    for number, batch in enumerate(scene["batches"], 1):
        names = [n for n in batch["jobs"] if n in left]
        out += [f"## Batch {number}: {batch['name']} ({credits(names) if names else 'done'})", "", batch["goal"], ""]
        for name in names:
            shot, kind, target, cmd = left[name]
            prefix = {"still": "First frame:", "end still": "Last frame:", "video": "Clip:"}[kind]
            checks = [c for c in shot["check"] if c.startswith(prefix)]
            title = {"still": "first frame", "end still": "last frame", "video": "clip"}[kind]
            out += [f"### Shot {shot['id']}, {shot['name']}: {title}" + (f" ({cost[name]:g} credits)" if known else ""), "",
                    f"Save as `{target.relative_to(cutscene.ROOT)}`." + (f" Needs {', '.join(f'`{w}`' for w in waits_for(cmd))} first." if waits_for(cmd) else ""), "",
                    "```bash", command_line(cmd), "```", "", *[f"- [ ] {c.removeprefix(prefix).strip()[:1].upper()}{c.removeprefix(prefix).strip()[1:]}" for c in checks], "",
                    f"**If takes keep failing, or credits run out:** {shot['fallback']}" if kind == "video" else
                    "**If it fails twice:** change the prompt or the picture it starts from before paying again.", ""]
        out += [f"**Stop here.** {batch['stop']}", ""]
    out += ["## Finish", "",
            f"1. `python3 tools/cutscene.py build {scene['id']}`, then look at `out/sheet.png` and `out/joins.png`. Fix every FAIL line.",
            "2. Ask the user to watch it with sound. You can't hear it.",
            "3. Only when the user asks for it in the game, follow step 7 of `CLAUDE.md`" + (" and these notes:" if scene.get("handoff") else "."), "",
            *[f"   - {note}" for note in scene.get("handoff") or []]]
    (folder / "SHOOT.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")


def check_one(scene_id, offline):
    folder, scene = load(scene_id)
    now, problems, jobs = state(folder, scene)
    if problems:
        print(f"{scene_id}: {now}. {len(problems)} thing(s) to fix:\n  - " + "\n  - ".join(problems))
        return 1
    if not jobs:
        print(f"{scene_id}: Made. Nothing left to pay for.")
        return 0
    prices = [None] * len(jobs) if offline else price_all(jobs)
    shoot_sheet(folder, scene, jobs, prices)
    print(f"{scene_id}: {now}. {len(jobs)} paid jobs" + ("" if offline else f", {sum(prices):g} credits before retakes")
          + f".\nWrote {(folder / 'SHOOT.md').relative_to(cutscene.ROOT)}")
    return 0


def queue(offline):
    rows, broken, style = [], [], cutscene.CONFIG["style"]
    for path in sorted(cutscene.SCENES.glob("*/cutscene.json")):
        scene_id = path.parent.name
        if scene_id.startswith("_"):
            continue
        cutscene.CONFIG["style"] = style  # load() swaps in each movie's own style
        try:
            folder, scene = load(scene_id)
            now, problems, jobs = state(folder, scene)
            price = None if offline or not jobs else sum(price_all(jobs))
        except CutsceneError as error:
            broken.append(f"- `{scene_id}`: {' '.join(str(error).split())}")
            continue
        entry = scene.get("queue") or {}
        if problems:
            broken.append(f"- `{scene_id}`: {len(problems)} thing(s) missing. Run `python3 tools/ready.py {scene_id}` for the list.")
        rows.append((now == "Made", entry.get("order", 99), scene_id, scene, now, price, jobs))
    rows.sort(key=lambda r: r[:3])
    table = ["| Order | Cutscene | State | Length | Credits left to spend | With retakes | Storyboard |", "|---|---|---|---|---|---|---|"]
    for made, order, scene_id, scene, now, price, _ in rows:
        cost = ("0", "0") if made else ("not checked",) * 2 if price is None else (f"{price:g}", f"about {price * (1 + RETAKES):.0f}")
        link = f"[{scene['title']}]({scene_id}/{'SHOOT.md' if now in ('Ready', 'Shooting') and (cutscene.SCENES / scene_id / 'SHOOT.md').exists() else 'brief.md'})"
        approved = scene.get("queue", {}).get("approved") or ("" if made else "not yet")
        table.append(f"| {'' if made else order if order != 99 else '?'} | {link} `{scene_id}` | {now} | {length(scene):g} s | {cost[0]} | {cost[1]} | {approved} |")
    page = ["# Shoot queue", "",
            f"Videos prepared for when Higgsfield credits are available. Written by `python3 tools/ready.py` on {date.today()}; don't edit it by hand.", "",
            *table, "",
            "**Draft:** something is missing. **Ready:** every prompt, picture, sound and line is in the folder, so only credits are needed. "
            "**Shooting:** some takes exist. **Made:** nothing left to pay for.", "",
            "- To shoot one, open its `SHOOT.md` and start at batch 1.",
            "- To add one, follow \"Queue a video\" in `../CLAUDE.md`.",
            "- To change the order, edit `queue.order` in its `cutscene.json`.", ""]
    if broken:
        page += ["## Not ready", "", *broken, ""]
    (cutscene.SCENES / "QUEUE.md").write_text("\n".join(page), encoding="utf-8")
    print("\n".join(table + broken))
    print(f"\nWrote {(cutscene.SCENES / 'QUEUE.md').relative_to(cutscene.ROOT)}")
    return 0


def main(argv):
    offline, names = "--offline" in argv, [a for a in argv if not a.startswith("--")]
    try:
        return check_one(names[0], offline) if names else queue(offline)
    except CutsceneError as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
