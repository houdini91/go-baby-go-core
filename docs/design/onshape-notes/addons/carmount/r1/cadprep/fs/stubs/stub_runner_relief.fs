// MCP stub: RUNNER relief cuts (split from stub_runner for the <= 30 KB bundle budget): runnerBody + reliefCuts (small-car chin
// relief, windows with R_MIN mouths, tail zip slot) for tilt 0/15/30 x car S (chin) / M. Side +1 only: the mirror is in stub_runner.
// println per case: bbox, volume, solids, window count, warnings, gbgKitErr. Expected: 0 deg 0 windows; 15/30 deg >= 1.
annotation { "Feature Type Name" : "CM stub runner relief" }
export const cmStubRunnerRelief = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec);
        annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean;
    }
    {
        var sum = "";
        var k = 0;
        for (var tilt in TILTS)
            for (var car in ["S", "M"])
            {
                if (definition.caseN >= 0 && definition.caseN != k) { k += 1;  continue; }
                if (!inFitTable(tilt, carIx(car)))                           // D-cm-056: nobody builds this runner
                {
                    const skip = "CASE " ~ k ~ " tilt " ~ tilt ~ " car " ~ car ~ " -> skipped: not in fit table";
                    println(skip);  sum = sum ~ "\n-- " ~ skip;  k += 1;  continue;
                }
                setVariable(context, "cmWarn", "");  setVariable(context, "gbgKitErr", "");   // per case (smoke 8 Dec)
                const cid = id + ("c" ~ k);
                var line = "CASE " ~ k ~ " tilt " ~ tilt ~ " car " ~ car ~ " -> ";
                var bad = false;
                try
                {
                    const rb = runnerBody(context, cid + "rbd", tilt, carIx(car));
                    const nw = reliefCuts(context, cid + "r", rb.body, tilt, carIx(car));
                    line = line ~ partLine(context, "runner (body + relief)", rb.body) ~ " | windows " ~ nw;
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
