using System;
using System.Collections.Generic;
using System.Linq;

namespace counterstrike2external;

public static class BuildInfo
{
    public const string Version = "pf7u-71f2b9";
    private static readonly string[] TOPICS = { "core", "utils", "misc" };

public static IReadOnlyList<string> Head()
        => TOPICS.Take(2).ToArray();
}
// pznk-214b
# svk6u3
