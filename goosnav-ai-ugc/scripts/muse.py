#!/usr/bin/env python3
"""Preflight or render a single clip. See https://dev.meta.ai/docs/muse-video."""

import argparse
from decimal import Decimal
import http.client
import json
import os
from pathlib import Path
import re
import time

from video_request import Error, check_cost, check_out, image_data, read_prompt


RATIOS = ("9:16", "16:9", "4:3", "3:4", "1:1", "21:9")
MODEL = "muse-video-2.0"


def video_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"video_[A-Za-z0-9_-]+", value):
        raise Error("Expected a valid video_… job ID.")
    return value


def project_ref(value, video=False):
    if video and value.startswith("video_"):
        return {"video_id": video_id(value)}
    if not re.fullmatch(r"file[-_][A-Za-z0-9_-]+", value):
        raise Error("Provide a project file ID or, for a video, a completed video ID.")
    return {"file_id": value}


def image_ref(path):
    mime, data = image_data(path)
    return {"image_url": f"data:{mime};base64,{data}"}


def estimate(args):
    count = len(args.video) + int(args.previous is not None)
    seconds = args.input_seconds
    if seconds is not None and (not count or not 4 * count <= seconds <= 30):
        raise Error("Supply the total input video seconds, 4s minimum each and 30s maximum combined.")
    # Without durations for project IDs, reserve the full allowed input for one job.
    if count and seconds is None:
        print("Unknown input length. Reserving 30s. Set --input-seconds for a tighter estimate.")
        seconds = 30
    cost = Decimal("0.08") * (args.duration + (seconds or 0))
    print(f"Estimated video USD {cost:.2f} at 2026-12-31 rates. Verify rates before submitting.")
    check_cost(cost, args.max_usd)


def prepare(args):
    if args.duration is None or not 4 <= args.duration <= 30:
        raise Error("Set --duration to 4–30 whole seconds.")
    ratio = args.ratio or "9:16"
    if len(args.image) > 20 or len(args.video) > 5 or len(args.voice) > 5:
        raise Error("Use at most 20 images, 5 reference videos and 5 voice samples.")
    prompt = read_prompt(args.prompt, args.duration, ratio, args.image, args.video, args.voice)
    payload = {"model": MODEL, "prompt": prompt, "duration": args.duration, "ratio": ratio}
    if args.previous is not None:
        payload["previous_video"] = {"video_id": video_id(args.previous)}
    if args.image:
        payload["reference_images"] = [image_ref(path) for path in args.image]
    if args.video:
        payload["reference_videos"] = [project_ref(ref, video=True) for ref in args.video]
    if args.voice:
        payload["reference_audios"] = [project_ref(ref) for ref in args.voice]
    return payload


def request(key, suffix="", payload=None):
    # A direct HTTPS request never follows redirects or retries a billable POST.
    connection = http.client.HTTPSConnection("api.meta.ai", timeout=60)
    headers = {"Authorization": f"Bearer {key}"}
    body = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(payload).encode()
    try:
        connection.request("POST" if body else "GET", "/v1/videos" + suffix, body, headers)
        response = connection.getresponse()
        if not 200 <= response.status < 300:
            raise Error(f"Muse returned HTTP {response.status}. Check the project and request.")
        if suffix.endswith("/content"):
            if response.status != 200:
                raise Error("Expected a full MP4 response.")
            clip = response.read()
            if len(clip) < 12 or clip[4:8] != b"ftyp":
                raise Error("The downloaded content lacks an MP4 signature.")
            return clip
        job = json.load(response)
        if not isinstance(job, dict):
            raise Error("Unexpected job response.")
        return job
    except (http.client.HTTPException, OSError, ValueError):
        raise Error("Muse connection failed or the response was incomplete.") from None
    finally:
        connection.close()


def render(out, payload, resume):
    key = os.environ.get("MODEL_API_KEY", "").strip()
    if not key or not key.isascii() or not key.isprintable():
        raise Error("Configure MODEL_API_KEY in the environment for live operations.")
    if resume is not None:
        identifier = video_id(resume)
        job = request(key, "/" + identifier)
    else:
        try:
            job = request(key, payload=payload)
            identifier = video_id(job.get("id"))
        except (Error, KeyboardInterrupt) as exc:
            raise Error(f"{exc} Check the project's job list before any further submission.") from None
    print(f"Job {identifier}. To recover, use --resume {identifier} --out NEW.mp4", flush=True)
    deadline = time.monotonic() + 600
    while True:
        if job.get("id") != identifier:
            raise Error("The returned job ID changed.")
        status = job.get("status")
        if status == "completed":
            break
        if status == "failed":
            raise Error("Render failed. Review the job in Meta before changing the request.")
        if status not in ("queued", "in_progress"):
            raise Error("Unrecognized job status. Inspect the job in Meta.")
        if time.monotonic() >= deadline:
            raise Error("Stopped polling after ten minutes. The render may still be running.")
        time.sleep(15)
        job = request(key, "/" + identifier)
    clip = request(key, f"/{identifier}/content")
    # Check again, exclusively, in case a file appeared while polling.
    with out.open("xb") as file:
        file.write(clip)
    print(f"Downloaded {len(clip)} bytes. Review the picture and sound before use.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("prompt", nargs="?", type=Path, help="UTF-8 prompt file")
    parser.add_argument("--duration", type=int, help="4–30 whole seconds, required for new clips")
    parser.add_argument("--ratio", choices=RATIOS, help="default 9:16")
    parser.add_argument("--image", type=Path, action="append", default=[], help="repeat in @ImageN order")
    parser.add_argument("--video", action="append", default=[], help="reference video or file ID, @VideoN order")
    parser.add_argument("--voice", action="append", default=[], help="voice file ID, @AudioN order")
    parser.add_argument("--max-usd", help="block a job above this estimated USD amount")
    parser.add_argument("--input-seconds", type=int, help="total video input incl. continuation, round up")
    parser.add_argument("--previous", help="continue a completed Muse video ID")
    parser.add_argument("--out", type=Path, required=True, help="new .mp4 in an existing folder")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--submit", action="store_true", help="send one paid job (default is offline)")
    mode.add_argument("--resume", metavar="ID", help="poll and download an existing job, GET only")
    args = parser.parse_args(argv)
    try:
        check_out(args.out)
        if args.resume is not None:
            if args.image or args.voice or args.video or any(
                x is not None for x in (args.prompt, args.duration, args.ratio, args.previous, args.input_seconds, args.max_usd)
            ):
                raise Error("Use only --resume ID --out NEW.mp4 for an existing job.")
            render(args.out, None, args.resume)
        else:
            payload = prepare(args)
            print(f"{MODEL} | {args.duration}s | {payload['ratio']} | 720p | {len(args.image)} images"
                  f" | {len(args.video)} reference videos | {len(args.voice)} voices"
                  f" | {'continuation' if args.previous else 'new clip'}")
            estimate(args)
            if args.submit:
                render(args.out, payload, None)
            else:
                print("Offline preflight passed. Nothing sent or rendered.")
    except Error as exc:
        parser.exit(1, f"Error: {exc}\n")
    except (OSError, UnicodeError):
        parser.exit(1, "Error: Check local file access, UTF-8 encoding and available storage.\n")
    except KeyboardInterrupt:
        parser.exit(130, "Stopped locally. A submitted job may still be running.\n")


if __name__ == "__main__":
    main()
