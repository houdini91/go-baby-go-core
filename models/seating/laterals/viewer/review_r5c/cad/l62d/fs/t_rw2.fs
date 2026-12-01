FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
export const P0 = [131.3, 80.7]; export const AXH = [0.79577626, 0.60559074]; export const TH = [-0.6083053, 0.79370313];
export const D_SHIFT = 2.0;
export const Z0 = 227.8; export const SHEAR = [0.8 / 32.9, 2.7 / 32.9]; export const ZREF = 244.25;
export const LD = 0.0565; export const LT = 0.069; export const ZC = 227.0;
export const T_FRONT = -14.27;
export const XD = [2.5, 19.5]; export const XZ = [210.0, 300.0]; export const XT_END = 10.0;
export const XDC = 11.0; export const XA = 8.5; export const XZC = 255.0;
export const XCLR = 0.35; export const LIPC = 0.25; export const WEDGE = 1.5; export const WEDGE_L = 6.0;
export const SOCK_T0 = -30.0; export const ROOF_T0 = 6.0; export const ROOF_RAMP = 3.0; export const ROOF_RR = 2.0; export const ROOF_ANG = 46.0;
export function v3(x, y, z) returns Vector { return vector(x, y, z) * millimeter; }
export function r1(x) returns number { return roundToPrecision(x, 1); }
export function solids(context is Context, of is Id) returns Query { return qBodyType(qCreatedBy(of, EntityType.BODY), BodyType.SOLID); }
export function oneBody(context is Context, of is Id, what is string) returns Query
{
const b = evaluateQuery(context, solids(context, of));
if (size(b) != 1) throw regenError(what ~ ": expected 1 solid, found " ~ size(b));
return b[0];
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
const bx = P0[0] + D_SHIFT * AXH[0] + (ZREF - Z0) * SHEAR[0]; const by = P0[1] + D_SHIFT * AXH[1] + (ZREF - Z0) * SHEAR[1];
const rx = p[0] - bx; const ry = p[1] - by;
const det = AXH[0] * TH[1] - TH[0] * AXH[1];
const d = (rx * TH[1] - TH[0] * ry) / det; const t = (AXH[0] * ry - rx * AXH[1]) / det;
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
export const SEAM = 0.40; export const SEAM_T = [-14.3, -13.8]; export const SEAM_DSTEP = [9.0, 10.0]; export const SEAM_ARM_D = -7.6; export const SEAM_ARM_T = -20.0;
export const SEAM_EDGE_R = [1.5];
export const WEBS = [[235.8, 240.1], [247.9, 252.2]]; export const WEB_T = [-15.0, -5.0]; export const WEB_CLR = 0.3;
export const RIB_T0 = -14.7; export const RIB_T1 = -5.45;
export const CAP_T1 = -15.0; export const CAP_TH = 2.0; export const RIB_LO = XD[1] - CAP_TH - 8.9 - 0.2; export const WEB_FLOOR = 5.3;
export const RE_FIT = [21.36, -15.70];
export function hsBox(context is Context, id is Id, o is Vector, n is Vector, L is number) returns Query
{
const x = normalize(cross(n, abs(n[2]) < 0.9 ? vector(0, 0, 1) : vector(1, 0, 0)));
fCuboid(context, id, { "corner1" : vector(-L, -L, 0) * millimeter, "corner2" : vector(L, L, L) * millimeter });
opTransform(context, id + "x", { "bodies" : qCreatedBy(id, EntityType.BODY), "transform" : toWorld(coordSystem(o * millimeter, x, n)) });
return qCreatedBy(id, EntityType.BODY);
}
export function reSector(context is Context, id is Id, boxes is array, k is Query) returns Query
{
opBoolean(context, id + "i", { "tools" : qUnion(boxes), "operationType" : BooleanOperationType.INTERSECTION });
const q = qBodyType(qUnion(concatenateArrays([boxes, [qCreatedBy(id + "i", EntityType.BODY)]])), BodyType.SOLID);
setVariable(context, "gbgReStage", "sector " ~ size(evaluateQuery(context, q)) ~ " solids");
if (size(evaluateQuery(context, q)) != 1) throw regenError("rib end: sector " ~ toString(id) ~ " is " ~ size(evaluateQuery(context, q)) ~ " solids");
opBoolean(context, id + "k", { "tools" : k, "targets" : q, "operationType" : BooleanOperationType.SUBTRACTION });
return q;
}
export function ribEndTools(context is Context, id is Id, body is Query, zw is number, s is number) returns Query
{
const ez = vector(0, 0, 1); const D = dirD();
const pr = QS(RE_FIT[0] + 1.06, RE_FIT[1] + 1.06, zw + s * 3.0);
var cyl = undefined; var rf = undefined;
for (var f in evaluateQuery(context, qWithinRadius(qOwnedByBody(body, EntityType.FACE), pr * millimeter, 0.6 * millimeter)))
{
var sd = undefined; try silent { sd = evSurfaceDefinition(context, { "face" : f }); }
if (sd is Cylinder && abs(sd.radius / millimeter - SEAM_EDGE_R[0]) < 0.02) { cyl = sd; rf = f; }
}
setVariable(context, "gbgReStage", "round " ~ (cyl != undefined));
if (cyl == undefined) throw regenError("rib end z " ~ zw ~ ": no seam round (Cylinder R" ~ SEAM_EDGE_R[0] ~ ") within 0.6 of S " ~ r1(RE_FIT[0] + 1.06) ~ " " ~ r1(RE_FIT[1] + 1.06));
const R = cyl.radius / millimeter; const org = cyl.coordSystem.origin / millimeter; var a = cyl.coordSystem.zAxis;
const O = org + a * ((zw + s * R - org[2]) / a[2]);
var nr = normalize(cross(D, leanV() + ez)); if (dot(nr, dirT()) < 0) nr = -nr;
const tP = SEAM_T[1] - SEAM;
const er = dot(O - QS(20.0, tP, zw), nr) + R;
setVariable(context, "gbgReStage", "rear off " ~ roundToPrecision(er, 4));
if (abs(er) > 0.02) throw regenError("rib end z " ~ zw ~ ": the seam round is not tangent to the rear face S t' " ~ tP ~ " (off " ~ roundToPrecision(er, 3) ~ ")");
var nt = undefined; var nOther = 0;
for (var f in evaluateQuery(context, qAdjacent(rf, AdjacencyType.EDGE, EntityType.FACE)))
{
var sd = undefined; try silent { sd = evSurfaceDefinition(context, { "face" : f }); }
if (!(sd is Plane)) { nOther += 1; continue; }
const tp = evFaceTangentPlane(context, { "face" : f, "parameter" : vector(0.5, 0.5) });
if (abs(dot(tp.normal, a)) > 0.05 || dot(tp.normal, nr) > 0.9) continue;
if (abs(dot(O - tp.origin / millimeter, tp.normal) + R) < 0.02) nt = tp.normal;
}
setVariable(context, "gbgReStage", "top " ~ (nt != undefined) ~ " nonplanar " ~ nOther);
if (nt == undefined) throw regenError("rib end z " ~ zw ~ ": no planar top tangent to the seam round (" ~ nOther ~ " non-planar neighbours)");
var et = normalize(cross(nt, ez)); if (dot(et, dirT()) > 0) et = -et;
const sl = -s * ez;
if (dot(a, sl) < 0) a = -a;
var m1 = normalize(cross(D, nr)); if (dot(m1, sl) < 0) m1 = -m1;
var m2 = normalize(cross(et, nt)); if (dot(m2, sl) < 0) m2 = -m2;
tipBox(context, id + "pa", XD[1], 40.0, -40.0, 20.0, zw - 20.0, zw + 20.0);
opTransform(context, id + "pas", { "bodies" : qCreatedBy(id + "pa" + "b", EntityType.BODY), "transform" : shearS() });
cylAx(context, id + "c1", O - D * 6.0, O + D * 0.5, R);
const t1 = reSector(context, id + "t1", [hsBox(context, id + "h1a", O, -D, 2.5), hsBox(context, id + "h1b", O, nr, 2.5), hsBox(context, id + "h1c", O, m1, 2.5), qCreatedBy(id + "pa" + "b", EntityType.BODY)], qCreatedBy(id + "c1", EntityType.BODY));
opSphere(context, id + "s1", { "center" : O * millimeter, "radius" : R * millimeter });
const ts = reSector(context, id + "ts", [hsBox(context, id + "h2a", O, D, 2.5), hsBox(context, id + "h2b", O, -et, 2.5), hsBox(context, id + "h2c", O, a, 2.5)], qCreatedBy(id + "s1", EntityType.BODY));
cylAx(context, id + "c2", O - et * 0.5, O + et * 1.5, R);
const t2 = reSector(context, id + "t2", [hsBox(context, id + "h3a", O, et, 1.0), hsBox(context, id + "h3b", O, nt, 2.5), hsBox(context, id + "h3c", O, m2, 2.5)], qCreatedBy(id + "c2", EntityType.BODY));
setVariable(context, "gbgReStage", "done");
return qUnion([t1, ts, t2]);
}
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
export const WL_CL = [[7.0, 30.0], [5.0, 10.0], [5.0, -10.0]];
export const WL_NQ = 8; export const WL_NS = 24; export const WL_NT = 40;
export function wlProfile(context is Context, id is Id, st is array) returns Query
{
const z = st[0]; const pts = st[1];
const sk = newSketchOnPlane(context, id, { "sketchPlane" : plane(v3(0, 0, z), vector(0, 0, 1), vector(1, 0, 0)) });
var sp = [];
for (var p in pts) { const w = QS(p[0], p[1], z); sp = append(sp, vector(w[0], w[1]) * millimeter); }
skFitSpline(sk, "sp", { "points" : sp });
var prev = sp[size(sp) - 1];
for (var i = 0; i < size(WL_CL); i += 1)
{
const w = QS(WL_CL[i][0], WL_CL[i][1], z); const q = vector(w[0], w[1]) * millimeter;
skLineSegment(sk, "c" ~ i, { "start" : prev, "end" : q });
prev = q;
}
skLineSegment(sk, "cz", { "start" : prev, "end" : sp[0] });
skSolve(sk);
return qSketchRegion(id);
}
export function wlBulge(context is Context, id is Id) returns Query
{
var profs = []; var sks = []; var rg = "";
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
const kR = tan(ROOF_ANG * degree); const mL = kR / (1 - LD * kR); const mR = kR / (1 + LD * kR);
const xL = -a * mL / sqrt(1 + mL * mL); const yL = a / sqrt(1 + mL * mL);
const xR = a * mR / sqrt(1 + mR * mR); const yR = a / sqrt(1 + mR * mR);
const xA = (yR - yL + mR * xR + mL * xL) / (mL + mR); const yA = yL + mL * (xA - xL);
const A = vector(xA, yA);
const uL = normalize(vector(xL, yL) - A); const uR = normalize(vector(xR, yR) - A);
const beta = acos(dot(uL, uR)) / 2;
const Lt = ROOF_RR / tan(beta);
const tR = A + uR * Lt; const tL = A + uL * Lt;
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
const yT = hz - a; const yB = -(hz - a); const rf = wlRoof(a);
var p = [];
for (var k = 0; k <= WL_NQ; k += 1) { const th = (-PI / 2) + (PI / 2) * k / WL_NQ; p = append(p, vector(a * cos(th * radian), yB + a * sin(th * radian))); }
for (var k = 1; k <= WL_NS; k += 1) p = append(p, vector(a, yB + (yT - yB) * k / (WL_NS + 1)));
for (var k = 0; k <= WL_NT; k += 1)
{
const th = PI * k / WL_NT; const rho = a + f * (wlRho(rf, th) - a);
p = append(p, vector(rho * cos(th * radian), yT + rho * sin(th * radian)));
}
for (var k = 1; k <= WL_NS; k += 1) p = append(p, vector(-a, yT - (yT - yB) * k / (WL_NS + 1)));
for (var k = 0; k < WL_NQ; k += 1) { const th = PI + (PI / 2) * k / WL_NQ; p = append(p, vector(a * cos(th * radian), yB + a * sin(th * radian))); }
return p;
}
export function standIn(context is Context, id is Id, withEnds is boolean) returns Query
{
tipBox(context, id + "a", 15.0, 22.86, -18.0, SEAM_T[1] - SEAM, 226.0, 262.0);
tipBox(context, id + "b", 15.0, XD[1], SEAM_T[1] - SEAM - 0.5, -5.0, 226.0, 262.0);
opTransform(context, id + "sh", { "bodies" : qCreatedBy(id, EntityType.BODY), "transform" : shearS() });
opBoolean(context, id + "u", { "tools" : qCreatedBy(id, EntityType.BODY), "operationType" : BooleanOperationType.UNION });
const body = qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID);
var re = [];
for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
{
const q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);
if (abs(q[0] - 22.86) < 0.05 && abs(q[1] - (SEAM_T[1] - SEAM)) < 0.05) re = append(re, e);
}
opFillet(context, id + "sr", { "entities" : qUnion(re), "radius" : SEAM_EDGE_R[0] * millimeter });
const T = id + "t";
for (var i = 0; i < size(WEBS); i += 1) tipBox(context, T + ("s" ~ i), WEB_FLOOR, 30.0, -19.0, RIB_T1 + 0.1, WEBS[i][0] - WEB_CLR, WEBS[i][1] + WEB_CLR);
tipBox(context, T + "rc", 20.9, 30.0, -19.0, -15.88, 220.0, 268.0);
opTransform(context, T + "sh", { "bodies" : qCreatedBy(T, EntityType.BODY), "transform" : shearS() });
var info = "";
if (withEnds)
{
const ce = [[WEBS[0][0] - WEB_CLR, -1], [WEBS[0][1] + WEB_CLR, 1], [WEBS[1][0] - WEB_CLR, -1], [WEBS[1][1] + WEB_CLR, 1]];
for (var k = 0; k < size(ce); k += 1)
{
var ok = false;
try silent { ribEndTools(context, T + ("re" ~ k), body, ce[k][0], ce[k][1]); ok = true; }
var stg = "?"; try silent { stg = getVariable(context, "gbgReStage"); }
info = info ~ (ok ? " ok" : " FAIL@" ~ stg);
if (!ok) try silent { opDeleteBodies(context, T + ("red" ~ k), { "entities" : qCreatedBy(T + ("re" ~ k), EntityType.BODY) }); }
}
}
setVariable(context, "gbgRibEnd", info ~ " (wc pending)");
opBoolean(context, id + "wc", { "tools" : qBodyType(qCreatedBy(T, EntityType.BODY), BodyType.SOLID), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
setVariable(context, "gbgRibEnd", info);
return body;
}
export function ribScan(context is Context, car is Query, mode is number) returns string
{
const ce = [[WEBS[0][0] - WEB_CLR, -1], [WEBS[0][1] + WEB_CLR, 1], [WEBS[1][0] - WEB_CLR, -1], [WEBS[1][1] + WEB_CLR, 1]];
const t0 = mode < 0 ? -16.1 : -15.75;
var out = "";
for (var c in ce)
{
const zw = c[0]; const s = c[1]; const za = min(zw - s * 0.3, zw + s * 2.4); const zb = max(zw - s * 0.3, zw + s * 2.4);
var n = 0; var w = "";
for (var e in evaluateQuery(context, qOwnedByBody(car, EntityType.EDGE)))
{
var q = [0, 0, 0]; var cv = false; var a = -1; var l = 0;
try silent { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX; q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); }
if (!cv || q[0] < 19.3 || q[0] > 23.6 || q[1] < t0 || q[1] > -13.6 || q[2] < za || q[2] > zb) continue;
try silent { a = edgeDihedral(context, e); l = evLength(context, { "entities" : e }) / millimeter; }
if (a >= 0 && a < 10) continue;
n += 1; if (n <= 5) w = w ~ " (" ~ r1(q[0]) ~ " " ~ r1(q[1]) ~ " " ~ r1(q[2]) ~ " L" ~ r1(l) ~ " " ~ round(a) ~ "d)";
}
var bl = "";
for (var f in evaluateQuery(context, qOwnedByBody(car, EntityType.FACE)))
{
var sd = undefined; var q = [0, 0, 0];
try silent { sd = evSurfaceDefinition(context, { "face" : f }); q = toS(evFaceTangentPlane(context, { "face" : f, "parameter" : vector(0.5, 0.5) }).origin / millimeter); }
if (q[0] < 19.3 || q[0] > 23.6 || q[1] < -16.1 || q[1] > -13.6 || q[2] < za || q[2] > zb) continue;
if (sd is Sphere) bl = bl ~ " S" ~ roundToPrecision(sd.radius / millimeter, 3);
else if (sd is Cylinder) bl = bl ~ " C" ~ roundToPrecision(sd.radius / millimeter, 3);
}
out = out ~ "\n   z " ~ zw ~ ": convex>=10deg " ~ n ~ w ~ " | blends" ~ bl;
}
return out;
}
export function wallCheck(context is Context, id is Id) returns string
{
const bl = wlBulge(context, id + "bl");
var side = [];
for (var f in evaluateQuery(context, qOwnedByBody(bl, EntityType.FACE)))
{
var sd = undefined; try silent { sd = evSurfaceDefinition(context, { "face" : f }); }
if (sd is Plane) continue;
var q = [0, 0, 0]; try silent { q = toS(evFaceTangentPlane(context, { "face" : f, "parameter" : vector(0.5, 0.5) }).origin / millimeter); }
if (q[0] > 9.0) side = append(side, f);
}
if (size(side) == 0) return "NO bulge side face";
const sq = qUnion(side);
const a = XA + XCLR; const hz = (XZ[1] - XZ[0]) / 2 + XCLR; const r0 = T_FRONT + ROOF_T0; const tA = XT_END - WEDGE_L;
var best = [99, 0, 0, 0]; var bestR = [99, 0, 0, 0]; var per = ""; var np = 0;
for (var t = T_FRONT + 3.05; t <= tA + 1e-6; t += 1.0)
{
const u = min(1, max(0, (t - r0) / ROOF_RAMP)); const fr = 3 * u * u - 2 * u * u * u;
var mt = 99;
for (var p in wlSecPts(a, hz, fr))
{
const d = p[0] + XDC; const z = p[1] + XZC;
if (!(d > 16 || z > 290)) continue;
if (d > 15 && t > -4.5 && t < 11 && z > 228 && z < 260) continue;
if (d > 15 && abs(t - 5.0) < 6.5 && (abs(z - 222.0) < 6.5 || abs(z - 266.0) < 6.5)) continue;
np += 1;
var dist = -1; try silent { dist = evDistance(context, { "side0" : sq, "side1" : QS(d, t, z) * millimeter }).distance / millimeter; }
if (dist < 0) continue;
mt = min(mt, dist);
if (d > 16 && dist < best[0]) best = [dist, d, t, z];
if (z > 290 && dist < bestR[0]) bestR = [dist, d, t, z];
}
per = per ~ " " ~ r1(t) ~ ":" ~ roundToPrecision(mt, 2);
}
var pr = "";
for (var v in [[26.54, -4.78, 288.79], [28.59, 2.85, 288.97], [26.19, -11.19, 288.97]])
{
var dist = -1; try silent { dist = evDistance(context, { "side0" : sq, "side1" : QS(v[0], v[1], v[2]) * millimeter }).distance / millimeter; }
pr = pr ~ " (" ~ v[0] ~ "," ~ v[1] ~ "," ~ v[2] ~ "):" ~ roundToPrecision(dist, 3);
}
return "side faces " ~ size(side) ~ ", points " ~ np ~ " | PARENT min " ~ roundToPrecision(best[0], 2) ~ " at S " ~ r1(best[1]) ~ " " ~ r1(best[2]) ~ " " ~ r1(best[3])
~ " | ROOF min " ~ roundToPrecision(bestR[0], 2) ~ " at S " ~ r1(bestR[1]) ~ " " ~ r1(bestR[2]) ~ " " ~ r1(bestR[3]) ~ "\n   per t' min:" ~ per ~ "\n   export-vertex probes:" ~ pr;
}
annotation { "Feature Type Name" : "GbG stub l62d" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
{
for (var m in [true, false])
{
var res = "THROW";
setVariable(context, "gbgRibEnd", "-");
try silent
{
const b = standIn(context, id + (m ? "w" : "c"), m);
res = "THROW in scan";
var v = -1; try silent { v = evVolume(context, { "entities" : b }) / millimeter ^ 3; }
res = "solids " ~ size(evaluateQuery(context, b)) ~ " vol " ~ roundToPrecision(v, 2) ~ " ends [" ~ getVariable(context, "gbgRibEnd") ~ "]" ~ ribScan(context, b, 1) ~ (m ? "\n   front-box CTL (t' from -16.1)" ~ ribScan(context, b, -1) : "");
opDeleteBodies(context, id + (m ? "wd" : "cd"), { "entities" : qCreatedBy(id + (m ? "w" : "c"), EntityType.BODY) });
}
var ri = ""; try silent { ri = getVariable(context, "gbgRibEnd"); }
println((m ? "RIBEND " : "CONTROL(no ends) ") ~ res ~ " || ends: " ~ ri);
}
var w = "THROW";
try silent { w = wallCheck(context, id + "wall"); }
println("WALL " ~ w);
}, { "caseN" : -1 });
