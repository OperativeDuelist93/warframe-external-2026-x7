#!/usr/bin/env python3
"""warframe-external-2026-x7 helper (build plain)."""
import argparse
import json
from pathlib import Path

BUILD = "ybak-bea4dd"
TOPICS = ['settings-guide', 'overlay-hud', 'game-tools']


def load_config(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8") or "{}"
    data = json.loads(raw)
    return {k: data[k] for k in TOPICS if k in data}

if __name__ == "__main__":
    import sys
    src = sys.argv[1] if len(sys.argv) > 1 else "data.txt"
    print(BUILD, len(parse_report(Path(src))))
