#!/usr/bin/env python3
"""Plans, assembles, checks and exports Ransom Skies cutscenes. Never spends Higgsfield credits."""

import argparse
import json
import math
import re
import shlex
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "pipeline.json").read_text(encoding="utf-8"))
SCENES = ROOT / "cutscenes"
ID_PATTERN = re.compile(r"[a-z0-9]+(_[a-z0-9]+)*")
JOINS = ("dissolve", "flash", "black")
QUOTED = re.compile(r"[\"“]([^\"”]*)[\"”]")


class CutsceneError(Exception):
    """A problem the person running the tool can fix."""


def run(cmd, cwd=None):
    result = subprocess.run([str(c) for c in cmd], cwd=cwd, capture_output=True, text=True)
    if result.returncode:
        raise CutsceneError(f"{cmd[0]} failed:\n{result.stderr.strip()[-2000:]}")
    return result


def game_path(key):
    game = CONFIG["game"]
    return (ROOT / game["unity_project"] / game[key]).resolve()


# ---------------------------------------------------------------- scenes


def load(scene_id):
    folder = SCENES / scene_id
    path = folder / "cutscene.json"
    if not path.exists():
        raise CutsceneError(f"No cutscene at {path}")
    scene = json.loads(path.read_text(encoding="utf-8"))
    CONFIG["style"] = {**CONFIG["style"], **scene.get("style", {})}
    problems = validate(scene, scene_id)
    if problems:
        raise CutsceneError("cutscene.json has problems:\n  - " + "\n  - ".join(problems))
    return folder, scene


def validate(scene, scene_id):
    problems = []
    if scene.get("id") != scene_id:
        problems.append(f"id is '{scene.get('id')}' but the folder is '{scene_id}'")
    shots = scene.get("shots") or []
    if not shots:
        problems.append("no shots")
    numbers = [s.get("id") for s in shots]
    if len(set(numbers)) != len(numbers):
        problems.append("two shots share an id")
    for shot in shots:
        label = f"shot {shot.get('id')}"
        if not isinstance(shot.get("id"), int):
            problems.append(f"{label}: id must be a whole number")
        if not isinstance(shot.get("duration"), (int, float)) or shot["duration"] <= 0:
            problems.append(f"{label}: duration must be a positive number of seconds")
        tiers = [t for t in CONFIG["models"] if t != "still"]
        tier = shot.get("tier", "standard")
        if tier not in tiers:
            problems.append(f"{label}: tier must be one of {', '.join(tiers)}")
        elif shot.get("end_still") and not CONFIG["models"][tier].get("end_image"):
            problems.append(f"{label}: has an end_still, but the {tier} model can't aim for a last frame")
        kind = (shot.get("transition") or {}).get("type", "cut")
        if kind != "cut" and kind not in JOINS:
            problems.append(f"{label}: transition must be cut, {', '.join(JOINS)}")
    if problems:
        return problems
    total = length(scene)
    if overlap(shots[0]):
        problems.append(f"shot {shots[0]['id']}: the first shot can't have a transition; the movie already fades in")
    for before, shot in zip(shots, shots[1:]):
        seconds, room = overlap(shot), min(before["duration"], shot["duration"]) / 2
        if (shot.get("transition") or {}).get("type", "cut") != "cut" and not 2 / CONFIG["delivery"]["fps"] <= seconds <= room:
            problems.append(f"shot {shot['id']}: transition is {seconds}s, needs 0.09 to {room:g}s to fit its shots")
    for shot in shots:
        for line in QUOTED.findall(shot.get("motion", "")):
            problems += renameable(line, f"shot {shot['id']} dialogue")
    for caption in scene.get("captions") or []:
        where = f"caption '{caption['text'][:30]}'"
        if not 0 <= caption["start"] < caption["end"] <= total:
            problems.append(f"{where}: runs {caption['start']}-{caption['end']}s, outside the {total}s movie")
        elif caption.get("pause") and (caption["pause"]["seconds"] <= 0 or caption["text"].count(caption["pause"]["after"]) != 1):
            problems.append(f"{where}: pause needs seconds above 0, and an 'after' that appears once in the text")
        else:
            need = len(caption["text"]) / CONFIG["dialogue"]["max_letters_per_second"] + (caption.get("pause") or {}).get("seconds", 0)
            if need > caption["end"] - caption["start"] + 1e-6:
                problems.append(f"{where}: too fast to read. Give it {need:.1f}s or more")
        problems += renameable(f"{caption.get('speaker', '')} {caption['text']}", where)
    for cue in scene.get("cues") or []:
        if not 0 <= cue["at"] < total:
            problems.append(f"cue {cue['file']}: starts at {cue['at']}s, outside the {total}s movie")
    return problems


def renameable(text, where):
    """The player names the captain, so a movie must never say or show the default name."""
    names = CONFIG["game"]["renameable_names"]
    return [f"{where}: says '{n}', which the player can rename" for n in names if re.search(rf"\b{n}\b", text, re.I)]


def length(scene):
    return sum(s["duration"] for s in scene["shots"])


def overlap(shot):
    """Seconds this shot shares with the one before it. The earlier clip runs on underneath, so timings never move."""
    join = shot.get("transition") or {}
    return join.get("seconds", 0) if join.get("type", "cut") != "cut" else 0


def blend(kind):
    """The xfade arguments for a join. ffmpeg's own fadewhite and fadeblack never reach full white or black."""
    if kind == "dissolve":
        return "transition=fade"
    luma, peak = (235, 0.25) if kind == "flash" else (16, 0.5)
    solid, done = f"if(eq(PLANE,0),{luma},128)", "(1-P)"
    return (f"transition=custom:expr='if(lt({done},{peak}),A+({solid}-A)*{done}/{peak},"
            f"{solid}+(B-{solid})*({done}-{peak})/{1 - peak})'")


def tails(scene):
    """Extra seconds each clip needs after its shot ends, to feed the next shot's transition."""
    return [overlap(s) for s in scene["shots"][1:]] + [0]


def planned_still(name):
    """True for "<id>/stills/shot_04.png" when that cutscene has a shot 4, so a shot can build on a still that isn't made yet."""
    found = re.fullmatch(r"([a-z0-9_]+)/stills/shot_(\d\d)(_end)?\.png", name)
    path = SCENES / found[1] / "cutscene.json" if found else None
    if not path or not path.exists():
        return False
    return any(s["id"] == int(found[2]) and (not found[3] or s.get("end_still")) for s in json.loads(path.read_text(encoding="utf-8"))["shots"])


def reference(name):
    """An approved sheet in bible/ wins; otherwise the game's own portrait. "<id>/board/x.png" picks a file in a cutscene."""
    if "/" in name and ((SCENES / name).exists() or planned_still(name)):
        return SCENES / name
    for kind in ("characters", "locations"):
        for ext in ("png", "jpg", "webp"):
            path = ROOT / "bible" / kind / f"{name}.{ext}"
            if path.exists():
                return path
    portrait = (ROOT / CONFIG["game"]["portraits"].format(name=name)).resolve()
    if portrait.exists():
        return portrait
    raise CutsceneError(f"No reference '{name}' in bible/ and no portrait at {portrait}")


def new(args):
    if not ID_PATTERN.fullmatch(args.id):
        raise CutsceneError("Use a lowercase id with underscores, such as a1_krag_intro")
    folder = SCENES / args.id
    if folder.exists():
        raise CutsceneError(f"{folder} already exists")
    shutil.copytree(SCENES / "_template", folder)
    for name in ("stills", "shots", "audio"):
        (folder / name).mkdir()
    path = folder / "cutscene.json"
    scene = json.loads(path.read_text(encoding="utf-8"))
    scene["id"], scene["title"] = args.id, args.title
    path.write_text(json.dumps(scene, indent=2) + "\n", encoding="utf-8")
    print(f"Created {folder.relative_to(ROOT)}")


# ---------------------------------------------------------------- planning


def generate_args(tier, extra, prompt):
    spec = CONFIG["models"][tier]
    args = [spec["model"]]
    for key, value in {**spec["args"], **extra}.items():
        args += [f"--{key}", str(value)]
    return args + ["--prompt", prompt]


def still_args(shot, field="still", first=None):
    if field == "end_still" and "end_refs" in shot:
        refs = [reference(r) for r in shot["end_refs"]]
    else:
        refs = [reference(r) for r in shot.get("refs", [])] + ([first] if first else [])
    args = generate_args("still", {}, f"{shot[field]} {CONFIG['style']['still']}")
    for ref in refs:
        args += ["--image-references", str(ref)]
    return args


def video_args(shot, still, tail=0, end=None):
    """Always animates an approved still, which is where faces and costumes get locked."""
    tier = shot.get("tier", "standard")
    shortest, longest = CONFIG["models"][tier]["seconds"]
    seconds = max(shortest, math.ceil(round(shot.get("trim_start", 0) + shot["duration"] + tail, 3)))
    if seconds > longest:
        raise CutsceneError(f"Shot {shot['id']} needs {seconds}s, but its model stops at {longest}s. Split the shot.")
    args = generate_args(tier, {"duration": seconds}, f"{shot['motion']} {CONFIG['style']['motion']}")
    return args + ["--start-image", str(still)] + (["--end-image", str(end)] if end else [])


def camera_move(start, end, spec, seconds, target):
    """A free shot: push or pull over a still, blending to a second one if there is one."""
    fps, frames = CONFIG["delivery"]["fps"], round(seconds * CONFIG["delivery"]["fps"])
    (z0, z1), (at, fade) = spec.get("zoom", (1, 1.05)), spec.get("turn", (seconds / 2, 0.4))
    loop = lambda path: ["-loop", "1", "-framerate", fps, "-t", seconds + 0.2, "-i", path]
    size = "scale=3840:2160:force_original_aspect_ratio=increase:flags=lanczos,crop=3840:2160,setsar=1"
    blend_in = f"[0]{size}[a];[1]{size}[b];[a][b]xfade=transition=fade:duration={fade}:offset={at}," if end else f"[0]{size},"
    zoom = f"zoompan=z='{z0}+({z1 - z0})*on/{frames}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1280x720:fps={fps},format=yuv420p"
    run(["ffmpeg", "-y", "-v", "error", *loop(start), *(loop(end) if end else []), "-filter_complex", blend_in + zoom, "-frames:v", frames,
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", target])


def estimate(args):
    """Asks for a price without the media, so pricing never uploads art."""
    clean, skip = [], False
    for arg in args:
        if skip:
            skip = False
        elif arg in ("--image-references", "--start-image", "--end-image", "--mode"):
            skip = True
        else:
            clean.append(arg)
    out = run(["higgsfield", "generate", "cost", *clean]).stdout
    match = re.search(r"([\d.]+)\s*credits", out)
    if not match:
        raise CutsceneError(f"No price in: {out.strip()}")
    return float(match.group(1))


def missing_jobs(folder, scene, only=None):
    """Every paid still and clip that doesn't exist yet."""
    jobs = []
    for shot, tail in zip(scene["shots"], tails(scene)):
        if only and shot["id"] != only:
            continue
        still = folder / "stills" / f"shot_{shot['id']:02d}.png"
        clip = folder / "shots" / f"shot_{shot['id']:02d}.mp4"
        if not still.exists():
            jobs.append((shot, "still", still, still_args(shot)))
        end = folder / "stills" / f"shot_{shot['id']:02d}_end.png" if shot.get("end_still") else None
        if end and not end.exists():
            jobs.append((shot, "end still", end, still_args(shot, "end_still", still)))
        if not clip.exists() and shot.get("tier") != "camera":
            jobs.append((shot, "video", clip, video_args(shot, still, tail, end)))
    return jobs


def job_name(job):
    """How a batch names a job: "4 still", "4 end still" or "4 video"."""
    return f"{job[0]['id']} {job[1]}"


def waits_for(cmd):
    """Pictures a command needs that have not been made yet."""
    media = [value for flag, value in zip(cmd, cmd[1:]) if flag in ("--image-references", "--start-image", "--end-image")]
    return [Path(m).name for m in media if not Path(m).exists()]


def command_line(cmd):
    return shlex.join(["higgsfield", "generate", "create", *cmd, "--wait", "--wait-timeout", "20m"]).replace(f"{ROOT}/", "")


def price_all(jobs):
    with ThreadPoolExecutor(6) as pool:
        return list(pool.map(lambda job: estimate(job[3]), jobs))


def plan(args):
    folder, scene = load(args.id)
    jobs = missing_jobs(folder, scene, args.shot)
    if args.batch:
        batches = scene.get("batches") or []
        if not 1 <= args.batch <= len(batches):
            raise CutsceneError(f"No batch {args.batch}. This cutscene has {len(batches)}.")
        wanted = batches[args.batch - 1]["jobs"]
        jobs = sorted((j for j in jobs if job_name(j) in wanted), key=lambda j: wanted.index(job_name(j)))
    if not jobs:
        print("Nothing left to make here.")
        return
    prices = [None] * len(jobs) if args.offline else price_all(jobs)
    for job, price in zip(jobs, prices):
        shot, kind, target, cmd = job
        cost = "" if price is None else f"  ~{price:g} credits"
        print(f"\n# shot {shot['id']} {shot['name']}: {kind}{cost} -> {target.relative_to(ROOT)}")
        if waits_for(cmd):
            print(f"# not yet: first make {', '.join(waits_for(cmd))}")
        print(command_line(cmd))
    if not args.offline:
        print(f"\n{len(jobs)} jobs, ~{sum(prices):g} credits for one take each, before any retakes.")


# ---------------------------------------------------------------- building


def probe(path):
    out = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path]).stdout
    info = json.loads(out)
    streams = {s["codec_type"]: s for s in reversed(info["streams"])}
    return streams, float(info["format"]["duration"]), int(info["format"]["size"])


def ass_time(seconds):
    centis = round(seconds * 100)
    return f"{centis // 360000}:{centis // 6000 % 60:02d}:{centis // 100 % 60:02d}.{centis % 100:02d}"


def bgr(colour):
    return f"&H00{colour[4:6]}{colour[2:4]}{colour[0:2]}"


def write_captions(scene, path):
    """Dialogue text, typed on letter by letter inside the box, the way the game does it."""
    d, c = CONFIG["delivery"], CONFIG["dialogue"]
    left, top = c["left"], d["height"] - c["bottom"] - c["height"]
    style = ",0,0,0,100,100,{},0,1,0,0,7,0,0,0,1"
    lines = [
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {d['width']}", f"PlayResY: {d['height']}", "WrapStyle: 0", "",
        "[V4+ Styles]",
        "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,"
        "ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding",
        f"Style: Name,{c['font']},{c['name_size']},{bgr(c['gold'])},&H00000000,&H00000000,&H00000000,-1" + style.format(1.5),
        f"Style: Line,{c['font']},{c['text_size']},{bgr(c['text'])},&HFF000000,&H00000000,&H00000000,0" + style.format(0), "",
        "[Events]", "Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text",
    ]
    for caption in scene["captions"]:
        text = caption["text"].replace("\\", "/").replace("{", "(").replace("}", ")").replace("\n", " ")
        x = left + (c["height"] + 8 if caption.get("portrait") else 28)
        y, when = top + 14, f"{ass_time(caption['start'])},{ass_time(caption['end'])}"
        if caption.get("speaker"):
            lines.append(f"Dialogue: 1,{when},Name,,0,0,0,,{{\\pos({x},{y})}}{caption['speaker']}")
            y += c["name_size"] + 8
        ticks = [round(100 / c["letters_per_second"])] * len(text)
        if caption.get("pause"):  # hold on the last letter before the pause
            ticks[text.index(caption["pause"]["after"]) + len(caption["pause"]["after"]) - 1] += round(caption["pause"]["seconds"] * 100)
        typed = "".join(f"{{\\k{tick}}}{letter}" for tick, letter in zip(ticks, text))
        right = d["width"] - left - c["width"] + 24
        lines.append(f"Dialogue: 1,{when},Line,,{x},{right},{y},,{typed}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def dialogue_box(portrait, path):
    """The game's navy panel, with the speaker's portrait in a gold frame."""
    c = CONFIG["dialogue"]
    w, h, pad = c["width"], c["height"], 11
    cmd = ["magick", "-size", f"{w}x{h}", "xc:none", "-fill", f"#{c['panel']}F2", "-stroke", f"#{c['gold']}", "-strokewidth", "3",
           "-draw", f"roundrectangle 2,2 {w - 3},{h - 3} 12,12"]
    if portrait:
        size = h - 2 * pad
        cmd += ["(", reference(portrait), "-resize", f"{size}x{size}^", "-gravity", "center", "-extent", f"{size}x{size}", ")",
                "-gravity", "northwest", "-geometry", f"+{pad}+{pad}", "-composite", "-fill", "none",
                "-draw", f"roundrectangle {pad},{pad} {pad + size},{pad + size} 6,6"]
    run(cmd + [path])


def measure(path):
    result = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", "loudnorm=print_format=json", "-f", "null", "-"])
    return json.loads(result.stderr[result.stderr.rindex("{"):result.stderr.rindex("}") + 1])


def source(folder, shot, animatic, tail=0):
    """The approved clip. An animatic falls back to the still, then to the storyboard's own moving panel."""
    name = f"shot_{shot['id']:02d}"
    clip = folder / "shots" / f"{name}.mp4"
    still, end = folder / "stills" / f"{name}.png", folder / "stills" / f"{name}_end.png"
    if shot.get("tier") == "camera" and not clip.exists() and still.exists() and (end.exists() or not shot.get("end_still")):
        moving = folder / "out" / f"{name}_camera.mp4"
        camera_move(still, end if shot.get("end_still") else None, shot.get("camera", {}), shot["duration"] + tail, moving)
        return moving
    choices = [clip] + ([folder / "stills" / f"{name}.png", folder / "board" / f"{name}.mp4"] if animatic else [])
    for path in choices:
        if path.exists():
            return path
    raise CutsceneError(f"Missing clip {clip.relative_to(ROOT)}")


def build(args):
    folder, scene = load(args.id)
    temp = [cue["file"] for cue in scene.get("cues") or [] if cue.get("temp")]
    if temp and not args.animatic:
        raise CutsceneError("These cues are placeholders for the animatic. Replace them first: " + ", ".join(temp))
    d, out = CONFIG["delivery"], folder / "out"
    out.mkdir(exist_ok=True)
    total = length(scene)
    inputs, graph, at = [], [], 0
    picture, sounds = "", "[silence]"
    graph.append(f"anullsrc=r=48000:cl=stereo,atrim=duration={total},aformat=sample_fmts=fltp:channel_layouts=stereo[silence]")
    for i, (shot, tail) in enumerate(zip(scene["shots"], tails(scene))):
        clip = source(folder, shot, args.animatic, tail)
        start, seconds, lead = shot.get("trim_start", 0), shot["duration"] + tail, overlap(shot)
        if clip.suffix == ".png":
            start, streams, duration = 0, {}, seconds
            inputs += ["-loop", "1", "-framerate", d["fps"], "-t", seconds + 0.2]
        else:
            streams, duration, _ = probe(clip)
            if clip.parent.name in ("board", "out"):
                start = 0  # trim_start is for generated clips
        if duration + 1 / d["fps"] < start + seconds:
            extra = f" (the last {tail}s feed the next transition)" if tail else ""
            raise CutsceneError(f"Shot {shot['id']} needs {start + seconds:g}s{extra} but its clip is {duration:.2f}s")
        inputs += ["-i", clip]
        graph.append(
            f"[{i}:v]trim=start={start},setpts=PTS-STARTPTS,"
            f"scale={d['width']}:{d['height']}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={d['width']}:{d['height']},setsar=1,fps={d['fps']},"
            f"tpad=stop_mode=clone:stop_duration=0.2,trim=duration={seconds},format=yuv420p,settb=AVTB[v{i}]")
        if not picture:
            picture = f"[v{i}]"
        else:
            join = (f"xfade={blend(shot['transition']['type'])}:duration={lead}:offset={at}" if lead
                    else "concat=n=2:v=1:a=0")
            graph.append(f"{picture}[v{i}]{join},fps={d['fps']},settb=AVTB[p{i}]")
            picture = f"[p{i}]"
        if shot.get("use_audio", True) and "audio" in streams:
            soft = min(0.04, seconds / 4)
            graph.append(
                f"[{i}:a]atrim=start={start}:duration={seconds},asetpts=PTS-STARTPTS,volume={shot.get('audio_gain_db', 0)}dB,"
                f"aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,afade=t=in:d={lead or soft},"
                f"afade=t=out:st={seconds - (tail or soft)}:d={tail or soft},adelay={round(at * 1000)}:all=1[a{i}]")
            sounds += f"[a{i}]"
        at += shot["duration"]
    count = len(scene["shots"])
    graph.append(f"{sounds}amix=inputs={sounds.count('[')}:normalize=0:duration=first[bed]")

    layers = [("music", scene["music"], 0)] if scene.get("music") else []
    layers += [("cue", cue, cue["at"]) for cue in scene.get("cues") or []]
    mix = "[bed]"
    for n, (kind, layer, at) in enumerate(layers):
        path = folder / layer["file"]
        if not path.exists():
            raise CutsceneError(f"Missing audio {path.relative_to(ROOT)}")
        inputs += ["-i", path]
        shape = f"atrim=start={layer.get('start', 0)},asetpts=PTS-STARTPTS,"
        if layer.get("seconds"):
            fade = layer.get("fade_out", 0.04)
            shape += f"atrim=duration={layer['seconds']},afade=t=out:st={max(0, layer['seconds'] - fade)}:d={fade},"
        if layer.get("fade_in"):
            shape += f"afade=t=in:d={layer['fade_in']},"
        tail = f",atrim=duration={total},afade=t=out:st={max(0, total - 2)}:d=2" if kind == "music" else ""
        graph.append(
            f"[{count + n}:a]{shape}aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,"
            f"volume={layer.get('gain_db', 0)}dB,adelay={round(at * 1000)}:all=1{tail}[l{n}]")
        mix += f"[l{n}]"
    graph.append(f"{mix}amix=inputs={len(layers) + 1}:normalize=0:duration=first[mix]")

    look = f"fade=t=in:d={d['fade_in']},fade=t=out:st={max(0, total - d['fade_out'])}:d={d['fade_out']}"
    if scene.get("captions"):
        c = CONFIG["dialogue"]
        write_captions(scene, out / "captions.ass")
        for n, portrait in enumerate(sorted({cap.get("portrait") or "" for cap in scene["captions"]})):
            box = out / f"box_{(portrait or 'plain').removesuffix('.png').replace('/', '_')}.png"
            dialogue_box(portrait, box)
            inputs += ["-i", box]
            shown = "+".join(f"between(t,{cap['start']},{cap['end']})" for cap in scene["captions"] if (cap.get("portrait") or "") == portrait)
            graph.append(f"{picture}[{count + len(layers) + n}:v]overlay={c['left']}:{d['height'] - c['bottom'] - c['height']}:"
                         f"enable='{shown}',format=yuv420p[box{n}]")
            picture = f"[box{n}]"
        look = f"subtitles=captions.ass,{look}"
    graph.append(f"{picture}{look}[final]")

    draft = out / "premaster.mkv"
    run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(graph), "-map", "[final]", "-map", "[mix]",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "10", "-c:a", "pcm_s24le", "-t", str(total), draft], cwd=out)

    loud = measure(draft)
    level = "anull"
    if loud["input_i"] != "-inf" and float(loud["input_i"]) > -70:
        level = (f"loudnorm=I={d['lufs']}:TP={d['true_peak_db']}:LRA=11:measured_I={loud['input_i']}:"
                 f"measured_TP={loud['input_tp']}:measured_LRA={loud['input_lra']}:"
                 f"measured_thresh={loud['input_thresh']}:offset={loud['target_offset']}:linear=true")
    movie = out / f"{scene['id']}{'_animatic' if args.animatic else ''}.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", draft, "-af", f"{level},aresample=48000",
         "-vf", "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv",
         "-c:v", "libx264", "-profile:v", "high", "-level", "4.0", "-pix_fmt", "yuv420p", "-preset", "slow",
         "-crf", str(d["crf"]), "-maxrate", f"{d['maxrate_kbps']}k", "-bufsize", f"{2 * d['maxrate_kbps']}k",
         "-g", str(2 * d["fps"]), "-c:a", "aac", "-b:a", f"{d['audio_kbps']}k", "-ar", "48000", "-ac", "2",
         "-movflags", "+faststart", movie])
    draft.unlink()
    sheets(scene, movie, out)
    print(f"Built {movie.relative_to(ROOT)}\nReview {(out / 'sheet.png').relative_to(ROOT)} and joins.png")
    return report(movie, total, "This is an animatic. Don't export it." if args.animatic else "Ready for Unity.")


def sheets(scene, movie, out):
    """sheet.png: first, middle and last frame of each shot. joins.png: two frames before, one inside, two after each join."""
    fps, at, shots, joins = CONFIG["delivery"]["fps"], 0.0, [], []
    for shot in scene["shots"]:
        cut, shared = round(at * fps), round(overlap(shot) * fps)
        first, last = cut + shared, round((at + shot["duration"]) * fps) - 1
        shots += [first + 1, (first + last) // 2, last - 1]
        if at:
            joins += [cut - 4, cut - 1, cut + shared // 2, cut + shared + 1, cut + shared + 4]
        at += shot["duration"]
    for name, frames, columns, width in (("sheet", shots, 3, 480), ("joins", joins, 5, 320)):
        if frames:
            pick = "+".join(f"eq(n\\,{n})" for n in frames)
            tile = f"tile={columns}x{len(frames) // columns}:padding=6"
            run(["ffmpeg", "-y", "-v", "error", "-i", movie, "-vf", f"select='{pick}',scale={width}:-1,{tile}",
                 "-fps_mode", "vfr", "-frames:v", "1", out / f"{name}.png"])


# ---------------------------------------------------------------- checking and export


def faststart(path):
    with open(path, "rb") as f:
        while header := f.read(8):
            size, kind = int.from_bytes(header[:4], "big"), header[4:]
            if kind in (b"moov", b"mdat"):
                return kind == b"moov"
            if size == 1:
                size = int.from_bytes(f.read(8), "big") - 8
            f.seek(size - 8, 1)
    return False


def inspect(path, expected=None):
    """Returns (facts, problems) measured against what MoviePlayer.cs and Android decoders need."""
    d = CONFIG["delivery"]
    streams, duration, size = probe(path)
    video, audio = streams.get("video"), streams.get("audio")
    if not video or not audio:
        return {}, ["needs one video and one audio stream"]
    loud = measure(path)
    lufs, peak, mb = float(loud["input_i"]), float(loud["input_tp"]), size / 1e6
    wants = [
        ("video codec", video["codec_name"], "h264"),
        ("profile", video.get("profile"), "High"),
        ("pixel format", video["pix_fmt"], "yuv420p"),
        ("size", f"{video['width']}x{video['height']}", f"{d['width']}x{d['height']}"),
        ("frame rate", video["r_frame_rate"], f"{d['fps']}/1"),
        ("audio codec", audio["codec_name"], "aac"),
        ("sample rate", audio["sample_rate"], "48000"),
        ("channels", audio["channels"], 2),
        ("faststart", faststart(path), True),
    ]
    problems = [f"{name} is {got}, needs {want}" for name, got, want in wants if got != want]
    if video.get("level", 0) > 40:
        problems.append(f"H.264 level is {video['level'] / 10}, needs 4.0 or lower")
    if lufs < -70:
        problems.append("the soundtrack is silent")
    elif abs(lufs - d["lufs"]) > 1.5:
        problems.append(f"loudness is {lufs} LUFS, needs {d['lufs']} within 1.5")
    if peak > -0.5:
        problems.append(f"true peak is {peak} dB, needs -0.5 or lower")
    if mb > d["max_mb_per_minute"] * max(duration, 15) / 60:
        problems.append(f"{mb:.1f} MB is over the {d['max_mb_per_minute']} MB per minute budget")
    if expected and abs(duration - expected) > 0.15:
        problems.append(f"runs {duration:.2f}s, but the shot list adds up to {expected}s")
    return {"seconds": round(duration, 2), "MB": round(mb, 2), "LUFS": lufs, "peak dB": peak}, problems


def report(path, expected=None, good="Ready for Unity."):
    facts, problems = inspect(path, expected)
    print("  ".join(f"{k} {v}" for k, v in facts.items()))
    for problem in problems:
        print(f"FAIL  {problem}")
    print(good if not problems else "Not ready for Unity.")
    return 1 if problems else 0


def target_movie(name):
    path = Path(name)
    if path.suffix == ".mp4":
        return path, None
    folder, scene = load(name)
    return folder / "out" / f"{name}.mp4", length(scene)


def check(args):
    path, expected = target_movie(args.target)
    if not path.exists():
        raise CutsceneError(f"No movie at {path}. Run build first.")
    return report(path, expected)


def wired_phases(movie_id):
    missions = json.loads(game_path("campaign_content").read_text(encoding="utf-8"))["missions"]
    return [f"{m['id']}: {p.get('title')}" for m in missions for p in m.get("phases") or [] if p.get("movie") == movie_id]


def export(args):
    movie, expected = target_movie(args.id)
    if not movie.exists():
        raise CutsceneError(f"No movie at {movie}. Run build first.")
    if report(movie, expected):
        return 1
    folder = game_path("movies_dir")
    if not folder.is_dir():
        raise CutsceneError(f"No movies folder at {folder}. Check unity_project in pipeline.json.")
    target = folder / f"{args.id}.mp4"
    if target.exists() and target.read_bytes() != movie.read_bytes() and not args.replace:
        raise CutsceneError(f"{target} already exists and is different. Pass --replace once the user agrees to swap it.")
    phases = wired_phases(args.id)
    print(f"{'Copying to' if args.write else 'Would copy to'} {target}")
    if args.write:
        shutil.copy2(movie, target)
    if phases:
        print("Played by " + ", ".join(phases))
    else:
        print(f'Not wired yet: add "movie": "{args.id}" to its story phase in campaign_content.json.\n'
              "Until then the game's EveryMovieInStreamingAssetsIsPlayedBySomePhase test fails once the file is copied.")
    if not args.write:
        print("Dry run. Pass --write to copy.")
    return 0


def doctor(_):
    failed = False

    def line(name, ok, detail):
        nonlocal failed
        failed |= not ok
        print(f"{'ok  ' if ok else 'FAIL'}  {name}: {detail}")

    for tool in ("ffmpeg", "ffprobe", "higgsfield"):
        line(tool, bool(shutil.which(tool)), shutil.which(tool) or "not on PATH")
    if shutil.which("ffmpeg"):
        have = run(["ffmpeg", "-hide_banner", "-filters"]).stdout + run(["ffmpeg", "-hide_banner", "-encoders"]).stdout
        missing = [n for n in ("subtitles", "loudnorm", "libx264") if f" {n} " not in have]
        line("ffmpeg features", not missing, f"missing {', '.join(missing)}" if missing else "captions, loudness, H.264")
    if shutil.which("higgsfield"):
        result = subprocess.run(["higgsfield", "workspace", "list"], capture_output=True, text=True)
        rows = [r.split() for r in result.stdout.splitlines()[1:] if r.strip()]
        line("Higgsfield sign-in", bool(rows), f"{len(rows)} workspace(s)" if rows else "run: higgsfield auth login")
        status = subprocess.run(["higgsfield", "workspace", "status"], capture_output=True, text=True)
        chosen = status.returncode == 0 and "No workspace" not in status.stdout + status.stderr
        line("Higgsfield workspace", chosen, "selected" if chosen else "run: higgsfield workspace set <id>")
    for key in ("movies_dir", "campaign_content"):
        line(key, game_path(key).exists(), game_path(key))
    portraits = (ROOT / CONFIG["game"]["portraits"]).resolve()
    found = len(list(portraits.parent.glob(portraits.name.format(name="*"))))
    line("character portraits", found > 0, f"{found} found")
    return int(failed)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)

    def command(name, func, text):
        sub = commands.add_parser(name, help=text)
        sub.set_defaults(func=func)
        return sub

    command("doctor", doctor, "check the tools, sign-in and game paths")
    sub = command("new", new, "start a cutscene from the template")
    sub.add_argument("id")
    sub.add_argument("--title", default="")
    sub = command("plan", plan, "print the remaining Higgsfield commands and their price")
    sub.add_argument("id")
    sub.add_argument("--shot", type=int)
    sub.add_argument("--batch", type=int, help="only the jobs in this batch")
    sub.add_argument("--offline", action="store_true", help="skip prices")
    sub = command("build", build, "assemble shots, sound and captions into the final MP4")
    sub.add_argument("id")
    sub.add_argument("--animatic", action="store_true", help="fill missing clips with stills or storyboard panels")
    command("check", check, "check a cutscene id or any .mp4 against the game's needs").add_argument("target")
    sub = command("export", export, "copy a finished movie into Unity (dry run unless --write)")
    sub.add_argument("id")
    sub.add_argument("--write", action="store_true")
    sub.add_argument("--replace", action="store_true", help="overwrite a different movie with the same id")
    args = parser.parse_args(argv)
    try:
        return args.func(args) or 0
    except CutsceneError as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
