FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
export const TILTS = [0, 15, 30];
export const POSITIONS = [0, 25];
export const RAIL_TOP = 24;
export const RAIL_H = 6;
export const RAIL_C = 0.4;
export const RAIL_LEADIN = 4;
export const RAIL_HEADS_Y = [[-47, 4], [31, 84]];
export const TEETH_Y = [[-18, 0], [58, 76]];
export const CLICK_Y = [-34, -9, 42, 67];
export const SPOOL_Y = [16, 96];
export const LOCK_CHAIR_Y = [-33.4, -8.4];
export const LOCK_RUNNER_Y = [-58.4, -33.4, -8.4];
export const ACCESS_Y = [16];
export const R_GEN = 6;
export const RUN_R_OUTER = [[4, 4, 4], [5, 6, 6], [5, 6, 6]];
export const R_MIN = 1.5;
export const RAIL_TAIL_TAPER = 3;
export const RAIL_TAPER_SCALE = [0.62, 0.6];
export const DIMPLE_R = 1.5;
export const DIMPLE_X_OFF = -2.3636;
export const DIMPLE_Z = 2.3636;
export const CLICK_BUMP_H = 0.7;
export const CHANNEL_H = 6.4;
export const CHANNEL_Y = [-51, 125];
export const TOOTH_LEADIN = 1.5;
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
export const CHAIR_REAR_Y0 = 110;
export const CHAIR_REAR_LEAN = 0.0875;
export const PAN_TOP_Z = 20;
export const CHAIR_FIND_PT = [0, 0, 10];
export const CHAIR_HOLE_TODAY_Y = [-33.4, 54.5];
export const CHAIR_HOLE_TODAY_D = 6.3;
export const CHAIR_FILL = [23, 0.3, 21];
export const M6_BORE = 6.6;
export const CB_D = 18.4;
export const CB_DEPTH = 6.6;
export const WASHER_T = 1.6;
export const PARK_DETENT = [6.4, 7.4, 5.8];
export const FLARE = [13, 3];
export const NUT_TOP_Z = -6;
export const NUT_H = 5.2;
export const NUT_SLOT_Y = 10.2;
export const WASHER_SLOT_Y = 18.6;
export const NUT_HEX_END = 5.9;
export const NUT_POCKET_OVERRUN = 6;
export const NUT_RIB = [0.3, 0.15];
export const BORE_BELOW_NUT = 3;
export const ACCESS_D = 13;
export const SPOT_D = 21;
export const SPOT_DEPTH = 5.2;
export const SPOOL_GRIP = 9.8;
export const WELL_CAP = 12;
export const SPOOL_AXIS_CAR = false;
export const WIN_BAND_Z = -20;
export const WIN_FLANGE = 10;
export const WIN_SPOOL_KEEP = 15;
export const WIN_NOSE_KEEP = 12;
export const WIN_TAIL_Y = 81;
export const WIN_R = 7;
export const WIN_MIN_AREA = 150;
export const ZIP_TAIL = [6, 12, 4.5];
export const MARK_Y = [110, 85, 60];
export const MARK_TXT = ["0", "25", "DROP"];
export const MARK_LINE = [1.2, -12, -4, 2.2];
export const MARK_TXT_H = [3.6, 1.4];
export const LABEL_POS = [30, -20, -8, -13];
export const LABEL_H = [4, 5];
export const ARROW = [[10, 2, 4, 4], [12, 2.4, 5, 5]];
export const ENGRAVE_D = 0.6;
export const FONT = "OpenSans-Regular.ttf";
export const SPOOL_BOSS = [40, 0.25, 3, 2];
export const SPOOL_PLATE = [60, 8, 12, 2.5];
export const SPOOL_BOSS_H = { "S0" : [29.1, 31.3, 31.6, 29.8], "S15" : [31.6, 33.8, 34, 32.9], "S30" : [undefined, 30.3, undefined, 31.8], "M0" : [9.9, 12, 12.3, 10.4], "M15" : [12.3, 11.9, 12.1, 11.1], "M30" : [17.1, 15.3, 14.8, 16.8], "L0" : [9.9, 12, 12.3, 10.5], "L15" : [12.3, 11.9, 12.1, 11], "L30" : [17.1, 15.3, 14.8, 16.8] };
export const TSLOT = [20, 30, 3, 7];
export const TSLOT_Z = [-2, 146];
export const TSLOT_LEADIN = 2;
export const KEY_C = 0.4;
export const SPINE = [80, 66, 40];
export const KEY_T_TOP = 12;
export const KEY_FRONT_GAP = 0.4;
export const TONGUE_TILT = [[8.4, 1.8], [6.8, 3.2], [5.2, 4.6]];
export const TAPER_DEG = 20;
export const TONGUE_WR = [-45, 3];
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
export const CAR_KEYS = ["S", "M", "L"];
export const CAR_O = [[32.7, 55.5, 65.2], [-119.7, -96.9, -87.2], [-119.7, -96.9, -87.2]];
export const CHIN_DEPTH = [[52, 59, 63], [0, 0, 0], [0, 0, 0]];
export const CAR_SEAT_D = [203.2, 355.6, 355.6];
export const SEAT_GAP = 2.5;
export const POS_DROP = 50;
export const EXPLODE_DZ = -70;
export const SEAT_BLOCK = [300, 40, 260];
export const CAR_STACK = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
export const COLORS = { "runner" : [0.2, 0.45, 0.8, 1], "spool" : [0.25, 0.25, 0.28, 1], "back" : [0.95, 0.55, 0.15, 1], "base" : [0.6, 0.35, 0.75, 1], "seat" : [0.55, 0.55, 0.55, 0.35], "coupon" : [0.3, 0.7, 0.4, 1] };
export const PROBE = [0.3, 3];
export const PN = { "runner" : "GBG-CM-RUN", "spool" : "GBG-CM-SPL", "key" : "GBG-CM-KEY", "layer" : "GBG-CM-LAY", "foot" : "GBG-CM-FOOT", "base" : "GBG-CH-BASE-CR", "coupon" : "GBG-CM-CPN" };
export const BED_CHAMFER_DEG = 35;
export const KIT_CHAMFER_DEG = 40;
export const SPOOL_KEY = [1.5, 1.6, 1.2];
export const SPOOL_NUT_AF = 10.3;
export const TD_BETA = 40;
export const BORE_CAP = 3.85;
export const BORE_CAP_Z = -1.5;
export const FLARE_CAP = 6.6;
export const FLARE_CAP_OPEN = 7.5;
export const SOCKET = [26, 10, 3.5, 0.2, 20, 3];
export const CHIN_RELIEF = [0.5, 4.5, 2.5];
export const FOOT_MEMBRANE = [2.1, 2.5, 7];
export const FOOT_NUT_AF = 10.3;
export const FOOT_BLIND_WALL = 1;
export const FOOT_ZIP_DEEPER = 1.5;
export const BORE_FILL = [-17.77, 8, 6.9, 15.9, 18];
export const CHAIR_HOLE_TODAY_X = 45;
export const WIN_POST = [-39.4, -27.4];
export const CHIN_KEEP = [25, 15];
export const VENT25 = [[13.5, 2, 2.5], [-20, -8, 4]];
export const DIAMOND44 = [23, -8, 13.1, 11, 3];
export const RAIL_PROF = [[-6, -0.5], [6, -0.5], [6, 0], [12, 6], [12, 6], [-12, 6], [-12, 6], [-6, 0]];
export const SLOT_HW = RAIL_TOP / 2 + RAIL_C;
export const CB_FLOOR = PAN_TOP_Z - CB_DEPTH;
export const NUT_BOT_Z = NUT_TOP_Z - WASHER_T - NUT_H;
export const RUN_XB = RUN_X - RUN_W / 2;
export const RUN_XO = RUN_X + RUN_W / 2;
export const KEY_TOP_S = SPINE[0] + SPINE[1] / 2;
export const EPS = 1e-6;
export const MERGE_TOL = 0.01;
export const OVR = 1;
export const BIG = 1000;
export const MIN_TURN_DEG = 1;
export const TEXT_ASPECT = 0.62;
export const RIGHT_ANGLE = 90;
export const MIN_POLY = 3;
export const HEX_R_PER_AF = 0.5773502691896258;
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
export function railTopAt(y is number) returns number
{
for (var h in RAIL_HEADS_Y)
if (y >= h[0] - EPS && y <= h[1] + EPS) return RAIL_H;
return 0;
}
export function carFwd(tilt is number) returns Vector { return vector(0, -cosD(tilt), -sinD(tilt)); }
export function carUp(tilt is number) returns Vector { return vector(0, -sinD(tilt), cosD(tilt)); }
export function carBack(tilt is number) returns Vector { return -carFwd(tilt); }
export function noseD(tilt is number) returns number { return -CHAIR_FRONT_Y * cosD(tilt) - NOSE_MARGIN; }
export function rearY(z is number) returns number { return CHAIR_REAR_Y0 + CHAIR_REAR_LEAN * z; }
export function rearPt(x is number, d is number, z is number) returns Vector { return vector(x, rearY(z) - d, z); }
export function slotAxis() returns Vector { return normalize(vector(0, CHAIR_REAR_LEAN, 1)); }
export function mirX() returns Transform { return mirrorAcross(plane(v3(0, 0, 0), vector(1, 0, 0))); }
export function moveBy(d is Vector) returns Transform { return transform(d * millimeter); }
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
export function stackFrame(tilt is number) returns Transform
{
const u = carBack(tilt);
const rc = rearPt(0, 0, SPINE[0]);
const rt = rearPt(0, 0, KEY_TOP_S) + u * KEY_T_TOP;
const o = rc + u * dot(rt - rc, u);
return toWorld(coordSystem(o * millimeter, u, carUp(tilt)));
}
export function toChair(tr is Transform, p is Vector) returns Vector { return (tr * (p * millimeter)) / millimeter; }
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
export function findBase(context is Context) returns Query
{
const q = qContainsPoint(qBodyType(qAllModifiableSolidBodies(), BodyType.SOLID), v3(CHAIR_FIND_PT[0], CHAIR_FIND_PT[1], CHAIR_FIND_PT[2]));
const b = evaluateQuery(context, q);
if (size(b) != 1) throw regenError("chair base: expected 1 solid at " ~ toString(CHAIR_FIND_PT) ~ ", found " ~ size(b) ~ " (is the Derived chair base feature above this one?)");
return b[0];
}
export function probeHoles(context is Context, base is Query) returns string
{
var rep = "";
const cyls = evaluateQuery(context, qGeometry(qOwnedByBody(base, EntityType.FACE), GeometryType.CYLINDER));
for (var s in [-1, 1])
for (var y in CHAIR_HOLE_TODAY_Y)
{
const xh = s * CHAIR_HOLE_TODAY_X;
var best = undefined; var bd = PROBE[1];
for (var f in cyls)
{
const sd = evSurfaceDefinition(context, { "face" : f });
if (abs(sd.radius / millimeter - CHAIR_HOLE_TODAY_D / 2) > PROBE[0]) continue;
if (abs(dot(sd.coordSystem.zAxis, vector(0, 0, 1))) < 1 - MERGE_TOL) continue;
const o = sd.coordSystem.origin / millimeter;
const d = norm(vector(o[0] - xh, o[1] - y));
if (d < bd) { bd = d; best = o; }
}
if (best == undefined) guardFail(context, "chair hole probe: no Ø" ~ CHAIR_HOLE_TODAY_D ~ " hole within " ~ PROBE[1] ~ " of (" ~ xh ~ ", " ~ y ~ ")");
rep = rep ~ "hole (" ~ xh ~ ", " ~ y ~ ") at (" ~ roundToPrecision(best[0], 2) ~ ", " ~ roundToPrecision(best[1], 2) ~ ") d " ~ roundToPrecision(bd, 2) ~ "; ";
}
return rep;
}
export function fillTools(context is Context, id is Id) returns Query
{
var fills = [];
var k = 0;
for (var s in [-1, 1])
{
for (var y in CHAIR_HOLE_TODAY_Y)
{
fills = append(fills, cylW(context, id + ("fi" ~ k), vector(s * CHAIR_HOLE_TODAY_X, y, CHAIR_FILL[1]), vector(s * CHAIR_HOLE_TODAY_X, y, CHAIR_FILL[2]), CHAIR_FILL[0] / 2));
k += 1;
}
const xc = s * RUN_X;
fills = append(fills, boxW(context, id + ("bf" ~ (s + 1)), vector(xc - BORE_FILL[4], BORE_FILL[0] - BORE_FILL[1] / 2, BORE_FILL[2]),
vector(xc + BORE_FILL[4], BORE_FILL[0] + BORE_FILL[1] / 2, BORE_FILL[3])));
}
return qUnion(fills);
}
export function lipPts(inset is number) returns array
{
const A = RAIL_PROF[2]; const B = RAIL_PROF[3];
const dx = B[0] - A[0]; const dz = B[1] - A[1]; const L = sqrt(dx * dx + dz * dz);
const nx = dz / L; const nz = -dx / L;
const ax = A[0] + nx * RAIL_C; const az = A[1] + nz * RAIL_C;
const x0 = ax + (0 - az) * dx / dz;
const z1 = az + (SLOT_HW - ax) * dz / dx;
if (z1 <= inset || x0 + inset >= SLOT_HW) throw regenError("tooth lip: the rail lip leaves no tooth (lip z " ~ r1(z1) ~ ")");
return [pt(x0 + inset, 0, 0, 0), pt(SLOT_HW, 0, 0, 0), pt(SLOT_HW, z1 - inset, 0, 0)];
}
export function mirrorPts(P is array) returns array
{
var o = [];
for (var p in P) o = append(o, [-p[0], p[1], p[2], p[3]]);
return o;
}
export function clickBumpXZ(sx is number) returns array
{
const A = RAIL_PROF[2]; const B = RAIL_PROF[3];
const dx = B[0] - A[0]; const dz = B[1] - A[1]; const L = sqrt(dx * dx + dz * dz);
const k = RAIL_C - CLICK_BUMP_H + DIMPLE_R;
return [sx * ((A[0] + B[0]) / 2 + k * dz / L), (A[1] + B[1]) / 2 - k * dx / L];
}
export function teethTools(context is Context, id is Id, xc is number) returns Query
{
var tl = [];
var k = 0;
for (var tooth in TEETH_Y)
{
const y0 = tooth[0]; const y1 = tooth[1];
for (var sx in [-1, 1])
{
const full = sx > 0 ? lipPts(0) : mirrorPts(lipPts(0));
const thin = sx > 0 ? lipPts(TOOTH_LEADIN) : mirrorPts(lipPts(TOOTH_LEADIN));
const sid = id + ("t" ~ k);
const mid = xzPrism(context, sid + "m", xc, y0 + TOOTH_LEADIN, full, y1 - y0 - 2 * TOOTH_LEADIN);
const a = xzLoft(context, sid + "a", xc, y0, thin, y0 + TOOTH_LEADIN, full);
const b = xzLoft(context, sid + "b", xc, y1 - TOOTH_LEADIN, full, y1, thin);
tl = append(tl, unite(context, sid + "u", mid, qUnion([a, b]), "tooth " ~ y0));
const cb = clickBumpXZ(sx);
tl = append(tl, sphereW(context, sid + "bp", vector(xc + cb[0], (y0 + y1) / 2, cb[1]), DIMPLE_R));
k += 1;
}
}
return qUnion(tl);
}
export function tPts(g is number, vOut is number) returns array
{
const hn = TSLOT[0] / 2 + g; const hh = TSLOT[1] / 2 + g; const dl = TSLOT[2] - g; const dd = TSLOT[3] + g;
return [pt(-hn, vOut, 0, 0), pt(hn, vOut, 0, 0), pt(hn, -dl, 0, 0), pt(hh, -dl, 0, 0), pt(hh, -dd, 0, 0), pt(-hh, -dd, 0, 0), pt(-hh, -dl, 0, 0), pt(-hn, -dl, 0, 0)];
}
export function tSlotTool(context is Context, id is Id) returns Query
{
const z0 = TSLOT_Z[0]; const z1 = TSLOT_Z[1]; const zl = z0 + TSLOT_LEADIN;
const ax = slotAxis();
const body = polyPrism(context, id + "m", vector(0, rearY(zl), zl), vector(1, 0, 0), vector(0, 1, 0), tPts(0, OVR), ax, (z1 + TSLOT[3] - zl) / ax[2]);
const lead = polyLoft(context, id + "l", vector(0, rearY(z0), z0), tPts(TSLOT_LEADIN, OVR + TSLOT_LEADIN), vector(0, rearY(zl), zl), tPts(0, OVR), vector(1, 0, 0), vector(0, 1, 0));
const t = unite(context, id + "u", body, lead, "T-slot tool");
cutAway(context, id + "roof", t, halfSpace(context, id + "hs", vector(0, rearY(z1), z1), vector(0, 1, 1 - CHAIR_REAR_LEAN)), "T-slot roof");
return t;
}
export function chairMods(context is Context, id is Id, base is Query) returns map
{
stage(context, "chair: probe today's holes");
const rep = probeHoles(context, base);
stage(context, "chair: fill today's holes + the x-axis bore bands");
const b = unite(context, id + "fu", base, fillTools(context, id + "fl"), "chair base + fills");
var tools = [];
for (var s in [-1, 1])
{
const xc = s * RUN_X;
const sid = id + ("s" ~ (s + 1));
stage(context, "chair: channel " ~ s);
const ch = boxW(context, sid + "ch", vector(xc - SLOT_HW, CHANNEL_Y[0], -OVR), vector(xc + SLOT_HW, CHANNEL_Y[1], CHANNEL_H));
cutAway(context, sid + "tc", ch, teethTools(context, sid + "tt", xc), "channel minus teeth");
tools = append(tools, ch);
stage(context, "chair: lock + access holes " ~ s);
var j = 0;
for (var y in LOCK_CHAIR_Y)
{
tools = append(tools, cylW(context, sid + ("dt" ~ j), vector(xc, y, -OVR), vector(xc, y, PARK_DETENT[1]), PARK_DETENT[2] / 2));
tools = append(tools, cylW(context, sid + ("bo" ~ j), vector(xc, y, PARK_DETENT[1]), vector(xc, y, PAN_TOP_Z + OVR), M6_BORE / 2));
tools = append(tools, cylW(context, sid + ("cb" ~ j), vector(xc, y, CB_FLOOR), vector(xc, y, PAN_TOP_Z + OVR), CB_D / 2));
j += 1;
}
for (var y in ACCESS_Y)
{
tools = append(tools, cylW(context, sid + ("ac" ~ j), vector(xc, y, -OVR), vector(xc, y, PAN_TOP_Z + OVR), ACCESS_D / 2));
j += 1;
}
}
stage(context, "chair: T-slot");
tools = append(tools, tSlotTool(context, id + "ts"));
stage(context, "chair: cut");
cutAway(context, id + "cut", b, qUnion(tools), "car-ready base");
return { "base" : b, "info" : "chair mods: " ~ size(tools) ~ " tools; probe " ~ rep };
}
export function clashText(context is Context, id is Id, pairs is array) returns string
{
var s = ""; var k = 0;
for (var p in pairs)
{
const v = overlapVol(context, id + ("o" ~ k), p[1], p[2]);
s = s ~ "CLASH " ~ p[0] ~ ": " ~ roundToPrecision(v, 1) ~ " mm3" ~ (v > MERGE_TOL ? " <-- " : "") ~ "\n";
k += 1;
}
return s;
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
export function tentPts(xa is number, xe is number, z0 is number, z1 is number) returns array
{
const zm = (z0 + z1) / 2; const hh = (z1 - z0) / 2;
return [pt(xa, z0, 0, 0), pt(xe, z0, 0, 0), pt(xe + hh * tanD(RIGHT_ANGLE - TD_BETA), zm, 0, 0), pt(xe, z1, 0, 0), pt(xa, z1, 0, 0)];
}
export function lockTools(context is Context, id is Id) returns Query
{
var tl = [];
var k = 0;
const up = vector(1, 0, 0);
const xa = RUN_XB - NUT_POCKET_OVERRUN;
const hw = WASHER_SLOT_Y / 2; const nh = NUT_SLOT_Y / 2;
for (var y in LOCK_RUNNER_Y)
{
const zt = railTopAt(y);
const head = zt > EPS;
const sid = id + ("s" ~ k);
const zb = NUT_BOT_Z - BORE_BELOW_NUT;
if (head)
{
tl = append(tl, tdPrism(context, sid + "b", vector(RUN_X, y, BORE_CAP_Z), vector(RUN_X, y, zb), M6_BORE / 2, up, 0));
tl = append(tl, tdPrism(context, sid + "bc", vector(RUN_X, y, zt + OVR), vector(RUN_X, y, BORE_CAP_Z - OVR), M6_BORE / 2, up, BORE_CAP));
}
else tl = append(tl, tdPrism(context, sid + "b", vector(RUN_X, y, zt + OVR), vector(RUN_X, y, zb), M6_BORE / 2, up, 0));
tl = append(tl, tdPrism(context, sid + "f", vector(RUN_X, y, zt + OVR), vector(RUN_X, y, zt - FLARE[1]), FLARE[0] / 2, up, head ? FLARE_CAP : FLARE_CAP_OPEN));
tl = append(tl, xzPrism(context, sid + "w", 0, y - hw, tentPts(xa, RUN_X + hw, NUT_TOP_Z - WASHER_T, NUT_TOP_Z), 2 * hw));
const nut = xzPrism(context, sid + "n", 0, y - nh, tentPts(xa, RUN_X + NUT_HEX_END, NUT_BOT_Z, NUT_BOT_Z + NUT_H), 2 * nh);
var ribs = [];
for (var sy in [-1, 1])
{
const yr = y + sy * (nh + NUT_RIB[0] - NUT_RIB[1]);
ribs = append(ribs, cylW(context, sid + ("r" ~ (sy + 1)), vector(xa, yr, NUT_BOT_Z + NUT_H / 2), vector(RUN_X, yr, NUT_BOT_Z + NUT_H / 2), NUT_RIB[0]));
}
cutAway(context, sid + "rc", nut, qUnion(ribs), "nut crush ribs");
tl = append(tl, nut);
k += 1;
}
return qUnion(tl);
}
export function spoolTools(context is Context, id is Id, tilt is number) returns Query
{
if (SPOOL_AXIS_CAR) guardFail(context, "SPOOL_AXIS_CAR = true (car-vertical spool bores) is not built: MISSING_CONSTANTS question");
var tl = [];
var k = 0;
const up = vector(1, 0, 0);
const a = (SOCKET[0] - SOCKET[1]) / 2;
const tv = carBack(tilt); const nin = carUp(tilt);
for (var y in SPOOL_Y)
{
const zt = railTopAt(y);
const well = max(SPOT_DEPTH, -zBot(tilt, y) - SPOOL_GRIP);
tl = append(tl, tdPrism(context, id + ("w" ~ k), vector(RUN_X, y, zt + OVR), vector(RUN_X, y, zt - well), SPOT_D / 2, up, WELL_CAP));
tl = append(tl, tdPrism(context, id + ("b" ~ k), vector(RUN_X, y, zt + OVR), vector(RUN_X, y, zBot(tilt, y - SPOT_D / 2) - OVR), M6_BORE / 2, up, 0));
const c = vector(RUN_X, y, zBot(tilt, y));
const h0 = -OVR; const h1 = SOCKET[2] + SOCKET[3];
const w0 = (SOCKET[1] + 2 * SOCKET[3]) / 2 - (h0 + SOCKET[5]) * tanD(SOCKET[4]);
const w1 = (SOCKET[1] + 2 * SOCKET[3]) / 2 - (h1 + SOCKET[5]) * tanD(SOCKET[4]);
tl = append(tl, polyLoft(context, id + ("k" ~ k), c + nin * h0, pillTdPts(a, w0), c + nin * h1, pillTdPts(a, w1), vector(1, 0, 0), tv));
k += 1;
}
return qUnion(tl);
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
export function buildRunner(context is Context, id is Id, tilt is number, car is number, side is number) returns map
{
const rb = runnerBody(context, id + "bd", tilt, car);
const body = rb.body;
stationCuts(context, id, body, tilt);
const nw = reliefCuts(context, id, body, tilt, car);
if (side < 0) opTransform(context, id + "mi", { "bodies" : body, "transform" : mirX() });
return { "body" : body, "r" : rb.r, "windows" : nw,
"info" : "runner " ~ tilt ~ " deg side " ~ side ~ ": outer R" ~ rb.r ~ ", " ~ nw ~ " window(s)" };
}
export function stationCuts(context is Context, id is Id, body is Query, tilt is number)
{
stage(context, "runner " ~ tilt ~ ": lock stations");
cutAway(context, id + "lk", body, lockTools(context, id + "lt"), "runner lock stations");
stage(context, "runner " ~ tilt ~ ": spool stations");
cutAway(context, id + "sc", body, spoolTools(context, id + "st", tilt), "runner spool stations");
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
export function spoolTop(bossH is number) returns number { return SPOOL_PLATE[1] + bossH; }
export function spoolAxis(tilt is number) returns Vector { return vector(0, sinD(tilt), cosD(tilt)); }
export function hexPts(u0 is number, v0 is number, af is number) returns array
{
const h = af / 2; const e = af * HEX_R_PER_AF;
return [pt(u0 + e, v0, 0, 0), pt(u0 + e / 2, v0 + h, 0, 0), pt(u0 - e / 2, v0 + h, 0, 0),
pt(u0 - e, v0, 0, 0), pt(u0 - e / 2, v0 - h, 0, 0), pt(u0 + e / 2, v0 - h, 0, 0)];
}
export function spoolKey(context is Context, id is Id, top is number) returns Query
{
const a = (SOCKET[0] - SOCKET[1]) / 2; const H = SOCKET[2];
const w0 = SOCKET[1] / 2 - (SOCKET[5] - OVR) * tanD(SOCKET[4]);
const w1 = SOCKET[1] / 2 - (SOCKET[5] + H) * tanD(SOCKET[4]);
var key = polyLoft(context, id + "k", vector(0, 0, top - OVR), rectPts(-a - w0, -w0, a + w0, w0, w0), vector(0, 0, top + H), rectPts(-a - w1, -w1, a + w1, w1, w1), vector(1, 0, 0), vector(0, 1, 0));
roundTry(context, id + "kr", edgesOf(faceOn(context, key, vector(0, 0, top + H), vector(0, 0, 1))), [SPOOL_KEY[0], R_MIN], "spool key top edges");
const yh = SOCKET[1] / 2 - (SOCKET[5] + H / 2) * tanD(SOCKET[4]);
var bumps = [];
for (var s in [-1, 1]) bumps = append(bumps, sphereW(context, id + ("bp" ~ (s + 1)), vector(0, s * (yh - SPOOL_KEY[2]), top + H / 2), SPOOL_KEY[1]));
return unite(context, id + "ku", key, qUnion(bumps), "spool key + click bumps");
}
export function buildSpool(context is Context, id is Id, bossH is number, tilt is number) returns Query
{
if (bossH <= SPOOL_BOSS[2]) guardFail(context, "spool: boss height " ~ bossH ~ " <= its root cone " ~ SPOOL_BOSS[2]);
const top = spoolTop(bossH);
const ax = spoolAxis(tilt);
const pbot = vector(0, 0, top) - ax * (top / ax[2]);
stage(context, "spool: plate");
const ps = SPOOL_PLATE[0] / 2; const tp = SPOOL_PLATE[1]; const yc = pbot[1] / 2;
if (abs(pbot[1]) + SPOOL_NUT_AF * HEX_R_PER_AF > ps) guardFail(context, "spool " ~ tilt ~ ": the nut pocket leaves the plate (bore exit y " ~ r1(pbot[1]) ~ ")");
const plate = polyPrism(context, id + "pl", vector(0, 0, 0), vector(1, 0, 0), vector(0, 1, 0), rectPts(-ps, yc - ps, ps, yc + ps, SPOOL_PLATE[2]), undefined, tp);
roundTry(context, id + "pr", edgesOf(faceOn(context, plate, vector(0, 0, tp), vector(0, 0, 1))), [SPOOL_PLATE[3], R_MIN], "spool plate top edges");
bedChamfer(context, id + "pc", edgesOf(faceOn(context, plate, vector(0, 0, 0), vector(0, 0, -1))), KIT_CHAMFER_DEG, "spool plate");
stage(context, "spool: boss + key");
const rb = SPOOL_BOSS[0] / 2 - SPOOL_BOSS[1];
const boss = cylW(context, id + "bo", vector(0, 0, tp - OVR), vector(0, 0, top), rb);
roundTry(context, id + "br", edgesOf(faceOn(context, boss, vector(0, 0, top), vector(0, 0, 1))), [SPOOL_BOSS[3], R_MIN], "spool boss top edge");
const cone = coneW(context, id + "cn", vector(0, 0, tp), rb + SPOOL_BOSS[2], vector(0, 0, tp + SPOOL_BOSS[2]), rb);
const s = unite(context, id + "u", plate, qUnion([boss, cone, spoolKey(context, id + "ky", top)]), "spool");
stage(context, "spool: bore + nut (runner bore axis)");
const bore = cylW(context, id + "bb", pbot - ax * OVR, vector(0, 0, top) + ax * ((SOCKET[2] + OVR) / ax[2]), M6_BORE / 2);
const yd = cross(ax, vector(1, 0, 0));
const hex = polyPrism(context, id + "hx", pbot - ax * OVR, vector(1, 0, 0), yd, hexPts(0, 0, SPOOL_NUT_AF), ax, NUT_H / ax[2] + OVR);
cutAway(context, id + "c", s, qUnion([bore, hex]), "spool bore + nut pocket");
return s;
}
export function spoolPlace(tilt is number, side is number, y is number, bossH is number) returns Transform
{
const p = vector(side * RUN_X, y, zBot(tilt, y));
return moveBy(p) * rotationAround(line(v3(0, 0, 0), vector(1, 0, 0)), tilt * degree) * moveBy(vector(0, 0, -spoolTop(bossH)));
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
export function spoolLabel(context is Context, id is Id, body is Query, code is string)
{
engraveText(context, id, body, vector(0, -(SPOOL_PLATE[0] / 2 + NUT_SLOT_Y / 2) / 2, 0), vector(-1, 0, 0), vector(0, 0, -1), code, LABEL_H[0], ENGRAVE_D);
}
export function layerLabel(context is Context, id is Id, body is Query, t is number, tilt is number)
{
const txt = toString(round(t)) ~ "/" ~ tiltCode(tilt);
engraveText(context, id, body, vector(t / 2, SPINE[2] / 2, 0), vector(0, 0, 1), vector(0, 1, 0), txt, min(LABEL_H[0], t - 2 * LAYER_R), ENGRAVE_D);
}
export function footLabel(context is Context, id is Id, body is Query, tilt is number)
{
engraveText(context, id, body, vector(0, FOOT[2], (FOOT_SCREW[0][1] + FOOT_SCREW[0][2]) / 2), vector(0, -1, 0), vector(-1, 0, 0), tiltCode(tilt), LABEL_H[1], ENGRAVE_D);
}
export function keyLabel(context is Context, id is Id, body is Query, tilt is number)
{
const tr = stackFrame(tilt);
const o = toChair(tr, vector(-KEY_T_TOP / 2, SPINE[2] / 2, 0));
const xd = toChair(tr, vector(0, 0, 1)) - toChair(tr, vector(0, 0, 0));
const n = toChair(tr, vector(0, 1, 0)) - toChair(tr, vector(0, 0, 0));
engraveText(context, id, body, o, xd, n, tiltCode(tilt), LABEL_H[1], ENGRAVE_D);
}
export enum CmSide { annotation { "Name" : "Left (+x)" } LEFT, annotation { "Name" : "Right (-x)" } RIGHT, annotation { "Name" : "Both" } BOTH }
export function col(role is string) returns Color { const c = COLORS[role]; return color(c[0], c[1], c[2], c[3]); }
export function tilt2(tilt is number) returns string { const t = toString(round(tilt)); return length(t) < 2 ? "0" ~ t : t; }
export function runnerName(tilt is number, car is number, side is number) returns string
{
return PN.runner ~ tilt2(tilt) ~ (CAR_O[car][tiltIx(tilt)] > 0 ? "C" : "") ~ "-" ~ sideCode(side) ~ " runner " ~ tiltCode(tilt) ~ " (" ~ CAR_KEYS[car] ~ ")";
}
export function fitGuard(context is Context, tilt is number, car is number)
{
if (!inFitTable(tilt, car))
guardFail(context, "runner " ~ tiltCode(tilt) ~ " car " ~ CAR_KEYS[car] ~ ": not in the fit table (D-cm-056: " ~ CAR_KEYS[car] ~ " " ~ toString(FIT_TILTS[car]) ~ ")");
}
export function buildKit(context is Context, id is Id, cfg is map) returns array
{
fitGuard(context, cfg.tilt, cfg.car);
const tilt = cfg.tilt; const car = cfg.car; const pos = cfg.pos;
var parts = [];
var sides = cfg.side == CmSide.LEFT ? [1] : (cfg.side == CmSide.RIGHT ? [-1] : [1, -1]);
const fitted = sides[0];
for (var s in sides)
{
const sid = id + ("side" ~ (s + 1));
const fit = s == fitted || !cfg.explode;
const shift = fit ? vector(0, pos, 0) : vector(0, POS_DROP, EXPLODE_DZ);
const r = buildRunner(context, sid + "run", tilt, car, s);
if (cfg.labels) runnerLabels(context, sid + "lab", r.body, tilt, s);
name(context, r.body, runnerName(tilt, car, s));
paint(context, r.body, col("runner"));
opTransform(context, sid + "mv", { "bodies" : r.body, "transform" : moveBy(shift) });
parts = append(parts, [runnerName(tilt, car, s), r.body, "runner"]);
if (cfg.spools)
{
const bhs = SPOOL_BOSS_H[CAR_KEYS[car] ~ round(tilt)];
var k = 0;
for (var y in SPOOL_Y)
{
const bh = bhs[(s > 0 ? 0 : size(SPOOL_Y)) + k];
if (bh == undefined)
{
warn(context, "no spool at " ~ sideCode(s) ~ " y " ~ y ~ " for car " ~ CAR_KEYS[car] ~ " at " ~ tilt ~ " deg (SPOOL_BOSS_H undefined)");
k += 1;
continue;
}
const sp = buildSpool(context, sid + ("sp" ~ k), bh, tilt);
if (cfg.labels) spoolLabel(context, sid + ("spl" ~ k), sp, PN.spool ~ "-" ~ CAR_KEYS[car]);
name(context, sp, PN.spool ~ "-" ~ CAR_KEYS[car] ~ " spool");
paint(context, sp, col("spool"));
opTransform(context, sid + ("spm" ~ k), { "bodies" : sp, "transform" : moveBy(shift) * spoolPlace(tilt, s, y, bh) });
parts = append(parts, ["spool " ~ sideCode(s) ~ " y" ~ y, sp]);
k += 1;
}
}
}
if (cfg.back) parts = concatenateArrays([parts, buildBack(context, id + "back", tilt, car, pos == POS_DROP ? POSITIONS[0] : pos, cfg)]);
return parts;
}
export function buildBack(context is Context, id is Id, tilt is number, car is number, pos is number, cfg is map) returns array
{
var parts = [];
const key = buildKey(context, id + "key", tilt);
if (cfg.labels) keyLabel(context, id + "kl", key, tilt);
name(context, key, PN.key ~ tilt2(tilt) ~ " back key " ~ tiltCode(tilt));
paint(context, key, col("back"));
parts = append(parts, ["key", key]);
const tr = stackFrame(tilt);
const carShift = moveBy(vector(0, pos, 0));
const d0 = CAR_STACK[car][tiltIx(tilt)];
const depth = d0 + (pos > EPS ? POSITIONS[size(POSITIONS) - 1] : 0);
const seq = stackSeq(depth);
const xsb = d0 + FOOT[0];
var a = xsb - FOOT[0] - depth;
for (var t in seq)
{
const lid = id + ("lay" ~ round(t));
const l = buildLayer(context, lid, t, tilt);
if (cfg.labels) layerLabel(context, lid + "lab", l, t, tilt);
name(context, l, PN.layer ~ round(t) ~ "-" ~ tilt2(tilt) ~ " layer " ~ round(t));
paint(context, l, col("back"));
opTransform(context, lid + "mv", { "bodies" : l, "transform" : carShift * tr * moveBy(vector(a, 0, 0)) });
parts = append(parts, ["layer " ~ t, l]);
a += layerT(t, tilt);
}
const f = buildFoot(context, id + "foot", tilt);
if (cfg.labels) footLabel(context, id + "fl", f, tilt);
name(context, f, PN.foot ~ "-" ~ tilt2(tilt) ~ " foot");
paint(context, f, col("back"));
opTransform(context, id + "fmv", { "bodies" : f, "transform" : carShift * tr * moveBy(vector(a, 0, 0)) });
parts = append(parts, ["foot", f]);
if (cfg.seat)
{
const pb = inverse(tr) * (v3(RUN_X, RUN_TAIL_Y, zBot(tilt, RUN_TAIL_Y)));
const zs = pb[2] / millimeter - SEAT_GAP;
const hw = SEAT_BLOCK[0] / 2; const th = SEAT_BLOCK[1];
const sq = boxW(context, id + "seat", vector(xsb - CAR_SEAT_D[car], -hw, zs - th), vector(xsb, hw, zs));
const sb = boxW(context, id + "sback", vector(xsb, -hw, zs - th), vector(xsb + th, hw, zs + SEAT_BLOCK[2]));
opTransform(context, id + "smv", { "bodies" : qUnion([sq, sb]), "transform" : carShift * tr });
name(context, sq, "REF car seat " ~ CAR_KEYS[car] ~ " (ESTIMATE)");
name(context, sb, "REF car seat back " ~ CAR_KEYS[car] ~ " (ESTIMATE)");
paint(context, qUnion([sq, sb]), col("seat"));
}
return parts;
}
export function standInBase(context is Context, id is Id) returns Query
{
const pan = boxW(context, id + "pan", vector(-92, CHAIR_FRONT_Y, 0), vector(92, CHAIR_REAR_Y0, PAN_TOP_Z));
const wall = polyPrism(context, id + "wall", vector(-92, 0, 0), vector(0, 1, 0), vector(0, 0, 1),
[pt(90, 0, 0, 0), pt(rearY(0), 0, 0, 0), pt(rearY(166), 166, 0, 0), pt(90, 166, 0, 0)], undefined, 184);
const b = unite(context, id + "u", pan, wall, "stand-in base");
var holes = [];
var k = 0;
for (var s in [-1, 1])
for (var y in CHAIR_HOLE_TODAY_Y)
{
const xh = s * CHAIR_HOLE_TODAY_X;
holes = append(holes, cylW(context, id + ("h" ~ k), vector(xh, y, -1), vector(xh, y, 21), CHAIR_HOLE_TODAY_D / 2));
holes = append(holes, cylW(context, id + ("c" ~ k), vector(xh, y, 15), vector(xh, y, 21), 10));
k += 1;
}
cutAway(context, id + "hc", b, qUnion(holes), "stand-in holes");
return b;
}
annotation { "Feature Type Name" : "CM stub kit" }
export const cmStubKit = defineFeature(function(context is Context, id is Id, definition is map)
precondition
{
annotation { "Name" : "Tilt case (-1 = all)" } isInteger(definition.caseN, { (unitless) : [-1, -1, 9] } as IntegerBoundSpec);
annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean;
}
{
var sum = "";
for (var ti = 0; ti < size(TILTS); ti += 1)
{
if (definition.caseN >= 0 && definition.caseN != ti) continue;
for (var pos in [POSITIONS[0], POSITIONS[1], POS_DROP])
{
setVariable(context, "cmWarn", ""); setVariable(context, "gbgKitErr", "");
const cid = id + ("c" ~ ti ~ "_" ~ round(pos));
var line = "CASE tilt " ~ TILTS[ti] ~ " pos " ~ pos ~ " -> ";
var bad = false;
try
{
standInBase(context, cid + "sb");
const base = chairMods(context, cid + "cm", findBase(context)).base;
const parts = buildKit(context, cid + "k", { "tilt" : TILTS[ti], "car" : carIx("M"), "side" : CmSide.BOTH, "pos" : pos,
"explode" : true, "spools" : true, "back" : true, "seat" : false, "labels" : false });
var pairs = [];
for (var p in parts) pairs = append(pairs, [p[0], p[1], base]);
line = line ~ "\n" ~ clashText(context, cid + "x", pairs);
opDeleteBodies(context, cid + "d", { "entities" : qAllModifiableSolidBodies() });
}
catch (e) { bad = true; line = line ~ "THROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
var ke = ""; try silent { ke = getVariable(context, "gbgKitErr"); }
line = line ~ " | warn [" ~ warnings(context) ~ "] | kitErr [" ~ ke ~ "]";
println(line);
sum = sum ~ "\n" ~ (bad ? "X " : "ok ") ~ line;
}
}
println("SUMMARY " ~ sum);
if (definition.throwSummary) throw regenError("SUMMARY " ~ sum);
}, { "caseN" : -1, "throwSummary" : false });
