#!/usr/bin/env python3
"""Preview a spoken MP4 with one quiet, authorized local bed. Requires ffmpeg and ffprobe."""

import argparse
import math
from pathlib import Path
import re
import sys

from review import probe, run


RATE = 48000


def measure(path, filters, label, samples):
    # Measure the same decoded samples, rate and channel layout used in the mix.
    meter = "astats=measure_perchannel=none:measure_overall=Peak_level+RMS_level+Number_of_samples"
    _, log = run("ffmpeg", path, "-nostats", "-xerror", "-map", "0:a:0",
                 "-af", f"{filters},{meter}", "-f", "null", "-")
    values = dict(re.findall(r"\] (Peak level dB|RMS level dB|Number of samples): (\S+)", log))
    if float(values.get("Number of samples", 0)) < samples:
        raise ValueError(f"{label} is too short. Supply audio covering the entire interval.")
    rms = float(values.get("RMS level dB", "nan"))
    peak = float(values.get("Peak level dB", "nan"))
    if not math.isfinite(rms) or not math.isfinite(peak):
        raise ValueError(f"{label} is silent or could not be measured.")
    return rms, peak


def mix(clip, bed, speech, below_db, out):
    if not clip.is_file() or clip.suffix.lower() != ".mp4" or not bed.is_file():
        raise ValueError("Supply an existing local spoken .mp4 and an existing local sound bed.")
    if out.suffix.lower() != ".mp4" or out.exists() or out.is_symlink():
        raise ValueError("Choose a new .mp4 output path.")
    if not math.isfinite(below_db) or below_db < 30:
        raise ValueError("Use --below-db 30 or a larger number for a quieter bed.")
    clip, bed = clip.resolve(), bed.resolve()
    info, video = probe(clip)
    layout = {1: "mono", 2: "stereo"}.get(info["audio_channels"])
    if not layout:
        raise ValueError("The clip needs a mono or stereo voice track.")
    if not 0 <= speech[0] < speech[1] <= info["duration_s"]:
        raise ValueError("Choose an active speech window within the clip, in seconds.")
    start, end = (round(t * RATE) for t in speech)
    length = round(info["duration_s"] * RATE)
    if end == start:
        raise ValueError("Select a longer speech window.")

    # Decoders can return a whole last AAC frame even when the track ends earlier.
    duration, _ = run("ffprobe", bed, "-v", "error", "-select_streams", "a:0",
                      "-show_entries", "stream=duration", "-of", "default=nw=1:nk=1")
    if not duration.strip():
        raise ValueError("The bed needs an audio track.")
    if duration.strip() != b"N/A" and round(float(duration) * RATE) < length:
        raise ValueError("Bed is too short. Supply audio covering the entire clip.")

    # Preserve initial voice delay and fill any remaining picture time with the bed.
    fmt = f"aformat=sample_fmts=fltp:channel_layouts={layout}"
    voice = f"aresample={RATE}:first_pts=0,{fmt}"
    room = f"aresample={RATE},{fmt},atrim=end_sample={length},asetpts=N/SR/TB"
    window = f"{voice},atrim=start_sample={start}:end_sample={end}"
    speech_rms, _ = measure(clip, window, "Speech window", end - start)
    bed_rms, bed_peak = measure(bed, room, "Bed", length)

    # A short loud accent can be much more conspicuous than the average suggests.
    peak_cap = min(-30, speech_rms - 15)
    gain = min(0, speech_rms - below_db - bed_rms, peak_cap - bed_peak)
    fade = min(round(0.08 * RATE), length // 2)
    graph = (
        f"[0:a:0]{voice},apad=whole_len={length},atrim=end_sample={length}[speech];"
        f"[1:a:0]{room},volume={gain:.6f}dB,afade=t=in:ns={fade},"
        f"afade=t=out:ss={length - fade}:ns={fade}[bed];"
        "[speech][bed]amix=inputs=2:normalize=0:duration=first[mix]"
    )
    run("ffmpeg", clip, "-protocol_whitelist", "file", "-i", str(bed),
        "-xerror", "-nostats", "-n", "-filter_complex", graph,
        "-map", video, "-map", "[mix]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart", str(out.absolute()))
    print(f"Speech {speech_rms:.1f} dBFS RMS. Bed {bed_rms:.1f} dBFS RMS, gain {gain:.1f} dB "
          f"({speech_rms - bed_rms - gain:.1f} dB below speech before fades).")
    print(f"Listen to {out} against the original. Check words, pauses and both ends.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clip", type=Path)
    parser.add_argument("bed", type=Path, help="Local audio covering the full clip. No looping.")
    parser.add_argument("--speech", type=float, nargs=2, required=True, metavar=("START", "END"),
                        help="Seconds of representative active speech on the playback clock.")
    parser.add_argument("--below-db", type=float, default=30,
                        help="Minimum RMS difference in dB. Default 30. Try 36 for less sound.")
    parser.add_argument("--out", type=Path, required=True, metavar="NEW.mp4")
    args = parser.parse_args()
    try:
        mix(args.clip, args.bed, args.speech, args.below_db, args.out)
    except (OSError, ValueError) as exc:
        sys.exit(f"Mix failed: {exc}")


if __name__ == "__main__":
    main()
