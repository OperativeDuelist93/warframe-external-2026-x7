// warframe-external-2026-x7 — state dump (ybak-bea4dd)
const TOPICS = ["settings-guide", "overlay-hud", "game-tools"];

export async function active(flagsUrl = "flags.json") {
  const res = await fetch(flagsUrl);
  const flags = await res.json();
  return TOPICS.filter((t) => flags[t]);
}

active().then((list) => console.log("[ybak-bea4dd]", list.join(", ")));
