FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
export const TILTS = [0, 15, 30];
export const POSITIONS = [0, 25];
export const R_GEN = 6;
export const R_MIN = 1.5;
export const R_PROF_CONVEX = 4;
export const BED_CHAMFER = 1;
export const CHAIR_REAR_Y0 = 110;
export const CHAIR_REAR_LEAN = 0.0875;
export const M6_BORE = 6.6;
export const NUT_SLOT_Y = 10.2;
export const NUT_HEX_END = 5.9;
export const TSLOT = [20, 30, 3, 7];
export const KEY_C = 0.4;
export const SPINE = [80, 66, 40];
export const KEY_T_TOP = 12;
export const KEY_FRONT_GAP = 0;
export const TONGUE_TILT = [[8.4, 1.8], [6.8, 3.2], [5.2, 4.6]];
export const TAPER_DEG = 20;
export const TONGUE_WR = [-29, 3];
export const GROOVE_C = 0.4;
export const GROOVE_WR = [-34, 16];
export const LANE = [[-15, -7.5, 7.5, 15], [3, 5, 2.5, -28, 0.2, 0.4]];
export const LAYERS = [11, 25, 44];
export const LAYER_CODE = [[0, 1, 2], [[1, 2, 3], [2, 3], [3]]];
export const LAYER_R = 1.5;
export const STACK_SCREW = [24, 11.2, 3.8];
export const LAYER_WIN = [[12.5, 2.5, -8, 15.5], [23, 14, -8, 6]];
export const FOOT = [14, 90, 60, 30, 18];
export const FOOT_R = [10, 6];
export const FOOT_SCREW = [[-30, 0, 30], [5, 10, 3.5]];
export const FOOT_NUT_U = [4, 9.4];
export const FOOT_ZIP = [47, 1.75, 2.25];
export const CAR_KEYS = ["S", "M", "L"];
export const CAR_STACK = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
export const KEY_TOP_S = SPINE[0] + SPINE[1] / 2;
export const EPS = 1e-6;
export const MERGE_TOL = 0.01;
export const OVR = 1;
export const BIG = 1000;
export const MIN_TURN_DEG = 1;
export const MIN_POLY = 3;
export function v3(x is number, y is number, z is number) returns Vector { return vector(x, y, z) * millimeter; }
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
export function carFwd(tilt is number) returns Vector { return vector(0, -cosD(tilt), -sinD(tilt)); }
export function carUp(tilt is number) returns Vector { return vector(0, -sinD(tilt), cosD(tilt)); }
export function carBack(tilt is number) returns Vector { return -carFwd(tilt); }
export function rearY(z is number) returns number { return CHAIR_REAR_Y0 + CHAIR_REAR_LEAN * z; }
export function rearPt(x is number, d is number, z is number) returns Vector { return vector(x, rearY(z) - d, z); }
export function slotAxis() returns Vector { return normalize(vector(0, CHAIR_REAR_LEAN, 1)); }
export function moveBy(d is Vector) returns Transform { return transform(d * millimeter); }
export function polySigned(P is array) returns number
{
var a = 0;
for (var i = 0; i < size(P); i += 1) { const p = P[i]; const q = P[(i + 1) % size(P)]; a += p[0] * q[1] - q[0] * p[1]; }
return a / 2;
}
export function pt(u is number, v is number, r is number, b is number) returns array { return [u, v, r, b]; }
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
export function rectPts(u0 is number, v0 is number, u1 is number, v1 is number, r is number) returns array
{
return [pt(u0, v0, r, 0), pt(u1, v0, r, 0), pt(u1, v1, r, 0), pt(u0, v1, r, 0)];
}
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
export function tdPrism(context is Context, id is Id, p0 is Vector, p1 is Vector, r is number, up is Vector, cap is number) returns Query
{
const ax = normalize(p1 - p0);
var u = up - ax * dot(up, ax);
if (norm(u) < EPS) throw regenError("teardrop " ~ toString(id) ~ ": 'up' is parallel to the hole axis");
u = normalize(u);
const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(p0 * millimeter, ax, u) });
const c45 = r * sqrt(0.5); const pk = r * sqrt(2);
skArc(sk, "c", { "start" : vector(c45, c45) * millimeter, "mid" : vector(-r, 0) * millimeter, "end" : vector(c45, -c45) * millimeter });
if (cap > 0 && cap < pk)
{
if (cap < r) throw regenError("teardrop " ~ toString(id) ~ ": cap " ~ cap ~ " < radius " ~ r);
const s = (cap - c45) / (pk - c45); const v = c45 * (1 - s);
skLineSegment(sk, "a", { "start" : vector(c45, c45) * millimeter, "end" : vector(cap, v) * millimeter });
skLineSegment(sk, "f", { "start" : vector(cap, v) * millimeter, "end" : vector(cap, -v) * millimeter });
skLineSegment(sk, "b", { "start" : vector(cap, -v) * millimeter, "end" : vector(c45, -c45) * millimeter });
}
else
{
skLineSegment(sk, "a", { "start" : vector(c45, c45) * millimeter, "end" : vector(pk, 0) * millimeter });
skLineSegment(sk, "b", { "start" : vector(pk, 0) * millimeter, "end" : vector(c45, -c45) * millimeter });
}
skSolve(sk);
opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : ax, "endBound" : BoundingType.BLIND, "endDepth" : norm(p1 - p0) * millimeter });
opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
return solids(context, id + "ex");
}
export function halfSpace(context is Context, id is Id, o is Vector, n is Vector) returns Query
{
const z = normalize(n);
var x = cross(z, vector(0, 0, 1));
if (norm(x) < 0.5) x = cross(z, vector(1, 0, 0));
fCuboid(context, id + "b", { "corner1" : v3(-BIG, -BIG, 0), "corner2" : v3(BIG, BIG, BIG) });
opTransform(context, id + "t", { "bodies" : qCreatedBy(id + "b", EntityType.BODY), "transform" : toWorld(coordSystem(o * millimeter, normalize(x), z)) });
return solids(context, id + "b");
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
export function copyBodies(context is Context, id is Id, q is Query) returns Query
{
opPattern(context, id, { "entities" : q, "transforms" : [identityTransform()], "instanceNames" : ["c"] });
return solids(context, id);
}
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
export function faceOn(context is Context, body is Query, o is Vector, n is Vector) returns Query
{
return qCoincidesWithPlane(qOwnedByBody(body, EntityType.FACE), plane(o * millimeter, normalize(n)));
}
export function edgesOf(face is Query) returns Query { return qAdjacent(face, AdjacencyType.EDGE, EntityType.EDGE); }
export function stackFrame(tilt is number) returns Transform
{
const u = carBack(tilt);
const rc = rearPt(0, 0, SPINE[0]);
const rt = rearPt(0, 0, KEY_TOP_S) + u * KEY_T_TOP;
const o = rc + u * dot(rt - rc, u);
return toWorld(coordSystem(o * millimeter, u, carUp(tilt)));
}
export function stackSeq(depth is number) returns array
{
const n = size(LAYERS);
for (var m = 0; m < 2 ^ n; m += 1)
{
var s = 0; var seq = [];
for (var i = 0; i < n; i += 1) if (floor(m / 2 ^ i) % 2 == 1) { s += LAYERS[i]; seq = append(seq, LAYERS[i]); }
if (abs(s - depth) < EPS) return seq;
}
throw regenError("stack depth " ~ depth ~ " cannot be built from the layers " ~ toString(LAYERS));
}
export function layerIx(t is number) returns number
{
for (var i = 0; i < size(LAYERS); i += 1) if (abs(LAYERS[i] - t) < EPS) return i;
throw regenError("layer " ~ t ~ " is not one of " ~ toString(LAYERS));
}
export function spinePrism(context is Context, id is Id, x0 is number, len is number) returns Query
{
const hw = SPINE[2] / 2; const hh = SPINE[1] / 2;
return polyPrism(context, id, vector(x0, 0, 0), vector(0, 1, 0), vector(0, 0, 1), rectPts(-hw, -hh, hw, hh, hw), undefined, len);
}
export function spineTopAt(y is number, margin is number) returns number
{
const hw = SPINE[2] / 2;
return SPINE[1] / 2 - hw + sqrt(max(hw * hw - y * y, 0)) - margin;
}
export function xyPrismZ(context is Context, id is Id, z0 is number, P is array, len is number) returns Query
{
return polyPrism(context, id, vector(0, 0, z0), vector(1, 0, 0), vector(0, 1, 0), P, undefined, len);
}
export function laneTongue(context is Context, id is Id, i is number) returns Query
{
const v = LANE[0][i]; const nk = LANE[1][0] / 2; const hd = LANE[1][1] / 2; const lh = LANE[1][2];
const z1 = spineTopAt(abs(v) + hd, LAYER_R);
return xyPrismZ(context, id, LANE[1][3], [pt(OVR, v - nk, 0, 0), pt(OVR, v + nk, 0, 0), pt(-lh, v + hd, 0, 0), pt(-lh, v - hd, 0, 0)], z1 - LANE[1][3]);
}
export function laneSocket(context is Context, id is Id, i is number, t is number) returns Query
{
const v = LANE[0][i]; const c = LANE[1][4];
const nk = LANE[1][0] / 2 + c; const hd = LANE[1][1] / 2 + c; const lh = LANE[1][2] + c;
const z0 = LANE[1][3] - c;
return xyPrismZ(context, id, z0, [pt(t + OVR, v - nk, 0, 0), pt(t + OVR, v + nk, 0, 0), pt(t - lh, v + hd, 0, 0), pt(t - lh, v - hd, 0, 0)], SPINE[1] / 2 + OVR - z0);
}
export function taperSection(tilt is number, grow is number) returns array
{
const td = TONGUE_TILT[tiltIx(tilt)];
const w = td[0] / 2; const d = td[1]; const tn = tanD(TAPER_DEG);
return [pt(-OVR, -(w + OVR * tn + grow), 0, 0), pt(d + grow, -(w - d * tn + grow), 0, 0), pt(d + grow, w - d * tn + grow, 0, 0), pt(-OVR, w + OVR * tn + grow, 0, 0)];
}
export function buildKey(context is Context, id is Id, tilt is number) returns Query
{
stage(context, "key " ~ tilt ~ ": body");
const tr = stackFrame(tilt);
const ext = KEY_T_TOP + SPINE[1];
var body = spinePrism(context, id + "b", -ext, ext);
roundTry(context, id + "br", edgesOf(faceOn(context, body, vector(0, 0, 0), vector(1, 0, 0))), [LAYER_R], "key rear face edges");
opTransform(context, id + "bt", { "bodies" : body, "transform" : tr });
const hs = halfSpace(context, id + "hs", vector(0, CHAIR_REAR_Y0 + KEY_FRONT_GAP, 0), vector(0, -1, CHAIR_REAR_LEAN));
cutAway(context, id + "trim", body, hs, "key trim at the chair rear plane");
try { roundTry(context, id + "fr", edgesOf(faceOn(context, body, vector(0, CHAIR_REAR_Y0 + KEY_FRONT_GAP, 0), vector(0, -1, CHAIR_REAR_LEAN))), [LAYER_R], "key front face edges"); }
catch (e) { warn(context, toString(e)); }
stage(context, "key " ~ tilt ~ ": T tongue");
const s0 = SPINE[0] - SPINE[1] / 2; const s1 = SPINE[0] + SPINE[1] / 2;
const hn = TSLOT[0] / 2 - KEY_C; const hh = TSLOT[1] / 2 - KEY_C; const dl = TSLOT[2] + KEY_C; const dd = TSLOT[3] - KEY_C;
const T = polyPrism(context, id + "t", vector(0, rearY(s0), s0), vector(1, 0, 0), vector(0, 1, 0),
[pt(-hn, OVR, 0, 0), pt(hn, OVR, 0, 0), pt(hn, -dl, 0, 0), pt(hh, -dl, 0, 0), pt(hh, -dd, 0, 0), pt(-hh, -dd, 0, 0), pt(-hh, -dl, 0, 0), pt(-hn, -dl, 0, 0)],
slotAxis(), (s1 - s0) / slotAxis()[2]);
body = unite(context, id + "tu", body, T, "key + T");
stage(context, "key " ~ tilt ~ ": tapered tongue + lane relief");
const tg = xyPrismZ(context, id + "tg", TONGUE_WR[0], taperSection(tilt, 0), TONGUE_WR[1] - TONGUE_WR[0]);
opTransform(context, id + "tgt", { "bodies" : tg, "transform" : tr });
body = unite(context, id + "tgu", body, tg, "key + tapered tongue");
var rl = [];
const rw = LANE[1][1] / 2 + LANE[1][5]; const rd = LANE[1][2] + LANE[1][5];
for (var i = 0; i < size(LANE[0]); i += 1)
rl = append(rl, boxW(context, id + ("rl" ~ i), vector(-rd, LANE[0][i] - rw, -SPINE[1]), vector(OVR, LANE[0][i] + rw, SPINE[1])));
opTransform(context, id + "rlt", { "bodies" : qUnion(rl), "transform" : tr });
cutAway(context, id + "rlc", body, qUnion(rl), "key lane relief");
return body;
}
export function buildLayer(context is Context, id is Id, t is number, tilt is number) returns Query
{
const li = layerIx(t);
stage(context, "layer " ~ t ~ ": body");
var body = spinePrism(context, id + "b", 0, t);
roundTry(context, id + "rf", edgesOf(faceOn(context, body, vector(0, 0, 0), vector(-1, 0, 0))), [LAYER_R], "layer front edges");
roundTry(context, id + "rr", edgesOf(faceOn(context, body, vector(t, 0, 0), vector(1, 0, 0))), [LAYER_R], "layer rear edges");
body = unite(context, id + "tu", body, laneTongue(context, id + "tg", LAYER_CODE[0][li]), "layer + lane tongue");
stage(context, "layer " ~ t ~ ": sockets, groove, screw, window");
var tl = [];
var k = 0;
for (var lane in LAYER_CODE[1][li]) { tl = append(tl, laneSocket(context, id + ("so" ~ k), lane, t)); k += 1; }
tl = append(tl, xyPrismZ(context, id + "gr", GROOVE_WR[0], taperSection(tilt, GROOVE_C), GROOVE_WR[1] - GROOVE_WR[0]));
tl = append(tl, stackScrewTools(context, id + "ss", t + OVR));
if (li > 0)
{
const W = LAYER_WIN[li - 1];
const hw = SPINE[2] / 2 + OVR;
tl = append(tl, polyPrism(context, id + "wn", vector(0, -hw, 0), vector(0, 0, 1), vector(1, 0, 0),
rectPts(W[2] - W[3] - W[1], W[0] - W[1], W[2] + W[3] + W[1], W[0] + W[1], W[1]), undefined, 2 * hw));
}
cutAway(context, id + "c", body, qUnion(tl), "layer " ~ t ~ " cuts");
return body;
}
export function stackScrewTools(context is Context, id is Id, xEnd is number) returns Query
{
const zs = STACK_SCREW[0];
return qUnion([cylW(context, id + "b", vector(-OVR, 0, zs), vector(xEnd, 0, zs), M6_BORE / 2),
cylW(context, id + "h", vector(-OVR, 0, zs), vector(STACK_SCREW[2], 0, zs), STACK_SCREW[1] / 2)]);
}
export function buildFoot(context is Context, id is Id, tilt is number) returns Query
{
const T = FOOT[0]; const H = FOOT[1]; const lx = FOOT[2]; const lw = FOOT[3] / 2;
stage(context, "foot: outline");
var parts = [];
for (var s in [-1, 1])
parts = append(parts, polyPrism(context, id + ("lb" ~ (s + 1)), vector(0, 0, 0), vector(0, 1, 0), vector(0, 0, 1), rectPts(s * lx - lw, -H / 2, s * lx + lw, H / 2, lw), undefined, T));
parts = append(parts, polyPrism(context, id + "wa", vector(0, 0, 0), vector(0, 1, 0), vector(0, 0, 1), rectPts(-lx, -H / 2 + FOOT[4], lx, H / 2 - FOOT[4], 0), undefined, T));
parts = append(parts, spinePrism(context, id + "sp", 0, T));
var body = unite(context, id + "u", parts[0], qUnion(parts), "foot outline");
var soft = [];
for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
{
const tl = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 });
if (abs(dot(tl.direction, vector(1, 0, 0))) < 1 - MERGE_TOL) continue;
if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONCAVE) soft = append(soft, e);
}
if (size(soft) == 0) throw regenError("foot: no concave outline corners found to soften");
roundTry(context, id + "so", qUnion(soft), [FOOT_R[0], R_GEN, R_PROF_CONVEX], "foot outline corners");
roundTry(context, id + "fr", edgesOf(faceOn(context, body, vector(0, 0, 0), vector(-1, 0, 0))), [FOOT_R[1], R_PROF_CONVEX, R_MIN], "foot front edges");
try { opChamfer(context, id + "bc", { "entities" : edgesOf(faceOn(context, body, vector(T, 0, 0), vector(1, 0, 0))), "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : BED_CHAMFER * millimeter }); }
catch (e) { throw regenError("foot bed chamfer failed: " ~ toString(e)); }
body = unite(context, id + "tu", body, laneTongue(context, id + "tg", size(LANE[0]) - 1), "foot + lane tongue F");
stage(context, "foot: groove, stack nut, screws, zip slots");
var tl = [xyPrismZ(context, id + "gr", GROOVE_WR[0], taperSection(tilt, GROOVE_C), GROOVE_WR[1] - GROOVE_WR[0])];
const zs = STACK_SCREW[0];
tl = append(tl, cylW(context, id + "sb", vector(-OVR, 0, zs), vector(T - FOOT_NUT_U[0] / 2, 0, zs), M6_BORE / 2));
const h = NUT_SLOT_Y / 2; const he = NUT_HEX_END;
tl = append(tl, polyPrism(context, id + "nu", vector(FOOT_NUT_U[0], 0, 0), vector(0, 1, 0), vector(0, 0, 1),
[pt(-h, -H / 2 - OVR, 0, 0), pt(h, -H / 2 - OVR, 0, 0), pt(h, zs + he / 2, 0, 0), pt(0, zs + he, 0, 0), pt(-h, zs + he / 2, 0, 0)], undefined, FOOT_NUT_U[1] - FOOT_NUT_U[0]));
var k = 0;
for (var s in [-1, 1])
for (var z in FOOT_SCREW[0])
{
tl = append(tl, cylW(context, id + ("fs" ~ k), vector(-OVR, s * lx, z), vector(T + OVR, s * lx, z), FOOT_SCREW[1][0] / 2));
tl = append(tl, cylW(context, id + ("fp" ~ k), vector(-OVR, s * lx, z), vector(FOOT_SCREW[1][2], s * lx, z), FOOT_SCREW[1][1] / 2));
k += 1;
}
const zr = FOOT_ZIP[2]; const zh = FOOT_ZIP[1];
for (var s in [-1, 1])
{
const y = s * FOOT_ZIP[0];
const sid = id + ("z" ~ (s + 1));
tl = append(tl, xyPrismZ(context, sid + "s", -H / 2 - OVR, rectPts(T / 2 - zr, y - zh - zr, T / 2 + zr, y + zh + zr, zr), H + 2 * OVR));
for (var j in [-1, 1])
tl = append(tl, tdPrism(context, sid + ("t" ~ (j + 1)), vector(T / 2, y + j * zh, -H / 2 - OVR), vector(T / 2, y + j * zh, H / 2 + OVR), zr, vector(-1, 0, 0), 0));
}
cutAway(context, id + "c", body, qUnion(tl), "foot cuts");
return body;
}
annotation { "Feature Type Name" : "CM stub back" }
export const cmStubBack = defineFeature(function(context is Context, id is Id, definition is map)
precondition
{
annotation { "Name" : "Case (-1 = all tilts)" } isInteger(definition.caseN, { (unitless) : [-1, -1, 9] } as IntegerBoundSpec);
annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean;
}
{
var sum = "";
for (var k = 0; k < size(TILTS); k += 1)
{
if (definition.caseN >= 0 && definition.caseN != k) continue;
const tilt = TILTS[k];
for (var pos in POSITIONS)
{
setVariable(context, "cmWarn", "");
const cid = id + ("c" ~ k ~ "_" ~ round(pos));
var line = "CASE tilt " ~ tilt ~ " pos " ~ pos ~ " -> ";
var bad = false;
try
{
const tr = stackFrame(tilt);
const key = buildKey(context, cid + "key", tilt);
line = line ~ "\n " ~ partLine(context, "key", key);
const d0 = CAR_STACK[carIx("M")][k];
const depth = d0 + (pos > EPS ? POSITIONS[size(POSITIONS) - 1] : 0);
var a = d0 - depth;
var first = undefined;
for (var t in stackSeq(depth))
{
const l = buildLayer(context, cid + ("L" ~ round(t)), t, tilt);
opTransform(context, cid + ("Lm" ~ round(t)), { "bodies" : l, "transform" : moveBy(vector(0, pos, 0)) * tr * moveBy(vector(a, 0, 0)) });
line = line ~ "\n " ~ partLine(context, "layer " ~ t, l);
if (first == undefined) first = l;
a += t;
}
const f = buildFoot(context, cid + "foot", tilt);
opTransform(context, cid + "fm", { "bodies" : f, "transform" : moveBy(vector(0, pos, 0)) * tr * moveBy(vector(a, 0, 0)) });
line = line ~ "\n " ~ partLine(context, "foot", f);
line = line ~ "\n overlap key x first stack part: " ~ roundToPrecision(overlapVol(context, cid + "o", key, first == undefined ? f : first), 1) ~ " mm3";
opDeleteBodies(context, cid + "d", { "entities" : qAllModifiableSolidBodies() });
}
catch (e) { bad = true; line = line ~ "THROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
println(line ~ "\n warn [" ~ warnings(context) ~ "]");
sum = sum ~ tilt ~ "/" ~ pos ~ (bad ? " X; " : " ok; ");
}
}
for (var t in LAYERS)
{
var line = "LAYER " ~ t ~ " -> "; var bad = false;
try { line = line ~ partLine(context, "layer", buildLayer(context, id + ("L" ~ round(t)), t, TILTS[1])); }
catch (e) { bad = true; line = line ~ "THROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
println(line);
}
println("SUMMARY " ~ sum);
if (definition.throwSummary) throw regenError("SUMMARY " ~ sum);
}, { "caseN" : -1, "throwSummary" : false });
