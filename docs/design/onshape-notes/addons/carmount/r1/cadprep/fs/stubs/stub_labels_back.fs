// MCP stub: LAYER + FOOT labels on their real bodies at every tilt (split from stub_labels for the <= 30 KB bundle budget; the key
// label is in stub_labels_key). println per case: engraved volume (> 0 = the text cut), warnings, gbgKitErr.
annotation { "Feature Type Name" : "CM stub labels back" }
export const cmStubLabelsBack = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean;
    }
    {
        var sum = "";
        var k = 0;
        for (var tilt in TILTS)
        {
            setVariable(context, "cmWarn", "");  setVariable(context, "gbgKitErr", "");   // per case (smoke 8 Dec)
            const cid = id + ("c" ~ k);
            var line = "CASE back labels " ~ tilt ~ " -> ";
            var bad = false;
            try
            {
                const f = buildFoot(context, cid + "f", tilt);  const v1 = volOf(context, f);  footLabel(context, cid + "fl", f, tilt);
                line = line ~ "foot " ~ round(v1 - volOf(context, f)) ~ " mm3";
                for (var t in LAYERS)
                {
                    const lid = cid + ("l" ~ round(t));
                    const l = buildLayer(context, lid, t, tilt);  const v2 = volOf(context, l);  layerLabel(context, lid + "ll", l, t, tilt);
                    line = line ~ ", layer " ~ t ~ " " ~ round(v2 - volOf(context, l)) ~ " mm3";
                }
                opDeleteBodies(context, cid + "d", { "entities" : qAllModifiableSolidBodies() });
            }
            catch (e) { bad = true;  line = line ~ "THROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
            var ke = "";  try silent { ke = getVariable(context, "gbgKitErr"); }
            line = line ~ " | warn [" ~ warnings(context) ~ "] | kitErr [" ~ ke ~ "]";
            println(line);
            sum = sum ~ "\n" ~ (bad ? "X " : "ok ") ~ line;                    // full lines: throwSummary is read back over REST
            k += 1;
        }
        println("SUMMARY " ~ sum);
        if (definition.throwSummary) throw regenError("SUMMARY " ~ sum);
    }, { "throwSummary" : false });
