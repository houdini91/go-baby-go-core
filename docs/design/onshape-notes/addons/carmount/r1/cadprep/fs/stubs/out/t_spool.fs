FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
export const TILTS = [0, 15, 30];
export const SPOOL_Y = [16, 96];
export const R_MIN = 1.5;
export const RUN_X = 45;
export const RUN_TAIL_Y = 118;
export const RUN_H0 = 16;
export const BED_CHAMFER = 1;
export const M6_BORE = 6.6;
export const NUT_H = 5.2;
export const NUT_SLOT_Y = 10.2;
export const NUT_HEX_END = 5.9;
export const LABEL_H = [4, 5];
export const ENGRAVE_D = 0.6;
export const FONT = "OpenSans-Regular.ttf";
export const SPOOL_BOSS = [40, 0.25, 3, 2];
export const SPOOL_PLATE = [60, 8, 12, 2.5];
export const SPOOL_BOSS_H = [12, 12, 12];
export const CAR_KEYS = ["S", "M", "L"];
export const PN = { "runner" : "GBG-CM-RUN", "spool" : "GBG-CM-SPL", "key" : "GBG-CM-KEY", "layer" : "GBG-CM-LAY", "foot" : "GBG-CM-FOOT", "base" : "GBG-CH-BASE-CR", "coupon" : "GBG-CM-CPN" };
export const EPS = 1e-6;
export const MERGE_TOL = 0.01;
export const OVR = 1;
export const MIN_TURN_DEG = 1;
export const TEXT_ASPECT = 0.62;
export const MIN_POLY = 3;
export function v3(x is number, y is number, z is number) returns Vector { return vector(x, y, z) * millimeter; }
export function clampN(x is number, a is number, b is number) returns number { return min(max(x, a), b); }
export function r1(x) returns number { return roundToPrecision(x, 1); }
export function tanD(a is number) returns number { return tan(a * degree); }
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
export function zBot(tilt is number, y is number) returns number { return -RUN_H0 - (RUN_TAIL_Y - y) * tanD(tilt); }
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
export function spoolTop(bossH is number) returns number { return SPOOL_PLATE[1] + bossH; }
export function hexPts(u0 is number, v0 is number) returns array
{
const h = NUT_SLOT_Y / 2; const e = NUT_HEX_END;
return [pt(u0 + e, v0, 0, 0), pt(u0 + e / 2, v0 + h, 0, 0), pt(u0 - e / 2, v0 + h, 0, 0),
pt(u0 - e, v0, 0, 0), pt(u0 - e / 2, v0 - h, 0, 0), pt(u0 + e / 2, v0 - h, 0, 0)];
}
export function buildSpool(context is Context, id is Id, bossH is number) returns Query
{
if (bossH <= SPOOL_BOSS[2]) throw regenError("spool: boss height " ~ bossH ~ " <= its root cone " ~ SPOOL_BOSS[2]);
stage(context, "spool: plate");
const ps = SPOOL_PLATE[0] / 2; const tp = SPOOL_PLATE[1];
const plate = polyPrism(context, id + "pl", vector(0, 0, 0), vector(1, 0, 0), vector(0, 1, 0), rectPts(-ps, -ps, ps, ps, SPOOL_PLATE[2]), undefined, tp);
roundTry(context, id + "pr", edgesOf(faceOn(context, plate, vector(0, 0, tp), vector(0, 0, 1))), [SPOOL_PLATE[3], R_MIN], "spool plate top edges");
try { opChamfer(context, id + "pc", { "entities" : edgesOf(faceOn(context, plate, vector(0, 0, 0), vector(0, 0, -1))), "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : BED_CHAMFER * millimeter }); }
catch (e) { throw regenError("spool bed chamfer failed: " ~ toString(e)); }
stage(context, "spool: boss");
const rb = SPOOL_BOSS[0] / 2 - SPOOL_BOSS[1];
const top = spoolTop(bossH);
const boss = cylW(context, id + "bo", vector(0, 0, tp - OVR), vector(0, 0, top), rb);
roundTry(context, id + "br", edgesOf(faceOn(context, boss, vector(0, 0, top), vector(0, 0, 1))), [SPOOL_BOSS[3], R_MIN], "spool boss top edge");
const cone = coneW(context, id + "cn", vector(0, 0, tp), rb + SPOOL_BOSS[2], vector(0, 0, tp + SPOOL_BOSS[2]), rb);
const s = unite(context, id + "u", plate, qUnion([boss, cone]), "spool");
stage(context, "spool: bore + nut");
const bore = cylW(context, id + "bb", vector(0, 0, -OVR), vector(0, 0, top + OVR), M6_BORE / 2);
const hex = polyPrism(context, id + "hx", vector(0, 0, -OVR), vector(1, 0, 0), vector(0, 1, 0), hexPts(0, 0), undefined, NUT_H + OVR);
cutAway(context, id + "c", s, qUnion([bore, hex]), "spool bore + nut pocket");
return s;
}
export function spoolPlace(tilt is number, side is number, y is number, bossH is number) returns Transform
{
const p = vector(side * RUN_X, y, zBot(tilt, y));
return moveBy(p) * rotationAround(line(v3(0, 0, 0), vector(1, 0, 0)), tilt * degree) * moveBy(vector(0, 0, -spoolTop(bossH)));
}
export function spoolLabel(context is Context, id is Id, body is Query, code is string)
{
engraveText(context, id, body, vector(0, -(SPOOL_PLATE[0] / 2 + NUT_SLOT_Y / 2) / 2, 0), vector(-1, 0, 0), vector(0, 0, -1), code, LABEL_H[0], ENGRAVE_D);
}
annotation { "Feature Type Name" : "CM stub spool" }
export const cmStubSpool = defineFeature(function(context is Context, id is Id, definition is map)
precondition { annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean; }
{
var sum = "";
var k = 0;
for (var car = 0; car < size(CAR_KEYS); car += 1)
for (var tilt in TILTS)
{
setVariable(context, "cmWarn", "");
const cid = id + ("c" ~ k);
var line = "CASE " ~ k ~ " car " ~ CAR_KEYS[car] ~ " tilt " ~ tilt ~ " -> ";
var bad = false;
try
{
const s = buildSpool(context, cid + "s", SPOOL_BOSS_H[car]);
spoolLabel(context, cid + "l", s, PN.spool ~ "-" ~ CAR_KEYS[car]);
line = line ~ partLine(context, "spool local", s);
opTransform(context, cid + "m", { "bodies" : s, "transform" : spoolPlace(tilt, 1, SPOOL_Y[0], SPOOL_BOSS_H[car]) });
line = line ~ " | placed " ~ bboxStr(context, s) ~ " runner underside z " ~ r1(zBot(tilt, SPOOL_Y[0]));
opDeleteBodies(context, cid + "d", { "entities" : qAllModifiableSolidBodies() });
}
catch (e) { bad = true; line = line ~ "THROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
println(line ~ " | warn [" ~ warnings(context) ~ "]");
sum = sum ~ k ~ (bad ? "X " : "ok ");
k += 1;
}
println("SUMMARY " ~ sum);
if (definition.throwSummary) throw regenError("SUMMARY " ~ sum);
}, { "throwSummary" : false });
