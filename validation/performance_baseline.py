#!/usr/bin/env python3
"""Store basic pre/post migration performance baselines in JSON."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, UTC
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", choices=["source", "target"], required=True)
    parser.add_argument("--avg-query-ms", type=float, required=True)
    parser.add_argument("--p95-query-ms", type=float, required=True)
    parser.add_argument("--cpu-percent", type=float, required=True)
    parser.add_argument("--io-ops", type=float, required=True)
    parser.add_argument("--output", default="validation/perf_baseline.json")
    args = parser.parse_args()

    out = Path(args.output)
    if out.exists():
        data = json.loads(out.read_text(encoding="utf-8"))
    else:
        data = {"captured_at": datetime.now(UTC).isoformat(), "stages": {}}

    data["stages"][args.stage] = {
        "avg_query_ms": args.avg_query_ms,
        "p95_query_ms": args.p95_query_ms,
        "cpu_percent": args.cpu_percent,
        "io_ops": args.io_ops,
        "recorded_at": datetime.now(UTC).isoformat(),
    }

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Updated {out}")


if __name__ == "__main__":
    main()
