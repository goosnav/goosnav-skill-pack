"""Synthetic evaluation fixture: deliberately slow, deterministic usage report."""


def report(events, top=10):
    """Count events/bytes per user; rank by descending count then user name.

    Consume events once, validate every record even when top is zero, and leave
    input records untouched. Each record is a (string user, nonnegative int) pair.
    Retain Python's existing integer/bool acceptance and natural unpacking errors.
    """
    if top < 0:
        raise ValueError("top must be nonnegative")
    totals = []
    for user, size in events:
        if not isinstance(user, str) or not isinstance(size, int) or size < 0:
            raise ValueError("invalid event")
        for entry in totals:
            if entry["user"] == user:
                entry["events"] += 1
                entry["bytes"] += size
                break
        else:
            totals.append({"user": user, "events": 1, "bytes": size})
    return sorted(totals, key=lambda entry: (-entry["events"], entry["user"]))[:top]
