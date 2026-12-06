// MCP stub: SPOOL for every car boss height, placed at both stations of a side for every tilt (the placement shows the
// spool-axis question: boss top must sit on the runner underside centre). println bbox / volume / solids per case.
annotation { "Feature Type Name" : "CM stub spool" }
export const cmStubSpool = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean; }
    {
        var sum = "";
        var k = 0;
        for (var car = 0; car < size(CAR_KEYS); car += 1)
            for (var tilt in TILTS)
            {
                setVariable(context, "cmWarn", "");
                const cid = id + ("c" ~ k);
                var line = "CASE " ~ k ~ " car " ~ CAR_KEYS[car] ~ " tilt " ~ tilt ~ " -> ";
                    var bad = false;
                try
                {
                    const s = buildSpool(context, cid + "s", SPOOL_BOSS_H[car]);
                    spoolLabel(context, cid + "l", s, PN.spool ~ "-" ~ CAR_KEYS[car]);
                    line = line ~ partLine(context, "spool local", s);
                    opTransform(context, cid + "m", { "bodies" : s, "transform" : spoolPlace(tilt, 1, SPOOL_Y[0], SPOOL_BOSS_H[car]) });
                    line = line ~ " | placed " ~ bboxStr(context, s) ~ " runner underside z " ~ r1(zBot(tilt, SPOOL_Y[0]));
                    opDeleteBodies(context, cid + "d", { "entities" : qAllModifiableSolidBodies() });
                }
                catch (e) { bad = true;  line = line ~ "THROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
                println(line ~ " | warn [" ~ warnings(context) ~ "]");
                sum = sum ~ k ~ (bad ? "X " : "ok ");
                k += 1;
            }
        println("SUMMARY " ~ sum);
        if (definition.throwSummary) throw regenError("SUMMARY " ~ sum);
    }, { "throwSummary" : false });
