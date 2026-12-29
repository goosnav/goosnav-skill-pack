"""Private, append-only CSV snapshots. Python 3.10+, standard library only."""
import argparse
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sqlite3
from contextlib import closing
from datetime import datetime, timezone

SCHEMA = """
CREATE TABLE snapshots (
    id INTEGER PRIMARY KEY,
    feed TEXT NOT NULL,
    source TEXT NOT NULL,
    imported_utc TEXT NOT NULL,
    digest TEXT NOT NULL,
    row_count INTEGER NOT NULL,
    payload BLOB NOT NULL,
    UNIQUE(feed, digest)
);
PRAGMA user_version=1;
"""


def inspect_csv(data):
    table = csv.reader(io.StringIO(data.decode("utf-8-sig"), newline=""), strict=True)
    header = next(table, [])
    if not header or any(not x.strip() for x in header) or len(set(
            x.strip().casefold() for x in header)) != len(header) or b"\0" in data:
        raise ValueError("Require a unique, nonempty UTF-8 CSV header and no NUL bytes")
    count = 0
    for row in table:
        if not row:
            continue
        if len(row) != len(header):
            raise ValueError(f"Inconsistent field count at line {table.line_num}")
        count += 1
    if not count:
        raise ValueError("Empty snapshot, inspect the upstream export")
    return header, count


def verify(data, digest, count):
    if hashlib.sha256(data).hexdigest() != digest or inspect_csv(data)[1] != count:
        raise ValueError("Snapshot verification failed")


def ingest(db, args):
    if not all(re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,63}", v)
               for v in (args.feed, args.source)):
        raise ValueError("Feed and source must be slugs, never credentials or URLs")
    if not args.file.is_file() or args.file.is_symlink() or args.file.stat().st_size > 25_000_000:
        raise ValueError("Use a regular local CSV up to 25 MB")
    data = args.file.read_bytes()
    header, count = inspect_csv(data)
    digest = hashlib.sha256(data).hexdigest()
    db.execute("BEGIN IMMEDIATE")
    old = db.execute("SELECT id FROM snapshots WHERE feed=? AND digest=?",
                     (args.feed, digest)).fetchone()
    if old:
        return {"snapshot": old[0], "rows": count, "replayed": True}
    first = db.execute("SELECT payload FROM snapshots WHERE feed=? LIMIT 1",
                       (args.feed,)).fetchone()
    if first and inspect_csv(first[0])[0] != header:
        raise ValueError("Schema changed. Map the source fields or use a versioned feed")
    result = db.execute(
        "INSERT INTO snapshots(feed,source,imported_utc,digest,row_count,payload) "
        "VALUES (?,?,?,?,?,?)",
        (args.feed, args.source, datetime.now(timezone.utc).isoformat(), digest, count, data))
    return {"snapshot": result.lastrowid, "rows": count, "replayed": False}


def run(args):
    root = args.root.resolve()
    if args.root.is_symlink() or any((p / ".git").exists() for p in [root, *root.parents]):
        raise ValueError("Choose a private directory outside any Git tree")
    path = root / "marketing.sqlite3"
    if args.action == "init":
        root.mkdir(mode=0o700, parents=True, exist_ok=False)
        with closing(sqlite3.connect(path)) as db:
            db.executescript(SCHEMA)
        return {"initialized": True, "version": 1}
    if path.is_symlink() or not path.is_file():
        raise ValueError("Missing private workspace database")
    if os.name == "posix" and (root.stat().st_mode | path.stat().st_mode) & 0o077:
        raise ValueError("Use an owner-only directory and database")
    mode = "rw" if args.action == "import" else "ro"
    with closing(sqlite3.connect(path.as_uri() + "?mode=" + mode, uri=True)) as db, db:
        if db.execute("PRAGMA user_version").fetchone() != (1,):
            raise ValueError("Unsupported database version")
        if args.action == "import":
            return ingest(db, args)
        if args.action == "export":
            entry = db.execute("SELECT payload,digest,row_count FROM snapshots WHERE id=?",
                               (args.snapshot,)).fetchone()
            if not entry:
                raise ValueError("Unknown snapshot ID")
            verify(*entry)
            output = root / f"snapshot-{args.snapshot}.csv"
            with output.open("xb") as dest:
                dest.write(entry[0])
            return {"exported": output.name, "rows": entry[2], "sha256": entry[1]}
        if db.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
            raise ValueError("SQLite integrity failure")
        for entry in db.execute("SELECT payload,digest,row_count FROM snapshots"):
            verify(*entry)
        db.row_factory = sqlite3.Row
        return {"verified": [dict(row) for row in db.execute(
            "SELECT id,feed,source,imported_utc,digest,row_count FROM snapshots ORDER BY id")]}


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Private workspace directory")
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("init", help="Create a new private directory")
    load = commands.add_parser("import", help="Add a complete normalized CSV snapshot")
    load.add_argument("feed")
    load.add_argument("source")
    load.add_argument("file", type=Path)
    commands.add_parser("check", help="Verify and list snapshots without displaying records")
    export = commands.add_parser("export", help="Write snapshot-ID.csv inside the workspace")
    export.add_argument("snapshot", type=int)
    args = parser.parse_args()
    try:
        print(json.dumps(run(args), indent=2))
    except (ValueError, OSError, sqlite3.Error, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
