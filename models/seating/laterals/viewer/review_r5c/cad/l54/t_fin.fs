FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");

// ---------------- chair / wing-tip frame (v1.1) ----------------
export const P0 = [131.3, 80.7];  export const AXH = [0.79577626, 0.60559074];  export const TH = [-0.6083053, 0.79370313];
export const D_SHIFT = 2.0;
export const Z0 = 227.8;  export const SHEAR = [0.8 / 32.9, 2.7 / 32.9];  export const ZREF = 244.25;
export const LD = 0.0565;  export const LT = 0.069;  export const ZC = 227.0;        // blade lean (measured on the original wing, gen_r5.py)

// ---------------- small helpers ----------------
export function v3(x, y, z) returns Vector { return vector(x, y, z) * millimeter; }
export function r1(x) returns number { return roundToPrecision(x, 1); }
export function solids(context is Context, of is Id) returns Query { return qBodyType(qCreatedBy(of, EntityType.BODY), BodyType.SOLID); }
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
// wing-tip frame point (mm vector)
export function Q(d is number, t is number, z is number) returns Vector
{
    const dd = d + D_SHIFT;
    return vector(P0[0] + dd * AXH[0] + t * TH[0] + (ZREF - Z0) * SHEAR[0], P0[1] + dd * AXH[1] + t * TH[1] + (ZREF - Z0) * SHEAR[1], z);
}
export function dirD() returns Vector { return normalize(vector(AXH[0], AXH[1], 0)); }
export function dirT() returns Vector { return normalize(vector(TH[0], TH[1], 0)); }
export function leanV() returns Vector { return vector(LD * AXH[0] + LT * TH[0], LD * AXH[1] + LT * TH[1], 0); }
// S -> F shear (about z = ZC) as a world transform
export function shearS() returns Transform
{
    const l = leanV();
    return transform(matrix([[1, 0, l[0]], [0, 1, l[1]], [0, 0, 1]]), vector(-ZC * l[0], -ZC * l[1], 0) * millimeter);
}
// world point (mm vector) -> [d', t', z] in S
export function toS(p is Vector) returns array
{
    const bx = P0[0] + D_SHIFT * AXH[0] + (ZREF - Z0) * SHEAR[0];  const by = P0[1] + D_SHIFT * AXH[1] + (ZREF - Z0) * SHEAR[1];
    const rx = p[0] - bx;  const ry = p[1] - by;
    const det = AXH[0] * TH[1] - TH[0] * AXH[1];
    const d = (rx * TH[1] - TH[0] * ry) / det;  const t = (AXH[0] * ry - rx * AXH[1]) / det;
    return [d - LD * (p[2] - ZC), t - LT * (p[2] - ZC), p[2]];
}
// box in the wing-tip frame (unsheared)
export function tipBox(context is Context, id is Id, d0, d1, t0, t1, z0, z1)
{
    fCuboid(context, id + "b", { "corner1" : v3(0, 0, 0), "corner2" : v3(d1 - d0, t1 - t0, z1 - z0) });
    const o = Q(d0, t0, z0);
    const xf = transform(v3(o[0], o[1], o[2])) * toWorld(coordSystem(vector(0, 0, 0) * meter, dirD(), vector(0, 0, 1)));
    opTransform(context, id + "x", { "bodies" : qCreatedBy(id + "b", EntityType.BODY), "transform" : xf });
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
// round edges with the largest radius from rs that works: all at once, then edge by edge (longest first); every edge that
// cannot take rs[last] is reported with its S-frame position (never skipped silently). Returns the smallest radius used or 0.
export function roundEdgesR(context is Context, id is Id, edges is array, what is string, sx is number, rs is array) returns number
{
    const r0 = rs[0];
    if (attempt(context, id + "a", function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(edges), "radius" : r0 * millimeter }); }))
        return r0;
    var byLen = [];
    for (var e in edges) { var l = 0;  try { l = evLength(context, { "entities" : e }) / millimeter; } catch (err) { guardFail(context, "evLength (roundEdgesR)" ~ " " ~ toString(err), e); }  byLen = append(byLen, { "e" : e, "l" : l }); }
    byLen = sort(byLen, function(a, b) { return b.l - a.l; });
    var minR = 99;  var failed = 0;  var k = 0;  var where = "";  var stale = 0;
    for (var m in byLen)
    {
        k += 1;
        const e = m.e;
        if (size(evaluateQuery(context, e)) == 0) { stale += 1;  continue; }   // lane 16: consumed by an earlier fillet or re-created: counted, re-checked by the caller
        var q = [0, 0, 0];
        try { const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  q = toS(vector(sx * o[0], o[1], o[2])); } catch (err) { guardFail(context, "edge midpoint (roundEdgesR report)" ~ " " ~ toString(err), e); }   // lane 27: diagnostics never fail the build
        var got = 0;
        for (var rr in rs)
            if (got == 0 && attempt(context, id + ("e" ~ k ~ "_" ~ round(rr * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : e, "radius" : rr * millimeter, "tangentPropagation" : true }); }))
                got = rr;
        if (got > 0 && got < rs[0]) { var pv = "";  try silent { pv = getVariable(context, "gbgLowR"); }  setVariable(context, "gbgLowR", pv ~ what ~ " R" ~ got ~ " at d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(m.l) ~ "; "); }   // lane 29
        if (got == 0) { failed += 1;  var dh = -1;  try { dh = edgeDihedral(context, e); } catch (err) { guardFail(context, "dihedral (roundEdgesR report)" ~ " " ~ toString(err), e); }  where = where ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(m.l) ~ " dihedral " ~ r1(dh) ~ ")"; } else minR = min(minR, got);
    }
    if (failed > 0) { var lp = "";  try silent { lp = getVariable(context, "gbgLip") ~ "; " ~ getVariable(context, "gbgPins"); }  warn(context, what ~ ": " ~ failed ~ " of " ~ size(edges) ~ " edges could not take R" ~ rs[size(rs) - 1] ~ ":" ~ where ~ " [" ~ lp ~ "]"); }
    else if (minR < rs[0] || stale > 0) { var pv = "";  try silent { pv = getVariable(context, "gbgSeams"); }  setVariable(context, "gbgSeams", pv ~ what ~ ": R" ~ (minR == 99 ? 0 : minR) ~ ".." ~ rs[0] ~ " on " ~ (size(edges) - stale - failed) ~ " edges, " ~ stale ~ " stale (not attempted here); "); }
    return failed > 0 ? 0 : minR;
}
// lane 47: COL_DL removed (the spline loft carries the collar to the wing outline)
// lane 46: COL_ROLL (lane 37 roll cutters R4.5) removed: the loft carries the roll (COL_DL)
// lane 47 (D-sp-021/022, audit #1 #2 #7 #8): the collar is ONE smooth loft of closed-spline sections (COL_N points of a rounded
// polygon, uniform arc length, every section starting on its parent side at mid-height), so no section seams / facet lines run
// down the collar. Its rear stations COL_OUT_T = the wing's leading-face outline (concepts/S dims.json collar_rear_outline_proposed,
// the ps1d wing section at t' -13.5; clipped at z 204.5 like the approved mock-up; the parent side pushed out to d' 26.5 so the
// skin plane x SKIN_X makes the parent face to the seam). [d', z, corner R], counter-clockwise from the child-bottom corner.
// COL_DL (the lane 41 rear roll) is removed (lane 47).
export const COL_N = 96;
export const COL_OUT = [[-6.7, 204.5, 2.5], [14.9, 204.5, 4.0], [26.5, 212.5, 2.0], [26.5, 306.7, 2.0], [8.3, 333.6, 3.0], [-7.05, 328.8, 3.0]];
export const COL_OUT_T = [-13.0];   // lane 47 MCP A: two equal stations (-14 / -12.5) met the rear face at 54 deg (seam R1.5 failed): ONE station 1.2 behind the seam with the loft's end tangent along t' (COL_END_MAG), so the side runs into the seam parallel to the wing's sides
export const COL_END_MAG = 1.0;  export const COL_START_MAG = 0.0;   // lane 47: fs47c tried a start tangent 0.5 along +t' (nose cap edges then took R1.5) but the long skin x roof edge (t' -42..-14, z ~306) fell from R1.5 to R0.5: OFF (0 = no start condition)
// lane 47 (S3 + lead): the collar's child half holds the wing outline straight forward from the seam to COL_EXT_T (one parameter),
// child face on the D3b tip-tangent plane d' = COL_D3B[0] + COL_D3B[1] z (+ COL_D3B_IN inside it), tapering to the seam outline
// (COL_OUT, child d' ~ -6.06 - 0.00305 z) over the last stations; in front of COL_EXT_T the loft blends into the nose / arm.
export const COL_BLEND = [[-37.0, 0.45], [-35.0, 0.8], [-34.0, 0.95]];  export const COL_BLEND_C = [5.0, 245.0];   // MCP D: rect -38.5 -> hold -33 gave LOFT_INVALID: 2 blend stations = the hold outline scaled s about COL_BLEND_C (the -38.5 rect dropped)
// l52d E (child-side knife edge, stl_l51 t' -35..-37 d' -2..-5 z 277-307, 128 mm): 0.8 at -35 -> 1.0 at -33 bent the loft's iso-curves
// back ~1.7 mm in t' (a fold the collar rounds could not take, l52d/E/loftemu.py chord). The -34 station 0.95 = the l51 surface there (0.957),
// so the look holds; emulated folds 0 for LO and HI (chord / centripetal / uniform). -37 / -35 stay the COL_START_T stations.
export const COL_EXT_T = -33.0;  export const COL_HOLD_TS = [-33.0, -28.0, -23.0, -18.0];  export const COL_D3B = [-6.53, -0.00323];  export const COL_D3B_IN = 0.05;

// lane 27 (lead / owner rule 'no silent fallbacks'): an edge whose evaluation throws is never skipped quietly: a named WARNING
// with its world location (or 'no box' when even the box fails), listed in the feature message.
export function guardFail(context is Context, what is string, e)
{
    var at = "no box";
    try silent { const bb = evBox3d(context, { "topology" : e });  const m = (bb.minCorner + bb.maxCorner) / 2 / millimeter;  at = "world " ~ r1(m[0]) ~ "," ~ r1(m[1]) ~ "," ~ r1(m[2]); }
    var l = "?";  try silent { l = r1(evLength(context, { "entities" : e }) / millimeter); }                 // lane 28: + length and face count (diagnosis)
    var nf = "?";  try silent { nf = size(evaluateQuery(context, qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE))); }
    warn(context, "GUARD " ~ what ~ ": edge evaluation failed at " ~ at ~ " (L " ~ l ~ ", " ~ nf ~ " faces)");
}
// lane 47: a blend station = the hold outline scaled s about COL_BLEND_C (corner radii scaled, >= 1.5)
export function colBlend(s is number) returns array { return colBlendC(s, COL_BLEND_C); }
export function colBlendC(s is number, c is array) returns array
{
    var k = [];
    for (var p in colHold()) k = append(k, [c[0] + (p[0] - c[0]) * s, c[1] + (p[1] - c[1]) * s, max(1.5, p[2] * s)]);
    return k;
}
// lane 47 (S3): the hold outline = COL_OUT with its child side on the D3b plane line (+ COL_D3B_IN)
export function colHold() returns array
{
    var k = [];
    for (var j = 0; j < size(COL_OUT); j += 1)
    {
        const p = COL_OUT[j];
        k = append(k, (j == 0 || j == size(COL_OUT) - 1) ? [COL_D3B[0] + COL_D3B[1] * p[1] + COL_D3B_IN, p[1], p[2]] : p);
    }
    return k;
}
// lane 47: COL_N points [d', z] round a rounded polygon (corners [d, z, r], counter-clockwise), uniform in arc length, starting where
// the path crosses z = mid-height on its +d' (parent) side
export function rpolyPts(cs is array, n is number) returns array
{
    const m = size(cs);
    var segs = [];   // [kind 0 line / 1 arc, length, a, b | centre, r, a0, a1]
    var t1s = [];  var t2s = [];  var cen = [];  var rad = [];  var ang = [];
    for (var i = 0; i < m; i += 1)
    {
        const p = vector(cs[i][0], cs[i][1]);  const pa = vector(cs[(i + m - 1) % m][0], cs[(i + m - 1) % m][1]);  const pb = vector(cs[(i + 1) % m][0], cs[(i + 1) % m][1]);
        const u1 = normalize(pa - p);  const u2 = normalize(pb - p);
        const th = acos(max(-1, min(1, dot(u1, u2)))) / 2;               // half the corner angle (radian value)
        const r = cs[i][2];  const L = r / tan(th);
        t1s = append(t1s, p + u1 * L);  t2s = append(t2s, p + u2 * L);
        const cc = p + normalize(u1 + u2) * (r / sin(th));  cen = append(cen, cc);  rad = append(rad, r);
        const a0 = atan2((p + u1 * L - cc)[1], (p + u1 * L - cc)[0]);  var a1 = atan2((p + u2 * L - cc)[1], (p + u2 * L - cc)[0]);
        var da = (a1 - a0) / radian;  while (da < 0) da += 2 * PI;  while (da > 2 * PI) da -= 2 * PI;   // counter-clockwise turn
        ang = append(ang, [a0 / radian, da]);
    }
    for (var i = 0; i < m; i += 1)
    {
        segs = append(segs, { "arc" : true, "c" : cen[i], "r" : rad[i], "a0" : ang[i][0], "da" : ang[i][1], "L" : rad[i] * ang[i][1] });
        const a = t2s[i];  const b = t1s[(i + 1) % m];
        if (dot(b - a, vector(cs[(i + 1) % m][0] - cs[i][0], cs[(i + 1) % m][1] - cs[i][1])) < 0) throw regenError("collar section: corner radii overlap on edge " ~ i);
        segs = append(segs, { "arc" : false, "a" : a, "b" : b, "L" : norm(b - a) });
    }
    var tot = 0;  for (var g in segs) tot += g.L;
    var zmin = 1e9;  var zmax = -1e9;  for (var p in cs) { zmin = min(zmin, p[1]);  zmax = max(zmax, p[1]); }
    const zm = (zmin + zmax) / 2;
    // start: the first line segment going UP across zm (the parent side, counter-clockwise)
    var s0 = undefined;  var acc = 0;
    for (var g in segs)
    {
        if (s0 == undefined && !g.arc && g.a[1] <= zm && g.b[1] > zm) s0 = acc + g.L * (zm - g.a[1]) / (g.b[1] - g.a[1]);
        acc += g.L;
    }
    if (s0 == undefined) throw regenError("collar section: no parent side crosses mid-height z " ~ zm);
    var out = [];
    for (var k = 0; k < n; k += 1)
    {
        var sv = s0 + tot * k / n;  if (sv >= tot) sv -= tot;
        var j = 0;  while (j < size(segs) - 1 && sv > segs[j].L) { sv -= segs[j].L;  j += 1; }
        const g = segs[j];  const f = g.L > 1e-9 ? sv / g.L : 0;
        if (g.arc) { const a = (g.a0 + g.da * f) * radian;  out = append(out, [g.c[0] + g.r * cos(a), g.c[1] + g.r * sin(a)]); }
        else out = append(out, [g.a[0] + (g.b[0] - g.a[0]) * f, g.a[1] + (g.b[1] - g.a[1]) * f]);
    }
    return out;
}

// ---- stub test feature (stub_fin.fs) ----
// l54: MCP stub for the E residual fin (LO collar front, S d' -1.5 t' -37 z 284). Per variant: collar loft (stations as given) ->
// shearS -> collar round (all convex edges, R3/2.5/2/1.5 = the build's ceC radii) -> round 2 (convex >= 10 deg, R1.5/1.0) ->
// list the edges left >= 10 deg in the fin box (S d' -5..2, t' -38.5..-33.5, z 278..292) and the whole body.
annotation { "Feature Type Name" : "GbG stub l54 fin" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        const cases = [
            { "nm" : "A LO now", "bl" : [[-37.0, 0.45], [-35.0, 0.8], [-34.0, 0.95]], "sm" : 0, "trim" : 0 },
            { "nm" : "B LO +st -36 0.64", "bl" : [[-37.0, 0.45], [-36.0, 0.64], [-35.0, 0.8], [-34.0, 0.95]], "sm" : 0, "trim" : 0 },
            { "nm" : "C LO start tangent 0.3", "bl" : [[-37.0, 0.45], [-35.0, 0.8], [-34.0, 0.95]], "sm" : 0.3, "trim" : 0 },
            { "nm" : "D LO front trim t' -36.6", "bl" : [[-37.0, 0.45], [-35.0, 0.8], [-34.0, 0.95]], "sm" : 0, "trim" : -36.6 },
            { "nm" : "E HI now (ctl)", "bl" : [[-35.0, 0.8], [-34.0, 0.95]], "sm" : 0, "trim" : 0 } ];
        for (var k = 0; k < size(cases); k += 1)
        {
            if (definition.caseN >= 0 && definition.caseN != k) continue;
            const c = cases[k];  const L = id + ("v" ~ k);
            var res = "";
            try
            {
                setVariable(context, "gbgLowR", "");
                var st = [];
                for (var b in c.bl) st = append(st, { "t" : b[0], "cs" : colBlend(b[1]) });
                for (var t in COL_HOLD_TS) st = append(st, { "t" : t, "cs" : colHold() });
                for (var t in COL_OUT_T) st = append(st, { "t" : t, "cs" : COL_OUT });
                colLoftM(context, L + "col", st, c.sm);
                opTransform(context, L + "sh", { "bodies" : solids(context, L + "col"), "transform" : shearS() });
                if (c.trim != 0)
                {
                    tipBox(context, L + "tb", -40.0, 40.0, -60.0, c.trim, 150.0, 360.0);
                    opTransform(context, L + "tbs", { "bodies" : qCreatedBy(L + "tb" + "b", EntityType.BODY), "transform" : shearS() });
                    opBoolean(context, L + "tbc", { "tools" : qCreatedBy(L + "tb" + "b", EntityType.BODY), "targets" : solids(context, L + "col"), "operationType" : BooleanOperationType.SUBTRACTION });
                }
                const body = solids(context, L + "col");
                const n0 = size(evaluateQuery(context, body));
                const pre = finEdges(context, body);
                var cv = [];  for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE))) if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX) cv = append(cv, e);
                const r1v = roundEdgesR(context, L + "cr", cv, "collar round", 1, [3.0, 2.5, 2.0, 1.5]);
                var p2 = [];  for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE))) if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX && edgeDihedral(context, e) >= 10) p2 = append(p2, e);
                const r2v = size(p2) > 0 ? roundEdgesR(context, L + "cr2", p2, "round 2", 1, [1.5, 1.0]) : -1;
                const post = finEdges(context, body);
                var lowR = "";  try silent { lowR = getVariable(context, "gbgLowR"); }
                res = "solids " ~ n0 ~ " | pre: " ~ pre ~ " | round1 R" ~ r1v ~ " on " ~ size(cv) ~ " | round2 R" ~ r2v ~ " on " ~ size(p2) ~ " | POST: " ~ post ~ " | lowR " ~ lowR;
            }
            catch (e) { res = "THROW " ~ toString(e); }
            println("CASE " ~ c.nm ~ " -> " ~ res);
        }
    }, { "caseN" : -1 });
// edges >= 10 deg: count + length in the fin box, the worst 3 there (S d t z, L, dihedral), and the count on the whole body
export function finEdges(context is Context, body is Query) returns string
{
    var nb = 0;  var lb = 0;  var nall = 0;  var lst = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        var a = -1;  try { a = edgeDihedral(context, e); } catch (err) { a = -1; }
        if (a >= 0 && a < 10) continue;
        nall += 1;
        const q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter);
        if (q[0] > -5 && q[0] < 2 && q[1] > -38.5 && q[1] < -33.5 && q[2] > 278 && q[2] < 292)
        {
            const l = evLength(context, { "entities" : e }) / millimeter;
            nb += 1;  lb += l;  lst = append(lst, "(" ~ r1(q[0]) ~ " " ~ r1(q[1]) ~ " " ~ r1(q[2]) ~ " L" ~ r1(l) ~ " " ~ r1(a) ~ "deg)");
        }
    }
    return "box " ~ nb ~ " edges " ~ r1(lb) ~ " mm " ~ toString(lst) ~ "; body >=10deg " ~ nall;
}
export function colLoftM(context is Context, id is Id, st is array, sm is number)
{
    var profs = [];  var sks = [];
    for (var i = 0; i < size(st); i += 1)
    {
        const sk = newSketchOnPlane(context, id + ("s" ~ i), { "sketchPlane" : plane(Q(0, st[i].t, 0) * millimeter, -dirT(), dirD()) });
        var sp = [];
        for (var p in rpolyPts(st[i].cs, COL_N)) sp = append(sp, vector(p[0], p[1]) * millimeter);
        sp = append(sp, sp[0]);
        skFitSpline(sk, "sp", { "points" : sp });
        skSolve(sk);
        profs = append(profs, qSketchRegion(id + ("s" ~ i)));  sks = append(sks, qCreatedBy(id + ("s" ~ i), EntityType.BODY));
    }
    var di = [{ "profileIndex" : size(st) - 1, "vector" : dirT(), "magnitude" : COL_END_MAG, "tangentToPlane" : false }];
    if (sm > 0) di = append(di, { "profileIndex" : 0, "vector" : dirT(), "magnitude" : sm, "tangentToPlane" : false });
    opLoft(context, id + "loft", { "profileSubqueries" : profs, "bodyType" : ToolBodyType.SOLID, "derivativeInfo" : di });
    opDeleteBodies(context, id + "dsk", { "entities" : qUnion(sks) });
}
