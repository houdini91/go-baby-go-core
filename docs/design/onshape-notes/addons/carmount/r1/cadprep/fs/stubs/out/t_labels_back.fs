FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
export const TILTS = [0, 15, 30];
export const POSITIONS = [0, 25];
export const R_GEN = 6;
export const R_MIN = 1.5;
export const R_PROF_CONVEX = 4;
export const BED_CHAMFER = 1;
export const M6_BORE = 6.6;
export const LABEL_H = [4, 5];
export const ENGRAVE_D = 0.6;
export const FONT = "OpenSans-Regular.ttf";
export const SPINE = [80, 66, 40];
export const TONGUE_TILT = [[8.4, 1.8], [6.8, 3.2], [5.2, 4.6]];
export const TAPER_DEG = 20;
export const GROOVE_C = 0.4;
export const GROOVE_WR = [-40, 17];
export const LANE = [[-15, -7.5, 7.5, 15], [3, 5, 2.5, -28, 0.2, 0.4]];
export const LAYERS = [11, 25, 44];
export const LAYER_CODE = [[0, 1, 2], [[1, 2, 3], [2, 3], [3]]];
export const LAYER_R = 1.5;
export const STACK_SCREW = [24, 11.2, 3.8];
export const FOOT = [14, 90, 60, 30, 18];
export const FOOT_R = [10, 6];
export const FOOT_SCREW = [[-30, 0, 30], [5, 10, 3.5]];
export const FOOT_NUT_U = [2.5, 7.7];
export const FOOT_ZIP = [47, 1.75, 2.25];
export const BED_CHAMFER_DEG = 35;
export const KIT_CHAMFER_DEG = 40;
export const TD_BETA = 40;
export const FOOT_MEMBRANE = [2.1, 2.5, 7];
export const FOOT_NUT_AF = 10.3;
export const FOOT_BLIND_WALL = 1;
export const FOOT_ZIP_DEEPER = 1.5;
export const VENT25 = [[13.5, 2, 2.5], [-20, -8, 4]];
export const DIAMOND44 = [23, -8, 13.1, 11, 3];
export const EPS = 1e-6;
export const MERGE_TOL = 0.01;
export const OVR = 1;
export const MIN_TURN_DEG = 1;
export const TEXT_ASPECT = 0.62;
export const RIGHT_ANGLE = 90;
export const MIN_POLY = 3;
export const HEX_R_PER_AF = 0.5773502691896258;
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
export function rectPts(u0 is number, v0 is number, u1 is number, v1 is number, r is number) returns array
{
return [pt(u0, v0, r, 0), pt(u1, v0, r, 0), pt(u1, v1, r, 0), pt(u0, v1, r, 0)];
}
export function cylW(context is Context, id is Id, p0 is Vector, p1 is Vector, r is number) returns Query
{
fCylinder(context, id, { "bottomCenter" : p0 * millimeter, "topCenter" : p1 * millimeter, "radius" : r * millimeter });
return solids(context, id);
}
export function pillTdPts(a is number, hw is number) returns array
{
const tv = hw * tanD(TD_BETA / 2);
return [pt(-a - hw, -hw, hw, 0), pt(a + tv, -hw, hw, 0), pt(a + hw / sinD(TD_BETA), 0, 0, 0), pt(a + tv, hw, hw, 0), pt(-a - hw, hw, hw, 0)];
}
export function slotTentPts(a is number, r is number) returns array
{
const tv = r * tanD(TD_BETA / 2);
return [pt(-r, -a - r, r, 0), pt(tv, -a - r, r, 0), pt((r + a * cosD(TD_BETA)) / sinD(TD_BETA), 0, 0, 0), pt(tv, a + r, r, 0), pt(-r, a + r, r, 0)];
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
return xyPrismZ(context, id, z0, [pt(t + OVR, v - nk, 0, 0), pt(t + OVR, v + nk, 0, 0), pt(t - lh, v + hd, 0, 0),
pt(t - lh - hd * tanD(RIGHT_ANGLE - TD_BETA), v, 0, 0), pt(t - lh, v - hd, 0, 0)], SPINE[1] / 2 + OVR - z0);
}
export function layerT(t is number, tilt is number) returns number
{
return abs(t - POSITIONS[size(POSITIONS) - 1]) < EPS ? t * cosD(tilt) : t;
}
export function taperSection(tilt is number, grow is number) returns array
{
const td = TONGUE_TILT[tiltIx(tilt)];
const w = td[0] / 2; const d = td[1]; const tn = tanD(TAPER_DEG);
return [pt(-OVR, -(w + OVR * tn + grow), 0, 0), pt(d + grow, -(w - d * tn + grow), 0, 0), pt(d + grow, w - d * tn + grow, 0, 0), pt(-OVR, w + OVR * tn + grow, 0, 0)];
}
export function ventTools(context is Context, id is Id) returns Query
{
const hw = SPINE[2] / 2 + OVR;
var tl = [];
var k = 0;
for (var wc in VENT25[1])
{
tl = append(tl, polyPrism(context, id + ("v" ~ k), vector(VENT25[0][0], -hw, wc), vector(-1, 0, 0), vector(0, 0, 1), pillTdPts(VENT25[0][1], VENT25[0][2]), undefined, 2 * hw));
k += 1;
}
return qUnion(tl);
}
export function diamondPts() returns array
{
const du = DIAMOND44[0]; const dw = DIAMOND44[1]; const hu = DIAMOND44[2]; const hw = DIAMOND44[3];
return [pt(du - hu, dw, 0, 0), pt(du, dw - hw, 0, 0), pt(du + hu, dw, 0, 0), pt(du, dw + hw, 0, 0)];
}
export function buildLayer(context is Context, id is Id, t is number, tilt is number) returns Query
{
const li = layerIx(t);
const tt = layerT(t, tilt);
stage(context, "layer " ~ t ~ ": body");
var body = spinePrism(context, id + "b", 0, tt);
roundTry(context, id + "rf", edgesOf(faceOn(context, body, vector(0, 0, 0), vector(-1, 0, 0))), [LAYER_R], "layer front edges");
bedChamfer(context, id + "rr", edgesOf(faceOn(context, body, vector(tt, 0, 0), vector(1, 0, 0))), KIT_CHAMFER_DEG, "layer " ~ t ~ " rear (bed) edges");
body = unite(context, id + "tu", body, laneTongue(context, id + "tg", LAYER_CODE[0][li]), "layer + lane tongue");
stage(context, "layer " ~ t ~ ": sockets, groove, screw, relief");
var tl = [];
var k = 0;
for (var lane in LAYER_CODE[1][li]) { tl = append(tl, laneSocket(context, id + ("so" ~ k), lane, tt)); k += 1; }
tl = append(tl, xyPrismZ(context, id + "gr", GROOVE_WR[0], taperSection(tilt, GROOVE_C), GROOVE_WR[1] - GROOVE_WR[0]));
tl = append(tl, stackScrewTools(context, id + "ss", tt + OVR));
const hw = SPINE[2] / 2 + OVR;
if (li == 1) tl = append(tl, ventTools(context, id + "vt"));
if (li == 2) tl = append(tl, polyPrism(context, id + "dm", vector(0, -hw, 0), vector(0, 0, 1), vector(1, 0, 0), swapUV(diamondPts()), undefined, 2 * hw));
cutAway(context, id + "c", body, qUnion(tl), "layer " ~ t ~ " cuts");
if (li == 2)
{
var me = [];
for (var s in [-1, 1])
for (var e in evaluateQuery(context, edgesOf(faceOn(context, body, vector(0, s * SPINE[2] / 2, 0), vector(0, s, 0)))))
{
const m = edgeMid(context, e);
if (inOutline(diamondPts(), m[0], m[2], MERGE_TOL)) me = append(me, e);
}
if (size(me) == 0) guardFail(context, "layer " ~ t ~ ": diamond window mouth edges not found");
roundTry(context, id + "dr", qUnion(me), [DIAMOND44[4], R_MIN], "layer " ~ t ~ " diamond mouths");
}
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
bedChamfer(context, id + "bc", edgesOf(faceOn(context, body, vector(T, 0, 0), vector(1, 0, 0))), BED_CHAMFER_DEG, "foot");
body = unite(context, id + "tu", body, laneTongue(context, id + "tg", size(LANE[0]) - 1), "foot + lane tongue F");
stage(context, "foot: groove, stack nut, screws, zip slots");
var tl = [xyPrismZ(context, id + "gr", GROOVE_WR[0], taperSection(tilt, GROOVE_C), GROOVE_WR[1] - GROOVE_WR[0])];
const zs = STACK_SCREW[0];
if (FOOT_MEMBRANE[2] < M6_BORE || FOOT_MEMBRANE[1] > FOOT_NUT_U[0] + EPS) guardFail(context, "foot membrane " ~ toString(FOOT_MEMBRANE) ~ " does not cover the bore / meet the nut pocket");
tl = append(tl, cylW(context, id + "sb", vector(-OVR, 0, zs), vector(FOOT_MEMBRANE[0], 0, zs), M6_BORE / 2));
tl = append(tl, cylW(context, id + "sb2", vector(FOOT_MEMBRANE[1], 0, zs), vector(T - FOOT_BLIND_WALL, 0, zs), M6_BORE / 2));
const h = FOOT_NUT_AF / 2; const rc = FOOT_NUT_AF * HEX_R_PER_AF;
tl = append(tl, polyPrism(context, id + "nu", vector(FOOT_NUT_U[0], 0, 0), vector(0, 1, 0), vector(0, 0, 1),
[pt(-h, H / 2 + OVR, 0, 0), pt(-h, zs - rc / 2, 0, 0), pt(0, zs - rc, 0, 0), pt(h, zs - rc / 2, 0, 0), pt(h, H / 2 + OVR, 0, 0)], undefined, FOOT_NUT_U[1] - FOOT_NUT_U[0]));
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
tl = append(tl, polyPrism(context, id + ("z" ~ (s + 1)), vector(T / 2 + FOOT_ZIP_DEEPER, s * FOOT_ZIP[0], -H / 2 - OVR), vector(-1, 0, 0), vector(0, 1, 0),
slotTentPts(zh, zr), vector(0, 0, 1), H + 2 * OVR));
cutAway(context, id + "c", body, qUnion(tl), "foot cuts");
return body;
}
export function tiltCode(tilt is number) returns string { return toString(round(tilt)) ~ "°"; }
export function layerLabel(context is Context, id is Id, body is Query, t is number, tilt is number)
{
const txt = toString(round(t)) ~ "/" ~ tiltCode(tilt);
engraveText(context, id, body, vector(t / 2, SPINE[2] / 2, 0), vector(0, 0, 1), vector(0, 1, 0), txt, min(LABEL_H[0], t - 2 * LAYER_R), ENGRAVE_D);
}
export function footLabel(context is Context, id is Id, body is Query, tilt is number)
{
engraveText(context, id, body, vector(0, FOOT[2], (FOOT_SCREW[0][1] + FOOT_SCREW[0][2]) / 2), vector(0, -1, 0), vector(-1, 0, 0), tiltCode(tilt), LABEL_H[1], ENGRAVE_D);
}
annotation { "Feature Type Name" : "CM stub labels back" }
export const cmStubLabelsBack = defineFeature(function(context is Context, id is Id, definition is map)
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
var line = "CASE back labels " ~ tilt ~ " -> ";
var bad = false;
try
{
const f = buildFoot(context, cid + "f", tilt); const v1 = volOf(context, f); footLabel(context, cid + "fl", f, tilt);
line = line ~ "foot " ~ round(v1 - volOf(context, f)) ~ " mm3";
for (var t in LAYERS)
{
const lid = cid + ("l" ~ round(t));
const l = buildLayer(context, lid, t, tilt); const v2 = volOf(context, l); layerLabel(context, lid + "ll", l, t, tilt);
line = line ~ ", layer " ~ t ~ " " ~ round(v2 - volOf(context, l)) ~ " mm3";
}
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
