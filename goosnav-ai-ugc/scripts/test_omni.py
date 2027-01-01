"""Offline CLI and HTTP contract tests for omni.py."""

import base64
import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import omni


def reply(data, status=200):
    response = io.BytesIO(data if isinstance(data, bytes) else json.dumps(data).encode())
    response.status = status
    return response


def interaction(clip, status="completed", mime="video/mp4"):
    video = {"type": "video", "mime_type": mime, "data": base64.b64encode(clip).decode()}
    return reply({"status": status, "steps": [
        {"type": "user_input", "content": [{"type": "text", "text": "private prompt"}]},
        {"type": "model_output", "content": [{"type": "text", "text": "private reply"}, video]},
    ]})


class OmniTests(unittest.TestCase):
    def setUp(self):
        stack = contextlib.ExitStack()
        self.addCleanup(stack.close)
        folder = Path(stack.enter_context(tempfile.TemporaryDirectory()))
        self.prompt = folder / "prompt.txt"
        self.prompt.write_text("A fictional maker folds a paper crane.", encoding="utf-8")
        self.out = folder / "take.mp4"
        self.mp4 = b"\0\0\0\x14ftypisom" + bytes(8)
        self.log = io.StringIO()
        stack.enter_context(contextlib.redirect_stdout(self.log))
        stack.enter_context(contextlib.redirect_stderr(self.log))
        stack.enter_context(patch.dict(os.environ, {"GEMINI_API_KEY": "fake-test-key"}))
        self.connect = stack.enter_context(patch.object(omni.http.client, "HTTPSConnection"))
        self.conn = self.connect.return_value

    def invoke(self, *args):
        omni.main([str(self.prompt), "--duration", "12", "--out", str(self.out), *args])

    def reject(self, *args):
        with self.assertRaises(SystemExit) as exc:
            self.invoke(*args)
        self.assertNotEqual(exc.exception.code, 0)
        for secret in ("fake-test-key", "paper crane", "private"):
            self.assertNotIn(secret, self.log.getvalue())

    def test_offline_with_or_without_key(self):
        self.invoke()
        self.reject("--sub")
        del os.environ["GEMINI_API_KEY"]
        self.invoke("--duration", "3")
        self.assertIn("9:16", self.log.getvalue())
        self.assertIn("720p", self.log.getvalue())
        self.assertIn("Input and thinking cost extra", self.log.getvalue())
        self.reject("--submit")
        self.assertFalse(self.out.exists())
        self.connect.assert_not_called()

    def test_output_cost_and_allowance(self):
        for resolution, cost in (("360p", "0.278064"), ("720p", "0.834048"), ("1080p", "1.251072")):
            self.invoke("--resolution", resolution)
            self.assertIn(f"USD {cost}", self.log.getvalue())
        self.invoke("--extras-usd", "0.01", "--max-usd", "0.844048")
        self.assertIn("USD 0.844048", self.log.getvalue())
        self.reject("--max-usd", "10", "--submit")
        for amount in ("NaN", "Infinity", "bad", "-1", "0"):
            self.reject("--extras-usd", amount, "--max-usd", "10", "--submit")
            self.reject("--extras-usd", "0.01", "--max-usd", amount, "--submit")
        self.reject("--extras-usd", "0.01", "--max-usd", "0.844047", "--submit")
        self.connect.assert_not_called()

    def test_text_only_interaction(self):
        self.conn.getresponse.return_value = interaction(self.mp4)
        self.invoke("--extras-usd", "0.01", "--max-usd", "0.844048", "--submit")
        self.assertEqual(json.loads(self.conn.request.call_args.args[2]), {
            "model": "gemini-omni-1.2-flash", "input": self.prompt.read_text(encoding="utf-8"),
            "response_format": {
                "type": "video", "duration": "12s", "aspect_ratio": "9:16", "resolution": "720p",
            },
        })
        self.assertEqual(self.out.read_bytes(), self.mp4)
        self.assertNotIn("paper crane", self.log.getvalue())

    def test_image_order_and_model_output(self):
        self.prompt.write_text("@Image2 holds @Image1.", encoding="utf-8")
        one, two = self.out.with_suffix(".png"), self.out.with_suffix(".jpg")
        one.write_bytes(b"\x89PNG\r\n\x1a\n" + bytes(8))
        two.write_bytes(b"\xff\xd8\xff" + bytes(15))
        self.conn.getresponse.return_value = interaction(self.mp4)
        self.invoke("--image", str(one), "--image", str(two), "--duration", "15",
                    "--resolution", "1080p", "--ratio", "16:9", "--submit")
        self.connect.assert_called_once_with("generativelanguage.googleapis.com", timeout=600)
        self.conn.request.assert_called_once()
        method, path, body, headers = self.conn.request.call_args.args
        self.assertEqual((method, path), ("POST", "/v1beta/interactions"))
        self.assertEqual(headers, {"Content-Type": "application/json", "x-goog-api-key": "fake-test-key"})
        self.assertEqual(json.loads(body), {
            "model": "gemini-omni-1.2-flash",
            "input": [
                {"type": "image", "mime_type": "image/png", "data": base64.b64encode(one.read_bytes()).decode()},
                {"type": "image", "mime_type": "image/jpeg", "data": base64.b64encode(two.read_bytes()).decode()},
                {"type": "text", "text": "reference image 2 holds reference image 1."},
            ],
            "response_format": {
                "type": "video", "duration": "15s", "aspect_ratio": "16:9", "resolution": "1080p",
            },
        })
        self.assertEqual(self.out.read_bytes(), self.mp4)
        self.conn.close.assert_called_once()
        for secret in ("fake-test-key", "private", "holds"):
            self.assertNotIn(secret, self.log.getvalue())

    def test_bad_settings_or_references_stop_locally(self):
        for option, value in (("--duration", "2"), ("--duration", "16"), ("--duration", "3.5"),
                              ("--ratio", "4:3"), ("--resolution", "4k")):
            self.reject(option, value, "--submit")
        for text in ("", "{script}", "@Video1", "@Audio1", "@Image1"):
            self.prompt.write_text(text, encoding="utf-8")
            self.reject("--submit")
        self.reject("--image", str(self.prompt), "--submit")
        image = self.out.with_suffix(".png")
        image.write_bytes(b"\x89PNG\r\n\x1a\n" + bytes(8))
        self.prompt.write_text(" ".join(f"@Image{i}" for i in range(1, 7)), encoding="utf-8")
        self.invoke(*(["--image", str(image)] * 6))
        self.prompt.write_text(" ".join(f"@Image{i}" for i in range(1, 8)), encoding="utf-8")
        self.reject(*(["--image", str(image)] * 7), "--submit")
        self.connect.assert_not_called()

    def test_timed_plan_matches_the_billable_job(self):
        self.prompt.write_text("12 seconds, 16:9.\nA paper crane.", encoding="utf-8")
        self.reject("--submit")
        self.reject("--duration", "15", "--ratio", "16:9", "--submit")
        self.invoke("--ratio", "16:9")
        self.connect.assert_not_called()

    def test_no_repost_redirect_or_bad_content(self):
        partial = interaction(self.mp4)
        partial.status = 206
        for response in (TimeoutError("fake-test-key"), reply(b"private", 302), reply(b"private", 429), partial,
                         reply(b"private"), reply({"status": "completed"}), interaction(self.mp4, "in_progress"),
                         interaction(self.mp4, mime="video/webm"), interaction(b"not a video")):
            self.conn.reset_mock()
            self.conn.getresponse.side_effect = [response]
            self.reject("--submit")
            self.conn.request.assert_called_once()
            self.conn.close.assert_called_once()
            self.assertFalse(self.out.exists())
        self.assertIn("charges", self.log.getvalue())

    def test_existing_output_survives(self):
        self.out.write_bytes(b"previous take")
        self.reject("--submit")
        self.assertEqual(self.out.read_bytes(), b"previous take")
        self.out = self.out.with_suffix(".mov")
        self.reject("--submit")
        self.out = self.out.parent / "missing" / "take.mp4"
        self.reject("--submit")
        self.connect.assert_not_called()

    def test_file_appearing_during_submission_survives(self):
        def respond():
            self.out.write_bytes(b"another take")
            return interaction(self.mp4)

        self.conn.getresponse.side_effect = respond
        self.reject("--submit")
        self.conn.request.assert_called_once()
        self.assertEqual(self.out.read_bytes(), b"another take")


if __name__ == "__main__":
    unittest.main()
