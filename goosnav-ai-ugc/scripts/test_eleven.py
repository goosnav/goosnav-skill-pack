"""Offline CLI and HTTP contract tests for eleven.py."""

import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import eleven


def reply(data, status=200):
    response = io.BytesIO(data)
    response.status = status
    return response


class ElevenTests(unittest.TestCase):
    def setUp(self):
        stack = contextlib.ExitStack()
        self.addCleanup(stack.close)
        folder = Path(stack.enter_context(tempfile.TemporaryDirectory()))
        self.plan = folder / "plan.json"
        self.out = folder / "voice.mp3"
        self.log = io.StringIO()
        stack.enter_context(contextlib.redirect_stdout(self.log))
        stack.enter_context(contextlib.redirect_stderr(self.log))
        stack.enter_context(patch.dict(os.environ, {"ELEVENLABS_API_KEY": "fake-key"}))
        self.connect = stack.enter_context(patch.object(eleven.http.client, "HTTPSConnection"))
        self.conn = self.connect.return_value
        self.write_plan(("Sam", "Café?"), None, ("Mei", "好"), ("Sam", "OK"))
        self.voices = ["--voice", "Mei=second", "--voice", "Sam=first"]

    def write_plan(self, *lines):
        beats = []
        for i, line in enumerate(lines, 1):
            beat = {"end": i, "cue": "private direction"}
            if line:
                beat.update(speaker=line[0], line=line[1])
            beats.append(beat)
        plan = {"duration": len(beats), "ratio": "9:16", "setup": "private setup", "beats": beats}
        self.plan.write_text(json.dumps(plan), encoding="utf-8")

    def invoke(self, *args):
        eleven.main([str(self.plan), "--out", str(self.out), *args])

    def reject(self, *args):
        with self.assertRaises(SystemExit) as exc:
            self.invoke(*args)
        self.assertNotEqual(exc.exception.code, 0)
        for secret in ("fake-key", "Café", "private"):
            self.assertNotIn(secret, self.log.getvalue())

    def test_example_offline_with_or_without_key(self):
        self.plan = Path(__file__).resolve().parents[1] / "assets" / "over.json"
        self.invoke("--voice", "Sam=voiceID")
        del os.environ["ELEVENLABS_API_KEY"]
        self.invoke("--voice", "Sam=voiceID", "--max-usd", "0.01024")
        self.assertIn("128 characters", self.log.getvalue())
        self.assertIn("$0.01024", self.log.getvalue())
        self.reject("--voice", "Sam=voiceID", "--submit")
        self.reject("--voice", "Sam=voiceID", "--sub")
        self.assertFalse(self.out.exists())
        self.connect.assert_not_called()

    def test_send_only_lines_in_order_and_save(self):
        mp3 = b"\xff\xfb\x90\x00" + bytes(413)
        self.conn.getresponse.return_value = reply(mp3)
        self.invoke(*self.voices, "--max-usd", "0.00064", "--submit")
        self.connect.assert_called_once_with("api.elevenlabs.io", timeout=120)
        self.conn.request.assert_called_once()
        method, path, body, headers = self.conn.request.call_args.args
        self.assertEqual((method, path), ("POST", "/v1/text-to-dialogue?output_format=mp3_44100_128"))
        self.assertEqual(headers, {"Content-Type": "application/json", "xi-api-key": "fake-key"})
        self.assertEqual(json.loads(body), {"model_id": "eleven_v4", "inputs": [
            {"text": "Café?", "voice_id": "first"}, {"text": "好", "voice_id": "second"},
            {"text": "OK", "voice_id": "first"},
        ]})
        self.assertEqual(self.out.read_bytes(), mp3)
        self.assertNotIn("fake-key", self.log.getvalue())
        self.assertNotIn("Café", self.log.getvalue())

    def test_bad_plan_mapping_and_budget_stop_before_billing(self):
        for amount in ("NaN", "Infinity", "bad", "-1", "0", "0.000639"):
            self.reject(*self.voices, "--max-usd", amount, "--submit")
        for value in ("Sam", "Sam=", "Sam=a=b", "Sam=a b", "Other=first"):
            self.reject("--voice", "Mei=second", "--voice", value, "--submit")
        self.reject("--voice", "Sam=first", "--submit")
        self.reject(*self.voices, "--voice", "Sam=third", "--submit")
        self.reject(*self.voices, "--voice", "Extra=third", "--submit")
        self.write_plan(None)
        self.reject("--submit")
        self.write_plan(("Sam", "Hello"))
        plan = json.loads(self.plan.read_text())
        plan["duration"] = 2
        self.plan.write_text(json.dumps(plan))
        self.reject("--voice", "Sam=first", "--submit")
        self.connect.assert_not_called()

    def test_character_and_voice_boundaries(self):
        lines = [(str(i), "好" * 200) for i in range(10)]
        voices = [arg for name, _ in lines for arg in ("--voice", f"{name}=v{name}")]
        self.write_plan(*lines)
        self.invoke(*voices, "--max-usd", "0.16")
        self.write_plan(*lines, ("0", "a"))
        self.reject(*voices, "--submit")
        self.write_plan(*[(str(i), "a") for i in range(11)])
        self.reject(*voices, "--voice", "10=v10", "--submit")
        self.connect.assert_not_called()

    def test_no_repost_redirect_or_invalid_audio(self):
        for result in (TimeoutError("fake-key"), reply(b"private", 302), reply(b"private", 429),
                       reply(b"ID3" + bytes(100), 206), reply(b"private message"), reply(b"")):
            self.conn.reset_mock()
            self.conn.getresponse.side_effect = [result]
            self.reject(*self.voices, "--submit")
            self.conn.request.assert_called_once()
            self.conn.close.assert_called_once()
            self.assertFalse(self.out.exists())

    def test_protect_output(self):
        self.out.write_bytes(b"existing take")
        self.reject(*self.voices, "--submit")
        self.assertEqual(self.out.read_bytes(), b"existing take")
        self.out = self.out.with_suffix(".wav")
        self.reject(*self.voices, "--submit")
        self.connect.assert_not_called()


if __name__ == "__main__":
    unittest.main()
