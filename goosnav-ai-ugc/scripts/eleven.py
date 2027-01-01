#!/usr/bin/env python3
"""Preflight or voice the spoken lines of a take.py plan with ElevenLabs."""

import argparse
from decimal import Decimal, InvalidOperation
import http.client
import json
import os
from pathlib import Path
import re

import take


MODEL = "eleven_v4"
USD_PER_THOUSAND = Decimal("0.08")


def prepare(plan, mappings):
    take.build(plan)
    voices = {}
    for mapping in mappings:
        speaker, _, voice = mapping.partition("=")
        speaker, voice = speaker.strip(), voice.strip()
        if not speaker or speaker in voices or not re.fullmatch(r"[A-Za-z0-9_-]+", voice):
            raise ValueError("Use one --voice 'Speaker=voiceID' per speaker.")
        voices[speaker] = voice
    lines = [beat for beat in plan["beats"] if "line" in beat]
    if not lines:
        raise ValueError("This plan has no speech.")
    if {beat["speaker"].strip() for beat in lines} != voices.keys():
        raise ValueError("Match --voice names exactly to the speakers in the plan.")
    if len(set(voices.values())) > 10:
        raise ValueError("Use at most 10 distinct voices.")
    inputs = [{"text": b["line"].strip(), "voice_id": voices[b["speaker"].strip()]} for b in lines]
    count = sum(len(item["text"]) for item in inputs)
    if count > 2000:
        raise ValueError("Limit dialogue to 2,000 characters per request.")
    return {"model_id": MODEL, "inputs": inputs}, count


def request(payload):
    key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not key or not key.isascii() or not key.isprintable():
        raise ValueError("Configure ELEVENLABS_API_KEY in the environment for live operations.")
    # One billable POST. Never retry or follow redirects.
    connection = http.client.HTTPSConnection("api.elevenlabs.io", timeout=120)
    try:
        connection.request("POST", "/v1/text-to-dialogue?output_format=mp3_44100_128",
                           json.dumps(payload).encode(), {"Content-Type": "application/json", "xi-api-key": key})
        response = connection.getresponse()
        if response.status != 200:
            raise ValueError(f"ElevenLabs returned HTTP {response.status}. Check usage before resubmitting.")
        audio = response.read()
        if len(audio) < 10 or not audio.startswith((b"ID3", b"\xff\xfb", b"\xff\xfa")):
            raise ValueError("Missing MP3 signature. Check ElevenLabs history before resubmitting.")
        return audio
    except (http.client.HTTPException, OSError):
        raise ValueError("Connection failed. Check ElevenLabs history before resubmitting.") from None
    finally:
        connection.close()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("plan", type=Path, help="UTF-8 JSON plan")
    parser.add_argument("--voice", action="append", default=[], metavar="SPEAKER=ID", help="repeat per speaker")
    parser.add_argument("--out", type=Path, required=True, help="new .mp3 in an existing folder")
    parser.add_argument("--max-usd", help="reject estimates above this amount, e.g. 0.02")
    parser.add_argument("--submit", action="store_true", help="send one paid request (default is offline)")
    args = parser.parse_args(argv)
    try:
        if (args.out.suffix.lower() != ".mp3" or os.path.lexists(args.out)
                or not args.out.parent.is_dir() or not os.access(args.out.parent, os.W_OK)):
            raise ValueError("Choose a new .mp3 path in a writable directory.")
        plan = json.loads(args.plan.read_text(encoding="utf-8-sig"), parse_int=Decimal, parse_float=Decimal)
        payload, count = prepare(plan, args.voice)
        estimate = count * USD_PER_THOUSAND / 1000
        print(f"{MODEL} | {len(payload['inputs'])} lines | {count} characters | estimated USD ${estimate:.5f}"
              f" at ${USD_PER_THOUSAND} per 1,000 characters", flush=True)
        if args.max_usd is not None:
            limit = Decimal(args.max_usd)
            if not limit.is_finite() or limit < 0:
                raise ValueError("Use a finite nonnegative amount for --max-usd.")
            if estimate > limit:
                raise ValueError("Estimated cost exceeds --max-usd.")
        if not args.submit:
            print("Offline preflight passed. Nothing sent or rendered.")
            return
        audio = request(payload)
        with args.out.open("xb") as file:
            file.write(audio)
        print(f"Downloaded {len(audio)} bytes. Check the words, voices and timing against the plan.")
    except InvalidOperation:
        parser.exit(1, "Error: Check decimal values in the plan and --max-usd.\n")
    except ValueError as exc:
        parser.exit(1, f"Error: {exc}\n")
    except OSError:
        parser.exit(1, "Error: Check local file access and storage. Check history before resubmitting.\n")
    except KeyboardInterrupt:
        parser.exit(130, "Stopped locally. Check ElevenLabs history before resubmitting.\n")


if __name__ == "__main__":
    main()
