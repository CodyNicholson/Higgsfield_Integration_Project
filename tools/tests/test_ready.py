"""Tests for the shoot queue. Run: python3 -m unittest discover tools/tests"""

import contextlib
import copy
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cutscene
import ready

SCENE = {
    "id": "t_demo", "title": "Demo", "queue": {"order": 1, "approved": ""},
    "batches": [{"name": "Stills", "goal": "Look.", "stop": "Ask.", "jobs": ["1 still", "2 still", "2 end still"]},
                {"name": "Clips", "goal": "Move.", "stop": "Build.", "jobs": ["1 video", "2 video"]}],
    "shots": [
        {"id": 1, "name": "wide", "duration": 3, "tier": "budget", "refs": ["t_demo/board/shot_01_start.png"], "still": "A.", "motion": "B.",
         "check": ["First frame: four people", "Clip: no melting"], "fallback": "Use the still.", "board": {"x": 1}},
        {"id": 2, "name": "close", "duration": 3, "tier": "budget", "refs": ["t_demo/stills/shot_01.png"], "end_refs": ["t_demo/stills/shot_02.png"],
         "still": "C.", "end_still": "D.", "motion": "E.", "check": ["First frame: one", "Last frame: smoke", "Clip: two"], "fallback": "Cut it.", "board": {"x": 1}},
    ],
    "cues": [{"file": "audio/hit.wav", "at": 1}],
    "captions": [{"start": 0, "end": 3, "speaker": "Morrow", "text": "Sorry, Captain\u2014it\u2019s over."}],
}


class ReadyTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        saved = cutscene.ROOT, cutscene.SCENES, cutscene.CONFIG
        self.addCleanup(lambda: [setattr(cutscene, n, v) for n, v in zip(("ROOT", "SCENES", "CONFIG"), saved)])
        cutscene.ROOT, cutscene.SCENES = self.root, self.root / "cutscenes"
        cutscene.CONFIG = copy.deepcopy(cutscene.CONFIG)
        cutscene.CONFIG["game"]["unity_project"] = "unity"
        self.folder = self.root / "cutscenes/t_demo"
        for name in ("board", "audio", "stills", "shots"):
            (self.folder / name).mkdir(parents=True)
        for shot in (1, 2):
            for side in ("start", "end"):
                (self.folder / f"board/shot_{shot:02d}_{side}.png").touch()
        (self.folder / "audio/hit.wav").touch()
        (self.folder / "brief.md").write_text("# Demo\n\n## Decided\n\n1. Fine.\n")
        (self.root / "unity").mkdir()
        (self.root / "unity/script.md").write_text('> "Sorry, Captain - it\'s over. Goodbye."')
        self.write(SCENE)

    def write(self, scene):
        (self.folder / "cutscene.json").write_text(json.dumps(scene))

    def run_tool(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = ready.main([*argv, "--offline"])
        return code, out.getvalue()

    def problems(self, change):
        scene = copy.deepcopy(SCENE)
        change(scene)
        self.write(scene)
        code, out = self.run_tool("t_demo")
        self.assertEqual(code, 1, out)
        return out

    def test_complete_package_gets_a_shoot_sheet(self):
        code, out = self.run_tool("t_demo")
        self.assertEqual(code, 0, out)
        sheet = (self.folder / "SHOOT.md").read_text()
        self.assertIn("Needs `shot_01.png` first", sheet)
        self.assertNotIn(str(self.root), sheet)
        self.assertRegex(sheet, r"- \[ \] Smoke")
        last = next(line for line in sheet.splitlines() if "'D. " in line)
        self.assertEqual(last.count("--image-references"), 1, "end_refs replaces the usual references")

    def test_gaps_are_named(self):
        self.assertIn("not in the game's script", self.problems(lambda s: s["captions"][0].update(text="A line that was cut.")))
        self.assertIn("placeholder", self.problems(lambda s: s["cues"][0].update(temp=True)))
        self.assertIn("Use one", self.problems(lambda s: s["shots"][0]["refs"].append("t_demo/board/shot_01_end.png")))
        self.assertIn("quotes a spoken line", self.problems(lambda s: s["shots"][0].update(motion='He says "Stop."')))
        self.assertIn("no 'Last frame:' line", self.problems(lambda s: s["shots"][1]["check"].pop(1)))
        self.assertIn("'2 video' is in no batch", self.problems(lambda s: s["batches"][1]["jobs"].pop()))
        self.assertIn("'2 still' comes before shot_01.png", self.problems(lambda s: s["batches"][0]["jobs"].reverse()))
        self.write(SCENE)
        (self.folder / "brief.md").write_text("## Open questions\n\n1. **Who?**\n")
        self.assertIn("open questions", self.run_tool("t_demo")[1])

    def test_queue_page_follows_the_files(self):
        page = self.root / "cutscenes/QUEUE.md"
        self.run_tool("t_demo")
        self.run_tool()
        self.assertIn("(t_demo/SHOOT.md) `t_demo` | Ready |", page.read_text())
        (self.folder / "stills/shot_01.png").touch()
        self.run_tool()
        self.assertIn("| Shooting |", page.read_text())
        for name in ("stills/shot_02.png", "stills/shot_02_end.png", "shots/shot_01.mp4", "shots/shot_02.mp4"):
            (self.folder / name).touch()
        self.run_tool()
        self.assertIn("| Made |", page.read_text())

    def test_plan_prints_one_batch_in_order(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(cutscene.main(["plan", "t_demo", "--batch", "1", "--offline"]), 0)
        self.assertEqual(out.getvalue().count("higgsfield generate create"), 3)
        self.assertIn("not yet: first make shot_01.png", out.getvalue())
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(cutscene.main(["plan", "t_demo", "--batch", "9", "--offline"]), 2)


if __name__ == "__main__":
    unittest.main()
