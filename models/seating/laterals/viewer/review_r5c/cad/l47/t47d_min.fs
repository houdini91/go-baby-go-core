FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
export const P0 = [131.3, 80.7];  export const AXH = [0.79577626, 0.60559074];  export const TH = [-0.6083053, 0.79370313];
export const D_SHIFT = 2.0;
export const Z0 = 227.8;  export const SHEAR = [0.8 / 32.9, 2.7 / 32.9];  export const ZREF = 244.25;
export const LD = 0.0565;  export const LT = 0.069;  export const ZC = 227.0;
export const T_FRONT = -14.27;
export const XD = [2.5, 19.5];  export const XZ = [210.0, 300.0];  export const XT_END = 10.0;
export const XDC = 11.0;  export const XA = 8.5;  export const XZC = 255.0;
export const XCLR = 0.35;  export const LIPC = 0.25;  export const WEDGE = 1.5;  export const WEDGE_L = 6.0;
export const BOLT = [-2.0, 8.8, 12.9, 27.85, 230.5, 257.5];
export function v3(x, y, z) returns Vector { return vector(x, y, z) * millimeter; }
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
export function Q(d is number, t is number, z is number) returns Vector
{
    const dd = d + D_SHIFT;
    return vector(P0[0] + dd * AXH[0] + t * TH[0] + (ZREF - Z0) * SHEAR[0], P0[1] + dd * AXH[1] + t * TH[1] + (ZREF - Z0) * SHEAR[1], z);
}
export function dirD() returns Vector { return normalize(vector(AXH[0], AXH[1], 0)); }
export function dirT() returns Vector { return normalize(vector(TH[0], TH[1], 0)); }
export function leanV() returns Vector { return vector(LD * AXH[0] + LT * TH[0], LD * AXH[1] + LT * TH[1], 0); }
export function shearS() returns Transform
{
    const l = leanV();
    return transform(matrix([[1, 0, l[0]], [0, 1, l[1]], [0, 0, 1]]), vector(-ZC * l[0], -ZC * l[1], 0) * millimeter);
}
export function fSphereS(context is Context, id is Id, c is Vector, r is number)
{
    opSphere(context, id, { "center" : shearS() * (c * millimeter), "radius" : r * millimeter });
    if (size(evaluateQuery(context, qCreatedBy(id, EntityType.BODY))) != 1) throw regenError("Side pad X: detent sphere not built");
}
export function QS(d is number, t is number, z is number) returns Vector { return Q(d + LD * (z - ZC), t + LT * (z - ZC), z); }
export function toS(p is Vector) returns array
{
    const bx = P0[0] + D_SHIFT * AXH[0] + (ZREF - Z0) * SHEAR[0];  const by = P0[1] + D_SHIFT * AXH[1] + (ZREF - Z0) * SHEAR[1];
    const rx = p[0] - bx;  const ry = p[1] - by;
    const det = AXH[0] * TH[1] - TH[0] * AXH[1];
    const d = (rx * TH[1] - TH[0] * ry) / det;  const t = (AXH[0] * ry - rx * AXH[1]) / det;
    return [d - LD * (p[2] - ZC), t - LT * (p[2] - ZC), p[2]];
}
export function tipBox(context is Context, id is Id, d0, d1, t0, t1, z0, z1)
{
    fCuboid(context, id + "b", { "corner1" : v3(0, 0, 0), "corner2" : v3(d1 - d0, t1 - t0, z1 - z0) });
    const o = Q(d0, t0, z0);
    const xf = transform(v3(o[0], o[1], o[2])) * toWorld(coordSystem(vector(0, 0, 0) * meter, dirD(), vector(0, 0, 1)));
    opTransform(context, id + "x", { "bodies" : qCreatedBy(id + "b", EntityType.BODY), "transform" : xf });
}
export function cylAx(context is Context, id is Id, p0 is Vector, p1 is Vector, r is number)
{
    fCylinder(context, id, { "bottomCenter" : p0 * millimeter, "topCenter" : p1 * millimeter, "radius" : r * millimeter });
}
export function dzPrism(context is Context, id is Id, pts is array, t0 is number, t1 is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(Q(0, t0, 0) * millimeter, dirT(), dirD()) });
    for (var i = 0; i < size(pts); i += 1)
    {
        const a = pts[i];  const b = pts[(i + 1) % size(pts)];
        skLineSegment(sk, "l" ~ i, { "start" : vector(a[0], -a[1]) * millimeter, "end" : vector(b[0], -b[1]) * millimeter });
    }
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : dirT(), "endBound" : BoundingType.BLIND, "endDepth" : (t1 - t0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
export function dtPrism(context is Context, id is Id, pts is array, z0 is number, z1 is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(v3(0, 0, z0), vector(0, 0, 1), vector(1, 0, 0)) });
    for (var i = 0; i < size(pts); i += 1)
    {
        const a = Q(pts[i][0], pts[i][1], z0);  const b = Q(pts[(i + 1) % size(pts)][0], pts[(i + 1) % size(pts)][1], z0);
        skLineSegment(sk, "l" ~ i, { "start" : vector(a[0], a[1]) * millimeter, "end" : vector(b[0], b[1]) * millimeter });
    }
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : vector(0, 0, 1), "endBound" : BoundingType.BLIND, "endDepth" : (z1 - z0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
export function tzS() returns Vector { return leanV() + vector(0, 0, 1); }
export function tdHole(context is Context, id is Id, p0 is Vector, p1 is Vector, r is number, up is Vector)
{
    const ax = normalize(p1 - p0);
    var u = up - ax * dot(up, ax);
    u = normalize(u);
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(p0 * millimeter, ax, u) });
    const c45 = r * sqrt(0.5);
    skArc(sk, "c", { "start" : vector(c45, c45) * millimeter, "mid" : vector(-r, 0) * millimeter, "end" : vector(c45, -c45) * millimeter });
    skLineSegment(sk, "a", { "start" : vector(c45, c45) * millimeter, "end" : vector(r * sqrt(2), 0) * millimeter });
    skLineSegment(sk, "b", { "start" : vector(c45, -c45) * millimeter, "end" : vector(r * sqrt(2), 0) * millimeter });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : ax, "endBound" : BoundingType.BLIND, "endDepth" : norm(p1 - p0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
export function intersectInto(context is Context, id is Id, target is Query, other is Query)
{
    opPattern(context, id + "c", { "entities" : target, "transforms" : [identityTransform()], "instanceNames" : ["c"] });
    opBoolean(context, id + "a", { "tools" : other, "targets" : qCreatedBy(id + "c", EntityType.BODY), "operationType" : BooleanOperationType.SUBTRACTION });
    if (size(evaluateQuery(context, qCreatedBy(id + "c", EntityType.BODY))) == 0)
        warn(context, "intersectInto " ~ toString(id) ~ ": the target lies wholly inside the trim body (nothing trimmed)");
    else
        opBoolean(context, id + "b", { "tools" : qCreatedBy(id + "c", EntityType.BODY), "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION });
    if (size(evaluateQuery(context, qBodyType(target, BodyType.SOLID))) == 0) throw regenError("intersectInto " ~ toString(id) ~ ": the intersection is EMPTY");
}
export function copyOf(context is Context, id is Id, q is Query) returns Query
{
    opPattern(context, id, { "entities" : q, "transforms" : [identityTransform()], "instanceNames" : ["c"] });
    return qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID);
}
export function stage(context is Context, st is string)
{
    var prev = "";
    try silent { prev = getVariable(context, "gbgStage"); }
    const parts = splitIntoCharacters(prev);
    if (size(parts) > 2000) { var t = ""; for (var i = size(parts) - 1500; i < size(parts); i += 1) t = t ~ parts[i]; prev = t; }
    setVariable(context, "gbgStage", prev ~ " | " ~ st);
}
export function stageOf(context is Context) returns string { var st = "?"; try silent { st = getVariable(context, "gbgStage"); } return st; }
export function sBox(context is Context, id is Id, d0, d1, t0, t1, z0, z1) returns Query
{
    tipBox(context, id, d0, d1, t0, t1, z0, z1);
    opTransform(context, id + "sh", { "bodies" : qCreatedBy(id + "b", EntityType.BODY), "transform" : shearS() });
    return qCreatedBy(id + "b", EntityType.BODY);
}
export function stadiumT(context is Context, id is Id, t is number, a is number, hz is number, tear is boolean) returns Query
{
    const sk = newSketchOnPlane(context, id, { "sketchPlane" : plane(Q(XDC, t, XZC) * millimeter, -dirT(), dirD()) });
    const c = hz - a;  const k = a * sqrt(0.5);
    skArc(sk, "ab", { "start" : vector(a, -c) * millimeter, "mid" : vector(0, -hz) * millimeter, "end" : vector(-a, -c) * millimeter });
    skLineSegment(sk, "l", { "start" : vector(-a, -c) * millimeter, "end" : vector(-a, c) * millimeter });
    if (tear)
    {
        skArc(sk, "tl", { "start" : vector(-a, c) * millimeter, "mid" : vector(-a * cos(22.5 * degree), c + a * sin(22.5 * degree)) * millimeter, "end" : vector(-k, c + k) * millimeter });
        skLineSegment(sk, "rl", { "start" : vector(-k, c + k) * millimeter, "end" : vector(0, c + a * sqrt(2)) * millimeter });
        skLineSegment(sk, "rr", { "start" : vector(0, c + a * sqrt(2)) * millimeter, "end" : vector(k, c + k) * millimeter });
        skArc(sk, "tr", { "start" : vector(k, c + k) * millimeter, "mid" : vector(a * cos(22.5 * degree), c + a * sin(22.5 * degree)) * millimeter, "end" : vector(a, c) * millimeter });
    }
    else skArc(sk, "at", { "start" : vector(-a, c) * millimeter, "mid" : vector(0, hz) * millimeter, "end" : vector(a, c) * millimeter });
    skLineSegment(sk, "r", { "start" : vector(a, c) * millimeter, "end" : vector(a, -c) * millimeter });
    skSolve(sk);
    return qSketchRegion(id);
}
export function plugBody(context is Context, id is Id, t0 is number, grow is number, tear is boolean) returns Query
{
    const a = XA + grow;  const hz = (XZ[1] - XZ[0]) / 2 + grow;
    const tA = XT_END - WEDGE_L;  const tB = XT_END + grow;
    const p0 = stadiumT(context, id + "s0", t0, a, hz, tear);
    opExtrude(context, id + "ex", { "entities" : p0, "direction" : dirT(), "endBound" : BoundingType.BLIND, "endDepth" : (tA - t0) * millimeter });
    const p1 = stadiumT(context, id + "s1", tA, a, hz, tear);
    const p2 = stadiumT(context, id + "s2", tB, a - WEDGE, hz - WEDGE, tear);
    opLoft(context, id + "lf", { "profileSubqueries" : [p1, p2], "bodyType" : ToolBodyType.SOLID,
            "derivativeInfo" : [{ "profileIndex" : 0, "vector" : dirT(), "magnitude" : 1, "tangentToPlane" : false }] });
    opDeleteBodies(context, id + "dsk", { "entities" : qUnion([qCreatedBy(id + "s0", EntityType.BODY), qCreatedBy(id + "s1", EntityType.BODY), qCreatedBy(id + "s2", EntityType.BODY)]) });
    const parts = qUnion([solids(context, id + "ex"), solids(context, id + "lf")]);
    stage(context, "plugBody union");
    opBoolean(context, id + "u", { "tools" : parts, "operationType" : BooleanOperationType.UNION });
    stage(context, "plugBody rear round");
    const b = one(context, parts, "plug body");
    const rearE = qAdjacent(qCapEntity(id + "lf", CapType.END, EntityType.FACE), AdjacencyType.EDGE, EntityType.EDGE);
    var got = 0;
    for (var rr in [3.0, 2.5, 2.0, 1.5])
        if (got == 0 && attempt(context, id + ("rr" ~ round(rr * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : rearE, "radius" : rr * millimeter }); }))
            got = rr;
    if (got == 0) warn(context, "plug rear edge round failed");
    else if (got < 3.0) warn(context, "plug rear edge round only R" ~ got);
    return b;
}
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
        if (size(evaluateQuery(context, e)) == 0) { stale += 1;  continue; }
        var q = [0, 0, 0];
        try { const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  q = toS(vector(sx * o[0], o[1], o[2])); } catch (err) { guardFail(context, "edge midpoint (roundEdgesR report)" ~ " " ~ toString(err), e); }
        var got = 0;
        for (var rr in rs)
            if (got == 0 && attempt(context, id + ("e" ~ k ~ "_" ~ round(rr * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : e, "radius" : rr * millimeter, "tangentPropagation" : true }); }))
                got = rr;
        if (got > 0 && got < rs[0]) { var pv = "";  try silent { pv = getVariable(context, "gbgLowR"); }  setVariable(context, "gbgLowR", pv ~ what ~ " R" ~ got ~ " at d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(m.l) ~ "; "); }
        if (got == 0) { failed += 1;  var dh = -1;  try { dh = edgeDihedral(context, e); } catch (err) { guardFail(context, "dihedral (roundEdgesR report)" ~ " " ~ toString(err), e); }  where = where ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(m.l) ~ " dihedral " ~ r1(dh) ~ ")"; } else minR = min(minR, got);
    }
    if (failed > 0) { var lp = "";  try silent { lp = getVariable(context, "gbgLip") ~ "; " ~ getVariable(context, "gbgPins"); }  warn(context, what ~ ": " ~ failed ~ " of " ~ size(edges) ~ " edges could not take R" ~ rs[size(rs) - 1] ~ ":" ~ where ~ " [" ~ lp ~ "]"); }
    else if (minR < rs[0] || stale > 0) { var pv = "";  try silent { pv = getVariable(context, "gbgSeams"); }  setVariable(context, "gbgSeams", pv ~ what ~ ": R" ~ (minR == 99 ? 0 : minR) ~ ".." ~ rs[0] ~ " on " ~ (size(edges) - stale - failed) ~ " edges, " ~ stale ~ " stale (not attempted here); "); }
    return failed > 0 ? 0 : minR;
}
export const PLUG_T0 = T_FRONT - 8.0;
export const COL_W = 4.5;  export const COL_T0 = T_FRONT - 9.0;
export const COL_N = 96;
export const COL_OUT = [[-6.7, 204.5, 2.5], [14.9, 204.5, 4.0], [26.5, 212.5, 2.0], [26.5, 306.7, 2.0], [8.3, 333.6, 3.0], [-7.05, 328.8, 3.0]];
export const COL_OUT_T = [-13.0];
export const COL_END_MAG = 1.0;
export const COL_EXT_T = -33.0;  export const COL_HOLD_TS = [-33.0, -28.0, -23.0, -18.0];  export const COL_D3B = [-6.53, -0.00323];  export const COL_D3B_IN = 0.05;
export const SEAM = 0.40;  export const SEAM_T = [-14.3, -13.8];  export const SEAM_DSTEP = [9.0, 10.0];  export const SEAM_ARM_D = -7.6;  export const SEAM_ARM_T = -20.0;
export const FACET_ON = false;
export const SF_ON = true;  export const SF_R = 3.4;  export const SF_D = 0.3;
export const SF_RO = 4.7;  export const SF_H3 = 2.5;
export const PIN_T = 5.0;  export const PIN_Z = [222.0, 266.0];  export const CSK_R2 = 3.0;  export const CSK_H = 1.3;  export const PIN_LEN = 20.0;  export const NUT_T = 2.4;
export const PIN_BR = 1.7;  export const PIN_NUT_AF = 5.5;  export const PIN_HEAD_R = 2.95;  export const PIN_HEAD_K = 1.65;  export const PIN_SHANK_R = 1.5;
export const KIT_XMAX = 164.5;
export const SKIN_X = 161.4;  export const SKIN_T = -14.6;  export const SKIN_R = 8.0;
export function skinD(t is number, z is number) returns number
{
    const d0 = skinDx(t, z, SKIN_X);
    return podIn(QS(d0, t, z)) ? skinDx(t, z, KIT_XMAX) : d0;
}
export function skinDx(t is number, z is number, SX is number) returns number
{
    const x0 = QS(0, t, z)[0];  const xd = QS(1, t, z)[0] - x0;  const xt = QS(0, t + 1, z)[0] - x0;
    const dx = (SX - x0) / xd;  const m = -xt / xd;
    if (!FACET_ON) return dx;
    const tc = t + (PATCH_D - dx) / m;  const A = atan(m);  const sb = SKIN_R * tan(A / 2);
    if (t >= tc + sb) return PATCH_D;
    if (t <= tc + sb - SKIN_R * sin(A)) return min(PATCH_D, dx);
    const u = t - (tc + sb);
    return PATCH_D - SKIN_R + sqrt(SKIN_R * SKIN_R - u * u);
}
export function skinCutter(context is Context, id is Id) returns Query { return skinCutterX(context, id, SKIN_X); }
export function skinCutterX(context is Context, id is Id, SX is number) returns Query
{
    if (!FACET_ON)
    {
        fCuboid(context, id + "x", { "corner1" : v3(SX, -400, -400), "corner2" : v3(SX + 300, 400, 800) });
        sBox(context, id + "r", -200.0, 200.0, SKIN_T, 300.0, -100.0, 600.0);
        opBoolean(context, id + "m", { "tools" : qCreatedBy(id + "r" + "b", EntityType.BODY), "targets" : solids(context, id + "x"), "operationType" : BooleanOperationType.SUBTRACTION });
        const qx = solids(context, id + "x");
        if (size(evaluateQuery(context, qx)) != 1) throw regenError("skin cutter: " ~ size(evaluateQuery(context, qx)) ~ " solids (expected 1)");
        return qx;
    }
    const p0 = QS(10.0, -20.0, 244.0);  const s0 = toS(p0);
    const g = vector(toS(p0 + vector(1, 0, 0))[0] - s0[0], toS(p0 + vector(0, 1, 0))[0] - s0[0], toS(p0 + vector(0, 0, 1))[0] - s0[0]);
    const n1 = vector(1, 0, 0);  const c1 = SX;
    const n2 = normalize(g);  const c2 = (PATCH_D - s0[0]) / norm(g) + dot(n2, p0);
    const u = normalize(cross(n1, n2));  const R = SKIN_R;
    const CC = ((c1 - R) * cross(n2, u) + (c2 - R) * cross(u, n1) + dot(u, p0) * cross(n1, n2)) / dot(n1, cross(n2, u));
    const V = CC + (n1 + n2) * (R / (1 + dot(n1, n2)));  const T1 = CC + n1 * R;  const T2 = CC + n2 * R;  const M = CC + normalize(n1 + n2) * R;
    const O = CC - u * 300.0;  const ey = cross(u, n1);
    const p2 = function(P) { return vector(dot(P - CC, n1), dot(P - CC, ey)) * millimeter; };
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(O * millimeter, u, n1) });
    skLineSegment(sk, "l1", { "start" : p2(T1), "end" : p2(V) });
    skLineSegment(sk, "l2", { "start" : p2(V), "end" : p2(T2) });
    skArc(sk, "a", { "start" : p2(T2), "mid" : p2(M), "end" : p2(T1) });
    skSolve(sk);
    opExtrude(context, id + "sp", { "entities" : qSketchRegion(id + "sk"), "direction" : u, "endBound" : BoundingType.BLIND, "endDepth" : 600.0 * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
    if (size(evaluateQuery(context, solids(context, id + "sp"))) != 1) throw regenError("skin cutter: the crease blend spandrel was not built");
    fCuboid(context, id + "x", { "corner1" : v3(SX, -400, -400), "corner2" : v3(SX + 300, 400, 800) });
    opBoolean(context, id + "xu", { "tools" : qUnion([solids(context, id + "x"), solids(context, id + "sp")]), "operationType" : BooleanOperationType.UNION });
    sBox(context, id + "r", -200.0, 200.0, SKIN_T, 300.0, -100.0, 600.0);
    opBoolean(context, id + "m", { "tools" : qCreatedBy(id + "r" + "b", EntityType.BODY), "targets" : solids(context, id + "x"), "operationType" : BooleanOperationType.SUBTRACTION });
    const q = solids(context, id + "x");
    if (size(evaluateQuery(context, q)) != 1) throw regenError("skin cutter: " ~ size(evaluateQuery(context, q)) ~ " solids (expected 1)");
    return q;
}
export const POD_ON = false;
export const POD_X = [161.4, 164.6];  export const POD_X0_DEEP = 150.0;  export const POD_TY = 1.2566;
export const POD_CROWN = [16.0, 28.0];  export const POD_BASE = [28.0, 40.0];
export function podC() returns Vector { return QS(PATCH_D, STAD[0], STAD[1]); }
export function podIn(p is Vector) returns boolean
{
    if (!POD_ON) return false;
    const c = podC();  const a = POD_CROWN[0] * POD_TY / 2;  const hz = POD_CROWN[1] / 2 - a;
    const dy = p[1] - c[1];  const dz = max(0, abs(p[2] - c[2]) - hz);
    return dy * dy + dz * dz <= a * a;
}
export const PATCH_D = XD[1];
export const STROKE = 8.9;  export const REL = 8.3;
export const BTN_T = [-28.063, -16.146];  export const BTN_Z = [230.5, 257.5];  export const BTN_CLR = 0.45;
export const STAD = [-22.1045, 244.0, 5.9585, 20.083];
export const DISH = [1.2, 11.0, 26.0];
export const BSP_T = -28.0;  export const BSP_Z = [236.0, 252.0];  export const BSP_INST = 14.3;  export const BSP_SEAT_IN = 1.2;  export const BSP_BORE = 3.1;  export const BSP_PIN = [2.2, -1.0];
export const LUG_T = [-31.1, -27.6];  export const LUG_ROOF = 1.0;  export const LUG_WALL = 1.0;  export const LUG_GAP = 0.3;
export const WELL_FLOOR_F = -2.0;  export const RIB2 = [-21.0, -19.35, 7.9, 237.0, 251.0];  export const FIN_CLR = 0.15;  export const RIB_NOTCH = 0.3;  export const WEB_ROOF = 1.2;
export function bspSeat(z is number) returns number { return COL_D3B[0] + COL_D3B[1] * z + COL_D3B_IN + BSP_SEAT_IN; }
export const BAR_D = [12.9, 19.2];  export const TIP = [-5.3, -2.3, 16.75];
export const WEBS = [[235.8, 240.1], [247.9, 252.2]];  export const WEB_T = [-15.0, -5.0];  export const WEB_CLR = 0.3;
export const WEB_SLOT_T0 = -17.0;
export const RIB_T0 = -14.7;  export const RIB_T1 = -5.45;
export const PLATE = false;
export const CAP_T1 = -15.0;  export const CAP_TH = 2.0;  export const RIB_LO = XD[1] - CAP_TH - 8.9 - 0.2;  export const WEB_FLOOR = 5.3;
export const JOG = 0.0;  export const JOG_RAMP = 2.4;
export function tzPolyPrism(context is Context, id is Id, pts is array, d0 is number, d1 is number)
{
    const o = Q(d0, 0, 0);  const ex = normalize(Q(d0, 1, 0) - o);  const ez = vector(0, 0, 1);  const nn = normalize(cross(ex, ez));
    const p2 = function(t, z) { const p = Q(d0, t, z) - o;  return vector(dot(p, ex), dot(p, ez)) * millimeter; };
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(o * millimeter, nn, ex) });
    for (var i = 0; i < size(pts); i += 1)
        skLineSegment(sk, "l" ~ i, { "start" : p2(pts[i][0], pts[i][1]), "end" : p2(pts[(i + 1) % size(pts)][0], pts[(i + 1) % size(pts)][1]) });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : dirD(), "endBound" : BoundingType.BLIND, "endDepth" : (d1 - d0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
export function tzStadium(context is Context, id is Id, g is number, d0 is number, d1 is number)
{
    const o = Q(d0, 0, 0);  const ex = normalize(Q(d0, 1, 0) - o);  const ez = vector(0, 0, 1);  const nn = normalize(cross(ex, ez));
    const p2 = function(t, z) { const p = Q(d0, t, z) - o;  return vector(dot(p, ex), dot(p, ez)) * millimeter; };
    const tc = STAD[0];  const r = STAD[2] + g;  const zl = STAD[1] - STAD[3] / 2;  const zh = STAD[1] + STAD[3] / 2;
    const k = r * (sqrt(2) - 1);  const c45 = r / sqrt(2);  const cm = r * cos(67.5 * degree);  const sm = r * sin(67.5 * degree);
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(o * millimeter, nn, ex) });
    skLineSegment(sk, "l0", { "start" : p2(tc - r, zl - k), "end" : p2(tc - r, zh + k) });
    skLineSegment(sk, "t0", { "start" : p2(tc - r, zh + k), "end" : p2(tc - c45, zh + c45) });
    skArc(sk, "a0", { "start" : p2(tc - c45, zh + c45), "mid" : p2(tc + cm, zh + sm), "end" : p2(tc + r, zh) });
    skLineSegment(sk, "l1", { "start" : p2(tc + r, zh), "end" : p2(tc + r, zl) });
    skArc(sk, "a1", { "start" : p2(tc + r, zl), "mid" : p2(tc + cm, zl - sm), "end" : p2(tc - c45, zl - c45) });
    skLineSegment(sk, "t1", { "start" : p2(tc - c45, zl - c45), "end" : p2(tc - r, zl - k) });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : dirD(), "endBound" : BoundingType.BLIND, "endDepth" : (d1 - d0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
export function stadZ(t0 is number, t1 is number, g is number) returns array
{
    const r = STAD[2] + g;  const w = max(abs(t0 - STAD[0]), abs(t1 - STAD[0]));
    const h = sqrt(max(0, r * r - w * w));
    return [STAD[1] - STAD[3] / 2 - h, STAD[1] + STAD[3] / 2 + h];
}
export function jogPoly(zf is number, zc is number) returns array
{
    const a1 = SNAP[0] - 0.3;  const a2 = SNAP[1] + 0.3;  const k = JOG / JOG_RAMP;  const o = 0.5;
    return [[a1 - JOG_RAMP - o, zc], [a1 - JOG_RAMP - o, zf + k * o], [a1, zf - JOG], [a2, zf - JOG], [a2 + JOG_RAMP + o, zf + k * o], [a2 + JOG_RAMP + o, zc]];
}
export const FOOT = [-4.45, 16.7, 14.6];
export const JAW = [-4.6, 14.45];
export const CH_SKIN = 1.0;
export const CH_CLR = 0.15;  export const CH_FLOOR = 3.7;
export const LEAD = 30.0;
export const SPR_B = [5.54, 0.30, 44.45, 0.061];  export const SPR_ID = 4.93;  export const SPR_BORE = 3.05;  export const SPR_GRIP = [2.66, 1.2];
export const BSPR = [3.4, 244.0, 20.83];
export const BPOST = [2.2, 9.7];
export const HOOK_FREE = 0.45;
export const SNAP = [-22.5, -19.5, 17.0, 9.4, 1.0, 0.8, 0.75];
export const SNAP_T = [[-22.5 + 0.6, -19.5 + 0.6], [-21.0, -18.0]];
export const TELL_SNAP = [0.5, 0.3];
export const TELL = [-22.4, -18.4, 11.2, 17.0, 1.2, 0.8];
export const TF_ON = false;
export const TF_T = [-24.0, -20.8];  export const TF_C = 0.3;
export const TF_WIN = [7.0 - 2.0, 15.0 - 2.0];
export const TF_G = 0.1;
export const TF_L = 2.0;
export const TF_HZ = [299.3, 300.8];  export const TF_ST = -22.2;  export const TF_FOOT = 252.4;
export const TF_SNAP = [0.5, 0.25];  export const TF_CH = 30.0;
export function convexIn(context is Context, body is Query, b is array, sx is number) returns array
{
    var out = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        var q = [0, 0, -1e9];
        try { if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX) { const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  q = toS(vector(sx * o[0], o[1], o[2])); } } catch (err) { guardFail(context, "convexIn edge scan" ~ " " ~ toString(err), e); }
        if (q[0] > b[0] && q[0] < b[1] && q[1] > b[2] && q[1] < b[3] && q[2] > b[4] && q[2] < b[5]) out = append(out, e);
    }
    return out;
}
export function guardFail(context is Context, what is string, e)
{
    var at = "no box";
    try silent { const bb = evBox3d(context, { "topology" : e });  const m = (bb.minCorner + bb.maxCorner) / 2 / millimeter;  at = "world " ~ r1(m[0]) ~ "," ~ r1(m[1]) ~ "," ~ r1(m[2]); }
    var l = "?";  try silent { l = r1(evLength(context, { "entities" : e }) / millimeter); }
    var nf = "?";  try silent { nf = size(evaluateQuery(context, qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE))); }
    warn(context, "GUARD " ~ what ~ ": edge evaluation failed at " ~ at ~ " (L " ~ l ~ ", " ~ nf ~ " faces)");
}
export function webRoof() returns number
{
    const q0 = QS(0, BTN_T[1] + BTN_CLR, 244.0);
    const q1 = QS(1, BTN_T[1] + BTN_CLR, 244.0);
    return (SKIN_X - q0[0]) / (q1[0] - q0[0]) - WEB_ROOF;
}
export function chFloor(t is number) returns number { return max(CH_FLOOR, XD[0] + XCLR + 0.11 * (t + 1.0) + CH_SKIN); }
export function chT(d is number) returns number { return (d - CH_SKIN - XD[0] - XCLR) / 0.11 - 1.0; }
export function latchX(context is Context, id is Id, body is Query) returns map
{
    stage(context, "latch: tools");
    const env = copyOf(context, id + "env", body);
    const W = id + "w";
    const z0 = STAD[1] - STAD[3] / 2 - STAD[2] - BTN_CLR;  const z1 = STAD[1] + STAD[3] / 2 + STAD[2] + BTN_CLR;
    const well = [[30.0, BTN_T[0] - BTN_CLR], [WELL_FLOOR_F, BTN_T[0] - BTN_CLR], [WELL_FLOOR_F, RIB2[0]], [CH_FLOOR, RIB2[0]], [CH_FLOOR, RIB_T0], [30.0, RIB_T0]];
    dtPrism(context, W + "wl", well, z0, z1);
    tzStadium(context, W + "ws", BTN_CLR, -12.0, 32.0);
    intersectInto(context, W + "wsi", solids(context, W + "wl"), qCreatedBy(W + "ws" + "ex", EntityType.BODY));
    {
        tipBox(context, W + "rib", WELL_FLOOR_F - 1.0, RIB2[2], RIB2[0], RIB2[1], RIB2[3], RIB2[4]);
        opBoolean(context, W + "ribx", { "tools" : qCreatedBy(W + "rib" + "b", EntityType.BODY), "targets" : solids(context, W + "wl"), "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, solids(context, W + "wl"))) != 1) throw regenError("latch: the rib split the well tool");
    }
    for (var k = 0; k < 2; k += 1)
    {
        const z = BSP_Z[k];  const sd = bspSeat(z);  const top = sd + BSP_INST + LUG_ROOF;  const hw = BSP_BORE + LUG_WALL;
        tipBox(context, W + ("lp" ~ k), WELL_FLOOR_F, top + LUG_GAP, LUG_T[0] - LUG_GAP, BTN_T[0] + 0.5, z - hw - LUG_GAP, z + hw + LUG_GAP);
        cylAx(context, W + ("ls" ~ k), Q(sd, BSP_T, z), Q(WELL_FLOOR_F + 0.5, BSP_T, z), BSP_BORE);
    }
    for (var i = 0; i < size(WEBS); i += 1)
        tipBox(context, W + ("wsl" ~ i), WEB_FLOOR, webRoof(), WEB_SLOT_T0, RIB_T1 + 0.1, WEBS[i][0] - WEB_CLR, WEBS[i][1] + WEB_CLR);
    for (var k = 0; k < 2; k += 1)
    {
        const sz = stadZ(SNAP_T[k][0], SNAP_T[k][1], 0);
        const zo = sz[k];  const sg = k == 0 ? 1 : -1;
        const zw = zo - sg * BTN_CLR;  const zi = zo + sg * (SNAP[4] + SNAP[5]);
        tipBox(context, W + ("ap" ~ k), SNAP[3] - STROKE - 0.2, CH_FLOOR + 0.5, SNAP_T[k][0] - 0.3, SNAP_T[k][1] + 0.3, min(zw - sg * 0.01, zi), max(zw - sg * 0.01, zi));
    }
    dtPrism(context, W + "ch", [[CH_FLOOR, RIB_T1], [CH_FLOOR, chT(CH_FLOOR)], [chFloor(BOLT[1] + CH_CLR), BOLT[1] + CH_CLR], [30.0, BOLT[1] + CH_CLR], [30.0, RIB_T1]], BOLT[4] - CH_CLR, BOLT[5] + CH_CLR);
    tipBox(context, W + "tr", TELL[2] - 0.15, TELL[3], TELL[0] - 0.15, TELL[1] + 0.15, z0 - TELL[5] - TELL[4] - 0.15, z0 + 0.7);
    opTransform(context, W + "sh", { "bodies" : solids(context, W), "transform" : shearS() });
    stage(context, "latch: tools: W sheared");
    for (var k = 0; k < 2; k += 1)
        fSphereS(context, W + ("td" ~ k), Q((TELL[2] + TELL[3]) / 2, TELL[k] + (k == 0 ? -1 : 1) * (0.15 - TELL_SNAP[0] + TELL_SNAP[1]), z0 - TELL[5] - TELL[4] / 2), TELL_SNAP[0] + 0.05);
    if (JOG > 0)
    {
        const JR = id + "jr";
        tzPolyPrism(context, JR, jogPoly(z1, z1 + 0.3), -3.0, 30.0);
        opTransform(context, JR + "sh", { "bodies" : solids(context, JR), "transform" : shearS() });
        const nw = size(evaluateQuery(context, solids(context, W + "wl")));
        opBoolean(context, JR + "x", { "tools" : solids(context, JR), "targets" : solids(context, W + "wl"), "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, solids(context, W + "wl"))) != nw) throw regenError("latch: the jog rib split the well tool");
    }
    stage(context, "latch: tools: web slots");
    const WT = id + "wt";
    if (size(WEBS) == 3)
    {
        const i2 = size(WEBS) - 1;
        if (PLATE)
        {
            tzPolyPrism(context, WT + "s0", [[RIB_T0 - 0.1, z0], [CAP_T1 + BTN_CLR, z0], [RIB_T1 + 0.1, BOLT[4] - CH_CLR], [RIB_T1 + 0.1, WEBS[0][1] + WEB_CLR], [RIB_T0 - 0.1, WEBS[0][1] + WEB_CLR]], WEB_FLOOR, 30.0);
            tzPolyPrism(context, WT + "s2", [[RIB_T0 - 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, BOLT[5] + CH_CLR], [CAP_T1 + BTN_CLR, z1], [RIB_T0 - 0.1, z1]], WEB_FLOOR, 30.0);
        }
        else
        {
            tzPolyPrism(context, WT + "s0", [[RIB_T0 - 0.1, z0], [RIB_T1 + 0.1, BOLT[4] - CH_CLR], [RIB_T1 + 0.1, WEBS[0][1] + WEB_CLR], [RIB_T0 - 0.1, WEBS[0][1] + WEB_CLR]], WEB_FLOOR, 30.0);
            tzPolyPrism(context, WT + "s2", [[RIB_T0 - 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, BOLT[5] + CH_CLR], [RIB_T0 - 0.1, z1]], WEB_FLOOR, 30.0);
        }
        opTransform(context, WT + "sh", { "bodies" : solids(context, WT), "transform" : shearS() });
    }
    stage(context, "latch: tools: flag channel");
    const TC = id + "tfc";
    if (TF_ON)
    {
        const h0 = TF_WIN[1] + TF_G;  const h1 = h0 + TF_L;
        tipBox(context, TC + "ch", h0 - STROKE - TF_C, h1 + TF_C, TF_T[0], TF_ST + TF_C, TF_FOOT + 1.0, TF_HZ[0] - 0.19);
        tipBox(context, TC + "cv", h0 - STROKE - TF_C, h1 + TF_C, TF_T[0], TF_T[1], TF_HZ[0] - 0.2, TF_HZ[1] + 0.3);
        tzPolyPrism(context, TC + "wn", [[TF_T[0], TF_HZ[1] + 0.29], [TF_T[1], TF_HZ[1] + 0.29], [TF_T[1], 320.0], [TF_T[0] - (320.0 - TF_HZ[1] - 0.29) * tan(TF_CH * degree), 320.0]], TF_WIN[0], TF_WIN[1]);
        opTransform(context, TC + "sh", { "bodies" : solids(context, TC), "transform" : shearS() });
    }
    stage(context, "latch: carrier cuts");
    opBoolean(context, id + "wc", { "tools" : qUnion([solids(context, W), qBodyType(qCreatedBy(WT, EntityType.BODY), BodyType.SOLID)]), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    const SE = id + "se";
    cylAx(context, SE + "b", Q(bspSeat(BSP_Z[0]) - 0.3, BSP_T, BSP_Z[0]), Q(BSP_PIN[1], BSP_T, BSP_Z[0]), BSP_PIN[0]);
    cylAx(context, SE + "g", Q(bspSeat(BSP_Z[1]) - 0.3, BSP_T, BSP_Z[1]), Q(BSP_PIN[1], BSP_T, BSP_Z[1]), BSP_PIN[0]);
    cylAx(context, SE + "p", Q(chFloor(BSPR[0]) - 0.3, BSPR[0], BSPR[1]), Q(BPOST[1], BSPR[0], BSPR[1]), BPOST[0]);
    opTransform(context, SE + "sh", { "bodies" : qUnion([solids(context, SE + "b"), solids(context, SE + "g"), solids(context, SE + "p")]), "transform" : shearS() });
    opBoolean(context, SE + "u", { "tools" : qUnion([body, solids(context, SE + "b"), solids(context, SE + "g"), solids(context, SE + "p")]), "operationType" : BooleanOperationType.UNION });
    stage(context, "latch: opening rim");
    var rim = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        var q = [0, 0, 0];  var cv = false;
        try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "opening-rim edge scan" ~ " " ~ toString(err), e); }
        if (!cv) continue;
        if (q[0] > skinD(q[1], q[2]) - 0.6 && q[1] > BTN_T[0] - 2.0 && q[1] < BOLT[0] && q[2] > z0 - 1.5 && q[2] < z1 + 1.5) rim = append(rim, e);
    }
    const rimR = size(rim) > 0 ? roundEdgesR(context, id + "rim", rim, "button opening rim", 1, [1.5, 1.0]) : 0;
    if (size(rim) == 0) warn(context, "button opening rim: no edges found");
    {
        var rim2 = [];
        for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
        {
            var q = [0, 0, 0];  var cv = false;
            try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "opening-rim pass 2 scan" ~ " " ~ toString(err), e); }
            if (!cv || !((q[0] > skinD(q[1], q[2]) - 1.6 || (q[0] > skinD(q[1], q[2]) - 3.5 && q[1] < BTN_T[0] + 1.5)) && q[1] > BTN_T[0] - 2.0 && q[1] < BOLT[0] && q[2] > z0 - 1.5 && q[2] < z1 + 1.5)) continue;
            var a = -1;  try { a = edgeDihedral(context, e); } catch (err) { guardFail(context, "dihedral (opening-rim pass 2)" ~ " " ~ toString(err), e); }
            if (a < 0 || a >= 10) rim2 = append(rim2, e);
        }
        if (size(rim2) > 0) roundEdgesR(context, id + "rim2", rim2, "button opening rim pass 2", 1, [1.5, 1.0, 0.5]);
        stage(context, "latch: opening rim pass 2: " ~ size(rim2) ~ " edges");
    }
    stage(context, "latch: flag channel cut (after the rim)");
    if (TF_ON) opBoolean(context, id + "tcx", { "tools" : solids(context, TC), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    if (TF_ON)
    {
        var wr = [];
        for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
        {
            var q = [0, 0, 0];  var cv = false;
            try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "tell window rim scan" ~ " " ~ toString(err), e); }
            if (cv && q[2] > TF_HZ[1] + 1.0 && q[1] > TF_T[0] - 6.0 && q[1] < TF_T[1] + 0.5 && q[0] > TF_WIN[0] - 0.5 && q[0] < TF_WIN[1] + 0.5) wr = append(wr, e);
        }
        if (size(wr) > 0) roundEdgesR(context, id + "twr", wr, "tell window rim", 1, [1.5, 1.0, 0.5]);
        else warn(context, "tell window rim: no edges found");
    }
    stage(context, "latch: button");
    const B = id + "bt";
    const bp = [[30.0, BTN_T[0]], [WELL_FLOOR_F + STROKE, BTN_T[0]], [WELL_FLOOR_F + STROKE, RIB2[0] - FIN_CLR], [BAR_D[0], RIB2[0] - FIN_CLR], [BAR_D[0], BTN_T[1]], [30.0, BTN_T[1]]];
    dtPrism(context, B + "sk", bp, min(BTN_Z[0], STAD[1] - STAD[3] / 2 - STAD[2]) - 0.5, max(BTN_Z[1], STAD[1] + STAD[3] / 2 + STAD[2]) + 0.5);
    tzStadium(context, B + "st", 0, -12.0, 32.0);
    intersectInto(context, B + "sti", solids(context, B + "sk"), qCreatedBy(B + "st" + "ex", EntityType.BODY));
    for (var i = 0; i < size(WEBS); i += 1) tipBox(context, B + ("wb" ~ i), WEB_FLOOR + STROKE + 0.2, PATCH_D + 1.0, WEB_T[0] - 1.5, WEB_T[1], WEBS[i][0], WEBS[i][1]);
    if (PLATE) tipBox(context, B + "pl", PATCH_D - CAP_TH, 30.0, BTN_T[1] - 0.5, CAP_T1, BTN_Z[0], BTN_Z[1]);
    tipBox(context, B + "tb", TIP[2], BAR_D[1], TIP[0], TIP[1], BTN_Z[0], BTN_Z[1]);
    tipBox(context, B + "tp", BAR_D[0], TIP[2] + 0.01, TIP[0], JAW[0], BTN_Z[0], BTN_Z[1]);
    tipBox(context, B + "tj", BAR_D[0], JAW[1], JAW[0] - 0.01, TIP[1], BTN_Z[0], BTN_Z[1]);
    opTransform(context, B + "sh", { "bodies" : solids(context, B), "transform" : shearS() });
    const bq = solids(context, B);
    opBoolean(context, B + "u", { "tools" : bq, "operationType" : BooleanOperationType.UNION });
    const button = one(context, bq, "button");
    intersectInto(context, B + "top", button, copyOf(context, B + "ec", env));
    {
        const LG = id + "lg";
        for (var k = 0; k < 2; k += 1)
        {
            const z = BSP_Z[k];  const top = bspSeat(z) + BSP_INST + LUG_ROOF;  const hw = BSP_BORE + LUG_WALL;
            tipBox(context, LG + ("l" ~ k), WELL_FLOOR_F + STROKE, top, LUG_T[0], BTN_T[0] + 1.0, z - hw, z + hw);
        }
        opTransform(context, LG + "sh", { "bodies" : solids(context, LG), "transform" : shearS() });
        opBoolean(context, LG + "u", { "tools" : qUnion([button, solids(context, LG)]), "operationType" : BooleanOperationType.UNION });
        tipBox(context, LG + "n", WELL_FLOOR_F, RIB2[2] + STROKE + 0.1, RIB2[0] - FIN_CLR - 0.01, RIB2[1] + RIB_NOTCH, RIB2[3] - RIB_NOTCH, RIB2[4] + RIB_NOTCH);
        opTransform(context, LG + "nsh", { "bodies" : qCreatedBy(LG + "n" + "b", EntityType.BODY), "transform" : shearS() });
        opBoolean(context, LG + "nx", { "tools" : qCreatedBy(LG + "n" + "b", EntityType.BODY), "targets" : button, "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) != 1) throw regenError("latch: the lugs / rib notch left the button in " ~ size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) ~ " pieces");
    }
    {
        const SC = id + "scp";
        const R = (DISH[1] * DISH[1] / 4 + DISH[0] * DISH[0]) / (2 * DISH[0]);
        const q0 = QS(0, STAD[0], STAD[1]);  const q1 = QS(1, STAD[0], STAD[1]);
        const f = (SKIN_X - q0[0]) / (q1[0] - q0[0]);
        const sp = q0 + (q1 - q0) * f;
        const c = vector(SKIN_X + R - DISH[0], sp[1], sp[2]);
        opSphere(context, SC + "s", { "center" : c * millimeter, "radius" : R * millimeter });
        opTransform(context, SC + "z", { "bodies" : qCreatedBy(SC + "s", EntityType.BODY), "transform" : scaleNonuniformly(1, 1, DISH[2] / DISH[1], coordSystem(c * millimeter, vector(1, 0, 0), vector(0, 0, 1))) });
        opBoolean(context, SC + "x", { "tools" : qCreatedBy(SC + "s", EntityType.BODY), "targets" : button, "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) != 1) throw regenError("latch: the dish split the button");
    }
    const BC = id + "bc";
    for (var k = 0; k < 2; k += 1)
    {
        const z = BSP_Z[k];  const tp = bspSeat(z) + BSP_INST;
        tdHole(context, BC + ("sb" ~ k), Q(WELL_FLOOR_F + STROKE - 1.0, BSP_T, z), Q(tp - SPR_GRIP[1], BSP_T, z), BSP_BORE, vector(0, 0, -1));
        tdHole(context, BC + ("sg" ~ k), Q(tp - SPR_GRIP[1] - 0.1, BSP_T, z), Q(tp, BSP_T, z), SPR_GRIP[0], vector(0, 0, -1));
    }
    for (var k = 0; k < 2; k += 1)
    {
        const zo = stadZ(SNAP_T[k][0], SNAP_T[k][1], 0)[k];  const sg = k == 0 ? 1 : -1;
        const za = zo + sg * (SNAP[4] + SNAP[5]);
        tipBox(context, BC + ("ag" ~ k), -5.0, SNAP[2], SNAP_T[k][0] - 0.3, SNAP_T[k][1] + 0.3, min(zo - sg * 2.0, za), max(zo - sg * 2.0, za));
        if (k == 1 && JOG > 0) tzPolyPrism(context, BC + "jg", jogPoly(BTN_Z[1], BTN_Z[1] + 1.0), -6.0, 30.0);
    }
    opTransform(context, BC + "sh", { "bodies" : solids(context, BC), "transform" : shearS() });
    opBoolean(context, BC + "x", { "tools" : solids(context, BC), "targets" : button, "operationType" : BooleanOperationType.SUBTRACTION });
    const AR = id + "ar";
    for (var k = 0; k < 2; k += 1)
    {
        const zo = stadZ(SNAP_T[k][0], SNAP_T[k][1], 0)[k];  const sg = k == 0 ? 1 : -1;
        tipBox(context, AR + ("a" ~ k), SNAP[3], SNAP[2] + 0.2, SNAP_T[k][0], SNAP_T[k][1], min(zo, zo + sg * SNAP[4]), max(zo, zo + sg * SNAP[4]));
        const zh = zo - sg * SNAP[6];
        dzPrism(context, AR + ("h" ~ k), [[SNAP[3], zo + sg * 0.01], [SNAP[3] + SNAP[6], zh], [SNAP[3] + SNAP[6] + 0.4, zh], [SNAP[3] + SNAP[6] + 0.4, zo + sg * 0.01]], SNAP_T[k][0], SNAP_T[k][1]);
    }
    opTransform(context, AR + "sh", { "bodies" : solids(context, AR), "transform" : shearS() });
    const aq = qUnion([button, solids(context, AR)]);
    opBoolean(context, AR + "u", { "tools" : aq, "operationType" : BooleanOperationType.UNION });
    const btn = one(context, aq, "button + snap arms");
    const TK = id + "tfk";
    if (TF_ON)
    {
        const h0 = TF_WIN[1] + TF_G;  const h1 = h0 + TF_L;  const tc = (TF_T[0] + TF_C + TF_ST) / 2;
        tipBox(context, TK + "s", h0 - 0.1, h1 + 0.1, TF_T[0] + TF_C - 0.1, TF_ST + 0.1, TF_FOOT - 0.1, BTN_Z[1] + 1.0);
        opTransform(context, TK + "sh", { "bodies" : solids(context, TK), "transform" : shearS() });
        fSphereS(context, TK + "d0", Q(h0 - TF_SNAP[1] + TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0] + 0.05);
        fSphereS(context, TK + "d1", Q(h1 + TF_SNAP[1] - TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0] + 0.05);
        opBoolean(context, TK + "x", { "tools" : solids(context, TK), "targets" : btn, "operationType" : BooleanOperationType.SUBTRACTION });
    }
    const RC = id + "rc";
    for (var k = 0; k < 2; k += 1)
    {
        const sg = k == 0 ? 1 : -1;  const zw = stadZ(SNAP_T[k][0], SNAP_T[k][1], 0)[k] - sg * BTN_CLR;
        tipBox(context, RC + ("r" ~ k), SNAP[3] - STROKE - 0.2, SNAP[3] + SNAP[6] + 0.4 + 0.05 + HOOK_FREE, SNAP_T[k][0] - 0.3, SNAP_T[k][1] + 0.3, min(zw + sg * 0.5, zw - sg * (SNAP[6] - BTN_CLR + 0.3)), max(zw + sg * 0.5, zw - sg * (SNAP[6] - BTN_CLR + 0.3)));
    }
    opTransform(context, RC + "sh", { "bodies" : solids(context, RC), "transform" : shearS() });
    opBoolean(context, RC + "x", { "tools" : solids(context, RC), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    var cpe = [];
    for (var e in evaluateQuery(context, qOwnedByBody(btn, EntityType.EDGE)))
    {
        var q = [0, 0, 0];  var cv = false;
        try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "cap-edge scan" ~ " " ~ toString(err), e); }
        if (!cv) continue;
        if ((q[0] > skinD(q[1], q[2]) - 1.5 || (q[0] > skinD(q[1], q[2]) - 3.5 && q[1] < BTN_T[0] + 1.5)) && q[1] < WEB_T[1] + 0.1) cpe = append(cpe, e);
    }
    const cpR = size(cpe) > 0 ? roundEdgesR(context, id + "cpr", cpe, "button cap edge", 1, [1.5, 1.0]) : 0;
    stage(context, "latch: bolt");
    const BL = id + "bl";
    const dRear = BOLT[3] - (BOLT[1] - BOLT[0] - 1.5) * tan(LEAD * degree);
    const bRise = chT(BOLT[2] - STROKE - 0.2);
    dtPrism(context, BL + "b", [[BOLT[2], BOLT[0]], [BOLT[3], BOLT[0]], [BOLT[3], BOLT[0] + 1.5], [dRear, BOLT[1]], [chFloor(BOLT[1]) + STROKE + 0.2, BOLT[1]], [BOLT[2], bRise]], BOLT[4], BOLT[5]);
    tipBox(context, BL + "f", FOOT[2], FOOT[1], FOOT[0], BOLT[0] + 0.01, BOLT[4], BOLT[5]);
    opTransform(context, BL + "sh", { "bodies" : solids(context, BL), "transform" : shearS() });
    const blq = solids(context, BL);
    opBoolean(context, BL + "u", { "tools" : blq, "operationType" : BooleanOperationType.UNION });
    const bolt = one(context, blq, "bolt");
    tdHole(context, BL + "sb", Q(BOLT[2] - 1.0, BSPR[0], BSPR[1]), Q(BSPR[2] - SPR_GRIP[1], BSPR[0], BSPR[1]), SPR_BORE, vector(0, 0, 1));
    tdHole(context, BL + "sg", Q(BSPR[2] - SPR_GRIP[1] - 0.1, BSPR[0], BSPR[1]), Q(BSPR[2], BSPR[0], BSPR[1]), SPR_GRIP[0], vector(0, 0, 1));
    opTransform(context, BL + "sbs", { "bodies" : qUnion([solids(context, BL + "sb"), solids(context, BL + "sg")]), "transform" : shearS() });
    opBoolean(context, BL + "sbx", { "tools" : qUnion([solids(context, BL + "sb"), solids(context, BL + "sg")]), "targets" : bolt, "operationType" : BooleanOperationType.SUBTRACTION });
    var be = [];
    for (var e in evaluateQuery(context, qOwnedByBody(bolt, EntityType.EDGE)))
    {
        var q = [0, 0, 0];  var cv = false;
        try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "bolt-tip edge scan" ~ " " ~ toString(err), e); }
        if (!cv) continue;
        if (q[0] > XD[1] + 0.5) be = append(be, e);
    }
    const bR = size(be) > 0 ? roundEdgesR(context, BL + "r", be, "bolt tip edges", 1, [1.5, 1.0]) : 0;
    tipBox(context, id + "tl", TELL[2], TELL[3] - 0.15, TELL[0], TELL[1], z0 - TELL[5] - TELL[4], z0 - TELL[5]);
    opTransform(context, id + "tls", { "bodies" : solids(context, id + "tl"), "transform" : shearS() });
    for (var k = 0; k < 2; k += 1)
        fSphereS(context, id + ("tlb" ~ k), Q((TELL[2] + TELL[3]) / 2, TELL[k] + (k == 0 ? -1 : 1) * (TELL_SNAP[1] - TELL_SNAP[0]), z0 - TELL[5] - TELL[4] / 2), TELL_SNAP[0]);
    opBoolean(context, id + "tlu", { "tools" : qUnion([solids(context, id + "tl"), solids(context, id + "tlb0"), solids(context, id + "tlb1")]), "operationType" : BooleanOperationType.UNION });
    const tell = one(context, solids(context, id + "tl"), "tell");
    const TFG = id + "tfg";
    if (TF_ON)
    {
        const h0 = TF_WIN[1] + TF_G;  const h1 = h0 + TF_L;  const tc = (TF_T[0] + TF_C + TF_ST) / 2;
        tipBox(context, TFG + "h", h0, h1, TF_T[0] + TF_C, TF_T[1] - TF_C, TF_HZ[0], TF_HZ[1]);
        tipBox(context, TFG + "s", h0, h1, TF_T[0] + TF_C, TF_ST, TF_FOOT, TF_HZ[0] + 0.01);
        opTransform(context, TFG + "sh", { "bodies" : solids(context, TFG), "transform" : shearS() });
        fSphereS(context, TFG + "b0", Q(h0 - TF_SNAP[1] + TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0]);
        fSphereS(context, TFG + "b1", Q(h1 + TF_SNAP[1] - TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0]);
        opBoolean(context, TFG + "u", { "tools" : solids(context, TFG), "operationType" : BooleanOperationType.UNION });
    }
    const flag = TF_ON ? one(context, solids(context, TFG), "tell flag") : qNothing();
    const SP = id + "sp";
    cylAx(context, SP + "b", Q(chFloor(BSPR[0]), BSPR[0], BSPR[1]), Q(BSPR[2], BSPR[0], BSPR[1]), SPR_B[0] / 2);
    cylAx(context, SP + "bi", Q(chFloor(BSPR[0]) - 1, BSPR[0], BSPR[1]), Q(BSPR[2] + 1, BSPR[0], BSPR[1]), SPR_ID / 2);
    cylAx(context, SP + "c", Q(bspSeat(BSP_Z[0]), BSP_T, BSP_Z[0]), Q(bspSeat(BSP_Z[0]) + BSP_INST, BSP_T, BSP_Z[0]), SPR_B[0] / 2);
    cylAx(context, SP + "ci", Q(bspSeat(BSP_Z[0]) - 1, BSP_T, BSP_Z[0]), Q(bspSeat(BSP_Z[0]) + BSP_INST + 1, BSP_T, BSP_Z[0]), SPR_ID / 2);
    cylAx(context, SP + "d", Q(bspSeat(BSP_Z[1]), BSP_T, BSP_Z[1]), Q(bspSeat(BSP_Z[1]) + BSP_INST, BSP_T, BSP_Z[1]), SPR_B[0] / 2);
    cylAx(context, SP + "di", Q(bspSeat(BSP_Z[1]) - 1, BSP_T, BSP_Z[1]), Q(bspSeat(BSP_Z[1]) + BSP_INST + 1, BSP_T, BSP_Z[1]), SPR_ID / 2);
    opBoolean(context, SP + "xd", { "tools" : solids(context, SP + "di"), "targets" : solids(context, SP + "d"), "operationType" : BooleanOperationType.SUBTRACTION });
    opBoolean(context, SP + "xb", { "tools" : solids(context, SP + "bi"), "targets" : solids(context, SP + "b"), "operationType" : BooleanOperationType.SUBTRACTION });
    opBoolean(context, SP + "xc", { "tools" : solids(context, SP + "ci"), "targets" : solids(context, SP + "c"), "operationType" : BooleanOperationType.SUBTRACTION });
    opTransform(context, SP + "sh", { "bodies" : qUnion([solids(context, SP + "b"), solids(context, SP + "c"), solids(context, SP + "d")]), "transform" : shearS() });
    opDeleteBodies(context, id + "envd", { "entities" : env });
    return { "button" : btn, "bolt" : bolt, "tell" : tell, "flag" : flag, "springs" : [solids(context, SP + "b"), solids(context, SP + "c"), solids(context, SP + "d")],
             "info" : "latch: opening rim R" ~ rimR ~ ", cap edge R" ~ cpR ~ ", bolt tip R" ~ bR ~ ", lead-in to d' " ~ r1(dRear) ~ " at the rear" };
}
export function rectCorners(d0 is number, d1 is number, z0 is number, z1 is number, r is number) returns array
{
    const rr = min(r, min(d1 - d0, z1 - z0) / 2 - 0.05);
    return [[d0, z0, rr], [d1, z0, rr], [d1, z1, rr], [d0, z1, rr]];
}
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
export function rpolyPts(cs is array, n is number) returns array
{
    const m = size(cs);
    var segs = [];
    var t1s = [];  var t2s = [];  var cen = [];  var rad = [];  var ang = [];
    for (var i = 0; i < m; i += 1)
    {
        const p = vector(cs[i][0], cs[i][1]);  const pa = vector(cs[(i + m - 1) % m][0], cs[(i + m - 1) % m][1]);  const pb = vector(cs[(i + 1) % m][0], cs[(i + 1) % m][1]);
        const u1 = normalize(pa - p);  const u2 = normalize(pb - p);
        const th = acos(max(-1, min(1, dot(u1, u2)))) / 2;
        const r = cs[i][2];  const L = r / tan(th);
        t1s = append(t1s, p + u1 * L);  t2s = append(t2s, p + u2 * L);
        const cc = p + normalize(u1 + u2) * (r / sin(th));  cen = append(cen, cc);  rad = append(rad, r);
        const a0 = atan2((p + u1 * L - cc)[1], (p + u1 * L - cc)[0]);  var a1 = atan2((p + u2 * L - cc)[1], (p + u2 * L - cc)[0]);
        var da = (a1 - a0) / radian;  while (da < 0) da += 2 * PI;  while (da > 2 * PI) da -= 2 * PI;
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
export function colLoft(context is Context, id is Id, st is array)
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
    const di = [{ "profileIndex" : size(st) - 1, "vector" : dirT(), "magnitude" : COL_END_MAG, "tangentToPlane" : false }];
    try { opLoft(context, id + "loft", { "profileSubqueries" : profs, "bodyType" : ToolBodyType.SOLID, "derivativeInfo" : di }); }
    catch (e) { throw regenError("collar: the spline loft failed (" ~ size(st) ~ " stations): " ~ toString(e)); }
    opDeleteBodies(context, id + "dsk", { "entities" : qUnion(sks) });
    if (size(evaluateQuery(context, solids(context, id))) != 1) throw regenError("collar: the spline loft gave " ~ size(evaluateQuery(context, solids(context, id))) ~ " solids");
}
export function pinAxis(sx is number) returns Vector
{
    const wn = normalize(cross(dirT(), tzS()));
    const n = wn[0] * AXH[0] + wn[1] * AXH[1] < 0 ? -wn : wn;
    return normalize(vector(sx * n[0], n[1], n[2]));
}
export function pinHoles(context is Context, id is Id, wing is Query, sx is number)
{
    var tools = [];
    var info = "";
    var sfs = [];
    var meas = [];
    for (var i = 0; i < 2; i += 1)
    {
        const z = PIN_Z[i];
        const ax = pinAxis(sx);
        const cS = QS(XD[1] + XCLR, PIN_T, z);
        const cw = vector(sx * cS[0], cS[1], cS[2]);
        const h = evRaycast(context, { "entities" : wing, "ray" : line((cw + ax * 40) * millimeter, -ax) });
        if (size(h) == 0) throw regenError("Side Pad Wing X: no outer face at the pin z " ~ z);
        const so = 40 - h[0].distance / millimeter;
        const up = normalize(cross(ax, vector(0, 0, 1)));  const vv = cross(ax, up);
        var smin = so;  var smax = so;
        for (var k = 0; k < 12; k += 1)
        {
            const a = k * PI / 6 * radian;
            const off = (up * cos(a) + vv * sin(a)) * (SF_R + 0.4);
            const hk = evRaycast(context, { "entities" : wing, "ray" : line((cw + ax * 40 + off) * millimeter, -ax) });
            if (size(hk) > 0) { const sk = 40 - hk[0].distance / millimeter;  smin = min(smin, sk);  smax = max(smax, sk); }
        }
        const land = SF_ON ? smin - SF_D : so;
        var c0 = 0;  var gx = 0;  var gy = 0;  var nfp = 0;
        for (var k = 0; k < 24; k += 1)
        {
            const a = k * PI / 12 * radian;
            const hk = evRaycast(context, { "entities" : wing, "ray" : line((cw + ax * 40 + (up * cos(a) + vv * sin(a)) * SF_RO) * millimeter, -ax) });
            if (size(hk) > 0) { const sh = 40 - hk[0].distance / millimeter;  c0 += sh;  gx += sh * cos(a);  gy += sh * sin(a);  nfp += 1; }
        }
        if (nfp < 24) throw regenError("Side Pad Wing X: spot-face rim off the face at the pin z " ~ z ~ " (" ~ nfp ~ "/24 rays)");
        c0 = c0 / 24;  gx = gx / (12 * SF_RO);  gy = gy / (12 * SF_RO);
        const nf = normalize(ax - up * gx - vv * gy);
        if (c0 - land < 0.2) throw regenError("Side Pad Wing X: spot-face plane below the land at the pin z " ~ z);
        const c2a = cw + ax * c0;  const lc = cw + ax * land;
        const vx = vector(sx, 0, 0);
        const c2 = lc + vx * (dot(c2a - lc, nf) / dot(vx, nf));
        const tilt = acos(min(1, abs(dot(ax, nf))));
        const off = norm(c2 - c2a);
        meas = append(meas, { "z" : z, "ax" : ax, "cw" : cw, "so" : so, "land" : land, "nf" : nf, "c2" : c2, "off" : off, "tilt" : tilt, "smin" : smin, "smax" : smax, "c0" : c0,
                              "rneed" : max(SF_RO, off + (PIN_HEAD_R + 0.3) / cos(tilt) + 0.2) });
    }
    var RO = SF_RO;  for (var m in meas) RO = max(RO, m.rneed);
    setVariable(context, "gbgPinRim", "rim R " ~ roundToPrecision(RO, 2) ~ " (offsets " ~ roundToPrecision(meas[0].off, 2) ~ " / " ~ roundToPrecision(meas[1].off, 2) ~ ", tilt " ~ r1(meas[0].tilt / degree) ~ " / " ~ r1(meas[1].tilt / degree) ~ " deg)");
    for (var i = 0; i < 2; i += 1)
    {
        const m = meas[i];  const z = m.z;  const ax = m.ax;  const cw = m.cw;  const so = m.so;  const land = m.land;  const nf = m.nf;  const c2 = m.c2;
        const smin = m.smin;  const smax = m.smax;  const c0 = m.c0;
        const up = normalize(cross(ax, vector(0, 0, 1)));
        sfs = append(sfs, [cw, ax, land]);
        const c3 = c2 + nf * SF_H3;
        const pr = [[cw + ax * land, ax, SF_R], [c2, nf, RO], [c3, nf, RO + SF_H3]];
        var prof = [];
        for (var j = 0; j < 3; j += 1)
        {
            const sj = newSketchOnPlane(context, id + ("sf" ~ i ~ "p" ~ j), { "sketchPlane" : plane(pr[j][0] * millimeter, pr[j][1], normalize(cross(pr[j][1], vector(0, 0, 1)))) });
            skCircle(sj, "c", { "center" : vector(0, 0) * millimeter, "radius" : pr[j][2] * millimeter });
            skSolve(sj);
            prof = append(prof, qSketchRegion(id + ("sf" ~ i ~ "p" ~ j)));
        }
        opLoft(context, id + ("sf" ~ i), { "profileSubqueries" : prof, "bodyType" : ToolBodyType.SOLID });
        for (var j = 0; j < 3; j += 1) opDeleteBodies(context, id + ("sf" ~ i ~ "d" ~ j), { "entities" : qCreatedBy(id + ("sf" ~ i ~ "p" ~ j), EntityType.BODY) });
        info = info ~ "pin z" ~ z ~ ": wall " ~ r1(so) ~ " (" ~ r1(land - CSK_H) ~ " after the spot-face " ~ r1(so - land) ~ " + countersink; rim s " ~ r1(smin) ~ ".." ~ r1(smax) ~ "; face plane at r" ~ SF_RO ~ " s " ~ roundToPrecision(c0, 2) ~ " tilt " ~ r1(acos(dot(ax, nf)) / degree) ~ " deg, rim R" ~ roundToPrecision(RO, 2) ~ " off " ~ roundToPrecision(m.off, 2) ~ "); ";
        const ca = cw + ax * (land - CSK_H);  const cb = cw + ax * (land + 0.5);
        fCone(context, id + ("k" ~ i), { "bottomCenter" : ca * millimeter, "topCenter" : cb * millimeter, "bottomRadius" : PIN_BR * millimeter, "topRadius" : (PIN_BR + CSK_H + 0.5) * millimeter });
        const rh = PIN_BR;
        const x0 = -0.25;
        const sk = newSketchOnPlane(context, id + ("s" ~ i), { "sketchPlane" : plane(cw * millimeter, up, ax) });
        const P = function(x, y) { return vector(x, y) * millimeter; };
        skLineSegment(sk, "a", { "start" : P(x0, 0), "end" : P(x0, rh) });
        skLineSegment(sk, "d", { "start" : P(x0, rh), "end" : P(so + 0.5, rh) });
        skLineSegment(sk, "e", { "start" : P(so + 0.5, rh), "end" : P(so + 0.5, 0) });
        skLineSegment(sk, "f", { "start" : P(so + 0.5, 0), "end" : P(x0, 0) });
        skSolve(sk);
        opRevolve(context, id + ("h" ~ i), { "entities" : qSketchRegion(id + ("s" ~ i)), "axis" : line(cw * millimeter, ax), "angleForward" : 2 * PI * radian });
        opDeleteBodies(context, id + ("sd" ~ i), { "entities" : qCreatedBy(id + ("s" ~ i), EntityType.BODY) });
        tdHole(context, id + ("td" ~ i), cw + ax * x0, cw + ax * (land - CSK_H), rh, vector(0, 0, 1));
        if (!SF_ON) opDeleteBodies(context, id + ("sfd" ~ i), { "entities" : solids(context, id + ("sf" ~ i)) });
        tools = concatenateArrays([tools, [solids(context, id + ("k" ~ i)), solids(context, id + ("sf" ~ i)), solids(context, id + ("h" ~ i)), solids(context, id + ("td" ~ i) + "ex")]]);
    }
    opBoolean(context, id + "cut", { "tools" : qUnion(tools), "targets" : wing, "operationType" : BooleanOperationType.SUBTRACTION });
    for (var i = 0; i < (SF_ON ? 2 : 0); i += 1)
    {
        var rim = [];
        const cw = sfs[i][0];  const ax = sfs[i][1];  const land = sfs[i][2];
        for (var e in evaluateQuery(context, qAdjacent(qCreatedBy(id + "cut", EntityType.FACE), AdjacencyType.EDGE, EntityType.EDGE)))
        {
            const m = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter - cw;
            const a = dot(m, ax);  const r = norm(m - ax * a);
            if (a > land + 0.15 && r > SF_R + 0.15 && r < RO + 8.0 && evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX) rim = append(rim, e);
        }
        var rr = 0;
        for (var r0 in [2.0, 1.5])
            if (rr == 0 && size(rim) > 0 && attempt(context, id + ("sfr" ~ i ~ "r" ~ round(r0 * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(rim), "radius" : r0 * millimeter, "tangentPropagation" : true }); }))
                rr = r0;
        info = info ~ "spot-face rim z" ~ PIN_Z[i] ~ " R" ~ rr ~ " (" ~ size(rim) ~ " edges); ";
        if (rr == 0) warn(context, "spot-face rim round failed at the pin z " ~ PIN_Z[i] ~ " (" ~ size(rim) ~ " edges)");
    }
    setVariable(context, "gbgPins", info);
}
annotation { "Feature Type Name" : "GbG stub test" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        setVariable(context, "gbgSkipped", "");  setVariable(context, "gbgLowR", "");
        var r = "";
        try
        {
            const cid = id + "c";
            const fx = function(t) { return (SKIN_X - Q(0, t, 0)[0]) / dirD()[0]; };
            const nose = [4.2, 229.0, 253.0, 2.0];
            const NOSE_DD = (KIT_XMAX - SKIN_X) / dirD()[0];
            var cl = [[-42.4, nose[0] - NOSE_DD, fx(-42.4) + 3.0, nose[1], nose[2], nose[3]], [-41.0, 3.0 - NOSE_DD, fx(-41.0) + 3.0, 224.0, 258.0, 3.0], [-38.5, 2.5 - NOSE_DD / 2, fx(-38.5) + 3.0, 218.0, 266.0, 5.0],
                [-33.0, 2.5, fx(-33.0) + 3.0, 213.0, 273.0, 7.0], [-27.0, 2.5, fx(-27.0) + 3.0, 209.0, 288.0, 9.0], [COL_T0, XDC - XA - COL_W, XDC + XA + COL_W, XZ[0] - COL_W, XZ[1] + COL_W, 10.0]];
            var cs = [];
            for (var c in cl) if (c[0] < COL_EXT_T - 0.5) cs = append(cs, { "t" : c[0], "cs" : rectCorners(c[1], c[2], c[3], c[4], c[5]) });
            for (var t in COL_HOLD_TS) cs = append(cs, { "t" : t, "cs" : colHold() });
            for (var t in COL_OUT_T) cs = append(cs, { "t" : t, "cs" : COL_OUT });
            colLoft(context, cid + "col", cs);
            opTransform(context, cid + "cps", { "bodies" : solids(context, cid + "col"), "transform" : shearS() });
            const outer = solids(context, cid + "col");
            const tC = SEAM_T[0] - SEAM;  const tP = SEAM_T[1] - SEAM;
            dtPrism(context, cid + "rp", [[-90.0, SEAM_ARM_T], [SEAM_ARM_D, SEAM_ARM_T], [SEAM_ARM_D, tC], [SEAM_DSTEP[0], tC], [SEAM_DSTEP[1], tP], [90.0, tP], [90.0, 80.0], [-90.0, 80.0]], 100.0, 420.0);
            opTransform(context, cid + "rpt", { "bodies" : solids(context, cid + "rp"), "transform" : shearS() });
            fCuboid(context, cid + "xt", { "corner1" : v3(SKIN_X, -400, -400), "corner2" : v3(400, 400, 800) });
            opBoolean(context, cid + "trm", { "tools" : qUnion([solids(context, cid + "rp"), solids(context, cid + "xt")]), "targets" : outer, "operationType" : BooleanOperationType.SUBTRACTION });
            const plug = plugBody(context, cid + "plug", PLUG_T0, 0.0, false);
            opTransform(context, cid + "pks", { "bodies" : plug, "transform" : shearS() });
            opBoolean(context, cid + "u", { "tools" : qUnion([outer, plug]), "operationType" : BooleanOperationType.UNION });
            const b0 = evaluateQuery(context, qContainsPoint(qBodyType(qCreatedBy(cid, EntityType.BODY), BodyType.SOLID), QS(15.0, -8.0, 228.0) * millimeter))[0];
            const cut = skinCutter(context, cid + "skc");
            opBoolean(context, cid + "skcc", { "tools" : cut, "targets" : b0, "operationType" : BooleanOperationType.SUBTRACTION });
            const body = evaluateQuery(context, qContainsPoint(qBodyType(qCreatedBy(cid, EntityType.BODY), BodyType.SOLID), QS(15.0, -8.0, 228.0) * millimeter))[0];
            var cf = "";
            for (var z in [236.0, 252.0, 300.0]) for (var t in [-36.0, -33.0, -31.0, -28.0, -24.0, -20.0, -16.0, -15.0])
            {
                var hv = "-";
                try silent { const h = evRaycast(context, { "entities" : body, "ray" : line(QS(-40.0, t, z) * millimeter, QS(1, t, z) - QS(0, t, z)), "closest" : true });  if (size(h) > 0) hv = roundToPrecision(toS(h[0].intersection / millimeter)[0] - (COL_D3B[0] + COL_D3B[1] * z), 2); }
                cf = cf ~ " z" ~ z ~ "t" ~ t ~ ":" ~ hv;
            }
            const lt = latchX(context, cid + "lx", body);
            var clash = "";
            const parts = [["button", lt.button], ["bolt", lt.bolt], ["tell", lt.tell], ["spring0", lt.springs[0]], ["spring1", lt.springs[1]], ["spring2", lt.springs[2]]];
            for (var p in parts)
            {
                var v = 0;
                for (var cc in evCollision(context, { "tools" : p[1], "targets" : body })) if (cc["type"] == ClashType.INTERFERE) { try silent { v += 1; } }
                clash = clash ~ " " ~ p[0] ~ "x car " ~ v;
            }
            for (var cc in evCollision(context, { "tools" : lt.button, "targets" : lt.bolt })) if (cc["type"] == ClashType.INTERFERE) clash = clash ~ " btn x bolt!";
            const pc = copyOf(context, cid + "pcp", lt.button);
            opTransform(context, cid + "pcm", { "bodies" : pc, "transform" : transform(-dirD() * STROKE * millimeter) });
            var np = 0;  for (var cc in evCollision(context, { "tools" : pc, "targets" : body })) if (cc["type"] == ClashType.INTERFERE) np += 1;
            clash = clash ~ " | PRESSED 8.9 btn x car " ~ np;
            var fit = "";
            for (var k = 0; k < 2; k += 1) for (var t in [-31.3, -31.0, -30.0, -29.0])
            {
                const z = BSP_Z[k];  const top = bspSeat(z) + BSP_INST + LUG_ROOF + LUG_GAP;
                var hv = "-";
                try silent { const p0 = QS(top - 0.05, t, z);  const h = evRaycast(context, { "entities" : body, "ray" : line(p0 * millimeter, vector(1, 0, 0)), "closest" : true });  if (size(h) > 0) hv = roundToPrecision(161.4 - h[0].intersection[0] / millimeter, 2) ~ "/" ~ roundToPrecision(SKIN_X - (h[0].intersection[0] / millimeter), 2); }
                var bt = "-";
                try silent { const p0 = QS(top - 0.05, t, z);  const hs = evRaycast(context, { "entities" : body, "ray" : line(p0 * millimeter, vector(1, 0, 0)), "closest" : false });  if (size(hs) > 1) bt = roundToPrecision((hs[1].intersection[0] - hs[0].intersection[0]) / millimeter, 2); }
                fit = fit ~ " z" ~ z ~ "t" ~ t ~ " skin " ~ bt;
            }
            for (var k = 0; k < 2; k += 1)
            {
                const z = BSP_Z[k];  var hv = "-";
                try silent { const p0 = QS(bspSeat(z) + 0.05, BSP_T, z);  const hs = evRaycast(context, { "entities" : body, "ray" : line(p0 * millimeter, QS(0, BSP_T, z) - QS(1, BSP_T, z)), "closest" : false });  if (size(hs) > 1) hv = roundToPrecision(norm(hs[1].intersection - hs[0].intersection) / millimeter, 2); }
                fit = fit ~ " seat-skin z" ~ z ~ " " ~ hv;
            }
            var vols = "";
            for (var p in concatenateArrays([[["carrier", body]], parts])) vols = vols ~ " " ~ p[0] ~ " " ~ size(evaluateQuery(context, qBodyType(p[1], BodyType.SOLID))) ~ "/" ~ r1(evVolume(context, { "entities" : p[1] }) / millimeter ^ 3);
            var lowR = "";  try silent { lowR = getVariable(context, "gbgLowR"); }
            r = "BUTTON " ~ lt.info ~ " |" ~ vols ~ " | CLASH" ~ clash ~ " | FIT" ~ fit ~ " | CHILD (d' - D3b line)" ~ cf ~ " | LOWR [" ~ lowR ~ "]";
            const ax = pinAxis(1);  const cS = QS(XD[1] + XCLR, PIN_T, 244.0);  const fp = cS + ax * 8.0;  const ah = normalize(vector(ax[0], ax[1], 0));
            const cc = fp - ah * 60.0;
            fCylinder(context, id + "w", { "bottomCenter" : v3(cc[0], cc[1], 190.0), "topCenter" : v3(cc[0], cc[1], 300.0), "radius" : 60.0 * millimeter });
            pinHoles(context, id + "ph", qCreatedBy(id + "w", EntityType.BODY), 1);
            var pins = "";  var rim = "";  try silent { pins = getVariable(context, "gbgPins");  rim = getVariable(context, "gbgPinRim"); }
            r = r ~ " | PINS " ~ rim ~ " | " ~ pins;
        }
        catch (e) { r = r ~ " THROW " ~ toString(e) ~ " stage " ~ stageOf(context); }
        var skipped = "";  try silent { skipped = getVariable(context, "gbgSkipped"); }
        println("L47D -> " ~ r ~ " | skipped [" ~ skipped ~ "]");
    }, { "caseN" : -1 });
