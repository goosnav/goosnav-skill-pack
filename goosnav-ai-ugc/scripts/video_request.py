"""Shared offline checks for a single direct video request."""

import base64
from decimal import Decimal, InvalidOperation
import os
import re


class Error(Exception):
    """An error safe to show without leaking media, prompt or credentials."""


def check_out(out):
    if (out.suffix.lower() != ".mp4" or os.path.lexists(out)
            or not out.parent.is_dir() or not os.access(out.parent, os.W_OK)):
        raise Error("Choose a new .mp4 path in a writable directory.")


def check_cost(amount, ceiling):
    """Compare an estimate to the operator's allowance. No provider-side spending cap."""
    if ceiling is None:
        return
    try:
        limit = Decimal(ceiling)
    except InvalidOperation:
        raise Error("Use a dollar amount for --max-usd.") from None
    if not limit.is_finite() or limit < 0 or amount > limit:
        raise Error("Estimate exceeds --max-usd or the amount is invalid. Nothing submitted.")


def read_prompt(path, duration, ratio, images, videos=(), voices=()):
    if not path or not path.is_file():
        raise Error("Provide a UTF-8 prompt file.")
    prompt = path.read_text(encoding="utf-8-sig").strip()
    if not prompt or re.search(r"\{(?:script|image\d+)\}", prompt, re.I):
        raise Error("Supply a finished prompt with all placeholders filled in.")
    plan = re.fullmatch(r"(\d+(?:\.\d+)?) seconds, (\d+:\d+)\.", prompt.splitlines()[0])
    if plan and (plan[1] != str(duration) or plan[2] != ratio):
        raise Error("The prompt header and render settings disagree. Check --duration and --ratio.")
    tags = set(re.findall(r"@(?:Image|Audio|Video)(?:\d\w*|N\b|\b)", prompt, re.I))
    groups = {"Image": images, "Video": videos, "Audio": voices}
    if tags != {f"@{kind}{i + 1}" for kind, refs in groups.items() for i in range(len(refs))}:
        raise Error("Match each attachment to its numbered tag. Start each type at @Image1, @Video1 or @Audio1.")
    return prompt


def image_data(path):
    if not path.is_file():
        raise Error("Each --image must be a local file.")
    data = path.read_bytes()
    if data.startswith(b"\xff\xd8\xff"):
        kind = "jpeg"
    elif data.startswith(b"\x89PNG\r\n\x1a\n"):
        kind = "png"
    elif data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        kind = "webp"
    else:
        raise Error("Use a JPEG, PNG or WebP image.")
    return f"image/{kind}", base64.b64encode(data).decode("ascii")
