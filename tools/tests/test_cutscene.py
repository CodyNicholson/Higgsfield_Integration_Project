"""End-to-end tests on synthetic clips. Run: python3 -m unittest discover tools/tests"""

import contextlib
import copy
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cutscene
import storyboard

SCENE = {
    "id": "t_demo", "title": "Demo",
    "shots": [
        {"id": 1, "name": "wide", "duration": 2, "refs": [], "still": "A.", "motion": "B.", "trim_start": 0.5},
        {"id": 2, "name": "close", "duration": 1.5, "refs": [], "still": "A.", "motion": "B.", "tier": "hero"},
    ],
    "music": {"file": "audio/music.wav", "gain_db": -12},
    "cues": [{"file": "audio/hit.wav", "at": 2.0, "gain_db": -6}],
    "captions": [{"start": 0.6, "end": 1.95, "speaker": "Morrow", "portrait": "Morrow", "text": "Hold the wheel, {captain}."}],
}


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, args)], check=True)


def quiet(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = cutscene.main(list(argv))
    return code, out.getvalue()


class PipelineTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.clips = Path(temp.name)
        shots, audio = cls.clips / "shots", cls.clips / "audio"
        shots.mkdir()
        audio.mkdir()
        h264 = ("-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p")
        ffmpeg("-f", "lavfi", "-i", "testsrc2=s=1920x1080:r=30:d=3", "-f", "lavfi", "-i", "sine=300:r=44100:d=3",
               *h264, shots / "shot_01.mp4")
        ffmpeg("-f", "lavfi", "-i", "testsrc=s=864x496:r=24:d=2", *h264, shots / "shot_02.mp4")
        ffmpeg("-f", "lavfi", "-i", "sine=110:d=9", audio / "music.wav")
        ffmpeg("-f", "lavfi", "-i", "anoisesrc=d=0.3:a=0.5", audio / "hit.wav")

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        saved = cutscene.ROOT, cutscene.SCENES, cutscene.CONFIG
        self.addCleanup(lambda: [setattr(cutscene, n, v) for n, v in zip(("ROOT", "SCENES", "CONFIG"), saved)])
        cutscene.ROOT, cutscene.SCENES = self.root, self.root / "cutscenes"
        cutscene.CONFIG = copy.deepcopy(cutscene.CONFIG)
        cutscene.CONFIG["game"]["unity_project"] = "unity"
        cutscene.CONFIG["game"]["portraits"] = "portraits/{name}.png"
        (self.root / "portraits").mkdir()
        subprocess.run(["magick", "-size", "64x64", "xc:teal", self.root / "portraits/Morrow.png"], check=True)
        self.folder = self.root / "cutscenes" / "t_demo"
        for name in ("shots", "audio", "stills"):
            (self.folder / name).mkdir(parents=True)
        self.movies = self.root / "unity" / cutscene.CONFIG["game"]["movies_dir"]
        self.movies.mkdir(parents=True)
        self.content = self.root / "unity" / cutscene.CONFIG["game"]["campaign_content"]
        self.content.parent.mkdir(parents=True)
        self.wire(None)
        self.write(SCENE)

    def wire(self, movie):
        self.content.write_text(json.dumps({"missions": [{"id": "m1", "phases": [{"title": "P", "movie": movie}]}]}))

    def write(self, scene):
        (self.folder / "cutscene.json").write_text(json.dumps(scene))

    def media(self):
        for source in self.clips.rglob("*.*"):
            shutil.copy2(source, self.folder / source.relative_to(self.clips))

    def test_build_then_export(self):
        self.media()
        code, out = quiet("build", "t_demo")
        self.assertEqual(code, 0, out)
        self.assertTrue((self.folder / "out/sheet.png").exists())

        code, out = quiet("export", "t_demo")
        self.assertEqual(code, 0, out)
        self.assertIn("Dry run", out)
        self.assertIn("Not wired yet", out)
        self.assertEqual(list(self.movies.iterdir()), [])

        self.wire("t_demo")
        code, out = quiet("export", "t_demo", "--write")
        self.assertEqual(code, 0, out)
        self.assertIn("Played by m1: P", out)
        self.assertTrue((self.movies / "t_demo.mp4").exists())

        (self.movies / "t_demo.mp4").write_bytes(b"someone else's movie")
        code, out = quiet("export", "t_demo", "--write")
        self.assertEqual(code, 2, out)
        self.assertEqual((self.movies / "t_demo.mp4").read_bytes(), b"someone else's movie")

    def test_check_rejects_a_raw_clip(self):
        self.media()
        code, out = quiet("check", str(self.folder / "shots/shot_01.mp4"))
        self.assertEqual(code, 1)
        for problem in ("size is 1920x1080", "frame rate is 30/1", "faststart"):
            self.assertIn(problem, out)

    def test_short_clip_is_refused(self):
        self.media()
        scene = copy.deepcopy(SCENE)
        scene["shots"][1]["duration"] = 6
        self.write(scene)
        code, out = quiet("build", "t_demo")
        self.assertEqual(code, 2)
        self.assertIn("Shot 2 needs 6s", out)

    def test_renameable_captain_is_refused(self):
        scene = copy.deepcopy(SCENE)
        scene["captions"][0]["speaker"] = "VANE"
        scene["shots"][0]["motion"] = 'Morrow shouts "Vane, jump!"'
        problems = cutscene.validate(scene, "t_demo")
        self.assertEqual(len(problems), 2, problems)
        scene["captions"][0]["speaker"] = "Captain"
        scene["shots"][0]["motion"] = "Vane turns to the camera."
        self.assertEqual(cutscene.validate(scene, "t_demo"), [])

    def test_plan_builds_the_right_commands(self):
        scene = copy.deepcopy(SCENE)
        scene["shots"][0]["refs"] = ["Morrow"]
        self.write(scene)
        code, out = quiet("plan", "t_demo", "--offline")
        self.assertEqual(code, 0, out)
        self.assertIn("portraits/Morrow.png", out)
        self.assertRegex(out, r"kling_4_0_flash .*--mode image-to-video --duration 3 .*--start-image \S+shot_01\.png")
        self.assertRegex(out, r"seedance_2_5 .*--mode omni_reference --duration 4 .*--start-image \S+shot_02\.png")

        (self.root / "bible/characters").mkdir(parents=True)
        (self.root / "bible/characters/Morrow.png").touch()
        self.assertIn("bible", str(cutscene.reference("Morrow")))

    def test_plan_refuses_a_shot_longer_than_the_model_allows(self):
        scene = copy.deepcopy(SCENE)
        scene["shots"][0]["duration"] = 20
        self.write(scene)
        code, out = quiet("plan", "t_demo", "--offline")
        self.assertEqual(code, 2)
        self.assertIn("Split the shot", out)

    def frame(self, seconds):
        """Average colour of one frame of the built movie."""
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(seconds), "-i", self.folder / "out/t_demo.mp4", "-frames:v", "1",
                              "-vf", "scale=1:1:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True)
        return tuple(raw.stdout)

    def test_transitions_blend_without_moving_the_timeline(self):
        self.media()
        for number, colour in ((1, "red"), (2, "blue"), (3, "lime"), (4, "red"), (5, "blue")):
            ffmpeg("-f", "lavfi", "-i", f"color={colour}:s=1280x720:r=24:d=2.5", "-f", "lavfi", "-i", "sine=300:d=2.5",
                   "-c:v", "libx264", "-pix_fmt", "yuv420p", self.folder / f"shots/shot_{number:02d}.mp4")
        joins = [None, {"type": "dissolve", "seconds": 0.5}, {"type": "flash", "seconds": 0.5}, {"type": "cut"},
                 {"type": "black", "seconds": 0.5}]
        scene = {"id": "t_demo", "shots": [{"id": n + 1, "name": "s", "duration": 2, "still": "A.", "motion": "B.", "transition": j}
                                           for n, j in enumerate(joins)],
                 "cues": [{"file": "audio/music.wav", "at": 1, "seconds": 2, "fade_in": 0.2, "fade_out": 0.5}]}
        self.write(scene)
        code, out = quiet("build", "t_demo")
        self.assertEqual(code, 0, out)
        self.assertIn("seconds 10.0", out)
        self.assertTrue((self.folder / "out/joins.png").exists())
        red, green, blue = self.frame(1.9)
        self.assertTrue(red > 200 and blue < 40, "shot 1 is untouched until its join")
        red, green, blue = self.frame(2.25)
        self.assertTrue(80 < red < 180 and 80 < blue < 180, "both shots show halfway through the dissolve")
        self.assertGreater(min(self.frame(4.125)), 235, "the flash peaks at white")
        self.assertGreater(self.frame(5.9)[1], 200)
        self.assertGreater(self.frame(6.05)[0], 200, "a cut has no blend")
        self.assertLess(max(self.frame(8.25)), 20, "the dip reaches black")

    def test_animatic_fills_gaps_but_a_final_build_does_not(self):
        self.media()
        (self.folder / "board").mkdir()
        (self.folder / "shots/shot_01.mp4").rename(self.folder / "board/shot_01.mp4")
        (self.folder / "shots/shot_02.mp4").unlink()
        ffmpeg("-f", "lavfi", "-i", "color=red:s=1376x768", "-frames:v", "1", self.folder / "stills/shot_02.png")
        scene = copy.deepcopy(SCENE)
        scene["cues"][0]["temp"] = True
        self.write(scene)
        self.assertIn("placeholders", quiet("build", "t_demo")[1])
        code, out = quiet("build", "t_demo", "--animatic")
        self.assertEqual(code, 0, out)
        self.assertTrue((self.folder / "out/t_demo_animatic.mp4").exists())
        self.assertFalse((self.folder / "out/t_demo.mp4").exists())
        scene["cues"][0]["temp"] = False
        self.write(scene)
        self.assertIn("Missing clip", quiet("build", "t_demo")[1])

    def test_dialogue_too_fast_to_read_is_refused(self):
        scene = copy.deepcopy(SCENE)
        scene["captions"][0]["end"] = 1.0
        self.assertIn("too fast to read", cutscene.validate(scene, "t_demo")[0])

    def test_a_pause_holds_the_rest_of_the_line(self):
        scene = copy.deepcopy(SCENE)
        line = scene["captions"][0]
        line.update(start=0, end=2, text="It was... late.", pause={"after": "was...", "seconds": 1})
        self.assertEqual(cutscene.validate(scene, scene["id"]), [])
        path = Path(tempfile.mkdtemp()) / "captions.ass"
        cutscene.write_captions(scene, path)
        self.assertIn("{\\k2}.{\\k102}.{\\k2} {\\k2}l", path.read_text())
        line["end"] = 1.5  # 0.75 s to read it, plus the 1 s pause
        self.assertIn("too fast", " ".join(cutscene.validate(scene, scene["id"])))
        line["pause"]["after"] = "never"
        self.assertIn("pause needs", " ".join(cutscene.validate(scene, scene["id"])))

    def test_camera_shot_needs_a_still_but_no_paid_clip(self):
        scene = copy.deepcopy(SCENE)
        scene["shots"][1].update(tier="camera", camera={"zoom": [1, 1.1]})
        self.write(scene)
        self.media()
        self.assertNotRegex(quiet("plan", "t_demo", "--offline")[1], r"shot 2 .*: video")
        still = self.folder / "stills/shot_02.png"
        subprocess.run(["magick", "-size", "320x180", "xc:navy", still], check=True)
        clip = self.folder / "shots/shot_02.mp4"
        clip.rename(clip.with_name("shot_02_reject1.mp4"))
        code, out = quiet("build", "t_demo")
        self.assertEqual(code, 0, out)
        self.assertTrue((self.folder / "out/shot_02_camera.mp4").exists())

    def test_storyboard_makes_a_page_and_moving_panels(self):
        self.media()
        (self.folder / "board").mkdir()
        template = json.loads((Path(__file__).resolve().parents[2] / "cutscenes/_template/cutscene.json").read_text())
        scene = copy.deepcopy(SCENE)
        scene["board_end"] = template["board_end"]
        scene["cues"] = []  # one loud hit over near silence can't be levelled
        for shot in scene["shots"]:
            shot["board"] = template["shots"][0]["board"]
            for side, colour in (("start", "red"), ("end", "blue")):
                ffmpeg("-f", "lavfi", "-i", f"color={colour}:s=1280x720", "-frames:v", "1", self.folder / f"board/shot_{shot['id']:02d}_{side}.png")
            (self.folder / f"shots/shot_{shot['id']:02d}.mp4").unlink()
        self.write(scene)
        (self.folder / "brief.md").write_text("## Open questions\n\n1. **Who <speaks>?** Unsure. *Suggested:* nobody.\n")
        with contextlib.redirect_stdout(io.StringIO()):
            storyboard.main(["t_demo", "--offline"])
        self.assertIn("Who &lt;speaks&gt;?", (self.folder / "storyboard.html").read_text())
        code, out = quiet("build", "t_demo", "--animatic")
        self.assertEqual(code, 0, out)
        self.assertIn("Don't export", out)

    def test_transition_needs_a_longer_clip(self):
        self.media()
        scene = copy.deepcopy(SCENE)
        scene["shots"][0]["duration"] = 2.5
        scene["shots"][1]["transition"] = {"type": "dissolve", "seconds": 0.5}
        self.write(scene)
        code, out = quiet("build", "t_demo")
        self.assertEqual(code, 2)
        self.assertIn("feed the next transition", out)
        (self.folder / "shots/shot_01.mp4").unlink()
        self.assertRegex(quiet("plan", "t_demo", "--offline")[1], r"kling_4_0_flash .*--duration 4 ")

    def test_bad_transitions_are_refused(self):
        scene = copy.deepcopy(SCENE)
        scene["shots"][0]["transition"] = {"type": "dissolve", "seconds": 0.5}
        scene["shots"][1]["transition"] = {"type": "dissolve", "seconds": 1.4}
        self.assertEqual(len(cutscene.validate(scene, "t_demo")), 2)
        scene["shots"][1]["transition"] = {"type": "star wipe", "seconds": 0.5}
        self.assertIn("transition must be", cutscene.validate(scene, "t_demo")[0])

    def test_end_still_uses_a_model_that_can_land_on_it(self):
        scene = copy.deepcopy(SCENE)
        scene["shots"][0]["end_still"] = "Smoke fills the frame."
        self.assertIn("can't aim for a last frame", cutscene.validate(scene, "t_demo")[0])
        scene["shots"][0]["tier"] = "landing"
        self.write(scene)
        code, out = quiet("plan", "t_demo", "--offline")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"nano_banana_flash .*Smoke fills the frame.*--image-references \S+shot_01\.png")
        self.assertRegex(out, r"kling3_0 .*--start-image \S+shot_01\.png --end-image \S+shot_01_end\.png")

    def test_new_rejects_bad_ids(self):
        self.assertEqual(quiet("new", "../oops")[0], 2)
        self.assertEqual(quiet("new", "t_demo")[0], 2)


if __name__ == "__main__":
    unittest.main()
