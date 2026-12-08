FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
export const RAIL_TOP = 24;
export const RAIL_C = 0.4;
export const RAIL_LEADIN = 4;
export const TEETH_Y = [[-18, 0], [58, 76]];
export const LOCK_CHAIR_Y = [-33.4, -8.4];
export const ACCESS_Y = [16];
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
export const PARK_DETENT = [6.4, 7.4, 5.8];
export const ACCESS_D = 13;
export const TSLOT = [20, 30, 3, 7];
export const TSLOT_Z = [-2, 146];
export const TSLOT_LEADIN = 2;
export const COLORS = { "runner" : [0.2, 0.45, 0.8, 1], "spool" : [0.25, 0.25, 0.28, 1], "back" : [0.95, 0.55, 0.15, 1], "base" : [0.6, 0.35, 0.75, 1], "seat" : [0.55, 0.55, 0.55, 0.35], "coupon" : [0.3, 0.7, 0.4, 1] };
export const COUPON = [50, 20, 40];
export const PROBE = [0.3, 3];
export const PN = { "runner" : "GBG-CM-RUN", "spool" : "GBG-CM-SPL", "key" : "GBG-CM-KEY", "layer" : "GBG-CM-LAY", "foot" : "GBG-CM-FOOT", "base" : "GBG-CH-BASE-CR", "coupon" : "GBG-CM-CPN" };
export const BORE_FILL = [-17.77, 8, 6.9, 15.9, 18];
export const CHAIR_HOLE_TODAY_X = 45;
export const RAIL_PROF = [[-6, -0.5], [6, -0.5], [6, 0], [12, 6], [12, 6], [-12, 6], [-12, 6], [-6, 0]];
export const SLOT_HW = RAIL_TOP / 2 + RAIL_C;
export const CB_FLOOR = PAN_TOP_Z - CB_DEPTH;
export const RUN_XB = RUN_X - RUN_W / 2;
export const RUN_XO = RUN_X + RUN_W / 2;
export const EPS = 1e-6;
export const MERGE_TOL = 0.01;
export const OVR = 1;
export const BIG = 1000;
export const MIN_TURN_DEG = 1;
export const MIN_POLY = 3;
export function v3(x is number, y is number, z is number) returns Vector { return vector(x, y, z) * millimeter; }
export function clampN(x is number, a is number, b is number) returns number { return min(max(x, a), b); }
export function r1(x) returns number { return roundToPrecision(x, 1); }
export function solids(context is Context, of is Id) returns Query { return qBodyType(qCreatedBy(of, EntityType.BODY), BodyType.SOLID); }
export function nOf(context is Context, q is Query) returns number { return size(evaluateQuery(context, q)); }
export function one(context is Context, q is Query, what is string) returns Query
{
const b = evaluateQuery(context, qBodyType(q, BodyType.SOLID));
if (size(b) != 1) throw regenError(what ~ ": expected 1 solid, found " ~ size(b));
return b[0];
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
export function rearY(z is number) returns number { return CHAIR_REAR_Y0 + CHAIR_REAR_LEAN * z; }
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
export function sphereW(context is Context, id is Id, c is Vector, r is number) returns Query
{
opSphere(context, id, { "center" : c * millimeter, "radius" : r * millimeter });
if (nOf(context, solids(context, id)) != 1) throw regenError("sphere not built at " ~ toString(c));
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
export function col(role is string) returns Color { const c = COLORS[role]; return color(c[0], c[1], c[2], c[3]); }
export function railCoupon(context is Context, id is Id) returns array
{
const L = COUPON[0]; const tl = TEETH_Y[0][1] - TEETH_Y[0][0]; const yc = L / 2;
var r = boxW(context, id + "rb", vector(RUN_XB, 0, -COUPON[1]), vector(RUN_XO, L, 0));
r = unite(context, id + "ru", r, railHead(context, id + "rh", 0, L), "coupon runner");
var dm = [];
for (var sx in [-1, 1]) dm = append(dm, sphereW(context, id + ("dm" ~ (sx + 1)), vector(RUN_X + sx * (RAIL_TOP / 2 + DIMPLE_X_OFF), yc, DIMPLE_Z), DIMPLE_R));
cutAway(context, id + "dmc", r, qUnion(dm), "coupon dimples");
var c = boxW(context, id + "cb", vector(RUN_X - COUPON[2] / 2, 0, 0), vector(RUN_X + COUPON[2] / 2, L, PAN_TOP_Z));
const ch = boxW(context, id + "ch", vector(RUN_X - SLOT_HW, -OVR, -OVR), vector(RUN_X + SLOT_HW, L + OVR, CHANNEL_H));
var teeth = [];
for (var sx in [-1, 1])
{
const P = sx > 0 ? lipPts(0) : mirrorPts(lipPts(0));
teeth = append(teeth, xzPrism(context, id + ("t" ~ (sx + 1)), RUN_X, yc - tl / 2, P, tl));
const cb = clickBumpXZ(sx);
teeth = append(teeth, sphereW(context, id + ("bp" ~ (sx + 1)), vector(RUN_X + cb[0], yc, cb[1]), DIMPLE_R));
}
cutAway(context, id + "tc", ch, qUnion(teeth), "coupon channel minus tooth");
cutAway(context, id + "cc", c, ch, "coupon chair slice");
opTransform(context, id + "cm", { "bodies" : c, "transform" : moveBy(vector(0, 0, PAN_TOP_Z)) });
name(context, r, PN.coupon ~ "-RAIL runner slice");
name(context, c, PN.coupon ~ "-TOOTH chair slice");
paint(context, qUnion([r, c]), col("coupon"));
return [["coupon runner", r], ["coupon chair", c]];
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
annotation { "Feature Type Name" : "CM stub chair" }
export const cmStubChair = defineFeature(function(context is Context, id is Id, definition is map)
precondition
{
annotation { "Name" : "Coupon too" } definition.coupon is boolean;
annotation { "Name" : "Throw the summary" } definition.throwSummary is boolean;
}
{
setVariable(context, "cmWarn", ""); setVariable(context, "gbgKitErr", "");
var line = "";
try
{
const b0 = standInBase(context, id + "sb");
line = partLine(context, "stand-in base", b0);
const out = chairMods(context, id + "cm", findBase(context));
line = line ~ "\n" ~ partLine(context, "car-ready base", out.base) ~ "\n" ~ out.info;
}
catch (e) { line = line ~ "\nTHROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
if (definition.coupon)
{
try { for (var p in railCoupon(context, id + "cp")) line = line ~ "\n" ~ partLine(context, p[0], p[1]); }
catch (e) { line = line ~ "\nCOUPON THROW at " ~ stageOf(context) ~ ": " ~ toString(e); }
}
var ke = ""; try silent { ke = getVariable(context, "gbgKitErr"); }
line = line ~ "\nwarn [" ~ warnings(context) ~ "] | kitErr [" ~ ke ~ "]";
println(line);
if (definition.throwSummary) throw regenError(line);
}, { "coupon" : true, "throwSummary" : false });
