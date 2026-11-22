FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");

// ===================================================================================================================
// GoBabyGo SIDE PADS, ROUND 5c: mount X (closed exhaust socket), for GbG_chair_forth. Forked from gbg_sidepad_r5.fs (r5b).
// Spec: viewer/exhaust/ (X design document) + viewer/review_r5c/ACCEPTANCE.md. Wing: the leading edge gets a faired bulge with a
// stadium mouth into a CLOSED socket; the plug pushes in tilted 15 deg nose-up, the cam bosses turn it (push + rotate, then a
// pure rotation for the last PHI_ROT deg), two side teeth on the socket walls take the pull-out, a steel-spring catch in the
// floor blocks the rotate-back. Kit: the r5b arm, tenon, depth piece and pad, unchanged from the outside.
// Frames as r5: chair WORLD mm; F = v1.1 tip frame Q(d, t, z); S = F with the blade's lean removed (QS, shearS).
// ===================================================================================================================
export enum SidePadSide { annotation { "Name" : "Left (+x)" } LEFT, annotation { "Name" : "Right (-x)" } RIGHT, annotation { "Name" : "Both" } BOTH }
export enum SidePadArm { annotation { "Name" : "Short (pad drop 22)" } SHORT, annotation { "Name" : "Long (pad drop 44)" } LONG }
export enum SidePadKit { annotation { "Name" : "LOW (pad below the mount)" } LOW, annotation { "Name" : "HIGH (pad above the mount)" } HIGH }
export enum SidePadPadPos { annotation { "Name" : "Upper (+11)" } UPPER, annotation { "Name" : "Lower (-11)" } LOWER }
export enum SidePadTilt { annotation { "Name" : "0 deg" } T0, annotation { "Name" : "8 deg top in" } IN8, annotation { "Name" : "8 deg top out" } OUT8, annotation { "Name" : "15 deg top in" } IN15, annotation { "Name" : "15 deg top out" } OUT15 }
export enum SidePadFoam { annotation { "Name" : "5 mm" } F5, annotation { "Name" : "10 mm" } F10, annotation { "Name" : "20 mm (standard)" } F20, annotation { "Name" : "30 mm" } F30 }
export enum SidePadMode { annotation { "Name" : "Kit on" } ON, annotation { "Name" : "Kit off, blank cap fitted" } OFF_CAP, annotation { "Name" : "Kit off, notch open" } OFF_OPEN }
export enum SidePadView { annotation { "Name" : "Fitted on the chair" } FITTED, annotation { "Name" : "Print layout (one side) + latch coupon" } PRINT, annotation { "Name" : "All parts and variants (grid)" } ALL }
export enum XStop { annotation { "Name" : "Full build" } FULL, annotation { "Name" : "Debug: tools only" } TOOLS, annotation { "Name" : "Debug: stop after the bulge" } BULGE, annotation { "Name" : "Debug: stop after the socket" } SOCKET, annotation { "Name" : "Debug: stop after the notch" } NOTCH, annotation { "Name" : "Debug: stop before the rounds" } INSERTS, annotation { "Name" : "Debug: left side only (full, with rounds)" } LEFTFULL }
export enum SidePadCheck { annotation { "Name" : "Off" } OFF, annotation { "Name" : "Left side (40 settings)" } LEFT, annotation { "Name" : "Right side (40 settings)" } RIGHT }

// ---------------- chair / wing-tip frame (v1.1) ----------------
const P0 = [131.3, 80.7];  const AXH = [0.79577626, 0.60559074];  const TH = [-0.6083053, 0.79370313];
const D_SHIFT = 2.0;
const Z0 = 227.8;  const SHEAR = [0.8 / 32.9, 2.7 / 32.9];  const ZREF = 244.25;
const LD = 0.0565;  const LT = 0.069;  const ZC = 227.0;        // blade lean (measured on the original wing, gen_r5.py)
const C = 227.0;                                                // arm mount height (r5b arm path starts here)
const T_FRONT = -14.27;                                         // the wing's leading-edge face (S), measured on the original
// ---------------- mount X (S frame; plug local frame = S at the seated pose) ----------------
const XD = [-1.5, 15.5];  const XZ = [210.0, 300.0];  const XT_END = 10.0;     // plug 17 x 90 stadium, mouth to t' 10
const XDC = 7.0;  const XA = 8.5;  const XZC = 255.0;
const PIV = [-15.27, 304.0];                                    // pitch axis (along d'): t', z (just in front of the mouth's top)
const PHI0 = -15.0;  const PHI_ROT = -9.0;  const S_CAM = 12.0; // start tilt (nose up); push ends at PHI_ROT; push length
const NB1 = 2;  const NB2 = 3;                                  // poses: push + rotate (3 deg / 6 mm apart), pure rotation (3 deg apart): finer steps make near-coincident faces the boolean kernel rejects
const XCLR = 0.35;  const LIPC = 0.25;  const WEDGE = 1.5;  const WEDGE_L = 6.0;
const BOSS = [6.0, 255.0, 3.0, 2.5];                            // cam boss: t', z, r, proud of the wall
const BOSS_CLR = 0.25;
const TOOTH = [1.0, 9.0, 278.0, 288.0, 3.5];                    // side teeth: t' 1-9, z 278-288, 3.5 proud, 45 deg underside
const TOOTH_CLR = 0.25;
const CATCH = [1.5, 12.5, 2.0, 8.0, 3.0];                       // catch: d' 1.5-12.5, t' 2-8, drops 3.0 below the plug floor
const BULGE = 7.5;  const BULGE_Z = [199.0, 350.0];  const BULGE_IN = 0.4;  const BULGE_FIL = 4.0;   // spec starts at z 189.5: below z 199 the wing's inner corner meets the arm rest (no plain blade section to offset)
const BULGE_ST = [199.0, 202.0, 206.0, 210.0, 214.0, 220.0, 230.0, 240.0, 255.0, 270.0, 285.0, 298.0, 308.0, 318.0, 328.0, 338.0, 350.0];
const LIP_R = 3.0;
const SOCK_T0 = -30.0;  const ROOF_T0 = 5.0;                  // socket loft starts in front of the bulged face; teardrop roof starts 5 behind the mouth
const PIN_L = 29.0;                                             // Ø2 tenon pins
// ---------------- arm (v1.1 path) ----------------
const TAPER_T = -14.0;  const DC = 9.4;  const YEND = 35.0;
const ARM_W = 22.0;  const ARM_H = 31.0;  const ARM_H_END = 30.0;  const ARM_R = 10.5;  const GROW = 3.0;  const ROOT_R = 2.5;   // arm root round (the 22 x 31 arm leaves 2.5 of nose face on the long arm)
const YAX = YEND + GROW;
const DROPS = [22.0, 44.0];
// ---------------- joint ----------------
const TEN_W = 16.0;  const TEN_H = 24.0;  const TEN_L = 15.0;  const TEN_R = 3.0;  const JS_DX = 9.5;  const JGAP = 0.3;  const STEP_GAP = 0.1;
const TPIN = [[4.5, 9.0], [-4.5, 9.0], [4.5, -9.0], [-4.5, -9.0]];  const TPIN_R = 1.15;  const TPIN_IN = 16.5;  const TPIN_X0 = -13.0;   // pins x_e - 13 .. x_e + 16 (13 in the tenon, 16 in the arm)
// ---------------- depth piece + pad mount ----------------
const XS = 104.0;                                               // D0: pad back x 104 (the one depth piece; width set by the foam)
const PAD_OFF = 11.0;                                           // pad screw positions: pad centre = arm axis +- 11
const FLARE_L = 22.0;  const FOOT_Y = [19.0, 46.0];  const FOOT_HZ = 24.0;  const FOOT_R = 10.0;
const DV = [9.0, 12.0, 2.5];                                    // dovetail rail: root width, top width (z), height
const DV_CL = 0.15;  const DV_FRONT = 22.0;                     // groove clearance per side; groove closed in front of y 22 (the stop)
const PS_Y = 32.5;  const SNAP_Y = [44.3, 45.8];  const SNAP_H = 0.4;     // pad screw y; rail snap bump (y, height) into a groove-floor notch                                              // pad screw y (foot centre)
// ---------------- pad ----------------
const PAD_Y0 = -27.0;  const PAD_Y1 = 55.0;  const PAD_H = 80.0;  const SHELL_T = 4.5;
const A_REF = 85.0;  const B_REF = 88.0;  const YC_REF = 34.0;  const WRAP = 0.7;  const SE_P = 4.0;
const GROOVE = [3.2, 7.6];  const GROOVE_D = 2.5;               // cover groove in the back face (3 mm neoprene, one layer, squeezed to 2.4)
const RING = [5.6, 7.6, 2.1];  const BARB = 0.4;  const UNDERCUT = 8.0;  // ring band, snap barb into an undercut to 8.0
const COVER_T = 3.0;
// ---------------- fits (P1S / PETG) ----------------
const CL = 0.2;  const M5_CLEAR = 5.5;  const M5_NUT_AF = 8.0;  const NUT_RIB = 0.15;  const M5_NUT_P = 5.1;  const CSK_M5_R = 5.3;
const BH_R = 5.25;  const BH_K = 3.0;                           // ISO 7380 M5 button head (dk 9.5, k 2.75) counterbore

// ---------------- small helpers ----------------
function v3(x, y, z) returns Vector { return vector(x, y, z) * millimeter; }
function sgn(x) returns number { return x < 0 ? -1 : 1; }
function lerp(a is number, b is number, t is number) returns number { return a + (b - a) * t; }
function linspace(a is number, b is number, n is number) returns array
{
    var o = [];
    for (var i = 0; i < n; i += 1) o = append(o, n == 1 ? a : a + (b - a) * i / (n - 1));
    return o;
}
function r1(x) returns number { return roundToPrecision(x, 1); }
function solids(context is Context, of is Id) returns Query { return qBodyType(qCreatedBy(of, EntityType.BODY), BodyType.SOLID); }
function oneBody(context is Context, of is Id, what is string) returns Query
{
    const b = evaluateQuery(context, solids(context, of));
    if (size(b) != 1) throw regenError(what ~ ": expected 1 solid, found " ~ size(b));
    return b[0];
}
function one(context is Context, q is Query, what is string) returns Query
{
    const b = evaluateQuery(context, qBodyType(q, BodyType.SOLID));
    if (size(b) != 1) throw regenError(what ~ ": expected 1 solid, found " ~ size(b));
    return b[0];
}
function warn(context is Context, what is string)
{
    var prev = "";
    try silent { prev = getVariable(context, "gbgSkipped"); if (prev != "") prev = prev ~ "; "; }
    setVariable(context, "gbgSkipped", prev ~ what);
}
function attempt(context is Context, id is Id, fn is function) returns boolean
{
    var ok = false;
    startFeature(context, id);
    try silent { fn(id); ok = getFeatureError(context, id) == undefined; }
    if (ok) { endFeature(context, id); return true; }
    abortFeature(context, id);
    return false;
}
function finishEdges(context is Context, id is Id, edges is Query, r is number, what is string)
{
    if (size(evaluateQuery(context, edges)) == 0) return;
    if (!attempt(context, id, function(sid) { opFillet(context, sid + "op", { "entities" : edges, "radius" : r * millimeter }); }))
        warn(context, what);
}
// fillet that must work (visible shape): failure is an error, never skipped silently
function mustFillet(context is Context, id is Id, edges is Query, r is number, what is string)
{
    if (size(evaluateQuery(context, edges)) == 0) throw regenError(what ~ ": no edges found");
    try { opFillet(context, id, { "entities" : edges, "radius" : r * millimeter }); }
    catch (e) { throw regenError(what ~ ": fillet " ~ r ~ " failed"); }
}
// wing-tip frame point (mm vector)
function Q(d is number, t is number, z is number) returns Vector
{
    const dd = d + D_SHIFT;
    return vector(P0[0] + dd * AXH[0] + t * TH[0] + (ZREF - Z0) * SHEAR[0], P0[1] + dd * AXH[1] + t * TH[1] + (ZREF - Z0) * SHEAR[1], z);
}
function dirD() returns Vector { return normalize(vector(AXH[0], AXH[1], 0)); }
function dirT() returns Vector { return normalize(vector(TH[0], TH[1], 0)); }
function leanV() returns Vector { return vector(LD * AXH[0] + LT * TH[0], LD * AXH[1] + LT * TH[1], 0); }
// S -> F shear (about z = ZC) as a world transform
function shearS() returns Transform
{
    const l = leanV();
    return transform(matrix([[1, 0, l[0]], [0, 1, l[1]], [0, 0, 1]]), vector(-ZC * l[0], -ZC * l[1], 0) * millimeter);
}
function unshearS() returns Transform
{
    const l = leanV();
    return transform(matrix([[1, 0, -l[0]], [0, 1, -l[1]], [0, 0, 1]]), vector(ZC * l[0], ZC * l[1], 0) * millimeter);
}
// S-frame point -> world (mm vector)
function QS(d is number, t is number, z is number) returns Vector { return Q(d + LD * (z - ZC), t + LT * (z - ZC), z); }
// world point (mm vector) -> [d', t', z] in S
function toS(p is Vector) returns array
{
    const bx = P0[0] + D_SHIFT * AXH[0] + (ZREF - Z0) * SHEAR[0];  const by = P0[1] + D_SHIFT * AXH[1] + (ZREF - Z0) * SHEAR[1];
    const rx = p[0] - bx;  const ry = p[1] - by;
    const det = AXH[0] * TH[1] - TH[0] * AXH[1];
    const d = (rx * TH[1] - TH[0] * ry) / det;  const t = (AXH[0] * ry - rx * AXH[1]) / det;
    return [d - LD * (p[2] - ZC), t - LT * (p[2] - ZC), p[2]];
}
function mirX() returns Transform { return mirrorAcross(plane(v3(0, 0, 0), vector(1, 0, 0))); }
// box in the wing-tip frame (unsheared)
function tipBox(context is Context, id is Id, d0, d1, t0, t1, z0, z1)
{
    fCuboid(context, id + "b", { "corner1" : v3(0, 0, 0), "corner2" : v3(d1 - d0, t1 - t0, z1 - z0) });
    const o = Q(d0, t0, z0);
    const xf = transform(v3(o[0], o[1], o[2])) * toWorld(coordSystem(vector(0, 0, 0) * meter, dirD(), vector(0, 0, 1)));
    opTransform(context, id + "x", { "bodies" : qCreatedBy(id + "b", EntityType.BODY), "transform" : xf });
}
function cylAx(context is Context, id is Id, p0 is Vector, p1 is Vector, r is number)
{
    fCylinder(context, id, { "bottomCenter" : p0 * millimeter, "topCenter" : p1 * millimeter, "radius" : r * millimeter });
}
// polygon (d, t) of the tip frame extruded over z (unsheared)
function dtPrism(context is Context, id is Id, pts is array, z0 is number, z1 is number)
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
// LEANED sketch plane at d' = d0 (S frame), spanned by t' and the leaned z direction: S point (t', z) -> 2D coords
function tzS() returns Vector { return leanV() + vector(0, 0, 1); }
function tzPlaneS(d0 is number) returns Plane
{
    const n = normalize(cross(dirT(), tzS()));
    return plane(Q(d0, 0, ZC) * millimeter, n, dirT());
}
function tz2(t is number, z is number) returns Vector
{
    const n = normalize(cross(dirT(), tzS()));
    const yd = cross(n, dirT());
    const w = dirT() * t + tzS() * (z - ZC);
    return vector(dot(w, dirT()), dot(w, yd)) * millimeter;
}
// stadium (t-z, S frame) prism along d, built directly in the leaned frame: centre (tc, zc), width w along t, height h along z
function stadiumD(context is Context, id is Id, tc is number, zc is number, w is number, h is number, d0 is number, d1 is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : tzPlaneS(d0) });
    const a = w / 2;  const b = h / 2;
    skArc(sk, "at", { "start" : tz2(tc + a, zc + b - a), "mid" : tz2(tc, zc + b), "end" : tz2(tc - a, zc + b - a) });
    skLineSegment(sk, "l", { "start" : tz2(tc - a, zc + b - a), "end" : tz2(tc - a, zc - b + a) });
    skArc(sk, "ab", { "start" : tz2(tc - a, zc - b + a), "mid" : tz2(tc, zc - b), "end" : tz2(tc + a, zc - b + a) });
    skLineSegment(sk, "r", { "start" : tz2(tc + a, zc - b + a), "end" : tz2(tc + a, zc + b - a) });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : dirD(), "endBound" : BoundingType.BLIND, "endDepth" : (d1 - d0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
function circleD(context is Context, id is Id, tc is number, zc is number, r is number, d0 is number, d1 is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : tzPlaneS(d0) });
    skCircle(sk, "c", { "center" : tz2(tc, zc), "radius" : r * millimeter });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : dirD(), "endBound" : BoundingType.BLIND, "endDepth" : (d1 - d0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
// TEARDROP bore p0 -> p1, tip toward `up`
function tdHole(context is Context, id is Id, p0 is Vector, p1 is Vector, r is number, up is Vector)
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
function hexPrism(context is Context, id is Id, c is Vector, nIn is Vector, af is number, h is number)
{
    const n = normalize(nIn);
    const rv = af / sqrt(3);
    var xd = cross(n, vector(0, 0, 1));
    if (norm(xd) < 0.3) xd = vector(1, 0, 0);
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane((c - n * (h / 2)) * millimeter, n, normalize(xd)) });
    var pts = [];
    for (var k = 0; k < 6; k += 1) pts = append(pts, vector(rv * cos((k * 60) * degree), rv * sin((k * 60) * degree)) * millimeter);
    for (var k = 0; k < 6; k += 1) skLineSegment(sk, "h" ~ k, { "start" : pts[k], "end" : pts[(k + 1) % 6] });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : n, "endBound" : BoundingType.BLIND, "endDepth" : h * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
// hex pocket tool with 2 crush ribs (r 0.3, NUT_RIB into the pocket) on the flats facing +-yd
function hexRibs(context is Context, id is Id, c is Vector, nIn is Vector, af is number, h is number)
{
    hexPrism(context, id, c, nIn, af, h);
    const n = normalize(nIn);
    var xd = cross(n, vector(0, 0, 1));
    if (norm(xd) < 0.3) xd = vector(1, 0, 0);
    const yd = cross(n, normalize(xd));
    for (var k in [-1, 1])
        cylAx(context, id + ("rb" ~ (k + 1)), c - n * (h / 2 + 0.5) + yd * k * (af / 2 + 0.3 - NUT_RIB), c + n * (h / 2 + 0.5) + yd * k * (af / 2 + 0.3 - NUT_RIB), 0.3);
    opBoolean(context, id + "rbc", { "tools" : qUnion([solids(context, id + "rb0"), solids(context, id + "rb2")]), "targets" : solids(context, id + "ex"), "operationType" : BooleanOperationType.SUBTRACTION });
}
// (x, y) polygon extruded over world z
function xyPrism(context is Context, id is Id, pts is array, z0 is number, z1 is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(v3(0, 0, z0), vector(0, 0, 1), vector(1, 0, 0)) });
    for (var i = 0; i < size(pts); i += 1)
        skLineSegment(sk, "l" ~ i, { "start" : vector(pts[i][0], pts[i][1]) * millimeter, "end" : vector(pts[(i + 1) % size(pts)][0], pts[(i + 1) % size(pts)][1]) * millimeter });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : vector(0, 0, 1), "endBound" : BoundingType.BLIND, "endDepth" : (z1 - z0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
// keep only the part of `target` inside a box (subtraction keeps the target's identity); sheared = box in S
function keepOnly(context is Context, id is Id, target is Query, d0, d1, t0, t1, z0, z1, sheared is boolean)
{
    tipBox(context, id + "big", d0 - 400, d1 + 400, t0 - 400, t1 + 400, z0 - 400, z1 + 400);
    tipBox(context, id + "keep", d0, d1, t0, t1, z0, z1);
    opBoolean(context, id + "hole", { "tools" : qCreatedBy(id + "keep" + "b", EntityType.BODY), "targets" : qCreatedBy(id + "big" + "b", EntityType.BODY), "operationType" : BooleanOperationType.SUBTRACTION });
    if (sheared) opTransform(context, id + "sh", { "bodies" : qCreatedBy(id + "big" + "b", EntityType.BODY), "transform" : shearS() });
    opBoolean(context, id + "trim", { "tools" : qCreatedBy(id + "big" + "b", EntityType.BODY), "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION });
}
// target := target ∩ other (by subtraction, so the target keeps its identity); `other` is deleted
function intersectInto(context is Context, id is Id, target is Query, other is Query)
{
    opPattern(context, id + "c", { "entities" : target, "transforms" : [identityTransform()], "instanceNames" : ["c"] });
    opBoolean(context, id + "a", { "tools" : other, "targets" : qCreatedBy(id + "c", EntityType.BODY), "operationType" : BooleanOperationType.SUBTRACTION });
    opBoolean(context, id + "b", { "tools" : qCreatedBy(id + "c", EntityType.BODY), "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION });
}
function copyOf(context is Context, id is Id, q is Query) returns Query
{
    opPattern(context, id, { "entities" : q, "transforms" : [identityTransform()], "instanceNames" : ["c"] });
    return qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID);
}
function bboxStr(context is Context, q is Query) returns string
{
    const bb = evBox3d(context, { "topology" : q });
    return "[" ~ r1(bb.minCorner[0] / millimeter) ~ "," ~ r1(bb.minCorner[1] / millimeter) ~ "," ~ r1(bb.minCorner[2] / millimeter) ~ " .. " ~ r1(bb.maxCorner[0] / millimeter) ~ "," ~ r1(bb.maxCorner[1] / millimeter) ~ "," ~ r1(bb.maxCorner[2] / millimeter) ~ "]";
}
// engrave text 0.4 deep: plane origin o (centre of the text box), x along xd, normal n pointing OUT of the face
function engrave(context is Context, id is Id, target is Query, o is Vector, xd is Vector, n is Vector, txt is string, h is number, depth is number)
{
    const ok = attempt(context, id, function(sid)
        {
            const nn = normalize(n);
            const w = h * 0.62 * length(txt);
            const sk = newSketchOnPlane(context, sid + "sk", { "sketchPlane" : plane((o + nn * 0.01) * millimeter, nn, normalize(xd)) });
            skText(sk, "t", { "text" : txt, "fontName" : "OpenSans-Regular.ttf", "firstCorner" : vector(-w / 2, -h / 2) * millimeter, "secondCorner" : vector(w / 2, h / 2) * millimeter });
            skSolve(sk);
            opExtrude(context, sid + "ex", { "entities" : qSketchRegion(sid + "sk", true), "direction" : -nn, "endBound" : BoundingType.BLIND, "endDepth" : (depth + 0.01) * millimeter });
            opDeleteBodies(context, sid + "dsk", { "entities" : qCreatedBy(sid + "sk", EntityType.BODY) });
            opBoolean(context, sid + "cut", { "tools" : solids(context, sid + "ex"), "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION });
        });
    if (!ok) warn(context, "engraving '" ~ txt ~ "' failed");
}
// edges of q whose midpoint lies at S-frame t' in [t0, t1]
function edgesAtT(context is Context, q is Query, t0 is number, t1 is number) returns Query
{
    var out = [];
    for (var e in evaluateQuery(context, q))
    {
        const ln = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 });
        const pS = toS(ln.origin / millimeter);
        if (pS[1] >= t0 && pS[1] <= t1) out = append(out, e);
    }
    return qUnion(out);
}
function stage(context is Context, st is string)
{
    var prev = "";
    try silent { prev = getVariable(context, "gbgStage"); }
    const parts = splitIntoCharacters(prev);
    if (size(parts) > 2000) { var t = ""; for (var i = size(parts) - 1500; i < size(parts); i += 1) t = t ~ parts[i]; prev = t; }
    setVariable(context, "gbgStage", prev ~ " | " ~ st);
}
function stageOf(context is Context) returns string { var st = "?"; try silent { st = getVariable(context, "gbgStage"); } return st; }
function name(context is Context, q is Query, n is string) { setProperty(context, { "entities" : q, "propertyType" : PropertyType.NAME, "value" : n }); }
function paint(context is Context, q is Query, c is Color) { setProperty(context, { "entities" : q, "propertyType" : PropertyType.APPEARANCE, "value" : c }); }

// ---------------- smooth geometry (lines + tangent arcs, splines, ONE loft) ----------------
function rrProfile(context is Context, id is Id, c is Vector, nIn is Vector, w is number, h is number, r is number, hint) returns Query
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
function sec(c is Vector, n is Vector, w is number, h is number, r is number) returns map
{
    return { "c" : c, "n" : n, "w" : w, "h" : h, "r" : r, "x" : undefined };
}
function rrLoft(context is Context, id is Id, secs is array, tanStart is boolean, tanEnd is boolean)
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
    catch (e) { throw regenError("Side pad: smooth loft failed at " ~ toString(id) ~ " (" ~ size(secs) ~ " sections)"); }
    var sks = [];
    for (var i = 0; i < size(secs); i += 1) sks = append(sks, qCreatedBy(id + ("p" ~ i), EntityType.BODY));
    opDeleteBodies(context, id + "dsk", { "entities" : qUnion(sks) });
}

// =============================================== ARM PATH (v1.1) ===============================================
export function armPath(c is number, zp is number) returns map
{
    const st = Q(DC, TAPER_T, c);
    const h0 = -dirT();
    const th0 = atan2(h0[1], h0[0]) / radian;
    const R = (YEND - st[1]) / (sin((th0 - PI / 2) * radian) - 1);
    const Cc = [st[0] + R * cos((th0 - PI / 2) * radian), st[1] + R * sin((th0 - PI / 2) * radian)];
    const L = R * (th0 + PI);
    const dz = zp - c;
    const thv = 2 * atan(abs(dz) / L) / radian;
    const Rv = L / (2 * sin(thv * radian));
    return { "st" : st, "th0" : th0, "R" : R, "C" : Cc, "L" : L, "dz" : dz, "Rv" : Rv, "c" : c, "h0" : h0 };
}
export function armAt(p is map, u is number) returns map
{
    if (u < 0) return { "p" : vector(p.st[0] + p.h0[0] * u, p.st[1] + p.h0[1] * u, p.c), "t" : p.h0 };
    const th = p.th0 - u / p.R;
    const x = p.C[0] + p.R * cos((th + PI / 2) * radian);
    const y = p.C[1] + p.R * sin((th + PI / 2) * radian);
    var zz = 0;  var sl = 0;
    if (u <= p.L / 2)
    {
        const ph = asin(min(u / p.Rv, 1)) / radian;
        zz = p.Rv * (1 - cos(ph * radian));  sl = tan(ph * radian);
    }
    else
    {
        const ph = asin(min((p.L - u) / p.Rv, 1)) / radian;
        zz = abs(p.dz) - p.Rv * (1 - cos(ph * radian));  sl = tan(ph * radian);
    }
    const s = p.dz < 0 ? -1 : 1;
    return { "p" : vector(x, y, p.c + s * zz), "t" : normalize(vector(cos(th * radian), sin(th * radian), s * sl)) };
}
// arm section centre (grown GROW toward the inside of the bend)
function armCentre(p is map, u is number) returns Vector
{
    const a = armAt(p, u);
    var inw = normalize(vector(p.C[0] - a.p[0], p.C[1] - a.p[1], 0));
    if (u < 0) inw = normalize(vector(p.C[0] - p.st[0], p.C[1] - p.st[1], 0));
    return a.p + inw * GROW;
}

// =============================================== WING (chair change) ===============================================
// live section of `wing` at z: a slab copy cut to the tip region (unsheared F box around the S region), its face at z
// extruded along the lean from z0 to z1 -> a leaned prism of the wing's own section
function sectionPrism(context is Context, id is Id, wing is Query, z is number, reg is array, z0 is number, z1 is number, lean is Vector) returns Query
{
    const cp = copyOf(context, id + "cp", wing);
    keepOnly(context, id + "k", cp, reg[0] + LD * (z - ZC), reg[1] + LD * (z - ZC), reg[2] + LT * (z - ZC), reg[3] + LT * (z - ZC), z, z + 1.0, false);
    const faces = qCoincidesWithPlane(qOwnedByBody(cp, EntityType.FACE), plane(v3(0, 0, z), vector(0, 0, 1)));
    if (size(evaluateQuery(context, faces)) == 0) throw regenError("Side Pad Wing: no wing section at z " ~ z);
    const w = lean + vector(0, 0, 1);
    opExtrude(context, id + "up", { "entities" : faces, "direction" : normalize(w), "endBound" : BoundingType.BLIND, "endDepth" : (z1 - z) * norm(w) * millimeter });
    opExtrude(context, id + "dn", { "entities" : faces, "direction" : -normalize(w), "endBound" : BoundingType.BLIND, "endDepth" : (z - z0) * norm(w) * millimeter });
    opDeleteBodies(context, id + "dcp", { "entities" : cp });
    opBoolean(context, id + "u", { "tools" : qUnion([solids(context, id + "up"), solids(context, id + "dn")]), "operationType" : BooleanOperationType.UNION });
    return qUnion([solids(context, id + "up"), solids(context, id + "dn")]);
}
// loft between two (d', z) polygons in the planes t' = t0 and t' = t1 (S frame), then sheared into the leaned frame
// S box (sheared)
function sBox(context is Context, id is Id, d0, d1, t0, t1, z0, z1) returns Query
{
    tipBox(context, id, d0, d1, t0, t1, z0, z1);
    opTransform(context, id + "sh", { "bodies" : qCreatedBy(id + "b", EntityType.BODY), "transform" : shearS() });
    return qCreatedBy(id + "b", EntityType.BODY);
}
// S polygon prism over z (sheared), with optional vertical-edge round r
function sPoly(context is Context, id is Id, pts is array, z0 is number, z1 is number, r is number) returns Query
{
    dtPrism(context, id + "p", pts, z0, z1);
    const b = solids(context, id + "p");
    if (r > 0)
    {
        // round only the real corners (turn > 20 deg); the near-straight wedge kinks stay as they are
        var sharp = [];
        for (var i = 0; i < size(pts); i += 1)
        {
            const a0 = pts[(i + size(pts) - 1) % size(pts)];  const a1 = pts[i];  const a2 = pts[(i + 1) % size(pts)];
            const u = normalize(vector(a1[0] - a0[0], a1[1] - a0[1]));  const w = normalize(vector(a2[0] - a1[0], a2[1] - a1[1]));
            if (dot(u, w) < cos(20 * degree)) sharp = append(sharp, a1);
        }
        var vert = [];
        for (var e in evaluateQuery(context, qOwnedByBody(b, EntityType.EDGE)))
        {
            const ln = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 });
            if (abs(ln.direction[2]) < 0.99) continue;
            const pS = toS(ln.origin / millimeter);
            const pd = pS[0] + LD * (pS[2] - ZC);  const pt = pS[1] + LT * (pS[2] - ZC);     // back to the unsheared tip frame (not yet sheared)
            for (var v in sharp) if (abs(v[0] - pd) < 0.05 && abs(v[1] - pt) < 0.05) { vert = append(vert, e); break; }
        }
        mustFillet(context, id + "r", qUnion(vert), r, "slot/tongue corner round");
    }
    opTransform(context, id + "sh", { "bodies" : b, "transform" : shearS() });
    return b;
}
// all wing tools for the LEFT wing body `wing` (for the right side pass the mirrored copy and mirror the results back)
// the blade's lean measured on this wing (front face and cheek outer face at z 220 and 262), as a world vector per mm of z
function measureLean(context is Context, wing is Query) returns map
{
    var tf = [];  var dout = [];
    for (var z in [220.0, 262.0])
    {
        const hf = evRaycast(context, { "entities" : wing, "ray" : line(Q(4.0, -60, z) * millimeter, dirT()) });
        const ho = evRaycast(context, { "entities" : wing, "ray" : line(Q(60, -4.0, z) * millimeter, -dirD()) });
        if (size(hf) == 0 || size(ho) == 0) throw regenError("Side Pad Wing: could not measure the blade lean");
        tf = append(tf, -60 + hf[0].distance / millimeter);  dout = append(dout, 60 - ho[0].distance / millimeter);
    }
    const lt = (tf[1] - tf[0]) / 42;  const ld = (dout[1] - dout[0]) / 42;
    return { "LT" : lt, "LD" : ld, "v" : vector(ld * AXH[0] + lt * TH[0], ld * AXH[1] + lt * TH[1], 0), "front" : tf[0] - LT * (220 - ZC) };
}
// child-safe rounds on the add-on location (kit off): every convex edge lying in the given S planes (z = zA / zB for
// t' < tP, or t' = tP for zA < z < zB), except where the slot mouth meets the back face (covered by the cap / the nose).
// sx = -1 for the right side (built mirrored). Tries ROUND_R, then smaller, never below 1.5 without a warning.
const ROUND_R = 2.5;
function roundEdges(context is Context, id is Id, edges is array, what is string, sx is number) returns number
{
    if (size(edges) == 0) { if (what != "") warn(context, what ~ ": no edges found to round");  return 0; }
    for (var rr in [ROUND_R, 2.0])
        if (attempt(context, id + ("r" ~ round(rr * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(edges), "radius" : rr * millimeter }); }))
            return rr;
    // edge by edge (the wing's skin is split into many faces): largest radius that each edge takes
    var minR = 99;  var failed = 0;  var k = 0;  var where = "";
    var byLen = [];
    for (var e in edges) byLen = append(byLen, { "e" : e, "l" : evLength(context, { "entities" : e }) / millimeter });
    byLen = sort(byLen, function(a, b) { return b.l - a.l; });
    var sorted = [];
    for (var m in byLen) sorted = append(sorted, m.e);
    for (var e in sorted)
    {
        k += 1;
        if (size(evaluateQuery(context, e)) == 0) continue;            // consumed by a neighbour's round
        const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter;
        const q = toS(vector(sx * o[0], o[1], o[2]));
        const len = evLength(context, { "entities" : e }) / millimeter;
        var got = 0;
        for (var rr in [ROUND_R, 2.0, 1.5])
            if (got == 0 && attempt(context, id + ("e" ~ k ~ "_" ~ round(rr * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : e, "radius" : rr * millimeter }); }))
                got = rr;
        if (got == 0) { failed += 1;  where = where ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(len) ~ ")"; } else minR = min(minR, got);
    }
    if (failed > 0 && what != "") warn(context, what ~ ": " ~ failed ~ " of " ~ size(edges) ~ " edges could not take R1.5:" ~ where);
    return failed > 0 ? 0 : minR;
}
// the swell behind the cheek: the wing's own section at t' = SWELL_T (d' >= 7, z SWELL_Z), its old receiver pocket filled,
// =============================================== PART NUMBERS (scheme §8, awaiting owner OK) ===============================================
function sideL(s is number) returns string { return s > 0 ? "L" : "R"; }
function armCode(drop is number) returns string { return drop < 30 ? "S" : "L"; }
function flipCode(zs is number) returns string { return zs > 0 ? "LO" : "HI"; }
// depth piece tilt code: A = left top-in = right top-out; B = its mirror
function tiltCode(deg is number, s is number) returns string
{
    if (deg == 0) return "T0";
    const a = (deg > 0) == (s > 0);
    return "T" ~ abs(deg) ~ (a ? "A" : "B");
}
function foamMM(f is SidePadFoam) returns number { return f == SidePadFoam.F5 ? 5 : (f == SidePadFoam.F10 ? 10 : (f == SidePadFoam.F20 ? 20 : 30)); }


// =============================================== WING: MOUNT X (closed exhaust socket) ===============================================
// Built on the LEFT wing body (the right side passes a mirrored copy and mirrors the result back).
//   1 plain-blade REFERENCE (rays only): the cheek, the old pocket W1 and the old M5 clamp pockets filled with the wing's own
//     sections (z 198 outboard of d' 7, z 240 inboard of d' 7.5).
//   2 BULGE: one loft through horizontal stations; each profile = the reference section sampled by rays, offset outward by
//     B(z) * w(d', t') (gen_xi.py: <= 7.5 per side, faired over z 189.5-209.5 and 305-350, fading behind the front on the inner side
//     by t' 16 and on the outer side by t' 32). It replaces an L-shaped tip region {t' <= 17} u {d' >= 10, t' <= 32} that stays
//     clear of strap slit S1 (front edge t' = 19.1 + 1.31 (d' + 4)), the teardrop channel (t' >= 31, d' < 4) and the z186 hole.
//   3 SOCKET: the plug + XCLR posed along its path (straight push tilted PHI0; push + rotate to PHI_ROT; pure rotation to 0),
//     teardrop roof (45 deg) on the tool so the pocket ceiling prints upright; rolled lip R LIP_R on the mouth.
//   4 TEETH + BOSSES added back as solids (45 deg undersides, R1.5 edges); CATCH NOTCH in the floor.
function ss5(x is number) returns number { const u = min(1, max(0, x)); return u * u * u * (u * (6 * u - 15) + 10); }
function bulgeB(z is number) returns number { return BULGE * ss5((z - BULGE_Z[0]) / 15.0) * ss5((BULGE_Z[1] - z) / 45.0); }
function bulgeW(d is number, t is number) returns number
{
    const a = ss5((16.0 - t) / 16.0);
    const b = ss5((d - 11.0) / 4.0) * ss5((32.0 - t) / 16.0);
    return 1 - (1 - a) * (1 - b);
}
// pose of the plug: rotate by phi (deg, + = rear up) about the pitch axis (along d' through t' PIV[0], z PIV[1]), then slide out
// by sh along the tilted plug axis. Applies to UNSHEARED (S-as-F) bodies; shear afterwards.
function poseT(phi is number, sh is number) returns Transform
{
    const p = Q(XDC, PIV[0], PIV[1]);
    const rot = rotationAround(line(p * millimeter, dirD()), phi * degree);
    const c = cos(phi * degree);  const s = sin(phi * degree);
    return transform((dirT() * (-sh * c) + vector(0, 0, 1) * (-sh * s)) * millimeter) * rot;
}
// the motion as a list of [phi, sh]: [0] = end of the straight push; then push + rotate; then pure rotation
function motionPoses() returns array
{
    var out = [[PHI0, S_CAM]];
    for (var k = 1; k <= NB1; k += 1) out = append(out, [PHI0 + (PHI_ROT - PHI0) * k / NB1, S_CAM * (1 - k / NB1)]);
    for (var k = 1; k <= NB2; k += 1) out = append(out, [PHI_ROT * (1 - k / NB2), 0.0]);
    return out;
}
// stadium (d', z) sketch on the plane t' = t (S-as-F), half width a, half height hz, centred on (XDC, XZC); tear = 45 deg roof
function stadiumT(context is Context, id is Id, t is number, a is number, hz is number, tear is boolean) returns Query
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
// plug blade (UNSHEARED): stadium (XA + grow) x (45 + grow) from t' t0 to XT_END + grow, guide-wedge taper WEDGE over the last
// WEDGE_L (one smooth loft, tangent to the straight part), rear edge round R3 (warning if it fails). Returns the solid.
function plugBody(context is Context, id is Id, t0 is number, grow is number, tear is boolean) returns Query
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
// side tooth (UNSHEARED) on the wall at d' = wall, protruding by TOOTH[4] toward the plug (dir +1 / -1), 45 deg underside,
// embedded 1.0 into the wall; t' TOOTH[0..1], z TOOTH[2..3]
function toothBody(context is Context, id is Id, wall is number, dir is number, grow is number)
{
    const p = TOOTH[4] + grow;  const z0 = TOOTH[2] - grow;  const z1 = TOOTH[3] + grow;
    const pts = [[wall - dir * 1.0, z1], [wall + dir * p, z1], [wall + dir * p, z0 + p], [wall, z0], [wall - dir * 1.0, z0]];
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(Q(0, TOOTH[0] - grow, 0) * millimeter, -dirT(), dirD()) });
    for (var i = 0; i < size(pts); i += 1)
    {
        const a = pts[i];  const b = pts[(i + 1) % size(pts)];
        skLineSegment(sk, "l" ~ i, { "start" : vector(a[0], a[1]) * millimeter, "end" : vector(b[0], b[1]) * millimeter });
    }
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : dirT(), "endBound" : BoundingType.BLIND, "endDepth" : (TOOTH[1] - TOOTH[0] + 2 * grow) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
// cam boss (UNSHEARED): Ø(2 r) teardrop with its point DOWN (a protruding pin overhangs below), along d' from the wall
function bossBody(context is Context, id is Id, wall is number, dir is number, grow is number)
{
    tdHole(context, id, Q(wall - dir * 1.0, BOSS[0], BOSS[1]), Q(wall + dir * (BOSS[3] + grow), BOSS[0], BOSS[1]), BOSS[2] + grow, vector(0, 0, -1));
}
// the four inserts of the wing (2 teeth, 2 bosses), UNSHEARED, grown by `grow` (the plug's recess tools use grow = clearance)
function wingInserts(context is Context, id is Id, grow is number) returns Query
{
    const hT = sockHW(TOOTH[1]);  const hB = sockHW(BOSS[0]);
    toothBody(context, id + "ti", XDC - hT, 1, grow);
    toothBody(context, id + "to", XDC + hT, -1, grow);
    bossBody(context, id + "bi", XDC - hB, 1, grow);
    bossBody(context, id + "bo", XDC + hB, -1, grow);
    return qUnion([solids(context, id + "ti"), solids(context, id + "to"), solids(context, id + "bi"), solids(context, id + "bo")]);
}
// ray hit (first) from the S point (d, t) at height z along the S-plane direction (cd, ct); returns [d', t'] or undefined
function rayS(context is Context, body is Query, d is number, t is number, z is number, cd is number, ct is number)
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
// one bulge profile at height z: sampled reference section (inner face from t' 17, round the front, outer face to t' 32),
// offset by bulgeB(z) * bulgeW, closed through the solid along d' = 10 (the edges of the replaced L region)
function bulgeProfile(context is Context, id is Id, ref is Query, z is number) returns Query
{
    const pin = rayS(context, ref, -40.0, 17.0, z, 1, 0);
    const pout = rayS(context, ref, 60.0, 32.0, z, -1, 0);
    if (pin == undefined || pout == undefined) throw regenError("bulge: reference section not found at z " ~ z);
    var pts = [pin];
    for (var th = 110.0; th <= 450.0; th += 3.0)
    {
        const h = rayS(context, ref, 6.0, 6.0, z, cos(th * degree), sin(th * degree));
        if (h == undefined) continue;
        if (h[0] < 6.0 && h[1] > 16.7) continue;          // inner side behind the region (and S1)
        if (h[0] >= 6.0 && h[1] > 31.7) continue;         // outer side behind the region
        if (h[0] >= 6.0 && th < 270) continue;            // spurious (only the inner side lies at th < 270)
        pts = append(pts, h);
    }
    pts = append(pts, pout);
    // drop near-duplicates
    var clean = [pts[0]];
    for (var i = 1; i < size(pts); i += 1)
        if (norm(vector(pts[i][0] - clean[size(clean) - 1][0], pts[i][1] - clean[size(clean) - 1][1])) > 0.4) clean = append(clean, pts[i]);
    const B = bulgeB(z);
    var off = [];
    for (var i = 0; i < size(clean); i += 1)
    {
        const a = clean[max(i - 1, 0)];  const b = clean[min(i + 1, size(clean) - 1)];
        const tv = normalize(vector(b[0] - a[0], b[1] - a[1]));
        const nv = vector(tv[1], -tv[0]);                  // outward for a counter-clockwise walk in (d', t')
        const inset = z < BULGE_Z[0] + 0.5 ? 1.0 : BULGE_IN;                                  // bottom station: more inset (spline overshoot at the corners)
        const e = (i == 0 || i == size(clean) - 1) ? -inset : B * bulgeW(clean[i][0], clean[i][1]) - inset;   // inset where the bulge fades: a clean crossing, rounded after the union
        off = append(off, [clean[i][0] + e * nv[0], clean[i][1] + e * nv[1]]);
    }
    // diagnostics: self-crossings of the offset polyline (closed through the interior corners)
    var poly = concatenateArrays([off, [[10.0, 32.0], [10.0, 17.0]]]);
    var nx = 0;
    for (var i = 0; i < size(poly); i += 1) for (var j = i + 2; j < size(poly); j += 1)
    {
        if (i == 0 && j == size(poly) - 1) continue;
        const a = poly[i];  const b = poly[(i + 1) % size(poly)];  const c = poly[j];  const d = poly[(j + 1) % size(poly)];
        const d1 = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);  const d2 = (b[0] - a[0]) * (d[1] - a[1]) - (b[1] - a[1]) * (d[0] - a[0]);
        const d3 = (d[0] - c[0]) * (a[1] - c[1]) - (d[1] - c[1]) * (a[0] - c[0]);  const d4 = (d[0] - c[0]) * (b[1] - c[1]) - (d[1] - c[1]) * (b[0] - c[0]);
        if (d1 * d2 < 0 && d3 * d4 < 0) nx += 1;
    }
    var mnT = 99;  var mxT = -99;  var mnD = 99;  var mxD = -99;
    for (var q in clean) { mnT = min(mnT, q[1]); mxT = max(mxT, q[1]); mnD = min(mnD, q[0]); mxD = max(mxD, q[0]); }
    var dg = "";  try silent { dg = getVariable(context, "gbgBulge"); }
    setVariable(context, "gbgBulge", dg ~ "z" ~ z ~ ": n " ~ size(clean) ~ " x " ~ nx ~ " d " ~ r1(mnD) ~ ".." ~ r1(mxD) ~ " t " ~ r1(mnT) ~ ".." ~ r1(mxT) ~ "; ");
    const sk = newSketchOnPlane(context, id, { "sketchPlane" : plane(v3(0, 0, z), vector(0, 0, 1), vector(1, 0, 0)) });
    var sp = [];
    for (var p in off) { const w = QS(p[0], p[1], z); sp = append(sp, vector(w[0], w[1]) * millimeter); }
    skFitSpline(sk, "sp", { "points" : sp });
    const c1 = QS(10.0, 32.0, z);  const c2 = QS(10.0, 17.0, z);
    skLineSegment(sk, "c0", { "start" : sp[size(sp) - 1], "end" : vector(c1[0], c1[1]) * millimeter });
    skLineSegment(sk, "c1", { "start" : vector(c1[0], c1[1]) * millimeter, "end" : vector(c2[0], c2[1]) * millimeter });
    skLineSegment(sk, "c2", { "start" : vector(c2[0], c2[1]) * millimeter, "end" : sp[0] });
    skSolve(sk);
    return qSketchRegion(id);
}

// ---- 2D (t', z) kinematics of the motion (S frame, plug local = S at the seat) ----
function rot2(phi is number, t is number, z is number) returns array
{
    const c = cos(phi * degree);  const s = sin(phi * degree);
    return [PIV[0] + (t - PIV[0]) * c - (z - PIV[1]) * s, PIV[1] + (t - PIV[0]) * s + (z - PIV[1]) * c];
}
function poseFwd(phi is number, sh is number, t is number, z is number) returns array      // plug local -> world (S)
{
    const r = rot2(phi, t, z);
    return [r[0] - sh * cos(phi * degree), r[1] - sh * sin(phi * degree)];
}
function poseInv(phi is number, sh is number, t is number, z is number) returns array      // world (S) -> plug local
{
    return rot2(-phi, t + sh * cos(phi * degree), z + sh * sin(phi * degree));
}
// fine pose list for envelopes: the straight push (sh 60 -> S_CAM at PHI0), push + rotate, pure rotation
function finePoses() returns array
{
    var out = [];
    for (var sh = 60.0; sh > S_CAM + 0.01; sh -= 4.0) out = append(out, [PHI0, sh]);
    for (var k = 0; k <= 24; k += 1) out = append(out, [PHI0 + (PHI_ROT - PHI0) * k / 24, S_CAM * (1 - k / 24)]);
    for (var k = 1; k <= 18; k += 1) out = append(out, [PHI_ROT * (1 - k / 18), 0.0]);
    return out;
}
// vertical extent [zmin, zmax] at abscissa t of a polygon moved by every pose (fwd = local->world, else world->local)
function envelopeAt(poly is array, poses is array, fwd is boolean, t is number)
{
    var lo = 1e9;  var hi = -1e9;
    for (var p in poses)
    {
        var q = [];
        for (var v in poly) q = append(q, fwd ? poseFwd(p[0], p[1], v[0], v[1]) : poseInv(p[0], p[1], v[0], v[1]));
        for (var i = 0; i < size(q); i += 1)
        {
            const a = q[i];  const b = q[(i + 1) % size(q)];
            if ((a[0] - t) * (b[0] - t) <= 0 && abs(b[0] - a[0]) > 1e-9)
            {
                const z = a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0]);
                lo = min(lo, z);  hi = max(hi, z);
            }
        }
    }
    return lo > hi ? undefined : [lo, hi];
}
// swept region of a convex polygon as ONE closed polyline (upper chain t ascending + lower chain back), sampled at dt
function sweptPoly(poly is array, poses is array, fwd is boolean, dt is number) returns array
{
    var t0 = 1e9;  var t1 = -1e9;
    for (var p in poses) for (var v in poly) { const q = fwd ? poseFwd(p[0], p[1], v[0], v[1]) : poseInv(p[0], p[1], v[0], v[1]); t0 = min(t0, q[0]); t1 = max(t1, q[0]); }
    var up = [];  var dn = [];
    const n = max(4, ceil((t1 - t0) / dt));
    for (var k = 0; k <= n; k += 1)
    {
        const t = t0 + (t1 - t0) * k / n;
        const tt = k == 0 ? t + 1e-4 : (k == n ? t - 1e-4 : t);
        const e = envelopeAt(poly, poses, fwd, tt);
        if (e == undefined) continue;
        up = append(up, [tt, e[1]]);  dn = append(dn, [tt, e[0]]);
    }
    var out = up;
    for (var k = size(dn) - 1; k >= 0; k -= 1) out = append(out, dn[k]);
    return out;
}
// (t', z) polygon (S-as-F, unsheared) extruded along d' from d0 to d1
function tzPrismF(context is Context, id is Id, pts is array, d0 is number, d1 is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(Q(d0, 0, 0) * millimeter, dirD(), dirT()) });
    for (var i = 0; i < size(pts); i += 1)
    {
        const a = pts[i];  const b = pts[(i + 1) % size(pts)];
        skLineSegment(sk, "l" ~ i, { "start" : vector(a[0], a[1]) * millimeter, "end" : vector(b[0], b[1]) * millimeter });
    }
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : dirD(), "endBound" : BoundingType.BLIND, "endDepth" : (d1 - d0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
// socket half-width at t' (seated plug + XCLR; the guide wedges taper it over the last WEDGE_L)
function sockHW(t is number) returns number { return XA + XCLR - WEDGE * ss5((t - (XT_END - WEDGE_L)) / WEDGE_L); }
// stadium (d', z) sketch at t' = t with explicit z range (S-as-F)
function stadiumTZ(context is Context, id is Id, t is number, a is number, z0 is number, z1 is number) returns Query
{
    const zc = (z0 + z1) / 2;
    return stadiumT2(context, id, t, a, (z1 - z0) / 2, zc);
}
function stadiumT2(context is Context, id is Id, t is number, a is number, hz is number, zc is number) returns Query
{
    const sk = newSketchOnPlane(context, id, { "sketchPlane" : plane(Q(XDC, t, zc) * millimeter, -dirT(), dirD()) });
    const c = hz - a;
    skArc(sk, "ab", { "start" : vector(a, -c) * millimeter, "mid" : vector(0, -hz) * millimeter, "end" : vector(-a, -c) * millimeter });
    skLineSegment(sk, "l", { "start" : vector(-a, -c) * millimeter, "end" : vector(-a, c) * millimeter });
    skArc(sk, "at", { "start" : vector(-a, c) * millimeter, "mid" : vector(0, hz) * millimeter, "end" : vector(a, c) * millimeter });
    skLineSegment(sk, "r", { "start" : vector(a, c) * millimeter, "end" : vector(a, -c) * millimeter });
    skSolve(sk);
    return qSketchRegion(id);
}
// the socket: ONE loft of stadium sections through the side envelope of the moving plug (+ XCLR), plus a teardrop roof loft
// that starts ROOF_T0 behind the mouth (the mouth itself stays a plain stadium). UNSHEARED; returns the tool bodies.
function socketToolSmooth(context is Context, id is Id) returns Query
{
    const c = XCLR;
    const side = [[-70.0, XZ[0] - c], [XT_END - WEDGE_L, XZ[0] - c], [XT_END + c, XZ[0] + WEDGE - c], [XT_END + c, XZ[1] - WEDGE + c], [XT_END - WEDGE_L, XZ[1] + c], [-70.0, XZ[1] + c]];
    const poses = finePoses();
    var ts = [];
    for (var t = SOCK_T0; t < XT_END + c - 0.01; t += 2.0) ts = append(ts, t);
    ts = append(ts, XT_END + c - 0.05);
    var profs = [];  var roof = [];  var info = "";
    for (var i = 0; i < size(ts); i += 1)
    {
        const e = envelopeAt(side, poses, true, ts[i]);
        if (e == undefined) throw regenError("socket: no envelope at t' " ~ ts[i]);
        const a = sockHW(ts[i]);
        profs = append(profs, stadiumTZ(context, id + ("s" ~ i), ts[i], a, e[0], e[1]));
        if (ts[i] >= T_FRONT + ROOF_T0)
        {
            const zc = e[1] - a;  const k = a * sqrt(0.5);
            const sk = newSketchOnPlane(context, id + ("r" ~ i), { "sketchPlane" : plane(Q(XDC, ts[i], zc) * millimeter, -dirT(), dirD()) });
            skLineSegment(sk, "a", { "start" : vector(-k, k * 0.5) * millimeter, "end" : vector(k, k * 0.5) * millimeter });
            skLineSegment(sk, "b", { "start" : vector(k, k * 0.5) * millimeter, "end" : vector(k, k) * millimeter });
            skLineSegment(sk, "c", { "start" : vector(k, k) * millimeter, "end" : vector(0, a * sqrt(2)) * millimeter });
            skLineSegment(sk, "d", { "start" : vector(0, a * sqrt(2)) * millimeter, "end" : vector(-k, k) * millimeter });
            skLineSegment(sk, "e", { "start" : vector(-k, k) * millimeter, "end" : vector(-k, k * 0.5) * millimeter });
            skSolve(sk);
            roof = append(roof, qSketchRegion(id + ("r" ~ i)));
        }
        if (i % 4 == 0) info = info ~ "t" ~ r1(ts[i]) ~ ":" ~ r1(e[0]) ~ ".." ~ r1(e[1]) ~ " ";
    }
    setVariable(context, "gbgSocket", info);
    opLoft(context, id + "lf", { "profileSubqueries" : profs, "bodyType" : ToolBodyType.SOLID });
    opLoft(context, id + "rf", { "profileSubqueries" : roof, "bodyType" : ToolBodyType.SOLID });
    var sks = [];
    for (var i = 0; i < size(ts); i += 1) { sks = append(sks, qCreatedBy(id + ("s" ~ i), EntityType.BODY)); sks = append(sks, qCreatedBy(id + ("r" ~ i), EntityType.BODY)); }
    opDeleteBodies(context, id + "dsk", { "entities" : qUnion(sks) });
    opBoolean(context, id + "u", { "tools" : qUnion([solids(context, id + "lf"), solids(context, id + "rf")]), "operationType" : BooleanOperationType.UNION });
    return qBodyType(qUnion([solids(context, id + "lf"), solids(context, id + "rf")]), BodyType.SOLID);
}

export function wingX(context is Context, id is Id, wing is Query) returns map
{
    stage(context, "wingX: reference");
    // ---- 1 plain-blade reference (a copy; rays only) ----
    const ref = copyOf(context, id + "ref", wing);
    const bOut = sBox(context, id + "bout", 7.0, 40.0, -20.0, 30.0, 197.0, 281.0);
    opBoolean(context, id + "refc", { "tools" : bOut, "targets" : ref, "operationType" : BooleanOperationType.SUBTRACTION });
    const lm = measureLean(context, wing);
    const p195 = sectionPrism(context, id + "p195", wing, 198.0, [7.0, 40.0, -20.0, 30.0], 196.9, 281.1, lm.v);   // plain blade (below the cheek, z 207+)
    keepOnly(context, id + "p195k", p195, 7.0, 40.0, -20.0, 30.0, 196.9, 281.1, true);
    const p240 = sectionPrism(context, id + "p240", wing, 240.0, [-14.0, 7.5, T_FRONT - 1.0, 17.0], 218.0, 270.0, lm.v);
    keepOnly(context, id + "p240k", p240, -14.0, 7.5, T_FRONT - 1.0, 17.0, 218.0, 270.0, true);
    opBoolean(context, id + "refu", { "tools" : qUnion([ref, p195, p240]), "operationType" : BooleanOperationType.UNION });
    const refB = one(context, qContainsPoint(qBodyType(qUnion([ref, p195, p240]), BodyType.SOLID), QS(6, 6, 300) * millimeter), "plain-blade reference");
    // ---- 2 bulge loft through the stations ----
    stage(context, "wingX: bulge profiles");
    var profs = [];
    for (var i = 0; i < size(BULGE_ST); i += 1)
    {
        stage(context, "bulge profile z " ~ BULGE_ST[i]);
        try { profs = append(profs, bulgeProfile(context, id + ("bp" ~ i), refB, BULGE_ST[i])); }
        catch (e) { throw regenError("bulge profile at z " ~ BULGE_ST[i] ~ ": " ~ toString(e)); }
    }
    stage(context, "wingX: bulge loft");
    try { opLoft(context, id + "bl", { "profileSubqueries" : profs, "bodyType" : ToolBodyType.SOLID }); }
    catch (e) { throw regenError("Side Pad X: bulge loft failed (" ~ size(profs) ~ " stations)"); }
    var sks = [];
    for (var i = 0; i < size(BULGE_ST); i += 1) sks = append(sks, qCreatedBy(id + ("bp" ~ i), EntityType.BODY));
    opDeleteBodies(context, id + "bld", { "entities" : qUnion(sks) });
    opDeleteBodies(context, id + "refd", { "entities" : refB });
    // the L region of the tip that the loft replaces
    const L1 = sBox(context, id + "L1", -40.0, 60.0, -40.0, 17.0, BULGE_ST[0], BULGE_ST[size(BULGE_ST) - 1]);
    const L2 = sBox(context, id + "L2", 10.0, 60.0, 16.99, 32.0, BULGE_ST[0], BULGE_ST[size(BULGE_ST) - 1]);
    // ---- 3 socket tool: the posed plug + XCLR, teardrop roof ----
    stage(context, "wingX: socket tool");
    const tool = socketToolSmooth(context, id + "sock");
    opTransform(context, id + "pts", { "bodies" : tool, "transform" : shearS() });
    // catch notch in the floor (seated pose), 0.2 per side
    const notch = sBox(context, id + "cn", CATCH[0] - 0.2, CATCH[1] + 0.2, CATCH[2] - 0.2, CATCH[3] + 0.2, XZ[0] - XCLR - CATCH[4] - 0.2, XZ[0] - XCLR + 0.5);
    // inserts (teeth + bosses), sheared
    const ins = wingInserts(context, id + "ins", 0.0);
    opTransform(context, id + "inss", { "bodies" : ins, "transform" : shearS() });
    // the old cheek (clamp flap, nut pocket, old pocket's outer wall) stands up to 24.6 proud: cut back to the plain blade
    // before the bulge goes on (the bulge refills the blade there)
    const cheek = sBox(context, id + "chk", 17.0, 40.0, -20.0, 16.0, 207.0, 276.0);
    return { "bulge" : solids(context, id + "bl"), "remove" : qUnion([L1, L2]), "socket" : tool, "notch" : notch, "inserts" : ins, "cheek" : cheek };
}
// round edges with the largest radius from rs that works: all at once, then edge by edge (longest first); every edge that
// cannot take rs[last] is reported with its S-frame position (never skipped silently). Returns the smallest radius used or 0.
function roundEdgesR(context is Context, id is Id, edges is array, what is string, sx is number, rs is array) returns number
{
    const r0 = rs[0];
    if (attempt(context, id + "a", function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(edges), "radius" : r0 * millimeter }); }))
        return r0;
    var byLen = [];
    for (var e in edges) byLen = append(byLen, { "e" : e, "l" : evLength(context, { "entities" : e }) / millimeter });
    byLen = sort(byLen, function(a, b) { return b.l - a.l; });
    var minR = 99;  var failed = 0;  var k = 0;  var where = "";
    for (var m in byLen)
    {
        k += 1;
        const e = m.e;
        if (size(evaluateQuery(context, e)) == 0) continue;
        const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter;
        const q = toS(vector(sx * o[0], o[1], o[2]));
        var got = 0;
        for (var rr in rs)
            if (got == 0 && attempt(context, id + ("e" ~ k ~ "_" ~ round(rr * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : e, "radius" : rr * millimeter }); }))
                got = rr;
        if (got == 0) { failed += 1;  where = where ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(m.l) ~ ")"; } else minR = min(minR, got);
    }
    if (failed > 0) warn(context, what ~ ": " ~ failed ~ " of " ~ size(edges) ~ " edges could not take R" ~ rs[size(rs) - 1] ~ ":" ~ where);
    else if (minR < rs[0]) warn(context, what ~ " only R" ~ minR ~ " on some edges");
    return failed > 0 ? 0 : minR;
}
// rolled lip: convex edges of the wing at the mouth (in front of t' T_FRONT + 3, around the socket's mouth region)
function lipEdges(context is Context, wing is Query, sx is number) returns array
{
    var out = [];
    for (var e in evaluateQuery(context, qOwnedByBody(wing, EntityType.EDGE)))
    {
        const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter;
        const q = toS(vector(sx * o[0], o[1], o[2]));
        if (q[1] < T_FRONT + 3.0 && q[1] > T_FRONT - BULGE - 4.0 && q[0] > XD[0] - 9 && q[0] < XD[1] + 9 && q[2] > 200.5 && q[2] < XZ[1] + 22
            && evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX) out = append(out, e);
    }
    return out;
}

// =============================================== FEATURES ===============================================
annotation { "Feature Type Name" : "GbG Side Pad Wing X (chair)", "Feature Type Description" : "Round 5c mount X: closed exhaust socket in the wing's leading edge (bulge, swept socket, side teeth, cam bosses, catch notch, rolled lip). Replaces the r5 wing feature." }
export const gbgSidePadWingX = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Remove the modelled wing print supports (support_left/right_wing)", "Default" : true }
        definition.dropSupports is boolean;
        annotation { "Name" : "Build", "Default" : XStop.FULL }
        definition.stop is XStop;
        annotation { "Name" : "Round the bulge crossing", "Default" : true }
        definition.rCross is boolean;
        annotation { "Name" : "Round the mouth lip", "Default" : true }
        definition.rLip is boolean;
    }
    {
        setVariable(context, "gbgSkipped", "");
        if (definition.dropSupports)
        {
            var sup = [];
            for (var b in evaluateQuery(context, qBodyType(qEverything(EntityType.BODY), BodyType.SOLID)))
            {
                var isPlate = false;
                try silent
                {
                    const bb = evBox3d(context, { "topology" : b });
                    const lo = bb.minCorner / millimeter;  const hi = bb.maxCorner / millimeter;
                    const v = evVolume(context, { "entities" : b }) / (centimeter ^ 3);
                    isPlate = v < 6 && min(abs(lo[0]), abs(hi[0])) > 95 && max(abs(lo[0]), abs(hi[0])) < 145 && lo[1] > 40 && hi[1] < 110 && lo[2] > 255 && hi[2] < 315;
                }
                if (isPlate) sup = append(sup, b);
            }
            if (size(sup) > 0) opDeleteBodies(context, id + "dropSup", { "entities" : qUnion(sup) });
        }
        var info = "";
        for (var s in [1, -1])
        {
            const sid = id + (s > 0 ? "L" : "R");
            const probe = Q(9, 20, 300);
            const pw = v3(s * probe[0], probe[1], probe[2]);
            const hit = evaluateQuery(context, qContainsPoint(qBodyType(qEverything(EntityType.BODY), BodyType.SOLID), pw));
            if (size(hit) != 1) throw regenError("Side Pad Wing X: could not find the " ~ (s > 0 ? "left" : "right") ~ " wing (found " ~ size(hit) ~ " bodies)");
            const wing = hit[0];
            var src = wing;
            if (s < 0)
            {
                src = copyOf(context, sid + "src", wing);
                opTransform(context, sid + "srcx", { "bodies" : src, "transform" : mirX() });
            }
            const dbg = definition.stop != XStop.FULL && definition.stop != XStop.LEFTFULL;
            if (definition.stop != XStop.FULL && s < 0) continue;
            var t = {};
            try { t = wingX(context, sid + "x", src); }
            catch (e) { throw regenError("Side Pad Wing X failed at " ~ stageOf(context) ~ ": " ~ toString(e)); }
            if (s < 0)
            {
                opDeleteBodies(context, sid + "dsrc", { "entities" : src });
                opTransform(context, sid + "tm", { "bodies" : qUnion([t.bulge, t.remove, t.socket, t.notch, t.inserts, t.cheek]), "transform" : mirX() });
            }
            if (definition.stop == XStop.TOOLS)
            {
                var vol = "";
                for (var b in evaluateQuery(context, qBodyType(t.bulge, BodyType.SOLID))) vol = vol ~ r1(evVolume(context, { "entities" : b }) / millimeter ^ 3) ~ " ";
                opDeleteBodies(context, sid + "ddr", { "entities" : t.remove });
                name(context, t.bulge, "DEBUG bulge loft");  name(context, t.socket, "DEBUG socket tool");  name(context, t.inserts, "DEBUG inserts");  name(context, t.notch, "DEBUG notch");
                var bd = "";  try silent { bd = getVariable(context, "gbgBulge"); }
                reportFeatureInfo(context, id, "DEBUG: bulge loft volumes " ~ vol ~ "; socket bodies " ~ size(evaluateQuery(context, qBodyType(t.socket, BodyType.SOLID))) ~ " | " ~ bd);
                return;
            }
            opDeleteBodies(context, sid + "drem", { "entities" : t.remove });
            opBoolean(context, sid + "chk", { "tools" : t.cheek, "targets" : wing, "operationType" : BooleanOperationType.SUBTRACTION });
            const steps = [["bulge", t.bulge, BooleanOperationType.UNION],
                           ["socket", t.socket, BooleanOperationType.SUBTRACTION], ["catch notch", t.notch, BooleanOperationType.SUBTRACTION],
                           ["teeth + bosses", t.inserts, BooleanOperationType.UNION]];
            var wq = wing;
            const nSteps = definition.stop == XStop.BULGE ? 1 : (definition.stop == XStop.SOCKET ? 2 : (definition.stop == XStop.NOTCH ? 3 : size(steps)));
            for (var k = 0; k < nSteps; k += 1)
            {
                stage(context, "wing X " ~ steps[k][0]);
                var err = "";
                try
                {
                    if (steps[k][2] == BooleanOperationType.UNION) opBoolean(context, sid + ("b" ~ k), { "tools" : qUnion([wq, steps[k][1]]), "operationType" : BooleanOperationType.UNION });
                    else opBoolean(context, sid + ("b" ~ k), { "tools" : steps[k][1], "targets" : wq, "operationType" : BooleanOperationType.SUBTRACTION });
                }
                catch (e) { err = toString(e); }
                if (err != "") throw regenError("Side Pad Wing X: " ~ steps[k][0] ~ " boolean failed: " ~ err);
                if (steps[k][2] == BooleanOperationType.UNION) wq = one(context, qUnion([wq, steps[k][1]]), "wing after " ~ steps[k][0]);
                if (size(evaluateQuery(context, qBodyType(wq, BodyType.SOLID))) != 1) throw regenError("Side Pad Wing X: the wing is not one solid after " ~ steps[k][0]);
                if (k == 0 && !dbg)
                {
                    // the bulge's crossing with the blade where it fades out: one concave edge loop, rounded R BULGE_FIL (smaller with a warning)
                    stage(context, "crossing edges");
                    var cross = [];
                    if (definition.rCross) for (var e in evaluateQuery(context, qIntersection([qOwnedByBody(wq, EntityType.EDGE), qAdjacent(qCreatedBy(sid + "x" + "bl", EntityType.FACE), AdjacencyType.EDGE, EntityType.EDGE)])))
                        if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONCAVE) cross = append(cross, e);
                    stage(context, "crossing round");
                    const cr = size(cross) > 0 ? roundEdgesR(context, sid + "bx", cross, sideL(s) ~ " bulge crossing round", s, [BULGE_FIL, 3.0, 2.0, 1.5]) : 0;
                    info = info ~ sideL(s) ~ ": bulge crossing " ~ size(cross) ~ " edges R" ~ cr ~ "; ";
                }
            }
            if (dbg)
            {
                for (var k = nSteps; k < size(steps); k += 1) opDeleteBodies(context, sid + ("dleft" ~ k), { "entities" : steps[k][1] });
                reportFeatureInfo(context, id, "DEBUG stopped after " ~ steps[nSteps - 1][0] ~ ": wing volume " ~ r1(evVolume(context, { "entities" : wq }) / millimeter ^ 3));
                return;
            }
            stage(context, "post " ~ sideL(s));
            try
            {
                const w2 = [wq];
                // rolled lip on the mouth
                stage(context, "lip edges");
                const lip = definition.rLip ? lipEdges(context, w2[0], s) : [];
                stage(context, "lip round");
                const lr = size(lip) > 0 ? roundEdgesR(context, sid + "lip", lip, sideL(s) ~ " mouth lip round", s, [LIP_R, 2.5, 2.0, 1.5]) : 0;
                if (size(lip) == 0 && definition.rLip) warn(context, sideL(s) ~ " mouth lip: no edges found");
                stage(context, "name");
                name(context, w2[0], (s > 0 ? "left_wing" : "right_wing") ~ " (reprint GBG-SP-WG-" ~ sideL(s) ~ "-r5c)");
                info = info ~ sideL(s) ~ ": lip R" ~ lr ~ " (" ~ size(lip) ~ " edges); ";
            }
            catch (e) { throw regenError("Side Pad Wing X post-processing failed at " ~ stageOf(context) ~ ": " ~ toString(e)); }
        }
        var msg = "";
        try silent { msg = getVariable(context, "gbgSkipped"); }
        if (msg != "") reportFeatureWarning(context, id, "Finish skipped: " ~ msg);
        else reportFeatureInfo(context, id, info);
    }, { "dropSupports" : true, "stop" : XStop.FULL, "rCross" : true, "rLip" : true });
