FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
export const TILTS = [0, 15, 30];
export const RUN_X = 41.5;
export const RUN_W = 30;
export const RUN_NOSE_Y = -88;
export const RUN_TAIL_Y = 118;
export const RUN_H0 = 16;
export const MARK_Y = [110, 85, 60];
export const MARK_TXT = ["0", "25", "DROP"];
export const MARK_LINE = [1.2, -12, -4, 2.2];
export const MARK_TXT_H = [3.6, 1.4];
export const LABEL_POS = [30, -20, -8, -13];
export const LABEL_H = [4, 5];
export const ARROW = [[10, 2, 4, 4], [12, 2.4, 5, 5]];
export const ENGRAVE_D = 0.6;
export const FONT = "OpenSans-Regular.ttf";
export const RUN_XB = RUN_X - RUN_W / 2;
export const RUN_XO = RUN_X + RUN_W / 2;
export const EPS = 1e-6;
export const MERGE_TOL = 0.01;
export const OVR = 1;
export const MIN_TURN_DEG = 1;
export const TEXT_ASPECT = 0.62;
export const MIN_POLY = 3;
export function clampN(x is number, a is number, b is number) returns number { return min(max(x, a), b); }
export function r1(x) returns number { return roundToPrecision(x, 1); }
export function tanD(a is number) returns number { return tan(a * degree); }
export function solids(context is Context, of is Id) returns Query { return qBodyType(qCreatedBy(of, EntityType.BODY), BodyType.SOLID); }
export function nOf(context is Context, q is Query) returns number { return size(evaluateQuery(context, q)); }
export function warnings(context is Context) returns string { var w = ""; try silent { w = getVariable(context, "cmWarn"); } return w; }
export function stageOf(context is Context) returns string { var st = "?"; try silent { st = getVariable(context, "cmStage"); } return st; }
export function volOf(context is Context, q is Query) returns number
{
if (nOf(context, q) == 0) return 0;
return evVolume(context, { "entities" : q }) / (millimeter * millimeter * millimeter);
}
export function zBot(tilt is number, y is number) returns number { return -RUN_H0 - (RUN_TAIL_Y - y) * tanD(tilt); }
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
export function cutAway(context is Context, id is Id, target is Query, tools is Query, what is string)
{
if (nOf(context, tools) == 0) throw regenError(what ~ ": no tool bodies");
opBoolean(context, id, { "tools" : tools, "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION });
const n = nOf(context, qBodyType(target, BodyType.SOLID));
if (n != 1) throw regenError(what ~ ": the part became " ~ n ~ " solids");
}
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
export function sideCode(side is number) returns string { return side > 0 ? "L" : "R"; }
export function tiltCode(tilt is number) returns string { return toString(round(tilt)) ~ "°"; }
export function runnerFaceCut(context is Context, id is Id, body is Query, s is number, P is array, depth is number)
{
const x0 = s > 0 ? RUN_XO - depth : -RUN_XO - OVR;
const tool = polyPrism(context, id + "p", vector(x0, 0, 0), vector(0, 1, 0), vector(0, 0, 1), P, undefined, depth + OVR);
cutAway(context, id + "c", body, tool, "runner face mark");
}
export function arrowPts(yc is number, zc is number, a is array) returns array
{
const L = a[0]; const sw = a[1] / 2; const hw = a[2] / 2; const hl = a[3];
const yt = yc - L / 2; const yh = yt + hl; const ye = yc + L / 2;
return [pt(ye, zc - sw, 0, 0), pt(yh, zc - sw, 0, 0), pt(yh, zc - hw, 0, 0), pt(yt, zc, 0, 0), pt(yh, zc + hw, 0, 0), pt(yh, zc + sw, 0, 0), pt(ye, zc + sw, 0, 0)];
}
export function runnerLabels(context is Context, id is Id, body is Query, tilt is number, side is number)
{
const s = side > 0 ? 1 : -1;
const n = vector(s, 0, 0); const xd = vector(0, s, 0);
const lw = MARK_LINE[0] / 2;
for (var i = 0; i < size(MARK_Y); i += 1)
{
const y = MARK_Y[i];
const sid = id + ("m" ~ i);
runnerFaceCut(context, sid + "l", body, s, rectPts(y - lw, MARK_LINE[1], y + lw, MARK_LINE[2], lw), MARK_LINE[3]);
const h = MARK_TXT_H[0];
const w = h * TEXT_ASPECT * length(MARK_TXT[i]);
const yc = i == 0 ? y - lw - MARK_TXT_H[1] - w / 2 : y + lw + MARK_TXT_H[1] + w / 2;
engraveText(context, sid + "t", body, vector(s * RUN_XO, yc, MARK_LINE[1] + h / 2), xd, n, MARK_TXT[i], h, ENGRAVE_D);
}
const flat = abs(tilt) < EPS;
const zl = flat ? LABEL_POS[2] : LABEL_POS[3];
engraveText(context, id + "lb", body, vector(s * RUN_XO, LABEL_POS[0], zl), xd, n, tiltCode(tilt) ~ " " ~ sideCode(s), flat ? LABEL_H[0] : LABEL_H[1], ENGRAVE_D);
runnerFaceCut(context, id + "ar", body, s, arrowPts(LABEL_POS[1], zl, flat ? ARROW[0] : ARROW[1]), ENGRAVE_D);
}
annotation { "Feature Type Name" : "CM stub labels" }
export const cmStubLabels = defineFeature(function(context is Context, id is Id, definition is map)
precondition
{
annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean;
}
{
var sum = "";
var k = 0;
for (var tilt in TILTS)
for (var side in [1, -1])
{
setVariable(context, "cmWarn", ""); setVariable(context, "gbgKitErr", "");
const cid = id + ("c" ~ k);
var line = "CASE marks " ~ tilt ~ " side " ~ side ~ " -> ";
var bad = false;
try
{
const h = abs(tilt) < EPS ? RUN_H0 : -zBot(tilt, MARK_Y[size(MARK_Y) - 1]);
const b = boxW(context, cid + "b", vector(side * RUN_XB, RUN_NOSE_Y, -h), vector(side * RUN_XO, RUN_TAIL_Y, 0));
const v0 = volOf(context, b);
runnerLabels(context, cid + "l", b, tilt, side);
line = line ~ "engraved " ~ round(v0 - volOf(context, b)) ~ " mm3";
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
