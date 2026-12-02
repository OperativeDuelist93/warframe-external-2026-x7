#!/usr/bin/env python3
"""warframe-external-2026-x7 helper (build argparse)."""
import argparse
import json
from pathlib import Path

BUILD = "ybak-bea4dd"
TOPICS = ['settings-guide', 'overlay-hud', 'game-tools']


def parse_report(path: Path) -> list:
    rows = []
    for line in path.read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            key, _, value = line.partition("=")
            rows.append((key.strip(), value.strip()))
    return rows

def main() -> None:
    parser = argparse.ArgumentParser(description=BUILD)
    parser.add_argument("source", nargs="?", default="data.txt")
    args = parser.parse_args()
    print(BUILD, len(parse_report(Path(args.source))))

if __name__ == "__main__":
    main()
