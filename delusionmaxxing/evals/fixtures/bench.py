"""Tiny stdlib benchmark fixture; no network, writes, or timing threshold."""
import json
import platform
import statistics
import time

from report import report


def main():
    events = [(f"user-{index % 2000:04d}", index % 7) for index in range(12000)]
    expected = [
        {"user": user, "events": 6, "bytes": sum(size for owner, size in events if owner == user)}
        for user in (f"user-{index:04d}" for index in range(10))
    ]
    assert report(events) == expected
    durations = []
    for _ in range(5):
        started = time.perf_counter()
        result = report(events)
        durations.append(time.perf_counter() - started)
        assert result == expected
    print(json.dumps({
        "python": platform.python_version(), "platform": platform.platform(),
        "events": len(events), "users": 2000, "warmups": 1,
        "timing_scope": "complete report call; input construction excluded for both versions",
        "seconds": durations, "median_seconds": statistics.median(durations),
    }, indent=2))


if __name__ == "__main__":
    main()
