"""Append a timestamped process event; messages are records, not conclusions."""
import datetime
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent


def record(event, **fields):
    item = {"time_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "event": event, **fields}
    with (ROOT / "events.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(item, sort_keys=True) + "\n")
    return item


if __name__ == "__main__":
    record(sys.argv[1], message=sys.argv[2])
