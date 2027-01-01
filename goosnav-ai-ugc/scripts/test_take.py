"""Exercise take.py through the same local entry point as a production plan."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class TakeTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.source = Path(temp.name) / "plan.json"
        self.out = Path(temp.name) / "new take"
        self.plan = {
            "duration": 6,
            "ratio": "4:3",
            "setup": "Two friends by the shore.\nA small stone each.",
            "beats": [
                {"end": 2.235, "cue": "Under her breath.", "speaker": "Ana", "line": "¿Cuántas?"},
                {"end": 3.685, "cue": "The stone skips twice."},
                {"end": 6, "cue": "Still counting.", "speaker": "Paz", "line": "Una. Dos."},
            ],
        }

    def render(self, expected=0, **changes):
        self.source.write_text(json.dumps({**self.plan, **changes}), encoding="utf-8")
        script = Path(__file__).with_name("take.py")
        run = subprocess.run(
            [sys.executable, "-B", str(script), str(self.source), "--out", str(self.out)],
            capture_output=True, encoding="utf-8",
        )
        self.assertEqual(run.returncode, expected, run.stderr)
        self.assertNotIn("Traceback", run.stderr)
        return run.stderr

    def read(self, name):
        return (self.out / name).read_text(encoding="utf-8")

    def test_dialogue_and_captions_preserve_the_hold(self):
        self.assertFalse(self.render())
        self.assertEqual(self.read("script.txt"), "¿Cuántas?\nUna. Dos.\n")
        self.assertEqual(self.read("draft.srt"), (
            "1\n00:00:00,000 --> 00:00:02,235\n¿Cuántas?\n\n"
            "2\n00:00:03,685 --> 00:00:06,000\nUna. Dos.\n\n"
        ))
        prompt = self.read("prompt.txt")
        self.assertIn(self.plan["setup"], prompt)
        self.assertIn('Ana: "¿Cuántas?"', prompt)
        self.assertIn("2.235–3.685 s. The stone skips twice.\nNo speech.", prompt)
        self.assertIn('Paz: "Una. Dos."', prompt)

    def test_doorframe_captions_leave_the_pause_clear(self):
        plan = Path(__file__).parents[1] / "assets" / "doorframe.json"
        self.plan = json.loads(plan.read_text(encoding="utf-8"))
        self.render()
        lines = [beat["line"] for beat in self.plan["beats"] if "line" in beat]
        self.assertEqual(len(lines), 4)
        self.assertEqual(self.read("script.txt").splitlines(), lines)
        captions = self.read("draft.srt").strip().split("\n\n")
        self.assertEqual([cue.splitlines()[2] for cue in captions], lines)
        self.assertIn(" --> 00:00:08,400\n", captions[1])
        self.assertIn("\n00:00:09,850 --> ", captions[2])

    def test_no_speech_creates_empty_tracks(self):
        self.render(beats=[{"end": 6, "cue": "Listen to the splash."}])
        self.assertIn("Listen to the splash.", self.read("prompt.txt"))
        self.assertNotIn("Completely silent", self.read("prompt.txt"))
        self.assertIn("Listen to the splash.", self.read("actions.txt"))
        self.assertFalse((self.out / "overlay.srt").exists())
        self.assertEqual(self.read("script.txt"), "")
        self.assertEqual(self.read("draft.srt"), "")

    def test_silent_action_script_and_separate_post_text(self):
        self.render(silent=True, overlay="Por fin.\r\n¡Bolsillos!", beats=[
            {"end": 1.5, "cue": "Step out."}, {"end": 6, "cue": "Let the ribbon settle."}
        ])
        self.assertEqual(self.read("actions.txt"),
                         "0.000–1.500 s. Step out.\n1.500–6.000 s. Let the ribbon settle.\n")
        self.assertEqual(self.read("overlay.srt"),
                         "1\n00:00:00,000 --> 00:00:06,000\nPor fin.\n¡Bolsillos!\n\n")
        for name in ("prompt.txt", "script.txt", "draft.srt", "actions.txt"):
            self.assertNotIn("Bolsillos", self.read(name))
        self.assertIn("Completely silent", self.read("prompt.txt"))
        self.assertNotIn("Expressions", self.read("prompt.txt"))
        self.assertNotIn("lip-sync", self.read("prompt.txt"))
        self.assertEqual(self.read("script.txt") + self.read("draft.srt"), "")

    def test_rejects_ambiguous_sound_and_markup(self):
        for change in ({"silent": "false"}, {"silent": True}, {"overlay": 1},
                       {"overlay": "a\n\nb"}, {"overlay": "{\\an8}Title"}, {"overlay": "1 --> 2"}):
            with self.subTest(change=change):
                self.render(expected=1, **change)
                self.assertFalse(self.out.exists())

    def test_overlay_does_not_replace_spoken_captions(self):
        self.render(overlay="First day back")
        self.assertIn("First day back", self.read("overlay.srt"))
        self.assertNotIn("First day back", self.read("prompt.txt"))
        self.assertIn("¿Cuántas?", self.read("draft.srt"))
        self.assertFalse((self.out / "actions.txt").exists())

    def test_pace_warning_is_local_and_never_rewrites(self):
        line = "You only have one more stone in your pocket."
        self.plan["beats"][-1]["line"] = line
        warning = self.render()
        self.assertIn("Beat 3", warning)
        self.assertIn("rough English estimate", warning)
        self.assertIn(line, self.read("script.txt"))
        self.assertIn(line, self.read("draft.srt"))

    def test_rejects_invalid_plan_before_writing(self):
        beats = self.plan["beats"]
        bad_plans = [
            {"duration": 6.001}, {"duration": True}, {"duration": 0}, {"duration": "6"},
            {"ratio": "0:1"}, {"setup": " "}, {"beats": []}, {"extra": 5},
        ]
        for edit in (
            {"end": 2.235}, {"end": 1}, {"end": 3.0001}, {"end": 7}, {"cue": ""},
            {"line": "Hey"}, {"speaker": "Paz"}, {"speaker": "Paz", "line": "Two\nlines"},
            {"start": 2.34},
        ):
            bad_plans.append({"beats": [beats[0], {**beats[1], **edit}, beats[2]]})
        for update in bad_plans:
            with self.subTest(update=update):
                self.render(expected=1, **update)
                self.assertFalse(self.out.exists())

    def test_refuses_overwrite(self):
        self.render()
        self.plan["beats"][0]["line"] = "Changed."
        self.render(expected=1)
        self.assertTrue(self.read("script.txt").startswith("¿Cuántas?"))


if __name__ == "__main__":
    unittest.main()
