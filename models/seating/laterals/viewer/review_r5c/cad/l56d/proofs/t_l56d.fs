FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");

// ---------------- chair / wing-tip frame (v1.1) ----------------
export const P0 = [131.3, 80.7];  export const AXH = [0.79577626, 0.60559074];  export const TH = [-0.6083053, 0.79370313];
export const D_SHIFT = 2.0;
export const Z0 = 227.8;  export const SHEAR = [0.8 / 32.9, 2.7 / 32.9];  export const ZREF = 244.25;
export const LD = 0.0565;  export const LT = 0.069;  export const ZC = 227.0;        // blade lean (measured on the original wing, gen_r5.py)
export const C = 227.0;                                                // arm mount height (r5b arm path starts here)
export const T_FRONT = -14.27;                                         // the wing's leading-edge face (S), measured on the original
// ---------------- mount X (S frame; plug local frame = S at the seated pose) ----------------
export const XD = [2.5, 19.5];  export const XZ = [210.0, 300.0];  export const XT_END = 10.0;     // plug 17 x 90 stadium, mouth to t' 10
export const XDC = 11.0;  export const XA = 8.5;  export const XZC = 255.0;
export const XCLR = 0.35;  export const LIPC = 0.25;  export const WEDGE = 1.5;  export const WEDGE_L = 6.0;
// ---------------- arm (v1.1 path) ----------------
export const TAPER_T = -14.0;  export const DC = 9.4;  export const YEND = 35.0;  export const ARM_HOLD = 8.0;   // lane 17: LOW arms run level for 8 mm before the drop (arm-rest clearance)
export const ARM_W = 22.0;  export const ARM_H = 31.0;  export const ARM_H_END = 30.0;  export const ARM_R = 10.5;  export const GROW = 3.0;  export const ROOT_R = 2.5;  export const ARM_ROOT_RS = [6.0, 5.0, 4.0, 3.0, 2.5, 2.0, 1.5];   // lane 47 (#11): LO carriers (the arm leaves the collar bottom): the largest blend that works, R6 first; HI keeps ROOT_R (MCP A: R4+ left 3 sliver edges on the small nose cap)   // arm root round (the 22 x 31 arm leaves 2.5 of nose face on the long arm)

// ---------------- small helpers ----------------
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
// S-frame point -> world (mm vector)
export function QS(d is number, t is number, z is number) returns Vector { return Q(d + LD * (z - ZC), t + LT * (z - ZC), z); }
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
// polygon (d, t) of the tip frame extruded over z (unsheared)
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
export function stage(context is Context, st is string)
{
    var prev = "";
    try silent { prev = getVariable(context, "gbgStage"); }
    const parts = splitIntoCharacters(prev);
    if (size(parts) > 2000) { var t = ""; for (var i = size(parts) - 1500; i < size(parts); i += 1) t = t ~ parts[i]; prev = t; }
    setVariable(context, "gbgStage", prev ~ " | " ~ st);
}
export function stageOf(context is Context) returns string { var st = "?"; try silent { st = getVariable(context, "gbgStage"); } return st; }

// ---------------- smooth geometry (lines + tangent arcs, splines, ONE loft) ----------------
export function rrProfile(context is Context, id is Id, c is Vector, nIn is Vector, w is number, h is number, r is number, hint) returns Query
{
    const n = normalize(nIn);
    var xd = hint == undefined ? cross(vector(0, 0, 1), n) : hint - n * dot(hint, n);
    if (norm(xd) < 1e-6) xd = vector(1, 0, 0);
    const sk = newSketchOnPlane(context, id, { "sketchPlane" : plane(c * millimeter, n, normalize(xd)) });
    const a = w / 2;  const b = h / 2;
    if (r >= min(a, b) - 0.06)
    {
        if (w <= h)
        {
            skArc(sk, "at", { "start" : vector(a, b - a) * millimeter, "mid" : vector(0, b) * millimeter, "end" : vector(-a, b - a) * millimeter });
            skLineSegment(sk, "l", { "start" : vector(-a, b - a) * millimeter, "end" : vector(-a, -b + a) * millimeter });
            skArc(sk, "ab", { "start" : vector(-a, -b + a) * millimeter, "mid" : vector(0, -b) * millimeter, "end" : vector(a, -b + a) * millimeter });
            skLineSegment(sk, "r", { "start" : vector(a, -b + a) * millimeter, "end" : vector(a, b - a) * millimeter });
        }
        else
        {
            skArc(sk, "ar", { "start" : vector(a - b, -b) * millimeter, "mid" : vector(a, 0) * millimeter, "end" : vector(a - b, b) * millimeter });
            skLineSegment(sk, "t", { "start" : vector(a - b, b) * millimeter, "end" : vector(-a + b, b) * millimeter });
            skArc(sk, "al", { "start" : vector(-a + b, b) * millimeter, "mid" : vector(-a, 0) * millimeter, "end" : vector(-a + b, -b) * millimeter });
            skLineSegment(sk, "b", { "start" : vector(-a + b, -b) * millimeter, "end" : vector(a - b, -b) * millimeter });
        }
        skSolve(sk);
        return qSketchRegion(id);
    }
    const rr = min(r, min(a, b) - 0.05);  const k = rr * sqrt(0.5);
    skLineSegment(sk, "t", { "start" : vector(-a + rr, b) * millimeter, "end" : vector(a - rr, b) * millimeter });
    skArc(sk, "tr", { "start" : vector(a - rr, b) * millimeter, "mid" : vector(a - rr + k, b - rr + k) * millimeter, "end" : vector(a, b - rr) * millimeter });
    skLineSegment(sk, "r", { "start" : vector(a, b - rr) * millimeter, "end" : vector(a, -b + rr) * millimeter });
    skArc(sk, "br", { "start" : vector(a, -b + rr) * millimeter, "mid" : vector(a - rr + k, -b + rr - k) * millimeter, "end" : vector(a - rr, -b) * millimeter });
    skLineSegment(sk, "b", { "start" : vector(a - rr, -b) * millimeter, "end" : vector(-a + rr, -b) * millimeter });
    skArc(sk, "bl", { "start" : vector(-a + rr, -b) * millimeter, "mid" : vector(-a + rr - k, -b + rr - k) * millimeter, "end" : vector(-a, -b + rr) * millimeter });
    skLineSegment(sk, "l", { "start" : vector(-a, -b + rr) * millimeter, "end" : vector(-a, b - rr) * millimeter });
    skArc(sk, "tl", { "start" : vector(-a, b - rr) * millimeter, "mid" : vector(-a + rr - k, b - rr + k) * millimeter, "end" : vector(-a + rr, b) * millimeter });
    skSolve(sk);
    return qSketchRegion(id);
}
export function sec(c is Vector, n is Vector, w is number, h is number, r is number) returns map
{
    return { "c" : c, "n" : n, "w" : w, "h" : h, "r" : r, "x" : undefined };
}
export function rrLoft(context is Context, id is Id, secs is array, tanStart is boolean, tanEnd is boolean)
{
    var profs = [];
    for (var i = 0; i < size(secs); i += 1)
        profs = append(profs, rrProfile(context, id + ("p" ~ i), secs[i].c, secs[i].n, secs[i].w, secs[i].h, secs[i].r, secs[i].x));
    var di = [];
    if (tanStart) di = append(di, { "profileIndex" : 0, "vector" : normalize(secs[0].n), "magnitude" : 1, "tangentToPlane" : false });
    if (tanEnd) di = append(di, { "profileIndex" : size(secs) - 1, "vector" : normalize(secs[size(secs) - 1].n), "magnitude" : 1, "tangentToPlane" : false });
    var def = { "profileSubqueries" : profs, "bodyType" : ToolBodyType.SOLID };
    if (size(di) > 0) def.derivativeInfo = di;
    try { opLoft(context, id + "loft", def); }
    catch (e) { throw regenError("Side pad: smooth loft failed at " ~ toString(id) ~ " (" ~ size(secs) ~ " sections): " ~ toString(e)); }
    var sks = [];
    for (var i = 0; i < size(secs); i += 1) sks = append(sks, qCreatedBy(id + ("p" ~ i), EntityType.BODY));
    opDeleteBodies(context, id + "dsk", { "entities" : qUnion(sks) });
}

// =============================================== ARM PATH (v1.1) ===============================================
export function armPath(c is number, zp is number) returns map
{
    const st = Q(DC, TAPER_T, c);
    const h0 = -dirT();
    const th0 = atan2(h0[1], h0[0]) / radian;
    const R = (YEND - st[1]) / (sin((th0 - PI / 2) * radian) - 1);
    const Cc = [st[0] + R * cos((th0 - PI / 2) * radian), st[1] + R * sin((th0 - PI / 2) * radian)];
    const L = R * (th0 + PI);
    const dz = zp - c;
    // lane 17 (arm-rest clearance, review finding 3): LOW arms hold their height for the first ARM_HOLD of the path, then drop
    // (S-LO 11.7 -> ~12.5 mm to the arm rest; L-LO 7.5 -> ~8.8, its 12 needs a wider path: PROGRESS session 18). HIGH arms unchanged.
    const u0 = dz < 0 ? ARM_HOLD : 0;
    const thv = 2 * atan(abs(dz) / (L - u0)) / radian;
    const Rv = (L - u0) / (2 * sin(thv * radian));
    return { "st" : st, "th0" : th0, "R" : R, "C" : Cc, "L" : L, "dz" : dz, "Rv" : Rv, "c" : c, "h0" : h0, "u0" : u0 };
}
export function armAt(p is map, u is number) returns map
{
    if (u < 0) return { "p" : vector(p.st[0] + p.h0[0] * u, p.st[1] + p.h0[1] * u, p.c), "t" : p.h0 };
    const th = p.th0 - u / p.R;
    const x = p.C[0] + p.R * cos((th + PI / 2) * radian);
    const y = p.C[1] + p.R * sin((th + PI / 2) * radian);
    var zz = 0;  var sl = 0;
    const v = max(0, u - p.u0);  const Lv = p.L - p.u0;
    if (v <= Lv / 2)
    {
        const ph = asin(min(v / p.Rv, 1)) / radian;
        zz = p.Rv * (1 - cos(ph * radian));  sl = tan(ph * radian);
    }
    else
    {
        const ph = asin(min((Lv - v) / p.Rv, 1)) / radian;
        zz = abs(p.dz) - p.Rv * (1 - cos(ph * radian));  sl = tan(ph * radian);
    }
    const s = p.dz < 0 ? -1 : 1;
    return { "p" : vector(x, y, p.c + s * zz), "t" : normalize(vector(cos(th * radian), sin(th * radian), s * sl)) };
}
// arm section centre (grown GROW toward the inside of the bend)
export function armCentre(p is map, u is number) returns Vector
{
    const a = armAt(p, u);
    var inw = normalize(vector(p.C[0] - a.p[0], p.C[1] - a.p[1], 0));
    if (u < 0) inw = normalize(vector(p.C[0] - p.st[0], p.C[1] - p.st[1], 0));
    return a.p + inw * GROW;
}
// loft between two (d', z) polygons in the planes t' = t0 and t' = t1 (S frame), then sheared into the leaned frame
// S box (sheared)
export function sBox(context is Context, id is Id, d0, d1, t0, t1, z0, z1) returns Query
{
    tipBox(context, id, d0, d1, t0, t1, z0, z1);
    opTransform(context, id + "sh", { "bodies" : qCreatedBy(id + "b", EntityType.BODY), "transform" : shearS() });
    return qCreatedBy(id + "b", EntityType.BODY);
}
// stadium (d', z) sketch on the plane t' = t (S-as-F), half width a, half height hz, centred on (XDC, XZC); tear = 45 deg roof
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
// plug blade (UNSHEARED): stadium (XA + grow) x (45 + grow) from t' t0 to XT_END + grow, guide-wedge taper WEDGE over the last
// WEDGE_L (one smooth loft, tangent to the straight part), rear edge round R3 (warning if it fails). Returns the solid.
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



// =============================================== KIT X (r5c) ===============================================
// Carrier = prismatic plug (17 x 90 stadium, straight push, no turn) with the bolt channel, the bar slot (3 web slots between 2
// fixed ribs) and the button well + collar (plug + 4.5 all round; parent side = ONE facet: the plug face plane d' 19.5 faired into
// the |x| 164.5 face) + r5b arm + tenon; the collar ends at the 5.5 mm NECK in front of the wing. Separate parts (lane 26, two-part
// direct press): BOLT (+ its spring) and BUTTON (cap flush in the facet + skirt + bar of 3 webs + tip bar, 2 snap arms; + its
// spring), the orange TELL strip, 2 x the ONE spring type (STOCK Lee Spring CI 012EG 13 M, music wire OD 5.54 x 0.30 x 44.45, reference), 2 x M3x20 DIN 7991 (lane 37, was M5) + 2 x M3
// nut (reference), 2 x flush cone caps.
export const PLUG_T0 = T_FRONT - 8.0;                                         // plug body starts inside the collar
// lane 47: COL_DL removed (the spline loft carries the collar to the wing outline)
// lane 46: COL_ROLL (lane 37 roll cutters R4.5) removed: the loft carries the roll (COL_DL)
// lane 47 (D-sp-021/022, audit #1 #2 #7 #8): the collar is ONE smooth loft of closed-spline sections (COL_N points of a rounded
// polygon, uniform arc length, every section starting on its parent side at mid-height), so no section seams / facet lines run
// down the collar. Its rear stations COL_OUT_T = the wing's leading-face outline (concepts/S dims.json collar_rear_outline_proposed,
// the ps1d wing section at t' -13.5; clipped at z 204.5 like the approved mock-up; the parent side pushed out to d' 26.5 so the
// skin plane x SKIN_X makes the parent face to the seam). [d', z, corner R], counter-clockwise from the child-bottom corner.
// COL_DL (the lane 41 rear roll) is removed (lane 47).
export const COL_N = 96;
export const COL_OUT = [[-6.7, 204.5, 2.5], [14.9, 204.5, 4.0], [26.5, 212.5, 2.0], [26.5, 304.0, 2.0], [8.3, 320.0, 3.0], [-7.05, 317.1, 3.0]];   // l56d: top 333.6 -> 320 (owner, height study: z > 300 x 0.595; plug roof 303.5 keeps >= 6.5 of wall at d' 19.5)
export const COL_OUT_T = [-13.0];   // lane 47 MCP A: two equal stations (-14 / -12.5) met the rear face at 54 deg (seam R1.5 failed): ONE station 1.2 behind the seam with the loft's end tangent along t' (COL_END_MAG), so the side runs into the seam parallel to the wing's sides
export const COL_END_MAG = 1.0;
// lane 47 (S3 + lead): the collar's child half holds the wing outline straight forward from the seam to COL_EXT_T (one parameter),
// child face on the D3b tip-tangent plane d' = COL_D3B[0] + COL_D3B[1] z (+ COL_D3B_IN inside it), tapering to the seam outline
// (COL_OUT, child d' ~ -6.06 - 0.00305 z) over the last stations; in front of COL_EXT_T the loft blends into the nose / arm.
// l56d (design lane; l54 E fin + owner D mark / wavy top): NO blend stations. The l47-l54 front (hold outline scaled 0.45 -> 1 over
// 3-4 mm) made a flat start cap whose loft sides flared almost parallel to it: the cap loop took no round R3..1.0 on LO (l54 t_fin
// A-D) and the scaled stations rang 1.6 mm over the hold top (z 334.3 at t' -31). Now the collar is the hold section carried straight
// forward to COL_NOSE_T0 (same section at every front station: nothing to overshoot) and its front is CUT by colNoseCutter: the
// front face t' COL_FRONT_T [LO, HI] with the top / bottom front corners rounded R COL_NOSE_R about d' (shoulder tangents COL_NOSE_UP
// outside the outline). Every front edge is then a plane or cylinder meeting the collar sides / roof / x skin at >= 50 deg all
// round, so the collar rounds run round the nose in one pass (cad/l56d/PROOFS.md). The arm leaves through the face. LO and HI share
// the nose (HI was -35 only because the old cap left slivers from -37 on the high arm, MCP B/D: no cap now).
export const COL_NOSE_T0 = -46.0;  export const COL_FRONT_T = [-37.0, -37.0];  export const COL_NOSE_R = 12.0;  export const COL_NOSE_UP = 4.0;  export const COL_NOSE_TR = -5.0;
export const COL_EXT_T = -33.0;  export const COL_HOLD_TS = [-33.0, -28.0, -23.0, -18.0];  export const COL_D3B = [-6.53, -0.00323];  export const COL_D3B_IN = 0.05;
export const COL_Z1 = 340.0;                                          // lane 47: the collar-round boxes reach the outline's top (l56d: z 320)
// lane 47 (D-sp-021: NECK 5.5 -> SEAM): the collar's rear face copies the wing's leading face (two levels, ps1d: t' SEAM_T[0] for
// d' < SEAM_DSTEP[0], SEAM_T[1] for d' > SEAM_DSTEP[1], a ramp between) SEAM in front of it (concepts/S PROOFS A: nose overtravel
// +0.28, pull-back -0.20). The LO arm below d' SEAM_ARM_D keeps the old rear plane t' -20.0 (outside the wing outline).
export const SEAM = 0.40;  export const SEAM_T = [-14.3, -13.8];  export const SEAM_DSTEP = [9.0, 10.0];  export const SEAM_ARM_D = -7.6;  export const SEAM_ARM_T = -20.0;
export const SEAM_EDGE_R = [1.5];                                     // the collar's rear edge (both sides R1.5: an even soft V, lead D-sp-022)
export const FACET_ON = false;                                        // lane 47 (#7): no 37 deg button facet: the parent face is the skin plane to the seam
// lane 39 (D-sp-016, lane 38 FLUSH SKIN): the collar + button parent side = the wing's skin plane x <= SKIN_X (wing face at the mouth
// 161.5: step -0.1..-0.4) in front of SKIN_T, meeting the button facet d' PATCH_D in an R SKIN_R crease (t' ~ -20.6), instead of the
// |x| 164.5 face (the +1.4..+3.0 ledge at the joint, l38/step_before_after.log). The skin cut runs on the WHOLE carrier (the plug's
// front reaches t' -22.3, in front of the crease); the button's top is the cut carrier (flush by construction).
export const SKIN_X = 161.4;  export const SKIN_T = -14.6;  export const SKIN_R = 8.0;
// lane 39: the skin CUTTER (world solids, built under id): x >= SKIN_X plus the R SKIN_R crease blend made by CUTTING (the spandrel
// between the x plane, the facet plane d' PATCH_D and their R SKIN_R round, extruded along the crease line), minus the region
// t' >= SKIN_T. A fillet cannot make this round: the new crease (t' ~ -20.6) lies 1.2 in front of the collar's rear face, so the
// facet strip is narrower than the R8 set-back (2.7) at the collar ears (MCP stub l39: R8 / R5 / R3 fillets all failed). Exact
// planes (lane 38 l38/skin.py Kr): n1 = world x, n2 = grad d' (toS is affine).
export function skinCutter(context is Context, id is Id) returns Query { return skinCutterX(context, id, SKIN_X); }
export function skinCutterX(context is Context, id is Id, SX is number) returns Query
{
    if (!FACET_ON)
    {   // lane 47: no facet: the cutter is the x >= SX half-space in front of SKIN_T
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
    const CC = ((c1 - R) * cross(n2, u) + (c2 - R) * cross(u, n1) + dot(u, p0) * cross(n1, n2)) / dot(n1, cross(n2, u));   // n1.CC = c1 - R, n2.CC = c2 - R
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
// ---- lane 27: latch (lane 26 l26/final.py + sketch_twopart_8cb5.png), S frame, LATCHED; Q frame built, sheared with the kit
export const PATCH_D = XD[1];                                           // the button facet = the plug's parent face plane d' 19.5 (37 deg to the |x| 164.5 face)
// convex edges of `body` whose midpoint lies in the S box (d0..d1, t0..t1, z0..z1); smooth edges never count
export function convexIn(context is Context, body is Query, b is array, sx is number) returns array
{
    var out = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        var q = [0, 0, -1e9];                                            // lane 27: an odd edge is skipped, never fails the build
        try { if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX) { const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  q = toS(vector(sx * o[0], o[1], o[2])); } } catch (err) { guardFail(context, "convexIn edge scan" ~ " " ~ toString(err), e); }
        if (q[0] > b[0] && q[0] < b[1] && q[1] > b[2] && q[1] < b[3] && q[2] > b[4] && q[2] < b[5]) out = append(out, e);
    }
    return out;
}

// l52d (item 8): the collar-box rounds minus the tenon's own edges. Since lane 34 the tenon is joined BEFORE the collar rounds and its
// tip edges (d' -45..-34, t' -29..-15, z 171..195) fall in the collar box: the round (R2, tangent-propagated round the tip loop) cut the
// carbon-pin skin to 0.77..1.00 over the last 2 mm (carbon_skin 1.00 since fs37d; l16/l17 1.50/1.40). The tenon is hidden in the depth
// piece's sleeve (lane 8: 'not round the tenon'), so its edges take no round. Away from the tip the skin is 1.85 (stl_l51, ray probe).
export function convexInK(context is Context, body is Query, b is array, sx is number, cid is Id) returns array
{
    const ten = qCreatedBy(cid + "ten", EntityType.FACE);
    var out = [];
    for (var e in convexIn(context, body, b, sx))
        if (size(evaluateQuery(context, qIntersection([qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE), ten]))) == 0) out = append(out, e);
    return out;
}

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
// l56d: the collar stations: the hold outline from COL_NOSE_T0 to the last hold station, then the wing outline (no front blend)
export function colStations(zs is number) returns array
{
    var cs = [{ "t" : COL_NOSE_T0, "cs" : colHold() }];
    for (var t in COL_HOLD_TS) cs = append(cs, { "t" : t, "cs" : colHold() });
    for (var t in COL_OUT_T) cs = append(cs, { "t" : t, "cs" : COL_OUT });
    return cs;
}
// l56d: the NOSE CUTTER (Q, unsheared, solids under id): everything in front of the front face t' COL_FRONT_T, with the face's top /
// bottom corners rounded R COL_NOSE_R (cylinders along d', tangent COL_NOSE_UP above / below the outline's z range, so they meet
// the roof at >= 50 deg instead of tangent), extruded over d' -60..60. Bands above / below the outline and behind COL_NOSE_TR
// close the region without touching the collar.
export function colNoseCutter(context is Context, id is Id, zs is number) returns Query
{
    const tf = zs < 0 ? COL_FRONT_T[1] : COL_FRONT_T[0];
    var z0 = 1e9;  var z1 = -1e9;  for (var p in COL_OUT) { z0 = min(z0, p[1]);  z1 = max(z1, p[1]); }
    const zb = z0 - COL_NOSE_UP;  const zt = z1 + COL_NOSE_UP;  const R = COL_NOSE_R;  const tr = COL_NOSE_TR;  const k = R * (1 - sqrt(0.5));
    if (tf + R >= tr - 1 || zt - R <= zb + R) throw regenError("collar nose cutter: COL_FRONT_T " ~ tf ~ " / COL_NOSE_R " ~ R ~ " do not fit");
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(Q(-60.0, 0, 0) * millimeter, dirD(), dirT()) });   // 2D = (t', z)
    const pa = [[-90.0, zb - 40.0], [-90.0, zt + 40.0], [tr, zt + 40.0], [tr, zt], [tf + R, zt]];
    for (var i = 0; i + 1 < size(pa); i += 1)
        skLineSegment(sk, "l" ~ i, { "start" : vector(pa[i][0], pa[i][1]) * millimeter, "end" : vector(pa[i + 1][0], pa[i + 1][1]) * millimeter });
    skArc(sk, "at", { "start" : vector(tf + R, zt) * millimeter, "mid" : vector(tf + k, zt - k) * millimeter, "end" : vector(tf, zt - R) * millimeter });
    skLineSegment(sk, "lf", { "start" : vector(tf, zt - R) * millimeter, "end" : vector(tf, zb + R) * millimeter });
    skArc(sk, "ab", { "start" : vector(tf, zb + R) * millimeter, "mid" : vector(tf + k, zb + k) * millimeter, "end" : vector(tf + R, zb) * millimeter });
    const pb = [[tf + R, zb], [tr, zb], [tr, zb - 40.0], [-90.0, zb - 40.0]];   // ends at pa[0]: one closed loop
    for (var i = 0; i + 1 < size(pb); i += 1)
        skLineSegment(sk, "m" ~ i, { "start" : vector(pb[i][0], pb[i][1]) * millimeter, "end" : vector(pb[i + 1][0], pb[i + 1][1]) * millimeter });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : dirD(), "endBound" : BoundingType.BLIND, "endDepth" : 120.0 * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
    const q = solids(context, id);
    if (size(evaluateQuery(context, q)) != 1) throw regenError("collar nose cutter: " ~ size(evaluateQuery(context, q)) ~ " solids (expected 1)");
    return q;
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
// lane 47: ONE loft through closed fitted splines (stations { t, cs }), sketched in Q on planes normal to t' (sheared by the caller)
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

// ---- stub test feature (stub_l56d.fs) ----
// ---- l56d stub (cad/l56d/proofs/stub_l56d.fs) ----
// The carrier's collar chain of buildCarrierX up to collar round 2 (before the latch): plug (no K cuts / pins / bands), collar loft
// (+ the l56d nose cut), arm, union, arm root round, rear seam prism + x skin trim, plug union, skin cut, collar round, seam round,
// neck-cut round, round 2. Then: every convex edge >= 10 deg left in the collar box (= the D1 re-check, latch not built), the
// low-R list, the top profile (rays down at d' 8.3 / 0 / 20, t' -40..-14) and the world x max. mode "old" = the l53/l54 collar
// (COL_OUT top 333.6, blend stations from t' -37 / -35): the negative control (l54 t_fin A: the LO cap edge takes no round).
export const O_OUT = [[-6.7, 204.5, 2.5], [14.9, 204.5, 4.0], [26.5, 212.5, 2.0], [26.5, 306.7, 2.0], [8.3, 333.6, 3.0], [-7.05, 328.8, 3.0]];
export function oHold() returns array
{
    var k = [];
    for (var j = 0; j < size(O_OUT); j += 1) { const p = O_OUT[j];  k = append(k, (j == 0 || j == size(O_OUT) - 1) ? [COL_D3B[0] + COL_D3B[1] * p[1] + COL_D3B_IN, p[1], p[2]] : p); }
    return k;
}
export function oStations(zs is number) returns array
{
    const t0 = zs < 0 ? -35.0 : -37.0;
    var cs = [];
    for (var b in [[-37.0, 0.45], [-35.0, 0.8], [-34.0, 0.95]]) if (b[0] >= t0 - 0.01)
    {
        var k = [];  for (var p in oHold()) k = append(k, [5.0 + (p[0] - 5.0) * b[1], 245.0 + (p[1] - 245.0) * b[1], max(1.5, p[2] * b[1])]);
        cs = append(cs, { "t" : b[0], "cs" : k });
    }
    for (var t in COL_HOLD_TS) cs = append(cs, { "t" : t, "cs" : oHold() });
    for (var t in COL_OUT_T) cs = append(cs, { "t" : t, "cs" : O_OUT });
    return cs;
}
export function sEdges(context is Context, es is array, n is number) returns string
{
    var s = "";  var k = 0;
    for (var e in es)
    {
        k += 1;  if (k > n) break;
        var q = [0, 0, 0];  var a = -1;  var l = 0;
        try silent { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);  a = edgeDihedral(context, e);  l = evLength(context, { "entities" : e }) / millimeter; }
        s = s ~ "(" ~ r1(q[0]) ~ " " ~ r1(q[1]) ~ " " ~ r1(q[2]) ~ " L" ~ r1(l) ~ " " ~ round(a) ~ "d)";
    }
    return s;
}
export function topZ(context is Context, body is Query, d is number, t is number) returns number
{
    const o = QS(d, t, 360.0);  const u = normalize(QS(d, t, 200.0) - o);
    var zt = -1;
    try silent { for (var h in evRaycast(context, { "entities" : body, "ray" : line(o * millimeter, u), "closest" : false })) zt = max(zt, h.intersection[2] / millimeter); }
    return zt;
}
// l56d CAD run 2: re-resolve the carrier after each round stage (run 2: evBox3d(body) CANNOT_COMPUTE_BBOX = stale query; a stale
// body also makes convexInK return 0 edges, i.e. a FALSE "LEFT 0")
export function carrierAt(context is Context, id is Id) returns Query
{
    return one(context, qContainsPoint(qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID), QS(15.0, -8.0, 228.0) * millimeter), "carrier after rounds");
}
export function stubCarrier(context is Context, id is Id, zs is number, drop is number, mode is string) returns string
{
    const zp = C - zs * drop;
    const plug = plugBody(context, id + "plug", PLUG_T0, 0.0, false);
    opTransform(context, id + "pks", { "bodies" : plug, "transform" : shearS() });
    if (mode == "old") colLoft(context, id + "col", oStations(zs));
    else
    {
        colLoft(context, id + "col", colStations(zs));
        opBoolean(context, id + "ncx", { "tools" : colNoseCutter(context, id + "ncut", zs), "targets" : solids(context, id + "col"), "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, solids(context, id + "col"))) != 1) throw regenError("nose cut: " ~ size(evaluateQuery(context, solids(context, id + "col"))) ~ " solids");
    }
    opTransform(context, id + "cps", { "bodies" : solids(context, id + "col"), "transform" : shearS() });
    const p = armPath(C, zp);
    var secs = [];
    const us = [-5.0, 0.0, p.L / 6, 2 * p.L / 6, 3 * p.L / 6, 4 * p.L / 6, 5 * p.L / 6, p.L];
    for (var i = 0; i < size(us); i += 1) secs = append(secs, sec(armCentre(p, us[i]), armAt(p, us[i]).t, ARM_W, i <= 3 ? ARM_H : ARM_H_END, ARM_R));
    rrLoft(context, id + "arm", secs, true, true);
    const oq = qUnion([solids(context, id + "col"), solids(context, id + "arm")]);
    opBoolean(context, id + "ou", { "tools" : oq, "operationType" : BooleanOperationType.UNION });
    const outer = one(context, oq, "collar + arm");
    var rootE = [];
    for (var e in evaluateQuery(context, qIntersection([qOwnedByBody(outer, EntityType.EDGE), qAdjacent(qCreatedBy(id + "arm", EntityType.FACE), AdjacencyType.EDGE, EntityType.EDGE)])))
        if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONCAVE) rootE = append(rootE, e);
    const rr = size(rootE) > 0 ? roundEdgesR(context, id + "ar", rootE, "arm root round", 1, zs > 0 ? ARM_ROOT_RS : [ROOT_R, 2.0, 1.5]) : 0;
    const tCut = T_FRONT - 0.3;   // stub: the wing's front at the mouth (rayS on the wing in the build)
    {
        const tC = SEAM_T[0] - SEAM;  const tP = SEAM_T[1] - SEAM;
        dtPrism(context, id + "rp", [[-90.0, SEAM_ARM_T], [SEAM_ARM_D, SEAM_ARM_T], [SEAM_ARM_D, tC], [SEAM_DSTEP[0], tC], [SEAM_DSTEP[1], tP], [90.0, tP], [90.0, 80.0], [-90.0, 80.0]], 100.0, 420.0);
        opTransform(context, id + "rpt", { "bodies" : solids(context, id + "rp"), "transform" : shearS() });
        fCuboid(context, id + "xt", { "corner1" : v3(SKIN_X, -400, -400), "corner2" : v3(400, 400, 800) });
        opBoolean(context, id + "trm", { "tools" : qUnion([solids(context, id + "rp"), solids(context, id + "xt")]), "targets" : outer, "operationType" : BooleanOperationType.SUBTRACTION });
    }
    var outerB = outer;
    {
        var big = undefined;  var bv = 0;  var crumbs = [];
        for (var b in evaluateQuery(context, qBodyType(qUnion([outer, qCreatedBy(id + "col", EntityType.BODY), qCreatedBy(id + "arm", EntityType.BODY)]), BodyType.SOLID)))
        { const v = evVolume(context, { "entities" : b }) / millimeter ^ 3;  if (v > bv) { if (big != undefined) crumbs = append(crumbs, big);  big = b;  bv = v; } else crumbs = append(crumbs, b); }
        if (size(crumbs) > 0) opDeleteBodies(context, id + "dcr", { "entities" : qUnion(crumbs) });
        outerB = big;
    }
    opBoolean(context, id + "cu", { "tools" : qUnion([outerB, plug]), "operationType" : BooleanOperationType.UNION });
    var body = one(context, qContainsPoint(qBodyType(qUnion([outerB, plug]), BodyType.SOLID), QS(15.0, -8.0, 228.0) * millimeter), "carrier");
    {
        const SK = id + "skc";
        const cut = skinCutter(context, SK);
        opBoolean(context, SK + "c", { "tools" : cut, "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
        const all = evaluateQuery(context, qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID));
        const main = evaluateQuery(context, qContainsPoint(qUnion(all), QS(15.0, -8.0, 228.0) * millimeter));
        if (size(main) != 1) throw regenError("after the skin cut " ~ size(main) ~ " solids hold the plug point");
        var crumbs = [];  for (var b in all) if (size(evaluateQuery(context, qIntersection([b, main[0]]))) == 0) crumbs = append(crumbs, b);
        if (size(crumbs) > 0) opDeleteBodies(context, SK + "dcr", { "entities" : qUnion(crumbs) });
        body = main[0];
    }
    const cbx = [-40.0, 30.0, -44.0, tCut + 1.0, 165.0, COL_Z1];   // l56d CAD run: was "box" (FS reserved word: compile "no features found", cf. l41)
    var ce = convexInK(context, body, cbx, 1, id);
    var ceA = [];  var ceC = [];  var ceR = [];
    for (var e in ce) { var q = [0, 0, 0];  try { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "split " ~ toString(err), e); }  if (q[1] > SEAM_T[0] - SEAM - 0.6) ceR = append(ceR, e); else if ((q[0] < -2.0 && q[0] < COL_OUT[0][0] - 0.5) || q[2] < 195.0) ceA = append(ceA, e); else ceC = append(ceC, e); }
    const cr = size(ceC) > 0 ? roundEdgesR(context, id + "cr", ceC, "collar round", 1, [3.0, 2.5, 2.0, 1.5]) : 0;
    body = carrierAt(context, id);
    var rq = [];
    for (var e in convexInK(context, body, cbx, 1, id)) { var q = [0, 0, 0];  try { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "seam scan " ~ toString(err), e); }  if (q[1] > SEAM_T[0] - SEAM - 0.6) rq = append(rq, e); }
    const seamR = size(rq) > 0 ? roundEdgesR(context, id + "csr", rq, "collar seam edge", 1, SEAM_EDGE_R) : 0;
    body = carrierAt(context, id);
    const crA = size(ceA) > 0 ? roundEdgesR(context, id + "cra", ceA, "neck cut on the arm round", 1, [2.0, 1.5]) : 0;
    body = carrierAt(context, id);
    var post = [];
    for (var e in convexInK(context, body, cbx, 1, id)) { var a = -1;  try { a = edgeDihedral(context, e); } catch (err) { guardFail(context, "dihedral r2 " ~ toString(err), e); }  if (a < 0 || a >= 10) post = append(post, e); }
    const r2 = size(post) > 0 ? roundEdgesR(context, id + "cr2", post, "collar round 2", 1, [1.5, 1.0]) : -1;
    body = carrierAt(context, id);
    var left = [];
    for (var e in convexInK(context, body, cbx, 1, id)) { var a = -1;  try silent { a = edgeDihedral(context, e); }  if (a < 0 || a >= 10) left = append(left, e); }
    var tz = "";
    for (var d in [8.3, 0.0, 20.0])
    {
        tz = tz ~ " d" ~ d ~ ":";
        for (var t = -40.0; t <= -14.0; t += 1.0) { const z = topZ(context, body, d, t);  tz = tz ~ (z < 0 ? " -" : " " ~ r1(z)); }
    }
    var xm = -1;  try silent { xm = evBox3d(context, { "topology" : body }).maxCorner[0] / millimeter; }   // l56d run 3: an uncaught-notice bbox failure dropped the whole console; -1 = could not look
    var vol = -1;  try silent { vol = evVolume(context, { "entities" : body }) / millimeter ^ 3; }
    var low = "";  try silent { low = getVariable(context, "gbgLowR"); }
    var sk = "";  try silent { sk = getVariable(context, "gbgSkipped"); }
    return "root R" ~ rr ~ " (" ~ size(rootE) ~ ") | collar R" ~ cr ~ " (" ~ size(ceC) ~ ") seam R" ~ seamR ~ " (" ~ size(rq) ~ ") neck R" ~ crA ~ " (" ~ size(ceA) ~ ") round2 R" ~ r2 ~ " (" ~ size(post) ~ ") "
         ~ "| LEFT >=10deg " ~ size(left) ~ ": " ~ sEdges(context, left, 14) ~ " | xmax " ~ r1(xm) ~ " vol " ~ r1(vol)
         ~ "\n   lowR [" ~ low ~ "]\n   skipped [" ~ sk ~ "]\n   topZ" ~ tz;
}
annotation { "Feature Type Name" : "GbG stub l56d" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        const cases = [ { "nm" : "CTL old L-LO", "zs" : 1, "drop" : 44.0, "mode" : "old" },
                        { "nm" : "new L-LO", "zs" : 1, "drop" : 44.0, "mode" : "new" },
                        { "nm" : "new S-LO", "zs" : 1, "drop" : 22.0, "mode" : "new" },
                        { "nm" : "new L-HI", "zs" : -1, "drop" : 44.0, "mode" : "new" },
                        { "nm" : "new S-HI", "zs" : -1, "drop" : 22.0, "mode" : "new" } ];
        for (var k = 0; k < size(cases); k += 1)
        {
            if (definition.caseN >= 0 && definition.caseN != k) continue;
            const c = cases[k];
            setVariable(context, "gbgLowR", "");  setVariable(context, "gbgSkipped", "");  setVariable(context, "gbgSeams", "");
            var res = "";
            try { res = stubCarrier(context, id + ("c" ~ k), c.zs, c.drop, c.mode); }
            catch (e) { res = "THROW " ~ toString(e) ~ " stage " ~ stageOf(context); }
            println("CASE " ~ c.nm ~ " -> " ~ res);
        }
    }, { "caseN" : -1 });
