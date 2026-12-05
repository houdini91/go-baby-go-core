// Stub test feature for the Onshape MCP scratch (it has NO chair, NO wing, NO PS1): kit code in isolation.
// Use: fs_modules.py compose <fs> /tmp/t.fs <fn under test> --stub stub_feature.fs  -> mcp__onshape__test_feature(code = text of /tmp/t.fs)
// Rules: every parameter has a default; no parameter ids `need` / `length`; println results (warnings are NOT returned);
//        one feature loops over all cases (one call, not one per case); interface sizes come from constants, never guessed.
annotation { "Feature Type Name" : "GbG stub test" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        // 1. wing stand-in: any solid containing wingPoint(s) lets findWing() resolve. Shape it from the S-frame constants
        //    (socket / lip / faces) when the code under test cuts into the wing; a box only proves the code path.
        for (var s in [1])   // [1, -1] for both sides
        {
            const p = wingPoint(s);   // mm
            fCuboid(context, id + ("wing" ~ (s > 0 ? "L" : "R")), { "corner1" : (p - vector(9, 25, 60)) * millimeter, "corner2" : (p + vector(9, 40, 60)) * millimeter });
        }
        // 2. cases: ONE call runs them all; -1 = every case
        const cases = [ { "drop" : 22, "zs" : 1 }, { "drop" : 44, "zs" : -1 } ];   // edit: the inputs of the function under test
        for (var k = 0; k < size(cases); k += 1)
        {
            if (definition.caseN >= 0 && definition.caseN != k) continue;
            const c = cases[k];
            var res = "";
            try
            {
                // 3. call the function under test here, e.g.  const r = buildDepth(context, id + ("t" ~ k), 227, 140, 0, XS);
                res = "ok";
            }
            catch (e) { res = "THROW " ~ toString(e); }
            var skipped = "";  try silent { skipped = getVariable(context, "gbgSkipped"); }
            var kitErr = "";   try silent { kitErr = getVariable(context, "gbgKitErr"); }
            println("CASE " ~ k ~ " " ~ toString(c) ~ " -> " ~ res ~ " | solids " ~ size(evaluateQuery(context, qAllModifiableSolidBodies()))
                    ~ " | skipped [" ~ skipped ~ "] | kitErr [" ~ kitErr ~ "]");
        }
    }, { "caseN" : -1 });
