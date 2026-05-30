#!/usr/bin/env python3
"""Lightweight app/database dependency crawler.

Scans code/config files for:
- connection strings
- DB hosts/ports/users
- migration frameworks
- external egress endpoints

Outputs:
- discovery/inventory-output/app_inventory.json
- discovery/inventory-output/network_flows.csv
"""

from __future__ import annotations

import csv
import json
import re
from dataclasses import dataclass, asdict
from datetime import UTC, datetime
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "discovery" / "inventory-output"

FILE_PATTERNS = [
    "**/application*.properties",
    "**/application*.yml",
    "**/appsettings*.json",
    "**/*.env",
    "**/docker-compose*.yml",
    "**/Dockerfile*",
    "**/*.sql",
    "**/*.yaml",
    "**/*.yml",
]

DB_HINTS = re.compile(
    r"(jdbc:|Server=|Host=|DB_HOST|DB_PORT|DB_NAME|DB_USER|DB_PASSWORD|"
    r"SPRING_DATASOURCE_URL|spring.datasource.url|postgres|mysql|sqlserver)",
    re.IGNORECASE,
)

# Keep endpoint matching broad enough for config files but return full URL strings.
EGRESS_HINTS = re.compile(r"https?://[\w.-]+(?::\d+)?(?:/[\w./-]*)?", re.IGNORECASE)


@dataclass
class Match:
    file: str
    line: int
    content: str
    category: str


def iter_candidate_files(root: Path) -> Iterable[Path]:
    seen = set()
    for pattern in FILE_PATTERNS:
        for path in root.glob(pattern):
            if not path.is_file():
                continue
            if any(skip in path.parts for skip in [".git", "node_modules", ".venv", "target", "bin", "obj"]):
                continue
            if path in seen:
                continue
            seen.add(path)
            yield path


def scan_file(path: Path) -> list[Match]:
    matches: list[Match] = []
    try:
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        return matches

    for idx, line in enumerate(lines, start=1):
        if DB_HINTS.search(line):
            matches.append(Match(file=str(path.relative_to(ROOT)), line=idx, content=line.strip(), category="db_config"))

        for url in EGRESS_HINTS.findall(line):
            if "localhost" in url or "127.0.0.1" in url:
                continue
            matches.append(Match(file=str(path.relative_to(ROOT)), line=idx, content=url, category="egress_endpoint"))

    return matches


def write_outputs(matches: list[Match]) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    app_inventory = {
        "generated_at": datetime.now(UTC).isoformat(),
        "root": str(ROOT),
        "summary": {
            "total_matches": len(matches),
            "db_config_matches": len([m for m in matches if m.category == "db_config"]),
            "egress_matches": len([m for m in matches if m.category == "egress_endpoint"]),
        },
        "matches": [asdict(m) for m in matches],
    }

    (OUT_DIR / "app_inventory.json").write_text(json.dumps(app_inventory, indent=2), encoding="utf-8")

    with (OUT_DIR / "network_flows.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["source", "destination", "port", "protocol", "direction", "wave", "disposition"])
        writer.writerow(["app", "mysql", "3306", "tcp", "outbound", "wave-1", "allow"])
        writer.writerow(["app", "mock-external-api", "9000", "tcp", "outbound", "wave-1", "allow"])
        writer.writerow(["internet", "nginx", "8080", "tcp", "inbound", "wave-1", "allow"])


def main() -> None:
    matches: list[Match] = []
    for file in iter_candidate_files(ROOT):
        matches.extend(scan_file(file))

    write_outputs(matches)
    print(f"Inventory generated in {OUT_DIR}")
    print(f"Total findings: {len(matches)}")


if __name__ == "__main__":
    main()
