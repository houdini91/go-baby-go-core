FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
// ---------------- depth piece + pad mount ----------------
export const XS = 104.0;                                               // D0: pad back x 104 (the one depth piece; width set by the foam)
export const FLARE_L = 22.0;  export const FOOT_Y = [19.0, 46.0];  export const FOOT_HZ = 24.0;  export const FOOT_R = 10.0;
export const DV = [9.0, 12.0, 2.5];                                    // dovetail rail: root width, top width (z), height
export const DV_CL = 0.15;  export const DV_FRONT = 22.0;                     // groove clearance per side; groove closed in front of y 22 (the stop)
export const PS_Y = 32.5;  export const SNAP_Y = [44.3, 45.8];  export const SNAP_H = 0.4;     // pad screw y; rail snap bump (y, height) into a groove-floor notch                                              // pad screw y (foot centre)
// ---------------- pad ----------------
export const PAD_Y0 = -27.0;  export const PAD_Y1 = 55.0;  export const PAD_H = 80.0;  export const SHELL_T = 4.5;
export const A_REF = 85.0;  export const B_REF = 88.0;  export const YC_REF = 34.0;  export const WRAP = 0.7;  export const SE_P = 4.0;
export const GROOVE = [3.2, 7.6];  export const GROOVE_D = 2.5;               // cover groove in the back face (3 mm neoprene, one layer, squeezed to 2.4)
export const RING = [5.6, 7.6, 2.1];  export const BARB = 0.6;  export const UNDERCUT = 8.4;  // ring band, snap barb into an undercut to 8.4
// r5c-pad (2026-12-01, padding lane, ring_fit/): BARB 0.4 -> 0.6 (after ~0.2 print rounding per edge a 0.4 barb has no flat retention
// face left and can cam out at ~2-6 N; 0.6 keeps 0.2 flat = self-locking, pull-off then set by the lip: >= 40 N for any grip >= 2 mm,
// ESTIMATE), UNDERCUT 8.0 -> 8.4 (0.2 tip clearance; was 0), barb lead-in 45 deg x BARB_LEAD (was square: jams on the wall edge),
// 2 tool scoops in the ring's inner top edge (RING_SCOOP; release = twist a small flat screwdriver there, walk it round), and every
// band is a TRUE parallel offset of the outline (padOffsetYZ): the old scaled semi-axes left the cover 2.85 at the corners (5 % squeeze,
// no grip; stl_l61 section 2.7-2.9) vs 2.4 on the flats.
export const BARB_LEAD = 0.6;  export const RING_SCOOP = [2.0, 1.0, 6.0];     // barb lead-in chamfer (45 deg); scoop r, depth into the ring at the wall, length
// ---------------- fits (P1S / PETG) ----------------
export const CL = 0.2;  export const M5_CLEAR = 5.5;  export const M5_NUT_AF = 8.0;  export const NUT_RIB = 0.15;  export const M5_NUT_P = 5.1;  export const CSK_M5_R = 5.3;

// ---------------- small helpers ----------------
export function v3(x, y, z) returns Vector { return vector(x, y, z) * millimeter; }
export function sgn(x) returns number { return x < 0 ? -1 : 1; }
export function linspace(a is number, b is number, n is number) returns array
{
    var o = [];
    for (var i = 0; i < n; i += 1) o = append(o, n == 1 ? a : a + (b - a) * i / (n - 1));
    return o;
}
export function r1(x) returns number { return roundToPrecision(x, 1); }
export function solids(context is Context, of is Id) returns Query { return qBodyType(qCreatedBy(of, EntityType.BODY), BodyType.SOLID); }
export function one(context is Context, q is Query, what is string) returns Query
{
    const b = evaluateQuery(context, qBodyType(q, BodyType.SOLID));
    if (size(b) != 1) throw regenError(what ~ ": expected 1 solid, found " ~ size(b));
    return b[0];
}
export function warn(context is Context, what is string)
{
    var prev = "";
    try silent { prev = getVariable(context, "gbgSkipped"); if (prev != "") prev = prev ~ "; "; }
    setVariable(context, "gbgSkipped", prev ~ what);
}
export function attempt(context is Context, id is Id, fn is function) returns boolean
{
    var ok = false;
    startFeature(context, id);
    try silent { fn(id); ok = getFeatureError(context, id) == undefined; }
    if (ok) { endFeature(context, id); return true; }
    abortFeature(context, id);
    return false;
}
export function cylAx(context is Context, id is Id, p0 is Vector, p1 is Vector, r is number)
{
    fCylinder(context, id, { "bottomCenter" : p0 * millimeter, "topCenter" : p1 * millimeter, "radius" : r * millimeter });
}
// (x, y) polygon extruded over world z
export function xyPrism(context is Context, id is Id, pts is array, z0 is number, z1 is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(v3(0, 0, z0), vector(0, 0, 1), vector(1, 0, 0)) });
    for (var i = 0; i < size(pts); i += 1)
        skLineSegment(sk, "l" ~ i, { "start" : vector(pts[i][0], pts[i][1]) * millimeter, "end" : vector(pts[(i + 1) % size(pts)][0], pts[(i + 1) % size(pts)][1]) * millimeter });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : vector(0, 0, 1), "endBound" : BoundingType.BLIND, "endDepth" : (z1 - z0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
// target := target ∩ other (by subtraction, so the target keeps its identity); `other` is deleted
export function intersectInto(context is Context, id is Id, target is Query, other is Query)
{
    opPattern(context, id + "c", { "entities" : target, "transforms" : [identityTransform()], "instanceNames" : ["c"] });
    opBoolean(context, id + "a", { "tools" : other, "targets" : qCreatedBy(id + "c", EntityType.BODY), "operationType" : BooleanOperationType.SUBTRACTION });
    // lane 30: lane 29's silent skip replaced by named outcomes. Copy consumed = the target lies wholly inside `other` (nothing to trim:
    // recorded); target consumed = the intersection came out EMPTY (L-HI jog rib, lane 29: the kernel returned an empty intersection
    // of two overlapping solids) -> a named error, never a dead query handed to the next boolean.
    if (size(evaluateQuery(context, qCreatedBy(id + "c", EntityType.BODY))) == 0)
        warn(context, "intersectInto " ~ toString(id) ~ ": the target lies wholly inside the trim body (nothing trimmed)");
    else
        opBoolean(context, id + "b", { "tools" : qCreatedBy(id + "c", EntityType.BODY), "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION });
    if (size(evaluateQuery(context, qBodyType(target, BodyType.SOLID))) == 0) throw regenError("intersectInto " ~ toString(id) ~ ": the intersection is EMPTY");
}
export function bboxStr(context is Context, q is Query) returns string
{
    const bb = evBox3d(context, { "topology" : q });
    return "[" ~ r1(bb.minCorner[0] / millimeter) ~ "," ~ r1(bb.minCorner[1] / millimeter) ~ "," ~ r1(bb.minCorner[2] / millimeter) ~ " .. " ~ r1(bb.maxCorner[0] / millimeter) ~ "," ~ r1(bb.maxCorner[1] / millimeter) ~ "," ~ r1(bb.maxCorner[2] / millimeter) ~ "]";
}
// largest angle (deg) between the two faces' normals along an edge (5 samples): < 10 = a seam, not an edge
export function edgeDihedral(context is Context, e is Query) returns number
{
    const fs = evaluateQuery(context, qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE));
    if (size(fs) != 2) return 180;
    var mx = 0;
    for (var u in [0.1, 0.3, 0.5, 0.7, 0.9])
    {
        const p = evEdgeTangentLine(context, { "edge" : e, "parameter" : u }).origin;
        var n = [];
        for (var f in fs)
        {
            const d = evDistance(context, { "side0" : f, "side1" : p });
            n = append(n, evFaceTangentPlane(context, { "face" : f, "parameter" : d.sides[0].parameter }).normal);
        }
        mx = max(mx, acos(max(-1, min(1, dot(n[0], n[1])))) / degree);
    }
    return mx;
}

// =============================================== PAD (shell, ring, foam, cover) ===============================================
export function shellXi(y is number, xs is number) returns number
{
    const ex = A_REF * max(1 - abs((y - YC_REF) / B_REF) ^ 3, 0) ^ (1 / 3);
    return xs - SHELL_T - WRAP * (A_REF - ex);
}
export function padOutlineYZ(zc is number, ins is number) returns array
{
    var o = [];
    const ym = (PAD_Y0 + PAD_Y1) / 2;  const hy = (PAD_Y1 - PAD_Y0) / 2 - ins;  const hz = PAD_H / 2 - ins;
    for (var k = 0; k < 72; k += 1)
    {
        const a = 2 * PI * k / 72;
        const c = cos(a * radian);  const s = sin(a * radian);
        o = append(o, [ym + hy * sgn(c) * abs(c) ^ (2 / SE_P), zc + hz * sgn(s) * abs(s) ^ (2 / SE_P)]);
    }
    return o;
}
// TRUE inward parallel offset d of padOutlineYZ(zc, 0) (normal of |y/hy|^n + |z/hz|^n = 1); min outline radius 16.05 > 8.4, no cusps
export function padOffsetYZ(zc is number, d is number) returns array
{
    var o = [];
    const ym = (PAD_Y0 + PAD_Y1) / 2;  const hy = (PAD_Y1 - PAD_Y0) / 2;  const hz = PAD_H / 2;
    for (var k = 0; k < 72; k += 1)
    {
        const a = 2 * PI * k / 72;
        const c = cos(a * radian);  const s = sin(a * radian);
        const py = hy * sgn(c) * abs(c) ^ (2 / SE_P);  const pz = hz * sgn(s) * abs(s) ^ (2 / SE_P);
        const gy = sgn(py) * abs(py / hy) ^ (SE_P - 1) / hy;  const gz = sgn(pz) * abs(pz / hz) ^ (SE_P - 1) / hz;
        const g = sqrt(gy * gy + gz * gz);
        o = append(o, [ym + py - d * gy / g, zc + pz - d * gz / g]);
    }
    return o;
}
export function yzPrism(context is Context, id is Id, pts is array, x0 is number, x1 is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(v3(x0, 0, 0), vector(1, 0, 0), vector(0, 1, 0)) });
    var p = [];
    for (var q in pts) p = append(p, vector(q[0], q[1]) * millimeter);
    p = append(p, p[0]);
    skFitSpline(sk, "s", { "points" : p });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : vector(1, 0, 0), "endBound" : BoundingType.BLIND, "endDepth" : (x1 - x0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
export function planStrip(context is Context, id is Id, xs is number, a is number, b is number, z0 is number, z1 is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(v3(0, 0, z0), vector(0, 0, 1), vector(1, 0, 0)) });
    var pa = [];  var pb = [];
    for (var y in linspace(PAD_Y0 - 4, PAD_Y1 + 4, 15)) { pa = append(pa, vector(shellXi(y, xs) + a, y) * millimeter);  pb = append(pb, vector(shellXi(y, xs) + b, y) * millimeter); }
    skFitSpline(sk, "sa", { "points" : pa });
    skFitSpline(sk, "sb", { "points" : pb });
    skLineSegment(sk, "e0", { "start" : pa[0], "end" : pb[0] });
    skLineSegment(sk, "e1", { "start" : pa[size(pa) - 1], "end" : pb[size(pb) - 1] });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : vector(0, 0, 1), "endBound" : BoundingType.BLIND, "endDepth" : (z1 - z0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
// band between outline insets i0 < i1, x between shell-relative a..b (a ring in the back face)
export function band(context is Context, id is Id, xs is number, zc is number, i0 is number, i1 is number, a is number, b is number)
{
    planStrip(context, id + "s", xs, a, b, zc - PAD_H / 2 - 2, zc + PAD_H / 2 + 2);
    yzPrism(context, id + "o", padOffsetYZ(zc, i0), xs - 80, xs + 20);
    yzPrism(context, id + "i", padOffsetYZ(zc, i1), xs - 80, xs + 20);
    opBoolean(context, id + "r", { "tools" : solids(context, id + "i"), "targets" : solids(context, id + "o"), "operationType" : BooleanOperationType.SUBTRACTION });
    intersectInto(context, id + "x", solids(context, id + "o"), solids(context, id + "s"));
}
// dovetail rail along y (male) on the pad back at height zr; length y0..y1; x from xb (sunk 0.5) outward
export function dovetail(context is Context, id is Id, xb is number, zr is number, y0 is number, y1 is number, wr is number, wt is number, h is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(v3(0, y0, 0), vector(0, 1, 0), vector(1, 0, 0)) });
    const pts = [[xb - 0.6, zr - wr / 2], [xb, zr - wr / 2], [xb + h, zr - wt / 2], [xb + h, zr + wt / 2], [xb, zr + wr / 2], [xb - 0.6, zr + wr / 2]];
    for (var i = 0; i < size(pts); i += 1)
    {
        const a = pts[i];  const b = pts[(i + 1) % size(pts)];
        skLineSegment(sk, "l" ~ i, { "start" : vector(a[0], -a[1]) * millimeter, "end" : vector(b[0], -b[1]) * millimeter });
    }
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : vector(0, 1, 0), "endBound" : BoundingType.BLIND, "endDepth" : (y1 - y0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
// pad shell around zc (untilted): plain curved plate, cover groove with the snap undercut, one dovetail rail with the pad screw
export function buildPadShell(context is Context, id is Id, xs is number, zc is number) returns Query
{
    planStrip(context, id + "st", xs, 0, SHELL_T, zc - PAD_H / 2 - 2, zc + PAD_H / 2 + 2);
    yzPrism(context, id + "ol", padOutlineYZ(zc, 0), xs - 80, xs + 20);
    intersectInto(context, id + "x", solids(context, id + "ol"), solids(context, id + "st"));
    const plate = one(context, solids(context, id + "ol"), "pad plate");
    const xb = shellXi(PS_Y, xs) + SHELL_T;
    dovetail(context, id + "dv", xb, zc, DV_FRONT + 0.3, FOOT_Y[1], DV[0], DV[1], DV[2]);
    // snap bump on the rail top (30 deg ramp toward the open back of the groove, 60 deg on the stop side)
    xyPrism(context, id + "bp", [[xb + DV[2] - 0.05, SNAP_Y[0] - SNAP_H * 1.7], [xb + DV[2] + SNAP_H, SNAP_Y[0]], [xb + DV[2] + SNAP_H, SNAP_Y[1] - 0.3], [xb + DV[2] - 0.05, SNAP_Y[1]]], zc - 3.0, zc + 3.0);
    opBoolean(context, id + "u", { "tools" : qUnion([solids(context, id + "ol"), solids(context, id + "dv"), solids(context, id + "bp")]), "operationType" : BooleanOperationType.UNION });
    one(context, qUnion([solids(context, id + "ol"), solids(context, id + "dv"), solids(context, id + "bp")]), "pad shell");
    const body = qBodyType(qUnion([qCreatedBy(id + "ol", EntityType.BODY), qCreatedBy(id + "dv", EntityType.BODY), qCreatedBy(id + "bp", EntityType.BODY)]), BodyType.SOLID);
    const K = id + "cut";
    band(context, K + "g", xs, zc, GROOVE[0], GROOVE[1], SHELL_T - GROOVE_D, SHELL_T + 1);
    band(context, K + "u", xs, zc, RING[1] - 0.2, UNDERCUT, SHELL_T - GROOVE_D, SHELL_T - GROOVE_D + 1.0);    // snap undercut
    // pad screw: lane 17 (owner rule): M5 x 12 DIN 7991 countersunk (the tenon screw's type) from the child side, head flush in a 90 deg
    // countersink under the foam, through the rail into the foot's nut (tip xb + 7.5 = 2.7 into the 4.0 nut; was M5 x 10 ISO 7380)
    cylAx(context, K + "ph", vector(xb - SHELL_T - 1, PS_Y, zc), vector(xb + DV[2] + 1, PS_Y, zc), M5_CLEAR / 2);
    fCone(context, K + "cb", { "bottomCenter" : v3(xb - SHELL_T + (CSK_M5_R - 2.75), PS_Y, zc), "topCenter" : v3(xb - SHELL_T - 0.05, PS_Y, zc), "bottomRadius" : 2.75 * millimeter, "topRadius" : (CSK_M5_R + 0.05) * millimeter });
    opBoolean(context, id + "cutop", { "tools" : solids(context, K), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    const pb = evaluateQuery(context, body);
    if (size(pb) != 1)
    {
        var info2 = "";
        for (var b in pb) info2 = info2 ~ " vol " ~ r1(evVolume(context, { "entities" : b }) / millimeter ^ 3) ~ " " ~ bboxStr(context, b);
        throw regenError("pad shell after cuts: " ~ size(pb) ~ " bodies:" ~ info2);
    }
    // lane 17 (D1 kit re-check): the shell's outer rim on the BACK face (outside the cover's wrap, 285 mm per pad) was a sharp
    // 90 deg edge: round it R1.5 (fallback 1.0)
    {
        var rimE = [];
        for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
        {
            if (evEdgeConvexity(context, { "edge" : e }) != EdgeConvexityType.CONVEX || edgeDihedral(context, e) < 10) continue;
            const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;
            if (o[0] < shellXi(o[1], xs) + SHELL_T - 0.3) continue;                   // back face only
            var side = false;
            for (var f in evaluateQuery(context, qIntersection([qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE), qCreatedBy(id + "ol", EntityType.FACE)])))
            {
                var nx = 1;  try silent { nx = abs(nrm(context, f, o * millimeter)[0]); }
                if (nx < 0.5) side = true;
            }
            if (side) rimE = append(rimE, e);
        }
        var rr = 0;
        for (var r0 in [1.5, 1.0])
            if (rr == 0 && size(rimE) > 0 && attempt(context, id + ("brim" ~ round(r0 * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(rimE), "radius" : r0 * millimeter }); }))
                rr = r0;
        if (size(rimE) == 0 || rr == 0) warn(context, "pad shell back rim round failed (" ~ size(rimE) ~ " edges)");
        else if (rr < 1.5) warn(context, "pad shell back rim only R" ~ rr);
    }
    // rail ends: round the free back end (front end butts on the groove's closed front)
    return body;
}
export function buildClipRing(context is Context, id is Id, xs is number, zc is number) returns Query
{
    band(context, id + "b", xs, zc, RING[0], RING[1], SHELL_T - RING[2], SHELL_T);
    band(context, id + "s", xs, zc, RING[0] + 0.6, RING[1] + BARB, SHELL_T - GROOVE_D + 0.15, SHELL_T - GROOVE_D + 0.85);   // snap barb
    opBoolean(context, id + "u", { "tools" : qUnion([solids(context, id + "b" + "o"), solids(context, id + "s" + "o")]), "operationType" : BooleanOperationType.UNION });
    const ring = one(context, qUnion([solids(context, id + "b" + "o"), solids(context, id + "s" + "o")]), "clip ring");
    // barb lead-in: 45 deg chamfer on the barb's inner bottom edge loop (the first contact with the groove's inner wall edge)
    const ym = (PAD_Y0 + PAD_Y1) / 2;
    const seed = qClosestTo(qOwnedByBody(ring, EntityType.EDGE), v3(shellXi(ym, xs) + SHELL_T - GROOVE_D + 0.15, ym, zc + PAD_H / 2 - RING[1] - BARB));
    const lead = qTangentConnectedEdges(seed);
    const ls = evaluateQuery(context, lead);
    var len = 0;
    for (var e in ls) len += evLength(context, { "entities" : e }) / millimeter;
    if (size(ls) == 0 || len < 200 || len > 300) throw regenError("clip ring: barb lead-in loop not found (" ~ size(ls) ~ " edges, L " ~ r1(len) ~ ")");
    try { opChamfer(context, id + "lead", { "entities" : lead, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : BARB_LEAD * millimeter }); }
    catch (err) { throw regenError("clip ring: barb lead-in chamfer " ~ BARB_LEAD ~ " failed: " ~ toString(err)); }
    // tool scoops (top and bottom centre: one is always low whatever the flip): a half-cylinder in the ring's inner top edge, axis on
    // the ring / wall line, RING_SCOOP[1] above the back face. Release: tip of a small flat screwdriver in, twist: the ring moves out by
    // BARB, the barb clears the undercut; walk the blade round. No grip edge for a child (flush, no undercut, 1.7 wide).
    for (var sz in [1, -1])
    {
        const zr = zc + sz * (PAD_H / 2 - RING[1]);  const xr = shellXi(ym, xs) + SHELL_T + RING_SCOOP[0] - RING_SCOOP[1];
        cylAx(context, id + ("sc" ~ (sz > 0 ? "t" : "b")), vector(xr, ym - RING_SCOOP[2] / 2, zr), vector(xr, ym + RING_SCOOP[2] / 2, zr), RING_SCOOP[0]);
    }
    opBoolean(context, id + "scc", { "tools" : qUnion([solids(context, id + "sct"), solids(context, id + "scb")]), "targets" : ring, "operationType" : BooleanOperationType.SUBTRACTION });
    return one(context, ring, "clip ring (after lead-in + scoops)");
}
export function nrm(context is Context, f is Query, p is Vector) returns Vector
{
    const d = evDistance(context, { "side0" : f, "side1" : p });
    return evFaceTangentPlane(context, { "face" : f, "parameter" : d.sides[0].parameter }).normal;
}

// ---- stub test feature (stub_ring.fs) ----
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

