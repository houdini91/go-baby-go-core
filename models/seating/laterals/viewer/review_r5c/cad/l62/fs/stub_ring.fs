// r5c-pad ring_fit: buildPadShell + buildClipRing (true-offset bands, BARB 0.6 / UNDERCUT 8.4, 45 deg lead-in, 2 scoops) in isolation.
// Prints: bodies/volumes/bboxes, the cover space (groove outer wall -> ring outer face) at the flats and the corners for the NEW bands and
// for the OLD scaled-semi-axis outline (CONTROL: must read ~2.85 at the corner), the ring/shell overlap volume (must be 0).
function oldPrism(context is Context, id is Id, zc is number, ins is number, xs is number)
{
    yzPrism(context, id, padOutlineYZ(zc, ins), xs - 80, xs + 20);
}
function gapAt(context is Context, outerWall is Query, ringQ is Query, zc is number, deg is number, x is number) returns number
{
    // probe on the true-offset line 4.4 in from the outline (middle of the cover space), at angle deg (parametric) of padOffsetYZ
    const k = round(deg / 5);
    const p = padOffsetYZ(zc, (GROOVE[0] + RING[0]) / 2)[k];
    const q = v3(x, p[0], p[1]);
    const d0 = evDistance(context, { "side0" : q, "side1" : outerWall }).distance / millimeter;
    const d1 = evDistance(context, { "side0" : q, "side1" : ringQ }).distance / millimeter;
    return d0 + d1;
}
annotation { "Feature Type Name" : "GbG stub pad ring fit" }
export const gbgStubRingFit = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Pad centre z" } isReal(definition.zcMm, { (unitless) : [100, 230, 400] } as RealBoundSpec); }
    {
        const zc = definition.zcMm;  const xs = XS;
        const sh = buildPadShell(context, id + "pad", xs, zc);
        const rg = buildClipRing(context, id + "ring", xs, zc);
        const br = evBox3d(context, { "topology" : rg, "tight" : true });
        var out = "STUB ringfit shell n=" ~ size(evaluateQuery(context, sh)) ~ " vol=" ~ roundToPrecision(evVolume(context, { "entities" : sh }) / millimeter ^ 3, 0)
            ~ " ring n=" ~ size(evaluateQuery(context, rg)) ~ " vol=" ~ roundToPrecision(evVolume(context, { "entities" : rg }) / millimeter ^ 3, 1)
            ~ " ringbox " ~ toString(br.minCorner / millimeter) ~ toString(br.maxCorner / millimeter)
            ~ " ringEdges=" ~ size(evaluateQuery(context, qOwnedByBody(rg, EntityType.EDGE)));
        // the groove's OUTER wall: the shell material outward of the groove = outline prism minus the inset-GROOVE[0] prism (new) / (old)
        yzPrism(context, id + "w0", padOutlineYZ(zc, 0), xs - 80, xs + 20);
        yzPrism(context, id + "w1", padOffsetYZ(zc, GROOVE[0]), xs - 80, xs + 20);
        opBoolean(context, id + "wn", { "tools" : solids(context, id + "w1"), "targets" : solids(context, id + "w0"), "operationType" : BooleanOperationType.SUBTRACTION });
        yzPrism(context, id + "v0", padOutlineYZ(zc, 0), xs - 80, xs + 20);
        oldPrism(context, id + "v1", zc, GROOVE[0], xs);
        opBoolean(context, id + "vn", { "tools" : solids(context, id + "v1"), "targets" : solids(context, id + "v0"), "operationType" : BooleanOperationType.SUBTRACTION });
        oldPrism(context, id + "ro", zc, RING[0], xs);                    // OLD ring outer face (solid inside it)
        for (var deg in [0, 45, 90, 30, 60])
        {
            // x for the probe: the shell's back face at this point's y, minus 1
            const p = padOffsetYZ(zc, 4.4)[round(deg / 5)];
            const xp = shellXi(p[0], xs) + SHELL_T - 1.0;
            out = out ~ " | a" ~ deg ~ " NEW " ~ roundToPrecision(gapAt(context, solids(context, id + "w0"), rg, zc, deg, xp), 2)
                  ~ " OLD(ctl) " ~ roundToPrecision(gapAt(context, solids(context, id + "v0"), solids(context, id + "ro"), zc, deg, xp), 2);
        }
        // ring vs shell overlap (must be 0): intersect (destroys both; last step)
        var ov = "none";
        try silent
        {
            opBoolean(context, id + "ix", { "tools" : qUnion([sh, rg]), "operationType" : BooleanOperationType.INTERSECTION });
            ov = toString(roundToPrecision(evVolume(context, { "entities" : qUnion([solids(context, id + "pad"), solids(context, id + "ring")]) }) / millimeter ^ 3, 3));
        }
        println(out ~ " | overlap_mm3=" ~ ov);
    }, { "zcMm" : 230 });

