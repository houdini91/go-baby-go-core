// MCP stub: CAR-READY BASE on a chair-base STAND-IN (the scratch has no chair): pan x +-92, y -90..rear plane, z 0..20 + a
// back wall to z 166 on the sheared rear plane, today's Ø6.3 holes with Ø20 counterbores at (+-CHAIR_HOLE_TODAY_X, CHAIR_HOLE_TODAY_Y)
// (round 13: today's holes are at x +-45, the new lock holes at +-RUN_X; the probe looks at +-45).
// Then chairMods + the rail/tooth coupon. println: probe report, base bbox / volume, coupon parts.
// Proves the code runs and the tool sizes; the FIT on the real base is the integration step (Derived base) + local checks.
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
            const xh = s * CHAIR_HOLE_TODAY_X;
            holes = append(holes, cylW(context, id + ("h" ~ k), vector(xh, y, -1), vector(xh, y, 21), CHAIR_HOLE_TODAY_D / 2));
            holes = append(holes, cylW(context, id + ("c" ~ k), vector(xh, y, 15), vector(xh, y, 21), 10));
            k += 1;
        }
    cutAway(context, id + "hc", b, qUnion(holes), "stand-in holes");
    return b;
}
annotation { "Feature Type Name" : "CM stub chair" }
export const cmStubChair = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Coupon too" } definition.coupon is boolean;
        annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean;
    }
    {
        setVariable(context, "cmWarn", "");  setVariable(context, "gbgKitErr", "");   // one case (smoke 8 Dec)
        var line = "";
        try
        {
            const b0 = standInBase(context, id + "sb");
            line = partLine(context, "stand-in base", b0);
            const out = chairMods(context, id + "cm", findBase(context));
            line = line ~ "\n" ~ partLine(context, "car-ready base", out.base) ~ "\n" ~ out.info;
        }
        catch (e) { line = line ~ "\nTHROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
        if (definition.coupon)
        {
            try { for (var p in railCoupon(context, id + "cp")) line = line ~ "\n" ~ partLine(context, p[0], p[1]); }
            catch (e) { line = line ~ "\nCOUPON THROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
        }
        var ke = "";  try silent { ke = getVariable(context, "gbgKitErr"); }
        line = line ~ "\nwarn [" ~ warnings(context) ~ "] | kitErr [" ~ ke ~ "]";
        println(line);
        if (definition.throwSummary) throw regenError(line);
    }, { "coupon" : true, "throwSummary" : false });
