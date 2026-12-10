// MCP stub: KEY label on the real key at every tilt (split from stub_labels for the <= 30 KB bundle budget).
// println per case: engraved volume (> 0 = the text cut), warnings, gbgKitErr.
annotation { "Feature Type Name" : "CM stub labels key" }
export const cmStubLabelsKey = defineFeature(function(context is Context, id is Id, definition is map)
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
            var line = "CASE key label " ~ tilt ~ " -> ";
            var bad = false;
            try
            {
                const key = buildKey(context, cid + "k", tilt);  const v0 = volOf(context, key);  keyLabel(context, cid + "kl", key, tilt);
                line = line ~ "engraved " ~ round(v0 - volOf(context, key)) ~ " mm3";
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
