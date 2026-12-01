FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
export const P0 = [131.3, 80.7];  export const AXH = [0.79577626, 0.60559074];  export const TH = [-0.6083053, 0.79370313];
export const D_SHIFT = 2.0;
export const Z0 = 227.8;  export const SHEAR = [0.8 / 32.9, 2.7 / 32.9];  export const ZREF = 244.25;
export const LD = 0.0565;  export const LT = 0.069;  export const ZC = 227.0;
export const C = 227.0;
export const T_FRONT = -14.27;
export const XD = [2.5, 19.5];  export const XZ = [210.0, 300.0];  export const XT_END = 10.0;
export const XDC = 11.0;  export const XA = 8.5;  export const XZC = 255.0;
export const XCLR = 0.35;  export const LIPC = 0.25;  export const WEDGE = 1.5;  export const WEDGE_L = 6.0;
export const BOLT = [-2.0, 8.8, 12.9, 27.85, 230.5, 257.5];
export const TAPER_T = -14.0;  export const DC = 9.4;  export const YEND = 35.0;  export const ARM_HOLD = 8.0;
export const ARM_W = 22.0;  export const ARM_H = 31.0;  export const ARM_H_END = 30.0;  export const ARM_R = 10.5;  export const GROW = 3.0;  export const ROOT_R = 2.5;  export const ARM_ROOT_RS = [6.0, 5.0, 4.0, 3.0, 2.5, 2.0, 1.5];
export const RING = [5.6, 7.6, 2.1];  export const BARB = 0.4;  export const UNDERCUT = 8.0;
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
export function mustFillet(context is Context, id is Id, edges is Query, r is number, what is string)
{
if (size(evaluateQuery(context, edges)) == 0) throw regenError(what ~ ": no edges found");
try { opFillet(context, id, { "entities" : edges, "radius" : r * millimeter }); }
catch (e) { throw regenError(what ~ ": fillet " ~ r ~ " failed: " ~ toString(e)); }
}
export function Q(d is number, t is number, z is number) returns Vector
{
const dd = d + D_SHIFT;
return vector(P0[0] + dd * AXH[0] + t * TH[0] + (ZREF - Z0) * SHEAR[0], P0[1] + dd * AXH[1] + t * TH[1] + (ZREF - Z0) * SHEAR[1], z);
}
export function dirD() returns Vector { return normalize(vector(AXH[0], AXH[1], 0)); }
export function dirT() returns Vector { return normalize(vector(TH[0], TH[1], 0)); }
export function leanV() returns Vector { return vector(LD * AXH[0] + LT * TH[0], LD * AXH[1] + LT * TH[1], 0); }
export function shearS() returns Transform
{
const l = leanV();
return transform(matrix([[1, 0, l[0]], [0, 1, l[1]], [0, 0, 1]]), vector(-ZC * l[0], -ZC * l[1], 0) * millimeter);
}
export function fSphereS(context is Context, id is Id, c is Vector, r is number)
{
opSphere(context, id, { "center" : shearS() * (c * millimeter), "radius" : r * millimeter });
if (size(evaluateQuery(context, qCreatedBy(id, EntityType.BODY))) != 1) throw regenError("Side pad X: detent sphere not built");
}
export function QS(d is number, t is number, z is number) returns Vector { return Q(d + LD * (z - ZC), t + LT * (z - ZC), z); }
export function toS(p is Vector) returns array
{
const bx = P0[0] + D_SHIFT * AXH[0] + (ZREF - Z0) * SHEAR[0];  const by = P0[1] + D_SHIFT * AXH[1] + (ZREF - Z0) * SHEAR[1];
const rx = p[0] - bx;  const ry = p[1] - by;
const det = AXH[0] * TH[1] - TH[0] * AXH[1];
const d = (rx * TH[1] - TH[0] * ry) / det;  const t = (AXH[0] * ry - rx * AXH[1]) / det;
return [d - LD * (p[2] - ZC), t - LT * (p[2] - ZC), p[2]];
}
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
export function intersectInto(context is Context, id is Id, target is Query, other is Query)
{
opPattern(context, id + "c", { "entities" : target, "transforms" : [identityTransform()], "instanceNames" : ["c"] });
opBoolean(context, id + "a", { "tools" : other, "targets" : qCreatedBy(id + "c", EntityType.BODY), "operationType" : BooleanOperationType.SUBTRACTION });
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
export function armPath(c is number, zp is number) returns map
{
const st = Q(DC, TAPER_T, c);
const h0 = -dirT();
const th0 = atan2(h0[1], h0[0]) / radian;
const R = (YEND - st[1]) / (sin((th0 - PI / 2) * radian) - 1);
const Cc = [st[0] + R * cos((th0 - PI / 2) * radian), st[1] + R * sin((th0 - PI / 2) * radian)];
const L = R * (th0 + PI);
const dz = zp - c;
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
export function armCentre(p is map, u is number) returns Vector
{
const a = armAt(p, u);
var inw = normalize(vector(p.C[0] - a.p[0], p.C[1] - a.p[1], 0));
if (u < 0) inw = normalize(vector(p.C[0] - p.st[0], p.C[1] - p.st[1], 0));
return a.p + inw * GROW;
}
export function sBox(context is Context, id is Id, d0, d1, t0, t1, z0, z1) returns Query
{
tipBox(context, id, d0, d1, t0, t1, z0, z1);
opTransform(context, id + "sh", { "bodies" : qCreatedBy(id + "b", EntityType.BODY), "transform" : shearS() });
return qCreatedBy(id + "b", EntityType.BODY);
}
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
export function rayS(context is Context, body is Query, d is number, t is number, z is number, cd is number, ct is number)
{
const o = QS(d, t, z);
const dir = normalize(dirD() * cd + dirT() * ct);
const hits = evRaycast(context, { "entities" : body, "ray" : line(o * millimeter, dir) });
if (size(hits) == 0) return undefined;
var best = hits[0];
for (var h in hits) if (h.distance < best.distance) best = h;
const pS = toS(best.intersection / millimeter);
return [pS[0], pS[1]];
}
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
if (size(evaluateQuery(context, e)) == 0) { stale += 1;  continue; }
var q = [0, 0, 0];
try { const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  q = toS(vector(sx * o[0], o[1], o[2])); } catch (err) { guardFail(context, "edge midpoint (roundEdgesR report)" ~ " " ~ toString(err), e); }
var got = 0;
for (var rr in rs)
if (got == 0 && attempt(context, id + ("e" ~ k ~ "_" ~ round(rr * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : e, "radius" : rr * millimeter, "tangentPropagation" : true }); }))
got = rr;
if (got > 0 && got < rs[0]) { var pv = "";  try silent { pv = getVariable(context, "gbgLowR"); }  setVariable(context, "gbgLowR", pv ~ what ~ " R" ~ got ~ " at d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(m.l) ~ "; "); }
if (got == 0) { failed += 1;  var dh = -1;  try { dh = edgeDihedral(context, e); } catch (err) { guardFail(context, "dihedral (roundEdgesR report)" ~ " " ~ toString(err), e); }  where = where ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(m.l) ~ " dihedral " ~ r1(dh) ~ ")"; } else minR = min(minR, got);
}
if (failed > 0) { var lp = "";  try silent { lp = getVariable(context, "gbgLip") ~ "; " ~ getVariable(context, "gbgPins"); }  warn(context, what ~ ": " ~ failed ~ " of " ~ size(edges) ~ " edges could not take R" ~ rs[size(rs) - 1] ~ ":" ~ where ~ " [" ~ lp ~ "]"); }
else if (minR < rs[0] || stale > 0) { var pv = "";  try silent { pv = getVariable(context, "gbgSeams"); }  setVariable(context, "gbgSeams", pv ~ what ~ ": R" ~ (minR == 99 ? 0 : minR) ~ ".." ~ rs[0] ~ " on " ~ (size(edges) - stale - failed) ~ " edges, " ~ stale ~ " stale (not attempted here); "); }
return failed > 0 ? 0 : minR;
}
export const PLUG_T0 = T_FRONT - 8.0;
export const COL_N = 96;
export const COL_OUT = [[-6.7, 204.5, 2.5], [14.9, 204.5, 4.0], [26.5, 212.5, 2.0], [26.5, 304.0, 2.0], [8.3, 320.0, 3.0], [-7.05, 317.1, 3.0]];
export const COL_OUT_T = [-13.0];
export const COL_END_MAG = 1.0;
export const COL_NOSE_T0 = -46.0;  export const COL_FRONT_T = [-37.0, -37.0];  export const COL_NOSE_R = 12.0;  export const COL_NOSE_UP = 4.0;  export const COL_NOSE_TR = -5.0;
export const COL_EXT_T = -33.0;  export const COL_HOLD_TS = [-33.0, -28.0, -23.0, -18.0];  export const COL_D3B = [-6.53, -0.00323];  export const COL_D3B_IN = 0.05;
export const COL_Z1 = 340.0;
export const SEAM = 0.40;  export const SEAM_T = [-14.3, -13.8];  export const SEAM_DSTEP = [9.0, 10.0];  export const SEAM_ARM_D = -7.6;  export const SEAM_ARM_T = -20.0;
export const SEAM_EDGE_R = [1.5];
export const FACET_ON = false;
export const KIT_XMAX = 164.5;
export const SKIN_X = 161.4;  export const SKIN_T = -14.6;  export const SKIN_R = 8.0;
export function skinD(t is number, z is number) returns number
{
const d0 = skinDx(t, z, SKIN_X);
return podIn(QS(d0, t, z)) ? skinDx(t, z, KIT_XMAX) : d0;
}
export function skinDx(t is number, z is number, SX is number) returns number
{
const x0 = QS(0, t, z)[0];  const xd = QS(1, t, z)[0] - x0;  const xt = QS(0, t + 1, z)[0] - x0;
const dx = (SX - x0) / xd;  const m = -xt / xd;
if (!FACET_ON) return dx;
const tc = t + (PATCH_D - dx) / m;  const A = atan(m);  const sb = SKIN_R * tan(A / 2);
if (t >= tc + sb) return PATCH_D;
if (t <= tc + sb - SKIN_R * sin(A)) return min(PATCH_D, dx);
const u = t - (tc + sb);
return PATCH_D - SKIN_R + sqrt(SKIN_R * SKIN_R - u * u);
}
export function skinCutter(context is Context, id is Id) returns Query { return skinCutterX(context, id, SKIN_X); }
export function skinCutterX(context is Context, id is Id, SX is number) returns Query
{
if (!FACET_ON)
{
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
const CC = ((c1 - R) * cross(n2, u) + (c2 - R) * cross(u, n1) + dot(u, p0) * cross(n1, n2)) / dot(n1, cross(n2, u));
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
export const POD_ON = false;
export const POD_X = [161.4, 164.6];  export const POD_X0_DEEP = 150.0;  export const POD_TY = 1.2566;
export const POD_CROWN = [16.0, 28.0];  export const POD_BASE = [28.0, 40.0];
export function podC() returns Vector { return QS(PATCH_D, STAD[0], STAD[1]); }
export function podIn(p is Vector) returns boolean
{
if (!POD_ON) return false;
const c = podC();  const a = POD_CROWN[0] * POD_TY / 2;  const hz = POD_CROWN[1] / 2 - a;
const dy = p[1] - c[1];  const dz = max(0, abs(p[2] - c[2]) - hz);
return dy * dy + dz * dz <= a * a;
}
export const PATCH_D = XD[1];
export const STROKE = 8.9;  export const REL = 8.3;
export const BTN_T = [-28.063, -16.146];  export const BTN_Z = [230.5, 257.5];  export const BTN_CLR = 0.45;
export const STAD = [-22.1045, 244.0, 5.9585, 20.083];
export const CAP2 = [77.365, 244.0, 5.5, 8.0, 5.0];
export const C2_EDGE = [84.49, 0.0875, 226.0];
export const TRIM = [9.5, 1.8, 1.2, 0.15, 0.5];
export const DOME = [0.2, 1.1, 1.5];
export const TELL2 = [3.5, 5.5, 8.5, 1.2, 0.8, 2.7];
export const TELL2_INS = 14.0;
export const RHOOK = [19.0, 1.0, 2.5, 0.5, 8.8, 0.65, 0.15];
export const C2_FREE = 0.25;
export const PLATE_T1 = -16.85;
export const LOWZ = [-26.9, 232.5];
export const LUG_T1 = -27.36;
export const RIM_REAR_RS = [1.5, 1.0, 0.75, 0.5];
export const BSP_T = -28.2;  export const BSP_Z = [236.0, 252.0];  export const BSP_INST = 14.3;  export const BSP_SEAT_IN = 1.2;  export const BSP_BORE = 3.1;  export const BSP_PIN = [2.2, -1.0];
export const LUG_T = [-31.3, -25.1];  export const LUG_ROOF = 1.0;  export const LUG_WALL = 1.0;  export const LUG_GAP = 0.3;
export const WELL_FLOOR_F = -2.0;  export const RIB2 = [-21.0, -19.35, 7.9, 237.0, 251.0];  export const FIN_CLR = 0.15;  export const RIB_NOTCH = 0.3;  export const WEB_ROOF = 1.2;
export function lugsOut() returns boolean { return LUG_T[0] < BTN_T[0]; }
export function bspSeat(z is number) returns number { return COL_D3B[0] + COL_D3B[1] * z + COL_D3B_IN + BSP_SEAT_IN; }
export const BAR_D = [12.9, 19.2];  export const TIP = [-5.3, -2.3, 16.75];
export const WEBS = [[235.8, 240.1], [247.9, 252.2]];  export const WEB_T = [-15.0, -5.0];  export const WEB_CLR = 0.3;
export const WEB_OPEN_T1 = -14.0;
export const WEB_SLOT_T0 = -18.0;
export const RIB_T0 = -14.7;  export const RIB_T1 = -5.45;
export const PLATE = false;
export const CAP_T1 = -15.0;  export const CAP_TH = 2.0;  export const RIB_LO = XD[1] - CAP_TH - 8.9 - 0.2;  export const WEB_FLOOR = 5.3;
export const JOG = 0.0;  export const JOG_RAMP = 2.4;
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
export function tzStadium(context is Context, id is Id, g is number, d0 is number, d1 is number)
{
const o = Q(d0, 0, 0);  const ex = normalize(Q(d0, 1, 0) - o);  const ez = vector(0, 0, 1);  const nn = normalize(cross(ex, ez));
const p2 = function(t, z) { const p = Q(d0, t, z) - o;  return vector(dot(p, ex), dot(p, ez)) * millimeter; };
const tc = STAD[0];  const r = STAD[2] + g;  const zl = STAD[1] - STAD[3] / 2;  const zh = STAD[1] + STAD[3] / 2;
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
export function c2U() returns Vector { return vector(0, cos(CAP2[4] * degree), -sin(CAP2[4] * degree)); }
export function c2V() returns Vector { return vector(0, sin(CAP2[4] * degree), cos(CAP2[4] * degree)); }
export function c2O() returns Vector { return vector(SKIN_X, CAP2[0], CAP2[1]); }
export function c2KY() returns number { return dirD()[1] / dirD()[0]; }
export function c2Shear() returns Transform { return transform(matrix([[1, 0, 0], [c2KY(), 1, 0], [0, 0, 1]]), vector(0, -c2KY() * SKIN_X, 0) * millimeter); }
export function c2UVS(p is Vector) returns array
{
const s = (SKIN_X - p[0]) / dirD()[0];  const r = p + dirD() * s - c2O();
return [dot(r, c2U()), dot(r, c2V()), s];
}
export function c2EdgeU() returns number { return dot(vector(0, C2_EDGE[0] + C2_EDGE[1] * (CAP2[1] - C2_EDGE[2]) - CAP2[0], 0), c2U()); }
export function c2Sd(u is number, v is number, r is number, h is number) returns number { const vc = min(max(v, -h), h);  return sqrt(u * u + (v - vc) * (v - vc)) - r; }
export function c2InRing(p is Vector, g is number) returns boolean
{
const q = c2UVS(p);
return q[2] > -0.3 && c2Sd(q[0], q[1], CAP2[2] + TRIM[4] + TRIM[0] + g, CAP2[3]) <= 0 && q[0] <= c2EdgeU() - 0.05 + TRIM[3] + g;
}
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
export function c2Prism(context is Context, id is Id, r is number, h is number, uc is number, s0 is number, s1 is number) returns Query
{
c2XPrism(context, id, r, h, uc, SKIN_X - s0 * dirD()[0], (s1 - s0) * dirD()[0]);
opTransform(context, id + "sh", { "bodies" : solids(context, id), "transform" : c2Shear() });
return solids(context, id);
}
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
export function c2Sector(context is Context, id is Id, r0 is number, r1 is number, ha is number, s0 is number, s1 is number) returns Query
{
const x0 = SKIN_X - s0 * dirD()[0];
const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(vector(x0, CAP2[0], CAP2[1]) * millimeter, vector(1, 0, 0), c2U()) });
const a0 = atan2(-cos(CAP2[4] * degree), sin(CAP2[4] * degree));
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
export function c2SectorPt(r is number, a is number, s is number) returns Vector
{
const a0 = atan2(-cos(CAP2[4] * degree), sin(CAP2[4] * degree)) / radian;
return c2O() + c2U() * (r * cos((a0 + a) * radian)) + c2V() * (-CAP2[3] + r * sin((a0 + a) * radian)) - dirD() * s;
}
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
export function c2DomeBlock(context is Context, id is Id) returns Query
{
const a = CAP2[2];  const b = CAP2[2] + CAP2[3];
const vs = [-b - 0.4, -b + 0.5, -11.0, -8.0, -5.0, -2.5, 0.0, 2.5, 5.0, 8.0, 11.0, b - 0.5, b + 0.4];
var profs = [];
for (var i = 0; i < size(vs); i += 1)
{
const v = vs[i];  const sid = id + ("s" ~ i);
const sk = newSketchOnPlane(context, sid, { "sketchPlane" : plane((c2O() + c2V() * v) * millimeter, c2V(), -c2U()) });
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
export function jogPoly(zf is number, zc is number) returns array
{
const a1 = SNAP[0] - 0.3;  const a2 = SNAP[1] + 0.3;  const k = JOG / JOG_RAMP;  const o = 0.5;
return [[a1 - JOG_RAMP - o, zc], [a1 - JOG_RAMP - o, zf + k * o], [a1, zf - JOG], [a2, zf - JOG], [a2 + JOG_RAMP + o, zf + k * o], [a2 + JOG_RAMP + o, zc]];
}
export const FOOT = [-4.45, 16.7, 14.6];
export const JAW = [-4.6, 14.45];
export const CH_SKIN = 1.25;
export const CH_CLR = 0.15;  export const CH_FLOOR = 3.7;
export const LEAD = 30.0;
export const SPR_B = [5.54, 0.30, 44.45, 0.061];  export const SPR_ID = 4.93;  export const SPR_BORE = 3.05;  export const SPR_GRIP = [2.66, 1.2];
export const BSPR = [3.4, 244.0, 21.08];
export const BPOST = [2.2, 9.7];
export const SNAP = [-22.5, -19.5, 17.0, 9.4, 1.0, 0.8, 0.75];
export const TELL_SNAP = [0.5, 0.3];
export const TF_ON = false;
export const TF_T = [-24.0, -20.8];  export const TF_C = 0.3;
export const TF_WIN = [7.0 - 2.0, 15.0 - 2.0];
export const TF_G = 0.1;
export const TF_L = 2.0;
export const TF_HZ = [299.3, 300.8];  export const TF_ST = -22.2;  export const TF_FOOT = 252.4;
export const TF_SNAP = [0.5, 0.25];  export const TF_CH = 30.0;
export function convexIn(context is Context, body is Query, b is array, sx is number) returns array
{
var out = [];
for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
{
var q = [0, 0, -1e9];
try { if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX) { const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  q = toS(vector(sx * o[0], o[1], o[2])); } } catch (err) { guardFail(context, "convexIn edge scan" ~ " " ~ toString(err), e); }
if (q[0] > b[0] && q[0] < b[1] && q[1] > b[2] && q[1] < b[3] && q[2] > b[4] && q[2] < b[5]) out = append(out, e);
}
return out;
}
export function convexInK(context is Context, body is Query, b is array, sx is number, cid is Id) returns array
{
const ten = qCreatedBy(cid + "ten", EntityType.FACE);
var out = [];
for (var e in convexIn(context, body, b, sx))
if (size(evaluateQuery(context, qIntersection([qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE), ten]))) == 0) out = append(out, e);
return out;
}
export function guardFail(context is Context, what is string, e)
{
var at = "no box";
try silent { const bb = evBox3d(context, { "topology" : e });  const m = (bb.minCorner + bb.maxCorner) / 2 / millimeter;  at = "world " ~ r1(m[0]) ~ "," ~ r1(m[1]) ~ "," ~ r1(m[2]); }
var l = "?";  try silent { l = r1(evLength(context, { "entities" : e }) / millimeter); }
var nf = "?";  try silent { nf = size(evaluateQuery(context, qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE))); }
warn(context, "GUARD " ~ what ~ ": edge evaluation failed at " ~ at ~ " (L " ~ l ~ ", " ~ nf ~ " faces)");
}
export function webRoof() returns number
{
const q0 = QS(0, BTN_T[1] + BTN_CLR, 244.0);
const q1 = QS(1, BTN_T[1] + BTN_CLR, 244.0);
return (SKIN_X - q0[0]) / (q1[0] - q0[0]) - WEB_ROOF;
}
export function chFloor(t is number) returns number { return max(CH_FLOOR, XD[0] + XCLR + 0.11 * (t + 1.0) + CH_SKIN); }
export function chT(d is number) returns number { return (d - CH_SKIN - XD[0] - XCLR) / 0.11 - 1.0; }
export function latchX(context is Context, id is Id, body is Query) returns map
{
stage(context, "latch: tools");
const env = copyOf(context, id + "env", body);
const W = id + "w";
const z0 = STAD[1] - STAD[3] / 2 - STAD[2] - BTN_CLR;  const z1 = STAD[1] + STAD[3] / 2 + STAD[2] + BTN_CLR;
const wR = min(RIB_T0, PLATE_T1 + BTN_CLR);
const well = [[30.0, BTN_T[0] - BTN_CLR], [WELL_FLOOR_F, BTN_T[0] - BTN_CLR], [WELL_FLOOR_F, RIB2[0]], [CH_FLOOR, RIB2[0]], [CH_FLOOR, wR], [30.0, wR]];
dtPrism(context, W + "wl", well, z0, z1);
tzStadium(context, W + "ws", BTN_CLR, -12.0, 32.0);
intersectInto(context, W + "wsi", solids(context, W + "wl"), qCreatedBy(W + "ws" + "ex", EntityType.BODY));
{
tipBox(context, W + "rib", WELL_FLOOR_F - 1.0, RIB2[2], RIB2[0], RIB2[1], RIB2[3], RIB2[4]);
opBoolean(context, W + "ribx", { "tools" : qCreatedBy(W + "rib" + "b", EntityType.BODY), "targets" : solids(context, W + "wl"), "operationType" : BooleanOperationType.SUBTRACTION });
if (size(evaluateQuery(context, solids(context, W + "wl"))) != 1) throw regenError("latch: the rib split the well tool");
}
for (var k = 0; k < 2; k += 1)
{
const z = BSP_Z[k];  const sd = bspSeat(z);  const hw = BSP_BORE + LUG_WALL;
if (lugsOut()) tipBox(context, W + ("lp" ~ k), WELL_FLOOR_F, 30.0, LUG_T[0] - LUG_GAP, BTN_T[0] + 0.5, z - hw - LUG_GAP, z + hw + LUG_GAP);
cylAx(context, W + ("ls" ~ k), Q(sd, BSP_T, z), Q(WELL_FLOOR_F + 0.5, BSP_T, z), BSP_BORE);
}
for (var i = 0; i < size(WEBS); i += 1)
tipBox(context, W + ("wsl" ~ i), WEB_FLOOR, webRoof(), WEB_SLOT_T0, RIB_T1 + 0.1, WEBS[i][0] - WEB_CLR, WEBS[i][1] + WEB_CLR);
for (var i = 0; i < size(WEBS); i += 1)
tipBox(context, W + ("wso" ~ i), webRoof() - 0.1, 30.0, BTN_T[1], WEB_OPEN_T1, WEBS[i][0] - WEB_CLR, WEBS[i][1] + WEB_CLR);
dtPrism(context, W + "ch", [[CH_FLOOR, RIB_T1], [CH_FLOOR, chT(CH_FLOOR)], [chFloor(BOLT[1] + CH_CLR), BOLT[1] + CH_CLR], [30.0, BOLT[1] + CH_CLR], [30.0, RIB_T1]], BOLT[4] - CH_CLR, BOLT[5] + CH_CLR);
opTransform(context, W + "sh", { "bodies" : solids(context, W), "transform" : shearS() });
stage(context, "latch: tools: W sheared");
const C2W = id + "c2w";
{
const uc = c2EdgeU() - 0.05;
const ra = CAP2[2] + TRIM[4];
if (lugsOut()) for (var k = 0; k < 2; k += 1)
{
c2Prism(context, C2W + ("st" ~ k), 60.0, 60.0, 99.0, -30.0, TRIM[1]);
opBoolean(context, C2W + ("stx" ~ k), { "tools" : solids(context, C2W + ("st" ~ k)), "targets" : solids(context, W + ("lp" ~ k)), "operationType" : BooleanOperationType.SUBTRACTION });
if (size(evaluateQuery(context, solids(context, W + ("lp" ~ k)))) != 1) throw regenError("C2: chimney " ~ k ~ " is not one solid under the ring seat");
}
tipBox(context, C2W + "lz", -30.0, 40.0, LOWZ[0], PLATE_T1 + 1.0, 180.0, LOWZ[1]);
opTransform(context, C2W + "lzs", { "bodies" : solids(context, C2W + "lz"), "transform" : shearS() });
opBoolean(context, C2W + "lzx", { "tools" : c2Prism(context, C2W + "lzc", ra, CAP2[3], 99.0, -30.0, 40.0), "targets" : solids(context, C2W + "lz"), "operationType" : BooleanOperationType.SUBTRACTION });
const nwl = size(evaluateQuery(context, solids(context, W + "wl")));
opBoolean(context, C2W + "lzw", { "tools" : solids(context, C2W + "lz"), "targets" : solids(context, W + "wl"), "operationType" : BooleanOperationType.SUBTRACTION });
if (size(evaluateQuery(context, solids(context, W + "wl"))) != nwl) throw regenError("C2: the low zone split the well tool");
c2Prism(context, C2W + "rc", ra + TRIM[0] + TRIM[3], CAP2[3], uc + TRIM[3], -5.0, TRIM[1]);
for (var k = 0; k < 2; k += 1)
{
const sg = k == 0 ? 1 : -1;  const vi = RHOOK[0] - RHOOK[5];  const vo = RHOOK[0] + RHOOK[1] + RHOOK[6];  const vh = RHOOK[0] + RHOOK[1] + RHOOK[3] + RHOOK[6];
const sb = RHOOK[4] + RHOOK[3] + 0.5 + 0.3;
c2Rect(context, C2W + ("hs" ~ k), -RHOOK[2] - RHOOK[6], RHOOK[2] + RHOOK[6], min(sg * vi, sg * vo), max(sg * vi, sg * vo), TRIM[1] - 0.01, sb);
c2Rect(context, C2W + ("hr" ~ k), -RHOOK[2] - RHOOK[6], RHOOK[2] + RHOOK[6], min(sg * (vo - 0.01), sg * vh), max(sg * (vo - 0.01), sg * vh), RHOOK[4] - 0.05, sb);
}
const rs0 = ra + TELL2[4];  const ha = TELL2[0] / rs0;
c2Sector(context, C2W + "tw", ra - 0.3, rs0 + 0.01, ha, TELL2[1], TELL2_INS);
c2Sector(context, C2W + "tp", rs0 - 0.01, rs0 + TELL2[3] + 0.15, ha + 0.02, TELL2[1] - TELL2[5] - 0.15, TELL2_INS);
for (var k = 0; k < 2; k += 1)
{
const sg = k == 0 ? -1 : 1;  const rm = rs0 + TELL2[3] / 2;
opSphere(context, C2W + ("td" ~ k), { "center" : c2SectorPt(rm, sg * (ha - (TELL_SNAP[0] - TELL_SNAP[1]) / rm), TELL2[1] - 1.5) * millimeter, "radius" : (TELL_SNAP[0] + 0.05) * millimeter });
}
}
if (JOG > 0)
{
const JR = id + "jr";
tzPolyPrism(context, JR, jogPoly(z1, z1 + 0.3), -3.0, 30.0);
opTransform(context, JR + "sh", { "bodies" : solids(context, JR), "transform" : shearS() });
const nw = size(evaluateQuery(context, solids(context, W + "wl")));
opBoolean(context, JR + "x", { "tools" : solids(context, JR), "targets" : solids(context, W + "wl"), "operationType" : BooleanOperationType.SUBTRACTION });
if (size(evaluateQuery(context, solids(context, W + "wl"))) != nw) throw regenError("latch: the jog rib split the well tool");
}
stage(context, "latch: tools: web slots");
const WT = id + "wt";
if (size(WEBS) == 3)
{
const i2 = size(WEBS) - 1;
if (PLATE)
{
tzPolyPrism(context, WT + "s0", [[RIB_T0 - 0.1, z0], [CAP_T1 + BTN_CLR, z0], [RIB_T1 + 0.1, BOLT[4] - CH_CLR], [RIB_T1 + 0.1, WEBS[0][1] + WEB_CLR], [RIB_T0 - 0.1, WEBS[0][1] + WEB_CLR]], WEB_FLOOR, 30.0);
tzPolyPrism(context, WT + "s2", [[RIB_T0 - 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, BOLT[5] + CH_CLR], [CAP_T1 + BTN_CLR, z1], [RIB_T0 - 0.1, z1]], WEB_FLOOR, 30.0);
}
else
{
tzPolyPrism(context, WT + "s0", [[RIB_T0 - 0.1, z0], [RIB_T1 + 0.1, BOLT[4] - CH_CLR], [RIB_T1 + 0.1, WEBS[0][1] + WEB_CLR], [RIB_T0 - 0.1, WEBS[0][1] + WEB_CLR]], WEB_FLOOR, 30.0);
tzPolyPrism(context, WT + "s2", [[RIB_T0 - 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, BOLT[5] + CH_CLR], [RIB_T0 - 0.1, z1]], WEB_FLOOR, 30.0);
}
opTransform(context, WT + "sh", { "bodies" : solids(context, WT), "transform" : shearS() });
}
stage(context, "latch: tools: flag channel");
const TC = id + "tfc";
if (TF_ON)
{
const h0 = TF_WIN[1] + TF_G;  const h1 = h0 + TF_L;
tipBox(context, TC + "ch", h0 - STROKE - TF_C, h1 + TF_C, TF_T[0], TF_ST + TF_C, TF_FOOT + 1.0, TF_HZ[0] - 0.19);
tipBox(context, TC + "cv", h0 - STROKE - TF_C, h1 + TF_C, TF_T[0], TF_T[1], TF_HZ[0] - 0.2, TF_HZ[1] + 0.3);
tzPolyPrism(context, TC + "wn", [[TF_T[0], TF_HZ[1] + 0.29], [TF_T[1], TF_HZ[1] + 0.29], [TF_T[1], 320.0], [TF_T[0] - (320.0 - TF_HZ[1] - 0.29) * tan(TF_CH * degree), 320.0]], TF_WIN[0], TF_WIN[1]);
opTransform(context, TC + "sh", { "bodies" : solids(context, TC), "transform" : shearS() });
}
stage(context, "latch: carrier cuts");
opBoolean(context, id + "wc", { "tools" : qUnion([solids(context, W), qBodyType(qCreatedBy(WT, EntityType.BODY), BodyType.SOLID), solids(context, C2W)]), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
const SE = id + "se";
cylAx(context, SE + "b", Q(bspSeat(BSP_Z[0]) - 0.3, BSP_T, BSP_Z[0]), Q(BSP_PIN[1], BSP_T, BSP_Z[0]), BSP_PIN[0]);
cylAx(context, SE + "g", Q(bspSeat(BSP_Z[1]) - 0.3, BSP_T, BSP_Z[1]), Q(BSP_PIN[1], BSP_T, BSP_Z[1]), BSP_PIN[0]);
cylAx(context, SE + "p", Q(chFloor(BSPR[0]) - 0.3, BSPR[0], BSPR[1]), Q(BPOST[1], BSPR[0], BSPR[1]), BPOST[0]);
opTransform(context, SE + "sh", { "bodies" : qUnion([solids(context, SE + "b"), solids(context, SE + "g"), solids(context, SE + "p")]), "transform" : shearS() });
opBoolean(context, SE + "u", { "tools" : qUnion([body, solids(context, SE + "b"), solids(context, SE + "g"), solids(context, SE + "p")]), "operationType" : BooleanOperationType.UNION });
{
var rf = [];
for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
{
var q = [0, 0, 0];  var cv = false;  var l = 99;
try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);  l = evLength(context, { "entities" : e }) / millimeter; } catch (err) { guardFail(context, "rib-front pre-pass scan" ~ " " ~ toString(err), e); }
if (!cv || abs(q[1] - RIB_T0) > 0.35 || l > 4.0 || q[0] < skinD(q[1], q[2]) - 3.5 || q[2] < z0 - 1.5 || q[2] > z1 + 1.5) continue;
if (c2InRing(QS(q[0], q[1], q[2]), 0.4)) continue;
rf = append(rf, e);
}
var nOk = 0;  var k = 0;
for (var e in rf)
{
k += 1;
if (size(evaluateQuery(context, e)) == 0) continue;
if (attempt(context, id + ("rf" ~ k), function(sid) { opFillet(context, sid + "f", { "entities" : e, "radius" : 1.5 * millimeter, "tangentPropagation" : true }); })) nOk += 1;
}
setVariable(context, "gbgRibFront", "rib-front pre-pass R1.5 on " ~ nOk ~ " of " ~ size(rf));
}
stage(context, "latch: opening rim");
var rim = [];
for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
{
var q = [0, 0, 0];  var cv = false;
try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "opening-rim edge scan" ~ " " ~ toString(err), e); }
if (!cv) continue;
if (c2InRing(QS(q[0], q[1], q[2]), 0.4)) continue;
if (q[0] > skinD(q[1], q[2]) - 0.6 && q[1] > BTN_T[0] - 2.0 && q[1] < BOLT[0] && q[2] > z0 - 1.5 && q[2] < z1 + 1.5) rim = append(rim, e);
}
var skRim1 = "";  try silent { skRim1 = getVariable(context, "gbgSkipped"); }
const rimR = size(rim) > 0 ? roundEdgesR(context, id + "rim", rim, "button opening rim", 1, [1.5, 1.0]) : 0;
setVariable(context, "gbgSkipped", skRim1);
if (size(rim) == 0) warn(context, "button opening rim: no edges found");
{
var rim2 = [];
for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
{
var q = [0, 0, 0];  var cv = false;
try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "opening-rim pass 2 scan" ~ " " ~ toString(err), e); }
if (cv && c2InRing(QS(q[0], q[1], q[2]), 0.4)) continue;
if (!cv || !((q[0] > skinD(q[1], q[2]) - 1.6 || (q[0] > skinD(q[1], q[2]) - 3.5 && q[1] < BTN_T[0] + 1.5)) && q[1] > BTN_T[0] - 2.0 && q[1] < BOLT[0] && q[2] > z0 - 1.5 && q[2] < z1 + 1.5)) continue;
var a = -1;  try { a = edgeDihedral(context, e); } catch (err) { guardFail(context, "dihedral (opening-rim pass 2)" ~ " " ~ toString(err), e); }
if (a < 0 || a >= 10) rim2 = append(rim2, e);
}
if (size(rim2) > 0) roundEdgesR(context, id + "rim2", rim2, "button opening rim pass 2", 1, RIM_REAR_RS);
stage(context, "latch: opening rim pass 2: " ~ size(rim2) ~ " edges");
}
stage(context, "latch: flag channel cut (after the rim)");
if (TF_ON) opBoolean(context, id + "tcx", { "tools" : solids(context, TC), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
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
stage(context, "latch: button");
const B = id + "bt";
const bp = [[30.0, BTN_T[0]], [WELL_FLOOR_F + STROKE, BTN_T[0]], [WELL_FLOOR_F + STROKE, RIB2[0] - FIN_CLR], [BAR_D[0], RIB2[0] - FIN_CLR], [BAR_D[0], PLATE_T1], [30.0, PLATE_T1]];
dtPrism(context, B + "sk", bp, min(BTN_Z[0], STAD[1] - STAD[3] / 2 - STAD[2]) - 0.5, max(BTN_Z[1], STAD[1] + STAD[3] / 2 + STAD[2]) + 0.5);
tzStadium(context, B + "st", 0, -12.0, 32.0);
intersectInto(context, B + "sti", solids(context, B + "sk"), qCreatedBy(B + "st" + "ex", EntityType.BODY));
for (var i = 0; i < size(WEBS); i += 1) tipBox(context, B + ("wb" ~ i), WEB_FLOOR + STROKE + 0.2, PATCH_D + 1.0, PLATE_T1 - 0.65, WEB_T[1], WEBS[i][0], WEBS[i][1]);
if (PLATE) tipBox(context, B + "pl", PATCH_D - CAP_TH, 30.0, BTN_T[1] - 0.5, CAP_T1, BTN_Z[0], BTN_Z[1]);
tipBox(context, B + "tb", TIP[2], BAR_D[1], TIP[0], TIP[1], BTN_Z[0], BTN_Z[1]);
tipBox(context, B + "tp", BAR_D[0], TIP[2] + 0.01, TIP[0], JAW[0], BTN_Z[0], BTN_Z[1]);
tipBox(context, B + "tj", BAR_D[0], JAW[1], JAW[0] - 0.01, TIP[1], BTN_Z[0], BTN_Z[1]);
opTransform(context, B + "sh", { "bodies" : solids(context, B), "transform" : shearS() });
const bq = solids(context, B);
opBoolean(context, B + "u", { "tools" : bq, "operationType" : BooleanOperationType.UNION });
const button = one(context, bq, "button");
intersectInto(context, B + "top", button, copyOf(context, B + "ec", env));
{
const C2B = id + "c2b";
tipBox(context, C2B + "lz", -30.0, 40.0, LOWZ[0] - BTN_CLR, PLATE_T1 + 1.0, 180.0, LOWZ[1] + BTN_CLR);
opTransform(context, C2B + "lzs", { "bodies" : solids(context, C2B + "lz"), "transform" : shearS() });
opBoolean(context, C2B + "lzx", { "tools" : c2Prism(context, C2B + "lzc", CAP2[2], CAP2[3], 99.0, -30.0, 40.0), "targets" : solids(context, C2B + "lz"), "operationType" : BooleanOperationType.SUBTRACTION });
c2Prism(context, C2B + "rz", CAP2[2] + TRIM[4] + TRIM[0] + TRIM[3], CAP2[3], c2EdgeU() - 0.05 + TRIM[3], -10.0, TRIM[1] + C2_FREE);
opBoolean(context, C2B + "x", { "tools" : qUnion([solids(context, C2B + "lz"), solids(context, C2B + "rz")]), "targets" : button, "operationType" : BooleanOperationType.SUBTRACTION });
if (size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) != 1) throw regenError("C2: the low / ring-zone cut left the button in " ~ size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) ~ " pieces");
const cap = c2Cap(context, C2B + "cap", TRIM[1] + C2_FREE + 2.0);
opBoolean(context, C2B + "u", { "tools" : qUnion([button, cap]), "operationType" : BooleanOperationType.UNION });
if (size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) != 1) throw regenError("C2: the cap did not join the plate");
}
{
const LG = id + "lg";
for (var k = 0; k < 2; k += 1)
{
const z = BSP_Z[k];  const top = bspSeat(z) + BSP_INST + LUG_ROOF;  const hw = BSP_BORE + LUG_WALL;
if (lugsOut()) tipBox(context, LG + ("l" ~ k), WELL_FLOOR_F + STROKE, top, LUG_T[0], LUG_T1, z - hw, z + hw);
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
const BC = id + "bc";
for (var k = 0; k < 2; k += 1)
{
const z = BSP_Z[k];  const tp = bspSeat(z) + BSP_INST;
tdHole(context, BC + ("sb" ~ k), Q(WELL_FLOOR_F + STROKE - 1.0, BSP_T, z), Q(tp - SPR_GRIP[1], BSP_T, z), BSP_BORE, vector(0, 0, -1));
tdHole(context, BC + ("sg" ~ k), Q(tp - SPR_GRIP[1] - 0.1, BSP_T, z), Q(tp, BSP_T, z), SPR_GRIP[0], vector(0, 0, -1));
}
opTransform(context, BC + "sh", { "bodies" : solids(context, BC), "transform" : shearS() });
opBoolean(context, BC + "x", { "tools" : solids(context, BC), "targets" : button, "operationType" : BooleanOperationType.SUBTRACTION });
const btn = one(context, button, "button");
const TK = id + "tfk";
if (TF_ON)
{
const h0 = TF_WIN[1] + TF_G;  const h1 = h0 + TF_L;  const tc = (TF_T[0] + TF_C + TF_ST) / 2;
tipBox(context, TK + "s", h0 - 0.1, h1 + 0.1, TF_T[0] + TF_C - 0.1, TF_ST + 0.1, TF_FOOT - 0.1, BTN_Z[1] + 1.0);
opTransform(context, TK + "sh", { "bodies" : solids(context, TK), "transform" : shearS() });
fSphereS(context, TK + "d0", Q(h0 - TF_SNAP[1] + TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0] + 0.05);
fSphereS(context, TK + "d1", Q(h1 + TF_SNAP[1] - TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0] + 0.05);
opBoolean(context, TK + "x", { "tools" : solids(context, TK), "targets" : btn, "operationType" : BooleanOperationType.SUBTRACTION });
}
var cpe = [];
for (var e in evaluateQuery(context, qOwnedByBody(btn, EntityType.EDGE)))
{
var q = [0, 0, 0];  var cv = false;
try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "cap-edge scan" ~ " " ~ toString(err), e); }
if (!cv) continue;
if (c2InRing(QS(q[0], q[1], q[2]), 0.4)) continue;
if ((q[0] > skinD(q[1], q[2]) - 1.5 || (q[0] > skinD(q[1], q[2]) - 3.5 && q[1] < BTN_T[0] + 1.5)) && q[1] < WEB_T[1] + 0.1) cpe = append(cpe, e);
}
const cpR = size(cpe) > 0 ? roundEdgesR(context, id + "cpr", cpe, "button cap edge", 1, [1.5, 1.0]) : 0;
stage(context, "latch: bolt");
const BL = id + "bl";
const dRear = BOLT[3] - (BOLT[1] - BOLT[0] - 1.5) * tan(LEAD * degree);
const bRise = chT(BOLT[2] - STROKE - 0.2);
const bF = max(BOLT[2], chFloor(BOLT[0]) + STROKE + 0.2);
const bUnder = bRise > BOLT[0] + 0.05 ? [[BOLT[2], bRise]] : [];
dtPrism(context, BL + "b", concatenateArrays([[[bF, BOLT[0]], [BOLT[3], BOLT[0]], [BOLT[3], BOLT[0] + 1.5], [dRear, BOLT[1]], [chFloor(BOLT[1]) + STROKE + 0.2, BOLT[1]]], bUnder]), BOLT[4], BOLT[5]);
tipBox(context, BL + "f", FOOT[2], FOOT[1], FOOT[0], BOLT[0] + 0.01, BOLT[4], BOLT[5]);
opTransform(context, BL + "sh", { "bodies" : solids(context, BL), "transform" : shearS() });
const blq = solids(context, BL);
opBoolean(context, BL + "u", { "tools" : blq, "operationType" : BooleanOperationType.UNION });
const bolt = one(context, blq, "bolt");
tdHole(context, BL + "sb", Q(BOLT[2] - 1.0, BSPR[0], BSPR[1]), Q(BSPR[2] - SPR_GRIP[1], BSPR[0], BSPR[1]), SPR_BORE, vector(0, 0, 1));
tdHole(context, BL + "sg", Q(BSPR[2] - SPR_GRIP[1] - 0.1, BSPR[0], BSPR[1]), Q(BSPR[2], BSPR[0], BSPR[1]), SPR_GRIP[0], vector(0, 0, 1));
opTransform(context, BL + "sbs", { "bodies" : qUnion([solids(context, BL + "sb"), solids(context, BL + "sg")]), "transform" : shearS() });
opBoolean(context, BL + "sbx", { "tools" : qUnion([solids(context, BL + "sb"), solids(context, BL + "sg")]), "targets" : bolt, "operationType" : BooleanOperationType.SUBTRACTION });
var be = [];
for (var e in evaluateQuery(context, qOwnedByBody(bolt, EntityType.EDGE)))
{
var q = [0, 0, 0];  var cv = false;
try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "bolt-tip edge scan" ~ " " ~ toString(err), e); }
if (!cv) continue;
if (q[0] > XD[1] + 0.5) be = append(be, e);
}
const bR = size(be) > 0 ? roundEdgesR(context, BL + "r", be, "bolt tip edges", 1, [1.5, 1.0]) : 0;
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
const TFG = id + "tfg";
if (TF_ON)
{
const h0 = TF_WIN[1] + TF_G;  const h1 = h0 + TF_L;  const tc = (TF_T[0] + TF_C + TF_ST) / 2;
tipBox(context, TFG + "h", h0, h1, TF_T[0] + TF_C, TF_T[1] - TF_C, TF_HZ[0], TF_HZ[1]);
tipBox(context, TFG + "s", h0, h1, TF_T[0] + TF_C, TF_ST, TF_FOOT, TF_HZ[0] + 0.01);
opTransform(context, TFG + "sh", { "bodies" : solids(context, TFG), "transform" : shearS() });
fSphereS(context, TFG + "b0", Q(h0 - TF_SNAP[1] + TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0]);
fSphereS(context, TFG + "b1", Q(h1 + TF_SNAP[1] - TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0]);
opBoolean(context, TFG + "u", { "tools" : solids(context, TFG), "operationType" : BooleanOperationType.UNION });
}
const flag = TF_ON ? one(context, solids(context, TFG), "tell flag") : qNothing();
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
const SP = id + "sp";
cylAx(context, SP + "b", Q(chFloor(BSPR[0]), BSPR[0], BSPR[1]), Q(BSPR[2], BSPR[0], BSPR[1]), SPR_B[0] / 2);
cylAx(context, SP + "bi", Q(chFloor(BSPR[0]) - 1, BSPR[0], BSPR[1]), Q(BSPR[2] + 1, BSPR[0], BSPR[1]), SPR_ID / 2);
cylAx(context, SP + "c", Q(bspSeat(BSP_Z[0]), BSP_T, BSP_Z[0]), Q(bspSeat(BSP_Z[0]) + BSP_INST, BSP_T, BSP_Z[0]), SPR_B[0] / 2);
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
export function colStations(zs is number) returns array
{
var cs = [{ "t" : COL_NOSE_T0, "cs" : colHold() }];
for (var t in COL_HOLD_TS) cs = append(cs, { "t" : t, "cs" : colHold() });
for (var t in COL_OUT_T) cs = append(cs, { "t" : t, "cs" : COL_OUT });
return cs;
}
export function colNoseCutter(context is Context, id is Id, zs is number) returns Query
{
const tf = zs < 0 ? COL_FRONT_T[1] : COL_FRONT_T[0];
var z0 = 1e9;  var z1 = -1e9;  for (var p in COL_OUT) { z0 = min(z0, p[1]);  z1 = max(z1, p[1]); }
const zb = z0 - COL_NOSE_UP;  const zt = z1 + COL_NOSE_UP;  const R = COL_NOSE_R;  const tr = COL_NOSE_TR;  const k = R * (1 - sqrt(0.5));
if (tf + R >= tr - 1 || zt - R <= zb + R) throw regenError("collar nose cutter: COL_FRONT_T " ~ tf ~ " / COL_NOSE_R " ~ R ~ " do not fit");
const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(Q(-60.0, 0, 0) * millimeter, dirD(), dirT()) });
const pa = [[-90.0, zb - 40.0], [-90.0, zt + 40.0], [tr, zt + 40.0], [tr, zt], [tf + R, zt]];
for (var i = 0; i + 1 < size(pa); i += 1)
skLineSegment(sk, "l" ~ i, { "start" : vector(pa[i][0], pa[i][1]) * millimeter, "end" : vector(pa[i + 1][0], pa[i + 1][1]) * millimeter });
skArc(sk, "at", { "start" : vector(tf + R, zt) * millimeter, "mid" : vector(tf + k, zt - k) * millimeter, "end" : vector(tf, zt - R) * millimeter });
skLineSegment(sk, "lf", { "start" : vector(tf, zt - R) * millimeter, "end" : vector(tf, zb + R) * millimeter });
skArc(sk, "ab", { "start" : vector(tf, zb + R) * millimeter, "mid" : vector(tf + k, zb + k) * millimeter, "end" : vector(tf + R, zb) * millimeter });
const pb = [[tf + R, zb], [tr, zb], [tr, zb - 40.0], [-90.0, zb - 40.0]];
for (var i = 0; i + 1 < size(pb); i += 1)
skLineSegment(sk, "m" ~ i, { "start" : vector(pb[i][0], pb[i][1]) * millimeter, "end" : vector(pb[i + 1][0], pb[i + 1][1]) * millimeter });
skSolve(sk);
opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : dirD(), "endBound" : BoundingType.BLIND, "endDepth" : 120.0 * millimeter });
opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
const q = solids(context, id);
if (size(evaluateQuery(context, q)) != 1) throw regenError("collar nose cutter: " ~ size(evaluateQuery(context, q)) ~ " solids (expected 1)");
return q;
}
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
export function rpolyPts(cs is array, n is number) returns array
{
const m = size(cs);
var segs = [];
var t1s = [];  var t2s = [];  var cen = [];  var rad = [];  var ang = [];
for (var i = 0; i < m; i += 1)
{
const p = vector(cs[i][0], cs[i][1]);  const pa = vector(cs[(i + m - 1) % m][0], cs[(i + m - 1) % m][1]);  const pb = vector(cs[(i + 1) % m][0], cs[(i + 1) % m][1]);
const u1 = normalize(pa - p);  const u2 = normalize(pb - p);
const th = acos(max(-1, min(1, dot(u1, u2)))) / 2;
const r = cs[i][2];  const L = r / tan(th);
t1s = append(t1s, p + u1 * L);  t2s = append(t2s, p + u2 * L);
const cc = p + normalize(u1 + u2) * (r / sin(th));  cen = append(cen, cc);  rad = append(rad, r);
const a0 = atan2((p + u1 * L - cc)[1], (p + u1 * L - cc)[0]);  var a1 = atan2((p + u2 * L - cc)[1], (p + u2 * L - cc)[0]);
var da = (a1 - a0) / radian;  while (da < 0) da += 2 * PI;  while (da > 2 * PI) da -= 2 * PI;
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
export function overlapInfo(context is Context, id is Id, a is Query, b is Query) returns string
{
var out = "";
startFeature(context, id);
try silent
{
opPattern(context, id + "a", { "entities" : a, "transforms" : [identityTransform()], "instanceNames" : ["a"] });
opPattern(context, id + "b", { "entities" : b, "transforms" : [identityTransform()], "instanceNames" : ["b"] });
opBoolean(context, id + "i", { "tools" : qUnion([qCreatedBy(id + "a", EntityType.BODY), qCreatedBy(id + "b", EntityType.BODY)]), "operationType" : BooleanOperationType.INTERSECTION });
const r = qBodyType(qUnion([qCreatedBy(id + "a", EntityType.BODY), qCreatedBy(id + "b", EntityType.BODY)]), BodyType.SOLID);
for (var c in evaluateQuery(context, r))
{
const bb = evBox3d(context, { "topology" : c });
const lo = toS(bb.minCorner / millimeter);  const hi = toS(bb.maxCorner / millimeter);
out = out ~ "[" ~ roundToPrecision(evVolume(context, { "entities" : c }) / millimeter ^ 3, 2) ~ " mm3 at d' " ~ r1(min(lo[0], hi[0])) ~ ".." ~ r1(max(lo[0], hi[0])) ~ " t' " ~ r1(min(lo[1], hi[1])) ~ ".." ~ r1(max(lo[1], hi[1])) ~ " z " ~ r1(lo[2]) ~ ".." ~ r1(hi[2]) ~ "]";
}
}
abortFeature(context, id);
return out;
}
export function clashes(context is Context, id is Id, names is array, kit is array, others is array, detail is boolean) returns string
{
var msg = "";
for (var i = 0; i < size(kit); i += 1)
for (var j = i + 1; j < size(kit); j += 1)
{
var hit = false;
for (var cc in evCollision(context, { "tools" : kit[i], "targets" : kit[j] })) if (cc["type"] == ClashType.INTERFERE) hit = true;
if (hit) msg = msg ~ names[i] ~ " x " ~ names[j] ~ (detail ? " " ~ overlapInfo(context, id + ("ok" ~ i ~ "_" ~ j), kit[i], kit[j]) : "") ~ ", ";
}
if (size(others) > 0)
for (var i = 0; i < size(kit); i += 1)
{
for (var cc in evCollision(context, { "tools" : kit[i], "targets" : qUnion(others) }))
if (cc["type"] == ClashType.INTERFERE)
{
msg = msg ~ names[i] ~ " x chair " ~ (detail ? overlapInfo(context, id + ("ov" ~ i), kit[i], cc["targetBody"]) : "") ~ ", ";
break;
}
}
return msg;
}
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
const tCut = T_FRONT - 0.3;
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
const cbx = [-40.0, 30.0, -44.0, tCut + 1.0, 165.0, COL_Z1];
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
var xm = -1;  try silent { xm = evBox3d(context, { "topology" : body }).maxCorner[0] / millimeter; }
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
o = o ~ "\n   LATCHED clash trim/car " ~ clash(context, lt.trim, car) ~ " trim/btn " ~ clash(context, lt.trim, lt.button) ~ " btn/car " ~ clash(context, lt.button, car)
~ " tell/car " ~ clash(context, lt.tell, car) ~ " tell/btn " ~ clash(context, lt.tell, lt.button) ~ " bolt/car " ~ clash(context, lt.bolt, car) ~ " trim/tell " ~ clash(context, lt.trim, lt.tell);
o = o ~ "\n   IX trim/btn" ~ ixS(context, id + "ix1", lt.trim, lt.button) ~ "\n   IX tell/car" ~ ixS(context, id + "ix2", lt.tell, car);
{
const b9 = moved(context, id + "p89", lt.button, -D * STROKE);
o = o ~ "\n   IX pressed 8.9 btn/car" ~ ixS(context, id + "ix3", b9, car);
opDeleteBodies(context, id + "p89d", { "entities" : b9 });
}
for (var u in [REL, STROKE - 0.05, STROKE])
{
const b = moved(context, id + ("pr" ~ round(u * 100)), lt.button, -D * u);
o = o ~ "\n   PRESSED " ~ u ~ " btn/car " ~ clash(context, b, car) ~ " btn/trim " ~ clash(context, b, lt.trim) ~ " btn/tell " ~ clash(context, b, lt.tell);
opDeleteBodies(context, id + ("prd" ~ round(u * 100)), { "entities" : b });
}
{
const b1 = moved(context, id + "up1", lt.button, D * (C2_FREE + 0.05));  const b0 = moved(context, id + "up0", lt.button, D * (C2_FREE - 0.05));
o = o ~ "\n   UPSTOP +" ~ (C2_FREE + 0.05) ~ " btn/trim " ~ clash(context, b1, lt.trim) ~ " (want T) | +" ~ (C2_FREE - 0.05) ~ " " ~ clash(context, b0, lt.trim) ~ " (want F) btn/car " ~ clash(context, b0, car);
opDeleteBodies(context, id + "upd", { "entities" : qUnion([b1, b0]) });
}
{
var w = "";  const bp = moved(context, id + "dib", lt.button, -D * REL);
for (var u = 15.0; u >= 0.99; u -= 1.0)
{
const r = moved(context, id + ("di" ~ round(u)), lt.trim, D * u);
w = w ~ " u" ~ u ~ ":" ~ (clash(context, r, car) ? "C" : "") ~ (clash(context, r, lt.button) ? "B" : "") ~ (clash(context, r, bp) ? "P" : "") ~ (clash(context, r, lt.tell) ? "T" : "");
if (u == 4.0) w = w ~ " IXcar@4" ~ ixS(context, id + "ix4", r, car);
opDeleteBodies(context, id + ("did" ~ round(u)), { "entities" : r });
}
const rc = moved(context, id + "dic", lt.trim, c2U() * 0.7);
o = o ~ "\n   RING DROP-IN per u (C car / B btn / P pressed btn / T tell; want only C from the snap hooks) [" ~ w ~ " ] | CTL ring +0.7 u: ring/btn " ~ clash(context, rc, lt.button) ~ " (want T)";
opDeleteBodies(context, id + "did", { "entities" : qUnion([rc, bp]) });
}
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
var rfp = "";  try silent { rfp = getVariable(context, "gbgRibFront"); }
return o ~ "\n   " ~ rfp ~ "\n   lowR [" ~ low ~ "]\n   skipped [" ~ sk ~ "]\n   collar: " ~ cs;
}
annotation { "Feature Type Name" : "GbG stub l59b" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
{
const cases = [ { "nm" : "L-LO", "zs" : 1, "drop" : 44.0 } ];
for (var k = 0; k < size(cases); k += 1)
{
if (definition.caseN >= 0 && definition.caseN != k) continue;
const c = cases[k];
setVariable(context, "gbgLowR", "");  setVariable(context, "gbgSkipped", "");  setVariable(context, "gbgSeams", "");  setVariable(context, "gbgRibFront", "-");
var res = "";
try { res = stubC2(context, id + ("c" ~ k), c.zs, c.drop); }
catch (e) { res = "THROW " ~ toString(e) ~ " stage " ~ stageOf(context); }
println("CASE " ~ c.nm ~ " -> " ~ res);
}
}, { "caseN" : -1 });
