using System;
using System.Collections.Generic;
using System.Linq;

namespace warframeexternal2026x7;

public static class BuildInfo
{
public sealed record Score(string Name, int Points);

    public const string Version = "ybak-bea4dd";
    private static readonly string[] TOPICS = { "settings-guide", "overlay-hud", "game-tools" };

public static IEnumerable<Score> Ranked()
        => TOPICS.Select((t, i) => new Score(t, i * 7 + 3));
}
