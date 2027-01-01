#!/usr/bin/env python3
"""Compile a timed performance, clean dialogue, captions and optional post copy offline."""

import argparse
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import re
import sys


def milliseconds(value, label):
    if isinstance(value, Decimal) and value.is_finite() and value > 0:
        if value == value.quantize(Decimal("0.001")):
            return int(value * 1000)
    raise ValueError(f"{label} must be positive seconds with millisecond precision")


def stamp(ms):
    minutes, rest = divmod(ms, 60_000)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{rest // 1000:02},{rest % 1000:03}"


def text(value, label, multiline=False):
    if not isinstance(value, str) or not value.strip() or "\x00" in value:
        raise ValueError(f"{label} needs nonblank text")
    if not multiline and len(value.splitlines()) != 1:
        raise ValueError(f"{label} must fit on one line")
    return value.strip()


def build(plan):
    required = {"duration", "ratio", "setup", "beats"}
    if not isinstance(plan, dict) or set(plan) - {"silent", "overlay"} != required:
        raise ValueError("Expected duration, ratio, setup and beats. Optional fields: silent, overlay")
    duration = milliseconds(plan["duration"], "duration")
    silent = plan.get("silent", False)
    if not isinstance(silent, bool):
        raise ValueError("silent must be true or false")
    ratio = text(plan["ratio"], "ratio")
    if not re.fullmatch(r"[1-9][0-9]*:[1-9][0-9]*", ratio):
        raise ValueError("Use positive whole numbers for ratio, such as 9:16")
    setup = text(plan["setup"], "setup", multiline=True)
    if not isinstance(plan["beats"], list) or not plan["beats"]:
        raise ValueError("beats must be a nonempty list")
    prompt, lines, subtitles, actions, warnings = [], [], [], [], []
    start = 0
    for i, beat in enumerate(plan["beats"], 1):
        if not isinstance(beat, dict) or set(beat) not in (
            {"end", "cue"}, {"end", "cue", "speaker", "line"}
        ):
            raise ValueError(f"Beat {i} needs end and cue. Include speaker and line together or omit both")
        end = milliseconds(beat["end"], f"Beat {i} end")
        if not start < end <= duration:
            raise ValueError(f"Beat {i} must advance time without exceeding duration")
        cue = text(beat["cue"], f"Beat {i} cue")
        action = f"{start / 1000:.3f}–{end / 1000:.3f} s. {cue}"
        actions.append(action)
        prompt.append("\n" + action)
        if "line" in beat:
            if silent:
                raise ValueError(f"Beat {i} has dialogue in a silent take")
            speaker = text(beat["speaker"], f"Beat {i} speaker")
            line = text(beat["line"], f"Beat {i} line")
            prompt.append(f"{speaker}: {json.dumps(line, ensure_ascii=False)}")
            lines.append(line + "\n")
            subtitles.append(f"{len(lines)}\n{stamp(start)} --> {stamp(end)}\n{line}\n\n")
            rate = len(line.split()) * 1000 / (end - start)
            if rate > 3.5:
                warnings.append(f"Beat {i} may be rushed ({rate:.2f} words/s, rough English estimate).")
        elif not silent:
            prompt.append("No speech.")
        start = end
    if start != duration:
        raise ValueError("The last beat must end at duration")
    voices = (
        "Keep each speaker's voice consistent. Speak only the dialogue after each speaker label, "
        "once and exactly as written. Never read timing, labels or directions aloud."
        if lines else "No dialogue or narration throughout."
    )
    seconds = f"{duration / 1000:.3f}".rstrip("0").rstrip(".")
    if silent:
        voices = "Completely silent. No dialogue, ambient sound, sound effects or music."
    if "overlay" in plan:
        voices += " Keep the picture free of added text and graphics."
    files = {
        "prompt.txt": "\n".join([f"{seconds} seconds, {ratio}.", setup, "", voices, *prompt]) + "\n",
        "script.txt": "".join(lines),
        "draft.srt": "".join(subtitles),
    }
    if not lines:
        files["actions.txt"] = "\n".join(actions) + "\n"
    if "overlay" in plan:
        # A single text cue for the editor, never part of the spoken or model inputs.
        copy = text(plan["overlay"], "overlay", multiline=True).splitlines()
        if any(not line.strip() or "-->" in line or re.search(r"[<>{}\\]", line) for line in copy):
            raise ValueError("Use plain overlay text without blank lines, timing or styling markup")
        files["overlay.srt"] = f"1\n{stamp(0)} --> {stamp(duration)}\n" + "\n".join(copy) + "\n\n"
    return files, warnings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path, help="UTF-8 JSON plan")
    parser.add_argument("--out", type=Path, required=True, help="new output directory")
    args = parser.parse_args(argv)
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8-sig"), parse_int=Decimal, parse_float=Decimal)
        files, warnings = build(plan)
        args.out.mkdir(parents=True)
        for name, content in files.items():
            with (args.out / name).open("x", encoding="utf-8", newline="\n") as output:
                output.write(content)
    except FileExistsError:
        parser.exit(1, "Choose a new output directory. Existing files are preserved.\n")
    except (InvalidOperation, OSError, ValueError) as exc:
        parser.exit(1, f"Error: {exc}\n")
    for warning in warnings:
        print(warning, file=sys.stderr)
    print(f"Wrote {', '.join(files)} in {args.out}. Check timing against the finished take.")


if __name__ == "__main__":
    main()
