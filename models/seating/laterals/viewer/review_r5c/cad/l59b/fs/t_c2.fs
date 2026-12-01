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
// ---- lane 27 (Concept A E8, lanes 20-26): straight push, ONE bolt square to the socket's parent wall into a pocket in the grown
// parent-side bulge. S frame, latched: bolt t' BOLT[0..1], d' BOLT[2..3] (8.0 past the wall d' 19.85), z BOLT[4..5].
export const BOLT = [-2.0, 8.8, 12.9, 27.85, 230.5, 257.5];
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
// fillet that must work (visible shape): failure is an error, never skipped silently
export function mustFillet(context is Context, id is Id, edges is Query, r is number, what is string)
{
    if (size(evaluateQuery(context, edges)) == 0) throw regenError(what ~ ": no edges found");
    try { opFillet(context, id, { "entities" : edges, "radius" : r * millimeter }); }
    catch (e) { throw regenError(what ~ ": fillet " ~ r ~ " failed: " ~ toString(e)); }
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
// lane 35: lanes 32/33's detent spheres used fSphere with a Vector centre: fSphere's precondition wants a Query (MCP test: 'Precondition
// failed (definition.center is Query)', 0 bodies), and inside the kit that broke the build at 'latch: tools' ('Execution error', only
// Part 8..15 left). opSphere takes the Vector. The sphere is built AFTER the shear, centred on the sheared point (exact for a detent).
export function fSphereS(context is Context, id is Id, c is Vector, r is number)
{
    opSphere(context, id, { "center" : shearS() * (c * millimeter), "radius" : r * millimeter });
    if (size(evaluateQuery(context, qCreatedBy(id, EntityType.BODY))) != 1) throw regenError("Side pad X: detent sphere not built");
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
export function cylAx(context is Context, id is Id, p0 is Vector, p1 is Vector, r is number)
{
    fCylinder(context, id, { "bottomCenter" : p0 * millimeter, "topCenter" : p1 * millimeter, "radius" : r * millimeter });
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
// TEARDROP bore p0 -> p1, tip toward `up`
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
export function copyOf(context is Context, id is Id, q is Query) returns Query
{
    opPattern(context, id, { "entities" : q, "transforms" : [identityTransform()], "instanceNames" : ["c"] });
    return qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID);
}
export function bboxStr(context is Context, q is Query) returns string
{
    const bb = evBox3d(context, { "topology" : q });
    return "[" ~ r1(bb.minCorner[0] / millimeter) ~ "," ~ r1(bb.minCorner[1] / millimeter) ~ "," ~ r1(bb.minCorner[2] / millimeter) ~ " .. " ~ r1(bb.maxCorner[0] / millimeter) ~ "," ~ r1(bb.maxCorner[1] / millimeter) ~ "," ~ r1(bb.maxCorner[2] / millimeter) ~ "]";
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
export const KIT_XMAX = 164.5;
// lane 39 (D-sp-016, lane 38 FLUSH SKIN): the collar + button parent side = the wing's skin plane x <= SKIN_X (wing face at the mouth
// 161.5: step -0.1..-0.4) in front of SKIN_T, meeting the button facet d' PATCH_D in an R SKIN_R crease (t' ~ -20.6), instead of the
// |x| 164.5 face (the +1.4..+3.0 ledge at the joint, l38/step_before_after.log). The skin cut runs on the WHOLE carrier (the plug's
// front reaches t' -22.3, in front of the crease); the button's top is the cut carrier (flush by construction).
export const SKIN_X = 161.4;  export const SKIN_T = -14.6;  export const SKIN_R = 8.0;
// lane 39: d' of the finished skin at (t', z) in S: the facet d' PATCH_D behind the crease, the x = SKIN_X plane in front, the R SKIN_R
// blend between (edge selectors: the rim / cap / latch-inside tests are relative to this, not to the facet plane)
export function skinD(t is number, z is number) returns number
{
    const d0 = skinDx(t, z, SKIN_X);
    return podIn(QS(d0, t, z)) ? skinDx(t, z, KIT_XMAX) : d0;   // lane 46 (D-sp-020): over the pod crown the top is the A surface
}
export function skinDx(t is number, z is number, SX is number) returns number
{
    const x0 = QS(0, t, z)[0];  const xd = QS(1, t, z)[0] - x0;  const xt = QS(0, t + 1, z)[0] - x0;
    const dx = (SX - x0) / xd;  const m = -xt / xd;           // the x plane's d' here and its slope dd'/dt' (> 0)
    if (!FACET_ON) return dx;                                 // lane 47: no facet: the skin is the x plane
    const tc = t + (PATCH_D - dx) / m;  const A = atan(m);  const sb = SKIN_R * tan(A / 2);
    if (t >= tc + sb) return PATCH_D;
    if (t <= tc + sb - SKIN_R * sin(A)) return min(PATCH_D, dx);
    const u = t - (tc + sb);
    return PATCH_D - SKIN_R + sqrt(SKIN_R * SKIN_R - u * u);
}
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
// lane 46 (D-sp-020, owner: 'oval on a smooth pod'): the 12 x 24 oval button sits on a smooth raised POD; the rest of the collar is
// flush (skin x SKIN_X). The pod = the A collar (x <= KIT_XMAX, its R SKIN_R crease to the facet) kept inside a frustum whose axis is
// the skin normal (world x): a stadium (long axis z) CROWN at x POD_X[1] and a BASE on the skin x POD_X[0], ruled flanks (y 23 deg,
// z 28 deg to the skin: no shelf), centred on the button centre (S d' PATCH_D, t' STAD[0], z STAD[1]) projected along x. Sizes in
// the skin plane: crown = the 16 x 28 (t' x z) of the explainer, base = 28 x 40; a t' width w on the skin is w * POD_TY in y.
export const POD_ON = false;   // lane 47 (D-sp-021 supersedes D-sp-020): no pod
export const POD_X = [161.4, 164.6];  export const POD_X0_DEEP = 150.0;  export const POD_TY = 1.2566;          // crown plane just over the A top (164.5); dy/dt' along the skin at fixed x
export const POD_CROWN = [16.0, 28.0];  export const POD_BASE = [28.0, 40.0];  // t' width x z height (stadia)
export function podC() returns Vector { return QS(PATCH_D, STAD[0], STAD[1]); }
// world point p (mm vector) inside the pod CROWN footprint (projected along x)?
export function podIn(p is Vector) returns boolean
{
    if (!POD_ON) return false;
    const c = podC();  const a = POD_CROWN[0] * POD_TY / 2;  const hz = POD_CROWN[1] / 2 - a;
    const dy = p[1] - c[1];  const dz = max(0, abs(p[2] - c[2]) - hz);
    return dy * dy + dz * dz <= a * a;
}
// ---- lane 27: latch (lane 26 l26/final.py + sketch_twopart_8cb5.png), S frame, LATCHED; Q frame built, sheared with the kit
export const PATCH_D = XD[1];                                           // the button facet = the plug's parent face plane d' 19.5 (37 deg to the |x| 164.5 face)
export const STROKE = 8.9;  export const REL = 8.3;                            // button / bolt stroke to the hard stop (skirt on the floor); bolt clears the wall at 8.3
// lane 37 (D-sp-012 B, owner 'the nice round oval-like button'): the cap is the r5b 12 x 24 STADIUM (long axis z, t' -27..-15,
// z 232..256, semicircle ends r 6, centred t' -21 / z 244) with a thumb scoop; BTN_T = its t' extent. BTN_Z stays the bar / tip-block z
// range (= the bolt foot, z 230.5..257.5): the bar under the cap is cut to the stadium, the tip block lives in the bolt channel.
export const BTN_T = [-28.063, -16.146];  export const BTN_Z = [230.5, 257.5];  export const BTN_CLR = 0.45;   // lane 47 (D-sp-021, S/S2): the 15 x 32 oval projected along d' (t' 11.9 x z 32), gap 0.45
export const STAD = [-22.1045, 244.0, 5.9585, 20.083];   // lane 47: oval t' centre, z centre, end radius, straight length (z 228..260)
// ---- l59b: C2 (D-sp-023, owner 'ring yes, domed cap (pillow), no inner oval'; lead 2026-12-01: ring 9.5, the ring its own part
// GBG-SP-TR-r5c, snapped in after the button, captive; snap arms removed: the ring retains the button). l55d/HANDOFF.md, proofs l55e.
// The l47 oval (STAD / BTN_T / BTN_CLR) is now the hidden PLATE under the ring (well, skirt, lugs, fin); the visible CAP is a separate
// 11 x 27 stadium on the face. Face frame: the plane x = SKIN_X; u across the cap, v along its long axis (tilted CAP2[4] in the face,
// = parallel to the wing's leading edge and to the S-frame lean); s = depth below the face ALONG d' (every C2 wall is a prism along d').
export const CAP2 = [77.365, 244.0, 5.5, 8.0, 5.0];   // cap centre on the face (world y, z), end radius (11 wide), half straight length (27 long), tilt (deg)
export const C2_EDGE = [84.49, 0.0875, 226.0];        // the face's rear edge (y = a + b (z - c), l55e); the ring is clipped 0.05 in front of it
export const TRIM = [9.5, 1.8, 1.2, 0.15, 0.5];        // ring outer offset from the aperture (face), thickness along d', (unused: over the webs), seat clearance, cap gap (face)
export const DOME = [0.2, 1.1, 1.5];                   // cap top = rim DOME[0] + DOME[1] (1 - (u/5.5)^2)(1 - (v/13.5)^2) over the ring, R DOME[2] roll-off (face-aligned): crown +1.3
export const TELL2 = [3.5, 5.5, 8.5, 1.2, 0.8, 2.7];   // l55e tell: half arc length, window s0..s1 (along d'), thickness, set back behind the aperture wall, lip (strip top at s 2.8)
export const TELL2_INS = 14.0;                         // l59b: window + pocket run on down to s 14: the strip goes in from the aperture below the window, then slides UP (+d') into the pocket (end bumps TELL_SNAP click)
export const RHOOK = [19.0, 1.0, 2.5, 0.5, 8.8, 0.65, 0.15];   // l59b ring snap legs (one at each cap end, ESTIMATE): leg inner face |v|, thickness (v), half width (u), hook proud, hook catch s, flex room, clearance. L 7.0, strain 1.5 x 1.0 x 0.35 / 7^2 = 1.07 %
export const C2_FREE = 0.25;                           // l59b: latched, the plate top sits this far under the ring (the bolt stays the up-stop; kit-off the ring stops the plate). 0.45 (= HOOK_FREE) cost 12.86 N press (guide overlap shorter); 0.25 -> 12.57 N mu .2 axial (l59b/proofs/f_l59b_*.log)
export const PLATE_T1 = -16.85;                        // l59b: the plate's rear flat (t'); the well's rear wall (PLATE_T1 + BTN_CLR) ends 0.5 (face) under the ring's rear edge (was the oval's rear arc at BTN_T[1])
export const LOWZ = [-26.9, 232.5];                    // l59b: carrier low zone t' >= LOWZ[0], z < LOWZ[1]: the well there is the aperture column only (the TELL2 wall); the plate is cut flush with the cap
export const LUG_T1 = -27.36;                          // l59b: the lugs' rear t' (was BTN_T[0] + 1.0 = -27.06): >= BTN_CLR clear of the low-zone wall LOWZ[0]
// lane 47 (lead decision, NAMED EXCEPTION 'oval rear rim', like the D-sp-020 corners): the well rim along the oval's rear long edge
// (t' -15.7, z ~238-250, 20 mm) sits 1.9 mm (on the face) from the seam whose R1.5 wedge uses 3.0: it takes the largest of RIM_REAR_RS
// that fits along its whole length (S4 1: no oval move passes the force rules). Measured in the build: see gbgLowR / ACCEPTANCE.
export const RIM_REAR_RS = [1.5, 1.0, 0.75, 0.5];   // fs47b: chord 11 left 2 mm to the rim: the cap's rear wedge (53 deg) took only R1 -> 9 (3 mm)   // lane 47 (S2 d): concave dish, deepest 1.2 at the oval centre, no tilt (axis = the skin normal, world x); chords on the face: across (y), along z
// lane 47 (S2 + S3 + lead 2026-11-28): TWO button springs (the one Lee type) at t' BSP_T, z BSP_Z, installed BSP_INST (lead: 14.3); carrier
// seat = the child face (D3b plane line) + 1.2; the button carries their tops in a LUG (t' LUG_T, bore r BSP_BORE, roof LUG_ROOF 1.0
// (lead), wall LUG_WALL) that runs forward of the oval under the collar skin (gap LUG_GAP); front floor WELL_FLOOR_F under t' < RIB2[0];
// a fixed RIB at t' RIB2[0]..RIB2[1] (top RIB2[2], z RIB2[3..4]) whose -t' face guides the button's fin (FIN_CLR); the button is
// notched over it (RIB_NOTCH); the web slots are roofed between the oval and the seam (WEB_ROOF: no slots in the skin, #4)
// l59b run 2 (MCP: the lug tops at t' -32.6 rose 0.7 into the ring's 1.8 thickness = trim x button clash latched): BSP_T -29.5 -> -28.2, lug tops 0.3 under the ring; press mu .2 axial 13.20 N (accepted band 12.3-13.3), return 3.88, l59b/proofs/f_l59b_r3_*.log
// l59b (C2, l55e patch): BSP_T -24.3 -> -29.5: springs forward under the trim ring; their lug pockets rise as CHIMNEYS to the ring's underside (covered by TRIM[0] 9.5); press mu .2 axial 12.26 N (l55d proofs/f_C2_0.log)
export const BSP_T = -28.2;  export const BSP_Z = [236.0, 252.0];  export const BSP_INST = 14.3;  export const BSP_SEAT_IN = 1.2;  export const BSP_BORE = 3.1;  export const BSP_PIN = [2.2, -1.0];   // l53 (lead 2026-11-30, drop-in REAL: lugs 3 mm under the collar skin, 61 mm3, no path in): springs rearward so bore (r BSP_BORE) + lug sit inside the oval (front -27.4 > BTN_T[0] + BTN_CLR -27.61), bore rear -21.2 < RIB2[0] (no rib change); press ~13.2 N mu .2 (interp. l52d -24 13.27 / -25 12.90), accepted deviation 12.3-13.3   // was BSP_T -28.0
// l59b (l55e): LUG_T [-27.4, -21.2] -> [-32.6, -26.4] = BSP_T -+ BSP_BORE: lugsOut() true (the lugs run forward of the plate, in the chimneys)
export const LUG_T = [-31.3, -25.1];  export const LUG_ROOF = 1.0;  export const LUG_WALL = 1.0;  export const LUG_GAP = 0.3;   // l53: = the bore's t' extent, inside the oval: no lug forward of BTN_T[0], no lug pocket under the skin (lugsOut() false)   // was [-31.1, -27.6]  const LUG_ROOF = 1.0;  export const LUG_WALL = 1.0;  export const LUG_GAP = 0.3;
export const WELL_FLOOR_F = -2.0;  export const RIB2 = [-21.0, -19.35, 7.9, 237.0, 251.0];  export const FIN_CLR = 0.15;  export const RIB_NOTCH = 0.3;  export const WEB_ROOF = 1.2;
export function lugsOut() returns boolean { return LUG_T[0] < BTN_T[0]; }   // l53: a lug forward of the oval (under the skin) only if LUG_T says so
export function bspSeat(z is number) returns number { return COL_D3B[0] + COL_D3B[1] * z + COL_D3B_IN + BSP_SEAT_IN; }
export const BAR_D = [12.9, 19.2];  export const TIP = [-5.3, -2.3, 16.75];  // skirt t' BTN_T[0]..SKIRT_T1; bar d'; tip block t' and tip-bar bottom d'
export const WEBS = [[235.8, 240.1], [247.9, 252.2]];  export const WEB_T = [-15.0, -5.0];  export const WEB_CLR = 0.3;   // lane 37: 2 webs 4.3 x >= 6.8 deep in 4.9 slots (concepts/B: stall 1.02-1.16x at 6.8)
export const WEB_OPEN_T1 = -14.0;   // l53: the web-slot mouth runs through the skin to here (the carrier skin ends at t' -14.2 over the webs, stl_l51)
export const WEB_SLOT_T0 = -18.0;   // l59b: -17.0 -> -18.0 with the webs' front (PLATE_T1 - 0.65): the plate's rear is the flat PLATE_T1                                       // lane 37: the web slots start inside the stadium well (the stadium's rear arc is at t' -15.0..-15.4 over the webs)
export const RIB_T0 = -14.7;  export const RIB_T1 = -5.45;                     // the ribs (plug) run t' RIB_T0..RIB_T1 between the web slots
// lane 29 (looks: 'many lines around the button'): the CAP is carried rearward as a 2 mm PLATE over the web-slot mouths to CAP_T1, just
// under the start of the wing's mouth round (wall inner face d' 19.85 from t' -11.9, l29/mouth_probe.py), so the facet shows only the
// cap outline + its gap; under the plate the ribs are topped at RIB_LO (plate bottom - STROKE - 0.2). To keep the plug >= 2 x fuse
// at the lowered section (l29/plug_strength.py: 1.98 with the old slot floor) the web slots in the rib zone get a raised floor
// WEB_FLOOR (webs' bottom WEB_FLOOR + STROKE + 0.2): 2.02 / 2.04 x fuse at t' -11.8 / -13.27.
// lane 32 (reviews2 design-safety finding 4, PINCH): at full press the plate (t' -15..-12) returned UNDER the wing's mouth lip (the lip
// overhangs the plate's path from t' ~ -13.9: d' 20.9 at -13.5, 20.0 at -12.5; l32 PROGRESS) and closed on a 5.5 probe. The plate now
// ends 1.1 short of the lip = at the cap's own rear end (PLATE false: CAP_T1 = BTN_T[1]); the ribs run full height from RIB_T0 again
// and the 3 web slots (4.6, < 5) show in the facet between the cap and the mouth (t' -14.7 .. -12), partly under the lip.
export const PLATE = false;
export const CAP_T1 = -15.0;  export const CAP_TH = 2.0;  export const RIB_LO = XD[1] - CAP_TH - 8.9 - 0.2;  export const WEB_FLOOR = 5.3;
// lane 29 (print: the z-low hook stood 0.75 proud of the base): the button prints with its z-HIGH face on the bed; the z-high snap arm
// is inset JOG so its hook tip is flush with that face, and the well's z-high wall bulges in by JOG over the arm's t' range (the 'jog':
// a rib of the thick wall, R1.5-able). The low arm is unchanged (its hook protrudes upward in the print).
export const JOG = 0.0;  export const JOG_RAMP = 2.4;   // lane 37: NO jog: the stadium button prints on its flat -t' face (12 x 6 straight side), not on a z face   // lane 31: 3.0 -> 2.4 so the whole jog (front crossing t' -23.3 .. rear crossing -14.9) lies on the flat facet (crease band t' < ~-24.3, l31/cap_profile.log) and ends before the rib zone (RIB_T0 -14.7)
// lane 29 note:   // lane 29: jog depth; straight ramps each side of the arm's t' range (~14 deg in plan). fs29e tried 2.0: worse (rim + cap rounds fell back to R0, 7 sharp edges)
// lane 29: prism of a closed (t', z) polygon at constant d', extruded along d' from d0 to d1 (Q frame, unsheared like tipBox); the
// sketch plane is spanned by Q's t' axis and world z. Exact planes: the fitted-spline jog of fs29c broke the opening-rim rounds.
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
// lane 37: the stadium (grown by g) as a prism along d' from d0 to d1 (Q frame, like tzPolyPrism; 2 lines + 2 arcs)
export function tzStadium(context is Context, id is Id, g is number, d0 is number, d1 is number)
{
    const o = Q(d0, 0, 0);  const ex = normalize(Q(d0, 1, 0) - o);  const ez = vector(0, 0, 1);  const nn = normalize(cross(ex, ez));
    const p2 = function(t, z) { const p = Q(d0, t, z) - o;  return vector(dot(p, ex), dot(p, ez)) * millimeter; };
    const tc = STAD[0];  const r = STAD[2] + g;  const zl = STAD[1] - STAD[3] / 2;  const zh = STAD[1] + STAD[3] / 2;
    // lane 39 (print: the button prints on its -t' face; the z-end arcs left ~1.8 mm at > 45 deg over the bed): TEARDROP ends on the
    // -t' side: the arc from 45 deg is replaced by its 45 deg tangent down to the -t' line (0.08 r = 0.5 mm outside the old arc at the
    // two front corners); the well uses the same outline (+ BTN_CLR), so the gap stays even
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
// ---- l59b: C2 face-frame helpers (world mm; the C2 parts are built in world after the S shear: d' = dirD() has no z part, so a
// prism along d' is the same before and after shearS). A face section (u, v) is sketched on x = const, extruded along -x and then
// sheared y += KY (x - SKIN_X) (KY = dirD y / x): exact prisms along d' whose section ON the face plane is the sketch.
export function c2U() returns Vector { return vector(0, cos(CAP2[4] * degree), -sin(CAP2[4] * degree)); }
export function c2V() returns Vector { return vector(0, sin(CAP2[4] * degree), cos(CAP2[4] * degree)); }
export function c2O() returns Vector { return vector(SKIN_X, CAP2[0], CAP2[1]); }
export function c2KY() returns number { return dirD()[1] / dirD()[0]; }
export function c2Shear() returns Transform { return transform(matrix([[1, 0, 0], [c2KY(), 1, 0], [0, 0, 1]]), vector(0, -c2KY() * SKIN_X, 0) * millimeter); }
// world point (mm) -> [u, v, s]: projected along d' onto the face; s = depth below the face along d' (< 0 above it)
export function c2UVS(p is Vector) returns array
{
    const s = (SKIN_X - p[0]) / dirD()[0];  const r = p + dirD() * s - c2O();
    return [dot(r, c2U()), dot(r, c2V()), s];
}
export function c2EdgeU() returns number { return dot(vector(0, C2_EDGE[0] + C2_EDGE[1] * (CAP2[1] - C2_EDGE[2]) - CAP2[0], 0), c2U()); }   // u of the face's rear edge (parallel to v)
export function c2Sd(u is number, v is number, r is number, h is number) returns number { const vc = min(max(v, -h), h);  return sqrt(u * u + (v - vc) * (v - vc)) - r; }
// is the world point under the trim ring's footprint (grown g on the face), at or below the face? (its edges are hidden / flush: never rounded)
export function c2InRing(p is Vector, g is number) returns boolean
{
    const q = c2UVS(p);
    return q[2] > -0.3 && c2Sd(q[0], q[1], CAP2[2] + TRIM[4] + TRIM[0] + g, CAP2[3]) <= 0 && q[0] <= c2EdgeU() - 0.05 + TRIM[3] + g;
}
// clipped stadium sketch on the plane x = x0 (end radius r, end arcs at v = +-h, clipped at u <= uc when uc < r), extruded along -x by hx
export function c2XPrism(context is Context, id is Id, r is number, h is number, uc is number, x0 is number, hx is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(vector(x0, CAP2[0], CAP2[1]) * millimeter, vector(1, 0, 0), c2U()) });
    const P = function(u, v) { return vector(u, v) * millimeter; };
    if (uc >= r)
    {
        skLineSegment(sk, "l0", { "start" : P(-r, -h), "end" : P(-r, h) });
        skArc(sk, "a0", { "start" : P(-r, h), "mid" : P(0, h + r), "end" : P(r, h) });
        skLineSegment(sk, "l1", { "start" : P(r, h), "end" : P(r, -h) });
        skArc(sk, "a1", { "start" : P(r, -h), "mid" : P(0, -h - r), "end" : P(-r, -h) });
    }
    else
    {
        const w = sqrt(r * r - uc * uc);  const te = atan2(w, uc);  const tm = (180 * degree + te) / 2;
        skLineSegment(sk, "l0", { "start" : P(-r, -h), "end" : P(-r, h) });
        skArc(sk, "a0", { "start" : P(-r, h), "mid" : P(r * cos(tm), h + r * sin(tm)), "end" : P(uc, h + w) });
        skLineSegment(sk, "l1", { "start" : P(uc, h + w), "end" : P(uc, -h - w) });
        skArc(sk, "a1", { "start" : P(uc, -h - w), "mid" : P(r * cos(tm), -h - r * sin(tm)), "end" : P(-r, -h) });
    }
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : vector(-1, 0, 0), "endBound" : BoundingType.BLIND, "endDepth" : hx * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
// prism along d' of the clipped stadium, from s0 to s1 (s = depth below the face along d')
export function c2Prism(context is Context, id is Id, r is number, h is number, uc is number, s0 is number, s1 is number) returns Query
{
    c2XPrism(context, id, r, h, uc, SKIN_X - s0 * dirD()[0], (s1 - s0) * dirD()[0]);
    opTransform(context, id + "sh", { "bodies" : solids(context, id), "transform" : c2Shear() });
    return solids(context, id);
}
// prism along d' of a (u0..u1) x (v0..v1) rectangle, from s0 to s1
export function c2Rect(context is Context, id is Id, u0 is number, u1 is number, v0 is number, v1 is number, s0 is number, s1 is number) returns Query
{
    const x0 = SKIN_X - s0 * dirD()[0];
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(vector(x0, CAP2[0], CAP2[1]) * millimeter, vector(1, 0, 0), c2U()) });
    skRectangle(sk, "r", { "firstCorner" : vector(u0, v0) * millimeter, "secondCorner" : vector(u1, v1) * millimeter });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : vector(-1, 0, 0), "endBound" : BoundingType.BLIND, "endDepth" : (s1 - s0) * dirD()[0] * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
    opTransform(context, id + "sh", { "bodies" : solids(context, id), "transform" : c2Shear() });
    return solids(context, id);
}
// annular sector around the aperture's z-low end-arc centre (u 0, v -CAP2[3]), radii r0..r1, angle a about the face's straight-down
// direction (-z), half angle ha (rad), from s0 to s1 along d' (a loft-free build: sector sketch on the face, extruded, sheared)
export function c2Sector(context is Context, id is Id, r0 is number, r1 is number, ha is number, s0 is number, s1 is number) returns Query
{
    const x0 = SKIN_X - s0 * dirD()[0];
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(vector(x0, CAP2[0], CAP2[1]) * millimeter, vector(1, 0, 0), c2U()) });
    const a0 = atan2(-cos(CAP2[4] * degree), sin(CAP2[4] * degree));   // -z in (u, v)
    const SC = function(r, a) { return vector(r * cos(a), -CAP2[3] + r * sin(a)) * millimeter; };
    skArc(sk, "o", { "start" : SC(r1, a0 - ha * radian), "mid" : SC(r1, a0), "end" : SC(r1, a0 + ha * radian) });
    skLineSegment(sk, "e1", { "start" : SC(r1, a0 + ha * radian), "end" : SC(r0, a0 + ha * radian) });
    skArc(sk, "i", { "start" : SC(r0, a0 + ha * radian), "mid" : SC(r0, a0), "end" : SC(r0, a0 - ha * radian) });
    skLineSegment(sk, "e0", { "start" : SC(r0, a0 - ha * radian), "end" : SC(r1, a0 - ha * radian) });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : vector(-1, 0, 0), "endBound" : BoundingType.BLIND, "endDepth" : (s1 - s0) * dirD()[0] * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
    opTransform(context, id + "sh", { "bodies" : solids(context, id), "transform" : c2Shear() });
    return solids(context, id);
}
// the face point of the sector's mid radius at angle a (rad) about the low-end centre, then down s along d' (world mm): the tell bumps
export function c2SectorPt(r is number, a is number, s is number) returns Vector
{
    const a0 = atan2(-cos(CAP2[4] * degree), sin(CAP2[4] * degree)) / radian;
    return c2O() + c2U() * (r * cos((a0 + a) * radian)) + c2V() * (-CAP2[3] + r * sin((a0 + a) * radian)) - dirD() * s;
}
// the ring aperture's FACE-ALIGNED R rim (l55e: measured on the face, even all round): the tool removes, within R of the aperture
// (face) and R below the face, what lies inside a convex R round. = (aperture grown R, x-prism 0..R deep) - (a block whose inner top
// edge carries an R fillet). Not sheared (face-aligned on purpose).
export function c2RimTool(context is Context, id is Id, ra is number, R is number) returns Query
{
    c2XPrism(context, id + "pk", ra + R, CAP2[3], 99.0, SKIN_X + 3.0, 3.0 + R);
    c2XPrism(context, id + "mo", ra + R + 1.0, CAP2[3], 99.0, SKIN_X, R + 1.0);
    c2XPrism(context, id + "mi", ra, CAP2[3], 99.0, SKIN_X + 1.0, R + 3.0);
    opBoolean(context, id + "mx", { "tools" : solids(context, id + "mi"), "targets" : solids(context, id + "mo"), "operationType" : BooleanOperationType.SUBTRACTION });
    const mat = one(context, solids(context, id + "mo"), "C2 rim block");
    var top = [];
    for (var e in evaluateQuery(context, qOwnedByBody(mat, EntityType.EDGE)))
    {
        const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;
        const q = c2UVS(o);
        if (abs(o[0] - SKIN_X) < 0.01 && abs(c2Sd(q[0], q[1], ra, CAP2[3])) < 0.05) top = append(top, e);
    }
    if (size(top) != 4) throw regenError("C2 ring rim: expected the 4 inner top edges of the rim block, found " ~ size(top));
    mustFillet(context, id + "f", qUnion(top), R, "C2 ring aperture face rim R" ~ R);
    opBoolean(context, id + "x", { "tools" : mat, "targets" : solids(context, id + "pk"), "operationType" : BooleanOperationType.SUBTRACTION });
    return solids(context, id + "pk");
}
// the DOME block: a single loft through sections across u (planes normal to v), top = SKIN_X + DOME[0] + DOME[1] (1-(u/5.5)^2)(1-(v/13.5)^2)
// (FACE coords, l55e: the crown sits at the cap centre in the face view), sides / bottom flat (trimmed by the cap column)
export function c2DomeBlock(context is Context, id is Id) returns Query
{
    const a = CAP2[2];  const b = CAP2[2] + CAP2[3];
    const vs = [-b - 0.4, -b + 0.5, -11.0, -8.0, -5.0, -2.5, 0.0, 2.5, 5.0, 8.0, 11.0, b - 0.5, b + 0.4];
    var profs = [];
    for (var i = 0; i < size(vs); i += 1)
    {
        const v = vs[i];  const sid = id + ("s" ~ i);
        const sk = newSketchOnPlane(context, sid, { "sketchPlane" : plane((c2O() + c2V() * v) * millimeter, c2V(), -c2U()) });   // 2D (a, b) = (-u, x - SKIN_X)
        var pts = [];
        for (var j = 0; j <= 12; j += 1)
        {
            const u = -a - 1.0 + j * (2 * a + 2.0) / 12;
            pts = append(pts, vector(-u, DOME[0] + DOME[1] * (1 - (u / a) * (u / a)) * (1 - (v / b) * (v / b))) * millimeter);
        }
        skFitSpline(sk, "sp", { "points" : pts });
        const lo = -6.0 * millimeter;
        skLineSegment(sk, "r", { "start" : pts[12], "end" : vector(pts[12][0], lo) });
        skLineSegment(sk, "b", { "start" : vector(pts[12][0], lo), "end" : vector(pts[0][0], lo) });
        skLineSegment(sk, "l", { "start" : vector(pts[0][0], lo), "end" : pts[0] });
        skSolve(sk);
        profs = append(profs, qSketchRegion(sid));
    }
    opLoft(context, id + "lf", { "profileSubqueries" : profs, "bodyType" : ToolBodyType.SOLID });
    for (var i = 0; i < size(vs); i += 1) opDeleteBodies(context, id + ("d" ~ i), { "entities" : qCreatedBy(id + ("s" ~ i), EntityType.BODY) });
    return one(context, solids(context, id + "lf"), "C2 dome loft");
}
// the visible CAP: (face-normal column with the dome top and the R DOME[2] face-aligned roll-off) n (the column along d', s -3 .. sb)
export function c2Cap(context is Context, id is Id, sb is number) returns Query
{
    c2XPrism(context, id + "fc", CAP2[2], CAP2[3], 99.0, SKIN_X + 3.0, 3.0 + sb * dirD()[0] + 1.5);
    const fc = one(context, solids(context, id + "fc"), "C2 cap column");
    intersectInto(context, id + "dm", fc, c2DomeBlock(context, id + "db"));
    var rim = [];
    for (var e in evaluateQuery(context, qOwnedByBody(fc, EntityType.EDGE)))
    {
        const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;
        if (o[0] > SKIN_X - 0.5) rim = append(rim, e);
    }
    if (size(rim) == 0) throw regenError("C2 cap: no dome rim edges found");
    mustFillet(context, id + "rf", qUnion(rim), DOME[2], "C2 cap dome roll-off R" ~ DOME[2] ~ " (" ~ size(rim) ~ " edges)");
    intersectInto(context, id + "dc", fc, c2Prism(context, id + "dp", CAP2[2], CAP2[3], 99.0, -3.0, sb));
    return fc;
}
// lane 29: the jog outline in (t', z) for a face at zf (button: BTN_Z[1]; carrier rib: z1 = the same outline BTN_CLR further out): flat
// JOG deep over the arm's t' range, straight ramps JOG_RAMP long running 0.5 on past the face (they cross it: no tangency), closed at zc
export function jogPoly(zf is number, zc is number) returns array
{
    const a1 = SNAP[0] - 0.3;  const a2 = SNAP[1] + 0.3;  const k = JOG / JOG_RAMP;  const o = 0.5;
    return [[a1 - JOG_RAMP - o, zc], [a1 - JOG_RAMP - o, zf + k * o], [a1, zf - JOG], [a2, zf - JOG], [a2 + JOG_RAMP + o, zf + k * o], [a2 + JOG_RAMP + o, zc]];
}
// lane 28 (lead decision 1, C1 tell): the bolt FOOT is CAPTURED in the button's tip block (l28/captured.py): tip bar above (d' TIP[2]..),
// 0.7 front PLATE (t' TIP[0]..JAW[0], bears on the rib ends t' RIB_T1: the tip guide that stops the button racking when the bolt drags
// it), JAW below (d' BAR_D[0]..JAW[1]); the pocket is open to +t' and along z: bolt + button are pre-assembled by sliding the foot in
// along z, then drop in as a pair (z then held by the channel). A retracted bolt pulls the button down -> the orange tell shows.
export const FOOT = [-4.45, 16.7, 14.6];                               // bolt foot: front t', top d' (0.05 under the tip bar), bottom d' (0.15 over the jaw)
export const JAW = [-4.6, 14.45];                                       // button: plate rear face t' (0.15 in front of the foot), jaw top d'
// lane 28: the plug's inner face tapers out with the socket guide wedge (d' 2.5 + XCLR + 0.11 (t' + 1), lane 9): a flat channel floor
// at 3.7 left 0.01 skin at t' 7 and broke through behind it (l28/channel_skin_ps1a.log). The floor now follows the taper with >= 1.0
// skin (chFloor), and the bolt's underside rises with it (bolt bottom >= chFloor + STROKE + 0.2).
export const CH_SKIN = 1.25;   // l52d (item 9): 1.0 -> 1.25 (rule >= 1.2 + 0.05 mesh margin; channel_skin 1.00 at t' -1..8 on stl_l51). Plug only gains material (plug sweep >= as before)
export const CH_CLR = 0.15;  export const CH_FLOOR = 3.7;                      // bolt channel clearance (COUPON VARIABLE 0.10 / 0.15 / 0.20), channel / bar-slot floor d'
export const LEAD = 30.0;                                               // bolt top: 30 deg lead-in to the insertion direction from the front-top edge to the rear face
// well floor = child-side face + 1.2 under the skirt (l26/floor.log, L-L-LO 8cb5; the collar loft is the same on all carriers): [t', d']
// lane 47: FLOOR (the old child face + 1.2 under the skirt) removed: the front floor is WELL_FLOOR_F (S2)
// lane 32 (reviews2 finding 2, 'spring must be a stock item'): the 0.35 x 6 x 45 (index 16, likely custom) -> STOCK Lee Spring
// CI 012EG 13 M: music wire 0.30 (0.012"), OD 5.54, ID 4.93, free 44.45, rate 0.061 N/mm, solid 4.01, 12.14 / 10.14 coils, ends closed
// not ground, load at solid 2.49 N (leespring.com product page + US catalogue). l32/captured_CI012EG13M_LB19.4.log (l28/captured.py,
// bore drag 0.03): press 7.84 / 10.03, return 1.77, re-latch 1.99, insertion 11.6. Bore 6.6 -> 6.1 (Lee hole 5.94, rod 4.60); the top
// SPR_GRIP of each part's bore grips the end coil (the spring stays in its part: assembly is not blind); a guide pin up the button
// spring from its boss (BGUIDE) as the bolt spring's post (buckling: L0 / D 8.5).
export const SPR_B = [5.54, 0.30, 44.45, 0.061];  export const SPR_ID = 4.93;  export const SPR_BORE = 3.05;  export const SPR_GRIP = [2.66, 1.2];   // grip: r (OD 5.54 -> 0.22 interference), length at the bore top
// lane 47: BGUIDE removed (the button springs' guide pins are BSP_PIN)
export const BSPR = [3.4, 244.0, 21.08];   // l52d: bore top + 0.25 with CH_SKIN (the seat chFloor(3.4) rises 0.25): installed length stays 16.5, forces unchanged   // lane 47 (S2 f): installed 19.4 -> 16.5 (bore top 23.73 -> 20.83): re-latch 1.675
export const BPOST = [2.2, 9.7];          // bolt spring guide post r, top d' (lane 35: restored; lane 32's BSPR edit had commented it out -> undefined at 'latch: carrier cuts')
export const SNAP = [-22.5, -19.5, 17.0, 9.4, 1.0, 0.8, 0.75];
export const TELL_SNAP = [0.5, 0.3];   // lane 32: tell-strip end bump: radius, proud of the end face (recess clearance 0.15 -> 0.15 interference)
// lane 33 (owner 2026-11-26): STANDING-VIEW TELL on the collar TOP. An orange FLAG (separate printed part, snapped into a socket in the
// button's z-high face, so it moves with the button) rises through a channel in the collar to a head just under the collar top. A
// window (8 along d' x 3.2 along t') opens the top over the head's path: LATCHED the head sits TF_G past the window's +d' end, under
// the top skin (nothing orange shows); a button held down by a short bolt (u ~ shortfall - 0.2) slides the head -d' into the window
// (orange from u > TF_G, still in the window at full stroke). Site: the collar dome t' -24.0..-20.8 (top z 302.3..305.9; >= 1.2 skin over the cavity,
// l33/collar_top_ps1d.log), in front of the z-high snap arm; the window's -t' wall is chamfered 30 deg (a standing parent at the
// side-front (600, -350, 1300) looks ~30 deg off vertical, mostly along -t'). Assembly: press the button >= 2.3, drop the flag in
// through the window, push its foot into the button socket (2 detent bumps), release. Missing flag: the window never shows orange.
export const TF_ON = false;   // lane 47 (#6 / #21, D-sp-022): the collar-top tell flag is dropped; the orange tell is the strip in the well
export const TF_T = [-24.0, -20.8];  export const TF_C = 0.3;                 // window / head cavity t'; clearance (the head is TF_T -+ TF_C)
export const TF_WIN = [7.0 - 2.0, 15.0 - 2.0];   // lane 41 (lead decision, D-sp-017): the whole flag (window, head, stem, socket) 2.0 lower in d': at d' 15 the channel top 17.4 broke the flush skin (wall -0.7, l40/flag_wall.log); lowered, the wall is >= 1.3 over t' -24..-20.8
export const TF_G = 0.1;   // latched head starts TF_G past the window's +d' end (own line: lane 39's comment swallowed it, fs39d 'flag channel: Execution error')
export const TF_L = 2.0;   // head length along d' (own line, see TF_G)
export const TF_HZ = [299.3, 300.8];  export const TF_ST = -22.2;  export const TF_FOOT = 252.4;   // lane 37: foot 254.6 -> 252.4 (the stadium's top at the stem is z 255.4..255.9)   // head z; stem t' end (stem t' TF_T[0] + TF_C .. TF_ST); stem bottom z
export const TF_SNAP = [0.5, 0.25];  export const TF_CH = 30.0;               // foot detent bump r, proud (0.15 interference over the 0.1 socket clearance); window -t' wall chamfer (deg)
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
// lane 47: the web-slot roof d' under the skin between the oval and the seam (skin at the oval's rear end minus WEB_ROOF)
export function webRoof() returns number
{
    const q0 = QS(0, BTN_T[1] + BTN_CLR, 244.0);
    const q1 = QS(1, BTN_T[1] + BTN_CLR, 244.0);
    return (SKIN_X - q0[0]) / (q1[0] - q0[0]) - WEB_ROOF;
}
export function chFloor(t is number) returns number { return max(CH_FLOOR, XD[0] + XCLR + 0.11 * (t + 1.0) + CH_SKIN); }
export function chT(d is number) returns number { return (d - CH_SKIN - XD[0] - XCLR) / 0.11 - 1.0; }    // t' where chFloor reaches d
// lane 27: the latch of lane 26 (two-part direct press, l26/final.py), cut into the carrier `body` (sheared, after its rounds) and
// built as separate parts. S frame, latched. Returns the button, bolt, tell, springs [bolt, button] and the parts to shear.
//   carrier: button WELL under the cap (skirt zone: floor = child face + 1.2; bar-head zone: floor CH_FLOOR) + 3 WEB SLOTS between 2
//     fixed ribs (t' RIB_T0..RIB_T1) + the TIP ZONE and BOLT CHANNEL (t' RIB_T1..bolt rear + CH_CLR), all open through the facet /
//     plug face; 2 snap RECESSES in the well's front wall (up-stop ledge); the TELL recess in the well's lower wall; the button
//     spring seat boss; the bolt spring guide post.
//   button: cap + skirt (bottom = floor + STROKE) + bar head + 3 webs + tip bar, spring bore, 2 snap arms (flex in t', in the layer
//     plane; printed z-up); its top = the facet itself (the prism cut by the uncut carrier: flush by construction).
//   bolt: 8 x 27 (t' x z) block + foot under the tip bar, 30 deg lead-in top, spring bore (teardrop up), front-top edge R1.5.
export function latchX(context is Context, id is Id, body is Query) returns map
{
    stage(context, "latch: tools");
    const env = copyOf(context, id + "env", body);                       // the uncut carrier: the button's top = the facet
    const W = id + "w";                                                  // carrier cut tools (Q, sheared below)
    const z0 = STAD[1] - STAD[3] / 2 - STAD[2] - BTN_CLR;  const z1 = STAD[1] + STAD[3] / 2 + STAD[2] + BTN_CLR;   // lane 37: the stadium well's z ends
    // lane 47: front floor WELL_FLOOR_F to the rib, then the channel floor CH_FLOOR (S2)
    const wR = min(RIB_T0, PLATE_T1 + BTN_CLR);   // l59b: the well's rear wall = the plate's rear flat + BTN_CLR (under the trim ring)
    const well = [[30.0, BTN_T[0] - BTN_CLR], [WELL_FLOOR_F, BTN_T[0] - BTN_CLR], [WELL_FLOOR_F, RIB2[0]], [CH_FLOOR, RIB2[0]], [CH_FLOOR, wR], [30.0, wR]];
    dtPrism(context, W + "wl", well, z0, z1);
    // lane 37: the well is the stadium (+ BTN_CLR) in plan: the (d', t') profile prism cut to the stadium prism
    tzStadium(context, W + "ws", BTN_CLR, -12.0, 32.0);
    intersectInto(context, W + "wsi", solids(context, W + "wl"), qCreatedBy(W + "ws" + "ex", EntityType.BODY));
    // lane 37: the button spring now sits under the cap centre (t' -21), half over the bar zone (floor CH_FLOOR 3.7 > its seat 3.41):
    // a seat pocket (r SPR_BORE) down to the seat
    // lane 47: the RIB is left standing (cut out of the well tool), then per button spring: the lug pocket (forward of the well, under
    // the skin, from the front floor to the lug top + LUG_GAP) and the seat bore down to the carrier seat
    {
        tipBox(context, W + "rib", WELL_FLOOR_F - 1.0, RIB2[2], RIB2[0], RIB2[1], RIB2[3], RIB2[4]);
        opBoolean(context, W + "ribx", { "tools" : qCreatedBy(W + "rib" + "b", EntityType.BODY), "targets" : solids(context, W + "wl"), "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, solids(context, W + "wl"))) != 1) throw regenError("latch: the rib split the well tool");
    }
    for (var k = 0; k < 2; k += 1)
    {
        const z = BSP_Z[k];  const sd = bspSeat(z);  const hw = BSP_BORE + LUG_WALL;   // l59b: the chimney top is the ring seat (no lug-top + LUG_GAP roof)
        if (lugsOut()) tipBox(context, W + ("lp" ~ k), WELL_FLOOR_F, 30.0, LUG_T[0] - LUG_GAP, BTN_T[0] + 0.5, z - hw - LUG_GAP, z + hw + LUG_GAP);   // l59b: a CHIMNEY up to the ring seat (trimmed after the shear), was to top + LUG_GAP   // l53: none with the springs inside the oval
        cylAx(context, W + ("ls" ~ k), Q(sd, BSP_T, z), Q(WELL_FLOOR_F + 0.5, BSP_T, z), BSP_BORE);
    }
    // lane 31: the outer slots' z walls start at the WELL's walls (z0 / z1) where the well ends (CAP_T1 + BTN_CLR) and taper to the bolt
    // channel's (0.1 over t' -11.75..-5.35, 0.9 deg): the 0.1 step at the well's rear end left R0.5 rim pieces at the plate's rear
    // corners (t' -11.8, kit-off reachable, l30/edge_probe_ps1d.log); lane 29's step at the tip zone stays removed.
    for (var i = 0; i < size(WEBS); i += 1)   // lane 37: 2 plain slots (no tapered outer slots), from inside the stadium well
        tipBox(context, W + ("wsl" ~ i), WEB_FLOOR, webRoof(), WEB_SLOT_T0, RIB_T1 + 0.1, WEBS[i][0] - WEB_CLR, WEBS[i][1] + WEB_CLR);   // lane 47: roofed (no slot in the skin, #4)   // lane 29: raised floor (plug strength)
    for (var i = 0; i < size(WEBS); i += 1)   // l53 (drop-in rub 2.3 mm3, verify_dropin u 2..8): the roof left a 0.7 x 1.0 mm skin sliver over each web (t' -15.4..-14.4, d' 22.1..22.8, stl_l51 z 238 section) that the web must pass going in: open it from the oval's rear rim to the carrier's rear end (WEB_OPEN_T1); the slot mouth is the oval gap continued 1 mm over the web
        tipBox(context, W + ("wso" ~ i), webRoof() - 0.1, 30.0, BTN_T[1], WEB_OPEN_T1, WEBS[i][0] - WEB_CLR, WEBS[i][1] + WEB_CLR);
    // l59b: the snap-arm floor pockets are gone (no snap arms: the trim ring retains the button)
    dtPrism(context, W + "ch", [[CH_FLOOR, RIB_T1], [CH_FLOOR, chT(CH_FLOOR)], [chFloor(BOLT[1] + CH_CLR), BOLT[1] + CH_CLR], [30.0, BOLT[1] + CH_CLR], [30.0, RIB_T1]], BOLT[4] - CH_CLR, BOLT[5] + CH_CLR);   // lane 28: sloped floor
    // l59b: the old tell recess (TELL, well low wall) is replaced by TELL2 in the aperture's low wall (below)
    opTransform(context, W + "sh", { "bodies" : solids(context, W), "transform" : shearS() });
    stage(context, "latch: tools: W sheared");
    // ---- l59b C2 carrier tools (world, after the shear): chimneys trimmed under the ring seat, the low zone, the ring recess, the 2 ring
    // snap-leg slots, the TELL2 window + pocket (+ end dimples). Cut with the well (wc), before the opening-rim passes (which skip them).
    const C2W = id + "c2w";
    {
        const uc = c2EdgeU() - 0.05;   // the ring's rear clip (u)
        const ra = CAP2[2] + TRIM[4];   // aperture end radius (face)
        if (lugsOut()) for (var k = 0; k < 2; k += 1)
        {
            c2Prism(context, C2W + ("st" ~ k), 60.0, 60.0, 99.0, -30.0, TRIM[1]);   // everything above the ring seat
            opBoolean(context, C2W + ("stx" ~ k), { "tools" : solids(context, C2W + ("st" ~ k)), "targets" : solids(context, W + ("lp" ~ k)), "operationType" : BooleanOperationType.SUBTRACTION });
            if (size(evaluateQuery(context, solids(context, W + ("lp" ~ k)))) != 1) throw regenError("C2: chimney " ~ k ~ " is not one solid under the ring seat");
        }
        // low zone: t' >= LOWZ[0], z < LOWZ[1] the well is the aperture column only
        tipBox(context, C2W + "lz", -30.0, 40.0, LOWZ[0], PLATE_T1 + 1.0, 180.0, LOWZ[1]);
        opTransform(context, C2W + "lzs", { "bodies" : solids(context, C2W + "lz"), "transform" : shearS() });
        opBoolean(context, C2W + "lzx", { "tools" : c2Prism(context, C2W + "lzc", ra, CAP2[3], 99.0, -30.0, 40.0), "targets" : solids(context, C2W + "lz"), "operationType" : BooleanOperationType.SUBTRACTION });
        const nwl = size(evaluateQuery(context, solids(context, W + "wl")));
        opBoolean(context, C2W + "lzw", { "tools" : solids(context, C2W + "lz"), "targets" : solids(context, W + "wl"), "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, solids(context, W + "wl"))) != nwl) throw regenError("C2: the low zone split the well tool");
        // ring recess (the ring + TRIM[3] all round, flush: depth = the ring's thickness)
        c2Prism(context, C2W + "rc", ra + TRIM[0] + TRIM[3], CAP2[3], uc + TRIM[3], -5.0, TRIM[1]);
        // snap-leg slots (one per cap end): leg + flex room + clearance, and the catch recess under the ledge
        for (var k = 0; k < 2; k += 1)
        {
            const sg = k == 0 ? 1 : -1;  const vi = RHOOK[0] - RHOOK[5];  const vo = RHOOK[0] + RHOOK[1] + RHOOK[6];  const vh = RHOOK[0] + RHOOK[1] + RHOOK[3] + RHOOK[6];
            const sb = RHOOK[4] + RHOOK[3] + 0.5 + 0.3;   // hook bottom + 0.3
            c2Rect(context, C2W + ("hs" ~ k), -RHOOK[2] - RHOOK[6], RHOOK[2] + RHOOK[6], min(sg * vi, sg * vo), max(sg * vi, sg * vo), TRIM[1] - 0.01, sb);
            c2Rect(context, C2W + ("hr" ~ k), -RHOOK[2] - RHOOK[6], RHOOK[2] + RHOOK[6], min(sg * (vo - 0.01), sg * vh), max(sg * (vo - 0.01), sg * vh), RHOOK[4] - 0.05, sb);
        }
        // TELL2: window in the aperture's low wall (from inside the hole) and the strip pocket behind it, both on down to TELL2_INS
        const rs0 = ra + TELL2[4];  const ha = TELL2[0] / rs0;
        c2Sector(context, C2W + "tw", ra - 0.3, rs0 + 0.01, ha, TELL2[1], TELL2_INS);
        c2Sector(context, C2W + "tp", rs0 - 0.01, rs0 + TELL2[3] + 0.15, ha + 0.02, TELL2[1] - TELL2[5] - 0.15, TELL2_INS);
        for (var k = 0; k < 2; k += 1)   // end-wall dimples for the strip's end bumps (the strip clicks in at its final height)
        {
            const sg = k == 0 ? -1 : 1;  const rm = rs0 + TELL2[3] / 2;
            opSphere(context, C2W + ("td" ~ k), { "center" : c2SectorPt(rm, sg * (ha - (TELL_SNAP[0] - TELL_SNAP[1]) / rm), TELL2[1] - 1.5) * millimeter, "radius" : (TELL_SNAP[0] + 0.05) * millimeter });   // l59b run 2: concentric with the strip's bump (was on the pocket end wall: tell x carrier clash latched)
        }
    }
    // lane 30: the jog RIB on the well's z-high wall is made by NOT cutting it: the jog prism is subtracted from the well tool before the
    // carrier cut (B \ (W \ R) = (B \ W) u (R n B), the same solid). Lane 29 added R n env after the cut: on the L-HI collar the kernel
    // returned an EMPTY intersection of the overlapping rib and envelope (probe: both contain (d' 2..19, t' -23.1, z 257.4 / 257.9),
    // a direct INTERSECTION gave 0 bodies) and the union then threw BOOLEAN_BAD_INPUT at 'latch: carrier cuts' (both carrier tabs).
    if (JOG > 0)   // lane 37: no jog with the stadium button
    {
        const JR = id + "jr";
        tzPolyPrism(context, JR, jogPoly(z1, z1 + 0.3), -3.0, 30.0);   // lane 29: the jog outline (fs29d: straight ramps; fs29b box: 4 sharp corners; fs29c spline: rim rounds failed)
        opTransform(context, JR + "sh", { "bodies" : solids(context, JR), "transform" : shearS() });   // built after the W tools are sheared (lane 30: built before them, the tell-recess tipBox and the W shear threw 'Execution error')
        const nw = size(evaluateQuery(context, solids(context, W + "wl")));
        opBoolean(context, JR + "x", { "tools" : solids(context, JR), "targets" : solids(context, W + "wl"), "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, solids(context, W + "wl"))) != nw) throw regenError("latch: the jog rib split the well tool");
    }
    stage(context, "latch: tools: web slots");
    // lane 31: the 2 tapered outer web slots (tzPolyPrism after the W shear, sheared on their own: lane 30 saw a tzPolyPrism built before
    // the W shear make the shear throw)
    const WT = id + "wt";
    if (size(WEBS) == 3)   // lane 37: the 3-web layout only (2 webs: plain slots above)
    {
        const i2 = size(WEBS) - 1;
        if (PLATE)
        {
            tzPolyPrism(context, WT + "s0", [[RIB_T0 - 0.1, z0], [CAP_T1 + BTN_CLR, z0], [RIB_T1 + 0.1, BOLT[4] - CH_CLR], [RIB_T1 + 0.1, WEBS[0][1] + WEB_CLR], [RIB_T0 - 0.1, WEBS[0][1] + WEB_CLR]], WEB_FLOOR, 30.0);
            tzPolyPrism(context, WT + "s2", [[RIB_T0 - 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, BOLT[5] + CH_CLR], [CAP_T1 + BTN_CLR, z1], [RIB_T0 - 0.1, z1]], WEB_FLOOR, 30.0);
        }
        else
        {   // lane 32: no plate: the outer slots taper from the well walls at the well's end (RIB_T0 - 0.1) to the bolt channel's
            tzPolyPrism(context, WT + "s0", [[RIB_T0 - 0.1, z0], [RIB_T1 + 0.1, BOLT[4] - CH_CLR], [RIB_T1 + 0.1, WEBS[0][1] + WEB_CLR], [RIB_T0 - 0.1, WEBS[0][1] + WEB_CLR]], WEB_FLOOR, 30.0);
            tzPolyPrism(context, WT + "s2", [[RIB_T0 - 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, BOLT[5] + CH_CLR], [RIB_T0 - 0.1, z1]], WEB_FLOOR, 30.0);
        }
        opTransform(context, WT + "sh", { "bodies" : solids(context, WT), "transform" : shearS() });
    }
    stage(context, "latch: tools: flag channel");
    // lane 33: tell-flag channel (the stem's swept path, from the well top), head cavity, and the window up through the collar top
    const TC = id + "tfc";
    if (TF_ON)   // lane 47: no flag
    {
        const h0 = TF_WIN[1] + TF_G;  const h1 = h0 + TF_L;
        tipBox(context, TC + "ch", h0 - STROKE - TF_C, h1 + TF_C, TF_T[0], TF_ST + TF_C, TF_FOOT + 1.0, TF_HZ[0] - 0.19);   // lane 37: from inside the stadium well (z1 - 0.5 was above its top at the stem)
        tipBox(context, TC + "cv", h0 - STROKE - TF_C, h1 + TF_C, TF_T[0], TF_T[1], TF_HZ[0] - 0.2, TF_HZ[1] + 0.3);
        tzPolyPrism(context, TC + "wn", [[TF_T[0], TF_HZ[1] + 0.29], [TF_T[1], TF_HZ[1] + 0.29], [TF_T[1], 320.0], [TF_T[0] - (320.0 - TF_HZ[1] - 0.29) * tan(TF_CH * degree), 320.0]], TF_WIN[0], TF_WIN[1]);
        opTransform(context, TC + "sh", { "bodies" : solids(context, TC), "transform" : shearS() });
    }
    stage(context, "latch: carrier cuts");
    opBoolean(context, id + "wc", { "tools" : qUnion([solids(context, W), qBodyType(qCreatedBy(WT, EntityType.BODY), BodyType.SOLID), solids(context, C2W)]), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });   // lane 36: the flag channel (TC) is cut AFTER the opening-rim rounds (below)
    // seats: button spring boss (floor -> CSPR[2]), bolt spring guide post (channel floor -> BPOST[1]), united with the carrier
    const SE = id + "se";
    cylAx(context, SE + "b", Q(bspSeat(BSP_Z[0]) - 0.3, BSP_T, BSP_Z[0]), Q(BSP_PIN[1], BSP_T, BSP_Z[0]), BSP_PIN[0]);   // lane 47: guide pins up the 2 button springs (seat -> BSP_PIN[1])
    cylAx(context, SE + "g", Q(bspSeat(BSP_Z[1]) - 0.3, BSP_T, BSP_Z[1]), Q(BSP_PIN[1], BSP_T, BSP_Z[1]), BSP_PIN[0]);
    cylAx(context, SE + "p", Q(chFloor(BSPR[0]) - 0.3, BSPR[0], BSPR[1]), Q(BPOST[1], BSPR[0], BSPR[1]), BPOST[0]);   // lane 28: from the sloped floor (it stuck 0.5 out of the plug's inner face into the wing)
    opTransform(context, SE + "sh", { "bodies" : qUnion([solids(context, SE + "b"), solids(context, SE + "g"), solids(context, SE + "p")]), "transform" : shearS() });
    opBoolean(context, SE + "u", { "tools" : qUnion([body, solids(context, SE + "b"), solids(context, SE + "g"), solids(context, SE + "p")]), "operationType" : BooleanOperationType.UNION });
    // facet opening rim (cap outline + the web-slot tops in front of the mouth): R1.5 (finger-reachable)
    stage(context, "latch: opening rim");
    var rim = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        var q = [0, 0, 0];  var cv = false;
        try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "opening-rim edge scan" ~ " " ~ toString(err), e); }
        if (!cv) continue;
        if (c2InRing(QS(q[0], q[1], q[2]), 0.4)) continue;   // l59b: under the trim ring / its flush seam: never rounded
        if (q[0] > skinD(q[1], q[2]) - 0.6 && q[1] > BTN_T[0] - 2.0 && q[1] < BOLT[0] && q[2] > z0 - 1.5 && q[2] < z1 + 1.5) rim = append(rim, e);   // lane 39: relative to the skin   // lane 28: + the web-slot / rib-end / tip-zone edges on the plug face up to the bolt (scr28c: 8 left sharp at t' -14.7..-12.9)
    }
    var skRim1 = "";  try silent { skRim1 = getVariable(context, "gbgSkipped"); }   // l52d: pass 1 failures are retried by pass 2 (RIM_REAR_RS), which reports what is left (gbgSkipped) and any fallback radius (gbgLowR)
    const rimR = size(rim) > 0 ? roundEdgesR(context, id + "rim", rim, "button opening rim", 1, [1.5, 1.0]) : 0;   // batch, then edge by edge (each failure reported with its place)
    setVariable(context, "gbgSkipped", skRim1);   // l52d: fs47i warned "5 of 8 edges could not take R1" although pass 2 rounded them (mesh: R~0.5 at t' -15.5, stl_l51)
    if (size(rim) == 0) warn(context, "button opening rim: no edges found");
    // lane 28: a second pass over the opening (scr28d: 10 edges at the rib fronts t' -14.7 and the channel z ends on the plug face
    // were still >= 30 deg after the rim batch): every convex edge >= 10 deg left in the opening box, R1.5 / 1.0 / 0.5 edge by edge
    {
        var rim2 = [];
        for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
        {
            var q = [0, 0, 0];  var cv = false;
            try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "opening-rim pass 2 scan" ~ " " ~ toString(err), e); }
            if (cv && c2InRing(QS(q[0], q[1], q[2]), 0.4)) continue;   // l59b: under the trim ring
            if (!cv || !((q[0] > skinD(q[1], q[2]) - 1.6 || (q[0] > skinD(q[1], q[2]) - 3.5 && q[1] < BTN_T[0] + 1.5)) && q[1] > BTN_T[0] - 2.0 && q[1] < BOLT[0] && q[2] > z0 - 1.5 && q[2] < z1 + 1.5)) continue;   // lane 29: + from d' 16.0 at the front wall (its top edge lies on the crease round at d' ~16.8)
            var a = -1;  try { a = edgeDihedral(context, e); } catch (err) { guardFail(context, "dihedral (opening-rim pass 2)" ~ " " ~ toString(err), e); }
            if (a < 0 || a >= 10) rim2 = append(rim2, e);
        }
        if (size(rim2) > 0) roundEdgesR(context, id + "rim2", rim2, "button opening rim pass 2", 1, RIM_REAR_RS);
        stage(context, "latch: opening rim pass 2: " ~ size(rim2) ~ " edges");
    }
    // lane 36: the flag channel + head cavity + window, cut AFTER both opening-rim passes. Cut before them (lanes 33-35), the rim
    // fillets on the well mouth ran into the well ceiling beside the channel (d' 17.4..19.5) in 0.3-0.8 mm slivers no radius could take
    // (l35 gbgSkipped: rim 1 edge < R1, pass 2: 4 < R0.5 at t' -19..-25, z 257.8). The channel's own edges at the ceiling are at
    // d' <= 17.4: latch-inside (button flush), rounded where possible by collar round 3 (carrier, after latchX).
    stage(context, "latch: flag channel cut (after the rim)");
    if (TF_ON) opBoolean(context, id + "tcx", { "tools" : solids(context, TC), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    // lane 33: the tell window's top rim (finger-reachable on the collar top): R1.5 / 1.0 / 0.5 edge by edge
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

    // ---- BUTTON (Q, sheared at the end) ----
    stage(context, "latch: button");
    const B = id + "bt";
    // lane 47: skirt bottom = the front floor + STROKE (the fin; its rear face bears on the rib), bar behind it
    const bp = [[30.0, BTN_T[0]], [WELL_FLOOR_F + STROKE, BTN_T[0]], [WELL_FLOOR_F + STROKE, RIB2[0] - FIN_CLR], [BAR_D[0], RIB2[0] - FIN_CLR], [BAR_D[0], PLATE_T1], [30.0, PLATE_T1]];   // l59b: rear flat PLATE_T1 (was the oval's rear BTN_T[1])
    dtPrism(context, B + "sk", bp, min(BTN_Z[0], STAD[1] - STAD[3] / 2 - STAD[2]) - 0.5, max(BTN_Z[1], STAD[1] + STAD[3] / 2 + STAD[2]) + 0.5);   // lane 47: the oval's full z (228..260)
    // lane 37: cap + skirt + bar = the stadium in plan (the webs and the tip block stay outside it, behind)
    tzStadium(context, B + "st", 0, -12.0, 32.0);
    intersectInto(context, B + "sti", solids(context, B + "sk"), qCreatedBy(B + "st" + "ex", EntityType.BODY));
    // lane 33 (lead decision 2026-11-26, plate conflict): the cap ends at BTN_T[1] -15.0 (<= the lip start -13.8 - 1: l33/lip_start_ps1d.log,
    // no pinch under the lip) and the web TOPS rise flush with the facet (the button is trimmed to the uncut carrier below: top = d'
    // 19.5, was BAR_D[1] 19.2): the 3 slot mouths in front of the mouth read as one surface with hairline gaps (lane 28's fallback).
    // The fixed ribs already run full height. Under the wing the web tops clear the mouth wall (d' 19.85) by 0.35.
    for (var i = 0; i < size(WEBS); i += 1) tipBox(context, B + ("wb" ~ i), WEB_FLOOR + STROKE + 0.2, PATCH_D + 1.0, PLATE_T1 - 0.65, WEB_T[1], WEBS[i][0], WEBS[i][1]);   // l59b: from 0.65 inside the plate's rear flat (was WEB_T[0] - 1.5)   // lane 37: from 1.5 inside the stadium (its rear arc is at t' -15.0..-15.4 over the webs)   // lane 29: bottom raised with the slot floor
    if (PLATE) tipBox(context, B + "pl", PATCH_D - CAP_TH, 30.0, BTN_T[1] - 0.5, CAP_T1, BTN_Z[0], BTN_Z[1]);   // lane 29: the cap PLATE over the slot mouths (top = the facet, below)
    tipBox(context, B + "tb", TIP[2], BAR_D[1], TIP[0], TIP[1], BTN_Z[0], BTN_Z[1]);                 // tip bar (over the foot)
    tipBox(context, B + "tp", BAR_D[0], TIP[2] + 0.01, TIP[0], JAW[0], BTN_Z[0], BTN_Z[1]);          // lane 28: front plate
    tipBox(context, B + "tj", BAR_D[0], JAW[1], JAW[0] - 0.01, TIP[1], BTN_Z[0], BTN_Z[1]);          // lane 28: jaw (under the foot)
    opTransform(context, B + "sh", { "bodies" : solids(context, B), "transform" : shearS() });
    const bq = solids(context, B);
    opBoolean(context, B + "u", { "tools" : bq, "operationType" : BooleanOperationType.UNION });
    const button = one(context, bq, "button");
    intersectInto(context, B + "top", button, copyOf(context, B + "ec", env));   // the cap's top = the facet (flush)
    // ---- l59b C2: the plate is cut flush with the cap in the low zone, sunk C2_FREE under the ring everywhere under the ring, and the
    // domed cap (dome + face-aligned R roll-off, walls along d') rises through the ring's aperture
    {
        const C2B = id + "c2b";
        tipBox(context, C2B + "lz", -30.0, 40.0, LOWZ[0] - BTN_CLR, PLATE_T1 + 1.0, 180.0, LOWZ[1] + BTN_CLR);   // the plate zone only (the tip block / jaw at t' > -5.3 reach z 230.5)
        opTransform(context, C2B + "lzs", { "bodies" : solids(context, C2B + "lz"), "transform" : shearS() });
        opBoolean(context, C2B + "lzx", { "tools" : c2Prism(context, C2B + "lzc", CAP2[2], CAP2[3], 99.0, -30.0, 40.0), "targets" : solids(context, C2B + "lz"), "operationType" : BooleanOperationType.SUBTRACTION });
        c2Prism(context, C2B + "rz", CAP2[2] + TRIM[4] + TRIM[0] + TRIM[3], CAP2[3], c2EdgeU() - 0.05 + TRIM[3], -10.0, TRIM[1] + C2_FREE);
        opBoolean(context, C2B + "x", { "tools" : qUnion([solids(context, C2B + "lz"), solids(context, C2B + "rz")]), "targets" : button, "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) != 1) throw regenError("C2: the low / ring-zone cut left the button in " ~ size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) ~ " pieces");
        const cap = c2Cap(context, C2B + "cap", TRIM[1] + C2_FREE + 2.0);
        opBoolean(context, C2B + "u", { "tools" : qUnion([button, cap]), "operationType" : BooleanOperationType.UNION });
        if (size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) != 1) throw regenError("C2: the cap did not join the plate");
    }
    // lane 47: the 2 spring LUGS (forward under the skin) and the notch over the rib
    {
        const LG = id + "lg";
        for (var k = 0; k < 2; k += 1)
        {
            const z = BSP_Z[k];  const top = bspSeat(z) + BSP_INST + LUG_ROOF;  const hw = BSP_BORE + LUG_WALL;
            if (lugsOut()) tipBox(context, LG + ("l" ~ k), WELL_FLOOR_F + STROKE, top, LUG_T[0], LUG_T1, z - hw, z + hw);   // l59b: rear LUG_T1 (clear of the low-zone wall)   // l53: inside the oval the skirt itself carries the spring tops
        }
        if (lugsOut())
        {
            opTransform(context, LG + "sh", { "bodies" : solids(context, LG), "transform" : shearS() });
            opBoolean(context, LG + "u", { "tools" : qUnion([button, solids(context, LG)]), "operationType" : BooleanOperationType.UNION });
        }
        tipBox(context, LG + "n", WELL_FLOOR_F, RIB2[2] + STROKE + 0.1, RIB2[0] - FIN_CLR - 0.01, RIB2[1] + RIB_NOTCH, RIB2[3] - RIB_NOTCH, RIB2[4] + RIB_NOTCH);
        opTransform(context, LG + "nsh", { "bodies" : qCreatedBy(LG + "n" + "b", EntityType.BODY), "transform" : shearS() });
        opBoolean(context, LG + "nx", { "tools" : qCreatedBy(LG + "n" + "b", EntityType.BODY), "targets" : button, "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) != 1) throw regenError("latch: the lugs / rib notch left the button in " ~ size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) ~ " pieces");
    }
    // l59b: the DISH is gone (C2: the cap top is the DOME, owner 'a bulge, not an odd oval')
    // spring bore + snap arms (slot behind each arm, z gaps beside it; the hook is added back)
    const BC = id + "bc";
    for (var k = 0; k < 2; k += 1)   // lane 47: the 2 button-spring bores in the lugs (top = seat + BSP_INST), end-coil grip at the top
    {
        const z = BSP_Z[k];  const tp = bspSeat(z) + BSP_INST;
        tdHole(context, BC + ("sb" ~ k), Q(WELL_FLOOR_F + STROKE - 1.0, BSP_T, z), Q(tp - SPR_GRIP[1], BSP_T, z), BSP_BORE, vector(0, 0, -1));
        tdHole(context, BC + ("sg" ~ k), Q(tp - SPR_GRIP[1] - 0.1, BSP_T, z), Q(tp, BSP_T, z), SPR_GRIP[0], vector(0, 0, -1));
    }
    // l59b: NO snap arms (lead 2026-12-01: the trim ring retains the button: the plate and the lugs are wider than the aperture)
    opTransform(context, BC + "sh", { "bodies" : solids(context, BC), "transform" : shearS() });
    opBoolean(context, BC + "x", { "tools" : solids(context, BC), "targets" : button, "operationType" : BooleanOperationType.SUBTRACTION });
    const btn = one(context, button, "button");
    // lane 33: socket for the tell flag's foot in the z-high face (+ 2 detent dimples in its d' walls)
    const TK = id + "tfk";
    if (TF_ON)
    {
        const h0 = TF_WIN[1] + TF_G;  const h1 = h0 + TF_L;  const tc = (TF_T[0] + TF_C + TF_ST) / 2;
        tipBox(context, TK + "s", h0 - 0.1, h1 + 0.1, TF_T[0] + TF_C - 0.1, TF_ST + 0.1, TF_FOOT - 0.1, BTN_Z[1] + 1.0);
        opTransform(context, TK + "sh", { "bodies" : solids(context, TK), "transform" : shearS() });
        fSphereS(context, TK + "d0", Q(h0 - TF_SNAP[1] + TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0] + 0.05);   // lane 35: after the shear
        fSphereS(context, TK + "d1", Q(h1 + TF_SNAP[1] - TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0] + 0.05);
        opBoolean(context, TK + "x", { "tools" : solids(context, TK), "targets" : btn, "operationType" : BooleanOperationType.SUBTRACTION });
    }
    // cap top perimeter (finger-reachable): R1.5
    var cpe = [];
    for (var e in evaluateQuery(context, qOwnedByBody(btn, EntityType.EDGE)))
    {
        var q = [0, 0, 0];  var cv = false;                              // lane 27: an odd edge must not fail the build (BAD_GEOMETRY on scr27g)
        try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "cap-edge scan" ~ " " ~ toString(err), e); }
        if (!cv) continue;
        if (c2InRing(QS(q[0], q[1], q[2]), 0.4)) continue;   // l59b: the cap's rim is rounded in c2Cap; the plate is under the ring
        if ((q[0] > skinD(q[1], q[2]) - 1.5 || (q[0] > skinD(q[1], q[2]) - 3.5 && q[1] < BTN_T[0] + 1.5)) && q[1] < WEB_T[1] + 0.1) cpe = append(cpe, e);   // lane 39: relative to the skin   // lane 33: + the flush web tops (to the web ends)   // lane 29: + the cap's FRONT edge (it lies on the crease round at d' ~17: never selected, a 53 deg edge, l29/latch_reach_scr29d.log)   // the cap + plate only (webs / tip bar sit inside the plug slots); lane 29: + the plate
    }
    const cpR = size(cpe) > 0 ? roundEdgesR(context, id + "cpr", cpe, "button cap edge", 1, [1.5, 1.0]) : 0;

    // ---- BOLT ----
    stage(context, "latch: bolt");
    const BL = id + "bl";
    const dRear = BOLT[3] - (BOLT[1] - BOLT[0] - 1.5) * tan(LEAD * degree);   // lead-in from the front-top (after the R1.5) to the rear face
    const bRise = chT(BOLT[2] - STROKE - 0.2);                          // lane 28: the underside rises with the channel floor from here
    // l52d (item 9): with CH_SKIN 1.25 the rise starts at t' -3.7, in front of the bolt (BOLT[0] -2): the underside is then ONE line
    // from (chFloor(BOLT[0]) + STROKE + 0.2) at the front (13.09 vs 12.9) to the rear point (pressed clearance >= 0.2 all along, l52d/chcalc)
    const bF = max(BOLT[2], chFloor(BOLT[0]) + STROKE + 0.2);
    const bUnder = bRise > BOLT[0] + 0.05 ? [[BOLT[2], bRise]] : [];
    dtPrism(context, BL + "b", concatenateArrays([[[bF, BOLT[0]], [BOLT[3], BOLT[0]], [BOLT[3], BOLT[0] + 1.5], [dRear, BOLT[1]], [chFloor(BOLT[1]) + STROKE + 0.2, BOLT[1]]], bUnder]), BOLT[4], BOLT[5]);
    tipBox(context, BL + "f", FOOT[2], FOOT[1], FOOT[0], BOLT[0] + 0.01, BOLT[4], BOLT[5]);       // lane 28: the captured foot
    opTransform(context, BL + "sh", { "bodies" : solids(context, BL), "transform" : shearS() });
    const blq = solids(context, BL);
    opBoolean(context, BL + "u", { "tools" : blq, "operationType" : BooleanOperationType.UNION });
    const bolt = one(context, blq, "bolt");
    tdHole(context, BL + "sb", Q(BOLT[2] - 1.0, BSPR[0], BSPR[1]), Q(BSPR[2] - SPR_GRIP[1], BSPR[0], BSPR[1]), SPR_BORE, vector(0, 0, 1));
    tdHole(context, BL + "sg", Q(BSPR[2] - SPR_GRIP[1] - 0.1, BSPR[0], BSPR[1]), Q(BSPR[2], BSPR[0], BSPR[1]), SPR_GRIP[0], vector(0, 0, 1));   // lane 32: end-coil grip
    // lane 35: the grip tool (BL + "sg") was never sheared or cut: it stayed in the kit as a loose unnamed body ('Part 11' / 'Part 32')
    opTransform(context, BL + "sbs", { "bodies" : qUnion([solids(context, BL + "sb"), solids(context, BL + "sg")]), "transform" : shearS() });
    opBoolean(context, BL + "sbx", { "tools" : qUnion([solids(context, BL + "sb"), solids(context, BL + "sg")]), "targets" : bolt, "operationType" : BooleanOperationType.SUBTRACTION });
    // bolt tip edges (the pocket end: front-top edge + the top's z ends) R1.5
    var be = [];
    for (var e in evaluateQuery(context, qOwnedByBody(bolt, EntityType.EDGE)))
    {
        var q = [0, 0, 0];  var cv = false;                              // lane 27: an odd edge must not fail the build (BAD_GEOMETRY on scr27g)
        try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "bolt-tip edge scan" ~ " " ~ toString(err), e); }
        if (!cv) continue;
        if (q[0] > XD[1] + 0.5) be = append(be, e);
    }
    const bR = size(be) > 0 ? roundEdgesR(context, BL + "r", be, "bolt tip edges", 1, [1.5, 1.0]) : 0;

    // ---- l59b TELL2 (orange strip in the APERTURE's z-low wall under the ring, bent to the end arc, set back TELL2[4]; window s
    // TELL2[1..2]): latched the cap's low wall covers the window; pressed REL the window shows orange. End bumps click into the pocket's
    // end-wall dimples (TELL_SNAP: r, proud past the end face). In through the aperture below the window, then slid up +d'.
    const T2 = id + "tl";
    {
        const rs0 = CAP2[2] + TRIM[4] + TELL2[4];  const ha = TELL2[0] / rs0;  const rm = rs0 + TELL2[3] / 2;
        c2Sector(context, T2, rs0, rs0 + TELL2[3], ha, TELL2[1] - TELL2[5], TELL2[2]);
        for (var k = 0; k < 2; k += 1)
        {
            const sg = k == 0 ? -1 : 1;
            opSphere(context, id + ("tlb" ~ k), { "center" : c2SectorPt(rm, sg * (ha - (TELL_SNAP[0] - TELL_SNAP[1]) / rm), TELL2[1] - 1.5) * millimeter, "radius" : TELL_SNAP[0] * millimeter });
        }
        opBoolean(context, id + "tlu", { "tools" : qUnion([solids(context, T2), solids(context, id + "tlb0"), solids(context, id + "tlb1")]), "operationType" : BooleanOperationType.UNION });
    }
    const tell = one(context, solids(context, T2), "tell");
    // ---- lane 33: TELL FLAG (orange; stem + head; foot detent bumps on its d' faces; prints flat on its -t' face) ----
    const TFG = id + "tfg";
    if (TF_ON)
    {
        const h0 = TF_WIN[1] + TF_G;  const h1 = h0 + TF_L;  const tc = (TF_T[0] + TF_C + TF_ST) / 2;
        tipBox(context, TFG + "h", h0, h1, TF_T[0] + TF_C, TF_T[1] - TF_C, TF_HZ[0], TF_HZ[1]);
        tipBox(context, TFG + "s", h0, h1, TF_T[0] + TF_C, TF_ST, TF_FOOT, TF_HZ[0] + 0.01);
        opTransform(context, TFG + "sh", { "bodies" : solids(context, TFG), "transform" : shearS() });
        fSphereS(context, TFG + "b0", Q(h0 - TF_SNAP[1] + TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0]);   // lane 35: after the shear
        fSphereS(context, TFG + "b1", Q(h1 + TF_SNAP[1] - TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0]);
        opBoolean(context, TFG + "u", { "tools" : solids(context, TFG), "operationType" : BooleanOperationType.UNION });
    }
    const flag = TF_ON ? one(context, solids(context, TFG), "tell flag") : qNothing();

    // ---- l59b TRIM RING (GBG-SP-TR-r5c, printed face-down in the collar colour): the aperture (cap + TRIM[4]) offset TRIM[0] on the face,
    // clipped 0.05 in front of the face's rear edge, TRIM[1] thick along d', top = the carrier's skin (flush; it follows the collar
    // rounds near its front edge); aperture along d' with the face-aligned R DOME[2] rim; 2 snap legs (one per cap end) along d' into
    // the carrier slots (hook catch at s RHOOK[4], lead-in 45 deg). Pressed on along -d' AFTER the button: it is the plate's up-stop
    // kit-off and makes the button captive.
    const TR = id + "trg";
    {
        const uc = c2EdgeU() - 0.05;  const ra = CAP2[2] + TRIM[4];
        c2Prism(context, TR + "o", ra + TRIM[0], CAP2[3], uc, -3.0, TRIM[1]);
        const ro = one(context, solids(context, TR + "o"), "trim ring outline");
        intersectInto(context, TR + "e", ro, copyOf(context, TR + "ec", env));
        c2Prism(context, TR + "h", ra, CAP2[3], 99.0, -5.0, TRIM[1] + 5.0);
        const rimT = c2RimTool(context, TR + "rt", ra, DOME[2]);
        opBoolean(context, TR + "ax", { "tools" : qUnion([solids(context, TR + "h"), rimT]), "targets" : ro, "operationType" : BooleanOperationType.SUBTRACTION });
        var legs = [];
        for (var k = 0; k < 2; k += 1)
        {
            const sg = k == 0 ? 1 : -1;  const vi = RHOOK[0];  const vo = RHOOK[0] + RHOOK[1];  const sc = RHOOK[4];  const sb = sc + RHOOK[3] * 2;
            legs = append(legs, c2Rect(context, TR + ("l" ~ k), -RHOOK[2], RHOOK[2], min(sg * vi, sg * vo), max(sg * vi, sg * vo), TRIM[1] - 0.3, sb));
            // the hook: (v, s) profile on the plane u = -RHOOK[2] (2D = (v, x - SKIN_X) before the shear), extruded across u, sheared
            const hid = TR + ("k" ~ k);
            const sk = newSketchOnPlane(context, hid + "sk", { "sketchPlane" : plane((c2O() - c2U() * RHOOK[2]) * millimeter, c2U(), c2V()) });
            const P = function(v, sd) { return vector(v, -sd * dirD()[0]) * millimeter; };
            const pts = [P(sg * (vo - 0.01), sc), P(sg * (vo + RHOOK[3]), sc), P(sg * (vo + RHOOK[3]), sc + RHOOK[3]), P(sg * (vo - 0.01), sb)];
            for (var i = 0; i < 4; i += 1) skLineSegment(sk, "e" ~ i, { "start" : pts[i], "end" : pts[(i + 1) % 4] });
            skSolve(sk);
            opExtrude(context, hid + "ex", { "entities" : qSketchRegion(hid + "sk"), "direction" : c2U(), "endBound" : BoundingType.BLIND, "endDepth" : 2 * RHOOK[2] * millimeter });
            opDeleteBodies(context, hid + "dsk", { "entities" : qCreatedBy(hid + "sk", EntityType.BODY) });
            opTransform(context, hid + "sh", { "bodies" : solids(context, hid), "transform" : c2Shear() });
            legs = append(legs, solids(context, hid));
        }
        opBoolean(context, TR + "u", { "tools" : qUnion(concatenateArrays([[ro], legs])), "operationType" : BooleanOperationType.UNION });
    }
    const trim = one(context, qUnion([solids(context, TR + "o"), solids(context, TR + "l0"), solids(context, TR + "l1"), solids(context, TR + "k0"), solids(context, TR + "k1")]), "trim ring");
    // ---- SPRINGS (reference tubes at their installed lengths: bolt 22.0, button 14.59) ----
    const SP = id + "sp";
    cylAx(context, SP + "b", Q(chFloor(BSPR[0]), BSPR[0], BSPR[1]), Q(BSPR[2], BSPR[0], BSPR[1]), SPR_B[0] / 2);
    cylAx(context, SP + "bi", Q(chFloor(BSPR[0]) - 1, BSPR[0], BSPR[1]), Q(BSPR[2] + 1, BSPR[0], BSPR[1]), SPR_ID / 2);
    cylAx(context, SP + "c", Q(bspSeat(BSP_Z[0]), BSP_T, BSP_Z[0]), Q(bspSeat(BSP_Z[0]) + BSP_INST, BSP_T, BSP_Z[0]), SPR_B[0] / 2);   // lane 47: 2 button springs
    cylAx(context, SP + "ci", Q(bspSeat(BSP_Z[0]) - 1, BSP_T, BSP_Z[0]), Q(bspSeat(BSP_Z[0]) + BSP_INST + 1, BSP_T, BSP_Z[0]), SPR_ID / 2);
    cylAx(context, SP + "d", Q(bspSeat(BSP_Z[1]), BSP_T, BSP_Z[1]), Q(bspSeat(BSP_Z[1]) + BSP_INST, BSP_T, BSP_Z[1]), SPR_B[0] / 2);
    cylAx(context, SP + "di", Q(bspSeat(BSP_Z[1]) - 1, BSP_T, BSP_Z[1]), Q(bspSeat(BSP_Z[1]) + BSP_INST + 1, BSP_T, BSP_Z[1]), SPR_ID / 2);
    opBoolean(context, SP + "xd", { "tools" : solids(context, SP + "di"), "targets" : solids(context, SP + "d"), "operationType" : BooleanOperationType.SUBTRACTION });
    opBoolean(context, SP + "xb", { "tools" : solids(context, SP + "bi"), "targets" : solids(context, SP + "b"), "operationType" : BooleanOperationType.SUBTRACTION });
    opBoolean(context, SP + "xc", { "tools" : solids(context, SP + "ci"), "targets" : solids(context, SP + "c"), "operationType" : BooleanOperationType.SUBTRACTION });
    opTransform(context, SP + "sh", { "bodies" : qUnion([solids(context, SP + "b"), solids(context, SP + "c"), solids(context, SP + "d")]), "transform" : shearS() });
    opDeleteBodies(context, id + "envd", { "entities" : env });
    return { "button" : btn, "bolt" : bolt, "tell" : tell, "trim" : trim, "flag" : flag, "springs" : [solids(context, SP + "b"), solids(context, SP + "c"), solids(context, SP + "d")],
             "info" : "latch: opening rim R" ~ rimR ~ ", cap edge R" ~ cpR ~ ", bolt tip R" ~ bR ~ ", lead-in to d' " ~ r1(dRear) ~ " at the rear" };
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

// ---- stub test feature (stub_c2.fs) ----
// ---- l59b stub: the l56d/l57 collar chain (l57/fs/stub_a.fs stubCarrier, unchanged) + latchX C2 + in-feature checks ----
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
export function clash(context is Context, a is Query, b is Query) returns boolean
{
    for (var cc in evCollision(context, { "tools" : a, "targets" : b })) if (cc["type"] == ClashType.INTERFERE) return true;
    return false;
}
export function ixS(context is Context, id is Id, a is Query, b is Query) returns string
{
    var r = "";
    try silent
    {
        const ca = copyOf(context, id + "a", a);  const cb = copyOf(context, id + "b", b);
        opBoolean(context, id + "i", { "tools" : qUnion([ca, cb]), "operationType" : BooleanOperationType.INTERSECTION });
        const q = qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID);
        for (var bq in evaluateQuery(context, q))
        {
            const bb = evBox3d(context, { "topology" : bq });  const m = (bb.minCorner + bb.maxCorner) / 2 / millimeter;  const u = c2UVS(m);  const t = toS(m);
            r = r ~ " [v" ~ roundToPrecision(evVolume(context, { "entities" : bq }) / millimeter ^ 3, 3) ~ " uvs " ~ r1(u[0]) ~ "," ~ r1(u[1]) ~ "," ~ r1(u[2]) ~ " S " ~ r1(t[0]) ~ "," ~ r1(t[1]) ~ "," ~ r1(t[2]) ~ " " ~ bboxStr(context, bq) ~ "]";
        }
        opDeleteBodies(context, id + "d", { "entities" : qCreatedBy(id, EntityType.BODY) });
    }
    return r == "" ? " none" : r;
}
export function moved(context is Context, id is Id, q is Query, v is Vector) returns Query
{
    const c = copyOf(context, id, q);
    opTransform(context, id + "t", { "bodies" : c, "transform" : transform(v * millimeter) });
    return c;
}
export function dist(context is Context, a is Query, b is Query) returns number
{
    var d = -1;  try silent { d = evDistance(context, { "side0" : a, "side1" : b }).distance / millimeter; }
    return d;
}
export function volS(context is Context, q is Query) returns string
{
    var v = -1;  var n = -1;  var bb = "?";
    try silent { n = size(evaluateQuery(context, qBodyType(q, BodyType.SOLID)));  v = evVolume(context, { "entities" : q }) / millimeter ^ 3;  bb = bboxStr(context, q); }
    return "n" ~ n ~ " v" ~ r1(v) ~ " " ~ bb;
}
// tell rays: targets on the strip's inner face (window side), eye directions around the parent's view; fraction of rays whose first hit is the tell
export function tellSeen(context is Context, bodies is array, tell is Query) returns string
{
    const rs0 = CAP2[2] + TRIM[4] + TELL2[4];  const ha = TELL2[0] / rs0;
    var out = "";  var tot = 0;  var seen = 0;
    for (var pitch in [20, 35, 50, 70])
    {
        var row = 0;
        for (var yaw in [-30, 0, 14, 30, 45])
        {
            const v = vector(cos(yaw * degree) * cos(pitch * degree), sin(yaw * degree) * cos(pitch * degree), sin(pitch * degree));
            for (var a in [-0.6 * ha, 0, 0.6 * ha]) for (var sd in [6.0, 7.0, 8.0])
            {
                const T = c2SectorPt(rs0 - 0.02, a, sd);
                tot += 1;
                var hits = [];  try silent { hits = evRaycast(context, { "entities" : qUnion(bodies), "ray" : line((T + v * 200) * millimeter, -v), "closest" : true }); }
                if (size(hits) > 0 && size(evaluateQuery(context, qIntersection([qOwnerBody(hits[0].entity), tell]))) > 0) { seen += 1;  row += 1; }
            }
        }
        out = out ~ " p" ~ pitch ~ ":" ~ row;
    }
    return seen ~ "/" ~ tot ~ out;
}
export function stubC2(context is Context, id is Id, zs is number, drop is number) returns string
{
    const cs = stubCarrier(context, id, zs, drop, "new");
    const body = carrierAt(context, id);
    const lt = latchX(context, id + "lx", body);
    const car = carrierAt(context, id);
    const D = dirD();
    var o = "build: " ~ lt.info ~ "\n   car " ~ volS(context, car) ~ "\n   btn " ~ volS(context, lt.button) ~ "\n   trim " ~ volS(context, lt.trim) ~ "\n   tell " ~ volS(context, lt.tell) ~ "\n   bolt " ~ volS(context, lt.bolt);
    var xm = -1;  try silent { xm = evBox3d(context, { "topology" : qUnion([car, lt.button, lt.trim, lt.tell, lt.bolt]) }).maxCorner[0] / millimeter; }
    o = o ~ "\n   xmax " ~ roundToPrecision(xm, 2) ~ " edgeU " ~ roundToPrecision(c2EdgeU(), 3);
    // latched interferences (all must be F)
    o = o ~ "\n   LATCHED clash trim/car " ~ clash(context, lt.trim, car) ~ " trim/btn " ~ clash(context, lt.trim, lt.button) ~ " btn/car " ~ clash(context, lt.button, car)
          ~ " tell/car " ~ clash(context, lt.tell, car) ~ " tell/btn " ~ clash(context, lt.tell, lt.button) ~ " bolt/car " ~ clash(context, lt.bolt, car) ~ " trim/tell " ~ clash(context, lt.trim, lt.tell);
    o = o ~ "\n   IX trim/btn" ~ ixS(context, id + "ix1", lt.trim, lt.button) ~ "\n   IX tell/car" ~ ixS(context, id + "ix2", lt.tell, car);
    {
        const b9 = moved(context, id + "p89", lt.button, -D * STROKE);
        o = o ~ "\n   IX pressed 8.9 btn/car" ~ ixS(context, id + "ix3", b9, car);
        opDeleteBodies(context, id + "p89d", { "entities" : b9 });
    }
    // pressed (REL, STROKE - 0.05, STROKE): F expected (8.9 = the hard stop: contact)
    for (var u in [REL, STROKE - 0.05, STROKE])
    {
        const b = moved(context, id + ("pr" ~ round(u * 100)), lt.button, -D * u);
        o = o ~ "\n   PRESSED " ~ u ~ " btn/car " ~ clash(context, b, car) ~ " btn/trim " ~ clash(context, b, lt.trim) ~ " btn/tell " ~ clash(context, b, lt.tell);
        opDeleteBodies(context, id + ("prd" ~ round(u * 100)), { "entities" : b });
    }
    // kit-off up-stop: the plate rises C2_FREE + 0.05 -> must hit the ring (T); 0.40 -> must not (F)
    {
        const b1 = moved(context, id + "up1", lt.button, D * (C2_FREE + 0.05));  const b0 = moved(context, id + "up0", lt.button, D * (C2_FREE - 0.05));
        o = o ~ "\n   UPSTOP +" ~ (C2_FREE + 0.05) ~ " btn/trim " ~ clash(context, b1, lt.trim) ~ " (want T) | +" ~ (C2_FREE - 0.05) ~ " " ~ clash(context, b0, lt.trim) ~ " (want F) btn/car " ~ clash(context, b0, car);
        opDeleteBodies(context, id + "upd", { "entities" : qUnion([b1, b0]) });
    }
    // ring drop-in AFTER the button (latched, and pressed REL): the ring comes in along -d' from 15 mm out
    {
        var w = "";  const bp = moved(context, id + "dib", lt.button, -D * REL);
        for (var u = 15.0; u >= 0.99; u -= 1.0)
        {
            const r = moved(context, id + ("di" ~ round(u)), lt.trim, D * u);
            w = w ~ " u" ~ u ~ ":" ~ (clash(context, r, car) ? "C" : "") ~ (clash(context, r, lt.button) ? "B" : "") ~ (clash(context, r, bp) ? "P" : "") ~ (clash(context, r, lt.tell) ? "T" : "");
            if (u == 4.0) w = w ~ " IXcar@4" ~ ixS(context, id + "ix4", r, car);
            opDeleteBodies(context, id + ("did" ~ round(u)), { "entities" : r });
        }
        const rc = moved(context, id + "dic", lt.trim, c2U() * 0.7);   // CTL: the ring 0.7 sideways (> the 0.5 gap) must hit the cap
        o = o ~ "\n   RING DROP-IN per u (C car / B btn / P pressed btn / T tell; want only C from the snap hooks) [" ~ w ~ " ] | CTL ring +0.7 u: ring/btn " ~ clash(context, rc, lt.button) ~ " (want T)";
        opDeleteBodies(context, id + "did", { "entities" : qUnion([rc, bp]) });
    }
    // button drop-in into the ring-less carrier along -d' (with the tell fitted): from 25 out to 0
    {
        var w = "";
        for (var u = 25.0; u >= 0.99; u -= 2.0)
        {
            const b = moved(context, id + ("bi" ~ round(u)), lt.button, D * u);
            if (clash(context, b, car) || clash(context, b, lt.tell)) w = w ~ " u" ~ u;
            opDeleteBodies(context, id + ("bid" ~ round(u)), { "entities" : b });
        }
        o = o ~ "\n   BUTTON DROP-IN clashes at [" ~ w ~ " ] (want none)";
    }
    // pinch: cap-ring min gap along the stroke; CTL: the button moving along -x closes it
    {
        var g = "";
        for (var u in [0.0, 1.0, 2.0, 4.0, 6.0, REL, STROKE])
        {
            const b = moved(context, id + ("pg" ~ round(u * 10)), lt.button, -D * u);
            g = g ~ " " ~ u ~ ":" ~ roundToPrecision(dist(context, b, lt.trim), 3);
            opDeleteBodies(context, id + ("pgd" ~ round(u * 10)), { "entities" : b });
        }
        var gc = "";
        for (var u in [0.5, 1.0])
        {
            const b = moved(context, id + ("pc" ~ round(u * 10)), lt.button, vector(-1, 0, 0) * u);
            gc = gc ~ " " ~ u ~ ":" ~ roundToPrecision(dist(context, b, lt.trim), 3) ~ (clash(context, b, lt.trim) ? "X" : "");
            opDeleteBodies(context, id + ("pcd" ~ round(u * 10)), { "entities" : b });
        }
        o = o ~ "\n   CAP-RING GAP by stroke" ~ g ~ " | CTL along -x" ~ gc;
    }
    // tell by rays: latched 0 wanted; pressed REL > 0 wanted
    {
        o = o ~ "\n   TELL latched " ~ tellSeen(context, [car, lt.button, lt.trim, lt.tell], lt.tell);
        const bp = moved(context, id + "tb", lt.button, -D * REL);
        o = o ~ " | pressed " ~ tellSeen(context, [car, bp, lt.trim, lt.tell], lt.tell);
    }
    {
        var n = 0;  var w = "";
        for (var e in evaluateQuery(context, qOwnedByBody(lt.button, EntityType.EDGE)))
        {
            var p = vector(0, 0, 0);  var a = -1;  var cv = false;
            try silent { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  p = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  a = edgeDihedral(context, e); }
            if (!cv || (a >= 0 && a < 10) || c2UVS(p)[2] > 1.0) continue;
            n += 1;  if (n <= 10) w = w ~ " (" ~ r1(p[0]) ~ " " ~ r1(p[1]) ~ " " ~ r1(p[2]) ~ " s" ~ r1(c2UVS(p)[2]) ~ " u" ~ r1(c2UVS(p)[0]) ~ " " ~ round(a) ~ "d)";
        }
        o = o ~ "\n   BUTTON sharp convex edges at s <= 1.0: " ~ n ~ w;
    }
    var low = "";  try silent { low = getVariable(context, "gbgLowR"); }
    var sk = "";  try silent { sk = getVariable(context, "gbgSkipped"); }
    return o ~ "\n   lowR [" ~ low ~ "]\n   skipped [" ~ sk ~ "]\n   collar: " ~ cs;
}
annotation { "Feature Type Name" : "GbG stub l59b" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        const cases = [ { "nm" : "L-LO", "zs" : 1, "drop" : 44.0 } ];   // run 3: one case (run 2: the latch is identical on L-LO and S-HI)
        for (var k = 0; k < size(cases); k += 1)
        {
            if (definition.caseN >= 0 && definition.caseN != k) continue;
            const c = cases[k];
            setVariable(context, "gbgLowR", "");  setVariable(context, "gbgSkipped", "");  setVariable(context, "gbgSeams", "");
            var res = "";
            try { res = stubC2(context, id + ("c" ~ k), c.zs, c.drop); }
            catch (e) { res = "THROW " ~ toString(e) ~ " stage " ~ stageOf(context); }
            println("CASE " ~ c.nm ~ " -> " ~ res);
        }
    }, { "caseN" : -1 });
