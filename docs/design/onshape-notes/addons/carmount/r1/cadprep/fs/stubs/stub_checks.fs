// MCP stub: STATIC checks from the constants (no geometry, ~1 s). Cheapest call: run it first after every constants.json change.
// cmfs.py bundle stubs/stub_checks.fs stubs/out/t_checks.fs  ->  mcp__onshape__test_feature(code = text of t_checks.fs)
annotation { "Feature Type Name" : "CM stub checks" }
export const cmStubChecks = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Throw the summary (if the console is dropped)" } definition.throwSummary is boolean; }
    {
        const t = checkText(staticChecks(), false);
        println(t);
        if (definition.throwSummary) throw regenError(checkText(staticChecks(), true));
    }, { "throwSummary" : false });
