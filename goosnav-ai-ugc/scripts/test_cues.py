"""Check opt-in audio cues on temporary test signals, without recordings."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


SCRIPT = Path(__file__).with_name("review.py")


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "needs FFmpeg")
class CueTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.clip = Path(folder.name) / "test take.mov"

    def make_clip(self, signal=None, *, delay=0, codec="pcm_s16le",
                  picture="color=black:s=96x64:r=25:d=0.4"):
        sound = (["-itsoffset", str(delay), "-f", "lavfi", "-i", signal, "-c:a", codec]
                 if signal else [])
        subprocess.run([
            "ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", picture, *sound,
            "-c:v", "mpeg4", "-output_ts_offset", "3", self.clip,
        ], check=True)

    def review(self, *options):
        return json.loads(subprocess.check_output([
            sys.executable, "-B", SCRIPT, self.clip, *options,
        ]))

    def test_two_clicks_on_cut_clock_with_audio_delay_and_shared_offset(self):
        cut = ("color=black:s=96x64:r=25:d=0.52[a];color=white:s=96x64:r=25:d=0.84[b];"
               "[a][b]concat=n=2:v=1:a=0")
        for codec in ("pcm_s16le", "aac"):
            with self.subTest(codec=codec):
                self.make_clip(
                    "aevalsrc='if(between(t,0.193,0.195)+between(t,0.753,0.755),0.7,0)':s=44100:d=1",
                    delay=0.327, codec=codec, picture=cut,
                )
                default = self.review()
                report = self.review("--accents")
                self.assertEqual(report.pop("accent_status"), "candidates")
                first, second = report.pop("candidate_accents_s")
                self.assertEqual(report, default)
                self.assertEqual(report["candidate_cuts_s"], [0.52])
                self.assertAlmostEqual(first, 0.52, delta=0.012)
                self.assertAlmostEqual(second, 1.08, delta=0.012)
                self.assertEqual(list(self.clip.parent.iterdir()), [self.clip])

    def test_silence_steady_sound_and_missing_track_are_distinct(self):
        for signal, status in (
            (None, "no_audio"),
            ("anullsrc=r=48000:cl=mono:d=0.4", "silent"),
            ("anoisesrc=r=48000:d=0.4:seed=42:amplitude=0.2", "no_accents"),
            ("aevalsrc='if(between(t,0.16,0.164),0.001,0)':s=48000:d=0.4", "no_accents"),
        ):
            with self.subTest(signal=signal):
                self.make_clip(signal)
                report = self.review("--accents")
                self.assertEqual(report["accent_status"], status)
                self.assertEqual(report["candidate_accents_s"], [])

    def test_no_stereo_cancellation_or_double_counting_reflections(self):
        click = "0.7*between(t,0.149,0.153)+0.2*between(t,0.185,0.186)"
        self.make_clip(f"aevalsrc='{click}|-({click})':s=48000:d=0.4")
        self.assertEqual(self.review("--accents")["candidate_accents_s"], [0.14])

    def test_partial_last_window_in_one_frame_clip(self):
        self.make_clip("aevalsrc='if(between(t,0.032,0.033),0.6,0)':s=48000:d=0.036",
                       picture="color=black:s=96x64:r=25:d=0.04")
        self.assertEqual(self.review("--accents")["candidate_accents_s"], [0.03])


if __name__ == "__main__":
    unittest.main()
