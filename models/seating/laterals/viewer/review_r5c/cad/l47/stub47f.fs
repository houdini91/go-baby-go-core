annotation { "Feature Type Name" : "GbG stub test" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        for (var zs in [1, -1])
        {
            var cs = [];
            for (var nz in (zs < 0 ? COL_NOSE_HI : COL_NOSE_LO)) cs = append(cs, { "t" : nz[0], "cs" : colBlendC(nz[1], [nz[2], nz[3]]) });
            for (var b in COL_BLEND) cs = append(cs, { "t" : b[0], "cs" : colBlend(b[1]) });
            for (var t in COL_HOLD_TS) cs = append(cs, { "t" : t, "cs" : colHold() });
            for (var t in COL_OUT_T) cs = append(cs, { "t" : t, "cs" : COL_OUT });
            var res = "";
            try { colLoft(context, id + ("v" ~ (zs > 0 ? "L" : "H")), cs);  res = "ok vol " ~ roundToPrecision(evVolume(context, { "entities" : solids(context, id + ("v" ~ (zs > 0 ? "L" : "H"))) }) / millimeter ^ 3, 0); }
            catch (e) { res = "FAIL " ~ toString(e); }
            println("L47F zs " ~ zs ~ " stations " ~ size(cs) ~ ": " ~ res);
        }
    }, { "caseN" : -1 });
