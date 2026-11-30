// l53: MCP stub for patch E (COL_BLEND -34 station): the collar loft for LO (zs 1) and HI (zs -1), each must be 1 solid, no LOFT_INVALID
annotation { "Feature Type Name" : "GbG stub l53 col" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        const cases = [ { "zs" : 1, "nm" : "LO" }, { "zs" : -1, "nm" : "HI" } ];
        for (var k = 0; k < size(cases); k += 1)
        {
            const c = cases[k];
            var res = "";
            try
            {
                const st = colStations(c.zs);
                var ts = [];  for (var s in st) ts = append(ts, s.t);
                colLoft(context, id + ("c" ~ k), st);
                const b = solids(context, id + ("c" ~ k));
                const bb = evBox3d(context, { "topology" : b, "tight" : true });
                res = "ok stations " ~ toString(ts) ~ " solids " ~ size(evaluateQuery(context, b)) ~ " vol " ~ roundToPrecision(evVolume(context, { "entities" : b }) / (millimeter ^ 3), 1)
                      ~ " bbox " ~ toString(bb.minCorner / millimeter) ~ ".." ~ toString(bb.maxCorner / millimeter);
            }
            catch (e) { res = "THROW " ~ toString(e); }
            println("CASE " ~ c.nm ~ " -> " ~ res);
        }
    }, { "caseN" : -1 });
