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
                setVariable(context, "cmWarn", "");  setVariable(context, "gbgKitErr", "");   // per case (smoke 8 Dec)
                const cid = id + ("c" ~ k);
                var line = "CASE " ~ k ~ " car " ~ CAR_KEYS[car] ~ " tilt " ~ tilt ~ " -> ";
                    var bad = false;
                try
                {
                    var bh = undefined;     // the first station with a spool for this car + tilt (L front, L rear, R front, R rear)
                    for (var h in SPOOL_BOSS_H[CAR_KEYS[car] ~ round(tilt)]) if (bh == undefined && h != undefined) bh = h;
                    if (bh == undefined) throw regenError("no spool station for car " ~ CAR_KEYS[car] ~ " at " ~ tilt);
                    const s = buildSpool(context, cid + "s", bh, tilt);
                    spoolLabel(context, cid + "l", s, PN.spool ~ "-" ~ CAR_KEYS[car]);
                    line = line ~ partLine(context, "spool local (boss " ~ bh ~ ")", s);
                    opTransform(context, cid + "m", { "bodies" : s, "transform" : spoolPlace(tilt, 1, SPOOL_Y[0], bh) });
                    line = line ~ " | placed " ~ bboxStr(context, s) ~ " runner underside z " ~ r1(zBot(tilt, SPOOL_Y[0]));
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
    }, { "throwSummary" : false });
