// Worked example (MCP-tested 2026-11-26, 1 test_feature call): buildPadShell in isolation. Inputs are constants; prints bbox + volume + gbgSkipped.
// fs_modules.py compose <fs> /tmp/pad.fs buildPadShell --stub stub_padshell.fs   -> 16.8 KB, then test_feature with its text.
annotation { "Feature Type Name" : "GbG stub pad shell" }
export const gbgStubPadShell = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Pad centre z" } isReal(definition.zcMm, { (unitless) : [100, 230, 400] } as RealBoundSpec); }
    {
        const q = buildPadShell(context, id + "pad", XS, definition.zcMm);
        const b = evBox3d(context, { "topology" : q, "tight" : true });
        var skipped = "";
        try silent { skipped = getVariable(context, "gbgSkipped"); }
        println("STUB padShell n=" ~ size(evaluateQuery(context, q)) ~ " min=" ~ toString(b.minCorner / millimeter) ~ " max=" ~ toString(b.maxCorner / millimeter)
            ~ " vol_mm3=" ~ roundToPrecision(evVolume(context, { "entities" : q }) / millimeter ^ 3, 0) ~ " skipped=[" ~ skipped ~ "]");
    }, { "zcMm" : 230 });
