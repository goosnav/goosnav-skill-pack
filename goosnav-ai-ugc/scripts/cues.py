"""Find short level peaks on the review clock. FFmpeg returns statistics only."""

import math
import re
from statistics import median


# Limit even an input with inaccurate duration metadata to ten minutes of levels.
MAX_WINDOWS = 10 * 60 * 100


def _candidates(windows):
    levels = [db for _, db in windows]
    hits = []
    for i, (time, db) in enumerate(windows):
        if time < 0 or db < -40:
            continue
        # A sudden rise and quick decay distinguish a hit from a sustained
        # change. At a clip boundary use the side that was recorded.
        before = levels[max(0, i - 8):i]
        after = levels[i + 1:i + 9]
        if not (before or after):
            continue
        if before and db < median(before) + 12:
            continue
        if after and db < median(after) + 6:
            continue
        # A click can straddle two windows or have several short reflections.
        millis = round(time * 1000)
        if hits and millis - hits[-1][0] < 80:
            if db > hits[-1][1]:
                hits[-1] = millis, db
        else:
            hits.append((millis, db))
    return [millis / 1000 for millis, _ in hits]


def audio_accents(clip, has_audio, run):
    """Use review.run's local-only input policy and FFmpeg's playback timestamps."""
    if not has_audio:
        return {"accent_status": "no_audio", "candidate_accents_s": []}

    # Keep the original time origin and measure across channels, so opposing
    # stereo samples can't cancel. Include a partial final 10 ms window.
    filters = (
        "aresample=48000,asetnsamples=n=480:p=0,"
        "astats=metadata=1:reset=1:measure_perchannel=none:measure_overall=Peak_level,"
        "ametadata=mode=print:key=lavfi.astats.Overall.Peak_level:file=-"
    )
    data, _ = run("ffmpeg", clip, "-v", "error", "-xerror", "-map", "0:a:0",
                  "-af", filters, "-frames:a", str(MAX_WINDOWS + 1), "-f", "null", "-")
    pattern = rb"pts_time:(\S+)\s+lavfi\.astats\.Overall\.Peak_level=(\S+)"
    windows = [(float(m[1]), float(m[2])) for m in re.finditer(pattern, data)]
    if len(windows) > MAX_WINDOWS:
        raise ValueError("--accents supports up to ten minutes of audio. Review a shorter excerpt.")
    if not windows or any(not math.isfinite(t) or math.isnan(db) or db == math.inf
                          for t, db in windows):
        raise ValueError("Could not measure audio accents")
    if all(db == -math.inf for _, db in windows):
        return {"accent_status": "silent", "candidate_accents_s": []}
    times = _candidates(windows)
    return {"accent_status": "candidates" if times else "no_accents", "candidate_accents_s": times}
