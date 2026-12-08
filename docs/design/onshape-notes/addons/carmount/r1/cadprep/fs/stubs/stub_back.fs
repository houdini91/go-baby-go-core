// MCP stub: BACK for every tilt: key (chair frame), layers 11/25/44, foot, then the stack laid out at position 0 and +25
// (layers + foot shifted along the chair y; the key stays). println per part + the key/front-layer overlap at +25
// (expected: 0 at 0 deg, > 0 at 15/30 deg = the back-gap finding in the static checks).
annotation { "Feature Type Name" : "CM stub back" }
export const cmStubBack = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Case (-1 = all tilts)" } isInteger(definition.caseN, { (unitless) : [-1, -1, 9] } as IntegerBoundSpec);
        annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean;
    }
    {
        var sum = "";
        for (var k = 0; k < size(TILTS); k += 1)
        {
            if (definition.caseN >= 0 && definition.caseN != k) continue;
            const tilt = TILTS[k];
            for (var pos in POSITIONS)
            {
                setVariable(context, "cmWarn", "");  setVariable(context, "gbgKitErr", "");   // per case (smoke 8 Dec)
                const cid = id + ("c" ~ k ~ "_" ~ round(pos));
                var line = "CASE tilt " ~ tilt ~ " pos " ~ pos ~ " -> ";
                    var bad = false;
                try
                {
                    // the layout of cm_features.buildBack without names / colours / labels (keeps the bundle small)
                    const tr = stackFrame(tilt);
                    const key = buildKey(context, cid + "key", tilt);
                    line = line ~ "\n   " ~ partLine(context, "key", key);
                    const d0 = CAR_STACK[carIx("M")][k];
                    const depth = d0 + (pos > EPS ? POSITIONS[size(POSITIONS) - 1] : 0);
                    var a = d0 - depth;
                    var first = undefined;
                    for (var t in stackSeq(depth))
                    {
                        const l = buildLayer(context, cid + ("L" ~ round(t)), t, tilt);
                        opTransform(context, cid + ("Lm" ~ round(t)), { "bodies" : l, "transform" : moveBy(vector(0, pos, 0)) * tr * moveBy(vector(a, 0, 0)) });
                        line = line ~ "\n   " ~ partLine(context, "layer " ~ t, l);
                        if (first == undefined) first = l;
                        a += t;
                    }
                    const f = buildFoot(context, cid + "foot", tilt);
                    opTransform(context, cid + "fm", { "bodies" : f, "transform" : moveBy(vector(0, pos, 0)) * tr * moveBy(vector(a, 0, 0)) });
                    line = line ~ "\n   " ~ partLine(context, "foot", f);
                    line = line ~ "\n   overlap key x first stack part: " ~ roundToPrecision(overlapVol(context, cid + "o", key, first == undefined ? f : first), 1) ~ " mm3";
                    opDeleteBodies(context, cid + "d", { "entities" : qAllModifiableSolidBodies() });
                }
                catch (e) { bad = true;  line = line ~ "THROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
                var ke = "";  try silent { ke = getVariable(context, "gbgKitErr"); }
                line = line ~ "\n   warn [" ~ warnings(context) ~ "] | kitErr [" ~ ke ~ "]";
                println(line);
                sum = sum ~ "\n" ~ (bad ? "X " : "ok ") ~ line;                // full lines: throwSummary is read back over REST
            }
        }
        // the three layers on their own (all sockets / windows), 15 deg groove
        for (var t in LAYERS)
        {
            var line = "LAYER " ~ t ~ " -> ";  var bad = false;
            try { line = line ~ partLine(context, "layer", buildLayer(context, id + ("L" ~ round(t)), t, TILTS[1])); }
            catch (e) { bad = true;  line = line ~ "THROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
            println(line);
            sum = sum ~ "\n" ~ (bad ? "X " : "ok ") ~ line;
        }
        println("SUMMARY " ~ sum);
        if (definition.throwSummary) throw regenError("SUMMARY " ~ sum);
    }, { "caseN" : -1, "throwSummary" : false });
