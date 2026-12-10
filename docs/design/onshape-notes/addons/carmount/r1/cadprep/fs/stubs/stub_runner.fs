// MCP stub: every RUNNER case in ONE test: tilt 0/15/30 x car S (chin) / M (on the seat) x side +1/-1 (labels: stub_labels).
// Bundle budget (<= 30 KB): this stub builds runnerBody + stationCuts (lock + spool stations) + the mirror; the chin relief,
// windows and zip slot (reliefCuts) are in stub_runner_relief. buildRunner = runnerBody + stationCuts + reliefCuts + mirror.
// println per case: bbox, volume, solids, outer round, warnings. Bodies are deleted after each case (light scratch).
// caseN -1 = all 12; k = (tilt index) * 4 + (car index) * 2 + (side index). Expected (concept, round 12 d12): 0 deg 16 tall,
// 15 deg about 63 at the nose, 30 deg about 118 (Jeep, uncut) minus the nose plane; |x| 30..60; windows 0 / >= 1 / >= 2.
annotation { "Feature Type Name" : "CM stub runner" }
export const cmStubRunner = defineFeature(function(context is Context, id is Id, definition is map)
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
                for (var side in [1, -1])
                {
                    if (definition.caseN >= 0 && definition.caseN != k) { k += 1;  continue; }
                    if (!inFitTable(tilt, carIx(car)))                       // D-cm-056: nobody builds this runner
                    {
                        const skip = "CASE " ~ k ~ " tilt " ~ tilt ~ " car " ~ car ~ " side " ~ side ~ " -> skipped: not in fit table";
                        println(skip);  sum = sum ~ "\n-- " ~ skip;  k += 1;  continue;
                    }
                    setVariable(context, "cmWarn", "");  setVariable(context, "gbgKitErr", "");   // per case (smoke 8 Dec)
                    const cid = id + ("c" ~ k);
                    var line = "CASE " ~ k ~ " tilt " ~ tilt ~ " car " ~ car ~ " side " ~ side ~ " -> ";
                    var bad = false;
                    try
                    {
                        const rb = runnerBody(context, cid + "rbd", tilt, carIx(car));
                        stationCuts(context, cid + "r", rb.body, tilt);
                        if (side < 0) opTransform(context, cid + "mi", { "bodies" : rb.body, "transform" : mirX() });
                        var ke = "";  try silent { ke = getVariable(context, "gbgKitErr"); }
                        line = line ~ partLine(context, "runner (body + stations)", rb.body) ~ " | outer R" ~ rb.r ~ " | kitErr [" ~ ke ~ "]";
                        opDeleteBodies(context, cid + "d", { "entities" : qAllModifiableSolidBodies() });
                    }
                    catch (e) { bad = true;  var ke = "";  try silent { ke = getVariable(context, "gbgKitErr"); }
                                line = line ~ "THROW at " ~ stageOf(context) ~ ": " ~ toString(e) ~ " | kitErr [" ~ ke ~ "]"; }
                    line = line ~ " | warn [" ~ warnings(context) ~ "]";
                    println(line);
                    sum = sum ~ "\n" ~ (bad ? "X " : "ok ") ~ line;            // full lines: throwSummary is read back over REST
                    k += 1;
                }
        println("SUMMARY " ~ sum);
        if (definition.throwSummary) throw regenError("SUMMARY " ~ sum);
    }, { "caseN" : -1, "throwSummary" : false });
