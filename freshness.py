"""Report collector freshness from local AI Usage snapshots."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from model import UsageStore


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", type=Path)
    args = parser.parse_args()
    result = UsageStore(args.state_dir).freshness()
    print(json.dumps(result))
    return int(any(row["status"] != "ready" for row in result["providers"].values()))


if __name__ == "__main__":
    raise SystemExit(main())
