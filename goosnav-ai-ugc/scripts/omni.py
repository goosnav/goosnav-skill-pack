#!/usr/bin/env python3
"""Preflight or submit one direct Gemini video. https://aistudio.google.com/docs/omni"""

import argparse
import base64
from decimal import Decimal, InvalidOperation
import http.client
import json
import os
from pathlib import Path
import re

from video_request import Error, check_cost, check_out, image_data, read_prompt


MODEL = "gemini-omni-1.2-flash"
TOKENS = {"360p": 1931, "720p": 5792, "1080p": 8688}


def prepare(args):
    if not 3 <= args.duration <= 15 or len(args.image) > 6:
        raise Error("Use 3–15 whole seconds and up to six images.")
    text = read_prompt(args.prompt, args.duration, args.ratio, args.image)
    parts = []
    for path in args.image:
        mime, data = image_data(path)
        parts.append({"type": "image", "mime_type": mime, "data": data})
    # Translate local attachment labels to plain descriptions in attachment order.
    if parts:
        text = re.sub(r"@Image(\d+)", r"reference image \1", text)
    parts.append({"type": "text", "text": text})
    return {
        "model": MODEL,
        "input": parts if args.image else text,
        "response_format": {
            "type": "video", "duration": f"{args.duration}s",
            "aspect_ratio": args.ratio, "resolution": args.resolution,
        },
    }


def estimate(args):
    cost = Decimal("0.000012") * TOKENS[args.resolution] * args.duration
    print(f"{MODEL} | {args.duration}s | {args.ratio} | {args.resolution} | {len(args.image)} images")
    print(f"Video output only USD {cost:.6f} at 2026-12-31 standard rates. Input and thinking cost extra.")
    if args.max_usd is None and args.extras_usd is None:
        return
    if args.extras_usd is None:
        raise Error("Include --extras-usd for input and thinking when using --max-usd.")
    try:
        extra = Decimal(args.extras_usd)
        if not extra.is_finite() or extra <= 0 or extra > 1000000:
            raise InvalidOperation
    except InvalidOperation:
        raise Error("Use a positive USD allowance for input and thinking.") from None
    print(f"Estimated with allowance USD {cost + extra:.6f}. This is a local check only.")
    check_cost(cost + extra, args.max_usd)


def submit(payload, key):
    connection = http.client.HTTPSConnection("generativelanguage.googleapis.com", timeout=600)
    try:
        connection.request("POST", "/v1beta/interactions", json.dumps(payload).encode(),
                           {"Content-Type": "application/json", "x-goog-api-key": key})
        response = connection.getresponse()
        if response.status != 200:
            raise Error(f"Google returned HTTP {response.status}.")
        job = json.load(response)
        if job.get("status") != "completed":
            raise Error("Google did not return a completed interaction.")
        for step in job["steps"]:
            if step.get("type") != "model_output":
                continue
            for part in step["content"]:
                if part.get("type") == "video" and part.get("mime_type") == "video/mp4":
                    clip = base64.b64decode(part["data"], validate=True)
                    if len(clip) >= 12 and clip[4:8] == b"ftyp":
                        return clip
        raise Error("No MP4 found in the model output.")
    except (http.client.HTTPException, OSError, ValueError, KeyError, TypeError, AttributeError):
        raise Error("Connection failed or Google returned an incomplete response.") from None
    finally:
        connection.close()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("prompt", type=Path)
    parser.add_argument("--duration", type=int, required=True)
    parser.add_argument("--ratio", choices=["9:16", "16:9"], default="9:16")
    parser.add_argument("--resolution", choices=TOKENS, default="720p")
    parser.add_argument("--image", type=Path, action="append", default=[], help="repeat in @ImageN order")
    parser.add_argument("--max-usd", help="block estimates above this USD amount")
    parser.add_argument("--extras-usd", help="planned allowance in USD for input and thinking")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--submit", action="store_true", help="send one paid job (default is offline)")
    args = parser.parse_args(argv)
    try:
        check_out(args.out)
        payload = prepare(args)
        estimate(args)
        if not args.submit:
            print("Offline preflight passed. Nothing sent or rendered.")
            return
        key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not key or not key.isascii() or not key.isprintable():
            raise Error("Configure GEMINI_API_KEY in the environment for live operations.")
        try:
            clip = submit(payload, key)
            with args.out.open("xb") as output:
                output.write(clip)
        except (OSError, Error, KeyboardInterrupt):
            print("Check the project for charges and results before another submission.")
            raise
        print(f"Downloaded {len(clip)} bytes. Review the picture and sound before use.")
    except Error as exc:
        parser.exit(1, f"Error: {exc}\n")
    except (OSError, UnicodeError):
        parser.exit(1, "Check file access, UTF-8 encoding and available storage.\n")
    except KeyboardInterrupt:
        parser.exit(130, "Stopped locally. A submitted job may still be running.\n")


if __name__ == "__main__":
    main()
