// NOT an MCP stub (composes to ~63 KB): the integration smoke for the Kit studio / scratch studio, or test_feature only if the studio route is blocked.
// MCP stub: INTEGRATION smoke of the kit feature body on the stand-in base: car-ready base, then buildKit for each
// tilt x position (car M, both sides, other side exploded), clash volumes of every kit part vs the base.
// Expected: runners / spools / layers / foot 0 mm3 vs the base at 0 and +25 (the chair click bumps sit free in the rail dimples
// there: proofs13_l click, seated 0.0); the key ~0 (clearance 0.4); at DROP the fitted runner rail sits in the gaps.
// Round 13: car M (Jeep) is the only car with every tilt in the fit table (D-cm-056); the stand-in has no x-axis bore, so the
// bore-fill bands unite into solid. HEAVY: run one tilt per call (caseN 0..2) if the call times out.
export function standInBase(context is Context, id is Id) returns Query
{
    const pan = boxW(context, id + "pan", vector(-92, CHAIR_FRONT_Y, 0), vector(92, CHAIR_REAR_Y0, PAN_TOP_Z));
    const wall = polyPrism(context, id + "wall", vector(-92, 0, 0), vector(0, 1, 0), vector(0, 0, 1),
                 [pt(90, 0, 0, 0), pt(rearY(0), 0, 0, 0), pt(rearY(166), 166, 0, 0), pt(90, 166, 0, 0)], undefined, 184);
    const b = unite(context, id + "u", pan, wall, "stand-in base");
    var holes = [];
    var k = 0;
    for (var s in [-1, 1])
        for (var y in CHAIR_HOLE_TODAY_Y)
        {
            const xh = s * CHAIR_HOLE_TODAY_X;           // round 13: today's holes at x +-45 (the probe looks there)
            holes = append(holes, cylW(context, id + ("h" ~ k), vector(xh, y, -1), vector(xh, y, 21), CHAIR_HOLE_TODAY_D / 2));
            holes = append(holes, cylW(context, id + ("c" ~ k), vector(xh, y, 15), vector(xh, y, 21), 10));
            k += 1;
        }
    cutAway(context, id + "hc", b, qUnion(holes), "stand-in holes");
    return b;
}
annotation { "Feature Type Name" : "CM stub kit" }
export const cmStubKit = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Tilt case (-1 = all)" } isInteger(definition.caseN, { (unitless) : [-1, -1, 9] } as IntegerBoundSpec);
        annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean;
    }
    {
        var sum = "";
        for (var ti = 0; ti < size(TILTS); ti += 1)
        {
            if (definition.caseN >= 0 && definition.caseN != ti) continue;
            for (var pos in [POSITIONS[0], POSITIONS[1], POS_DROP])
            {
                setVariable(context, "cmWarn", "");  setVariable(context, "gbgKitErr", "");   // per case (smoke 8 Dec)
                const cid = id + ("c" ~ ti ~ "_" ~ round(pos));
                var line = "CASE tilt " ~ TILTS[ti] ~ " pos " ~ pos ~ " -> ";
                var bad = false;
                try
                {
                    standInBase(context, cid + "sb");
                    const base = chairMods(context, cid + "cm", findBase(context)).base;
                    const parts = buildKit(context, cid + "k", { "tilt" : TILTS[ti], "car" : carIx("M"), "side" : CmSide.BOTH, "pos" : pos,
                                           "explode" : true, "spools" : true, "back" : true, "seat" : false, "labels" : false });
                    var pairs = [];
                    for (var p in parts) pairs = append(pairs, [p[0], p[1], base]);
                    line = line ~ "\n" ~ clashText(context, cid + "x", pairs);
                    opDeleteBodies(context, cid + "d", { "entities" : qAllModifiableSolidBodies() });
                }
                catch (e) { bad = true;  line = line ~ "THROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
                var ke = "";  try silent { ke = getVariable(context, "gbgKitErr"); }
                line = line ~ " | warn [" ~ warnings(context) ~ "] | kitErr [" ~ ke ~ "]";
                println(line);
                sum = sum ~ "\n" ~ (bad ? "X " : "ok ") ~ line;                // full lines: throwSummary is read back over REST
            }
        }
        println("SUMMARY " ~ sum);
        if (definition.throwSummary) throw regenError("SUMMARY " ~ sum);
    }, { "caseN" : -1, "throwSummary" : false });
