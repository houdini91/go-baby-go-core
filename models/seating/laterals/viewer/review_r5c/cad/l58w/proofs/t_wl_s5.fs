FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
export const P0 = [131.3, 80.7];  export const AXH = [0.79577626, 0.60559074];  export const TH = [-0.6083053, 0.79370313];
export const D_SHIFT = 2.0;
export const Z0 = 227.8;  export const SHEAR = [0.8 / 32.9, 2.7 / 32.9];  export const ZREF = 244.25;
export const LD = 0.0565;  export const LT = 0.069;  export const ZC = 227.0;
export const T_FRONT = -14.27;
export const XD = [2.5, 19.5];  export const XZ = [210.0, 300.0];  export const XT_END = 10.0;
export const XDC = 11.0;  export const XA = 8.5;  export const XZC = 255.0;
export const XCLR = 0.35;  export const LIPC = 0.25;  export const WEDGE = 1.5;  export const WEDGE_L = 6.0;
export const BOLT = [-2.0, 8.8, 12.9, 27.85, 230.5, 257.5];
export const POCKET = [0.2, 0.5, 0.0, 0.25];
export const SOCK_T0 = -30.0;  export const ROOF_T0 = 6.0;  export const ROOF_RAMP = 3.0;  export const ROOF_RR = 2.0;  export const ROOF_ANG = 46.0;
export function v3(x, y, z) returns Vector { return vector(x, y, z) * millimeter; }
export function r1(x) returns number { return roundToPrecision(x, 1); }
export function solids(context is Context, of is Id) returns Query { return qBodyType(qCreatedBy(of, EntityType.BODY), BodyType.SOLID); }
export function oneBody(context is Context, of is Id, what is string) returns Query
{
 const b = evaluateQuery(context, solids(context, of));
 if (size(b) != 1) throw regenError(what ~ ": expected 1 solid, found " ~ size(b));
 return b[0];
}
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
export function attemptE(context is Context, id is Id, fn is function, why is box) returns boolean
{
 var ok = false;
 startFeature(context, id);
 try { fn(id); const fe = getFeatureError(context, id); ok = fe == undefined; if (!ok) why[] = toString(fe); }
 catch (e) { why[] = toString(e); }
 if (ok) { endFeature(context, id); return true; }
 abortFeature(context, id);
 return false;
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
export function QS(d is number, t is number, z is number) returns Vector { return Q(d + LD * (z - ZC), t + LT * (z - ZC), z); }
export function toS(p is Vector) returns array
{
 const bx = P0[0] + D_SHIFT * AXH[0] + (ZREF - Z0) * SHEAR[0];  const by = P0[1] + D_SHIFT * AXH[1] + (ZREF - Z0) * SHEAR[1];
 const rx = p[0] - bx;  const ry = p[1] - by;
 const det = AXH[0] * TH[1] - TH[0] * AXH[1];
 const d = (rx * TH[1] - TH[0] * ry) / det;  const t = (AXH[0] * ry - rx * AXH[1]) / det;
 return [d - LD * (p[2] - ZC), t - LT * (p[2] - ZC), p[2]];
}
export function mirX() returns Transform { return mirrorAcross(plane(v3(0, 0, 0), vector(1, 0, 0))); }
export function tipBox(context is Context, id is Id, d0, d1, t0, t1, z0, z1)
{
 fCuboid(context, id + "b", { "corner1" : v3(0, 0, 0), "corner2" : v3(d1 - d0, t1 - t0, z1 - z0) });
 const o = Q(d0, t0, z0);
 const xf = transform(v3(o[0], o[1], o[2])) * toWorld(coordSystem(vector(0, 0, 0) * meter, dirD(), vector(0, 0, 1)));
 opTransform(context, id + "x", { "bodies" : qCreatedBy(id + "b", EntityType.BODY), "transform" : xf });
}
export function tzS() returns Vector { return leanV() + vector(0, 0, 1); }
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
export function convexOnly(context is Context, edges is array) returns array
{
 var out = [];
 for (var e in edges) { var cv = EdgeConvexityType.CONVEX;  try silent { cv = evEdgeConvexity(context, { "edge" : e }); }  if (cv != EdgeConvexityType.CONCAVE) out = append(out, e); }
 return out;
}
export const PLUG_T0 = T_FRONT - 8.0;
export const SF_ON = true;  export const SF_R = 3.4;  export const SF_D = 0.3;
export const SF_RO = 4.7;  export const SF_H3 = 2.5;
export const PIN_T = 5.0;  export const PIN_Z = [222.0, 266.0];  export const CSK_R2 = 3.0;  export const CSK_H = 1.3;  export const PIN_LEN = 20.0;  export const NUT_T = 2.4;
export const PIN_BR = 1.7;  export const PIN_NUT_AF = 5.5;  export const PIN_HEAD_R = 2.95;  export const PIN_HEAD_K = 1.65;  export const PIN_SHANK_R = 1.5;
export function pinAxis(sx is number) returns Vector
{
 const wn = normalize(cross(dirT(), tzS()));
 const n = wn[0] * AXH[0] + wn[1] * AXH[1] < 0 ? -wn : wn;
 return normalize(vector(sx * n[0], n[1], n[2]));
}
export function pinHolesR(context is Context, id is Id, wing is Query, sx is number, roundRims is boolean) returns array
{
 var allRims = [];
 var tools = [];
 var info = "";
 var sfs = [];
 var meas = [];
 for (var i = 0; i < 2; i += 1)
 {
 const z = PIN_Z[i];
 const ax = pinAxis(sx);
 const cS = QS(XD[1] + XCLR, PIN_T, z);
 const cw = vector(sx * cS[0], cS[1], cS[2]);
 const h = evRaycast(context, { "entities" : wing, "ray" : line((cw + ax * 40) * millimeter, -ax) });
 if (size(h) == 0) throw regenError("Side Pad Wing X: no outer face at the pin z " ~ z);
 const so = 40 - h[0].distance / millimeter;
 const up = normalize(cross(ax, vector(0, 0, 1)));  const vv = cross(ax, up);
 var smin = so;  var smax = so;
 for (var k = 0; k < 12; k += 1)
 {
 const a = k * PI / 6 * radian;
 const off = (up * cos(a) + vv * sin(a)) * (SF_R + 0.4);
 const hk = evRaycast(context, { "entities" : wing, "ray" : line((cw + ax * 40 + off) * millimeter, -ax) });
 if (size(hk) > 0) { const sk = 40 - hk[0].distance / millimeter;  smin = min(smin, sk);  smax = max(smax, sk); }
 }
 const land = SF_ON ? smin - SF_D : so;
 var c0 = 0;  var gx = 0;  var gy = 0;  var nfp = 0;
 for (var k = 0; k < 24; k += 1)
 {
 const a = k * PI / 12 * radian;
 const hk = evRaycast(context, { "entities" : wing, "ray" : line((cw + ax * 40 + (up * cos(a) + vv * sin(a)) * SF_RO) * millimeter, -ax) });
 if (size(hk) > 0) { const sh = 40 - hk[0].distance / millimeter;  c0 += sh;  gx += sh * cos(a);  gy += sh * sin(a);  nfp += 1; }
 }
 if (nfp < 24) throw regenError("Side Pad Wing X: spot-face rim off the face at the pin z " ~ z ~ " (" ~ nfp ~ "/24 rays)");
 c0 = c0 / 24;  gx = gx / (12 * SF_RO);  gy = gy / (12 * SF_RO);
 const nf = normalize(ax - up * gx - vv * gy);
 if (c0 - land < 0.2) throw regenError("Side Pad Wing X: spot-face plane below the land at the pin z " ~ z);
 const c2a = cw + ax * c0;  const lc = cw + ax * land;
 const vx = vector(sx, 0, 0);
 const c2 = lc + vx * (dot(c2a - lc, nf) / dot(vx, nf));
 const tilt = acos(min(1, abs(dot(ax, nf))));
 const off = norm(c2 - c2a);
 meas = append(meas, { "z" : z, "ax" : ax, "cw" : cw, "so" : so, "land" : land, "nf" : nf, "c2" : c2, "off" : off, "tilt" : tilt, "smin" : smin, "smax" : smax, "c0" : c0,
 "rneed" : max(SF_RO, off + (PIN_HEAD_R + 0.3) / cos(tilt) + 0.2) });
 }
 var RO = SF_RO;  for (var m in meas) RO = max(RO, m.rneed);
 setVariable(context, "gbgPinRim", "rim R " ~ roundToPrecision(RO, 2) ~ " (offsets " ~ roundToPrecision(meas[0].off, 2) ~ " / " ~ roundToPrecision(meas[1].off, 2) ~ ", tilt " ~ r1(meas[0].tilt / degree) ~ " / " ~ r1(meas[1].tilt / degree) ~ " deg)");
 for (var i = 0; i < 2; i += 1)
 {
 const m = meas[i];  const z = m.z;  const ax = m.ax;  const cw = m.cw;  const so = m.so;  const land = m.land;  const nf = m.nf;  const c2 = m.c2;
 const smin = m.smin;  const smax = m.smax;  const c0 = m.c0;
 const up = normalize(cross(ax, vector(0, 0, 1)));
 sfs = append(sfs, [cw, ax, land]);
 const c3 = c2 + nf * SF_H3;
 const pr = [[cw + ax * land, ax, SF_R], [c2, nf, RO], [c3, nf, RO + SF_H3]];
 var prof = [];
 for (var j = 0; j < 3; j += 1)
 {
 const sj = newSketchOnPlane(context, id + ("sf" ~ i ~ "p" ~ j), { "sketchPlane" : plane(pr[j][0] * millimeter, pr[j][1], normalize(cross(pr[j][1], vector(0, 0, 1)))) });
 skCircle(sj, "c", { "center" : vector(0, 0) * millimeter, "radius" : pr[j][2] * millimeter });
 skSolve(sj);
 prof = append(prof, qSketchRegion(id + ("sf" ~ i ~ "p" ~ j)));
 }
 opLoft(context, id + ("sf" ~ i), { "profileSubqueries" : prof, "bodyType" : ToolBodyType.SOLID });
 for (var j = 0; j < 3; j += 1) opDeleteBodies(context, id + ("sf" ~ i ~ "d" ~ j), { "entities" : qCreatedBy(id + ("sf" ~ i ~ "p" ~ j), EntityType.BODY) });
 info = info ~ "pin z" ~ z ~ ": wall " ~ r1(so) ~ " (" ~ r1(land - CSK_H) ~ " after the spot-face " ~ r1(so - land) ~ " + countersink; rim s " ~ r1(smin) ~ ".." ~ r1(smax) ~ "; face plane at r" ~ SF_RO ~ " s " ~ roundToPrecision(c0, 2) ~ " tilt " ~ r1(acos(dot(ax, nf)) / degree) ~ " deg, rim R" ~ roundToPrecision(RO, 2) ~ " off " ~ roundToPrecision(m.off, 2) ~ "); ";
 const ca = cw + ax * (land - CSK_H);  const cb = cw + ax * (land + 0.5);
 fCone(context, id + ("k" ~ i), { "bottomCenter" : ca * millimeter, "topCenter" : cb * millimeter, "bottomRadius" : PIN_BR * millimeter, "topRadius" : (PIN_BR + CSK_H + 0.5) * millimeter });
 const rh = PIN_BR;
 const x0 = -0.25;
 const sk = newSketchOnPlane(context, id + ("s" ~ i), { "sketchPlane" : plane(cw * millimeter, up, ax) });
 const P = function(x, y) { return vector(x, y) * millimeter; };
 skLineSegment(sk, "a", { "start" : P(x0, 0), "end" : P(x0, rh) });
 skLineSegment(sk, "d", { "start" : P(x0, rh), "end" : P(so + 0.5, rh) });
 skLineSegment(sk, "e", { "start" : P(so + 0.5, rh), "end" : P(so + 0.5, 0) });
 skLineSegment(sk, "f", { "start" : P(so + 0.5, 0), "end" : P(x0, 0) });
 skSolve(sk);
 opRevolve(context, id + ("h" ~ i), { "entities" : qSketchRegion(id + ("s" ~ i)), "axis" : line(cw * millimeter, ax), "angleForward" : 2 * PI * radian });
 opDeleteBodies(context, id + ("sd" ~ i), { "entities" : qCreatedBy(id + ("s" ~ i), EntityType.BODY) });
 tdHole(context, id + ("td" ~ i), cw + ax * x0, cw + ax * (land - CSK_H), rh, vector(0, 0, 1));
 if (!SF_ON) opDeleteBodies(context, id + ("sfd" ~ i), { "entities" : solids(context, id + ("sf" ~ i)) });
 tools = concatenateArrays([tools, [solids(context, id + ("k" ~ i)), solids(context, id + ("sf" ~ i)), solids(context, id + ("h" ~ i)), solids(context, id + ("td" ~ i) + "ex")]]);
 }
 opBoolean(context, id + "cut", { "tools" : qUnion(tools), "targets" : wing, "operationType" : BooleanOperationType.SUBTRACTION });
 for (var i = 0; i < (SF_ON ? 2 : 0); i += 1)
 {
 var rim = [];
 const cw = sfs[i][0];  const ax = sfs[i][1];  const land = sfs[i][2];
 for (var e in evaluateQuery(context, qAdjacent(qCreatedBy(id + "cut", EntityType.FACE), AdjacencyType.EDGE, EntityType.EDGE)))
 {
 const m = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter - cw;
 const a = dot(m, ax);  const r = norm(m - ax * a);
 if (a > land + 0.15 && r > SF_R + 0.15 && r < RO + 8.0 && evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX) rim = append(rim, e);
 }
 if (!roundRims) { allRims = concatenateArrays([allRims, rim]);  continue; }
 var rr = 0;
 for (var r0 in [2.0, 1.5])
 if (rr == 0 && size(rim) > 0 && attempt(context, id + ("sfr" ~ i ~ "r" ~ round(r0 * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(rim), "radius" : r0 * millimeter, "tangentPropagation" : true }); }))
 rr = r0;
 info = info ~ "spot-face rim z" ~ PIN_Z[i] ~ " R" ~ rr ~ " (" ~ size(rim) ~ " edges); ";
 if (rr == 0) warn(context, "spot-face rim round failed at the pin z " ~ PIN_Z[i] ~ " (" ~ size(rim) ~ " edges)");
 }
 setVariable(context, "gbgPins", info);
 return allRims;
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
export function wingPoint(s is number) returns Vector { const p = Q(9, 20, 300); return vector(s * p[0], p[1], p[2]); }
export const WL_TAB = [
 [199.0, [[2.5, -13.3], [3.5, -13.3], [4.5, -13.29], [4.9, -13.29], [5.5, -13.29], [6.5, -13.28], [7.5, -13.28], [8.5, -13.28], [9.49, -13.27], [9.75, -13.27], [10.67, -13.08], [11.38, -12.69], [11.97, -12.13], [12.4, -11.41], [12.68, -10.48], [12.92, -9.48], [13.15, -8.5], [13.37, -7.56], [13.56, -6.62], [13.73, -5.81], [13.91, -4.79], [14.06, -3.86], [14.34, -1.86], [14.64, 0.13], [14.84, 2.08], [14.96, 4.06], [15.06, 6.04], [15.13, 8.01], [15.09, 9.98], [15.06, 11.96], [14.94, 13.93], [14.78, 15.9], [14.56, 17.88], [14.3, 19.85], [13.97, 21.83], [13.6, 23.8], [13.14, 25.77], [12.68, 27.75], [12.11, 29.72], [11.53, 31.69], [10.85, 33.67], [10.12, 35.66]]],
 [202.0, [[2.5, -13.9], [3.51, -13.89], [4.63, -13.89], [5.12, -13.89], [5.89, -13.89], [7.15, -13.88], [8.27, -13.88], [9.28, -13.88], [10.28, -13.87], [10.64, -13.86], [11.66, -13.64], [12.52, -13.18], [13.22, -12.5], [13.73, -11.65], [14.04, -10.64], [14.29, -9.62], [14.52, -8.63], [14.74, -7.68], [14.93, -6.74], [15.1, -5.92], [15.29, -4.89], [15.43, -3.94], [15.71, -1.94], [16.01, 0.05], [16.22, 2.03], [16.34, 4.02], [16.45, 6.02], [16.51, 8], [16.47, 9.99], [16.44, 11.98], [16.32, 13.97], [16.16, 15.96], [15.93, 17.95], [15.63, 19.94], [15.21, 21.93], [14.72, 23.92], [14.12, 25.91], [13.51, 27.9], [12.82, 29.89], [12.14, 31.88], [11.41, 33.87], [10.68, 35.86]]],
 [206.0, [[2.5, -13.9], [3.55, -13.89], [5.46, -13.89], [8.45, -13.88], [11.44, -13.88], [13.36, -13.88], [14.41, -13.88], [15.4, -13.87], [15.76, -13.86], [16.78, -13.64], [17.65, -13.18], [18.35, -12.5], [18.86, -11.65], [19.16, -10.64], [19.42, -9.62], [19.65, -8.63], [19.86, -7.68], [20.05, -6.74], [20.23, -5.92], [20.42, -4.89], [20.56, -3.94], [20.84, -1.94], [21.14, 0.05], [21.35, 2.03], [21.47, 4.02], [21.57, 6.02], [21.64, 8], [21.6, 9.99], [21.57, 11.98], [21.45, 13.97], [21.29, 15.96], [21.02, 17.95], [20.46, 19.94], [19.5, 21.93], [18.22, 23.92], [16.68, 25.91], [15.14, 27.9], [13.65, 29.89], [12.42, 31.88], [11.44, 33.87], [10.66, 35.86]]],
 [210.0, [[2.5, -13.89], [3.6, -13.89], [6.43, -13.89], [11.43, -13.88], [16.42, -13.88], [19.25, -13.88], [20.35, -13.88], [21.35, -13.87], [21.71, -13.86], [22.73, -13.64], [23.59, -13.18], [24.29, -12.5], [24.8, -11.65], [25.11, -10.64], [25.36, -9.62], [25.59, -8.63], [25.81, -7.68], [26, -6.74], [26.18, -5.92], [26.36, -4.89], [26.51, -3.94], [26.79, -1.94], [27.09, 0.05], [27.3, 2.03], [27.42, 4.02], [27.52, 6.02], [27.58, 8], [27.55, 9.99], [27.51, 11.98], [27.39, 13.97], [27.24, 15.96], [26.91, 17.95], [26.06, 19.94], [24.48, 21.93], [22.28, 23.92], [19.65, 25.91], [17.03, 27.9], [14.62, 29.88], [12.75, 31.87], [11.48, 33.87], [10.65, 35.86]]],
 [214.0, [[2.5, -13.89], [3.61, -13.89], [6.7, -13.88], [12.25, -13.88], [17.8, -13.88], [20.88, -13.88], [22, -13.88], [22.99, -13.87], [23.35, -13.86], [24.37, -13.64], [25.24, -13.18], [25.94, -12.5], [26.45, -11.65], [26.75, -10.64], [27.01, -9.62], [27.24, -8.63], [27.46, -7.68], [27.65, -6.74], [27.82, -5.92], [28.01, -4.89], [28.15, -3.94], [28.43, -1.94], [28.73, 0.05], [28.94, 2.03], [29.06, 4.02], [29.16, 6.02], [29.23, 8], [29.19, 9.99], [29.16, 11.98], [29.04, 13.97], [28.88, 15.96], [28.54, 17.95], [27.61, 19.94], [25.86, 21.93], [23.4, 23.92], [20.48, 25.91], [17.55, 27.9], [14.89, 29.88], [12.84, 31.87], [11.48, 33.87], [10.64, 35.86]]],
 [220.0, [[2.5, -13.89], [3.61, -13.88], [6.7, -13.88], [12.25, -13.88], [17.8, -13.87], [20.89, -13.88], [22, -13.88], [22.99, -13.87], [23.35, -13.86], [24.37, -13.64], [25.24, -13.18], [25.95, -12.5], [26.51, -11.65], [26.9, -10.64], [27.28, -9.62], [27.64, -8.63], [27.99, -7.68], [28.29, -6.74], [28.55, -5.92], [28.8, -4.89], [28.96, -3.94], [29.25, -1.94], [29.55, 0.05], [29.76, 2.03], [29.88, 4.02], [29.98, 6.02], [30.04, 8], [30.01, 9.99], [29.97, 11.98], [29.83, 13.97], [29.63, 15.96], [29.22, 17.95], [28.18, 19.94], [26.31, 21.93], [23.74, 23.92], [20.52, 25.91], [17.55, 27.9], [14.89, 29.88], [12.82, 31.87], [11.46, 33.87], [10.62, 35.86]]],
 [225.0, [[2.5, -13.88], [3.61, -13.88], [6.7, -13.88], [12.25, -13.87], [17.8, -13.87], [20.89, -13.88], [22, -13.88], [22.99, -13.87], [23.35, -13.86], [24.37, -13.64], [25.24, -13.18], [25.98, -12.5], [26.62, -11.65], [27.19, -10.64], [27.81, -9.62], [28.44, -8.63], [29.04, -7.68], [29.57, -6.74], [29.98, -5.92], [30.35, -4.89], [30.56, -3.94], [30.85, -1.94], [31.15, 0.05], [31.36, 2.03], [31.48, 4.02], [31.58, 6.02], [31.65, 8], [31.61, 9.99], [31.57, 11.98], [31.4, 13.97], [31.1, 15.96], [30.54, 17.95], [29.31, 19.94], [27.21, 21.93], [24.4, 23.92], [20.6, 25.91], [17.55, 27.9], [14.89, 29.88], [12.8, 31.87], [11.45, 33.87], [10.61, 35.86]]],
 [229.25, [[2.5, -13.88], [3.61, -13.88], [6.7, -13.87], [12.25, -13.87], [17.8, -13.87], [20.89, -13.88], [22, -13.88], [22.99, -13.87], [23.35, -13.86], [24.37, -13.64], [25.24, -13.18], [25.99, -12.5], [26.65, -11.65], [27.27, -10.64], [27.94, -9.62], [28.64, -8.63], [29.31, -7.68], [29.89, -6.74], [30.34, -5.92], [30.74, -4.89], [30.96, -3.94], [31.25, -1.94], [31.55, 0.05], [31.76, 2.03], [31.88, 4.02], [31.98, 6.02], [32.05, 8], [32.01, 9.99], [31.97, 11.98], [31.79, 13.97], [31.47, 15.96], [30.87, 17.95], [29.59, 19.94], [27.44, 21.93], [24.56, 23.92], [20.62, 25.91], [17.55, 27.9], [14.89, 29.88], [12.79, 31.87], [11.44, 33.87], [10.59, 35.86]]],
 [240.0, [[2.5, -13.87], [3.61, -13.87], [6.7, -13.87], [12.25, -13.86], [17.8, -13.86], [20.89, -13.88], [22, -13.88], [22.99, -13.87], [23.35, -13.86], [24.37, -13.64], [25.24, -13.18], [25.99, -12.5], [26.65, -11.65], [27.27, -10.64], [27.94, -9.62], [28.64, -8.63], [29.31, -7.68], [29.89, -6.74], [30.34, -5.92], [30.74, -4.89], [30.96, -3.94], [31.25, -1.94], [31.55, 0.05], [31.76, 2.03], [31.88, 4.02], [31.98, 6.02], [32.05, 8], [32.01, 9.99], [31.97, 11.98], [31.79, 13.97], [31.47, 15.96], [30.87, 17.95], [29.59, 19.94], [27.44, 21.93], [24.56, 23.92], [20.62, 25.91], [17.55, 27.9], [14.9, 29.88], [12.75, 31.87], [11.4, 33.87], [10.56, 35.86]]],
 [248.0, [[2.5, -13.87], [3.61, -13.87], [6.7, -13.87], [12.25, -13.86], [17.8, -13.86], [20.89, -13.88], [22, -13.88], [22.99, -13.87], [23.35, -13.86], [24.37, -13.64], [25.24, -13.18], [25.99, -12.5], [26.65, -11.65], [27.27, -10.64], [27.94, -9.62], [28.64, -8.63], [29.31, -7.68], [29.89, -6.74], [30.34, -5.92], [30.74, -4.89], [30.96, -3.94], [31.25, -1.94], [31.55, 0.05], [31.76, 2.03], [31.88, 4.02], [31.98, 6.02], [32.05, 8], [32.01, 9.99], [31.97, 11.98], [31.79, 13.97], [31.47, 15.96], [30.87, 17.95], [29.59, 19.94], [27.44, 21.93], [24.56, 23.92], [20.62, 25.91], [17.55, 27.9], [14.9, 29.87], [12.73, 31.86], [11.38, 33.87], [10.54, 35.86]]],
 [258.75, [[2.5, -13.87], [3.61, -13.87], [6.7, -13.87], [12.25, -13.86], [17.8, -13.86], [20.89, -13.88], [22, -13.88], [22.99, -13.87], [23.35, -13.86], [24.37, -13.64], [25.24, -13.18], [25.99, -12.5], [26.65, -11.65], [27.27, -10.64], [27.94, -9.62], [28.64, -8.63], [29.31, -7.68], [29.89, -6.74], [30.34, -5.92], [30.74, -4.89], [30.96, -3.94], [31.25, -1.94], [31.55, 0.05], [31.76, 2.03], [31.88, 4.02], [31.98, 6.02], [32.05, 8], [32.01, 9.99], [31.97, 11.98], [31.79, 13.97], [31.47, 15.96], [30.87, 17.95], [29.59, 19.94], [27.44, 21.93], [24.56, 23.92], [20.62, 25.91], [17.55, 27.9], [14.9, 29.87], [12.69, 31.86], [11.35, 33.87], [10.51, 35.86]]],
 [264.0, [[2.5, -13.87], [3.61, -13.87], [6.7, -13.87], [12.25, -13.86], [17.8, -13.86], [20.89, -13.88], [22, -13.88], [22.99, -13.87], [23.35, -13.86], [24.37, -13.64], [25.24, -13.18], [25.98, -12.5], [26.6, -11.65], [27.15, -10.64], [27.72, -9.62], [28.31, -8.63], [28.87, -7.68], [29.36, -6.74], [29.75, -5.92], [30.1, -4.89], [30.3, -3.94], [30.59, -1.94], [30.89, 0.05], [31.1, 2.03], [31.22, 4.02], [31.32, 6.02], [31.39, 8], [31.35, 9.99], [31.31, 11.98], [31.14, 13.97], [30.86, 15.96], [30.32, 17.95], [29.12, 19.94], [27.06, 21.93], [24.29, 23.92], [20.59, 25.91], [17.55, 27.9], [14.9, 29.87], [12.67, 31.86], [11.33, 33.87], [10.49, 35.86]]],
 [270.0, [[2.5, -13.87], [3.61, -13.87], [6.7, -13.87], [12.25, -13.86], [17.8, -13.86], [20.89, -13.88], [22, -13.88], [22.99, -13.87], [23.35, -13.86], [24.37, -13.64], [25.24, -13.18], [25.95, -12.5], [26.47, -11.65], [26.81, -10.64], [27.1, -9.62], [27.38, -8.63], [27.65, -7.68], [27.88, -6.74], [28.08, -5.92], [28.29, -4.89], [28.44, -3.94], [28.72, -1.94], [29.02, 0.05], [29.23, 2.03], [29.35, 4.02], [29.46, 6.02], [29.52, 8], [29.48, 9.99], [29.45, 11.98], [29.32, 13.97], [29.15, 15.96], [28.78, 17.95], [27.81, 19.94], [26.02, 21.93], [23.52, 23.92], [20.49, 25.91], [17.55, 27.9], [14.9, 29.87], [12.65, 31.86], [11.31, 33.87], [10.48, 35.86]]],
 [275.0, [[2.5, -13.85], [3.61, -13.85], [6.7, -13.84], [12.25, -13.84], [17.81, -13.84], [20.89, -13.88], [22, -13.88], [22.99, -13.87], [23.35, -13.86], [24.37, -13.64], [25.24, -13.18], [25.94, -12.5], [26.45, -11.65], [26.75, -10.64], [27.01, -9.62], [27.24, -8.63], [27.46, -7.68], [27.65, -6.74], [27.82, -5.92], [28.01, -4.89], [28.15, -3.94], [28.43, -1.94], [28.73, 0.05], [28.94, 2.03], [29.06, 4.02], [29.16, 6.02], [29.23, 8], [29.19, 9.99], [29.16, 11.98], [29.04, 13.97], [28.88, 15.96], [28.54, 17.95], [27.61, 19.94], [25.86, 21.93], [23.4, 23.92], [20.48, 25.91], [17.55, 27.9], [14.9, 29.87], [12.63, 31.86], [11.3, 33.87], [10.46, 35.86]]],
 [285.0, [[2.5, -13.85], [3.61, -13.84], [6.7, -13.84], [12.25, -13.83], [17.8, -13.83], [20.88, -13.83], [22, -13.82], [22.94, -13.82], [24.28, -13.51], [25.08, -13.02], [25.75, -12.33], [26.21, -11.47], [26.49, -10.46], [26.73, -9.46], [26.97, -8.51], [27.17, -7.58], [27.35, -6.67], [27.49, -5.92], [27.72, -4.85], [27.9, -3.94], [28.18, -1.95], [28.43, 0.05], [28.64, 2.04], [28.79, 4.02], [28.88, 6.01], [28.94, 8], [28.93, 9.99], [28.87, 11.98], [28.76, 13.97], [28.58, 15.96], [28.26, 17.95], [27.31, 19.94], [25.56, 21.93], [23.13, 23.92], [20.21, 25.91], [17.28, 27.9], [14.63, 29.89], [12.59, 31.88], [11.27, 33.87], [10.43, 35.86]]],
 [298.0, [[2.5, -13.84], [3.61, -13.83], [6.7, -13.83], [12.25, -13.83], [17.8, -13.82], [20.88, -13.82], [22, -13.81], [22.94, -13.81], [24.26, -13.49], [25.06, -13], [25.71, -12.3], [26.18, -11.44], [26.45, -10.44], [26.69, -9.44], [26.91, -8.49], [27.09, -7.55], [27.29, -6.64], [27.46, -5.92], [27.68, -4.85], [27.85, -3.94], [28.13, -1.95], [28.36, 0.05], [28.6, 2.04], [28.74, 4.02], [28.82, 6.02], [28.9, 8.01], [28.89, 9.99], [28.82, 11.98], [28.72, 13.97], [28.52, 15.96], [28.21, 17.95], [27.27, 19.94], [25.53, 21.93], [23.09, 23.92], [20.17, 25.91], [17.24, 27.9], [14.59, 29.89], [12.55, 31.88], [11.23, 33.87], [10.4, 35.87]]],
 [305.0, [[2.5, -13.83], [3.61, -13.83], [6.7, -13.83], [12.25, -13.82], [17.8, -13.82], [20.88, -13.81], [22, -13.81], [22.94, -13.8], [24.25, -13.48], [25.05, -12.99], [25.7, -12.29], [26.16, -11.43], [26.43, -10.42], [26.67, -9.44], [26.86, -8.47], [27.07, -7.54], [27.29, -6.64], [27.45, -5.92], [27.66, -4.85], [27.82, -3.94], [28.1, -1.95], [28.35, 0.05], [28.58, 2.04], [28.71, 4.02], [28.77, 6.02], [28.87, 8.01], [28.87, 9.99], [28.8, 11.98], [28.69, 13.97], [28.51, 15.96], [28.17, 17.95], [27.25, 19.94], [25.51, 21.93], [23.07, 23.92], [20.15, 25.91], [17.22, 27.9], [14.57, 29.89], [12.52, 31.88], [11.21, 33.87], [10.38, 35.87]]],
 [310.0, [[2.5, -13.83], [3.59, -13.83], [6.24, -13.82], [10.83, -13.82], [15.43, -13.81], [18.07, -13.81], [19.16, -13.81], [20.11, -13.8], [21.41, -13.47], [22.2, -12.98], [22.85, -12.28], [23.31, -11.42], [23.58, -10.42], [23.81, -9.42], [24.01, -8.45], [24.23, -7.53], [24.44, -6.64], [24.6, -5.92], [24.81, -4.85], [24.97, -3.94], [25.24, -1.95], [25.51, 0.05], [25.73, 2.04], [25.85, 4.02], [25.93, 6.02], [26.02, 8.01], [26.02, 9.99], [25.95, 11.98], [25.85, 13.97], [25.67, 15.96], [25.34, 17.95], [24.57, 19.94], [23.12, 21.93], [21.12, 23.92], [18.71, 25.91], [16.3, 27.9], [14.09, 29.89], [12.34, 31.88], [11.17, 33.87], [10.36, 35.87]]],
 [315.0, [[2.5, -13.83], [3.52, -13.82], [4.96, -13.82], [6.92, -13.82], [8.87, -13.81], [10.31, -13.81], [11.33, -13.8], [12.27, -13.79], [13.57, -13.47], [14.36, -12.97], [15.01, -12.27], [15.47, -11.41], [15.73, -10.41], [15.95, -9.4], [16.18, -8.44], [16.39, -7.53], [16.6, -6.63], [16.75, -5.92], [16.96, -4.85], [17.11, -3.94], [17.37, -1.95], [17.66, 0.05], [17.88, 2.03], [18, 4.02], [18.09, 6.02], [18.18, 8.01], [18.17, 9.99], [18.11, 11.98], [18, 13.97], [17.82, 15.96], [17.55, 17.95], [17.18, 19.94], [16.55, 21.93], [15.75, 23.92], [14.78, 25.91], [13.8, 27.9], [12.8, 29.88], [11.87, 31.88], [11.09, 33.87], [10.35, 35.87]]],
 [320.0, [[2.5, -13.82], [3.5, -13.82], [4.5, -13.82], [5.5, -13.81], [6.5, -13.81], [7.5, -13.8], [8.5, -13.8], [9.44, -13.79], [10.73, -13.46], [11.52, -12.96], [12.17, -12.26], [12.62, -11.4], [12.89, -10.4], [13.11, -9.39], [13.34, -8.44], [13.55, -7.53], [13.75, -6.63], [13.9, -5.92], [14.11, -4.85], [14.26, -3.95], [14.51, -1.95], [14.82, 0.05], [15.03, 2.03], [15.15, 4.02], [15.25, 6.02], [15.33, 8.01], [15.32, 9.99], [15.26, 11.98], [15.15, 13.97], [14.98, 15.96], [14.72, 17.95], [14.49, 19.94], [14.17, 21.93], [13.8, 23.92], [13.35, 25.91], [12.88, 27.9], [12.33, 29.88], [11.69, 31.88], [11.05, 33.87], [10.33, 35.87]]],
 [326.0, [[2.5, -13.81], [3.5, -13.8], [4.5, -13.8], [5.5, -13.79], [6.5, -13.79], [7.5, -13.79], [8.5, -13.78], [9.44, -13.77], [10.71, -13.44], [11.5, -12.94], [12.15, -12.24], [12.6, -11.38], [12.86, -10.38], [13.1, -9.39], [13.33, -8.44], [13.54, -7.53], [13.74, -6.63], [13.89, -5.92], [14.09, -4.85], [14.24, -3.94], [14.51, -1.94], [14.8, 0.05], [15.01, 2.03], [15.12, 4.02], [15.24, 6.02], [15.31, 8.01], [15.3, 9.99], [15.24, 11.98], [15.13, 13.97], [14.96, 15.96], [14.69, 17.95], [14.47, 19.95], [14.15, 21.93], [13.79, 23.92], [13.33, 25.91], [12.87, 27.9], [12.31, 29.88], [11.67, 31.88], [11.03, 33.87], [10.32, 35.87]]]
];
export const WL_GUARD = [[-6.000, -14.275, 290.0], [-4.179, 10.000, 290.0], [-6.000, -14.266, 305.0], [-4.228, 10.000, 305.0], [-6.000, -14.256, 320.0], [-4.277, 10.000, 320.0]];
export const WL_GUARD_TOL = 0.05;
export const WL_CROSS_RS = [4.0, 3.0, 2.0];
export const WL_MOUTH_RS = [1.5];
export const WL_POCKET_RS = [2.0, 1.5];
export const WL_PIN_RS = [1.5];
export const WL_RIM_RS = [2.0, 1.5];
export const WL_BACK_R = 1.5;
export const WL_FLARE = [T_FRONT - 0.5, T_FRONT + 0.77, 9.0];
export const WL_CL = [[7.0, 30.0], [5.0, 10.0], [5.0, -10.0]];
export const WL_NQ = 8;  export const WL_NS = 24;  export const WL_NT = 40;
export function wlSide(s is number) returns string { return s > 0 ? "left" : "right"; }
export function wlFind(context is Context, s is number) returns Query
{
 const hit = evaluateQuery(context, qContainsPoint(qBodyType(qEverything(EntityType.BODY), BodyType.SOLID), wingPoint(s) * millimeter));
 if (size(hit) != 1) throw regenError("Wing lite: the " ~ wlSide(s) ~ " wing was not found (" ~ size(hit) ~ " solids at the probe point)");
 return hit[0];
}
export function wlGuard(context is Context, wing is Query, s is number)
{
 for (var k = 0; k < size(WL_GUARD); k += 1)
 {
 const g = WL_GUARD[k];  const p = QS(g[0], g[1], g[2]);
 const d = evDistance(context, { "side0" : wing, "side1" : vector(s * p[0], p[1], p[2]) * millimeter }).distance / millimeter;
 if (d > WL_GUARD_TOL) throw regenError("Wing lite: the " ~ wlSide(s) ~ " wing is not the V16 wing the bulge table was made from (guard point " ~ k ~ " at d' " ~ g[0] ~ " t' " ~ g[1] ~ " z " ~ g[2] ~ " is " ~ roundToPrecision(d, 3) ~ " mm off; limit " ~ WL_GUARD_TOL ~ ")");
 }
}
export function wlRound(context is Context, id is Id, edges is array, rs is array, what is string) returns number
{
 if (size(edges) == 0) throw regenError("Wing lite: " ~ what ~ ": no edges found to round");
 var why = "";
 for (var i = 0; i < size(rs); i += 1)
 {
 const r = rs[i];
 const w = new box("");
 if (attemptE(context, id + ("r" ~ i), function(fid) { opFillet(context, fid + "f", { "entities" : qUnion(edges), "radius" : r * millimeter, "tangentPropagation" : true }); }, w))
 return r;
 why = why ~ " R" ~ r ~ ": " ~ w[];
 }
 throw regenError("Wing lite: " ~ what ~ ": round failed on " ~ size(edges) ~ " edges (" ~ why ~ ")");
}
export function wlBorder(context is Context, body is Query, a is Query, convexOnly is boolean) returns array
{
 const fa = qIntersection([qOwnedByBody(body, EntityType.FACE), a]);
 const fo = qSubtraction(qOwnedByBody(body, EntityType.FACE), a);
 var out = [];
 for (var e in evaluateQuery(context, qIntersection([qAdjacent(fa, AdjacencyType.EDGE, EntityType.EDGE), qAdjacent(fo, AdjacencyType.EDGE, EntityType.EDGE)])))
 {
 if (convexOnly) { var cv = EdgeConvexityType.CONVEX;  try silent { cv = evEdgeConvexity(context, { "edge" : e }); }  if (cv != EdgeConvexityType.CONVEX) continue; }
 out = append(out, e);
 }
 return out;
}
export function wlBetween(context is Context, body is Query, a is Query, b is Query) returns array
{
 const fa = qIntersection([qOwnedByBody(body, EntityType.FACE), a]);
 const fb = qIntersection([qOwnedByBody(body, EntityType.FACE), b]);
 return evaluateQuery(context, qIntersection([qAdjacent(fa, AdjacencyType.EDGE, EntityType.EDGE), qAdjacent(fb, AdjacencyType.EDGE, EntityType.EDGE)]));
}
export function wlProfile(context is Context, id is Id, st is array) returns Query
{
 const z = st[0];  const pts = st[1];
 const sk = newSketchOnPlane(context, id, { "sketchPlane" : plane(v3(0, 0, z), vector(0, 0, 1), vector(1, 0, 0)) });
 var sp = [];
 for (var p in pts) { const w = QS(p[0], p[1], z);  sp = append(sp, vector(w[0], w[1]) * millimeter); }
 skFitSpline(sk, "sp", { "points" : sp });
 var prev = sp[size(sp) - 1];
 for (var i = 0; i < size(WL_CL); i += 1)
 {
 const w = QS(WL_CL[i][0], WL_CL[i][1], z);  const q = vector(w[0], w[1]) * millimeter;
 skLineSegment(sk, "c" ~ i, { "start" : prev, "end" : q });
 prev = q;
 }
 skLineSegment(sk, "cz", { "start" : prev, "end" : sp[0] });
 skSolve(sk);
 return qSketchRegion(id);
}
export function wlBulge(context is Context, id is Id) returns Query
{
 var profs = [];  var sks = [];  var rg = "";
 for (var i = 0; i < size(WL_TAB); i += 1)
 {
 profs = append(profs, wlProfile(context, id + ("p" ~ i), WL_TAB[i]));
 sks = append(sks, qCreatedBy(id + ("p" ~ i), EntityType.BODY));
 rg = rg ~ size(evaluateQuery(context, profs[i])) ~ " ";
 }
 try { opLoft(context, id + "lf", { "profileSubqueries" : profs, "bodyType" : ToolBodyType.SOLID }); }
 catch (e) { throw regenError("Wing lite: bulge loft failed (" ~ size(profs) ~ " stations, regions per station: " ~ rg ~ "): " ~ toString(e)); }
 opDeleteBodies(context, id + "dsk", { "entities" : qUnion(sks) });
 return oneBody(context, id + "lf", "Wing lite: bulge loft");
}
export function wlRoof(a is number) returns map
{
 const kR = tan(ROOF_ANG * degree);  const mL = kR / (1 - LD * kR);  const mR = kR / (1 + LD * kR);
 const xL = -a * mL / sqrt(1 + mL * mL);  const yL = a / sqrt(1 + mL * mL);
 const xR = a * mR / sqrt(1 + mR * mR);  const yR = a / sqrt(1 + mR * mR);
 const xA = (yR - yL + mR * xR + mL * xL) / (mL + mR);  const yA = yL + mL * (xA - xL);
 const A = vector(xA, yA);
 const uL = normalize(vector(xL, yL) - A);  const uR = normalize(vector(xR, yR) - A);
 const beta = acos(dot(uL, uR)) / 2;
 const Lt = ROOF_RR / tan(beta);
 const tR = A + uR * Lt;  const tL = A + uL * Lt;
 const cc = A + normalize(uL + uR) * (ROOF_RR / sin(beta));
 return { "a" : a, "thR" : atan2(yR, xR) / radian, "thL" : atan2(yL, xL) / radian, "thtR" : atan2(tR[1], tR[0]) / radian, "thtL" : atan2(tL[1], tL[0]) / radian, "cc" : cc };
}
export function wlRho(r is map, th is number) returns number
{
 const a = r.a;
 if (th <= r.thR || th >= r.thL) return a;
 if (th <= r.thtR) return a / cos((th - r.thR) * radian);
 if (th >= r.thtL) return a / cos((r.thL - th) * radian);
 const u = vector(cos(th * radian), sin(th * radian));
 const b = dot(u, r.cc);
 return b + sqrt(b * b - dot(r.cc, r.cc) + ROOF_RR * ROOF_RR);
}
export function wlSecPts(a is number, hz is number, f is number) returns array
{
 const yT = hz - a;  const yB = -(hz - a);  const rf = wlRoof(a);
 var p = [];
 for (var k = 0; k <= WL_NQ; k += 1) { const th = (-PI / 2) + (PI / 2) * k / WL_NQ;  p = append(p, vector(a * cos(th * radian), yB + a * sin(th * radian))); }
 for (var k = 1; k <= WL_NS; k += 1) p = append(p, vector(a, yB + (yT - yB) * k / (WL_NS + 1)));
 for (var k = 0; k <= WL_NT; k += 1)
 {
 const th = PI * k / WL_NT;  const rho = a + f * (wlRho(rf, th) - a);
 p = append(p, vector(rho * cos(th * radian), yT + rho * sin(th * radian)));
 }
 for (var k = 1; k <= WL_NS; k += 1) p = append(p, vector(-a, yT - (yT - yB) * k / (WL_NS + 1)));
 for (var k = 0; k < WL_NQ; k += 1) { const th = PI + (PI / 2) * k / WL_NQ;  p = append(p, vector(a * cos(th * radian), yB + a * sin(th * radian))); }
 return p;
}
export function wlSection(context is Context, id is Id, t is number, a is number, hz is number, f is number) returns Query
{
 const sk = newSketchOnPlane(context, id, { "sketchPlane" : plane(Q(XDC, t, XZC) * millimeter, -dirT(), dirD()) });
 var sp = [];
 for (var q in wlSecPts(a, hz, f)) sp = append(sp, q * millimeter);
 sp = append(sp, sp[0]);
 skFitSpline(sk, "sp", { "points" : sp });
 skSolve(sk);
 return qSketchRegion(id);
}
export function wlSocket(context is Context, id is Id) returns Query
{
 const c = XCLR;  const a = XA + c;  const hz = (XZ[1] - XZ[0]) / 2 + c;
 const r0 = T_FRONT + ROOF_T0;  const r1 = r0 + ROOF_RAMP;  const tA = XT_END - WEDGE_L;  const tB = XT_END + c;
 const s0 = wlSection(context, id + "s0", SOCK_T0, a, hz, 0);
 opExtrude(context, id + "e0", { "entities" : s0, "direction" : dirT(), "endBound" : BoundingType.BLIND, "endDepth" : (r0 - SOCK_T0) * millimeter });
 const s1 = wlSection(context, id + "s1", r0, a, hz, 0);
 const s1a = wlSection(context, id + "s1a", r0 + ROOF_RAMP / 3, a, hz, 7 / 27);
 const s1b = wlSection(context, id + "s1b", r0 + 2 * ROOF_RAMP / 3, a, hz, 20 / 27);
 const s2 = wlSection(context, id + "s2", r1, a, hz, 1);
 try { opLoft(context, id + "l1", { "profileSubqueries" : [s1, s1a, s1b, s2], "bodyType" : ToolBodyType.SOLID }); }
 catch (e) { throw regenError("Wing lite: socket roof ramp loft failed: " ~ toString(e)); }
 opExtrude(context, id + "e2", { "entities" : s2, "direction" : dirT(), "endBound" : BoundingType.BLIND, "endDepth" : (tA - r1) * millimeter });
 const f0 = wlSection(context, id + "f0", WL_FLARE[0], a + WL_FLARE[2], hz + WL_FLARE[2], 0);
 const f1 = wlSection(context, id + "f1", WL_FLARE[1], a, hz, 0);
 opLoft(context, id + "fl", { "profileSubqueries" : [f0, f1], "bodyType" : ToolBodyType.SOLID });
 const s3 = wlSection(context, id + "s3", tA, a, hz, 1);
 const s4 = wlSection(context, id + "s4", tB, a - WEDGE, hz - WEDGE, 1);
 opLoft(context, id + "l3", { "profileSubqueries" : [s3, s4], "bodyType" : ToolBodyType.SOLID,
 "derivativeInfo" : [{ "profileIndex" : 0, "vector" : dirT(), "magnitude" : 1, "tangentToPlane" : false }] });
 var sks = [];
 for (var i = 0; i <= 4; i += 1) sks = append(sks, qCreatedBy(id + ("s" ~ i), EntityType.BODY));
 sks = concatenateArrays([sks, [qCreatedBy(id + "f0", EntityType.BODY), qCreatedBy(id + "f1", EntityType.BODY), qCreatedBy(id + "s1a", EntityType.BODY), qCreatedBy(id + "s1b", EntityType.BODY)]]);
 opDeleteBodies(context, id + "dsk", { "entities" : qUnion(sks) });
 const parts = qUnion([solids(context, id + "e0"), solids(context, id + "l1"), solids(context, id + "e2"), solids(context, id + "l3"), solids(context, id + "fl")]);
 try { opBoolean(context, id + "u", { "tools" : parts, "operationType" : BooleanOperationType.UNION }); }
 catch (e) { throw regenError("Wing lite: socket tool union failed: " ~ toString(e)); }
 const tb = one(context, parts, "Wing lite: socket tool");
 const backF = qCoincidesWithPlane(qOwnedByBody(tb, EntityType.FACE), plane(Q(XDC, tB, 0) * millimeter, dirT()));
 if (size(evaluateQuery(context, backF)) != 1) throw regenError("Wing lite: socket tool back face: expected 1, found " ~ size(evaluateQuery(context, backF)));
 wlRound(context, id + "bk", evaluateQuery(context, qAdjacent(backF, AdjacencyType.EDGE, EntityType.EDGE)), [WL_BACK_R], "socket back-end loop (on the tool)");
 return tb;
}
export function wlTools(context is Context, id is Id) returns map
{
 const cheek = sBox(context, id + "chk", 17.0, 40.0, -20.0, 16.0, 207.0, 276.0);
 const bulge = wlBulge(context, id + "bl");
 const sock = wlSocket(context, id + "sk");
 opTransform(context, id + "skh", { "bodies" : sock, "transform" : shearS() });
 const pocket = sBox(context, id + "bpk", XD[1] + XCLR - WEDGE - 0.5, BOLT[3] + POCKET[2], BOLT[0] - POCKET[0], BOLT[1] + POCKET[1], BOLT[4] - POCKET[3], BOLT[5] + POCKET[3]);
 return { "cheek" : cheek, "bulge" : bulge, "socket" : sock, "pocket" : pocket };
}
export function wlRoundCross(context is Context, id is Id, edges is array, what is string, s is number) returns map
{
 const w = new box("");
 for (var i = 0; i < size(WL_CROSS_RS); i += 1)
 {
 const r = WL_CROSS_RS[i];
 if (attemptE(context, id + ("g" ~ i), function(fid) { opFillet(context, fid + "f", { "entities" : qUnion(edges), "radius" : r * millimeter, "tangentPropagation" : true }); }, w))
 return { "r" : r, "txt" : "group R" ~ r };
 }
 var byLen = [];
 for (var e in edges) { var L = 0;  try silent { L = evLength(context, { "entities" : e }) / millimeter; }  byLen = append(byLen, { "e" : e, "l" : L }); }
 byLen = sort(byLen, function(a, b) { return b.l - a.l; });
 var txt = "edge by edge:";  var rmin = 99;  var left = "";
 for (var k = 0; k < size(byLen); k += 1)
 {
 const e = byLen[k].e;
 if (size(evaluateQuery(context, e)) == 0) { txt = txt ~ " #" ~ k ~ " consumed";  continue; }
 var got = 0;
 for (var r in concatenateArrays([WL_CROSS_RS, [1.5]]))
 if (got == 0 && attemptE(context, id + ("e" ~ k ~ "_" ~ round(r * 10)), function(fid) { opFillet(context, fid + "f", { "entities" : e, "radius" : r * millimeter, "tangentPropagation" : true }); }, w))
 got = r;
 txt = txt ~ " #" ~ k ~ " L" ~ r1(byLen[k].l) ~ " R" ~ got;
 if (got > 0) rmin = min(rmin, got); else left = left ~ " L" ~ r1(byLen[k].l);
 }
 if (left != "") warn(context, what ~ ": concave crossing edges left unrounded (no radius >= 1.5 takes):" ~ left);
 return { "r" : rmin == 99 ? 0 : rmin, "txt" : txt };
}
export function wlCross(context is Context, w is Query, bulgeF is Query, s is number, tag is string) returns array
{
 var out = [];  var info = "";
 for (var e in wlBorder(context, w, bulgeF, false))
 {
 var cv = EdgeConvexityType.CONVEX;  try silent { cv = evEdgeConvexity(context, { "edge" : e }); }
 if (cv != EdgeConvexityType.CONCAVE) continue;
 const dh = edgeDihedral(context, e);
 var q = [0, 0, 0];  var L = 0;
 try silent { const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  q = toS(vector(s * o[0], o[1], o[2]));  L = evLength(context, { "entities" : e }) / millimeter; }
 info = info ~ "(d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(L) ~ " dh " ~ r1(dh) ~ (dh < 10 ? " seam" : "") ~ ") ";
 if (dh >= 10) out = append(out, e);
 }
 var pv = "";  try silent { pv = getVariable(context, "gbgWlCross"); }
 setVariable(context, "gbgWlCross", pv ~ tag ~ ": " ~ size(out) ~ " real: " ~ info ~ "; ");
 return out;
}
export function wingLiteSideO(context is Context, sid is Id, s is number, opt is map) returns map
{
 const wing = wlFind(context, s);
 wlGuard(context, wing, s);
 const t = wlTools(context, sid + "t");
 if (s < 0) opTransform(context, sid + "tm", { "bodies" : qUnion([t.cheek, t.bulge, t.socket, t.pocket]), "transform" : mirX() });
 const W = qContainsPoint(qBodyType(qEverything(EntityType.BODY), BodyType.SOLID), wingPoint(s) * millimeter);
 const cutW = function(bid, tool, what)
 {
 try { opBoolean(context, bid, { "tools" : tool, "targets" : W, "operationType" : BooleanOperationType.SUBTRACTION }); }
 catch (e) { throw regenError("Wing lite " ~ wlSide(s) ~ ": " ~ what ~ " cut failed: " ~ toString(e)); }
 if (size(evaluateQuery(context, W)) != 1) throw regenError("Wing lite " ~ wlSide(s) ~ ": the wing is not one solid after the " ~ what);
 };
 const rnd = function(rid, edges, rs, what)
 {
 if (!opt.soft) return wlRound(context, rid, edges, rs, what);
 var r = -1;
 try { r = wlRound(context, rid, edges, rs, what); }
 catch (e) { var pv = "";  try silent { pv = getVariable(context, "gbgWlSoft"); }  setVariable(context, "gbgWlSoft", pv ~ toString(e) ~ "; "); }
 return r;
 };
 try { opBoolean(context, sid + "b0", { "tools" : t.cheek, "targets" : wing, "operationType" : BooleanOperationType.SUBTRACTION }); }
 catch (e) { throw regenError("Wing lite " ~ wlSide(s) ~ ": cheek cut failed: " ~ toString(e)); }
 try { opBoolean(context, sid + "b1", { "tools" : qUnion([wing, t.bulge]), "operationType" : BooleanOperationType.UNION }); }
 catch (e) { throw regenError("Wing lite " ~ wlSide(s) ~ ": bulge union failed: " ~ toString(e)); }
 one(context, W, "Wing lite " ~ wlSide(s) ~ ": wing after the bulge");
 const bulgeF = qUnion([qCreatedBy(sid + "t" + "bl", EntityType.FACE), qCreatedBy(sid + "b1", EntityType.FACE)]);
 var cross = [];  var rX = 0;  var cxt = "";
 const cross0 = wlCross(context, one(context, W, "wing"), bulgeF, s, wlSide(s) ~ " crossing after the union");
 if (!opt.crossAfter) { cross = cross0;  if (size(cross) > 0) { const c = wlRoundCross(context, sid + "rx", cross, wlSide(s) ~ " bulge crossing", s);  rX = c.r;  cxt = c.txt; } }
 cutW(sid + "b2", t.socket, "socket");
 const sockF = qUnion([qCreatedBy(sid + "t" + "sk", EntityType.FACE), qCreatedBy(sid + "b2", EntityType.FACE)]);
 if (opt.crossAfter)
 {
 cross = wlCross(context, one(context, W, "wing"), bulgeF, s, wlSide(s) ~ " crossing after the socket");
 if (size(cross) > 0) { const c = wlRoundCross(context, sid + "rx", cross, wlSide(s) ~ " bulge crossing (after the socket)", s);  rX = c.r;  cxt = c.txt; }
 }
 var mouth = [];  var mseams = 0;
 for (var e in wlBorder(context, one(context, W, "wing"), sockF, false)) { if (edgeDihedral(context, e) < 10) { mseams += 1;  continue; }  mouth = append(mouth, e); }
 const rM = rnd(sid + "rm", mouth, WL_MOUTH_RS, wlSide(s) ~ " socket mouth");
 cutW(sid + "b3", t.pocket, "bolt pocket");
 const pockF = qUnion([qCreatedBy(sid + "t" + "bpk", EntityType.FACE), qCreatedBy(sid + "b3", EntityType.FACE)]);
 var pm = [];
 for (var e in wlBetween(context, one(context, W, "wing"), pockF, sockF)) { var cv = EdgeConvexityType.CONCAVE;  try silent { cv = evEdgeConvexity(context, { "edge" : e }); }  if (cv == EdgeConvexityType.CONVEX) pm = append(pm, e); }
 const rP = rnd(sid + "rp", pm, WL_POCKET_RS, wlSide(s) ~ " bolt pocket mouth");
 var rims = [];
 try { rims = pinHolesR(context, sid + "pin", one(context, W, "wing"), s, false); }
 catch (e) { throw regenError("Wing lite " ~ wlSide(s) ~ ": pin holes failed: " ~ toString(e)); }
 const rR = rnd(sid + "rr", rims, WL_RIM_RS, wlSide(s) ~ " spot-face rims");
 const pinF = qCreatedBy(sid + "pin", EntityType.FACE);
 const pe = wlBetween(context, one(context, W, "wing"), pinF, sockF);
 const rE = rnd(sid + "re", pe, WL_PIN_RS, wlSide(s) ~ " pin hole entries");
 const wf = one(context, W, "Wing lite " ~ wlSide(s) ~ ": finished wing");
 return { "wing" : wf, "info" : wlSide(s) ~ ": crossing " ~ size(cross) ~ " edges R" ~ rX ~ " [" ~ cxt ~ "]" ~ (opt.crossAfter ? " (after the socket)" : "") ~ ", mouth " ~ size(mouth) ~ " R" ~ rM ~ " (" ~ mseams ~ " flare seams), pocket mouth " ~ size(pm) ~ " R" ~ rP ~ ", pin entries " ~ size(pe) ~ " R" ~ rE ~ ", rims " ~ size(rims) ~ " R" ~ rR ~ "; " };
}
const STUB_SEC = [
 [197.0, [[-6.0, 48.0], [-10.4, 48.0], [-14.8, 48.0], [-19.2, 48.0], [-17.5, 45.3], [-14.8, 41.9], [-12.3, 38.3], [-10.1, 34.4], [-8.3, 30.4], [-6.7, 26.3], [-5.5, 22.2], [-3.2, 19.1], [-2.8, 14.8], [-2.5, 10.4], [-2.6, 6.0], [-2.8, 1.6], [-3.3, -2.7], [-4.1, -7.1], [-5.1, -11.3], [-4.6, -14.3], [-0.2, -14.3], [4.2, -14.3], [8.6, -14.3], [12.6, -12.9], [14.1, -8.8], [15.0, -4.5], [15.6, -0.2], [16.0, 4.2], [16.1, 8.5], [16.0, 12.9], [15.6, 17.3], [15.0, 21.6], [14.1, 25.9], [13.0, 30.2], [11.7, 34.4], [10.1, 38.5], [8.2, 42.4], [6.2, 46.3], [2.8, 48.0], [-1.6, 48.0]]],
 [205.0, [[-6.0, 48.0], [-10.6, 48.0], [-15.1, 48.0], [-19.7, 48.0], [-17.0, 44.8], [-14.2, 41.2], [-11.4, 39.3], [-10.5, 35.0], [-8.5, 30.9], [-6.8, 26.6], [-5.1, 22.8], [-2.2, 21.3], [-4.6, 17.5], [-4.1, 13.0], [-3.9, 8.4], [-4.1, 3.8], [-4.7, -0.7], [-5.6, -5.2], [-6.9, -9.6], [-6.5, -13.9], [-2.2, -14.3], [2.4, -14.3], [7.0, -14.3], [11.5, -13.8], [13.8, -10.1], [14.8, -5.6], [15.5, -1.1], [15.9, 3.5], [16.1, 8.0], [16.0, 12.6], [15.7, 17.2], [15.0, 21.7], [14.1, 26.2], [12.9, 30.6], [11.4, 34.9], [8.4, 37.3], [8.6, 41.8], [6.5, 45.8], [3.1, 48.0], [-1.4, 48.0]]],
 [215.0, [[-6.0, 48.0], [-10.6, 48.0], [-15.1, 48.0], [-19.7, 48.0], [-17.1, 44.8], [-14.3, 41.2], [-11.4, 39.4], [-10.5, 35.1], [-8.5, 30.9], [-6.9, 26.7], [-5.1, 22.8], [-2.2, 21.3], [-4.6, 17.5], [-4.1, 13.0], [-3.9, 8.4], [-4.1, 3.8], [-4.7, -0.7], [-5.6, -5.2], [-6.9, -9.6], [-6.5, -13.9], [-2.2, -14.3], [2.4, -14.3], [7.0, -14.3], [11.5, -13.8], [13.8, -10.1], [14.8, -5.6], [15.5, -1.1], [15.9, 3.4], [16.1, 8.0], [16.0, 12.6], [15.7, 17.1], [15.0, 21.7], [14.1, 26.1], [12.9, 30.6], [11.4, 34.9], [8.4, 37.2], [8.6, 41.7], [6.5, 45.8], [3.1, 48.0], [-1.4, 48.0]]],
 [230.0, [[-6.0, 48.0], [-10.6, 48.0], [-15.2, 48.0], [-19.7, 48.0], [-17.1, 44.8], [-14.3, 41.2], [-11.5, 39.4], [-10.6, 35.1], [-8.6, 31.0], [-6.9, 26.7], [-5.2, 22.8], [-2.3, 21.3], [-4.7, 17.6], [-4.2, 13.0], [-4.0, 8.4], [-4.2, 3.9], [-4.8, -0.7], [-5.7, -5.1], [-7.0, -9.5], [-6.6, -13.9], [-2.3, -14.3], [2.3, -14.3], [6.9, -14.3], [11.4, -13.9], [13.8, -10.2], [14.8, -5.7], [15.5, -1.2], [15.9, 3.4], [16.1, 7.9], [16.0, 12.5], [15.7, 17.1], [15.0, 21.6], [14.1, 26.1], [12.9, 30.5], [11.4, 34.8], [8.3, 37.2], [8.5, 41.7], [6.4, 45.7], [3.2, 48.0], [-1.4, 48.0]]],
 [245.0, [[-6.0, 48.0], [-10.6, 48.0], [-15.2, 48.0], [-19.7, 48.0], [-17.2, 44.8], [-14.4, 41.2], [-11.5, 39.4], [-10.6, 35.1], [-8.6, 31.0], [-7.0, 26.7], [-5.2, 22.8], [-2.3, 21.3], [-4.7, 17.5], [-4.2, 13.0], [-4.0, 8.4], [-4.2, 3.8], [-4.8, -0.7], [-5.7, -5.2], [-7.0, -9.6], [-6.6, -14.0], [-2.2, -14.3], [2.3, -14.3], [6.9, -14.3], [11.4, -13.8], [13.8, -10.1], [14.8, -5.7], [15.5, -1.1], [15.9, 3.4], [16.1, 8.0], [16.0, 12.6], [15.7, 17.1], [15.0, 21.7], [14.1, 26.1], [12.8, 30.4], [11.4, 34.8], [8.3, 37.1], [8.5, 41.6], [6.4, 45.7], [3.2, 48.0], [-1.4, 48.0]]],
 [260.0, [[-6.0, 48.0], [-10.6, 48.0], [-15.2, 48.0], [-19.7, 48.0], [-17.2, 44.9], [-14.4, 41.2], [-11.6, 39.4], [-10.7, 35.1], [-8.7, 31.0], [-7.0, 26.7], [-5.3, 22.8], [-2.4, 21.3], [-4.8, 17.5], [-4.3, 13.0], [-4.0, 8.4], [-4.2, 3.8], [-4.8, -0.7], [-5.7, -5.2], [-7.1, -9.6], [-6.6, -14.0], [-2.3, -14.3], [2.3, -14.3], [6.9, -14.3], [11.4, -13.8], [13.8, -10.2], [14.8, -5.7], [15.5, -1.2], [15.9, 3.4], [16.1, 8.0], [16.0, 12.5], [15.7, 17.1], [15.0, 21.6], [14.1, 26.1], [12.8, 30.3], [11.3, 34.7], [8.3, 37.1], [8.5, 41.6], [6.4, 45.6], [3.2, 48.0], [-1.4, 48.0]]],
 [275.0, [[-6.0, 48.0], [-10.4, 48.0], [-14.8, 48.0], [-19.2, 48.0], [-17.8, 45.5], [-15.1, 42.0], [-12.6, 38.4], [-10.5, 34.6], [-8.6, 30.6], [-7.0, 26.5], [-5.8, 22.3], [-4.9, 18.1], [-4.4, 13.7], [-4.1, 9.3], [-4.2, 4.9], [-4.7, 0.6], [-5.5, -3.7], [-6.6, -7.9], [-7.4, -12.2], [-4.4, -14.3], [-0.0, -14.3], [4.4, -14.2], [8.7, -14.3], [12.7, -12.9], [14.1, -8.8], [15.0, -4.5], [15.6, -0.1], [16.0, 4.2], [16.1, 8.6], [16.0, 13.0], [15.6, 17.4], [15.0, 21.7], [14.1, 26.0], [12.8, 30.0], [11.5, 34.1], [10.0, 38.2], [8.1, 42.2], [6.1, 46.1], [2.8, 48.0], [-1.6, 48.0]]],
 [290.0, [[-6.0, 48.0], [-10.4, 48.0], [-14.7, 48.0], [-19.1, 48.0], [-17.9, 45.5], [-15.2, 42.1], [-12.7, 38.5], [-10.6, 34.7], [-8.7, 30.8], [-7.2, 26.7], [-5.9, 22.5], [-5.0, 18.3], [-4.5, 13.9], [-4.179, 10.0], [-4.2, 9.6], [-4.3, 5.2], [-4.7, 0.9], [-5.5, -3.4], [-6.6, -7.7], [-7.5, -11.9], [-6.0, -14.275], [-4.8, -14.3], [-0.4, -14.3], [4.0, -14.2], [8.3, -14.2], [12.3, -12.9], [13.8, -8.8], [14.7, -4.5], [15.3, -0.2], [15.7, 4.1], [15.8, 8.5], [15.7, 12.9], [15.3, 17.2], [14.7, 21.5], [13.9, 25.8], [12.8, 30.0], [11.4, 34.2], [9.9, 38.3], [8.1, 42.3], [6.1, 46.1], [2.7, 48.0], [-1.6, 48.0]]],
 [305.0, [[-6.0, 48.0], [-10.4, 48.0], [-14.7, 48.0], [-19.1, 48.0], [-18.0, 45.6], [-15.3, 42.1], [-12.8, 38.6], [-10.6, 34.8], [-8.8, 30.8], [-7.2, 26.7], [-6.0, 22.6], [-5.1, 18.3], [-4.5, 14.0], [-4.228, 10.0], [-4.2, 9.6], [-4.3, 5.2], [-4.8, 0.9], [-5.6, -3.4], [-6.6, -7.6], [-7.5, -11.9], [-6.0, -14.266], [-4.9, -14.3], [-0.5, -14.2], [3.9, -14.2], [8.2, -14.2], [12.2, -12.9], [13.7, -8.8], [14.6, -4.6], [15.2, -0.2], [15.6, 4.1], [15.8, 8.5], [15.7, 12.8], [15.3, 17.2], [14.7, 21.5], [13.8, 25.8], [12.7, 30.0], [11.4, 34.2], [9.9, 38.3], [8.0, 42.2], [6.0, 46.1], [2.7, 48.0], [-1.6, 48.0]]],
 [320.0, [[-6.0, 48.0], [-10.4, 48.0], [-14.7, 48.0], [-19.1, 48.0], [-18.1, 45.6], [-15.3, 42.2], [-12.9, 38.6], [-10.7, 34.8], [-8.8, 30.9], [-7.3, 26.8], [-6.0, 22.6], [-5.1, 18.3], [-4.6, 14.0], [-4.277, 10.0], [-4.3, 9.6], [-4.4, 5.3], [-4.8, 0.9], [-5.6, -3.4], [-6.7, -7.6], [-7.6, -11.8], [-6.0, -14.256], [-4.9, -14.3], [-0.6, -14.2], [3.8, -14.2], [8.2, -14.2], [12.2, -12.9], [13.6, -8.9], [14.6, -4.6], [15.2, -0.3], [15.5, 4.1], [15.7, 8.4], [15.6, 12.8], [15.2, 17.1], [14.6, 21.5], [13.8, 25.8], [12.7, 30.0], [11.4, 34.1], [9.8, 38.2], [8.0, 42.2], [6.0, 46.1], [2.7, 48.0], [-1.6, 48.0]]],
 [335.0, [[-6.0, 48.0], [-10.3, 48.0], [-14.6, 48.0], [-19.0, 48.0], [-18.2, 45.8], [-15.5, 42.4], [-13.1, 38.9], [-10.9, 35.1], [-9.0, 31.2], [-7.5, 27.2], [-6.2, 23.1], [-5.2, 18.9], [-4.7, 14.6], [-4.3, 10.3], [-4.4, 6.0], [-4.8, 1.7], [-5.5, -2.6], [-6.5, -6.8], [-7.3, -11.0], [-4.7, -13.5], [-0.4, -13.4], [3.9, -13.4], [8.3, -13.4], [12.2, -12.2], [13.8, -8.2], [14.6, -4.0], [15.2, 0.3], [15.5, 4.6], [15.7, 8.9], [15.5, 13.3], [15.1, 17.6], [14.5, 21.8], [13.7, 26.1], [12.6, 30.3], [11.2, 34.4], [9.7, 38.4], [7.9, 42.3], [5.9, 46.2], [2.6, 48.0], [-1.7, 48.0]]],
 [345.0, [[-6.0, 48.0], [-10.2, 48.0], [-14.4, 48.0], [-18.6, 48.0], [-18.6, 46.2], [-16.0, 42.9], [-13.5, 39.6], [-11.4, 36.0], [-9.5, 32.2], [-7.9, 28.3], [-6.6, 24.4], [-5.6, 20.3], [-4.9, 16.2], [-4.5, 12.0], [-4.4, 7.8], [-4.6, 3.6], [-5.1, -0.5], [-5.9, -4.6], [-6.5, -8.7], [-3.9, -11.2], [0.3, -11.2], [4.5, -11.1], [8.7, -11.1], [12.6, -9.9], [14.2, -6.2], [14.9, -2.0], [15.4, 2.1], [15.6, 6.3], [15.6, 10.5], [15.4, 14.7], [14.9, 18.8], [14.3, 23.0], [13.4, 27.1], [12.3, 31.1], [11.0, 35.1], [9.4, 39.0], [7.6, 42.8], [5.7, 46.5], [2.4, 48.0], [-1.8, 48.0]]]];
function stubWing(context is Context, id is Id, s is number) returns Query
{
 var profs = [];  var sks = [];
 for (var i = 0; i < size(STUB_SEC); i += 1)
 {
 const z = STUB_SEC[i][0];
 const sk = newSketchOnPlane(context, id + ("p" ~ i), { "sketchPlane" : plane(v3(0, 0, z), vector(0, 0, 1), vector(1, 0, 0)) });
 var sp = [];
 for (var p in STUB_SEC[i][1]) { const w = QS(p[0], p[1], z);  sp = append(sp, vector(w[0], w[1]) * millimeter); }
 sp = append(sp, sp[0]);
 skFitSpline(sk, "sp", { "points" : sp });
 skSolve(sk);
 profs = append(profs, qSketchRegion(id + ("p" ~ i)));  sks = append(sks, qCreatedBy(id + ("p" ~ i), EntityType.BODY));
 }
 opLoft(context, id + "lf", { "profileSubqueries" : profs, "bodyType" : ToolBodyType.SOLID });
 opDeleteBodies(context, id + "d", { "entities" : qUnion(sks) });
 if (s < 0) opTransform(context, id + "m", { "bodies" : solids(context, id + "lf"), "transform" : mirX() });
 return oneBody(context, id + "lf", "stub wing");
}
function rayD(context is Context, body is Query, s is number, d0 is number, t is number, z is number, dir is number) returns number
{
 const o = QS(d0, t, z);
 const dv = dirD() * dir;
 const h = evRaycast(context, { "entities" : body, "ray" : line(vector(s * o[0], o[1], o[2]) * millimeter, vector(s * dv[0], dv[1], dv[2])) });
 if (size(h) == 0) return -999;
 var best = h[0];  for (var x in h) if (x.distance < best.distance) best = x;
 const p = best.intersection / millimeter;
 return roundToPrecision(toS(vector(s * p[0], p[1], p[2]))[0], 2);
}
annotation { "Feature Type Name" : "GbG l58w stub" }
export const gbgL58wStub = defineFeature(function(context is Context, id is Id, definition is map)
 precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
 {
 const zt = [300.0, 310.0, 315.0, 320.0, 325.0];
 const zi = [200.0, 230.0, 260.0, 290.0, 320.0];
 var out = "";
 for (var s in [1, -1])
 {
 const w0 = stubWing(context, id + ("w" ~ (s > 0 ? "L" : "R")), s);
 var before = "";  for (var z in zi) before = before ~ rayD(context, w0, s, -60, 10, z, 1) ~ " ";
 var res = "";
 try
 {
 const r = wingLiteSideO(context, id + ("t" ~ (s > 0 ? "L" : "R")), s, { "crossAfter" : s < 0, "soft" : true });
 res = r.info ~ " vol " ~ roundToPrecision(evVolume(context, { "entities" : r.wing }) / millimeter ^ 3, 0) ~ " bb " ~ bboxStr(context, r.wing);
 var inner = "";  for (var z in zi) inner = inner ~ rayD(context, r.wing, s, -60, 10, z, 1) ~ " ";
 var outer = "";  for (var z in zt) outer = outer ~ "z" ~ z ~ ":" ~ rayD(context, r.wing, s, 60, 5, z, -1) ~ " ";
 res = res ~ " | inner d@t10 before [" ~ before ~ "] after [" ~ inner ~ "] | outer d@t5 " ~ outer;
 if (s > 0)
 {
 const plug = plugBody(context, id + "plug", PLUG_T0, 0.0, false);
 opTransform(context, id + "plugs", { "bodies" : plug, "transform" : shearS() });
 res = res ~ " | FIT plug+0 [" ~ overlapInfo(context, id + "ov0", plug, r.wing) ~ "]";
 const ctl = plugBody(context, id + "ctl", PLUG_T0, 0.6, false);
 opTransform(context, id + "ctls", { "bodies" : ctl, "transform" : shearS() });
 res = res ~ " | CTL plug+0.6 [" ~ overlapInfo(context, id + "ov1", ctl, r.wing) ~ "]";
 }
 }
 catch (e) { res = "THROW " ~ toString(e); }
 out = out ~ " ##CASE " ~ (s > 0 ? "L(before)" : "R(after)") ~ ": " ~ res;
 }
 var cr = "";  try silent { cr = getVariable(context, "gbgWlCross"); }
 var sf = "";  try silent { sf = getVariable(context, "gbgWlSoft"); }
 var pins = "";  try silent { pins = getVariable(context, "gbgPins"); }
 var sk = "";  try silent { sk = getVariable(context, "gbgSkipped"); }
 const ch = splitIntoCharacters(out ~ " ##CROSS " ~ cr ~ " ##SOFT " ~ sf ~ " ##SKIPPED " ~ sk ~ " ##PINS " ~ pins);
 var k = 0;
 for (var i = 0; i < size(ch); i += 250)
 {
 var piece = "";
 for (var j = i; j < min(i + 250, size(ch)); j += 1) piece = piece ~ ch[j];
 try { throw regenError("SO" ~ (k < 10 ? "0" : "") ~ k ~ " " ~ piece); } catch (e) { }
 k += 1;
 }
 throw regenError("STUBEND " ~ k ~ " pieces");
 }, { "caseN" : -1 });
