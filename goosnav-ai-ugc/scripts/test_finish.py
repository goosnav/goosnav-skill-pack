"""Check the finish CLI on short, local test signals."""

from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


def ffmpeg(*args):
    return subprocess.check_output(["ffmpeg", "-v", "error", *args])


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "needs FFmpeg")
class FinishTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.clip = Path(folder.name) / "master clip.mp4"
        self.out = Path(folder.name) / "finished clip.mp4"

    def make_clip(self, audio=False):
        sound = ["-f", "lavfi", "-i", "sine=r=48000:d=1", "-c:a", "aac"] if audio else []
        ffmpeg("-f", "lavfi", "-i", "color=gray:s=180x320:r=12:d=1", *sound,
               "-c:v", "mpeg4", self.clip)

    def finish(self, *args, error=None, error_code=1):
        result = subprocess.run(
            [sys.executable, "-B", Path(__file__).with_name("finish.py"), self.clip,
             "--out", self.out, *args], capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, error_code if error else 0, result.stderr)
        if error:
            self.assertIn(error, result.stderr)
            self.assertNotIn("Traceback", result.stderr)

    def frames(self, path):
        data = ffmpeg("-i", path, "-vf", "extractplanes=y", "-f", "rawvideo", "-")
        size = 180 * 320
        self.assertEqual(len(data), 12 * size)
        return [data[i:i + size] for i in range(0, len(data), size)]

    def assert_video_only(self):
        streams = subprocess.check_output([
            "ffprobe", "-v", "error", "-show_entries", "stream=codec_type",
            "-of", "csv=p=0", self.out,
        ])
        self.assertEqual(streams.split(), [b"video"])

    def assert_caption_center(self, frame, y):
        # Find the white lettering against the gray test frame.
        letters = [i for i, value in enumerate(frame) if value > 190]
        self.assertTrue(letters)
        columns = [i % 180 for i in letters]
        self.assertAlmostEqual((min(columns) + max(columns)) / 2, 90, delta=6)
        self.assertAlmostEqual((letters[0] // 180 + letters[-1] // 180) / 2, y, delta=12)

    def test_subtle_temporal_grain_preserves_audio_and_refuses_overwrite(self):
        self.make_clip(audio=True)
        original = self.clip.read_bytes()
        self.finish()
        self.assertEqual(self.clip.read_bytes(), original)
        packets = ["-map", "0:a:0", "-c", "copy", "-f", "data", "-"]
        self.assertEqual(ffmpeg("-i", self.clip, *packets), ffmpeg("-i", self.out, *packets))
        gray = self.frames(self.clip)[0][0]
        frames = self.frames(self.out)
        self.assertNotEqual(frames[0], frames[-1])
        for frame in frames:
            self.assertLess(min(frame), max(frame))
            self.assertLessEqual(max(gray - min(frame), max(frame) - gray), 8)
        finished = self.out.read_bytes()
        self.finish(error="new .mp4")
        self.assertEqual(self.out.read_bytes(), finished)

    def test_caption_only_during_cue_on_video_without_audio(self):
        self.make_clip()
        captions = self.clip.with_name("reviewer's words, final.srt")
        captions.write_text("1\n00:00:00,250 --> 00:00:00,750\nReady?\n", encoding="utf-8")
        self.finish("--grain", "0", "--captions", captions)
        self.assert_video_only()
        # Only frames 3 through 8 should contain high-contrast lettering.
        frames = self.frames(self.out)
        visible = [i for i, frame in enumerate(frames) if max(frame) - min(frame) > 80]
        self.assertEqual(visible, list(range(3, 9)))
        for i in visible:
            self.assert_caption_center(frames[i], 245)

    def test_mute_alone_copies_video_with_or_without_input_audio(self):
        self.make_clip(audio=True)
        packets = ["-map", "0:v:0", "-c", "copy", "-f", "data", "-"]
        original = ffmpeg("-i", self.clip, *packets)
        self.assertTrue(original)
        for name in ("muted.mp4", "already silent.mp4"):
            self.out = self.clip.with_name(name)
            self.finish("--mute", "--grain", "0")
            self.assert_video_only()
            self.assertEqual(ffmpeg("-i", self.out, *packets), original)
            self.clip = self.out

    def test_mute_with_grain_and_full_length_caption_at_each_position(self):
        self.make_clip(audio=True)
        captions = self.clip.with_suffix(".srt")
        captions.write_text("1\n00:00:00,000 --> 00:00:01,000\nReady?\n", encoding="utf-8")
        for position, y in (("top", 75), ("middle", 160), ("bottom", 245)):
            with self.subTest(position=position):
                self.out = self.clip.with_name(f"{position}.mp4")
                self.finish("--mute", "--captions", captions, "--position", position)
                self.assert_video_only()
                for frame in self.frames(self.out):
                    self.assert_caption_center(frame, y)

    def test_reject_position_without_captions_or_unknown_position(self):
        self.make_clip()
        self.finish("--position", "bottom", error="--position requires --captions")
        self.finish("--position", "left", error="invalid choice", error_code=2)
        self.assertFalse(self.out.exists())

    def test_no_effect_or_missing_captions_writes_nothing(self):
        self.make_clip()
        self.finish("--grain", "0", error="grain strength")
        self.finish("--captions", self.clip.with_suffix(".srt"), error="SRT")
        self.assertFalse(self.out.exists())


if __name__ == "__main__":
    unittest.main()
