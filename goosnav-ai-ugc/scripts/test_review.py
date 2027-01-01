"""Check the bundled motion reference and the review CLI with local clips."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


MEDIA = shutil.which("ffmpeg") and shutil.which("ffprobe")
SCRIPT = Path(__file__).with_name("review.py")


class ReviewTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.clip = Path(temp.name) / "private take.mov"
        self.sheet = Path(temp.name) / "review.jpg"

    def make_clip(self, audio=None, cut=False):
        picture = "color=black:s=120x180:r=24:d=1"
        if cut:
            picture += "[a];color=white:s=120x180:r=24:d=1[b];[a][b]concat=n=2:v=1:a=0"
        sound = ["-f", "lavfi", "-i", audio, "-c:a", "pcm_s16le"] if audio else []
        subprocess.run([
            "ffmpeg", "-v", "error", "-f", "lavfi", "-i", picture, *sound,
            "-c:v", "mpeg4", "-output_ts_offset", "3", str(self.clip),
        ], check=True)

    def review(self, *args, error=None, env=None):
        result = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), str(self.clip), *map(str, args)],
            capture_output=True, encoding="utf-8", env=env,
        )
        if error:
            self.assertEqual(result.returncode, 1)
            self.assertFalse(result.stdout)
            self.assertIn(error, result.stderr)
            self.assertNotIn("Traceback", result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)

    def test_local_files_only_and_missing_tools(self):
        self.clip.touch()
        self.review(error="ffprobe", env={**os.environ, "PATH": ""})
        self.clip = "https://example.invalid/clip.mov"
        self.review(error="local video file")

    def test_refuses_overwrite(self):
        self.clip = self.sheet
        self.sheet.write_bytes(b"keep")
        self.review("--sheet", self.sheet, error="new .jpg")
        self.assertEqual(self.sheet.read_bytes(), b"keep")

    @unittest.skipUnless(shutil.which("ffprobe"), "requires ffprobe")
    def test_after_you_silent_motion_reference(self):
        clip = SCRIPT.parents[1] / "assets" / "after-you.mp4"
        report = json.loads(subprocess.check_output([
            "ffprobe", "-v", "error", "-count_frames", "-show_entries",
            "stream=codec_type,codec_name,width,height,avg_frame_rate,duration,nb_read_frames",
            "-of", "json", clip,
        ]))
        self.assertEqual([stream["codec_type"] for stream in report["streams"]], ["video"])
        video = report["streams"][0]
        self.assertEqual(video["codec_name"], "h264")
        self.assertEqual((video["width"], video["height"]), (720, 1280))
        self.assertEqual(video["avg_frame_rate"], "24/1")
        self.assertEqual(int(video["nb_read_frames"]), 144)
        self.assertEqual(float(video["duration"]), 6)

    @unittest.skipUnless(MEDIA, "requires ffmpeg and ffprobe")
    def test_relative_cut_quiet_interval_and_sheet(self):
        self.make_clip("sine=d=2:r=48000,volume=enable='between(t,0.5,1.0)':volume=0", cut=True)
        original = self.clip.read_bytes()
        report = self.review("--sheet", self.sheet)
        self.assertEqual(original, self.clip.read_bytes())
        self.assertEqual(report["duration_s"], 2)
        self.assertEqual((report["width"], report["height"], report["fps"]), (120, 180, 24))
        self.assertEqual(report["candidate_cuts_s"], [1])
        self.assertEqual(report["candidate_cuts_per_10s"], 5)
        self.assertTrue(report["has_audio"])
        self.assertEqual(report["audio_channels"], 1)
        self.assertAlmostEqual(report["integrated_lufs"], -23, delta=2)
        self.assertAlmostEqual(report["true_peak_dbtp"], -17, delta=2)
        (start, end), = report["low_audio_s"]
        self.assertAlmostEqual(start, 0.5, delta=0.04)
        self.assertAlmostEqual(end, 1, delta=0.04)
        self.assertEqual(report["sheet_times_s"], [round(i / 6, 3) for i in range(12)])
        self.assertTrue(self.sheet.read_bytes().startswith(b"\xff\xd8"))

    @unittest.skipUnless(MEDIA, "requires ffmpeg and ffprobe")
    def test_matched_sheet_has_actual_times_grid_and_clock_margin(self):
        self.make_clip(cut=True)
        original = self.clip.read_bytes()
        report = self.review("--sheet", self.sheet, "--grid", "--at", 0, 0.51, 1)
        self.assertEqual(report["sheet_targets_s"], [0, 0.51, 1])
        self.assertEqual(report["sheet_times_s"], [0, 0.542, 1])
        self.assertEqual(original, self.clip.read_bytes())
        # Inspect a strip of the first black frame, away from horizontal rules.
        # Each tenth and the center line should be visible. Time is below the image.
        width, height = map(int, subprocess.check_output([
            "ffprobe", "-v", "error", "-show_entries", "stream=width,height",
            "-of", "csv=p=0", self.sheet,
        ]).split(b","))
        self.assertEqual(height, 640 + 28 + 8)
        pixels = subprocess.check_output([
            "ffmpeg", "-v", "error", "-i", self.sheet, "-pix_fmt", "gray", "-f", "rawvideo", "-",
        ])
        cell = (width - 16) // 3
        row = pixels[36 * width + 4:36 * width + 4 + cell]
        white_start = 36 * width + 4 + 2 * (cell + 4)
        white = pixels[white_start:white_start + cell]
        for n in range(1, 10):
            pos = round(cell * n / 10)
            self.assertGreater(max(row[pos - 2:pos + 3]), 55)
            self.assertLess(min(white[pos - 2:pos + 3]), 215)
        self.assertGreater(max(pixels[width * 645:width * 671]), 160)

    @unittest.skipUnless(MEDIA, "requires ffmpeg and ffprobe")
    def test_frame_requests_reject_ambiguous_or_missing_times(self):
        self.make_clip()
        self.review("--grid", error="requires --sheet")
        for times, reason in [
            ([-0.1], "within the clip"), ([1], "within the clip"), (["nan"], "within the clip"),
            ([i / 20 for i in range(13)], "1 to 12"), ([0.5, 0.1], "increasing"),
            ([0, 0], "increasing"), ([0.001, 0.01], "same frame"), ([0.99], "no frame"),
        ]:
            with self.subTest(times=times):
                self.review("--sheet", self.sheet, "--at", *times, error=reason)
                self.assertFalse(self.sheet.exists())

    @unittest.skipUnless(MEDIA, "requires ffmpeg and ffprobe")
    def test_detail_frames_span_contact_and_keep_playback_times(self):
        self.make_clip(cut=True)
        report = self.review("--sheet", self.sheet, "--detail-from", "0.81")
        self.assertEqual(report["sheet_times_s"], [round(i / 24, 3) for i in range(20, 32)])
        self.assertEqual(report["candidate_cuts_s"], [1])
        self.assertTrue(self.sheet.read_bytes().startswith(b"\xff\xd8"))

    @unittest.skipUnless(MEDIA, "requires ffmpeg and ffprobe")
    def test_detail_near_end_and_invalid_requests(self):
        self.make_clip()
        self.review("--detail-from", 0, error="requires --sheet")
        for start in (-1, 1, "nan"):
            self.review("--sheet", self.sheet, "--detail-from", start, error="within the clip")
        self.assertFalse(self.sheet.exists())
        report = self.review("--sheet", self.sheet, "--detail-from", 0.9)
        self.assertEqual(report["sheet_times_s"], [0.917, 0.958])

    @unittest.skipUnless(MEDIA, "requires ffmpeg and ffprobe")
    def test_silent_track(self):
        self.make_clip("anullsrc=r=48000:cl=mono:d=1")
        report = self.review()
        self.assertTrue(report["has_audio"])
        self.assertIsNone(report["integrated_lufs"])
        self.assertIsNone(report["true_peak_dbtp"])
        self.assertEqual(report["low_audio_s"], [[0, 1]])

    @unittest.skipUnless(MEDIA, "requires ffmpeg and ffprobe")
    def test_no_audio_track(self):
        self.make_clip()
        report = self.review()
        self.assertFalse(report["has_audio"])
        self.assertEqual(report["audio_channels"], 0)
        self.assertIsNone(report["integrated_lufs"])
        self.assertIsNone(report["true_peak_dbtp"])
        self.assertEqual(report["low_audio_s"], [])
        self.assertEqual(report["candidate_cuts_s"], [])
        self.assertNotIn("sheet_times_s", report)


if __name__ == "__main__":
    unittest.main()
