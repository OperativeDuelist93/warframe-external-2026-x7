# 🎮 Warframe notes — build ryrb-5bb5f8

![game](https://img.shields.io/badge/game-Warframe-1f6feb) ![build](https://img.shields.io/badge/build-ryrb--5bb5f8-8250df) ![channel](https://img.shields.io/badge/channel-preview-1a7f37) ![hotkey](https://img.shields.io/badge/hotkey-Home-d97706)

> External for Warframe. Functions: Relic Radar, Mod Loadout, Standing Tracker.

Functions for Warframe on this page: Relic Radar, Mod Loadout, Standing Tracker.

| | |
|---|---|
| **Scale · opacity** | `0.85` · `0.62` |
| **Tick** | `23 ms` |

## Functions

| Function | Sample |
|---|---|
| **Relic Radar** | on |
| **Mod Loadout** | on |
| **Standing Tracker** | on |

**Relic Radar.** Void relic and fissure checklist.

**Mod Loadout.** Mod capacity and polarity notes.

**Standing Tracker.** Syndicate standing checklist.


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

**Which functions are for this game?**

These are Warframe functions, not a generic list: Relic Radar, Mod Loadout, Standing Tracker.


`relic-radar` `mod-loadout` `standing-tracker` `external-tool` `menu-2026`

**Looked up as:** safe setup guide, how to install, settings preset, undetected status notes, troubleshooting, no survey, free download, beginner friendly

> Community information hub. No game files are distributed here; the project only documents publicly available settings, presets and guides.

Documentation for `warframe-external-2026-x7` · Warframe · genre `looter` · © 2026.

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
    "relic_radar": {"enabled": true, "weight": 7},
    "mod_loadout": {"enabled": true, "weight": 7},
    "standing_tracker": {"enabled": true, "weight": 8}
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
    wanted = {"relic_radar", "mod_loadout", "standing_tracker"}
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
    68c6q-patch.txt
```

### Changelog

- `c02f1c9` split casual and ranked preset files — Relic Radar
- `0141972` rename preset slots — Mod Loadout
- `9786476` fix hotkey capture when the game is focused — Standing Tracker
- `3e853a9` drop unused menu page — Standing Tracker
