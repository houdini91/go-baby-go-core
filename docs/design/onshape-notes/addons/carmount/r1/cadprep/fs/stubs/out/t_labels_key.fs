FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
export const TILTS = [0, 15, 30];
export const R_MIN = 1.5;
export const CHAIR_REAR_Y0 = 110;
export const CHAIR_REAR_LEAN = 0.0875;
export const LABEL_H = [4, 5];
export const ENGRAVE_D = 0.6;
export const FONT = "OpenSans-Regular.ttf";
export const TSLOT = [20, 30, 3, 7];
export const KEY_C = 0.4;
export const SPINE = [80, 66, 40];
export const KEY_T_TOP = 12;
export const KEY_FRONT_GAP = 0.4;
export const TONGUE_TILT = [[8.4, 1.8], [6.8, 3.2], [5.2, 4.6]];
export const TAPER_DEG = 20;
export const TONGUE_WR = [-45, 3];
export const LANE = [[-15, -7.5, 7.5, 15], [3, 5, 2.5, -28, 0.2, 0.4]];
export const LAYER_R = 1.5;
export const KEY_TOP_S = SPINE[0] + SPINE[1] / 2;
export const EPS = 1e-6;
export const MERGE_TOL = 0.01;
export const OVR = 1;
export const BIG = 1000;
export const MIN_TURN_DEG = 1;
export const TEXT_ASPECT = 0.62;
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
export function volOf(context is Context, q is Query) returns number
{
if (nOf(context, q) == 0) return 0;
return evVolume(context, { "entities" : q }) / (millimeter * millimeter * millimeter);
}
export function tiltIx(tilt is number) returns number
{
for (var i = 0; i < size(TILTS); i += 1)
if (abs(TILTS[i] - tilt) < EPS) return i;
throw regenError("tilt " ~ tilt ~ " is not one of " ~ toString(TILTS));
}
export function carFwd(tilt is number) returns Vector { return vector(0, -cosD(tilt), -sinD(tilt)); }
export function carUp(tilt is number) returns Vector { return vector(0, -sinD(tilt), cosD(tilt)); }
export function carBack(tilt is number) returns Vector { return -carFwd(tilt); }
export function rearY(z is number) returns number { return CHAIR_REAR_Y0 + CHAIR_REAR_LEAN * z; }
export function rearPt(x is number, d is number, z is number) returns Vector { return vector(x, rearY(z) - d, z); }
export function slotAxis() returns Vector { return normalize(vector(0, CHAIR_REAR_LEAN, 1)); }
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
export function stackFrame(tilt is number) returns Transform
{
const u = carBack(tilt);
const rc = rearPt(0, 0, SPINE[0]);
const rt = rearPt(0, 0, KEY_TOP_S) + u * KEY_T_TOP;
const o = rc + u * dot(rt - rc, u);
return toWorld(coordSystem(o * millimeter, u, carUp(tilt)));
}
export function toChair(tr is Transform, p is Vector) returns Vector { return (tr * (p * millimeter)) / millimeter; }
export function spinePrism(context is Context, id is Id, x0 is number, len is number) returns Query
{
const hw = SPINE[2] / 2; const hh = SPINE[1] / 2;
return polyPrism(context, id, vector(x0, 0, 0), vector(0, 1, 0), vector(0, 0, 1), rectPts(-hw, -hh, hw, hh, hw), undefined, len);
}
export function xyPrismZ(context is Context, id is Id, z0 is number, P is array, len is number) returns Query
{
return polyPrism(context, id, vector(0, 0, z0), vector(1, 0, 0), vector(0, 1, 0), P, undefined, len);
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
const fe = edgesOf(faceOn(context, body, vector(0, CHAIR_REAR_Y0 + KEY_FRONT_GAP, 0), vector(0, -1, CHAIR_REAR_LEAN)));
if (nOf(context, fe) == 0) guardFail(context, "key " ~ tilt ~ ": front face (trim plane) edges not found");
roundTry(context, id + "fr", fe, [LAYER_R, R_MIN], "key front face edges");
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
export function tiltCode(tilt is number) returns string { return toString(round(tilt)) ~ "°"; }
export function keyLabel(context is Context, id is Id, body is Query, tilt is number)
{
const tr = stackFrame(tilt);
const o = toChair(tr, vector(-KEY_T_TOP / 2, SPINE[2] / 2, 0));
const xd = toChair(tr, vector(0, 0, 1)) - toChair(tr, vector(0, 0, 0));
const n = toChair(tr, vector(0, 1, 0)) - toChair(tr, vector(0, 0, 0));
engraveText(context, id, body, o, xd, n, tiltCode(tilt), LABEL_H[1], ENGRAVE_D);
}
annotation { "Feature Type Name" : "CM stub labels key" }
export const cmStubLabelsKey = defineFeature(function(context is Context, id is Id, definition is map)
precondition
{
annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean;
}
{
var sum = "";
var k = 0;
for (var tilt in TILTS)
{
setVariable(context, "cmWarn", ""); setVariable(context, "gbgKitErr", "");
const cid = id + ("c" ~ k);
var line = "CASE key label " ~ tilt ~ " -> ";
var bad = false;
try
{
const key = buildKey(context, cid + "k", tilt); const v0 = volOf(context, key); keyLabel(context, cid + "kl", key, tilt);
line = line ~ "engraved " ~ round(v0 - volOf(context, key)) ~ " mm3";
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
}, { "throwSummary" : false });
