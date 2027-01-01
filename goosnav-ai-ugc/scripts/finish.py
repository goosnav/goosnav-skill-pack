#!/usr/bin/env python3
"""Finish a standard SDR MP4 with optional fine luma grain, reviewed captions and audio removal."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from review import run

# libass force_style uses SSA alignment codes for horizontally centered text.
ALIGNMENT = {"top": 6, "middle": 10, "bottom": 2}


def finish(source, out, grain, captions, *, mute=False, position=None):
    if position is not None and captions is None:
        raise ValueError("--position requires --captions.")
    if not source.is_file() or source.suffix.lower() != ".mp4":
        raise ValueError("Use a local SDR .mp4 master.")
    if out.suffix.lower() != ".mp4" or out.is_symlink() or out.exists() or not out.parent.is_dir():
        raise ValueError("Choose a new .mp4 in an existing folder.")
    raw, _ = run("ffprobe", source.resolve(), "-v", "error", "-of", "json", "-show_entries",
                 "stream=codec_type,pix_fmt,color_transfer,codec_name")
    streams = json.loads(raw)["streams"]
    videos = [s for s in streams if s["codec_type"] == "video"]
    audio = [s for s in streams if s["codec_type"] == "audio"]
    if len(videos) != 1 or len(audio) > 1 or len(streams) != 1 + len(audio):
        raise ValueError("Use a single video with at most one audio track. Handle other tracks in the editor.")
    if videos[0].get("pix_fmt") != "yuv420p" or videos[0].get("color_transfer") in ("smpte2084", "arib-std-b67"):
        raise ValueError("Use an 8-bit yuv420p SDR master. Grade HDR and other formats separately.")
    filters = [f"noise=c0s={grain}:c0f=t+u"] if grain else []
    # A constant, local filename keeps arbitrary paths out of the filter expression.
    with tempfile.TemporaryDirectory() as work:
        if captions:
            if not captions.is_file() or captions.suffix.lower() != ".srt" or not captions.stat().st_size:
                raise ValueError("Expected a nonempty, reviewed SRT file.")
            shutil.copyfile(captions, Path(work) / "words.srt")
            alignment = ALIGNMENT[position or "bottom"]
            style = f"Fontsize=14,Bold=1,Outline=1,Shadow=0,MarginV=60,Alignment={alignment}"
            filters.append(f"subtitles=words.srt:force_style='{style}'")
        if not filters and not mute:
            raise ValueError("Choose a grain strength, supply reviewed captions or use --mute.")
        command = [
            "ffmpeg", "-v", "error", "-nostdin", "-n", "-xerror", "-protocol_whitelist", "file",
            "-i", str(source.resolve()), "-map", "0:v:0", "-map_metadata", "0",
        ]
        command += ["-an"] if mute else ["-map", "0:a:0?", "-c:a", "copy"]
        if filters:
            command += [
                "-vf", ",".join(filters), "-fps_mode", "passthrough", "-c:v", "libx264",
                "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
            ]
        else:
            command += ["-c:v", "copy"]
        command += ["-movflags", "+faststart", str(out.absolute())]
        subprocess.run(command, cwd=work, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clip", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--grain", type=int, choices=(0, 2, 3, 4), default=3,
                        help="Fine temporal luma grain (default 3, 0 to disable)")
    parser.add_argument("--mute", action="store_true",
                        help="Remove audio. With --grain 0 and no captions, copy video unchanged.")
    parser.add_argument("--captions", type=Path, help="Burn a timed local .srt after the finish")
    parser.add_argument("--position", choices=ALIGNMENT,
                        help="Place centered captions at the top, middle or bottom (default bottom)")
    args = parser.parse_args()
    try:
        finish(args.clip, args.out, args.grain, args.captions, mute=args.mute, position=args.position)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Finish failed: {exc}")
    sound_check = "Confirm playback is silent." if args.mute else "Compare audio with the master."
    print(f"Wrote {args.out}. Check motion, fine detail and any captions. {sound_check}")


if __name__ == "__main__":
    main()
