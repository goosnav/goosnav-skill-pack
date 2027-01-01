#!/usr/bin/env python3
"""Measure a local clip for human review. Requires ffprobe and ffmpeg on PATH."""

import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import re
import subprocess
import sys


def run(tool, clip, *args):
    # Restrict input protocols even when the local file contains a playlist.
    command = [tool, "-hide_banner", "-protocol_whitelist", "file", "-i", str(clip), *args]
    try:
        result = subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True)
    except FileNotFoundError:
        raise ValueError(f"{tool} is missing. Review requires ffmpeg and ffprobe on PATH.") from None
    log = result.stderr.decode("utf-8", errors="replace")
    if result.returncode:
        raise ValueError(f"{tool} failed: {log.strip()[-500:]}")
    return result.stdout, log


def probe(clip):
    data, _ = run(
        "ffprobe", clip, "-v", "error", "-of", "json", "-show_entries",
        "format=duration:stream=codec_type,index,width,height,avg_frame_rate,duration,channels:"
        "stream_disposition=attached_pic:stream_side_data=rotation",
    )
    info = json.loads(data)
    streams = info.get("streams", [])
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    video = next((s for s in streams if s.get("codec_type") == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    if not video:
        raise ValueError("Expected a clip with a video track")
    duration = float(info.get("format", {}).get("duration") or video.get("duration") or 0)
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("Could not determine clip duration")
    width, height = video["width"], video["height"]
    if any(side.get("rotation", 0) % 180 == 90 for side in video.get("side_data_list", [])):
        width, height = height, width
    rate = video.get("avg_frame_rate", "0/0")
    return {
        "duration_s": duration,
        "width": width,
        "height": height,
        "fps": round(float(Fraction(rate)), 3) if rate != "0/0" else None,
        "has_audio": audio is not None,
        "audio_channels": audio.get("channels", 0) if audio else 0,
    }, f"0:{video['index']}"


def frame_times(log):
    times = re.findall(r"^\[Parsed_showinfo_.*?\] n:.*?pts_time:\s*(\S+)", log, re.M)
    return [round(float(t), 3) for t in times]


def level(log, key):
    values = re.findall(rf'^\s*"{key}"\s*:\s*"([^"]+)"', log, re.M)
    value = float(values[-1]) if values else None
    return value if value is not None and math.isfinite(value) else None


def sheet_filters(duration, detail_from, at, grid):
    # Use the first frame crossing each requested time on the playback clock.
    # A variable-rate clip and a fixed-rate take can have different timestamps.
    count = 12
    if at is not None:
        count = len(at)
        crossings = (f"gte(t,{t})*(isnan(prev_pts)+lt(prev_pts*TB,{t}))" for t in at)
        sample = "select='" + "+".join(crossings) + "'"
    elif detail_from is not None:
        sample = f"select='gte(t,{detail_from:.9f})'"
    else:
        sample = f"select='gte(pts,round(selected_n*{duration}/12/TB))'"
    size = "240:270" if detail_from is None else "360:480"
    if grid or at is not None:
        size = "640:640"
    filters = [sample, f"trim=end_frame={count}",
               f"scale={size}:force_original_aspect_ratio=decrease", "showinfo"]
    if grid:
        # Draw over the displayed image only. Put the clock outside it so the
        # first/last tenth is still available to judge headroom and footroom.
        # Position each rule independently. Repeating a rounded cell width
        # accumulates visible error at the far edge of a non-divisible image.
        filters.append("format=yuv444p")
        for n in range(1, 10):
            color = "yellow@0.8" if n == 5 else "white@0.48"
            filters.extend([
                # A shadow keeps the marks legible over white paper or walls.
                f"drawbox=x=iw*{n}/10+1:y=0:w=1:h=ih:t=fill:c=black@0.35",
                f"drawbox=x=0:y=ih*{n}/10+1:w=iw:h=1:t=fill:c=black@0.35",
                f"drawbox=x=iw*{n}/10:y=0:w=1:h=ih:t=fill:c={color}",
                f"drawbox=x=0:y=ih*{n}/10:w=iw:h=1:t=fill:c={color}",
            ])
        filters.extend([
            "pad=iw:ih+28:0:0:color=black",
            r"drawtext=text='%{pts\:hms}':fontsize=17:fontcolor=white:x=(w-tw)/2:y=h-23",
        ])
    cols = min(4, count)
    filters.append(f"tile={cols}x{math.ceil(count / cols)}:padding=4:margin=4:color=gray")
    return ",".join(filters)


def review(clip, sheet, detail_from=None, *, at=None, grid=False, accents=False):
    if not clip.is_file():
        raise ValueError("Expected an existing local video file")
    if sheet and (sheet.suffix.lower() not in {".jpg", ".jpeg"} or sheet.exists() or sheet.is_symlink()):
        raise ValueError("Choose a new .jpg file for the contact sheet")
    clip = clip.resolve()
    report, video = probe(clip)
    duration = report["duration_s"]
    if (grid or at is not None) and not sheet:
        raise ValueError("--grid or --at requires --sheet")
    if at is not None:
        if not 1 <= len(at) <= 12 or not all(0 <= t < duration for t in at):
            raise ValueError("Choose 1 to 12 times within the clip.")
        if any(a >= b for a, b in zip(at, at[1:])):
            raise ValueError("Use distinct, increasing times for --at.")
    if detail_from is not None:
        if not sheet:
            raise ValueError("--detail-from requires --sheet")
        if not 0 <= detail_from < duration:
            raise ValueError("Start the detail sheet within the clip.")
    # Preserve the common playback clock, including offsets between tracks.
    options = ["-nostats", "-xerror", "-map", video, "-vf"]
    audio = []
    if report["has_audio"]:
        audio = ["-map", "0:a:0", "-af", "silencedetect=n=-35dB:d=0.25,loudnorm=print_format=json"]
    _, log = run("ffmpeg", clip, *options, "select='gt(scene,0.30)',showinfo", *audio, "-f", "null", "-")
    cuts = frame_times(log)
    starts = re.findall(r"\] silence_start: (\S+)", log)
    ends = re.findall(r"\] silence_end: (\S+)", log)
    report.update(
        candidate_cuts_s=cuts,
        candidate_cuts_per_10s=round(10 * len(cuts) / duration, 2),
        integrated_lufs=level(log, "input_i"),
        true_peak_dbtp=level(log, "input_tp"),
        low_audio_s=[
            [round(max(0, float(a)), 3), round(min(duration, float(b)), 3)]
            for a, b in zip(starts, ends) if float(a) < duration
        ],
    )
    if accents:
        from cues import audio_accents
        report.update(audio_accents(clip, report["has_audio"], run))
    if sheet:
        filters = sheet_filters(duration, detail_from, at, grid)
        image, log = run("ffmpeg", clip, *options, filters, "-frames:v", "1",
                         "-c:v", "mjpeg", "-q:v", "2", "-f", "image2pipe", "-")
        report["sheet_times_s"] = frame_times(log)
        if at is not None:
            if len(report["sheet_times_s"]) != len(at):
                raise ValueError("Two requests hit the same frame or no frame followed a time. "
                                 "Space times farther apart or use --detail-from.")
            report["sheet_targets_s"] = at
        if not image or not report["sheet_times_s"]:
            raise ValueError("Could not sample frames for the contact sheet")
        with sheet.open("xb") as out:
            out.write(image)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clip", type=Path)
    parser.add_argument("--sheet", type=Path, metavar="NEW.jpg",
                        help="Save up to 12 frames in reading order. JSON lists their times in seconds.")
    samples = parser.add_mutually_exclusive_group()
    samples.add_argument("--detail-from", type=float, metavar="SECONDS",
                         help="Use consecutive frames starting at or after this time for the sheet.")
    samples.add_argument("--at", type=float, nargs="+", metavar="SECONDS",
                         help="Inspect 1 to 12 increasing times. Sample the first frame at or after each.")
    parser.add_argument("--grid", action="store_true",
                        help="Add a 10 percent grid and time labels to a review sheet.")
    parser.add_argument("--accents", action="store_true",
                        help="Locate possible audio accents for comparison with motion or cuts.")
    args = parser.parse_args()
    try:
        report = review(args.clip, args.sheet, args.detail_from, at=args.at,
                        grid=args.grid, accents=args.accents)
        print(json.dumps(report, indent=2, allow_nan=False))
    except (OSError, ValueError) as exc:
        sys.exit(f"Review failed: {exc}")


if __name__ == "__main__":
    main()
