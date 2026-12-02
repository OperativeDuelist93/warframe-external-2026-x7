Notes · warframe-external-2026-x7 (ybak-bea4dd)

External external helper for Warframe — Auto Farm, Menu 2026, Unlock All. Updated 2026.

| module | w | state |
| --- | --- | --- |
| `settings-guide` | 7 | auto |
| `overlay-hud` | 6 | off |
| `game-tools` | 7 | auto |

```python
from pathlib import Path
print(Path('warframe.status').read_text())  # -> build ybak-bea4dd
```

Probe endpoint (local only): `127.0.0.1:47125/status`, tick `36 ms`. Port changes per build.

---
ybak-bea4dd · stacks: javascript, csharp, python, go
