// MCP stub: the FULL runner as the kit builds it (#27 review: stub_runner covers body + stations + mirror, stub_runner_relief
// covers body + relief on side +1; neither runs the whole buildRunner). buildRunner = runnerBody + stationCuts (lock + spool
// stations) + reliefCuts (chin relief, windows + R_MIN mouths, tail zip) + the mirror, on runners the fit table builds
// (D-cm-056): M at tilt 30 (the heaviest: windows) and S at tilt 0 (the only small-car runner: chin), sides L (+x) and R (-x).
// caseN -1 = all 4; k = case index * 2 + side index.
// println per case: bbox, volume, solids, outer round, window count, warnings, gbgKitErr.
annotation { "Feature Type Name" : "CM stub runner full" }
export const cmStubRunnerFull = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 9] } as IntegerBoundSpec);
        annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean;
    }
    {
        var sum = "";
        var k = 0;
        for (var cs in [["M", TILTS[size(TILTS) - 1]], ["S", TILTS[0]]])
            for (var side in [1, -1])
            {
                const car = cs[0];  const tilt = cs[1];
                if (definition.caseN >= 0 && definition.caseN != k) { k += 1;  continue; }
                setVariable(context, "cmWarn", "");  setVariable(context, "gbgKitErr", "");   // per case (smoke 8 Dec)
                const cid = id + ("c" ~ k);
                var line = "CASE " ~ k ~ " tilt " ~ tilt ~ " car " ~ car ~ " side " ~ side ~ " -> ";
                var bad = false;
                try
                {
                    const r = buildRunner(context, cid + "r", tilt, carIx(car), side);
                    // std calls only (no partLine / bboxStr): this bundle carries the whole runner, so keep the stub side small
                    const bb = evBox3d(context, { "topology" : r.body, "tight" : true });
                    line = line ~ "solids " ~ size(evaluateQuery(context, r.body)) ~ " min " ~ toString(bb.minCorner / millimeter) ~ " max " ~ toString(bb.maxCorner / millimeter)
                           ~ " vol " ~ round(evVolume(context, { "entities" : r.body }) / millimeter ^ 3) ~ " mm3 | " ~ r.info;
                    opDeleteBodies(context, cid + "d", { "entities" : qAllModifiableSolidBodies() });
                }
                catch (e) { bad = true;  line = line ~ "THROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
                var ke = "";  try silent { ke = getVariable(context, "gbgKitErr"); }
                line = line ~ " | warn [" ~ warnings(context) ~ "] | kitErr [" ~ ke ~ "]";
                println(line);
                sum = sum ~ "\n" ~ (bad ? "X " : "ok ") ~ line;                // full lines: throwSummary is read back over REST
                k += 1;
            }
        println("SUMMARY " ~ sum);
        if (definition.throwSummary) throw regenError("SUMMARY " ~ sum);
    }, { "caseN" : -1, "throwSummary" : false });
