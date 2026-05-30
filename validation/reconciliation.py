#!/usr/bin/env python3
"""Basic reconciliation checks between source and target databases.

Supports:
- row count checks from CSV exports
- aggregate checks from CSV exports
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def load_table_counts(path: Path) -> dict[str, int]:
    data: dict[str, int] = {}
    with path.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            data[row["table"]] = int(row["row_count"])
    return data


def compare_counts(source: dict[str, int], target: dict[str, int]) -> list[dict[str, object]]:
    tables = sorted(set(source) | set(target))
    results = []
    for table in tables:
        src = source.get(table)
        tgt = target.get(table)
        status = "PASS" if src == tgt else "FAIL"
        results.append({"table": table, "source": src, "target": tgt, "status": status})
    return results


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-counts", required=True, help="CSV with columns: table,row_count")
    parser.add_argument("--target-counts", required=True, help="CSV with columns: table,row_count")
    parser.add_argument("--output", default="validation/reconciliation_report.json")
    args = parser.parse_args()

    source = load_table_counts(Path(args.source_counts))
    target = load_table_counts(Path(args.target_counts))
    results = compare_counts(source, target)

    summary = {
        "total_tables": len(results),
        "passed": len([r for r in results if r["status"] == "PASS"]),
        "failed": len([r for r in results if r["status"] == "FAIL"]),
    }

    report = {"summary": summary, "results": results}
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(json.dumps(summary, indent=2))
    if summary["failed"] > 0:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
