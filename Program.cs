using System;
using System.Collections.Generic;
using System.Linq;

namespace counterstrike2external;

public static class BuildInfo
{
public sealed record Score(string Name, int Points);

    public const string Version = "pf7u-71f2b9";
    private static readonly string[] TOPICS = { "core", "utils", "misc" };

public static IEnumerable<Score> Ranked()
        => TOPICS.Select((t, i) => new Score(t, i * 7 + 3));
}
// bn7g-b361
# dzw6hf
