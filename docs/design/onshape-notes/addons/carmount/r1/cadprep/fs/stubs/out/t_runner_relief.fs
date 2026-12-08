FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
export const TILTS = [0, 15, 30];
export const RAIL_TOP = 24;
export const RAIL_LEADIN = 4;
export const RAIL_HEADS_Y = [[-47, 4], [31, 84]];
export const CLICK_Y = [-34, -9, 42, 67];
export const SPOOL_Y = [16, 96];
export const R_GEN = 6;
export const RUN_R_OUTER = [[4, 4, 4], [5, 6, 6], [5, 6, 6]];
export const R_MIN = 1.5;
export const RAIL_TAIL_TAPER = 3;
export const RAIL_TAPER_SCALE = [0.62, 0.6];
export const DIMPLE_R = 1.5;
export const DIMPLE_X_OFF = -2.3636;
export const DIMPLE_Z = 2.3636;
export const RUN_X = 41.5;
export const RUN_W = 30;
export const RUN_NOSE_Y = -88;
export const RUN_TAIL_Y = 118;
export const RUN_H0 = 16;
export const BELLY = 1;
export const BELLY_FRONT = 0.8;
export const CHIN_SHAPE = [0.35, 6];
export const CHIN_NOSE = [6, 10];
export const CHIN_NOSE_R = 3.5;
export const FIT_TILTS = [[0], [0, 15, 30], [0]];
export const NOSE_PLAN_R = 15;
export const NOSE_PLAN_SET = 0.1;
export const BELLY_LAND = 24;
export const NOSE_SKI = [30, 5, 8, 7];
export const R_PROF_CONVEX = 4;
export const R_PROF_CONCAVE = 8;
export const R_PROF_SKI = 20;
export const BED_CHAMFER = 1;
export const CHIN_GAP = 3;
export const NOSE_MARGIN = 2;
export const CHAIR_FRONT_Y = -90;
export const WIN_BAND_Z = -20;
export const WIN_FLANGE = 10;
export const WIN_SPOOL_KEEP = 15;
export const WIN_NOSE_KEEP = 12;
export const WIN_TAIL_Y = 81;
export const WIN_R = 7;
export const WIN_MIN_AREA = 150;
export const ZIP_TAIL = [6, 12, 4.5];
export const CAR_KEYS = ["S", "M", "L"];
export const CAR_O = [[32.7, 55.5, 65.2], [-119.7, -96.9, -87.2], [-119.7, -96.9, -87.2]];
export const CHIN_DEPTH = [[52, 59, 63], [0, 0, 0], [0, 0, 0]];
export const BED_CHAMFER_DEG = 35;
export const TD_BETA = 40;
export const CHIN_RELIEF = [0.5, 4.5, 2.5];
export const WIN_POST = [-39.4, -27.4];
export const CHIN_KEEP = [25, 15];
export const RAIL_PROF = [[-6, -0.5], [6, -0.5], [6, 0], [12, 6], [12, 6], [-12, 6], [-12, 6], [-6, 0]];
export const RUN_XB = RUN_X - RUN_W / 2;
export const RUN_XO = RUN_X + RUN_W / 2;
export const EPS = 1e-6;
export const MERGE_TOL = 0.01;
export const OVR = 1;
export const BIG = 1000;
export const MIN_TURN_DEG = 1;
export const MIN_POLY = 3;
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
export function warn(context is Context, what is string)
{
var prev = "";
try silent { prev = getVariable(context, "cmWarn"); if (prev != "") prev = prev ~ "; "; }
setVariable(context, "cmWarn", prev ~ what);
setVariable(context, "gbgSkipped", prev ~ what);
}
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
export function warnings(context is Context) returns string { var w = ""; try silent { w = getVariable(context, "cmWarn"); } return w; }
export function stage(context is Context, st is string) { setVariable(context, "cmStage", st); }
export function stageOf(context is Context) returns string { var st = "?"; try silent { st = getVariable(context, "cmStage"); } return st; }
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
export function partLine(context is Context, label is string, q is Query) returns string
{
const n = nOf(context, qBodyType(q, BodyType.SOLID));
if (n == 0) return label ~ ": 0 solids";
return label ~ ": " ~ n ~ " solid(s) " ~ bboxStr(context, q) ~ " vol " ~ round(volOf(context, q)) ~ " mm3";
}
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
export function inFitTable(tilt is number, car is number) returns boolean
{
for (var t in FIT_TILTS[car]) if (abs(t - tilt) < EPS) return true;
return false;
}
export function zBot(tilt is number, y is number) returns number { return -RUN_H0 - (RUN_TAIL_Y - y) * tanD(tilt); }
export function carFwd(tilt is number) returns Vector { return vector(0, -cosD(tilt), -sinD(tilt)); }
export function noseD(tilt is number) returns number { return -CHAIR_FRONT_Y * cosD(tilt) - NOSE_MARGIN; }
export function polySigned(P is array) returns number
{
var a = 0;
for (var i = 0; i < size(P); i += 1) { const p = P[i]; const q = P[(i + 1) % size(P)]; a += p[0] * q[1] - q[0] * p[1]; }
return a / 2;
}
export function polyArea(P is array) returns number { return abs(polySigned(P)); }
export function pt(u is number, v is number, r is number, b is number) returns array { return [u, v, r, b]; }
export function dedupe(P is array) returns array
{
var out = [];
for (var p in P)
{
if (size(out) > 0)
{
const q = out[size(out) - 1];
if (norm(vector(p[0] - q[0], p[1] - q[1])) < MERGE_TOL) { out[size(out) - 1] = [q[0], q[1], max(q[2], p[2]), p[3]]; continue; }
}
out = append(out, p);
}
while (size(out) > 2 && norm(vector(out[0][0] - out[size(out) - 1][0], out[0][1] - out[size(out) - 1][1])) < MERGE_TOL)
out = resize(out, size(out) - 1);
return out;
}
export function clipHalf(P is array, a is number, b is number, d is number, rNew is number) returns array
{
var out = [];
const n = size(P);
for (var i = 0; i < n; i += 1)
{
const p = P[i]; const q = P[(i + 1) % n];
const fp = a * p[0] + b * p[1] - d; const fq = a * q[0] + b * q[1] - d;
const inP = fp <= EPS; const inQ = fq <= EPS;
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
export function openConvex(P is array, r is number) returns array
{
const s = polySigned(P) >= 0 ? 1 : -1;
const n = size(P);
var Q = P;
for (var i = 0; i < n; i += 1)
{
const a = vector(P[i][0], P[i][1]); const b = vector(P[(i + 1) % n][0], P[(i + 1) % n][1]);
if (norm(b - a) < MERGE_TOL) continue;
const d = normalize(b - a);
const nin = vector(-d[1], d[0]) * s;
Q = clipHalf(Q, -nin[0], -nin[1], -(dot(nin, a) + r), 0);
if (size(Q) < MIN_POLY) return [];
}
Q = dedupe(Q);
const m = size(Q);
if (m < MIN_POLY || polyArea(Q) < MERGE_TOL) return [];
var out = [];
for (var i = 0; i < m; i += 1)
{
const p0 = vector(Q[(i + m - 1) % m][0], Q[(i + m - 1) % m][1]); const p1 = vector(Q[i][0], Q[i][1]); const p2 = vector(Q[(i + 1) % m][0], Q[(i + 1) % m][1]);
const d1 = normalize(p1 - p0); const d2 = normalize(p2 - p1);
const n1 = vector(d1[1], -d1[0]) * s; const n2 = vector(d2[1], -d2[0]) * s;
const v = p1 + (n1 + n2) * (r / (1 + dot(n1, n2)));
out = append(out, pt(v[0], v[1], r, 0));
}
return out;
}
export function cornerData(P is array, pre is string) returns map
{
const n = size(P);
if (n < MIN_POLY) throw regenError("outline " ~ pre ~ ": needs 3+ vertices, got " ~ n);
var S = makeArray(n); var E = makeArray(n); var M = makeArray(n); var T = makeArray(n, 0);
var A = makeArray(n); var C = makeArray(n); var PH = makeArray(n);
for (var i = 0; i < n; i += 1)
{
const pp = P[(i + n - 1) % n]; const p = P[i]; const pn = P[(i + 1) % n];
const cur = vector(p[0], p[1]);
S[i] = cur; E[i] = cur; M[i] = undefined;
if (p[2] <= 0) continue;
if (abs(pp[3]) > EPS || abs(p[3]) > EPS) throw regenError("outline " ~ pre ~ ": rounded corner " ~ i ~ " touches a bulged edge");
const lin = norm(cur - vector(pp[0], pp[1])); const lout = norm(vector(pn[0], pn[1]) - cur);
if (lin < EPS || lout < EPS) throw regenError("outline " ~ pre ~ ": zero-length edge at vertex " ~ i);
A[i] = (cur - vector(pp[0], pp[1])) / lin; C[i] = (vector(pn[0], pn[1]) - cur) / lout;
PH[i] = acos(clampN(dot(A[i], C[i]), -1, 1));
if (PH[i] < MIN_TURN_DEG * degree) continue;
T[i] = p[2] * tan(PH[i] / 2);
}
for (var i = 0; i < n; i += 1)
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
S[i] = cur - A[i] * T[i]; E[i] = cur + C[i] * T[i];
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
const a0 = cd.E[i]; const a1 = cd.S[j];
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
export function inOutline(P is array, u is number, v is number, tol is number) returns boolean
{
var inside = false;
const n = size(P);
for (var i = 0; i < n; i += 1)
{
const a = P[i]; const b = P[(i + 1) % n];
const ab = vector(b[0] - a[0], b[1] - a[1]); const ap = vector(u - a[0], v - a[1]);
const L2 = dot(ab, ab);
const t = L2 < EPS ? 0 : clampN(dot(ap, ab) / L2, 0, 1);
if (norm(ap - ab * t) <= tol) return true;
if ((a[1] > v) != (b[1] > v) && u < a[0] + (v - a[1]) * (b[0] - a[0]) / (b[1] - a[1])) inside = !inside;
}
return inside;
}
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
export function planeFrame(o is Vector, xd is Vector, yd is Vector) returns Plane
{
const x = normalize(xd);
return plane(o * millimeter, normalize(cross(x, yd)), x);
}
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
export function polyLoft(context is Context, id is Id, o0 is Vector, P0 is array, o1 is Vector, P1 is array, xd is Vector, yd is Vector) returns Query
{
const s0 = newSketchOnPlane(context, id + "s0", { "sketchPlane" : planeFrame(o0, xd, yd) });
skRoundPoly(s0, "a", P0); skSolve(s0);
const s1 = newSketchOnPlane(context, id + "s1", { "sketchPlane" : planeFrame(o1, xd, yd) });
skRoundPoly(s1, "b", P1); skSolve(s1);
try { opLoft(context, id + "lf", { "profileSubqueries" : [qSketchRegion(id + "s0"), qSketchRegion(id + "s1")], "bodyType" : ToolBodyType.SOLID }); }
catch (e) { throw regenError("polyLoft " ~ toString(id) ~ " failed: " ~ toString(e)); }
opDeleteBodies(context, id + "dsk", { "entities" : qUnion([qCreatedBy(id + "s0", EntityType.BODY), qCreatedBy(id + "s1", EntityType.BODY)]) });
return solids(context, id + "lf");
}
export function rectPts(u0 is number, v0 is number, u1 is number, v1 is number, r is number) returns array
{
return [pt(u0, v0, r, 0), pt(u1, v0, r, 0), pt(u1, v1, r, 0), pt(u0, v1, r, 0)];
}
export function boxW(context is Context, id is Id, c0 is Vector, c1 is Vector) returns Query
{
fCuboid(context, id, { "corner1" : c0 * millimeter, "corner2" : c1 * millimeter });
return solids(context, id);
}
export function sphereW(context is Context, id is Id, c is Vector, r is number) returns Query
{
opSphere(context, id, { "center" : c * millimeter, "radius" : r * millimeter });
if (nOf(context, solids(context, id)) != 1) throw regenError("sphere not built at " ~ toString(c));
return solids(context, id);
}
export function tdPrism(context is Context, id is Id, p0 is Vector, p1 is Vector, r is number, up is Vector, cap is number) returns Query
{
const ax = normalize(p1 - p0);
var u = up - ax * dot(up, ax);
if (norm(u) < EPS) throw regenError("teardrop " ~ toString(id) ~ ": 'up' is parallel to the hole axis");
u = normalize(u);
const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(p0 * millimeter, ax, u) });
const tu = r * sinD(TD_BETA); const tv = r * cosD(TD_BETA); const pk = r / sinD(TD_BETA);
skArc(sk, "c", { "start" : vector(tu, tv) * millimeter, "mid" : vector(-r, 0) * millimeter, "end" : vector(tu, -tv) * millimeter });
if (cap > 0 && cap < pk)
{
if (cap < r) throw regenError("teardrop " ~ toString(id) ~ ": cap " ~ cap ~ " < radius " ~ r);
const s = (cap - tu) / (pk - tu); const v = tv * (1 - s);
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
export function cutAway(context is Context, id is Id, target is Query, tools is Query, what is string)
{
if (nOf(context, tools) == 0) throw regenError(what ~ ": no tool bodies");
opBoolean(context, id, { "tools" : tools, "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION });
const n = nOf(context, qBodyType(target, BodyType.SOLID));
if (n != 1) throw regenError(what ~ ": the part became " ~ n ~ " solids");
}
export function unite(context is Context, id is Id, main is Query, others is Query, what is string) returns Query
{
const all = qUnion([main, others]);
opBoolean(context, id, { "tools" : all, "operationType" : BooleanOperationType.UNION });
return one(context, all, what);
}
export function roundTry(context is Context, id is Id, edges is Query, rs is array, what is string) returns number
{
if (nOf(context, edges) == 0) throw regenError(what ~ ": no edges to round");
var why = "";
for (var k = 0; k < size(rs); k += 1)
{
var ok = false;
const sid = id + ("r" ~ k);
startFeature(context, sid);
try { opFillet(context, sid + "f", { "entities" : edges, "radius" : rs[k] * millimeter }); ok = getFeatureError(context, sid) == undefined; }
catch (e) { why = toString(e); }
if (ok) { endFeature(context, sid); if (k > 0) warn(context, what ~ ": R" ~ rs[0] ~ " failed, built R" ~ rs[k]); return rs[k]; }
abortFeature(context, sid);
}
throw regenError(what ~ ": no radius of " ~ toString(rs) ~ " worked (" ~ why ~ ")");
}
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
export function runnerProfile(tilt is number, car is number) returns array
{
const ti = tiltIx(tilt);
const o = CAR_O[car][ti];
const yn = RUN_NOSE_Y; const yt = RUN_TAIL_Y;
const rv = R_PROF_CONVEX; const rc = R_PROF_CONCAVE;
const flat = abs(tilt) < EPS;
var P = [pt(yt, 0, rv, 0), pt(yt, zBot(tilt, yt), rv, 0)];
if (flat)
{
const a = SPOOL_Y[0] + BELLY_LAND; const b = SPOOL_Y[1] - BELLY_LAND;
P = append(P, pt(b, zBot(tilt, b), 0, BELLY));
P = append(P, pt(a, zBot(tilt, a), 0, 0));
}
if (o <= 0)
{
const ys = yn + NOSE_SKI[0]; const zf = zBot(tilt, ys);
if (flat)
{
const b2 = SPOOL_Y[0] - BELLY_LAND;
P = append(P, pt(b2, zBot(tilt, b2), 0, BELLY_FRONT));
P = append(P, pt(ys + BELLY_LAND, zBot(tilt, ys + BELLY_LAND), 0, 0));
}
P = append(P, pt(ys, zf, R_PROF_SKI, 0));
P = append(P, pt(yn + NOSE_SKI[2], zf + NOSE_SKI[1], rv, 0));
P = append(P, pt(yn, min(-NOSE_SKI[1], zf + NOSE_SKI[3]), rv, 0));
}
else
{
const ye = CHAIR_FRONT_Y + o; const yc = ye - CHIN_GAP;
const zeb = zBot(tilt, ye);
const dep = max(CHIN_DEPTH[car][ti], -zeb + (flat ? R_GEN : 0));
P = append(P, pt(yc, zeb, rc, 0));
P = append(P, pt(yc, -dep, rv, 0));
P = append(P, pt(yc - CHIN_SHAPE[0] * (yc - yn), -dep, rv, 0));
P = append(P, pt(yn + CHIN_NOSE[0], -min(CHIN_NOSE[1], dep), rv, 0));
P = append(P, pt(yn, -CHIN_SHAPE[1], CHIN_NOSE_R, 0));
}
P = append(P, pt(yn, 0, rv, 0));
const fw = carFwd(tilt);
return clipHalf(dedupe(P), fw[1], fw[2], noseD(tilt), rv);
}
export function railPts(sx is number, sz is number) returns array
{
var P = [];
for (var p in RAIL_PROF) P = append(P, pt(p[0] * sx, p[1] * sz, 0, 0));
return P;
}
export function railHead(context is Context, id is Id, y0 is number, y1 is number) returns Query
{
const ya = y0 + RAIL_LEADIN; const yb = y1 - RAIL_TAIL_TAPER;
if (yb - ya < RAIL_LEADIN) throw regenError("rail head " ~ y0 ~ ".." ~ y1 ~ " is too short for its tapers");
const full = railPts(1, 1); const small = railPts(RAIL_TAPER_SCALE[0], RAIL_TAPER_SCALE[1]);
const mid = xzPrism(context, id + "m", RUN_X, ya, full, yb - ya);
const lin = xzLoft(context, id + "a", RUN_X, y0, small, ya, full);
const lout = xzLoft(context, id + "b", RUN_X, yb, full, y1, small);
return unite(context, id + "u", mid, qUnion([lin, lout]), "rail head " ~ y0);
}
export function nosePlanTan() returns Vector
{
const R = NOSE_PLAN_R; const b = TD_BETA * degree;
return vector(RUN_X - R * sin(b), RUN_NOSE_Y + R - R * cos(b));
}
export function noseCutter(context is Context, id is Id) returns Query
{
const R = NOSE_PLAN_R; const yn = RUN_NOSE_Y + NOSE_PLAN_SET; const b = TD_BETA * degree;
const T = nosePlanTan() + vector(0, NOSE_PLAN_SET);
const xe = RUN_XB - OVR;
const ye = T[1] + (T[0] - xe) * tan(b);
const P = [pt(RUN_XO + OVR, yn - OVR, 0, 0), pt(RUN_XO + OVR, yn + R, 0, 0), pt(RUN_XO, yn + R, 0, 0), pt(RUN_XO, yn, R, 0),
pt(RUN_X - R * tan(b / 2), yn, R, 0), pt(xe, ye, 0, 0), pt(xe, yn - OVR, 0, 0)];
return polyPrism(context, id, vector(0, 0, -BIG), vector(1, 0, 0), vector(0, 1, 0), P, undefined, 2 * BIG);
}
export function sideWallEdges(context is Context, body is Query) returns Query
{
const R = NOSE_PLAN_R; const b = TD_BETA * degree; const T = nosePlanTan();
const c = vector(RUN_X, RUN_NOSE_Y + R + NOSE_PLAN_SET); const nl = vector(sin(b), cos(b));
const T2 = vector(T[0], T[1] + NOSE_PLAN_SET);
var out = [];
for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
{
const tl = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 });
const p = tl.origin / millimeter; const q = vector(p[0], p[1]);
if (abs(tl.direction[2]) > 1 - MERGE_TOL && (norm(q - vector(RUN_XO, c[1])) < MERGE_TOL || norm(q - T2) < MERGE_TOL)) continue;
const onOut = abs(p[0] - RUN_XO) < MERGE_TOL;
const onBullet = abs(norm(q - c) - R) < MERGE_TOL && p[1] <= c[1] + MERGE_TOL && p[0] >= T[0] - MERGE_TOL;
const onLine = abs(dot(nl, q - T2)) < MERGE_TOL && p[0] <= T[0] + MERGE_TOL && p[0] > RUN_XB + MERGE_TOL;
if (onOut || onBullet || onLine) out = append(out, e);
}
return qUnion(out);
}
export function runnerBody(context is Context, id is Id, tilt is number, car is number) returns map
{
stage(context, "runner " ~ tilt ~ ": profile");
const P = runnerProfile(tilt, car);
var body = polyPrism(context, id + "pf", vector(RUN_XB, 0, 0), vector(0, 1, 0), vector(0, 0, 1), P, undefined, RUN_W);
stage(context, "runner " ~ tilt ~ ": plan nose");
cutAway(context, id + "np", body, noseCutter(context, id + "nc"), "runner " ~ tilt ~ " plan nose");
stage(context, "runner " ~ tilt ~ ": outer rounds");
const outer = faceOn(context, body, vector(RUN_XO, 0, 0), vector(1, 0, 0));
if (nOf(context, outer) != 1) throw regenError("runner " ~ tilt ~ ": outboard face not found (" ~ nOf(context, outer) ~ ")");
const walls = sideWallEdges(context, body);
const chin = CAR_O[car][tiltIx(tilt)] > 0;
var r = RUN_R_OUTER[car][tiltIx(tilt)];
if (chin)
{
try { roundTry(context, id + "ro", walls, [r], "runner " ~ tilt ~ " outer edges (chin runner)"); }
catch (e) { guardFail(context, "runner " ~ tilt ~ " outer edges (chin runner, leg band): R" ~ r ~ " failed: " ~ toString(e)); }
}
else
r = roundTry(context, id + "ro", walls, [r, R_MIN], "runner " ~ tilt ~ " outer edges");
stage(context, "runner " ~ tilt ~ ": bed chamfer");
const bed = faceOn(context, body, vector(RUN_XB, 0, 0), vector(-1, 0, 0));
bedChamfer(context, id + "bc", edgesOf(bed), BED_CHAMFER_DEG, "runner " ~ tilt);
stage(context, "runner " ~ tilt ~ ": rail heads");
var heads = [];
for (var k = 0; k < size(RAIL_HEADS_Y); k += 1)
heads = append(heads, railHead(context, id + ("rh" ~ k), RAIL_HEADS_Y[k][0], RAIL_HEADS_Y[k][1]));
body = unite(context, id + "ru", body, qUnion(heads), "runner + rail heads");
stage(context, "runner " ~ tilt ~ ": click dimples");
var dm = [];
var k = 0;
for (var y in CLICK_Y)
for (var sx in [-1, 1])
{
dm = append(dm, sphereW(context, id + ("dm" ~ k), vector(RUN_X + sx * (RAIL_TOP / 2 + DIMPLE_X_OFF), y, DIMPLE_Z), DIMPLE_R));
k += 1;
}
cutAway(context, id + "dmc", body, qUnion(dm), "click dimples");
return { "body" : body, "r" : r };
}
export function splitBays(bays is array, K is array) returns array
{
var out = bays;
for (var kk in K)
{
var nx = [];
for (var b in out)
{
if (kk[1] <= b[0] || kk[0] >= b[1]) { nx = append(nx, b); continue; }
if (kk[0] > b[0]) nx = append(nx, [b[0], kk[0]]);
if (kk[1] < b[1]) nx = append(nx, [kk[1], b[1]]);
}
out = nx;
}
return out;
}
export function windowPolys(tilt is number, car is number) returns array
{
if (abs(tilt) < EPS) return [];
const ti = tiltIx(tilt);
const t = tanD(tilt);
const zb0 = -RUN_H0 - RUN_TAIL_Y * t;
const fw = carFwd(tilt);
const o = CAR_O[car][ti];
var bays = [[-BIG, SPOOL_Y[0] - WIN_SPOOL_KEEP]];
for (var i = 0; i + 1 < size(SPOOL_Y); i += 1) bays = append(bays, [SPOOL_Y[i] + WIN_SPOOL_KEEP, SPOOL_Y[i + 1] - WIN_SPOOL_KEEP]);
var keeps = [WIN_POST];
if (o > 0) keeps = append(keeps, [CHAIR_FRONT_Y + o - CHIN_KEEP[0], CHAIR_FRONT_Y + o + CHIN_KEEP[1]]);
bays = splitBays(bays, keeps);
var out = [];
for (var c in bays)
{
const y0 = c[0]; const y1 = min(c[1], WIN_TAIL_Y);
if (y1 - y0 < 2 * WIN_R) continue;
var P = rectPts(y0, -BIG, y1, WIN_BAND_Z, 0);
P = clipHalf(P, t, -1, -(zb0 + WIN_FLANGE), 0);
P = clipHalf(P, fw[1], fw[2], noseD(tilt) - WIN_NOSE_KEEP, 0);
if (size(P) < MIN_POLY) continue;
const R = openConvex(P, WIN_R);
if (size(R) < MIN_POLY || polyArea(R) < WIN_MIN_AREA) continue;
out = append(out, R);
}
return out;
}
export function zipTools(context is Context, id is Id, tilt is number) returns Query
{
const y = RUN_TAIL_Y - ZIP_TAIL[0];
const hl = ZIP_TAIL[1] / 2; const hw = ZIP_TAIL[2] / 2;
const zlow = zBot(tilt, y - hw) - OVR;
const slot = polyPrism(context, id + "s", vector(0, 0, zlow), vector(1, 0, 0), vector(0, 1, 0), rectPts(RUN_X - hl, y - hw, RUN_X + hl, y + hw, hw), undefined, OVR - zlow);
const tip = tdPrism(context, id + "t", vector(RUN_X + hl - hw, y, zlow), vector(RUN_X + hl - hw, y, OVR), hw, vector(1, 0, 0), 0);
return qUnion([slot, tip]);
}
export function chinRelief(context is Context, id is Id, tilt is number, car is number) returns Query
{
const ye = CHAIR_FRONT_Y + CAR_O[car][tiltIx(tilt)] + CHIN_RELIEF[0];
return boxW(context, id, vector(RUN_XB - OVR, ye - CHIN_RELIEF[1], -BIG), vector(RUN_XO + OVR, ye + CHIN_RELIEF[1], zBot(tilt, ye - CHIN_RELIEF[0]) + CHIN_RELIEF[2]));
}
export function reliefCuts(context is Context, id is Id, body is Query, tilt is number, car is number) returns number
{
if (CAR_O[car][tiltIx(tilt)] > 0)
{
stage(context, "runner " ~ tilt ~ ": chin relief");
cutAway(context, id + "cr", body, chinRelief(context, id + "ct", tilt, car), "runner chin relief");
}
stage(context, "runner " ~ tilt ~ ": windows");
const wins = windowPolys(tilt, car);
var wt = [];
var used = [];
for (var i = 0; i < size(wins); i += 1)
{
try { cornerData(wins[i], "w" ~ i); }
catch (e) { guardFail(context, "runner " ~ tilt ~ " window " ~ i ~ ": WIN_R corners do not fit (" ~ toString(e) ~ ")"); }
wt = append(wt, polyPrism(context, id + ("wp" ~ i), vector(RUN_XB - OVR, 0, 0), vector(0, 1, 0), vector(0, 0, 1), wins[i], undefined, RUN_W + 2 * OVR));
used = append(used, wins[i]);
}
if (size(wt) > 0)
{
cutAway(context, id + "wc", body, qUnion(wt), "runner windows");
const outer = faceOn(context, body, vector(RUN_XO, 0, 0), vector(1, 0, 0));
var we = [];
for (var e in evaluateQuery(context, edgesOf(outer)))
{
const m = edgeMid(context, e);
for (var W in used) if (inOutline(W, m[1], m[2], WIN_R)) { we = append(we, e); break; }
}
if (size(we) == 0) guardFail(context, "runner " ~ tilt ~ ": window mouth edges not found (mouths would be left sharp)");
try { roundTry(context, id + "wr", qUnion(we), [R_MIN], "runner " ~ tilt ~ " window mouths"); }
catch (e) { guardFail(context, "runner " ~ tilt ~ ": window mouths not rounded R" ~ R_MIN ~ " (" ~ toString(e) ~ ")"); }
}
stage(context, "runner " ~ tilt ~ ": tail zip slot");
cutAway(context, id + "zc", body, zipTools(context, id + "zt", tilt), "runner tail zip slot");
return size(used);
}
annotation { "Feature Type Name" : "CM stub runner relief" }
export const cmStubRunnerRelief = defineFeature(function(context is Context, id is Id, definition is map)
precondition
{
annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec);
annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean;
}
{
var sum = "";
var k = 0;
for (var tilt in TILTS)
for (var car in ["S", "M"])
{
if (definition.caseN >= 0 && definition.caseN != k) { k += 1; continue; }
if (!inFitTable(tilt, carIx(car)))
{
const skip = "CASE " ~ k ~ " tilt " ~ tilt ~ " car " ~ car ~ " -> skipped: not in fit table";
println(skip); sum = sum ~ "\n-- " ~ skip; k += 1; continue;
}
setVariable(context, "cmWarn", ""); setVariable(context, "gbgKitErr", "");
const cid = id + ("c" ~ k);
var line = "CASE " ~ k ~ " tilt " ~ tilt ~ " car " ~ car ~ " -> ";
var bad = false;
try
{
const rb = runnerBody(context, cid + "rbd", tilt, carIx(car));
const nw = reliefCuts(context, cid + "r", rb.body, tilt, carIx(car));
line = line ~ partLine(context, "runner (body + relief)", rb.body) ~ " | windows " ~ nw;
opDeleteBodies(context, cid + "d", { "entities" : qAllModifiableSolidBodies() });
}
catch (e) { bad = true; line = line ~ "THROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
var ke = ""; try silent { ke = getVariable(context, "gbgKitErr"); }
line = line ~ " | warn [" ~ warnings(context) ~ "] | kitErr [" ~ ke ~ "]";
println(line);
sum = sum ~ "\n" ~ (bad ? "X " : "ok ") ~ line;
k += 1;
}
println("SUMMARY " ~ sum);
if (definition.throwSummary) throw regenError("SUMMARY " ~ sum);
}, { "caseN" : -1, "throwSummary" : false });
