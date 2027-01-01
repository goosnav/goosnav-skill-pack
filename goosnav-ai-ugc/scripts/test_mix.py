"""Offline CLI tests with generated test signals, no recordings or music."""

from array import array
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


def ffmpeg(*args):
    return subprocess.check_output(["ffmpeg", "-v", "error", *args])


def samples(path):
    pcm = array("f", ffmpeg("-i", path, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"))
    if sys.byteorder != "little":
        pcm.byteswap()
    return pcm


def level(pcm, start, end):
    window = pcm[round(48000 * start):round(48000 * end)]
    return 10 * math.log10(sum(v * v for v in window) / len(window))


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "needs FFmpeg")
class MixTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        folder = TemporaryDirectory()
        cls.addClassCleanup(folder.cleanup)
        cls.root = Path(folder.name)
        cls.clip = cls.root / "delayed voice.mp4"
        cls.bed = cls.root / "room.wav"
        # Four seconds of picture with a delayed, shorter test signal.
        ffmpeg("-f", "lavfi", "-i", "color=s=96x64:r=24:d=4", "-itsoffset", "0.5",
               "-f", "lavfi", "-i", "sine=f=720:r=44100:d=1.5",
               "-c:v", "mpeg4", "-c:a", "aac", cls.clip)
        # A louder unused tail must have no influence on the gain.
        ffmpeg("-f", "lavfi", "-i", "anoisesrc=color=pink:seed=19:r=44100:d=6",
               "-af", "volume='if(lt(t,4),0.1,1)':eval=frame", "-ac", "2", cls.bed)

    def setUp(self):
        self.out = self.root / f"{self._testMethodName}.mp4"

    def render(self, bed=None, clip=None, speech=("0.6", "1.4"), extra=(), error=None):
        result = subprocess.run(
            [sys.executable, "-B", Path(__file__).with_name("mix.py"), clip or self.clip,
             bed or self.bed, "--speech", *speech, "--out", self.out, *extra],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 1 if error else 0, result.stderr)
        if error:
            self.assertIn(error, result.stderr)
            self.assertNotIn("Traceback", result.stderr)
        return result.stdout

    def test_preserves_picture_offset_gain_and_quiet_through_pauses(self):
        self.assertIn("30.0 dB below", self.render())
        source, result = samples(self.clip), samples(self.out)
        voice = level(source, 0.2, 1.1)
        self.assertAlmostEqual(level(result, 0.6, 1.4), voice, delta=0.3)
        for start, end in [(0.1, 0.4), (2.2, 2.9), (3.2, 3.9)]:
            self.assertAlmostEqual(level(result, start, end), voice - 30, delta=1.5)
        for start, end in [(0, 0.015), (3.985, 4)]:
            self.assertLess(level(result, start, end), voice - 40)
        streams = json.loads(subprocess.check_output([
            "ffprobe", "-v", "error", "-of", "json", "-show_entries",
            "stream=duration,channels", self.out,
        ]))["streams"]
        self.assertEqual(streams[1]["channels"], 1)
        for stream in streams:
            self.assertAlmostEqual(float(stream["duration"]), 4, places=3)
        packets = ["-map", "0:v:0", "-c", "copy", "-f", "data", "-"]
        self.assertEqual(ffmpeg("-i", self.clip, *packets), ffmpeg("-i", self.out, *packets))

    def test_quieter_setting_and_full_length_stereo_voice(self):
        clip = self.root / "stereo.mp4"
        ffmpeg("-i", self.clip, "-af", "aresample=48000:first_pts=0,apad=whole_dur=4",
               "-ac", "2", "-c:v", "copy", "-c:a", "aac", clip)
        self.assertIn("36.0 dB below", self.render(clip=clip, extra=["--below-db", "36"]))
        self.assertAlmostEqual(level(samples(self.out), 0.6, 1.4),
                               level(samples(clip), 0.6, 1.4), delta=0.3)

    def test_never_boosts_an_already_quiet_bed(self):
        quiet = self.root / "quiet.wav"
        ffmpeg("-i", self.bed, "-af", "volume=-40dB", quiet)
        self.assertIn("gain 0.0 dB", self.render(bed=quiet))

    def test_peak_guard_reduces_a_sparse_loud_bed(self):
        sparse = self.root / "sparse.wav"
        ffmpeg("-f", "lavfi", "-i", "aevalsrc=if(eq(n\\,120000)\\,0.8\\,0.0001):s=48000:d=4", sparse)
        self.render(bed=sparse)
        self.assertLess(max(map(abs, samples(self.out)[110000:130000])), 0.02)

    def test_rejects_short_or_silent_audio_and_bad_speech_windows(self):
        for name, signal, error in [
            ("short", "anoisesrc=d=3.9", "too short"),
            ("silent", "anullsrc=d=4", "silent"),
        ]:
            bed = self.root / f"{name}.wav"
            ffmpeg("-f", "lavfi", "-i", signal, bed)
            self.render(bed=bed, error=error)
        self.render(speech=("0", "0.3"), error="silent")
        self.render(speech=("1", "5"), error="speech window")
        self.render(speech=("nan", "2"), error="speech window")
        self.render(extra=["--below-db", "nan"], error="--below-db")
        self.assertFalse(self.out.exists())

    def test_aac_padding_does_not_count_toward_bed_length(self):
        bed = self.root / "short.m4a"
        ffmpeg("-f", "lavfi", "-i", "anoisesrc=r=48000:d=3.995", "-c:a", "aac", bed)
        self.render(bed=bed, error="too short")
        self.assertFalse(self.out.exists())

    def test_missing_input_missing_voice_and_no_overwrite(self):
        silent = self.root / "no track.mp4"
        ffmpeg("-i", self.clip, "-an", "-c:v", "copy", silent)
        self.render(clip=silent, error="voice track")
        self.render(bed=silent, error="audio track")
        self.render(clip=self.root / "absent.mp4", error="existing local")
        self.render(bed=self.root / "absent.wav", error="existing local")
        self.assertFalse(self.out.exists())
        self.out.write_bytes(b"original")
        self.render(error="new .mp4")
        self.assertEqual(self.out.read_bytes(), b"original")


if __name__ == "__main__":
    unittest.main()
