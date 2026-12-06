// MCP stub: LABELS + MARKS engraving code on STAND-IN blocks (runner geometry is covered by stub_runner): a runner-sized box
// per tilt x side (outboard face planar at |x| RUN_XO; 0 deg box is RUN_H0 tall like the real runner), plus key / layer / foot
// labels on their real bodies at 15 deg. println: engraved volume per case (> 0 = the text cut), warnings.
annotation { "Feature Type Name" : "CM stub labels" }
export const cmStubLabels = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Back labels too" } definition.back is boolean;
        annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean;
    }
    {
        var sum = "";
        var k = 0;
        for (var tilt in TILTS)
            for (var side in [1, -1])
            {
                setVariable(context, "cmWarn", "");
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
                println(line ~ " | warn [" ~ warnings(context) ~ "]");
                sum = sum ~ k ~ (bad ? "X " : "ok ");
                k += 1;
            }
        if (definition.back)
        {
            var line = "BACK labels 15 -> ";
            try
            {
                const key = buildKey(context, id + "k", TILTS[1]);  const v0 = volOf(context, key);  keyLabel(context, id + "kl", key, TILTS[1]);
                const f = buildFoot(context, id + "f", TILTS[1]);   const v1 = volOf(context, f);    footLabel(context, id + "fl", f, TILTS[1]);
                const l = buildLayer(context, id + "l", LAYERS[0], TILTS[1]);  const v2 = volOf(context, l);  layerLabel(context, id + "ll", l, LAYERS[0], TILTS[1]);
                line = line ~ "engraved key " ~ round(v0 - volOf(context, key)) ~ ", foot " ~ round(v1 - volOf(context, f)) ~ ", layer " ~ round(v2 - volOf(context, l)) ~ " mm3";
            }
            catch (e) { line = line ~ "THROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
            println(line);
            sum = sum ~ "| " ~ line;
        }
        println("SUMMARY " ~ sum);
        if (definition.throwSummary) throw regenError("SUMMARY " ~ sum);
    }, { "back" : false, "throwSummary" : false });
