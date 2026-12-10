// MCP stub: LABELS + MARKS engraving code on STAND-IN blocks (runner geometry is covered by stub_runner): a runner-sized box
// per tilt x side (outboard face planar at |x| RUN_XO; 0 deg box is RUN_H0 tall like the real runner). The key / layer / foot
// labels on their real bodies are in stub_labels_back and stub_labels_key (split for the <= 30 KB bundle budget).
// println: engraved volume per case (> 0 = the text cut), warnings.
annotation { "Feature Type Name" : "CM stub labels" }
export const cmStubLabels = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean;
    }
    {
        var sum = "";
        var k = 0;
        for (var tilt in TILTS)
            for (var side in [1, -1])
            {
                setVariable(context, "cmWarn", "");  setVariable(context, "gbgKitErr", "");   // per case (smoke 8 Dec)
                const cid = id + ("c" ~ k);
                var line = "CASE marks " ~ tilt ~ " side " ~ side ~ " -> ";
                var bad = false;
                try
                {
                    const h = abs(tilt) < EPS ? RUN_H0 : -zBot(tilt, MARK_Y[size(MARK_Y) - 1]);
                    const b = boxW(context, cid + "b", vector(side * RUN_XB, RUN_NOSE_Y, -h), vector(side * RUN_XO, RUN_TAIL_Y, 0));
                    const v0 = volOf(context, b);
                    runnerLabels(context, cid + "l", b, tilt, side);
                    line = line ~ "engraved " ~ round(v0 - volOf(context, b)) ~ " mm3";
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
