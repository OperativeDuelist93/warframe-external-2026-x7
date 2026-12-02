# 🎮 Warframe notes — build ryrb-5bb5f8

![game](https://img.shields.io/badge/game-Warframe-1f6feb) ![build](https://img.shields.io/badge/build-ryrb--5bb5f8-8250df) ![channel](https://img.shields.io/badge/channel-preview-1a7f37) ![hotkey](https://img.shields.io/badge/hotkey-Home-d97706)

> External external helper for Warframe — Auto Farm, Menu 2026, Unlock All. Updated 2026.

This repo collects public info about Warframe External tools. Features covered: Auto Farm, Menu 2026, Unlock All.

| | |
|---|---|
| **Scale · opacity** | `0.85` · `0.62` |
| **Tick** | `23 ms` |
| **On in the sample** | Presets, Hotkeys |
| **Left off** | Overlay |

## Before you share a preset

1. Confirm `build` in the JSON matches `ryrb-5bb5f8`.
2. Keep `writes_game_files` set to `false` in the ini.
3. Bind the overlay to `Home` and make sure the game does not already use that key.
4. After a client patch, bump `client_version_pin` and add a changelog line instead of editing old ones.
5. Status probe, if you run one locally: `GET http://127.0.0.1:47212/status` should return the build id as plain text.

## Questions

**Where is the program?**

There is no program in this repo. The JSON and the Python sketch are the whole artifact.

**Can I rename modules?**

Yes. Keys in `modules` are labels for your notes. The loader prints them and stops.

**Which preset should a new reader start with?**

The `preview` channel file in this document. Scale `0.85`, opacity `0.62`, tick `23` ms.


`settings-guide` `overlay-hud` `game-tools` `external-tool` `menu-2026`

**Looked up as:** how to install, windows 10/11, free download, updated 2026, safe setup guide, troubleshooting, beginner friendly, settings preset, open source config, undetected status notes, working 2026, step by step, no survey

> Community information hub. No game files are distributed here; the project only documents publicly available settings, presets and guides.

Documentation for `warframe-external-2026-x7` · Warframe · genre `looter` · © 2026. Source of the public page: https://riftbornesoftware.com/

---

## Code and configs

### Profile

```json
{
  "repo": "warframe-external-2026-x7",
  "build": "ryrb-5bb5f8",
  "channel": "preview",
  "game": "Warframe",
  "overlay": {
    "hotkey": "Home",
    "scale": 0.85,
    "opacity": 0.62,
    "tick_ms": 23
  },
  "modules": {
    "overlay": {"enabled": false, "weight": 5},
    "presets": {"enabled": true, "weight": 6},
    "hotkeys": {"enabled": true, "weight": 6}
  },
  "local_api": "http://127.0.0.1:47212/status"
}
```

### Loader

```python
# configs/load_profile.py  — build ryrb-5bb5f8
import json
from pathlib import Path

PROFILE = Path("configs") / "warframe-external-2026-x7.json"

def load_profile(path=PROFILE):
    return json.loads(path.read_text(encoding="utf-8"))

def active_modules(data):
    mods = data.get("modules") or {}
    return [key for key, cfg in mods.items() if cfg.get("enabled")]

if __name__ == "__main__":
    profile = load_profile()
    wanted = {"overlay", "presets", "hotkeys"}
    turned_on = [item for item in active_modules(profile) if item in wanted]
    print("Warframe preview", profile.get("build", "ryrb-5bb5f8"))
    print("on:", ", ".join(turned_on) or "none")
```

### Local ini

```ini
; warframe-external-2026-x7.ini  — do not commit local overrides
[overlay]
hotkey=Home
scale=0.85
opacity=0.62
tick_ms=23

[safety]
read_only=true
writes_game_files=false
client_version_pin=2.12.8

[notes]
build=ryrb-5bb5f8
genre=looter

```

### Layout

```text
warframe-external-2026-x7/
  LICENCE.md
  configs/
    warframe-external-2026-x7.json
    warframe-external-2026-x7.ini
  notes/
    7kfea-patch.txt
```

### Changelog

- `b6b4f75` drop unused menu page — Hotkeys
- `e3e417c` drop unused menu page — Overlay
- `e6419a5` split casual and ranked preset files — Presets
- `723c4a2` fix hotkey capture when the game is focused — Hotkeys
- `7e07689` drop unused menu page — Hotkeys
- `2bc0247` document the local status endpoint — Overlay
