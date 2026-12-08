FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
//@cm-import cm_constants

// ================================================================================================================
// cm_geom: shared helpers for the GoBabyGo CAR MOUNT kit (frames, smooth outlines, tools, guards, reports).
// Conventions (r5c side-pad style): numbers are mm / deg, unitless; helpers multiply by millimeter. Every failure is a thrown
// regenError or a recorded, VISIBLE warning (cmWarn -> feature warning); nothing is skipped silently.
// Pitfalls kept: plane normals normalize()d; opSphere (not fSphere); one Id prefix per helper call, never revisited
// (an Id parent is used contiguously); trims by SUBTRACTION (an INTERSECTION changes body identity); no evCollision.
// ================================================================================================================

// ---- structural numbers (tool overshoot, tolerances): not design values, so they live here, not in constants.json
export const EPS = 1e-6;            // geometric tolerance (mm)
export const MERGE_TOL = 0.01;      // outline points closer than this are merged (mm)
export const OVR = 1;               // a cutting tool runs this far past the face it opens (mm)
export const BIG = 1000;            // half-space tool size (mm)
export const MIN_TURN_DEG = 1;      // outline corners turning less than this are drawn sharp (collinear)
export const TEXT_ASPECT = 0.62;    // text box width per character / height (r5c engrave)
export const RIGHT_ANGLE = 90;      // deg (print-layout turns)
export const MIN_POLY = 3;          // vertices of the smallest outline
export const HEX_R_PER_AF = 0.5773502691896258;   // hexagon corner radius per across-flats (1 / sqrt 3)

// ---------------- small helpers ----------------
export function v3(x is number, y is number, z is number) returns Vector { return vector(x, y, z) * millimeter; }
export function sgn(x is number) returns number { return x < 0 ? -1 : 1; }
export function clampN(x is number, a is number, b is number) returns number { return min(max(x, a), b); }
export function r1(x) returns number { return roundToPrecision(x, 1); }
export function tanD(a is number) returns number { return tan(a * degree); }
export function sinD(a is number) returns number { return sin(a * degree); }
export function cosD(a is number) returns number { return cos(a * degree); }
export function solids(context is Context, of is Id) returns Query { return qBodyType(qCreatedBy(of, EntityType.BODY), BodyType.SOLID); }
export function nOf(context is Context, q is Query) returns number { return size(evaluateQuery(context, q)); }
export function one(context is Context, q is Query, what is string) returns Query
{
    const b = evaluateQuery(context, qBodyType(q, BodyType.SOLID));
    if (size(b) != 1) throw regenError(what ~ ": expected 1 solid, found " ~ size(b));
    return b[0];
}
// visible warning list (the feature reports it with reportFeatureWarning; stubs println it). Mirrored into gbgSkipped, which
// helpers.js postPush() reads and prints: a degraded build (e.g. a smaller round) is never silent.
export function warn(context is Context, what is string)
{
    var prev = "";
    try silent { prev = getVariable(context, "cmWarn"); if (prev != "") prev = prev ~ "; "; }
    setVariable(context, "cmWarn", prev ~ what);
    setVariable(context, "gbgSkipped", prev ~ what);
}
// kit failure (ONSHAPE_PLAN 2a): recorded in gbgKitErr (postPush fails on any text there), then thrown. No silent fallback.
export function kitErr(context is Context, what is string)
{
    var prev = "";
    try silent { prev = getVariable(context, "gbgKitErr"); if (prev != "") prev = prev ~ "; "; }
    setVariable(context, "gbgKitErr", prev ~ what);
}
export function guardFail(context is Context, what is string)
{
    kitErr(context, what);
    throw regenError(what);
}
export function warnings(context is Context) returns string { var w = "";  try silent { w = getVariable(context, "cmWarn"); }  return w; }
export function stage(context is Context, st is string) { setVariable(context, "cmStage", st); }
export function stageOf(context is Context) returns string { var st = "?";  try silent { st = getVariable(context, "cmStage"); }  return st; }
export function name(context is Context, q is Query, n is string)
{
    if (nOf(context, q) == 0) throw regenError("part to name not found: " ~ n);
    setProperty(context, { "entities" : q, "propertyType" : PropertyType.NAME, "value" : n });
}
export function paint(context is Context, q is Query, c is Color)
{
    if (nOf(context, q) == 0) throw regenError("part to paint not found");
    setProperty(context, { "entities" : q, "propertyType" : PropertyType.APPEARANCE, "value" : c });
}
export function bboxStr(context is Context, q is Query) returns string
{
    const bb = evBox3d(context, { "topology" : q });
    return "[" ~ r1(bb.minCorner[0] / millimeter) ~ "," ~ r1(bb.minCorner[1] / millimeter) ~ "," ~ r1(bb.minCorner[2] / millimeter) ~ " .. "
           ~ r1(bb.maxCorner[0] / millimeter) ~ "," ~ r1(bb.maxCorner[1] / millimeter) ~ "," ~ r1(bb.maxCorner[2] / millimeter) ~ "]";
}
export function volOf(context is Context, q is Query) returns number
{
    if (nOf(context, q) == 0) return 0;
    return evVolume(context, { "entities" : q }) / (millimeter * millimeter * millimeter);
}
// one report line per part: name, solids, bbox, volume (what the stubs print and the features list)
export function partLine(context is Context, label is string, q is Query) returns string
{
    const n = nOf(context, qBodyType(q, BodyType.SOLID));
    if (n == 0) return label ~ ": 0 solids";
    return label ~ ": " ~ n ~ " solid(s) " ~ bboxStr(context, q) ~ " vol " ~ round(volOf(context, q)) ~ " mm3";
}

// ---------------- frames ----------------
export function tiltIx(tilt is number) returns number
{
    for (var i = 0; i < size(TILTS); i += 1)
        if (abs(TILTS[i] - tilt) < EPS) return i;
    throw regenError("tilt " ~ tilt ~ " is not one of " ~ toString(TILTS));
}
export function carIx(car is string) returns number
{
    for (var i = 0; i < size(CAR_KEYS); i += 1)
        if (CAR_KEYS[i] == car) return i;
    throw regenError("car profile '" ~ car ~ "' is not one of " ~ toString(CAR_KEYS));
}
// D-cm-056 fit table (owner): is car `car` built at `tilt`? (FIT_TILTS, CAR_KEYS order). cm_features fitGuard refuses the rest.
export function inFitTable(tilt is number, car is number) returns boolean
{
    for (var t in FIT_TILTS[car]) if (abs(t - tilt) < EPS) return true;
    return false;
}
// runner underside (= seat plane) at runner y, chair frame
export function zBot(tilt is number, y is number) returns number { return -RUN_H0 - (RUN_TAIL_Y - y) * tanD(tilt); }
// rail top z at runner y (RAIL_H under a rail head, 0 elsewhere)
export function railTopAt(y is number) returns number
{
    for (var h in RAIL_HEADS_Y)
        if (y >= h[0] - EPS && y <= h[1] + EPS) return RAIL_H;
    return 0;
}
// car directions expressed in the chair frame (the chair is tilted back by `tilt`: its front goes up)
export function carFwd(tilt is number) returns Vector { return vector(0, -cosD(tilt), -sinD(tilt)); }
export function carUp(tilt is number) returns Vector { return vector(0, -sinD(tilt), cosD(tilt)); }
export function carBack(tilt is number) returns Vector { return -carFwd(tilt); }
// nothing of the kit ahead of the chair front: keep dot(p, carFwd) <= noseD (the chair's most-forward point is (y front, z 0))
export function noseD(tilt is number) returns number { return -CHAIR_FRONT_Y * cosD(tilt) - NOSE_MARGIN; }
// chair rear plane (local x, d = depth into the chair, z) -> chair frame; the T-slot axis
export function rearY(z is number) returns number { return CHAIR_REAR_Y0 + CHAIR_REAR_LEAN * z; }
export function rearPt(x is number, d is number, z is number) returns Vector { return vector(x, rearY(z) - d, z); }
export function slotAxis() returns Vector { return normalize(vector(0, CHAIR_REAR_LEAN, 1)); }
export function mirX() returns Transform { return mirrorAcross(plane(v3(0, 0, 0), vector(1, 0, 0))); }
export function moveBy(d is Vector) returns Transform { return transform(d * millimeter); }

// ---------------- smooth outlines: lines + tangent arcs (no polylines for curves) ----------------
// P = [[u, v, r, b], ...]: vertex (u, v), corner radius r (0 = sharp), b = bulge (sagitta) of the edge to the next vertex,
// > 0 = INTO the polygon. A rounded corner may not touch a bulged edge (throws).
export function polySigned(P is array) returns number
{
    var a = 0;
    for (var i = 0; i < size(P); i += 1) { const p = P[i];  const q = P[(i + 1) % size(P)];  a += p[0] * q[1] - q[0] * p[1]; }
    return a / 2;
}
export function polyArea(P is array) returns number { return abs(polySigned(P)); }
export function pt(u is number, v is number, r is number, b is number) returns array { return [u, v, r, b]; }
// merge consecutive points closer than MERGE_TOL (keeps the larger radius)
export function dedupe(P is array) returns array
{
    var out = [];
    for (var p in P)
    {
        if (size(out) > 0)
        {
            const q = out[size(out) - 1];
            if (norm(vector(p[0] - q[0], p[1] - q[1])) < MERGE_TOL) { out[size(out) - 1] = [q[0], q[1], max(q[2], p[2]), p[3]];  continue; }
        }
        out = append(out, p);
    }
    while (size(out) > 2 && norm(vector(out[0][0] - out[size(out) - 1][0], out[0][1] - out[size(out) - 1][1])) < MERGE_TOL)
        out = resize(out, size(out) - 1);
    return out;
}
// Sutherland-Hodgman: keep a*u + b*v <= d; new corners get radius rNew; a cut through a bulged edge throws
export function clipHalf(P is array, a is number, b is number, d is number, rNew is number) returns array
{
    var out = [];
    const n = size(P);
    for (var i = 0; i < n; i += 1)
    {
        const p = P[i];  const q = P[(i + 1) % n];
        const fp = a * p[0] + b * p[1] - d;  const fq = a * q[0] + b * q[1] - d;
        const inP = fp <= EPS;  const inQ = fq <= EPS;
        if (inP) out = append(out, p);
        if (inP != inQ)
        {
            if (abs(p[3]) > EPS) throw regenError("clipHalf: the cut crosses a curved edge at (" ~ r1(p[0]) ~ ", " ~ r1(p[1]) ~ ")");
            const t = fp / (fp - fq);
            out = append(out, [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t, rNew, 0]);
        }
    }
    return dedupe(out);
}
// morphological OPENING of a CONVEX outline by a disc of radius r (= d13 shapely buffer(-r).buffer(r), exact for convex P):
// the inner offset Q (every edge moved r inward; edges too short for the disc drop out) grown back by r, every corner rounded r.
// Returns [] when no disc of radius r fits. Sharp corners only in P (r 0, no bulges).
export function openConvex(P is array, r is number) returns array
{
    const s = polySigned(P) >= 0 ? 1 : -1;
    const n = size(P);
    var Q = P;
    for (var i = 0; i < n; i += 1)
    {
        const a = vector(P[i][0], P[i][1]);  const b = vector(P[(i + 1) % n][0], P[(i + 1) % n][1]);
        if (norm(b - a) < MERGE_TOL) continue;
        const d = normalize(b - a);
        const nin = vector(-d[1], d[0]) * s;                    // inward normal
        Q = clipHalf(Q, -nin[0], -nin[1], -(dot(nin, a) + r), 0); // keep nin . x >= nin . a + r
        if (size(Q) < MIN_POLY) return [];
    }
    Q = dedupe(Q);
    const m = size(Q);
    if (m < MIN_POLY || polyArea(Q) < MERGE_TOL) return [];
    var out = [];
    for (var i = 0; i < m; i += 1)
    {
        const p0 = vector(Q[(i + m - 1) % m][0], Q[(i + m - 1) % m][1]);  const p1 = vector(Q[i][0], Q[i][1]);  const p2 = vector(Q[(i + 1) % m][0], Q[(i + 1) % m][1]);
        const d1 = normalize(p1 - p0);  const d2 = normalize(p2 - p1);
        const n1 = vector(d1[1], -d1[0]) * s;  const n2 = vector(d2[1], -d2[0]) * s;   // outward normals
        const v = p1 + (n1 + n2) * (r / (1 + dot(n1, n2)));    // the two edges shifted out by r meet here
        out = append(out, pt(v[0], v[1], r, 0));
    }
    return out;
}
// corner geometry of an outline (pure: no sketch); throws a named error when a radius does not fit
export function cornerData(P is array, pre is string) returns map
{
    const n = size(P);
    if (n < MIN_POLY) throw regenError("outline " ~ pre ~ ": needs 3+ vertices, got " ~ n);
    var S = makeArray(n);  var E = makeArray(n);  var M = makeArray(n);  var T = makeArray(n, 0);
    var A = makeArray(n);  var C = makeArray(n);  var PH = makeArray(n);
    for (var i = 0; i < n; i += 1)
    {
        const pp = P[(i + n - 1) % n];  const p = P[i];  const pn = P[(i + 1) % n];
        const cur = vector(p[0], p[1]);
        S[i] = cur;  E[i] = cur;  M[i] = undefined;
        if (p[2] <= 0) continue;
        if (abs(pp[3]) > EPS || abs(p[3]) > EPS) throw regenError("outline " ~ pre ~ ": rounded corner " ~ i ~ " touches a bulged edge");
        const lin = norm(cur - vector(pp[0], pp[1]));  const lout = norm(vector(pn[0], pn[1]) - cur);
        if (lin < EPS || lout < EPS) throw regenError("outline " ~ pre ~ ": zero-length edge at vertex " ~ i);
        A[i] = (cur - vector(pp[0], pp[1])) / lin;  C[i] = (vector(pn[0], pn[1]) - cur) / lout;
        PH[i] = acos(clampN(dot(A[i], C[i]), -1, 1));
        if (PH[i] < MIN_TURN_DEG * degree) continue;
        T[i] = p[2] * tan(PH[i] / 2);
    }
    for (var i = 0; i < n; i += 1)        // the two corners of an edge must fit on it
    {
        const j = (i + 1) % n;
        const len = norm(vector(P[j][0] - P[i][0], P[j][1] - P[i][1]));
        if (T[i] + T[j] > len + MERGE_TOL)
            throw regenError("outline " ~ pre ~ ": radii R" ~ P[i][2] ~ " + R" ~ P[j][2] ~ " do not fit on edge " ~ i ~ " (" ~ r1(len) ~ " long) at (" ~ r1(P[i][0]) ~ ", " ~ r1(P[i][1]) ~ ")");
    }
    for (var i = 0; i < n; i += 1)
    {
        if (T[i] <= 0) continue;
        const cur = vector(P[i][0], P[i][1]);
        S[i] = cur - A[i] * T[i];  E[i] = cur + C[i] * T[i];
        M[i] = cur + normalize(C[i] - A[i]) * (P[i][2] / cos(PH[i] / 2) - P[i][2]);
    }
    return { "S" : S, "E" : E, "M" : M, "orient" : polySigned(P) >= 0 ? 1 : -1 };
}
export function skRoundPoly(sk is Sketch, pre is string, P is array)
{
    const cd = cornerData(P, pre);
    const n = size(P);
    for (var i = 0; i < n; i += 1)
    {
        if (cd.M[i] != undefined)
            skArc(sk, pre ~ "c" ~ i, { "start" : cd.S[i] * millimeter, "mid" : cd.M[i] * millimeter, "end" : cd.E[i] * millimeter });
        const j = (i + 1) % n;
        const a0 = cd.E[i];  const a1 = cd.S[j];
        if (norm(a1 - a0) < MERGE_TOL) continue;
        if (abs(P[i][3]) > EPS)
        {
            const d = normalize(a1 - a0);
            const mid = (a0 + a1) / 2 + vector(-d[1], d[0]) * (P[i][3] * cd.orient);
            skArc(sk, pre ~ "b" ~ i, { "start" : a0 * millimeter, "mid" : mid * millimeter, "end" : a1 * millimeter });
        }
        else
            skLineSegment(sk, pre ~ "l" ~ i, { "start" : a0 * millimeter, "end" : a1 * millimeter });
    }
}
// point-in-outline (corners ignored): ray casting, plus "on an edge within tol"
export function inOutline(P is array, u is number, v is number, tol is number) returns boolean
{
    var inside = false;
    const n = size(P);
    for (var i = 0; i < n; i += 1)
    {
        const a = P[i];  const b = P[(i + 1) % n];
        const ab = vector(b[0] - a[0], b[1] - a[1]);  const ap = vector(u - a[0], v - a[1]);
        const L2 = dot(ab, ab);
        const t = L2 < EPS ? 0 : clampN(dot(ap, ab) / L2, 0, 1);
        if (norm(ap - ab * t) <= tol) return true;
        if ((a[1] > v) != (b[1] > v) && u < a[0] + (v - a[1]) * (b[0] - a[0]) / (b[1] - a[1])) inside = !inside;
    }
    return inside;
}
// planar outline (u, v) -> frame with x along (0, 0, 1), y along (1, 0, 0): normal +y. For sections in (x, z) swept along y.
export function xzPrism(context is Context, id is Id, x0 is number, y0 is number, Pxz is array, len is number) returns Query
{
    return polyPrism(context, id, vector(x0, y0, 0), vector(0, 0, 1), vector(1, 0, 0), swapUV(Pxz), undefined, len);
}
export function xzLoft(context is Context, id is Id, x0 is number, y0 is number, P0 is array, y1 is number, P1 is array) returns Query
{
    return polyLoft(context, id, vector(x0, y0, 0), swapUV(P0), vector(x0, y1, 0), swapUV(P1), vector(0, 0, 1), vector(1, 0, 0));
}
export function swapUV(P is array) returns array
{
    var o = [];
    for (var p in P) o = append(o, [p[1], p[0], p[2], p[3]]);
    return o;
}
// sketch plane whose 2D (u, v) maps to o + u * xd + v * yd (normal = xd x yd, normalized)
export function planeFrame(o is Vector, xd is Vector, yd is Vector) returns Plane
{
    const x = normalize(xd);
    return plane(o * millimeter, normalize(cross(x, yd)), x);
}
// outline P in the frame (o, xd, yd), extruded along dir (undefined = the frame normal) by depth; returns its one solid
export function polyPrism(context is Context, id is Id, o is Vector, xd is Vector, yd is Vector, P is array, dir, depth is number) returns Query
{
    const pl = planeFrame(o, xd, yd);
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : pl });
    skRoundPoly(sk, "p", P);
    skSolve(sk);
    const d = dir == undefined ? pl.normal : normalize(dir);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : d, "endBound" : BoundingType.BLIND, "endDepth" : depth * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
    const q = solids(context, id + "ex");
    if (nOf(context, q) != 1) throw regenError("polyPrism " ~ toString(id) ~ ": expected 1 solid, got " ~ nOf(context, q));
    return q;
}
// loft between two outlines with the same vertex count (frames (o0, xd, yd) and (o1, xd, yd)); straight ruled sides
export function polyLoft(context is Context, id is Id, o0 is Vector, P0 is array, o1 is Vector, P1 is array, xd is Vector, yd is Vector) returns Query
{
    const s0 = newSketchOnPlane(context, id + "s0", { "sketchPlane" : planeFrame(o0, xd, yd) });
    skRoundPoly(s0, "a", P0);  skSolve(s0);
    const s1 = newSketchOnPlane(context, id + "s1", { "sketchPlane" : planeFrame(o1, xd, yd) });
    skRoundPoly(s1, "b", P1);  skSolve(s1);
    try { opLoft(context, id + "lf", { "profileSubqueries" : [qSketchRegion(id + "s0"), qSketchRegion(id + "s1")], "bodyType" : ToolBodyType.SOLID }); }
    catch (e) { throw regenError("polyLoft " ~ toString(id) ~ " failed: " ~ toString(e)); }
    opDeleteBodies(context, id + "dsk", { "entities" : qUnion([qCreatedBy(id + "s0", EntityType.BODY), qCreatedBy(id + "s1", EntityType.BODY)]) });
    return solids(context, id + "lf");
}
// rectangle [u0, u1] x [v0, v1] with all corners r (r = half the short side -> a stadium / pill)
export function rectPts(u0 is number, v0 is number, u1 is number, v1 is number, r is number) returns array
{
    return [pt(u0, v0, r, 0), pt(u1, v0, r, 0), pt(u1, v1, r, 0), pt(u0, v1, r, 0)];
}

// ---------------- primitive tools (unitless mm vectors in) ----------------
export function boxW(context is Context, id is Id, c0 is Vector, c1 is Vector) returns Query
{
    fCuboid(context, id, { "corner1" : c0 * millimeter, "corner2" : c1 * millimeter });
    return solids(context, id);
}
export function cylW(context is Context, id is Id, p0 is Vector, p1 is Vector, r is number) returns Query
{
    fCylinder(context, id, { "bottomCenter" : p0 * millimeter, "topCenter" : p1 * millimeter, "radius" : r * millimeter });
    return solids(context, id);
}
export function coneW(context is Context, id is Id, p0 is Vector, r0 is number, p1 is Vector, r1_ is number) returns Query
{
    fCone(context, id, { "bottomCenter" : p0 * millimeter, "topCenter" : p1 * millimeter, "bottomRadius" : r0 * millimeter, "topRadius" : r1_ * millimeter });
    return solids(context, id);
}
export function sphereW(context is Context, id is Id, c is Vector, r is number) returns Query
{
    opSphere(context, id, { "center" : c * millimeter, "radius" : r * millimeter });
    if (nOf(context, solids(context, id)) != 1) throw regenError("sphere not built at " ~ toString(c));
    return solids(context, id);
}
// TEARDROP prism p0 -> p1 (a horizontal hole in print), peak toward `up` (= up in the print orientation); cap > 0 flattens
// the peak at that distance from the axis (a short bridge). Round 13: TRUE teardrop (the hull of the circle and the apex) with
// flanks TD_BETA from the peak axis (50 deg from the bed): tangent points (r sin b, +-r cos b), apex at r / sin b.
export function tdPrism(context is Context, id is Id, p0 is Vector, p1 is Vector, r is number, up is Vector, cap is number) returns Query
{
    const ax = normalize(p1 - p0);
    var u = up - ax * dot(up, ax);
    if (norm(u) < EPS) throw regenError("teardrop " ~ toString(id) ~ ": 'up' is parallel to the hole axis");
    u = normalize(u);
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(p0 * millimeter, ax, u) });
    const tu = r * sinD(TD_BETA);  const tv = r * cosD(TD_BETA);  const pk = r / sinD(TD_BETA);
    skArc(sk, "c", { "start" : vector(tu, tv) * millimeter, "mid" : vector(-r, 0) * millimeter, "end" : vector(tu, -tv) * millimeter });
    if (cap > 0 && cap < pk)
    {
        if (cap < r) throw regenError("teardrop " ~ toString(id) ~ ": cap " ~ cap ~ " < radius " ~ r);
        const s = (cap - tu) / (pk - tu);  const v = tv * (1 - s);
        skLineSegment(sk, "a", { "start" : vector(tu, tv) * millimeter, "end" : vector(cap, v) * millimeter });
        skLineSegment(sk, "f", { "start" : vector(cap, v) * millimeter, "end" : vector(cap, -v) * millimeter });
        skLineSegment(sk, "b", { "start" : vector(cap, -v) * millimeter, "end" : vector(tu, -tv) * millimeter });
    }
    else
    {
        skLineSegment(sk, "a", { "start" : vector(tu, tv) * millimeter, "end" : vector(pk, 0) * millimeter });
        skLineSegment(sk, "b", { "start" : vector(pk, 0) * millimeter, "end" : vector(tu, -tv) * millimeter });
    }
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : ax, "endBound" : BoundingType.BLIND, "endDepth" : norm(p1 - p0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
    return solids(context, id + "ex");
}
// pill outline along u (half straight a, half-width hw) whose +u end is a TEARDROP (the hull of the end circle and the apex,
// flanks TD_BETA from +u): round 13 print fix for pill holes whose +u side is up in print (spool socket, layer vents)
export function pillTdPts(a is number, hw is number) returns array
{
    const tv = hw * tanD(TD_BETA / 2);
    return [pt(-a - hw, -hw, hw, 0), pt(a + tv, -hw, hw, 0), pt(a + hw / sinD(TD_BETA), 0, 0, 0), pt(a + tv, hw, hw, 0), pt(-a - hw, hw, hw, 0)];
}
// slot outline ACROSS u (end circles r at v = +-a, centre 0) with a tent toward +u tangent to both ends (flanks TD_BETA from
// +u): the foot zip slot roof (round 13: a flat cap read as 20 deg facets)
export function slotTentPts(a is number, r is number) returns array
{
    const tv = r * tanD(TD_BETA / 2);
    return [pt(-r, -a - r, r, 0), pt(tv, -a - r, r, 0), pt((r + a * cosD(TD_BETA)) / sinD(TD_BETA), 0, 0, 0), pt(tv, a + r, r, 0), pt(-r, a + r, r, 0)];
}
// box filling the half-space dot(p - o, n) >= 0 (size BIG)
export function halfSpace(context is Context, id is Id, o is Vector, n is Vector) returns Query
{
    const z = normalize(n);
    var x = cross(z, vector(0, 0, 1));
    if (norm(x) < 0.5) x = cross(z, vector(1, 0, 0));
    fCuboid(context, id + "b", { "corner1" : v3(-BIG, -BIG, 0), "corner2" : v3(BIG, BIG, BIG) });
    opTransform(context, id + "t", { "bodies" : qCreatedBy(id + "b", EntityType.BODY), "transform" : toWorld(coordSystem(o * millimeter, normalize(x), z)) });
    return solids(context, id + "b");
}

// ---------------- booleans with guards ----------------
// target -= tools; the target must survive as exactly ONE solid (a split or a vanished part is an error, never ignored)
export function cutAway(context is Context, id is Id, target is Query, tools is Query, what is string)
{
    if (nOf(context, tools) == 0) throw regenError(what ~ ": no tool bodies");
    opBoolean(context, id, { "tools" : tools, "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION });
    const n = nOf(context, qBodyType(target, BodyType.SOLID));
    if (n != 1) throw regenError(what ~ ": the part became " ~ n ~ " solids");
}
// main += others; returns the one merged solid
export function unite(context is Context, id is Id, main is Query, others is Query, what is string) returns Query
{
    const all = qUnion([main, others]);
    opBoolean(context, id, { "tools" : all, "operationType" : BooleanOperationType.UNION });
    return one(context, all, what);
}
export function copyBodies(context is Context, id is Id, q is Query) returns Query
{
    opPattern(context, id, { "entities" : q, "transforms" : [identityTransform()], "instanceNames" : ["c"] });
    return solids(context, id);
}
// overlap volume of a and b (mm3) by subtraction on a copy (no evCollision: it throws on empty targets)
export function overlapVol(context is Context, id is Id, a is Query, b is Query) returns number
{
    if (nOf(context, a) == 0 || nOf(context, b) == 0) return 0;
    const c = copyBodies(context, id + "c", a);
    const v0 = volOf(context, c);
    opBoolean(context, id + "s", { "tools" : b, "targets" : c, "operationType" : BooleanOperationType.SUBTRACTION, "keepTools" : true });
    const v1 = volOf(context, c);
    if (nOf(context, c) > 0) opDeleteBodies(context, id + "d", { "entities" : c });
    return v0 - v1;
}
// fillet edges, trying the radii in order. Below the first radius = a VISIBLE warning (owner rule: no silent fallback);
// nothing works = an error.
export function roundTry(context is Context, id is Id, edges is Query, rs is array, what is string) returns number
{
    if (nOf(context, edges) == 0) throw regenError(what ~ ": no edges to round");
    var why = "";
    for (var k = 0; k < size(rs); k += 1)
    {
        var ok = false;
        const sid = id + ("r" ~ k);
        startFeature(context, sid);
        try { opFillet(context, sid + "f", { "entities" : edges, "radius" : rs[k] * millimeter });  ok = getFeatureError(context, sid) == undefined; }
        catch (e) { why = toString(e); }
        if (ok) { endFeature(context, sid);  if (k > 0) warn(context, what ~ ": R" ~ rs[0] ~ " failed, built R" ~ rs[k]);  return rs[k]; }
        abortFeature(context, sid);
    }
    throw regenError(what ~ ": no radius of " ~ toString(rs) ~ " worked (" ~ why ~ ")");
}
// planar face of `body` on the plane (o, n) and its edges
// bed chamfer (round 13): BED_CHAMFER on the bed face, its face (90 - deg) from the bed (runner + foot: BED_CHAMFER_DEG, the
// d13 BED_CH_FIX print fix; layers + spool plate: KIT_CHAMFER_DEG, the kit value). OFFSET_ANGLE measures the angle on the bed face side.
// No 45 deg fallback: a failure is a kit error.
export function bedChamfer(context is Context, id is Id, edges is Query, deg is number, what is string)
{
    try { opChamfer(context, id, { "entities" : edges, "chamferType" : ChamferType.OFFSET_ANGLE, "width" : BED_CHAMFER * millimeter, "angle" : deg * degree }); }
    catch (e) { guardFail(context, what ~ ": bed chamfer (" ~ BED_CHAMFER ~ " at " ~ deg ~ " deg) failed: " ~ toString(e)); }
}
export function faceOn(context is Context, body is Query, o is Vector, n is Vector) returns Query
{
    return qCoincidesWithPlane(qOwnedByBody(body, EntityType.FACE), plane(o * millimeter, normalize(n)));
}
export function edgesOf(face is Query) returns Query { return qAdjacent(face, AdjacencyType.EDGE, EntityType.EDGE); }
export function edgeMid(context is Context, e is Query) returns Vector
{
    return evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter;
}

// ---------------- text ----------------
// engrave text into `target`: o = centre of the text box (on the face), xd = reading direction, n = OUT of the face
export function engraveText(context is Context, id is Id, target is Query, o is Vector, xd is Vector, n is Vector, txt is string, h is number, depth is number)
{
    const nn = normalize(n);
    const w = h * TEXT_ASPECT * length(txt);
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane((o + nn * MERGE_TOL) * millimeter, nn, normalize(xd)) });
    skText(sk, "t", { "text" : txt, "fontName" : FONT, "firstCorner" : vector(-w / 2, -h / 2) * millimeter, "secondCorner" : vector(w / 2, h / 2) * millimeter });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk", true), "direction" : -nn, "endBound" : BoundingType.BLIND, "endDepth" : (depth + MERGE_TOL) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
    cutAway(context, id + "cut", target, solids(context, id + "ex"), "engrave '" ~ txt ~ "'");
}
