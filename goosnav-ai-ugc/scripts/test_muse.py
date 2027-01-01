"""Offline CLI and HTTP contract tests for muse.py."""

import base64
import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import muse


def reply(data, status=200):
    response = io.BytesIO(data if isinstance(data, bytes) else json.dumps(data).encode())
    response.status = status
    return response


def job(status):
    return reply({"id": "video_123", "status": status})


class MuseTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.prompt = Path(tmp.name) / "script.txt"
        self.prompt.write_text("A fictional maker folds a paper crane.", encoding="utf-8")
        self.out = Path(tmp.name) / "take.mp4"
        self.create = [str(self.prompt), "--duration", "12"]
        self.log = io.StringIO()
        self.mp4 = b"\0\0\0\x14ftypisom" + bytes(8)
        self.start(contextlib.redirect_stdout(self.log))
        self.start(contextlib.redirect_stderr(self.log))
        self.start(patch.dict(os.environ, {"MODEL_API_KEY": "fake-test-key"}))
        self.start(patch.object(muse.time, "sleep"))
        self.connect = self.start(patch.object(muse.http.client, "HTTPSConnection"))
        self.conn = self.connect.return_value

    def start(self, manager):
        self.addCleanup(manager.__exit__, None, None, None)
        return manager.__enter__()

    def invoke(self, *args):
        muse.main([*args, "--out", str(self.out)])

    def reject(self, *args):
        with self.assertRaises(SystemExit) as exc:
            self.invoke(*args)
        self.assertNotEqual(exc.exception.code, 0)
        self.assertNotIn("fake-test-key", self.log.getvalue())
        self.assertNotIn("paper crane", self.log.getvalue())

    def test_preflight_offline_even_without_a_key(self):
        del os.environ["MODEL_API_KEY"]
        self.invoke(*self.create)
        self.assertIn("9:16", self.log.getvalue())
        self.assertIn("12s", self.log.getvalue())
        self.reject(*self.create, "--submit")
        self.assertFalse(self.out.exists())
        self.connect.assert_not_called()

    def test_estimate_without_video_input(self):
        self.invoke(*self.create, "--max-usd", "0.96")
        self.assertIn("USD 0.96", self.log.getvalue())
        for amount in ("NaN", "Infinity", "bad", "-1", "0", "0.959"):
            self.reject(*self.create, "--max-usd", amount, "--submit")
        self.reject(*self.create, "--input-seconds", "4", "--submit")
        self.reject("--resume", "video_1", "--max-usd", "1")
        self.reject("--resume", "video_1", "--input-seconds", "4")
        self.connect.assert_not_called()

    def test_estimate_includes_reference_seconds(self):
        self.prompt.write_text("Use @Video1 for motion and @Video2 for light.", encoding="utf-8")
        refs = [*self.create, "--video", "video_7", "--video", "file-a"]
        self.invoke(*refs, "--input-seconds", "8", "--max-usd", "1.60")
        self.assertIn("USD 1.60", self.log.getvalue())
        self.reject(*refs, "--input-seconds", "8", "--max-usd", "1.59", "--submit")
        for duration in ("0", "7", "8.5", "31"):
            self.reject(*refs, "--input-seconds", duration, "--submit")
        self.reject(*refs, "--max-usd", "3.35", "--submit")
        self.connect.assert_not_called()

    def test_after_you_motion_and_image_references(self):
        prompt = Path(__file__).parents[1] / "assets" / "after-you.txt"
        creator = self.out.with_name("creator.jpg")
        room = self.out.with_name("room.png")
        creator.write_bytes(b"\xff\xd8\xff" + bytes(15))
        room.write_bytes(b"\x89PNG\r\n\x1a\n" + bytes(8))
        args = [str(prompt), "--duration", "6", "--image", str(creator), "--image", str(room),
                "--video", "video_motion", "--input-seconds", "6"]
        self.invoke(*args, "--max-usd", "0.96")
        self.assertIn("USD 0.96", self.log.getvalue())
        self.reject(*args, "--max-usd", "0.95", "--submit")
        self.assertIn("Estimate exceeds --max-usd", self.log.getvalue())
        self.connect.assert_not_called()
        self.assertFalse(self.out.exists())

        self.conn.getresponse.side_effect = [job("completed"), reply(self.mp4)]
        self.invoke(*args, "--max-usd", "0.96", "--submit")
        data = json.loads(self.conn.request.call_args_list[0].args[2])
        self.assertEqual(data["duration"], 6)
        self.assertEqual(data["reference_videos"], [{"video_id": "video_motion"}])
        images = [base64.b64decode(x["image_url"].split(",")[1]) for x in data["reference_images"]]
        self.assertEqual(images, [creator.read_bytes(), room.read_bytes()])

    def test_estimate_reserves_unknown_continuation_length(self):
        continuation = [*self.create, "--previous", "video_old"]
        self.invoke(*continuation, "--max-usd", "3.36")
        self.assertIn("Reserving 30s", self.log.getvalue())
        self.assertIn("USD 3.36", self.log.getvalue())
        self.reject(*continuation, "--max-usd", "3.35", "--submit")
        self.connect.assert_not_called()
        self.conn.getresponse.side_effect = [job("completed"), reply(self.mp4)]
        self.invoke(*continuation, "--input-seconds", "4", "--max-usd", "1.28", "--submit")
        data = json.loads(self.conn.request.call_args_list[0].args[2])
        self.assertEqual(set(data), {"model", "prompt", "duration", "ratio", "previous_video"})
        self.assertIn("USD 1.28", self.log.getvalue())

    def test_local_errors_before_sending(self):
        for invalid in [
            ["--duration", "3"], ["--duration", "31"], ["--duration", "5.5"], ["--ratio", "2:1"],
            ["--previous", "../bad"], ["--resume", "video_1"], ["--image", str(self.prompt)],
        ]:
            self.reject(*self.create, "--submit", *invalid)
        self.reject("--resume", "video_1/../../x")
        self.reject(*self.create, "--resume", "video_1")
        self.reject(*self.create, "--sub")
        for text in ("  ", "{script}", "{image1}", "@image1", "@ImageN", "@Image2", "@Video1", "@Audio1"):
            self.prompt.write_text(text, encoding="utf-8")
            self.reject(*self.create, "--submit")
        self.prompt.write_text("@Image1", encoding="utf-8")
        self.reject(*self.create, "--image", str(self.prompt), "--submit")
        self.connect.assert_not_called()

    def test_continuation_and_image_order(self):
        self.prompt.write_text("Continue the previous video. @Image2 holds @Image1.", encoding="utf-8")
        one, two = self.out.with_suffix(".png"), self.out.with_suffix(".jpg")
        one.write_bytes(b"\x89PNG\r\n\x1a\n" + bytes(8))
        two.write_bytes(b"\xff\xd8\xff" + bytes(15))
        self.conn.getresponse.side_effect = [job("queued"), job("in_progress"), job("completed"), reply(self.mp4)]
        self.invoke(*self.create, "--image", str(one), "--image", str(two), "--ratio", "4:3",
                    "--previous", "video_old", "--submit")
        for connect in self.connect.call_args_list:
            self.assertEqual(connect.args[0], "api.meta.ai")
        calls = self.conn.request.call_args_list
        self.assertEqual([call.args[:2] for call in calls], [
            ("POST", "/v1/videos"), ("GET", "/v1/videos/video_123"),
            ("GET", "/v1/videos/video_123"), ("GET", "/v1/videos/video_123/content"),
        ])
        data = json.loads(calls[0].args[2])
        self.assertEqual(data["model"], "muse-video-2.0")
        self.assertEqual(data["ratio"], "4:3")
        self.assertEqual(data["duration"], 12)
        self.assertEqual(data["previous_video"], {"video_id": "video_old"})
        images = [base64.b64decode(x["image_url"].split(",")[1]) for x in data["reference_images"]]
        self.assertEqual(images, [one.read_bytes(), two.read_bytes()])
        self.assertEqual(self.out.read_bytes(), self.mp4)
        self.assertIn("--resume video_123", self.log.getvalue())
        self.assertNotIn("@Image", self.log.getvalue())
        self.assertNotIn("fake-test-key", self.log.getvalue())

    def test_timed_plan_matches_the_billable_job(self):
        self.prompt.write_text("12 seconds, 4:3.\nA single shot of a pottery wheel.", encoding="utf-8")
        self.reject(*self.create, "--submit")
        self.reject(str(self.prompt), "--duration", "15", "--ratio", "4:3", "--submit")
        self.invoke(*self.create, "--ratio", "4:3")
        self.connect.assert_not_called()

    def test_reference_edit_is_separate_from_continuation(self):
        self.prompt.write_text("Use @Video1 for motion, @Video2 for light and @Audio1 for voice.")
        refs = ["--video", "video_7", "--video", "file-a"]
        for invalid in ("video_7", "../sample", "https://invalid.test"):
            self.reject(*self.create, *refs, "--voice", invalid, "--submit")
        self.reject("--resume", "video_7", "--voice", "file-x")
        self.connect.assert_not_called()
        self.conn.getresponse.side_effect = [job("completed"), reply(self.mp4)]
        self.invoke(*self.create, *refs, "--voice", "file-x", "--submit")
        data = json.loads(self.conn.request.call_args_list[0].args[2])
        self.assertNotIn("previous_video", data)
        self.assertEqual(data["reference_videos"], [{"video_id": "video_7"}, {"file_id": "file-a"}])
        self.assertEqual(data["reference_audios"], [{"file_id": "file-x"}])

    def test_no_repost_or_redirect(self):
        for response in (TimeoutError("fake-test-key"), reply(b"private", 302), reply({"id": "/wrong"})):
            self.conn.reset_mock()
            self.conn.getresponse.side_effect = [response]
            self.reject(*self.create, "--submit")
            self.assertEqual(self.conn.request.call_count, 1)
        self.assertIn("job list", self.log.getvalue())

    def test_poll_timeout_then_resume(self):
        self.conn.getresponse.side_effect = [job("queued"), job("completed"), reply(self.mp4)]
        with patch.object(muse.time, "monotonic", side_effect=[0, 601]):
            self.reject(*self.create, "--submit")
        self.assertIn("--resume video_123", self.log.getvalue())
        self.invoke("--resume", "video_123")
        self.assertEqual([call.args[0] for call in self.conn.request.call_args_list], ["POST", "GET", "GET"])
        self.assertEqual(self.out.read_bytes(), self.mp4)

    def test_failed_job_and_bad_content_leave_no_file(self):
        for responses in ([job("failed")], [job("completed"), reply(b"not an MP4")],
                          [job("completed"), reply(self.mp4, 206)], [job("in_progress"), TimeoutError()]):
            self.conn.getresponse.side_effect = responses
            self.reject("--resume", "video_123")
            self.assertFalse(self.out.exists())

    def test_existing_output_survives(self):
        self.out.write_bytes(b"previous take")
        self.reject(*self.create, "--submit")
        self.reject("--resume", "video_123")
        self.connect.assert_not_called()
        self.assertEqual(self.out.read_bytes(), b"previous take")


if __name__ == "__main__":
    unittest.main()
