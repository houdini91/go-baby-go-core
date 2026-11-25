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
const XD = [2.5, 19.5];  const XZ = [210.0, 300.0];  const XT_END = 10.0;     // plug 17 x 90 stadium, mouth to t' 10
const XDC = 11.0;  const XA = 8.5;  const XZC = 255.0;
const PIV = [-15.27, 304.0];                                    // pitch axis (along d'): t', z (just in front of the mouth's top)
const PHI0 = -15.0;  const PHI_ROT = -9.0;  const S_CAM = 12.0; // start tilt (nose up); push ends at PHI_ROT; push length
const NB1 = 2;  const NB2 = 3;                                  // poses: push + rotate (3 deg / 6 mm apart), pure rotation (3 deg apart): finer steps make near-coincident faces the boolean kernel rejects
const XCLR = 0.35;  const LIPC = 0.25;  const WEDGE = 1.5;  const WEDGE_L = 6.0;
const BOSS = [3.35, 255.0, 3.0, 2.5];                            // cam boss: t', z, r, proud of the wall (t' 3.35: ends 4.0 in front of the socket back wall, room for the R1.5 rounds; lane 4)
const BOSS_CLR = 0.25;
const TOOTH = [1.0, 11.35, 275.0, 288.0, 3.5];                    // side teeth: t' 1 -> into the socket back wall (merged, lane 4), z 275-288 (lane 16: 13 high downward, was 278-288; 277-290 left a 0.5 mm overlap with the plug at the back wall, top z 288-291: one tooth takes 0.86 of the pair in the corner cases -> 2.14 x fuse, l16/xb16_strength.py), 3.5 proud, 45 deg underside
const TOOTH_CLR = 0.25;
const D1_CONTROL = false;                                       // lane 16 negative control (scratch only): true = leave the side-tooth front edges unrounded; the D1 re-check must then WARN
const CATCH = [5.5, 16.5, 2.0, 8.0, 3.0];                       // catch: d' 5.5-16.5, t' 2-8, drops 3.0 below the plug floor
const BULGE = 13.5;  const BULGE_Z = [199.0, 338.0];  const BULGE_IN = 0.4;  const BULGE_FIL = 4.0;   // spec starts at z 189.5: below z 199 the wing's inner corner meets the arm rest (no plain blade section to offset)
const BULGE_ST = [199.0, 202.0, 206.0, 210.0, 214.0, 220.0, 230.0, 240.0, 255.0, 270.0, 285.0, 298.0, 308.0, 318.0, 324.0, 338.0];
const LIP_R = 3.0;
const SOCK_T0 = -30.0;  const ROOF_T0 = 6.0;  const ROOF_RAMP = 3.0;  const ROOF_RR = 2.0;  const ROOF_ANG = 46.0;   // socket loft starts in front of the bulged face; teardrop roof ramps up from ROOF_T0 behind the mouth over ROOF_RAMP, ridge R ROOF_RR
const PIN_L = 22.0;                                             // Ø2 tenon pins (lane 8: 29 -> 22; at 16 into the curved LONG/LOW arm the lower inboard pin broke out of the arm side at x_e + 12.7)
// ---------------- arm (v1.1 path) ----------------
const TAPER_T = -14.0;  const DC = 9.4;  const YEND = 35.0;  const ARM_HOLD = 8.0;   // lane 17: LOW arms run level for 8 mm before the drop (arm-rest clearance)
const ARM_W = 22.0;  const ARM_H = 31.0;  const ARM_H_END = 30.0;  const ARM_R = 10.5;  const GROW = 3.0;  const ROOT_R = 2.5;   // arm root round (the 22 x 31 arm leaves 2.5 of nose face on the long arm)
const YAX = YEND + GROW;
const DROPS = [22.0, 44.0];
// ---------------- joint ----------------
const TEN_W = 16.0;  const TEN_H = 24.0;  const TEN_L = 13.0;  const TEN_R = 3.0;  const JS_DX = 8.0;  const JGAP = 0.3;  const STEP_GAP = 0.1;   // lane 16 (E2 D0): tenon 15 -> 13 (r5 length; the pins already sit x_e - 13 .. + 9, so they now end flush at the tip) and the joint nut 9.5 -> 8.0 from x_e (its slot stays 1.0 inside the tip)
const TPIN = [[4.5, 9.0], [-4.5, 9.0], [4.5, -9.0], [-4.5, -9.0]];  const TPIN_R = 1.15;  const TPIN_IN = 9.5;  const TPIN_X0 = -13.0;   // pins x_e - 13 .. x_e + 9 (13 in the tenon, 9 in the arm; bore end x_e + 9.5 keeps >= 1.2 skin)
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
const BH_R = 5.25;  const BH_K = 3.0;                           // unused since lane 17 (the pad screw is DIN 7991 countersunk); was the ISO 7380 M5 button head counterbore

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
// attempt that records why it failed (box[] = the error / feature error text)
function attemptE(context is Context, id is Id, fn is function, why is box) returns boolean
{
    var ok = false;
    startFeature(context, id);
    try { fn(id); const fe = getFeatureError(context, id); ok = fe == undefined; if (!ok) why[] = toString(fe); }
    catch (e) { why[] = toString(e); }
    if (ok) { endFeature(context, id); return true; }
    abortFeature(context, id);
    return false;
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
// polygon (d', z) of the tip frame extruded along t' from t0 to t1 (unsheared, Q frame)
function dzPrism(context is Context, id is Id, pts is array, t0 is number, t1 is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(Q(0, t0, 0) * millimeter, dirT(), dirD()) });
    // plane x = dirD, y = dirT x dirD = -z  ->  2D (d', -z)
    for (var i = 0; i < size(pts); i += 1)
    {
        const a = pts[i];  const b = pts[(i + 1) % size(pts)];
        skLineSegment(sk, "l" ~ i, { "start" : vector(a[0], -a[1]) * millimeter, "end" : vector(b[0], -b[1]) * millimeter });
    }
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : dirT(), "endBound" : BoundingType.BLIND, "endDepth" : (t1 - t0) * millimeter });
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
function hexPrism(context is Context, id is Id, c is Vector, nIn is Vector, af is number, h is number) { hexPrismR(context, id, c, nIn, af, h, 0); }
// rot 30: flats (not corners) face +-xd (lane 9: the z222 nut, so its flat faces the catch pocket)
function hexPrismR(context is Context, id is Id, c is Vector, nIn is Vector, af is number, h is number, rot is number)
{
    const n = normalize(nIn);
    const rv = af / sqrt(3);
    var xd = cross(n, vector(0, 0, 1));
    if (norm(xd) < 0.3) xd = vector(1, 0, 0);
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane((c - n * (h / 2)) * millimeter, n, normalize(xd)) });
    var pts = [];
    for (var k = 0; k < 6; k += 1) pts = append(pts, vector(rv * cos((k * 60 + rot) * degree), rv * sin((k * 60 + rot) * degree)) * millimeter);
    for (var k = 0; k < 6; k += 1) skLineSegment(sk, "h" ~ k, { "start" : pts[k], "end" : pts[(k + 1) % 6] });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : n, "endBound" : BoundingType.BLIND, "endDepth" : h * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
// hex pocket tool with 2 crush ribs (r 0.3, NUT_RIB into the pocket) on the flats facing +-yd
function hexRibs(context is Context, id is Id, c is Vector, nIn is Vector, af is number, h is number) { hexRibsR(context, id, c, nIn, af, h, 0); }
function hexRibsR(context is Context, id is Id, c is Vector, nIn is Vector, af is number, h is number, rot is number)
{
    hexPrismR(context, id, c, nIn, af, h, rot);
    const n = normalize(nIn);
    var xd = cross(n, vector(0, 0, 1));
    if (norm(xd) < 0.3) xd = vector(1, 0, 0);
    const yd = rot == 0 ? cross(n, normalize(xd)) : normalize(xd);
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
// name / paint: a query that resolves to nothing is recorded (gbgSkipped -> feature warning), never a hard failure
function name(context is Context, q is Query, n is string)
{
    if (size(evaluateQuery(context, q)) == 0) { warn(context, "part to name not found: " ~ n); return; }
    setProperty(context, { "entities" : q, "propertyType" : PropertyType.NAME, "value" : n });
}
function paint(context is Context, q is Query, c is Color)
{
    if (size(evaluateQuery(context, q)) == 0) { warn(context, "part to paint not found"); return; }
    setProperty(context, { "entities" : q, "propertyType" : PropertyType.APPEARANCE, "value" : c });
}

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
    // lane 17 (arm-rest clearance, review finding 3): LOW arms hold their height for the first ARM_HOLD of the path, then drop
    // (S-LO 11.7 -> ~12.5 mm to the arm rest; L-LO 7.5 -> ~8.8, its 12 needs a wider path: PROGRESS session 18). HIGH arms unchanged.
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
function bulgeB(z is number) returns number { return BULGE * ss5((z - BULGE_Z[0]) / 15.0) * ss5((BULGE_Z[1] - z) / 33.0); }
// OUTBOARD ONLY (owner 2026-11-22): weight 0 for d' < 3 (the inner face and the front face inboard of the mouth stay the original
// wing), full outboard of d' 8 and in front of t' 16, faded to 0 by t' 36 on the outer face. The shift is along +d' (a stretch of the
// flat front face, a translation of the outer-front corner and the outer face).
function bulgeW(d is number, t is number) returns number { return ss5((d - 3.0) / 5.0) * ss5((36.0 - t) / 20.0); }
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
    const mu = dir > 0 ? 1 / (1 - LD) : 1.0;                     // lane 14 (F2b): underside 45 deg in the WORLD after the lean (child side)
    const pts = [[wall - dir * 3.0, z1], [wall + dir * p, z1], [wall + dir * p, z0 + p], [wall - dir * 3.0, z0 + p - mu * (p + 3.0)]];   // 45 deg underside carried into the wall (no flat where the wall is tapered)   // 3 into the wall: reaches the wedge-tapered wall at t' 1..4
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
// shifted +d' by bulgeB(z) * bulgeW, inset 0.4 along the normal, closed through the wing's interior (union only)
function bulgeProfile(context is Context, id is Id, ref is Query, z is number) returns Query
{
    var pts = [];
    for (var d = 2.5; d <= 9.6; d += 1.0) { const h = rayS(context, ref, d, -60.0, z, 0, 1); if (h != undefined) pts = append(pts, h); }
    for (var th = -85.0; th <= 0.1; th += 5.0) { const h = rayS(context, ref, 4.0, -4.0, z, cos(th * degree), sin(th * degree)); if (h != undefined) pts = append(pts, h); }
    for (var tt = -6.0; tt <= 36.1; tt += 2.0) { const h = rayS(context, ref, 60.0, tt, z, -1, 0); if (h != undefined) pts = append(pts, h); }
    if (size(pts) < 10) throw regenError("bulge: reference section not found at z " ~ z);
    // order along the skin by the angle around (4, -4), drop near-duplicates
    var srt = [];
    for (var p in pts) srt = append(srt, { "p" : p, "a" : atan2(p[1] + 4.0, p[0] - 4.0) / radian });
    srt = sort(srt, function(x, y) { return x.a - y.a; });
    var clean = [srt[0].p];
    for (var i = 1; i < size(srt); i += 1)
        if (norm(vector(srt[i].p[0] - clean[size(clean) - 1][0], srt[i].p[1] - clean[size(clean) - 1][1])) > 0.4) clean = append(clean, srt[i].p);
    const B = bulgeB(z);
    const inset = z < BULGE_Z[0] + 0.5 ? 1.0 : BULGE_IN;
    var off = [];
    for (var i = 0; i < size(clean); i += 1)
    {
        const a = clean[max(i - 1, 0)];  const b = clean[min(i + 1, size(clean) - 1)];
        const tv = normalize(vector(b[0] - a[0], b[1] - a[1]));
        const nv = vector(tv[1], -tv[0]);                  // outward normal: the walk (front +d', then the outer face +t') is counter-clockwise
        const e = B * bulgeW(clean[i][0], clean[i][1]);
        off = append(off, [clean[i][0] + e - inset * nv[0], clean[i][1] - inset * nv[1]]);
    }
    var dg = "";  try silent { dg = getVariable(context, "gbgBulge"); }
    setVariable(context, "gbgBulge", dg ~ "z" ~ z ~ ": n " ~ size(clean) ~ " d " ~ r1(off[0][0]) ~ ".." ~ r1(off[size(off) - 1][0]) ~ "; ");
    const sk = newSketchOnPlane(context, id, { "sketchPlane" : plane(v3(0, 0, z), vector(0, 0, 1), vector(1, 0, 0)) });
    var sp = [];
    for (var p in off) { const w = QS(p[0], p[1], z); sp = append(sp, vector(w[0], w[1]) * millimeter); }
    skFitSpline(sk, "sp", { "points" : sp });
    // close through the wing's interior (clear of the inner face and strap slit S1)
    const cl = [[7.0, 30.0], [5.0, 10.0], [5.0, -10.0]];   // S1's front edge t' = 19.1 + 1.31 (d' + 4): >= 3.5 behind this path
    var prev = sp[size(sp) - 1];
    for (var i = 0; i < size(cl); i += 1)
    {
        const w = QS(cl[i][0], cl[i][1], z);  const q = vector(w[0], w[1]) * millimeter;
        skLineSegment(sk, "c" ~ i, { "start" : prev, "end" : q });
        prev = q;
    }
    skLineSegment(sk, "cz", { "start" : prev, "end" : sp[0] });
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
function tzPrismF(context is Context, id is Id, pts0 is array, d0 is number, d1 is number)
{
    var pts = [];                                               // drop (near-)duplicate points: zero-length segments fail the sketch
    for (var v in pts0) if (size(pts) == 0 || abs(v[0] - pts[size(pts) - 1][0]) + abs(v[1] - pts[size(pts) - 1][1]) > 1e-3) pts = append(pts, v);
    if (size(pts) > 3 && abs(pts[0][0] - pts[size(pts) - 1][0]) + abs(pts[0][1] - pts[size(pts) - 1][1]) <= 1e-3) pts = resize(pts, size(pts) - 1);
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
// rolled lip as geometry (lead decision 2026-11-22): the socket loft's sections are closed splines through LIP_N points of
// the stadium (same arc-length fraction at every station); every point grows outward by lipG(u), u = tf + LIP_R - t, with tf the
// wing's front face t' measured at that point (ray). lipG is a circle R LIP_R that crosses the front face at LIP_ANG to the
// face's plane and runs on straight in front of it, so the lip has no edge to fillet (the crossing angle is measured after).
const LIP_N = 48;  const LIP_ANG = 5.0;  const LIP_TILT = 3.5;   // lip radius per point: the largest of LIP_RS whose crossing sits where the face tilts <= LIP_TILT deg
const LIP_RS = [3.0, 2.5, 2.0, 1.5];  const LIP_PIN_R = 2.0;
function lipG(u is number, R is number) returns number
{
    const us = R * cos(LIP_ANG * degree);
    if (u <= 0) return 0;
    if (u <= us) return R - sqrt(R * R - u * u);
    const gs = R - sqrt(R * R - us * us);  const k = us / sqrt(R * R - us * us);
    return gs + k * (u - us);
}
// stadium perimeter point at arc-length fraction f: [d', z, nd, nz] (outward normal), half-width a, z range z0..z1
function stadiumPt(f is number, a is number, z0 is number, z1 is number) returns array
{
    const zc = (z0 + z1) / 2;  const c = (z1 - z0) / 2 - a;
    const L = 4 * c + 2 * PI * a;
    var s = (f - floor(f)) * L;
    if (s < c) return [XDC + a, zc + s, 1, 0];                                    // outer side, from the middle up
    s -= c;
    if (s < PI * a) { const th = s / a;  return [XDC + a * cos(th * radian), zc + c + a * sin(th * radian), cos(th * radian), sin(th * radian)]; }
    s -= PI * a;
    if (s < 2 * c) return [XDC - a, zc + c - s, -1, 0];
    s -= 2 * c;
    if (s < PI * a) { const th = PI + s / a;  return [XDC + a * cos(th * radian), zc - c + a * sin(th * radian), cos(th * radian), sin(th * radian)]; }
    s -= PI * a;
    return [XDC + a, zc - c + s, 1, 0];
}
// the socket: ONE loft of sections through the side envelope of the moving plug (+ XCLR), the rolled lip in the same loft,
// plus a teardrop roof loft that starts ROOF_T0 behind the mouth. UNSHEARED; returns the tool bodies. rayBody = the wing as it
// will be before the socket cut (cheek cut + bulge), for the front-face positions.
function socketToolSmooth(context is Context, id is Id, rayBody is Query) returns Query
{
    const c = XCLR;
    const side = [[-70.0, XZ[0] - c], [XT_END - WEDGE_L, XZ[0] - c], [XT_END + c, XZ[0] + WEDGE - c], [XT_END + c, XZ[1] - WEDGE + c], [XT_END - WEDGE_L, XZ[1] + c], [-70.0, XZ[1] + c]];
    const poses = finePoses();
    // front face t' at each perimeter point, grown by LIP_R, of the mouth stadium
    const e0 = envelopeAt(side, poses, true, T_FRONT);
    if (e0 == undefined) throw regenError("socket: no envelope at the mouth");
    const a0 = sockHW(T_FRONT);
    var tf = [];  var rk = [];  var tmin = 1e9;  var tmax = -1e9;  var tiltInfo = "";
    for (var k = 0; k < LIP_N; k += 1)
    {
        const p = stadiumPt(k / LIP_N, a0, e0[0], e0[1]);
        var got = undefined;  var gr = 0;  var worst = 0;
        for (var R in LIP_RS)
        {
            if (got != undefined) continue;
            const h1 = rayS(context, rayBody, p[0] + R * p[2], -60.0, p[1] + R * p[3], 0, 1);
            const h2 = rayS(context, rayBody, p[0] + (R + 0.5) * p[2], -60.0, p[1] + (R + 0.5) * p[3], 0, 1);
            if (h1 == undefined || h2 == undefined) throw regenError("socket lip: no front face at perimeter point " ~ k ~ " (d " ~ r1(p[0]) ~ " z " ~ r1(p[1]) ~ ")");
            const tilt = atan2(h2[1] - h1[1], 0.5) / degree;      // + = the face turns rearward going outward
            worst = tilt;
            const nearPin = p[2] > 0.5 && (abs(p[1] - PIN_Z[0]) < 8 || abs(p[1] - PIN_Z[1]) < 8) && R > LIP_PIN_R;   // keep the lip clear of the pin holes (t' -9)
            if (!nearPin && (tilt <= LIP_TILT || R == LIP_RS[size(LIP_RS) - 1])) { got = h1[1];  gr = R; }
        }
        if (worst > LIP_TILT) tiltInfo = tiltInfo ~ " k" ~ k ~ ":" ~ r1(worst);
        tf = append(tf, got);  rk = append(rk, gr);  tmin = min(tmin, got);  tmax = max(tmax, got);
    }
    // smooth the radius round the perimeter: a running minimum (+-2) then two 3-point averages
    var rm = [];
    for (var k = 0; k < LIP_N; k += 1) { var m = 99;  for (var j = -2; j <= 2; j += 1) m = min(m, rk[(k + j + LIP_N) % LIP_N]);  rm = append(rm, m); }
    for (var pass = 0; pass < 2; pass += 1)
    {
        var sm = [];
        for (var k = 0; k < LIP_N; k += 1) sm = append(sm, (rm[(k + LIP_N - 1) % LIP_N] + rm[k] + rm[(k + 1) % LIP_N]) / 3);
        rm = sm;
    }
    // tf at the smoothed radius
    tmin = 1e9;  tmax = -1e9;
    for (var k = 0; k < LIP_N; k += 1)
    {
        const p = stadiumPt(k / LIP_N, a0, e0[0], e0[1]);
        const h = rayS(context, rayBody, p[0] + rm[k] * p[2], -60.0, p[1] + rm[k] * p[3], 0, 1);
        tf[k] = h[1];  tmin = min(tmin, h[1]);  tmax = max(tmax, h[1]);
    }
    var rmin = 99;  var rmax = 0;
    for (var r in rm) { rmin = min(rmin, r);  rmax = max(rmax, r); }
    setVariable(context, "gbgLip", "lip R " ~ roundToPrecision(rmin, 2) ~ ".." ~ roundToPrecision(rmax, 2) ~ (tiltInfo == "" ? "" : "; tilt > " ~ LIP_TILT ~ " even at R1.5:" ~ tiltInfo));
    var ts = [];
    for (var t = tmin - 0.2; t < tmax + LIP_RS[0] + 0.3; t += 0.15) ts = append(ts, t);
    for (var t = ceil((tmax + LIP_RS[0] + 1.5) / 2.0) * 2.0; t < XT_END + c - 0.01; t += 2.0) ts = append(ts, t);
    ts = append(ts, XT_END + c - 0.05);
    var profs = [];  var roof = [];  var info = "lip tf " ~ r1(tmin) ~ ".." ~ r1(tmax) ~ "; ";
    for (var i = 0; i < size(ts); i += 1)
    {
        const e = envelopeAt(side, poses, true, ts[i]);
        if (e == undefined) throw regenError("socket: no envelope at t' " ~ ts[i]);
        const a = sockHW(ts[i]);
        const sk = newSketchOnPlane(context, id + ("s" ~ i), { "sketchPlane" : plane(Q(XDC, ts[i], 0) * millimeter, -dirT(), dirD()) });
        var sp = [];
        for (var k = 0; k < LIP_N; k += 1)
        {
            const p = stadiumPt(k / LIP_N, a, e[0], e[1]);
            const g = lipG(tf[k] + rm[k] - ts[i], rm[k]);
            sp = append(sp, vector(p[0] + g * p[2] - XDC, p[1] + g * p[3]) * millimeter);
        }
        sp = append(sp, sp[0]);
        skFitSpline(sk, "sp", { "points" : sp });
        skSolve(sk);
        profs = append(profs, qSketchRegion(id + ("s" ~ i)));
        if (ts[i] >= T_FRONT + ROOF_T0 + ROOF_RAMP)
        {
            if (size(roof) == 0)            // D5 (lane 5): no vertical step where the roof starts: a ramp of 3 sections in front of it,
            {                               // the pentagon's top scaled f 0.5 (inside the stadium arch) -> 1 over ROOF_RAMP (> 45 deg)
                for (var j = 0; j <= 3; j += 1)
                {
                    const tj = T_FRONT + ROOF_T0 + ROOF_RAMP * j / 3;
                    const ej = envelopeAt(side, poses, true, tj);
                    if (ej == undefined) throw regenError("socket roof ramp: no envelope at t' " ~ tj);
                    roof = append(roof, roofSection(context, id + ("rr" ~ j), tj, ej, sockHW(tj), 0.5 + 0.5 * j / 3));   // f 0.5, 0.67, 0.83, 1 at 1 mm steps: the crown rises > 55 deg
                }
            }
            roof = append(roof, roofSection(context, id + ("r" ~ i), ts[i], e, a, 1.0));
        }
        if (i % 6 == 0) info = info ~ "t" ~ r1(ts[i]) ~ ":" ~ r1(e[0]) ~ ".." ~ r1(e[1]) ~ " ";
    }
    setVariable(context, "gbgSocket", info);
    opLoft(context, id + "lf", { "profileSubqueries" : profs, "bodyType" : ToolBodyType.SOLID });
    opLoft(context, id + "rf", { "profileSubqueries" : roof, "bodyType" : ToolBodyType.SOLID });
    var sks = [];
    for (var i = 0; i < size(ts); i += 1) { sks = append(sks, qCreatedBy(id + ("s" ~ i), EntityType.BODY)); sks = append(sks, qCreatedBy(id + ("r" ~ i), EntityType.BODY)); }
    for (var j = 0; j <= 3; j += 1) sks = append(sks, qCreatedBy(id + ("rr" ~ j), EntityType.BODY));
    opDeleteBodies(context, id + "dsk", { "entities" : qUnion(sks) });
    opBoolean(context, id + "u", { "tools" : qUnion([solids(context, id + "lf"), solids(context, id + "rf")]), "operationType" : BooleanOperationType.UNION });
    const tb = qBodyType(qUnion([solids(context, id + "lf"), solids(context, id + "rf")]), BodyType.SOLID);
    // D1 (lane 5): the socket's back-end corner loop rounded on the TOOL (R1.5 concave in the cavity); the rounds pass after the
    // cut could not take R1.5 where the merged teeth break that loop into short pieces
    const backF = qCoincidesWithPlane(qOwnedByBody(tb, EntityType.FACE), plane(Q(XDC, XT_END + c - 0.05, 0) * millimeter, dirT()));
    const backE = qAdjacent(backF, AdjacencyType.EDGE, EntityType.EDGE);
    if (size(evaluateQuery(context, backF)) != 1 || !attempt(context, id + "bkr", function(sid) { opFillet(context, sid + "f", { "entities" : backE, "radius" : 1.5 * millimeter }); }))
        warn(context, "socket tool back-end loop R1.5 failed (" ~ size(evaluateQuery(context, backF)) ~ " back faces, " ~ size(evaluateQuery(context, backE)) ~ " edges)");
    return tb;
}
// teardrop roof section at t': pentagon above the stadium centre zc = top - a; f scales its top (1 = full roof, apex ~ a*sqrt2).
// lane 14 (F2b): the flanks print at 45 deg in the WORLD: the section is sheared by the lean (d' += LD z) afterwards, so the
// S-frame slopes are mL = k / (1 - LD k) on the child side (-d') and mR = k / (1 + LD k) on the parent side (k = tan ROOF_ANG,
// lane 15: 46 deg, the STLs measured 44.7 at a 45 deg aim), each tangent to the arch.
function roofSection(context is Context, id is Id, t is number, e is array, a is number, f is number) returns Query
{
    const zc = e[1] - a;
    const kR = tan(ROOF_ANG * degree);  const mL = kR / (1 - LD * kR);  const mR = kR / (1 + LD * kR);   // lane 15: 46 deg in the world (45 + margin for the 0.3 residual)
    const xL = -a * mL / sqrt(1 + mL * mL);  const yL0 = a / sqrt(1 + mL * mL);      // tangent points on the arch
    const xR = a * mR / sqrt(1 + mR * mR);  const yR0 = a / sqrt(1 + mR * mR);
    const xA = (yR0 - yL0 + mR * xR + mL * xL) / (mL + mR);  const yA0 = yL0 + mL * (xA - xL);
    const yb = a * sqrt(0.5) * 0.5;
    const yL = yb + f * (yL0 - yb);  const yR = yb + f * (yR0 - yb);  const ya = yb + f * (yA0 - yb);
    // ridge rounded R ROOF_RR in the section (D1; a sharp ridge that dies into the ramp cannot be filleted afterwards)
    const uL = normalize(vector(xL - xA, yL - ya));  const uR = normalize(vector(xR - xA, yR - ya));
    const beta = acos(dot(uL, uR)) / 2;
    const Lt = ROOF_RR / tan(beta);
    const tR = vector(xA, ya) + uR * Lt;  const tL = vector(xA, ya) + uL * Lt;
    const bis = normalize(uL + uR);
    const cc = vector(xA, ya) + bis * (ROOF_RR / sin(beta));
    const md = cc - bis * ROOF_RR;
    const sk = newSketchOnPlane(context, id, { "sketchPlane" : plane(Q(XDC, t, zc) * millimeter, -dirT(), dirD()) });
    skLineSegment(sk, "a", { "start" : vector(xL, yb) * millimeter, "end" : vector(xR, yb) * millimeter });
    skLineSegment(sk, "b", { "start" : vector(xR, yb) * millimeter, "end" : vector(xR, yR) * millimeter });
    skLineSegment(sk, "c", { "start" : vector(xR, yR) * millimeter, "end" : tR * millimeter });
    skArc(sk, "ap", { "start" : tR * millimeter, "mid" : md * millimeter, "end" : tL * millimeter });
    skLineSegment(sk, "d", { "start" : tL * millimeter, "end" : vector(xL, yL) * millimeter });
    skLineSegment(sk, "e", { "start" : vector(xL, yL) * millimeter, "end" : vector(xL, yb) * millimeter });
    skSolve(sk);
    return qSketchRegion(id);
}
// largest angle (deg) between the two faces' normals along an edge (5 samples): < 10 = a seam, not an edge
function edgeDihedral(context is Context, e is Query) returns number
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
    catch (e)
    {
        var rg = "";
        for (var i = 0; i < size(profs); i += 1) rg = rg ~ size(evaluateQuery(context, profs[i])) ~ " ";
        var bd = "";  try silent { bd = getVariable(context, "gbgBulge"); }
        throw regenError("Side Pad X: bulge loft failed (" ~ size(profs) ~ " stations; regions per station: " ~ rg ~ ") " ~ bd);
    }
    var sks = [];
    for (var i = 0; i < size(BULGE_ST); i += 1) sks = append(sks, qCreatedBy(id + ("bp" ~ i), EntityType.BODY));
    opDeleteBodies(context, id + "bld", { "entities" : qUnion(sks) });
    opDeleteBodies(context, id + "refd", { "entities" : refB });
    // ---- 3 socket tool: the posed plug + XCLR, teardrop roof ----
    stage(context, "wingX: socket tool");
    const cheek = sBox(context, id + "chk", 17.0, 40.0, -20.0, 16.0, 207.0, 276.0);
    const rb = copyOf(context, id + "rb", wing);
    const rbc = copyOf(context, id + "rbc", cheek);
    const rbb = copyOf(context, id + "rbb", solids(context, id + "bl"));
    opBoolean(context, id + "rbs", { "tools" : rbc, "targets" : rb, "operationType" : BooleanOperationType.SUBTRACTION });
    opBoolean(context, id + "rbu", { "tools" : qUnion([rb, rbb]), "operationType" : BooleanOperationType.UNION });
    const rayB = one(context, qUnion([rb, rbb]), "lip ray body");
    const tool = socketToolSmooth(context, id + "sock", rayB);
    opDeleteBodies(context, id + "rbd", { "entities" : rayB });
    opTransform(context, id + "pts", { "bodies" : tool, "transform" : shearS() });
    // catch notch in the floor (seated pose), 0.2 per side
    const notch = sBox(context, id + "cn", CATCH[0] - 0.2, CATCH[1] + 0.2, CATCH[2] - 0.2, CATCH[3] + 0.2, XZ[0] - XCLR - CATCH[4] - 0.2, XZ[0] + 8.0);   // top above the curved floor everywhere: no knife edge, no ceiling (F2b)
    // inserts (teeth + bosses), sheared
    const ins = wingInserts(context, id + "ins", 0.0);
    opTransform(context, id + "inss", { "bodies" : ins, "transform" : shearS() });
    // the old cheek (clamp flap, nut pocket, old pocket's outer wall) stands up to 24.6 proud: cut back to the plain blade
    // before the bulge goes on (the bulge refills the blade there)
    return { "bulge" : solids(context, id + "bl"), "socket" : tool, "notch" : notch, "inserts" : ins, "cheek" : cheek };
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
    var minR = 99;  var failed = 0;  var k = 0;  var where = "";  var stale = 0;
    for (var m in byLen)
    {
        k += 1;
        const e = m.e;
        if (size(evaluateQuery(context, e)) == 0) { stale += 1;  continue; }   // lane 16: consumed by an earlier fillet or re-created: counted, re-checked by the caller
        const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter;
        const q = toS(vector(sx * o[0], o[1], o[2]));
        var got = 0;
        for (var rr in rs)
            if (got == 0 && attempt(context, id + ("e" ~ k ~ "_" ~ round(rr * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : e, "radius" : rr * millimeter, "tangentPropagation" : true }); }))
                got = rr;
        if (got == 0) { failed += 1;  where = where ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(m.l) ~ " dihedral " ~ r1(edgeDihedral(context, e)) ~ ")"; } else minR = min(minR, got);
    }
    if (failed > 0) { var lp = "";  try silent { lp = getVariable(context, "gbgLip") ~ "; " ~ getVariable(context, "gbgPins"); }  warn(context, what ~ ": " ~ failed ~ " of " ~ size(edges) ~ " edges could not take R" ~ rs[size(rs) - 1] ~ ":" ~ where ~ " [" ~ lp ~ "]"); }
    else if (minR < rs[0] || stale > 0) { var pv = "";  try silent { pv = getVariable(context, "gbgSeams"); }  setVariable(context, "gbgSeams", pv ~ what ~ ": R" ~ (minR == 99 ? 0 : minR) ~ ".." ~ rs[0] ~ " on " ~ (size(edges) - stale - failed) ~ " edges, " ~ stale ~ " stale (not attempted here); "); }
    return failed > 0 ? 0 : minR;
}
// D3b / D4: points sampled on the ORIGINAL wing's faces (15 x 15 uv per face, trimmed points dropped) where keep(S point) holds,
// exact B-rep distance to the built wing's faces. mode "inner": child side (S d' < -2, t' -16..60, z 180..360);
// mode "rest": everything at z 175..365 outside the intended change zone (d' > 1.5 and t' < 37 and z 195..345 = bulge, socket,
// lip, cheek, pins): S1/S2, the teardrop channel, the hole column and the z186 hole must be untouched.
function keepPt(mode is string, q is array) returns boolean
{
    if (mode == "inner") return q[0] < -2 && q[1] >= -16 && q[1] <= 60 && q[2] >= 180 && q[2] <= 360;
    return q[2] >= 175 && q[2] <= 365 && !(q[0] > -1.2 && q[1] < 37 && q[2] >= 195 && q[2] <= 345);   // lip reaches d' -0.85
}
function faceDeviation(context is Context, orig is Query, built is Query, sx is number, mode is string) returns string
{
    const bf = qOwnedByBody(built, EntityType.FACE);
    var n = 0;  var mx = 0;  var at = "";  var nf = 0;  var np = 0;
    for (var f in evaluateQuery(context, qOwnedByBody(orig, EntityType.FACE)))
    {
        const bb = evBox3d(context, { "topology" : f });
        const lo = bb.minCorner / millimeter;  const hi = bb.maxCorner / millimeter;
        var any = false;
        for (var cx in [lo[0], hi[0]]) for (var cy in [lo[1], hi[1]]) for (var cz in [lo[2], hi[2]]) if (keepPt(mode, toS(vector(sx * cx, cy, cz)))) any = true;
        if (mode == "inner") { var dmin = 1e9;  for (var cx in [lo[0], hi[0]]) for (var cy in [lo[1], hi[1]]) for (var cz in [lo[2], hi[2]]) dmin = min(dmin, toS(vector(sx * cx, cy, cz))[0]);  any = dmin < -2 && hi[2] >= 180 && lo[2] <= 360; }
        else any = hi[2] >= 175 && lo[2] <= 365;
        if (!any) continue;
        nf += 1;
        for (var i = 0; i <= 14; i += 1) for (var j = 0; j <= 14; j += 1)
        {
            var tp = undefined;
            try silent { tp = evFaceTangentPlane(context, { "face" : f, "parameter" : vector(i / 14, j / 14) }); }
            if (tp == undefined) continue;
            const o = tp.origin / millimeter;
            const q = toS(vector(sx * o[0], o[1], o[2]));
            if (!keepPt(mode, q)) continue;
            if (inW2Patch(context, q)) { np += 1;  continue; }       // D3c: the filled W2 patches are not 'original' any more
            if (evDistance(context, { "side0" : f, "side1" : tp.origin }).distance > 1e-4 * millimeter) continue;   // outside the face's trim
            const d = evDistance(context, { "side0" : bf, "side1" : tp.origin }).distance / millimeter;
            n += 1;
            if (d > mx) { mx = d;  at = "d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]); }
        }
    }
    return nf ~ " faces, " ~ n ~ " pts, max " ~ roundToPrecision(mx, 4) ~ " mm" ~ (at == "" ? "" : " at " ~ at) ~ " (" ~ np ~ " samples on the W2 patches skipped)";
}
// D5: wall thickness round the socket: sample the built wing's faces inside the socket box (S d' 1.5..23.5, t' -16..10.6,
// z 205..313), ray from each point into the material (against the face normal) to the first exit; min per zone. The faces of
// the teeth, cam bosses and catch notch are features, not walls: skipped (by creating op and by their S boxes). Each zone's
// minimum reports the ray direction (S) and the face it hit (type, S box).
function sP(p is Vector, sx is number) returns array { const o = p / millimeter;  return toS(vector(sx * o[0], o[1], o[2])); }
function sStr(q is array) returns string { return "d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]); }
function faceKind(context is Context, f is Query) returns string
{
    var k = "other";
    try silent
    {
        const sd = evSurfaceDefinition(context, { "face" : f });
        if (sd is Plane) k = "plane";
        else if (sd is Cylinder) k = "cyl r" ~ roundToPrecision(sd.radius / millimeter, 2);
        else if (sd is Cone) k = "cone";
        else if (sd is Torus) k = "torus";
    }
    return k;
}
// does a world box (evBox3d) overlap the S-frame box b = [d0, d1, t0, t1, z0, z1]? (S box of the 8 corners)
function boxMeetsS(bb is Box3d, sx is number, b is array) returns boolean
{
    var lo = [1e9, 1e9, 1e9];  var hi = [-1e9, -1e9, -1e9];
    for (var cx in [bb.minCorner[0], bb.maxCorner[0]]) for (var cy in [bb.minCorner[1], bb.maxCorner[1]]) for (var cz in [bb.minCorner[2], bb.maxCorner[2]])
    {
        const q = sP(vector(cx, cy, cz), sx);
        for (var i = 0; i < 3; i += 1) { lo[i] = min(lo[i], q[i]);  hi[i] = max(hi[i], q[i]); }
    }
    return hi[0] >= b[0] && lo[0] <= b[1] && hi[1] >= b[2] && lo[1] <= b[3] && hi[2] >= b[4] && lo[2] <= b[5];
}
function inBoxS(context is Context, f is Query, sx is number, b is array) returns boolean
{
    const bb = evBox3d(context, { "topology" : f });
    for (var cx in [bb.minCorner[0], bb.maxCorner[0]]) for (var cy in [bb.minCorner[1], bb.maxCorner[1]]) for (var cz in [bb.minCorner[2], bb.maxCorner[2]])
    {
        const q = sP(vector(cx, cy, cz), sx);
        if (q[0] < b[0] || q[0] > b[1] || q[1] < b[2] || q[1] > b[3] || q[2] < b[4] || q[2] > b[5]) return false;
    }
    return true;
}
function faceSBox(context is Context, f is Query, sx is number) returns string
{
    const bb = evBox3d(context, { "topology" : f });
    var lo = [1e9, 1e9, 1e9];  var hi = [-1e9, -1e9, -1e9];
    for (var cx in [bb.minCorner[0], bb.maxCorner[0]]) for (var cy in [bb.minCorner[1], bb.maxCorner[1]]) for (var cz in [bb.minCorner[2], bb.maxCorner[2]])
    {
        const q = sP(vector(cx, cy, cz), sx);
        for (var i = 0; i < 3; i += 1) { lo[i] = min(lo[i], q[i]);  hi[i] = max(hi[i], q[i]); }
    }
    return "d " ~ r1(lo[0]) ~ ".." ~ r1(hi[0]) ~ " t " ~ r1(lo[1]) ~ ".." ~ r1(hi[1]) ~ " z " ~ r1(lo[2]) ~ ".." ~ r1(hi[2]);
}
function featPt(q is array) returns boolean
{
    const side = q[0] < 6 || q[0] > 16;
    if (side && q[1] > 0.5 && q[1] < 10.4 && q[2] > 277 && q[2] < 289) return true;                 // side teeth
    if (side && (q[1] - BOSS[0]) * (q[1] - BOSS[0]) + (q[2] - BOSS[1]) * (q[2] - BOSS[1]) < 3.6 * 3.6) return true;   // cam bosses
    return q[0] > CATCH[0] - 0.6 && q[0] < CATCH[1] + 0.6 && q[1] > CATCH[2] - 0.6 && q[1] < CATCH[3] + 0.6 && q[2] < XZ[0] - XCLR + 0.8;   // catch notch
}
function socketWalls(context is Context, built is Query, sx is number, sid is Id) returns string
{
    var zmin = { "inner" : [99, ""], "outer" : [99, ""], "floor" : [99, ""], "roof" : [99, ""], "lower third" : [99, ""], "rear" : [99, ""] };
    const feat = qUnion([qCreatedBy(sid + "x" + "ins", EntityType.FACE), qCreatedBy(sid + "x" + "cn", EntityType.FACE)]);
    const allF = qOwnedByBody(built, EntityType.FACE);
    var nSkip = 0;
    for (var f in evaluateQuery(context, allF))
    {
        const bb = evBox3d(context, { "topology" : f });
        if (bb.maxCorner[2] / millimeter < 205 || bb.minCorner[2] / millimeter > 313) continue;
        if (!boxMeetsS(bb, sx, [1.5, 23.5, -16, 10.6, 205, 313])) continue;          // speed: only faces that reach the socket box
        if (size(evaluateQuery(context, qIntersection([f, feat]))) > 0) { nSkip += 1;  continue; }
        const nb = qUnion([f, qAdjacent(f, AdjacencyType.EDGE, EntityType.FACE)]);
        for (var i = 0; i <= 12; i += 1) for (var j = 0; j <= 12; j += 1)
        {
            var tp = undefined;
            try silent { tp = evFaceTangentPlane(context, { "face" : f, "parameter" : vector(i / 12, j / 12) }); }
            if (tp == undefined) continue;
            const q = sP(tp.origin, sx);
            if (q[0] < 1.5 || q[0] > 23.5 || q[1] < -16 || q[1] > 10.6 || q[2] < 205 || q[2] > 313) continue;
            if (featPt(q)) continue;
            if (evDistance(context, { "side0" : f, "side1" : tp.origin }).distance > 1e-4 * millimeter) continue;
            const nIn = -tp.normal;
            const hits = evRaycast(context, { "entities" : allF, "ray" : line(tp.origin + nIn * 0.02 * millimeter, nIn) });
            var w = -1;  var hit = undefined;
            for (var hh in hits)                                   // first exit through a face that is not this face or its neighbour (corners)
                if (w < 0 && size(evaluateQuery(context, qIntersection([hh.entity, nb]))) == 0) { w = hh.distance / millimeter + 0.02;  hit = hh; }
            if (w < 0) continue;
            var zone = "rear";
            if (q[1] < 9.5) zone = q[0] < 6 ? "inner" : (q[0] > 16 ? "outer" : (q[2] < 255 ? "floor" : "roof"));
            const lo3 = q[2] < 240 && (zone == "inner" || zone == "outer");
            if (zone == "inner") { const b = "iz" ~ (floor(q[2] / 10) * 10);  if (zmin[b] == undefined || w < zmin[b][0]) zmin[b] = [w, ""]; }
            const nearPin = q[0] > 16 && abs(q[1] - PIN_T) < 6 && (abs(q[2] - PIN_Z[0]) < 6 || abs(q[2] - PIN_Z[1]) < 6);
            if (!nearPin && zone != "rear") { const zx = zone ~ " ex-pins"; if (zmin[zx] == undefined || w < zmin[zx][0]) zmin[zx] = [w, sStr(q)]; }
            if (w < zmin[zone][0] || (lo3 && w < zmin["lower third"][0]))
            {
                const q2 = sP(tp.origin + nIn * millimeter, sx);
                const dS = [q2[0] - q[0], q2[1] - q[1], q2[2] - q[2]];
                const where = sStr(q) ~ " ray [" ~ roundToPrecision(dS[0], 2) ~ "," ~ roundToPrecision(dS[1], 2) ~ "," ~ roundToPrecision(dS[2], 2) ~ "] hit " ~ sStr(sP(hit.intersection, sx)) ~ " on " ~ faceKind(context, hit.entity) ~ " [" ~ faceSBox(context, hit.entity, sx) ~ "]";
                if (w < zmin[zone][0]) zmin[zone] = [w, where];
                if (lo3 && w < zmin["lower third"][0]) zmin["lower third"] = [w, where];
            }
        }
    }
    var out = "(skipped " ~ nSkip ~ " feature faces) ";
    for (var k in ["inner", "outer", "floor", "roof", "rear", "lower third"]) out = out ~ k ~ " " ~ roundToPrecision(zmin[k][0], 2) ~ " (" ~ zmin[k][1] ~ "), ";
    for (var k in ["inner ex-pins", "outer ex-pins", "floor ex-pins", "roof ex-pins"]) if (zmin[k] != undefined) out = out ~ k ~ " " ~ roundToPrecision(zmin[k][0], 2) ~ " (" ~ zmin[k][1] ~ "), ";
    out = out ~ "inner by z:";
    for (var z = 200; z <= 310; z += 10) if (zmin["iz" ~ z] != undefined) out = out ~ " " ~ z ~ ":" ~ roundToPrecision(zmin["iz" ~ z][0], 2);
    return out;
}
// webs: exact distance from the socket cavity (socket tool + catch notch faces) to the wing's own holes and slits:
// S1 (world |x| 115.55..118.55), S2 (98.15..101.15), hole column (|x| 75.5, r 1.65), z186 hole, and every cylinder r < 9.
function webChecks(context is Context, built is Query, orig is Query, sx is number) returns string
{
    const allF = qOwnedByBody(built, EntityType.FACE);
    const of = qOwnedByBody(orig, EntityType.FACE);
    var cl0 = [];
    for (var f in evaluateQuery(context, allF))
    {
        const bb = evBox3d(context, { "topology" : f });
        const p = evDistance(context, { "side0" : f, "side1" : (bb.minCorner + bb.maxCorner) / 2 }).sides[0].point;
        const q = sP(p, sx);
        if (q[0] < 1 || q[0] > 21.5 || q[1] < -13.5 || q[1] > 12 || q[2] < 200 || q[2] > 312) continue;
        if (evDistance(context, { "side0" : of, "side1" : p }).distance < 1e-4 * millimeter) continue;   // original face
        cl0 = append(cl0, f);
    }
    const cav = qUnion(cl0);
    const nCav = size(cl0);
    if (nCav == 0) return "webs: NO cavity faces found (createdBy lost) -> COULD NOT LOOK";
    var s1 = [];  var s2 = [];  var hc = [];  var h186 = [];  var cyl = [];
    for (var f in evaluateQuery(context, qSubtraction(allF, cav)))
    {
        const bb = evBox3d(context, { "topology" : f });
        const x0 = min(sx * bb.minCorner[0], sx * bb.maxCorner[0]) / millimeter;  const x1 = max(sx * bb.minCorner[0], sx * bb.maxCorner[0]) / millimeter;
        const zc = (bb.minCorner[2] + bb.maxCorner[2]) / 2 / millimeter;  const zs = (bb.maxCorner[2] - bb.minCorner[2]) / millimeter;
        if (x0 > 115.3 && x1 < 118.8 && zs > 10) s1 = append(s1, f);
        if (x0 > 97.9 && x1 < 101.4 && zs > 10) s2 = append(s2, f);
        var r = 99;
        try silent { const sd = evSurfaceDefinition(context, { "face" : f });  if (sd is Cylinder) r = sd.radius / millimeter; }
        {
            if (r < 9)
            {
                if (abs((x0 + x1) / 2 - 75.5) < 3 && r < 2.2) hc = append(hc, f);
                else if (abs(zc - 186.6) < 3 && r < 2.2) h186 = append(h186, f);
                else cyl = append(cyl, f);
            }
        }
    }
    var out = "webs (cavity " ~ nCav ~ " faces): ";
    for (var g in [["S1", s1], ["S2", s2], ["hole column", hc], ["z186", h186]])
    {
        if (size(g[1]) == 0) { out = out ~ g[0] ~ " NOT FOUND; ";  continue; }
        const d = evDistance(context, { "side0" : cav, "side1" : qUnion(g[1]) });
        out = out ~ g[0] ~ " (" ~ size(g[1]) ~ " faces) min " ~ roundToPrecision(d.distance / millimeter, 2) ~ " cavity " ~ sStr(sP(d.sides[0].point, sx)) ~ " -> " ~ sStr(sP(d.sides[1].point, sx)) ~ "; ";
    }
    var cl = [];
    for (var f in cyl)
    {
        const d = evDistance(context, { "side0" : cav, "side1" : f });
        cl = append(cl, { "d" : d.distance / millimeter, "s" : faceKind(context, f) ~ " [" ~ faceSBox(context, f, sx) ~ "] min " ~ roundToPrecision(d.distance / millimeter, 2) ~ " at " ~ sStr(sP(d.sides[1].point, sx)) });
    }
    cl = sort(cl, function(a, b) { return a.d - b.d; });
    out = out ~ "other cylinders r<9 (" ~ size(cl) ~ ", closest 8):";
    for (var i = 0; i < min(8, size(cl)); i += 1) out = out ~ " (" ~ cl[i].s ~ ")";
    return out;
}
// F2b (wing, upright print, +z up): worst overhang (surface angle from horizontal) of every downward-facing non-original face
// round the socket, per group; and the count of samples under 45 deg.
function printAudit(context is Context, built is Query, orig is Query, sx is number) returns string
{
    const of = qOwnedByBody(orig, EntityType.FACE);
    var g = {};
    for (var f in evaluateQuery(context, qOwnedByBody(built, EntityType.FACE)))
    {
        const bb = evBox3d(context, { "topology" : f });
        if (bb.maxCorner[2] / millimeter < 195 || bb.minCorner[2] / millimeter > 315) continue;
        if (!boxMeetsS(bb, sx, [-1, 30, -16, 12, 195, 315])) continue;               // speed
        for (var i = 0; i <= 8; i += 1) for (var j = 0; j <= 8; j += 1)
        {
            var tp = undefined;
            try silent { tp = evFaceTangentPlane(context, { "face" : f, "parameter" : vector(i / 8, j / 8) }); }
            if (tp == undefined || tp.normal[2] > -0.02) continue;
            const q = sP(tp.origin, sx);
            if (q[0] < -1 || q[0] > 30 || q[1] < -16 || q[1] > 12 || q[2] < 195 || q[2] > 315) continue;
            if (evDistance(context, { "side0" : f, "side1" : tp.origin }).distance > 1e-4 * millimeter) continue;
            if (evDistance(context, { "side0" : of, "side1" : tp.origin }).distance < 1e-4 * millimeter) continue;   // original face
            const a = acos(min(1, -tp.normal[2])) / degree;
            const side = q[0] < 6 || q[0] > 16;
            var k = "other";
            if (q[0] > XD[1] + XCLR - 0.5 && abs(q[1] - PIN_T) < 7 && (abs(q[2] - PIN_Z[0]) < 7 || abs(q[2] - PIN_Z[1]) < 7)) k = "pin holes";
            else if (side && q[1] > 0 && q[1] < 10.5 && q[2] > 275 && q[2] < 291) k = "teeth";
            else if (side && (q[1] - BOSS[0]) * (q[1] - BOSS[0]) + (q[2] - BOSS[1]) * (q[2] - BOSS[1]) < 25) k = "bosses";
            else if (q[2] < XZ[0] + 3.5 && q[0] > CATCH[0] - 1 && q[0] < CATCH[1] + 1 && q[1] > CATCH[2] - 1 && q[1] < CATCH[3] + 1) k = "catch notch";
            else if (q[1] < T_FRONT + ROOF_T0) k = "mouth/lip";
            else if (q[2] > 255) k = "socket roof";
            if (g[k] == undefined) g[k] = [99, "", 0, 0];
            g[k][3] += 1;
            if (a < 45) g[k][2] += 1;
            if (a < g[k][0]) g[k] = [a, sStr(q), g[k][2], g[k][3]];
        }
    }
    var out = "F2b downward faces (worst angle from horizontal, samples < 45 / all):";
    for (var k in ["socket roof", "teeth", "bosses", "catch notch", "pin holes", "mouth/lip", "other"])
        if (g[k] != undefined) out = out ~ " " ~ k ~ " " ~ r1(g[k][0]) ~ " deg at " ~ g[k][1] ~ " (" ~ g[k][2] ~ "/" ~ g[k][3] ~ ");";
    return out;
}
// F3b (wing side): socket clearances as built, by rays inside the cavity: width (d) and height (z) vs the plug (17 x 90),
// catch notch d/t span vs the catch (11 x 6).
function cavRay(context is Context, built is Query, sx is number, q is array, dir is Vector) returns number
{
    const p = QS(q[0], q[1], q[2]);
    const pw = vector(sx * p[0], p[1], p[2]) * millimeter;
    const dw = normalize(vector(sx * dir[0], dir[1], dir[2]));
    const h = evRaycast(context, { "entities" : qOwnedByBody(built, EntityType.FACE), "ray" : line(pw, dw) });
    return size(h) == 0 ? -1 : h[0].distance / millimeter;
}
function fitReport(context is Context, built is Query, sx is number) returns string
{
    var out = "F3b socket (plug 17 x 90, XCLR " ~ XCLR ~ "/side, wedge " ~ WEDGE ~ "): width d at z 240 / height z at d 11:";
    for (var tt in [-12.0, -8.0, -4.0, 0.0, 4.0, 7.0, 9.5])
    {
        const w = cavRay(context, built, sx, [11, tt, 240], dirD()) + cavRay(context, built, sx, [11, tt, 240], -dirD());
        const h = cavRay(context, built, sx, [11, tt, 255], vector(0, 0, 1)) + cavRay(context, built, sx, [11, tt, 255], vector(0, 0, -1));
        out = out ~ " t" ~ tt ~ ": " ~ roundToPrecision(w, 2) ~ " / " ~ roundToPrecision(h, 2) ~ " (plug hw there " ~ roundToPrecision(2 * (sockHW(tt) - XCLR), 2) ~ ");";
    }
    const cz = XZ[0] - XCLR - 1.5;
    const nd = cavRay(context, built, sx, [11, 5, cz], dirD()) + cavRay(context, built, sx, [11, 5, cz], -dirD());
    const nt = cavRay(context, built, sx, [11, 5, cz], dirT()) + cavRay(context, built, sx, [11, 5, cz], -dirT());
    const nz = cavRay(context, built, sx, [11, 5, cz], vector(0, 0, -1));
    out = out ~ " notch d " ~ roundToPrecision(nd, 2) ~ " (catch " ~ (CATCH[1] - CATCH[0]) ~ ") t " ~ roundToPrecision(nt, 2) ~ " (catch " ~ (CATCH[3] - CATCH[2]) ~ ") floor " ~ roundToPrecision(nz + 1.5, 2) ~ " below the socket floor (drop " ~ CATCH[4] ~ ");";
    return out;
}
// W2 report (owner item, measure only): the original wing's two M5 clamp-bolt holes + R7.5 counterbores (z 227.8, 260.7)
// near the socket: counterbore depth and hole length along their axis (S d'), web counterbore floor -> socket, break-through.
function w2Report(context is Context, built is Query, orig is Query, sx is number) returns string
{
    const allF = qOwnedByBody(built, EntityType.FACE);
    const of = qOwnedByBody(orig, EntityType.FACE);
    var cav = [];  var cyl = [];
    for (var f in evaluateQuery(context, allF))
    {
        const bb = evBox3d(context, { "topology" : f });
        const p = evDistance(context, { "side0" : f, "side1" : (bb.minCorner + bb.maxCorner) / 2 }).sides[0].point;
        const q = sP(p, sx);
        var r = 99;  try silent { const sd = evSurfaceDefinition(context, { "face" : f });  if (sd is Cylinder) r = sd.radius / millimeter; }
        if ((abs(r - 7.5) < 0.4 || abs(r - 2.65) < 0.3) && q[0] < 8 && q[1] > -12 && q[1] < 12 && q[2] > 215 && q[2] < 275) { cyl = append(cyl, [f, r]);  continue; }
        if (q[0] < 1 || q[0] > 21.5 || q[1] < -13.5 || q[1] > 12 || q[2] < 200 || q[2] > 312) continue;
        if (evDistance(context, { "side0" : of, "side1" : p }).distance < 1e-4 * millimeter) continue;
        cav = append(cav, f);
    }
    var out = "W2 holes:";
    for (var c in cyl)
    {
        var dlo = 1e9;  var dhi = -1e9;  var zc = 0;  var n = 0;
        for (var i = 0; i <= 10; i += 1) for (var j = 0; j <= 10; j += 1)
        {
            var tp = undefined;  try silent { tp = evFaceTangentPlane(context, { "face" : c[0], "parameter" : vector(i / 10, j / 10) }); }
            if (tp == undefined || evDistance(context, { "side0" : c[0], "side1" : tp.origin }).distance > 1e-4 * millimeter) continue;
            const q = sP(tp.origin, sx);  dlo = min(dlo, q[0]);  dhi = max(dhi, q[0]);  zc += q[2];  n += 1;
        }
        const dc = evDistance(context, { "side0" : qUnion(cav), "side1" : c[0] });
        out = out ~ " (r" ~ roundToPrecision(c[1], 2) ~ " z~" ~ r1(zc / max(1, n)) ~ " d' " ~ roundToPrecision(dlo, 2) ~ ".." ~ roundToPrecision(dhi, 2) ~ ", to the socket " ~ roundToPrecision(dc.distance / millimeter, 2) ~ ")";
    }
    return out;
}
// D3c (owner 2026-11-22): fill the two old W2 M5 clamp-bolt holes (cyl r 2.65) and their child-side R7.5 counterbores
// (z 227.8 / 260.7): delete their faces (+ the counterbore floors) and HEAL, so the original inner face continues across.
// The patch centres (S t', z) go to "gbgW2" (D3b/D4 skip the patches; the patch fairness is audited separately).
function w2Scan(context is Context, wing is Query, sx is number) returns map
{
    var del = [];  var cb = [];  var nh = 0;  var cen = [];
    for (var f in evaluateQuery(context, qOwnedByBody(wing, EntityType.FACE)))
    {
        var r = 99;  try silent { const sd = evSurfaceDefinition(context, { "face" : f });  if (sd is Cylinder) r = sd.radius / millimeter; }
        const isH = abs(r - 2.65) < 0.3;  const isC = abs(r - 7.5) < 0.4;
        if (!isH && !isC) continue;
        const bb = evBox3d(context, { "topology" : f });
        const q = sP(evDistance(context, { "side0" : f, "side1" : (bb.minCorner + bb.maxCorner) / 2 }).sides[0].point, sx);
        if (q[0] > 8 || q[1] < -12 || q[1] > 12 || q[2] < 215 || q[2] > 275) continue;
        del = append(del, f);
        if (isH) nh += 1;
        if (isC) { cb = append(cb, f);  const c = sP((bb.minCorner + bb.maxCorner) / 2, sx);  cen = append(cen, [c[1], c[2]]); }
    }
    return { "del" : del, "cb" : cb, "nh" : nh, "cen" : cen };
}
function fillW2(context is Context, id is Id, wing is Query, sx is number)
{
    const s0 = w2Scan(context, wing, sx);
    const cb = s0.cb;  const nh = s0.nh;  const cen = s0.cen;
    if (size(cb) != 2 || nh < 2) throw regenError("W2 fill: expected 2 counterbores (R7.5) + 2 holes (r2.65) near the socket, found " ~ size(cb) ~ " + " ~ nh);
    // Each counterbore pocket = the R7.5 cylinder + a V channel (two planes) + its floor; the M5 hole runs on from the floor.
    // Pocket faces by flood fill from the counterbore across edges, bounded by an S box round the pocket (stops at the child-side
    // face and the other big faces) and at the hole (r2.65). Route 1: delete the pocket + hole faces and HEAL (the child-side surface continues across). Route 2 if
    // the heal fails: enclose (pocket faces + a G1 fill patch on the child-side opening + a flat cap on the hole) -> solid,
    // + a r2.9 hole filler, unioned. The route taken is reported (gbgW2info).
    var routes = "";
    for (var k = 0; k < 2; k += 1)
    {
        stage(context, "W2 pocket " ~ k);
        const sk = w2Scan(context, wing, sx);       // fresh queries (the previous pocket's heal/union changed the body)
        const del = sk.del;
        var c = undefined;  var bz = 1e9;
        for (var m = 0; m < size(sk.cb); m += 1) if (abs(sk.cen[m][1] - cen[k][1]) < bz) { bz = abs(sk.cen[m][1] - cen[k][1]);  c = sk.cb[m]; }
        if (c == undefined || bz > 2) throw regenError("W2 fill: counterbore " ~ k ~ " (z " ~ r1(cen[k][1]) ~ ") not found again");
        const holes = qUnion(del);
        var pocket = [c];  var front = [c];  var holeF = [];  var nOut = 0;  var outD = "";
        for (var it = 0; it < 6 && size(front) > 0; it += 1)
        {
            var nxt = [];
            for (var g in front)
                for (var f in evaluateQuery(context, qAdjacent(g, AdjacencyType.EDGE, EntityType.FACE)))
                {
                    if (size(evaluateQuery(context, qIntersection([f, qUnion(pocket)]))) > 0) continue;
                    if (size(evaluateQuery(context, qIntersection([f, holes]))) > 0)
                    { if (size(evaluateQuery(context, qIntersection([f, qUnion(holeF)]))) == 0) holeF = append(holeF, f);  continue; }
                    if (!inBoxS(context, f, sx, [-16, 10, -16, 16, cen[k][1] - 9.5, cen[k][1] + 9.5])) { nOut += 1;  outD = outD ~ " {" ~ faceKind(context, f) ~ " " ~ faceSBox(context, f, sx) ~ "}";  continue; }   // not part of this pocket
                    pocket = append(pocket, f);  nxt = append(nxt, f);
                }
            front = nxt;
        }
        const pq = qUnion(pocket);
        const pbox = faceSBox(context, pq, sx);
        if (size(pocket) > 16)
        {
            var pl = "";
            for (var f in pocket)
            {
                var r = "";  try silent { const sd = evSurfaceDefinition(context, { "face" : f });  if (sd is Cylinder) r = " r" ~ roundToPrecision(sd.radius / millimeter, 2); }
                pl = pl ~ " {" ~ faceKind(context, f) ~ r ~ " A" ~ r1(evArea(context, { "entities" : f }) / millimeter ^ 2) ~ " " ~ faceSBox(context, f, sx) ~ "}";
            }
            throw regenError("W2 fill: pocket " ~ k ~ " flood fill ran away (" ~ size(pocket) ~ " faces, holes known " ~ size(del) ~ ":" ~ pl ~ "; outside:" ~ outD ~ ")");
        }
        var ok = attempt(context, id + ("h" ~ k), function(sid) { opDeleteFace(context, sid + "df", { "deleteFaces" : qUnion([pq, qUnion(holeF)]), "includeFillet" : false, "capVoid" : false, "leaveOpen" : false }); });
        if (ok) { routes = routes ~ " pocket " ~ k ~ " (" ~ size(pocket) ~ " faces + " ~ size(holeF) ~ " hole faces, " ~ pbox ~ "): heal;";  continue; }
        // route 2: enclose
        var childE = [];          // every boundary edge of the pocket face set except the hole's: the child-side opening
        for (var e in evaluateQuery(context, qAdjacent(pq, AdjacencyType.EDGE, EntityType.EDGE)))
        {
            const af = qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE);
            if (size(evaluateQuery(context, qSubtraction(af, pq))) == 0) continue;                       // inside the pocket
            if (size(holeF) > 0 && size(evaluateQuery(context, qIntersection([af, qUnion(holeF)]))) > 0) continue;   // hole rim
            childE = append(childE, e);
        }
        childE = qUnion(childE);
        const holeE = qIntersection([qAdjacent(pq, AdjacencyType.EDGE, EntityType.EDGE), qAdjacent(qUnion(holeF), AdjacencyType.EDGE, EntityType.EDGE)]);
        stage(context, "W2 enclose " ~ k ~ " (" ~ size(pocket) ~ " faces, child edges " ~ size(evaluateQuery(context, childE)) ~ ", hole edges " ~ size(evaluateQuery(context, holeE)) ~ ", " ~ pbox ~ ")");
        var cont = "G1";
        if (!attempt(context, id + ("fc" ~ k), function(sid) { opFillSurface(context, sid + "f", { "edgesG1" : childE }); }))
        {
            cont = "G0";
            opFillSurface(context, id + ("fc" ~ k) + "f", { "edgesG0" : childE });
        }
        if (size(holeF) > 0) opFillSurface(context, id + ("fh" ~ k), { "edgesG0" : holeE });
        opExtractSurface(context, id + ("xp" ~ k), { "faces" : pq });
        const sheets = qUnion([qCreatedBy(id + ("fc" ~ k) + "f", EntityType.BODY), qCreatedBy(id + ("fh" ~ k), EntityType.BODY), qCreatedBy(id + ("xp" ~ k), EntityType.BODY)]);
        opEnclose(context, id + ("en" ~ k), { "entities" : sheets, "mergeResults" : true });
        opDeleteBodies(context, id + ("ds" ~ k), { "entities" : qBodyType(sheets, BodyType.SHEET) });
        if (size(holeF) == 0)
        {
            opBoolean(context, id + ("u" ~ k), { "tools" : qUnion([wing, qCreatedBy(id + ("en" ~ k), EntityType.BODY)]), "operationType" : BooleanOperationType.UNION });
            routes = routes ~ " pocket " ~ k ~ " (" ~ size(pocket) ~ " faces, no hole at its floor, " ~ pbox ~ "): heal failed -> enclose + " ~ cont ~ " fill patch;";
            continue;
        }
        // hole filler along the hole axis, from the floor cap 12 into the wing (the socket cut takes what is inside the cavity)
        const hcyl = evSurfaceDefinition(context, { "face" : holeF[0] });
        var ha = hcyl.coordSystem.zAxis;  const ho = hcyl.coordSystem.origin;
        const hb = evBox3d(context, { "topology" : qCreatedBy(id + ("fh" ~ k), EntityType.FACE) });
        const hcap = ho + ha * dot((hb.minCorner + hb.maxCorner) / 2 - ho, ha);
        const pcb = evBox3d(context, { "topology" : c });
        if (dot((pcb.minCorner + pcb.maxCorner) / 2 - hcap, ha) / millimeter > 0) ha = -ha;      // ha -> away from the pocket
        fCylinder(context, id + ("hf" ~ k), { "topCenter" : hcap - ha * 0.5 * millimeter, "bottomCenter" : hcap + ha * 12 * millimeter, "radius" : 2.9 * millimeter });
        opBoolean(context, id + ("u" ~ k), { "tools" : qUnion([wing, qCreatedBy(id + ("en" ~ k), EntityType.BODY), qCreatedBy(id + ("hf" ~ k), EntityType.BODY)]), "operationType" : BooleanOperationType.UNION });
        routes = routes ~ " pocket " ~ k ~ " (" ~ size(pocket) ~ " faces, " ~ pbox ~ "): heal failed -> enclose + " ~ cont ~ " fill patch + r2.9 hole filler;";
    }
    setVariable(context, "gbgW2", cen);
    var pv = "";  try silent { pv = getVariable(context, "gbgW2info"); }
    setVariable(context, "gbgW2info", pv ~ "W2 fill " ~ (sx > 0 ? "L" : "R") ~ ":" ~ routes ~ " patches at t/z " ~ r1(cen[0][0]) ~ "/" ~ r1(cen[0][1]) ~ ", " ~ r1(cen[1][0]) ~ "/" ~ r1(cen[1][1]) ~ "; ");
}
function inW2Patch(context is Context, q is array) returns boolean
{
    var cen = [];  try silent { cen = getVariable(context, "gbgW2"); }
    for (var c in cen) if (q[0] < 1.5 && (q[1] - c[0]) * (q[1] - c[0]) + (q[2] - c[1]) * (q[2] - c[1]) < 9.0 * 9.0) return true;
    return false;
}
// patch fairness: edges of the built wing on the filled patches (d' < 1.5, within 9 of a centre): count >= 10 deg, max dihedral
function w2Fair(context is Context, built is Query, sx is number) returns string
{
    var n = 0;  var mx = 0;  var tot = 0;
    for (var e in evaluateQuery(context, qOwnedByBody(built, EntityType.EDGE)))
    {
        var tl = undefined;  try silent { tl = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }); }
        if (tl == undefined) continue;
        if (!inW2Patch(context, sP(tl.origin, sx))) continue;
        tot += 1;
        var a = 0;  try silent { a = edgeDihedral(context, e); }
        mx = max(mx, a);  if (a >= 10) n += 1;
    }
    return "W2 patches: " ~ tot ~ " edges on the patches, " ~ n ~ " >= 10 deg, max " ~ r1(mx) ~ " deg";
}
// D1: edges of the built wing in the change zone (S d' > -1.5, t' < 37, z 195..345) with a dihedral >= 10 deg, minus the
// edges lying on the ORIGINAL wing's edges (untouched) and the pin countersink edges on the outer face (filled by the DIN 7991
// head / flush cap). Returns { "edges", "csk", "onOrig", "tot" }.
function isCskPt(q is array) returns boolean
{
    return q[0] > XD[1] + XCLR + 4.0 && abs(q[1] - PIN_T) < 7 && (abs(q[2] - PIN_Z[0]) < 7 || abs(q[2] - PIN_Z[1]) < 7);
}
function sharpEdges(context is Context, built is Query, orig is Query, sx is number) returns map
{
    var out = [];  var tot = 0;  var onOrig = 0;  var csk = 0;
    const oe = qOwnedByBody(orig, EntityType.EDGE);
    for (var e in evaluateQuery(context, qOwnedByBody(built, EntityType.EDGE)))
    {
        var tl = undefined;  try silent { tl = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }); }
        if (tl == undefined) continue;                     // degenerate edge (no tangent)
        const q = sP(tl.origin, sx);
        if (q[0] <= -1.5 || q[1] >= 37 || q[2] < 195 || q[2] > 345) continue;
        tot += 1;
        if (evDistance(context, { "side0" : oe, "side1" : tl.origin }).distance < 1e-4 * millimeter) { onOrig += 1;  continue; }
        var a = 0;  try silent { a = edgeDihedral(context, e); }
        if (a < 10) continue;
        if (isCskPt(q)) { csk += 1;  continue; }
        out = append(out, e);
    }
    return { "edges" : out, "csk" : csk, "onOrig" : onOrig, "tot" : tot };
}
function convexOnly(context is Context, edges is array) returns array
{
    var out = [];
    for (var e in edges) { var cv = EdgeConvexityType.CONVEX;  try silent { cv = evEdgeConvexity(context, { "edge" : e }); }  if (cv != EdgeConvexityType.CONCAVE) out = append(out, e); }
    return out;
}
// the edges the D1 pass rounds: all of them, except (D1_CONTROL only) the side-tooth front edges, left sharp on purpose
function d1Todo(context is Context, edges is array, sx is number) returns array
{
    if (!D1_CONTROL) return edges;
    var out = [];
    for (var e in edges)
    {
        const q = sP(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin, sx);
        if (!(q[1] > TOOTH[0] - 0.7 && q[1] < TOOTH[0] + 0.7 && q[2] > TOOTH[2] - 1 && q[2] < TOOTH[3] + 1)) out = append(out, e);
    }
    return out;
}
function sharpAudit(context is Context, built is Query, orig is Query, sx is number) returns string
{
    const r = sharpEdges(context, built, orig, sx);
    var where = "";  var n = 0;
    for (var e in r.edges)
    {
        n += 1;
        if (n > 60) break;
        const q = sP(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin, sx);
        var cv = "?";  try silent { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX ? "vex" : "cav"; }
        where = where ~ " (" ~ r1(q[0]) ~ " " ~ r1(q[1]) ~ " " ~ r1(q[2]) ~ " " ~ round(edgeDihedral(context, e)) ~ cv ~ " " ~ r1(evLength(context, { "entities" : e }) / millimeter) ~ ")";
    }
    return r.tot ~ " edges in the zone, " ~ r.onOrig ~ " on original edges, " ~ r.csk ~ " countersink edges (covered by the DIN 7991 head/cap), " ~ size(r.edges) ~ " others with dihedral >= 10:" ~ where;
}
// keep the edges whose dihedral is >= 10 deg; the others are seams (not edges): recorded with their angle, not rounded
function realEdges(context is Context, edges is array, what is string, sx is number) returns array
{
    var out = [];  var seams = "";
    for (var e in edges)
    {
        const a = edgeDihedral(context, e);
        if (a >= 10) { out = append(out, e); continue; }
        const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter;
        const q = toS(vector(sx * o[0], o[1], o[2]));
        seams = seams ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(evLength(context, { "entities" : e }) / millimeter) ~ " max " ~ r1(a) ~ " deg)";
    }
    var prev = "";  try silent { prev = getVariable(context, "gbgSeams"); }
    if (seams != "") setVariable(context, "gbgSeams", prev ~ what ~ ": " ~ (size(edges) - size(out)) ~ " seams <10 deg, not rounded:" ~ seams ~ "; ");
    return out;
}
// the pin holes' circular edge on the socket wall (centre at d' = the wall, t' PIN_T, z PIN_Z)
function isPinEdge(context is Context, e is Query, sx is number) returns boolean
{
    const bb = evBox3d(context, { "topology" : e });
    const c = (bb.minCorner + bb.maxCorner) / 2 / millimeter;
    const q = toS(vector(sx * c[0], c[1], c[2]));
    return abs(q[1] - PIN_T) < 1.0 && (abs(q[2] - PIN_Z[0]) < 1.0 || abs(q[2] - PIN_Z[1]) < 1.0) && abs(q[0] - (XD[1] + XCLR)) < 1.5;
}
function pinEdges(context is Context, wing is Query, sx is number) returns array
{
    var out = [];
    for (var e in evaluateQuery(context, qOwnedByBody(wing, EntityType.EDGE))) if (isPinEdge(context, e, sx)) out = append(out, e);
    return out;
}
// rolled lip: convex edges of the wing at the mouth (in front of t' T_FRONT + 3, around the socket's mouth region)
function lipEdges(context is Context, wing is Query, sx is number) returns array
{
    var out = [];
    for (var e in evaluateQuery(context, qOwnedByBody(wing, EntityType.EDGE)))
    {
        const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter;
        const q = toS(vector(sx * o[0], o[1], o[2]));
        if (isPinEdge(context, e, sx)) continue;
        if (q[1] < T_FRONT + 3.0 && q[1] > T_FRONT - BULGE - 4.0 && q[0] > XD[0] - 3 && q[0] < XD[1] + 9 && q[2] > 200.5 && q[2] < XZ[1] + 22
            && evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX) out = append(out, e);
    }
    return out;
}

// (t', z) polygon of the S frame extruded along d from d0 to d1, built directly leaned
function tzPolyS(context is Context, id is Id, pts is array, d0 is number, d1 is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : tzPlaneS(d0) });
    for (var i = 0; i < size(pts); i += 1)
    {
        const a = pts[i];  const b = pts[(i + 1) % size(pts)];
        skLineSegment(sk, "l" ~ i, { "start" : tz2(a[0], a[1]), "end" : tz2(b[0], b[1]) });
    }
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : dirD(), "endBound" : BoundingType.BLIND, "endDepth" : (d1 - d0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
// joint nut + screw hole in the tenon, 4 x Ø2 pin bores across its root
export function tenonCuts(context is Context, id is Id, carrier is Query, xe is number, zp is number)
{
    const xj = xe - JS_DX;
    for (var i = 0; i < size(TPIN); i += 1)
        cylAx(context, id + ("tp" ~ i), vector(xe - TEN_L - 0.5, YAX + TPIN[i][0], zp + TPIN[i][1]), vector(xe + TPIN_IN, YAX + TPIN[i][0], zp + TPIN[i][1]), TPIN_R);
    // side-entry nut slot (flats on +-x), 2 crush ribs 0.15 on the flats: the nut is pressed in once and stays
    fCuboid(context, id + "ns", { "corner1" : v3(xj - M5_NUT_AF / 2, YAX - TEN_W / 2 - 1, zp - 4.8), "corner2" : v3(xj + M5_NUT_AF / 2, YAX - 1.0 + M5_NUT_P / 2, zp + 4.8) });
    for (var k in [-1, 1])
        cylAx(context, id + ("nr" ~ (k + 1)), vector(xj + k * (M5_NUT_AF / 2 + 0.3 - NUT_RIB), YAX - TEN_W / 2 - 2, zp), vector(xj + k * (M5_NUT_AF / 2 + 0.3 - NUT_RIB), YAX + 3, zp), 0.3);
    opBoolean(context, id + "nrc", { "tools" : qUnion([solids(context, id + "nr0"), solids(context, id + "nr2")]), "targets" : qCreatedBy(id + "ns", EntityType.BODY), "operationType" : BooleanOperationType.SUBTRACTION });
    cylAx(context, id + "h", vector(xj, YAX + TEN_W, zp), vector(xj, YAX - TEN_W / 2 - 1, zp), M5_CLEAR / 2);
    opBoolean(context, id + "op", { "tools" : solids(context, id), "targets" : carrier, "operationType" : BooleanOperationType.SUBTRACTION });
}

// =============================================== PAD (shell, ring, foam, cover) ===============================================
function shellXi(y is number, xs is number) returns number
{
    const ex = A_REF * max(1 - abs((y - YC_REF) / B_REF) ^ 3, 0) ^ (1 / 3);
    return xs - SHELL_T - WRAP * (A_REF - ex);
}
function padOutlineYZ(zc is number, ins is number) returns array
{
    var o = [];
    const ym = (PAD_Y0 + PAD_Y1) / 2;  const hy = (PAD_Y1 - PAD_Y0) / 2 - ins;  const hz = PAD_H / 2 - ins;
    for (var k = 0; k < 72; k += 1)
    {
        const a = 2 * PI * k / 72;
        const c = cos(a * radian);  const s = sin(a * radian);
        o = append(o, [ym + hy * sgn(c) * abs(c) ^ (2 / SE_P), zc + hz * sgn(s) * abs(s) ^ (2 / SE_P)]);
    }
    return o;
}
function yzPrism(context is Context, id is Id, pts is array, x0 is number, x1 is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(v3(x0, 0, 0), vector(1, 0, 0), vector(0, 1, 0)) });
    var p = [];
    for (var q in pts) p = append(p, vector(q[0], q[1]) * millimeter);
    p = append(p, p[0]);
    skFitSpline(sk, "s", { "points" : p });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : vector(1, 0, 0), "endBound" : BoundingType.BLIND, "endDepth" : (x1 - x0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
function planStrip(context is Context, id is Id, xs is number, a is number, b is number, z0 is number, z1 is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(v3(0, 0, z0), vector(0, 0, 1), vector(1, 0, 0)) });
    var pa = [];  var pb = [];
    for (var y in linspace(PAD_Y0 - 4, PAD_Y1 + 4, 15)) { pa = append(pa, vector(shellXi(y, xs) + a, y) * millimeter);  pb = append(pb, vector(shellXi(y, xs) + b, y) * millimeter); }
    skFitSpline(sk, "sa", { "points" : pa });
    skFitSpline(sk, "sb", { "points" : pb });
    skLineSegment(sk, "e0", { "start" : pa[0], "end" : pb[0] });
    skLineSegment(sk, "e1", { "start" : pa[size(pa) - 1], "end" : pb[size(pb) - 1] });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : vector(0, 0, 1), "endBound" : BoundingType.BLIND, "endDepth" : (z1 - z0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
// band between outline insets i0 < i1, x between shell-relative a..b (a ring in the back face)
function band(context is Context, id is Id, xs is number, zc is number, i0 is number, i1 is number, a is number, b is number)
{
    planStrip(context, id + "s", xs, a, b, zc - PAD_H / 2 - 2, zc + PAD_H / 2 + 2);
    yzPrism(context, id + "o", padOutlineYZ(zc, i0), xs - 80, xs + 20);
    yzPrism(context, id + "i", padOutlineYZ(zc, i1), xs - 80, xs + 20);
    opBoolean(context, id + "r", { "tools" : solids(context, id + "i"), "targets" : solids(context, id + "o"), "operationType" : BooleanOperationType.SUBTRACTION });
    intersectInto(context, id + "x", solids(context, id + "o"), solids(context, id + "s"));
}
// dovetail rail along y (male) on the pad back at height zr; length y0..y1; x from xb (sunk 0.5) outward
function dovetail(context is Context, id is Id, xb is number, zr is number, y0 is number, y1 is number, wr is number, wt is number, h is number)
{
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(v3(0, y0, 0), vector(0, 1, 0), vector(1, 0, 0)) });
    const pts = [[xb - 0.6, zr - wr / 2], [xb, zr - wr / 2], [xb + h, zr - wt / 2], [xb + h, zr + wt / 2], [xb, zr + wr / 2], [xb - 0.6, zr + wr / 2]];
    for (var i = 0; i < size(pts); i += 1)
    {
        const a = pts[i];  const b = pts[(i + 1) % size(pts)];
        skLineSegment(sk, "l" ~ i, { "start" : vector(a[0], -a[1]) * millimeter, "end" : vector(b[0], -b[1]) * millimeter });
    }
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : vector(0, 1, 0), "endBound" : BoundingType.BLIND, "endDepth" : (y1 - y0) * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
}
// pad shell around zc (untilted): plain curved plate, cover groove with the snap undercut, one dovetail rail with the pad screw
export function buildPadShell(context is Context, id is Id, xs is number, zc is number) returns Query
{
    planStrip(context, id + "st", xs, 0, SHELL_T, zc - PAD_H / 2 - 2, zc + PAD_H / 2 + 2);
    yzPrism(context, id + "ol", padOutlineYZ(zc, 0), xs - 80, xs + 20);
    intersectInto(context, id + "x", solids(context, id + "ol"), solids(context, id + "st"));
    const plate = one(context, solids(context, id + "ol"), "pad plate");
    const xb = shellXi(PS_Y, xs) + SHELL_T;
    dovetail(context, id + "dv", xb, zc, DV_FRONT + 0.3, FOOT_Y[1], DV[0], DV[1], DV[2]);
    // snap bump on the rail top (30 deg ramp toward the open back of the groove, 60 deg on the stop side)
    xyPrism(context, id + "bp", [[xb + DV[2] - 0.05, SNAP_Y[0] - SNAP_H * 1.7], [xb + DV[2] + SNAP_H, SNAP_Y[0]], [xb + DV[2] + SNAP_H, SNAP_Y[1] - 0.3], [xb + DV[2] - 0.05, SNAP_Y[1]]], zc - 3.0, zc + 3.0);
    opBoolean(context, id + "u", { "tools" : qUnion([solids(context, id + "ol"), solids(context, id + "dv"), solids(context, id + "bp")]), "operationType" : BooleanOperationType.UNION });
    one(context, qUnion([solids(context, id + "ol"), solids(context, id + "dv"), solids(context, id + "bp")]), "pad shell");
    const body = qBodyType(qUnion([qCreatedBy(id + "ol", EntityType.BODY), qCreatedBy(id + "dv", EntityType.BODY), qCreatedBy(id + "bp", EntityType.BODY)]), BodyType.SOLID);
    const K = id + "cut";
    band(context, K + "g", xs, zc, GROOVE[0], GROOVE[1], SHELL_T - GROOVE_D, SHELL_T + 1);
    band(context, K + "u", xs, zc, RING[1] - 0.2, UNDERCUT, SHELL_T - GROOVE_D, SHELL_T - GROOVE_D + 1.0);    // snap undercut
    // pad screw: lane 17 (owner rule): M5 x 12 DIN 7991 countersunk (the tenon screw's type) from the child side, head flush in a 90 deg
    // countersink under the foam, through the rail into the foot's nut (tip xb + 7.5 = 2.7 into the 4.0 nut; was M5 x 10 ISO 7380)
    cylAx(context, K + "ph", vector(xb - SHELL_T - 1, PS_Y, zc), vector(xb + DV[2] + 1, PS_Y, zc), M5_CLEAR / 2);
    fCone(context, K + "cb", { "bottomCenter" : v3(xb - SHELL_T + (CSK_M5_R - 2.75), PS_Y, zc), "topCenter" : v3(xb - SHELL_T - 0.05, PS_Y, zc), "bottomRadius" : 2.75 * millimeter, "topRadius" : (CSK_M5_R + 0.05) * millimeter });
    opBoolean(context, id + "cutop", { "tools" : solids(context, K), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    const pb = evaluateQuery(context, body);
    if (size(pb) != 1)
    {
        var info2 = "";
        for (var b in pb) info2 = info2 ~ " vol " ~ r1(evVolume(context, { "entities" : b }) / millimeter ^ 3) ~ " " ~ bboxStr(context, b);
        throw regenError("pad shell after cuts: " ~ size(pb) ~ " bodies:" ~ info2);
    }
    // lane 17 (D1 kit re-check): the shell's outer rim on the BACK face (outside the cover's wrap, 285 mm per pad) was a sharp
    // 90 deg edge: round it R1.5 (fallback 1.0)
    {
        var rimE = [];
        for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
        {
            if (evEdgeConvexity(context, { "edge" : e }) != EdgeConvexityType.CONVEX || edgeDihedral(context, e) < 10) continue;
            const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter;
            if (o[0] < shellXi(o[1], xs) + SHELL_T - 0.3) continue;                   // back face only
            var side = false;
            for (var f in evaluateQuery(context, qIntersection([qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE), qCreatedBy(id + "ol", EntityType.FACE)])))
            {
                var nx = 1;  try silent { nx = abs(nrm(context, f, o * millimeter)[0]); }
                if (nx < 0.5) side = true;
            }
            if (side) rimE = append(rimE, e);
        }
        var rr = 0;
        for (var r0 in [1.5, 1.0])
            if (rr == 0 && size(rimE) > 0 && attempt(context, id + ("brim" ~ round(r0 * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(rimE), "radius" : r0 * millimeter }); }))
                rr = r0;
        if (size(rimE) == 0 || rr == 0) warn(context, "pad shell back rim round failed (" ~ size(rimE) ~ " edges)");
        else if (rr < 1.5) warn(context, "pad shell back rim only R" ~ rr);
    }
    // rail ends: round the free back end (front end butts on the groove's closed front)
    return body;
}
export function buildClipRing(context is Context, id is Id, xs is number, zc is number) returns Query
{
    band(context, id + "b", xs, zc, RING[0], RING[1], SHELL_T - RING[2], SHELL_T);
    band(context, id + "s", xs, zc, RING[0] + 0.6, RING[1] + BARB, SHELL_T - GROOVE_D + 0.15, SHELL_T - GROOVE_D + 0.85);   // snap barb
    opBoolean(context, id + "u", { "tools" : qUnion([solids(context, id + "b" + "o"), solids(context, id + "s" + "o")]), "operationType" : BooleanOperationType.UNION });
    return one(context, qUnion([solids(context, id + "b" + "o"), solids(context, id + "s" + "o")]), "clip ring");
}
// reference foam + cover (not printed)
export function buildCushion(context is Context, id is Id, xs is number, zc is number, foam is number) returns map
{
    planStrip(context, id + "fs", xs, -foam, 0.0, zc - PAD_H / 2 - 4, zc + PAD_H / 2 + 4);
    yzPrism(context, id + "fo", padOutlineYZ(zc, 0.5), xs - 80, xs + 20);
    intersectInto(context, id + "f", solids(context, id + "fo"), solids(context, id + "fs"));
    const fm = one(context, solids(context, id + "fo"), "foam");
    // lane 8: the foam's child-face edges take the cover's INSIDE radius (they stuck out past the cover's rounded rim, 166 mm3)
    var frim = [];
    for (var e in evaluateQuery(context, qOwnedByBody(fm, EntityType.EDGE)))
        if (evBox3d(context, { "topology" : e }).maxCorner[0] < (shellXi(10, xs) - foam / 2) * millimeter) frim = append(frim, e);
    finishEdges(context, id + "fr", qUnion(frim), min(10.0, foam * 0.8 + 2) - COVER_T, "foam rim round");
    // cover: 3 mm skin over the foam face, round the edges and onto the back face up to the groove
    planStrip(context, id + "cs", xs, -foam - COVER_T, SHELL_T - GROOVE_D + 0.4, zc - PAD_H / 2 - 6, zc + PAD_H / 2 + 6);
    yzPrism(context, id + "co", padOutlineYZ(zc, -COVER_T + 0.5), xs - 80, xs + 20);
    intersectInto(context, id + "c", solids(context, id + "co"), solids(context, id + "cs"));
    const cv = one(context, solids(context, id + "co"), "cover");
    var rim = [];
    for (var e in evaluateQuery(context, qOwnedByBody(cv, EntityType.EDGE)))
        if (evBox3d(context, { "topology" : e }).maxCorner[0] < (shellXi(10, xs) - foam / 2) * millimeter) rim = append(rim, e);
    finishEdges(context, id + "r", qUnion(rim), min(10.0, foam * 0.8 + 2), "cover rim round");
    // hollow it: everything inside the cover that the shell + foam occupy
    planStrip(context, id + "hs", xs, -foam, SHELL_T + 2, zc - PAD_H / 2 - 6, zc + PAD_H / 2 + 6);
    yzPrism(context, id + "ho", padOutlineYZ(zc, 0), xs - 80, xs + 20);
    intersectInto(context, id + "h", solids(context, id + "ho"), solids(context, id + "hs"));
    opBoolean(context, id + "hc", { "tools" : solids(context, id + "ho"), "targets" : cv, "operationType" : BooleanOperationType.SUBTRACTION });
    return { "foam" : fm, "cover" : cv };
}

// =============================================== DEPTH PIECE ===============================================
export function tiltDeg(t is SidePadTilt) returns number
{
    return t == SidePadTilt.IN8 ? 8 : (t == SidePadTilt.OUT8 ? -8 : (t == SidePadTilt.IN15 ? 15 : (t == SidePadTilt.OUT15 ? -15 : 0)));
}
// rotation of the pad about the y axis through (XS, zp): top-in (positive deg) moves the top toward the child (-x) on the LEFT side
function padRot(zp is number, deg is number, xs is number) returns Transform
{
    return rotationAround(line(v3(xs, 0, zp), vector(0, 1, 0)), -deg * degree);
}
export function buildDepth(context is Context, id is Id, zp is number, xe is number, deg is number, xs is number) returns Query
{
    const fw = FOOT_Y[1] - FOOT_Y[0];  const fyc = (FOOT_Y[0] + FOOT_Y[1]) / 2;
    const x0 = xe - JGAP;
    // ONE loft from the hairline (arm skin) through the trumpet into the foot; the foot continues past the pad back (trimmed)
    rrLoft(context, id + "fl", [sec(vector(x0, YAX, zp), vector(-1, 0, 0), ARM_W, ARM_H_END, ARM_R),
                                sec(vector(xs + FLARE_L, YAX, zp), vector(-1, 0, 0), ARM_W, ARM_H_END, ARM_R),
                                sec(vector(xs + 0.45 * FLARE_L, lerp(YAX, fyc, 0.45), zp), vector(-1, 0, 0), lerp(ARM_W, fw, 0.5), lerp(ARM_H_END, 2 * FOOT_HZ, 0.6), lerp(ARM_R, FOOT_R, 0.5)),
                                sec(vector(xs + 1.5, fyc, zp), vector(-1, 0, 0), fw, 2 * FOOT_HZ, FOOT_R),
                                sec(vector(xs - 9.0, fyc, zp), vector(-1, 0, 0), fw, 2 * FOOT_HZ, FOOT_R)], true, false);
    const body = oneBody(context, id, "depth piece");
    const K = id + "cut";
    // tools in the PAD frame (untilted), then rotated with the pad: pad back trim, 2 dovetail grooves (closed front), nut recesses
    const P = id + "pf";
    planStrip(context, P + "pb", xs, -60, SHELL_T, zp - 60, zp + 60);
    const xb = shellXi(PS_Y, xs) + SHELL_T;
    for (var s in [1, -1])
    {
        const zr = zp + s * PAD_OFF;
        // groove flank = rail flank (slope (wt - wr) / 2h) offset DV_CL; from 1 mm outside the face to 0.1 past the rail top
        const sl = (DV[1] - DV[0]) / (2 * DV[2]);
        dovetail(context, P + (s > 0 ? "gu" : "gl"), xb - 1.0, zr, DV_FRONT, FOOT_Y[1] + 5, 2 * (DV[0] / 2 + DV_CL - sl * 1.0), 2 * (DV[0] / 2 + DV_CL + sl * (DV[2] + 0.1)), DV[2] + 1.1);
        // M5 nut dropped through the groove mouth (flats across z) into a pocket under the groove bottom; the pad screw
        // (M5 x 10 button head from the child side) clamps the rail between its head and this nut: the screw only locks y
        hexRibs(context, P + (s > 0 ? "nu" : "nl"), vector(xb + DV[2] + 2.3, PS_Y, zr), vector(1, 0, 0), M5_NUT_AF, 4.6);   // lane 16: 5.0 -> 4.6 deep (4.0 nut), same start: its far end 0.4 further from the tenon tip (E2 D0)
        // +y snap stop: notch in the groove floor for the rail's bump (the screw only locks)
        fCuboid(context, P + (s > 0 ? "su" : "sl"), { "corner1" : v3(xb + DV[2], SNAP_Y[0] - SNAP_H * 1.7 - 0.3, zr - 3.3), "corner2" : v3(xb + DV[2] + 0.1 + SNAP_H + 0.2, SNAP_Y[1] + 0.4, zr + 3.3) });
        cylAx(context, P + (s > 0 ? "hu" : "hl"), vector(xb, PS_Y, zr), vector(xb + 9.0, PS_Y, zr), M5_CLEAR / 2);
    }
    const rot = padRot(zp, deg, xs);
    opTransform(context, P + "rot", { "bodies" : solids(context, P), "transform" : rot });
    // sleeve for the tenon, ending at the tenon tip: its end face is the hidden step (outward push -> plastic, not the screw)
    rrLoft(context, K + "sl", [sec(vector(x0 + 1, YAX, zp), vector(-1, 0, 0), TEN_W + 2 * CL, TEN_H + 2 * CL, TEN_R + CL), sec(vector(xe - TEN_L - STEP_GAP, YAX, zp), vector(-1, 0, 0), TEN_W + 2 * CL, TEN_H + 2 * CL, TEN_R + CL)], false, false);
    // joint screw: M5 x 12 countersunk from the back face (+y) into the tenon's nut
    const xj = xe - JS_DX;  const yb = YAX + ARM_W / 2;
    cylAx(context, K + "js", vector(xj, yb + 1, zp), vector(xj, YAX - 3.0, zp), M5_CLEAR / 2);
    fCone(context, K + "jsk", { "bottomCenter" : v3(xj, yb - (CSK_M5_R - 2.75), zp), "topCenter" : v3(xj, yb + 0.05, zp), "bottomRadius" : 2.75 * millimeter, "topRadius" : CSK_M5_R * millimeter });
    opBoolean(context, id + "cutop", { "tools" : qUnion([solids(context, K), solids(context, P)]), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    // the joint-screw cone leaves two zero-volume crumbs on the back face (y 49): keep the big piece, drop crumbs < 1 mm3
    var big = undefined;  var vb = -1;  var crumbs = [];
    for (var b in evaluateQuery(context, solids(context, id)))
    {
        const v = evVolume(context, { "entities" : b }) / (millimeter * millimeter * millimeter);
        if (v > vb) { if (big != undefined) crumbs = append(crumbs, big);  big = b;  vb = v; } else crumbs = append(crumbs, b);
    }
    for (var c in crumbs) if (evVolume(context, { "entities" : c }) / (millimeter * millimeter * millimeter) >= 1.0) warn(context, "depth piece split into pieces");
    if (size(crumbs) > 0) opDeleteBodies(context, id + "dcr", { "entities" : qUnion(crumbs) });
    return big;
}
// keep the part of q with x <= x1 (subtract the half-space x > x1 ... x1 + w)
function keepOnlyX(context is Context, id is Id, q is Query, x1 is number, w is number)
{
    fCuboid(context, id + "b", { "corner1" : v3(x1, -400, -400), "corner2" : v3(x1 + w, 400, 800) });
    opBoolean(context, id + "c", { "tools" : qCreatedBy(id + "b", EntityType.BODY), "targets" : q, "operationType" : BooleanOperationType.SUBTRACTION });
}



// =============================================== KIT X (r5c) ===============================================
// Carrier = plug (17 x 90 stadium, cam grooves, tooth recesses, catch + spring pockets, rod channel, return-spring pockets with
// pegs, M5 nut pockets) + collar (plug + 4.5 all round, seated on the rolled lip with LIPC) + button pod + r5b arm + tenon.
// Separate parts: r5b button (cap + flange + stem with a 45 deg cam), orange tell sleeve, Ø4 rod (45 deg ends), catch,
// 3 x the one spring type (reference), 2 x M5x20 DIN 7991 + 2 x M5 nut (reference), 2 x flush cone caps.
const PLUG_T0 = T_FRONT - 8.0;                                         // plug body starts inside the collar
const COL_W = 4.5;  const COL_T0 = T_FRONT - 9.0;               // collar: plug stadium + 4.5, front face 9 in front of the mouth
const T_BTN = -27.5;  const Z_BTN = 244.0;  const POD = [19.0, 32.0, 4.0];  const POD_D = [5.0, 13.2];   // pod 19 (t') x 32 (z) R4, face d' 13.2
const BT_W = 12.0;  const BT_H = 24.0;  const BT_THK = 4.6;  const CROWN = 0.8;  const FL_W = 12.8;  const FL_T = 0.6;
const LIP = 1.6;  const LIP_W = 12.6;  const SL_G = 0.4;  const SL_OUT = 13.4 + SL_G;  const SL_IN = 12.4 + SL_G;  const SL_H = 2.4;  const SL_SPLIT = 1.0;   // lane 17 (tell, review finding 6): sleeve +0.4 (ID 12.8 > lip 12.6): its top face hides under the lip when the button is flush (head-on showed 6.3 mm2 of orange latched)
const TRAVEL = 3.5;                                             // button = rod = catch lift (catch drops 3.0, 0.35 floor clearance)
const ROD = [11.0, 214.5, 2.0, -30.5, 4.5];                      // rod: d', z, r, front end t', tip t' (z 214.5: 2.3 of plug floor below)
const CATCH_Z = [207.0, 218.5];                                 // catch block z at the lock (3.0 below the plug floor)
const SPR = [6.0, 0.6, 16.0, 1.18];  const SPR_R = 3.25;  const CATCH_SPR_L = 14.7;   // the ONE spring: OD 6 x 0.6, free 16, k 1.18; catch spring installed 14.7 -> 1.53 N at rest (lane 8)
const RET_Z = [246.0, 257.0];  const RET_T0 = XT_END - 12.2;  const PEG_R = 2.5;  const PEG_L = 3.0;   // 2 return springs, pegs hold them
const SF_ON = true;  const SF_R = 5.6;  const SF_D = 0.3;                             // pin spot-face: land radius (head Ø10.4 + 1.3), depth below the bulge's lowest point
const PIN_T = -3.2;  const PIN_Z = [222.0, 266.0];  const CSK_R2 = 5.2;  const CSK_H = 2.45;  const PIN_LEN = 20.0;  const NUT_T = 4.0;
const KIT_XMAX = 164.5;
// ---- lane 9: button B + bell-crank release (press_b.py). Q frame (unsheared S), sheared with the kit.
const BTN_D = 13.9;                                              // cap centre d' (at T_BTN, Z_BTN); the cap presses along world -x
const BTN_X = 164.4;                                             // crown top x (Q); after the shear <= 164.5 (KIT_XMAX face)
const LIFT_B = 3.36;  const SHAFT = [6.7, 237.5, 1.75, -29.0, 7.15];  const SH_BORE = 1.95;   // release shaft (turns): d', z, r, front t', rear t' (+ sphere end)
const ARM_B = [8.79, 30.0, 30.0, 1.8, 3.6];                     // shaft arm: length, rest lean toward +d' (deg), turn (deg), tip pin R, bar width (lane 11: 2.8 -> 3.6, pull-off)
const ARM_T = 1.75;  const BAR_T = 1.2;  const BAR_WT = 2.0;    // lane 11: hub + lug half-thickness along t'; bar half-thickness; bar width at the tip (tapers from ARM_B[4] at the hub)
// lane 11: the tip is a SPHERE R ARM_B[3] (was a vertical pin: it tilted 30 deg with the arm and hit the jaws at full press); the bar fits inside it
const LUG = [115.0, 150.0, 3.6, 1.5];                            // lane 11: rest-stop lug = hub sector (angles from +z toward +d', deg), radius; stop wall at LUG[1] + LUG[3] deg (0.1 at r 4)
// (sector polygon in (d', z) about the shaft axis, i = -1/+1 widen by 2 deg + 0.2 for the sweep / pocket)
function lugPoly(a0 is number, a1 is number, r is number, dd is number) returns array
{
    var pts = [[SHAFT[0] + dd, SHAFT[1]]];
    for (var i = 0; i <= 6; i += 1) { const a = (a0 + (a1 - a0) * i / 6) * degree;  pts = append(pts, [SHAFT[0] + dd + r * sin(a), SHAFT[1] + r * cos(a)]); }
    return pts;
}
const JAW = [2.0, 1.6, -0.3, 7.14, 0.15, 0.2, 0.25];            // lane 11: button jaws: back-bar thickness, wall/roof, bottom z rel. to the tip centre, d' clip (rest; the jaw travel cavity keeps >= 1.2 to the lobe's child skin at d' ~2.7 at full press), pin gap x, pin gap y, cavity gap
const PAD_B = [6.5, -15.0, 1.0, 3.5, 6.5];                      // paddle: r, rest angle (deg, + = up), tip radius, t' range
const STEM = [13.5, 2.2, 1.2, 0.2, 0.3];                        // catch stem: d', r, head cap, gap above / below the paddle tip
const COL_REAR = [-15.0, 0.0, 0.0];  const COL_REAR_NORING = [-14.7699, 0.023, 0.0005];                              // lane 12: collar rear plane t' = a + b d' + c z, now INSIDE the lip ring (the ring is the collar's back; was -14.7699 + 0.023 d' + 0.0005 z)
const BAND13 = 0.15;  const RAMP13 = 1.5;                                  // lane 13: bearing-band clearance per side (COUPON VARIABLE, F3 ladder) and end ramp
const BANDS13 = [[-11.0, -6.5, 2.246, 19.791, 4.6, 17.0], [2.0, 6.0, 3.20, 18.75, 4.6, 17.0]];   // t0, t1, -d' wall ref, +d' wall ref (face = ref -/+ BAND13), inner d' of the ramp (inside the plug)
const NOSE_G = 0.15;  const RK_T0 = 8.8;  const KEY_F = 1.25;  const KEY_C = 0.1;                      // lane 10: rear key plug (closes the shaft bore + paddle keyway at the plug rear face) gap, front t'
const CLASH_REPORT = false;                                      // light clash pass of the built setting -> gbgClash
const DEPTHS = [104.0, 92.0, 80.0, 68.0];                       // D0-D3: pad back x

// lane 12: plug RELIEFS for the carrier x wing pieces (l12/relief.py on b897958d, both sides): box [d0, d1, t0, t1, z0, z1] (S) cut
// where n . (d', t', z) > c (n = the facing wing faces' plane normal, c = their min - 0.35).
const RELIEF = [
    [[15.91,19.49,0.36,9.30,211.50,215.90], [0.8950,0.1262,-0.4279], -75.879],   // floor +d
    [[2.67,5.67,3.87,8.92,212.30,216.60], [-0.8690,0.2084,-0.4488], -99.242],   // floor -d
    [[2.64,6.16,-1.05,9.48,292.70,298.30], [-0.8520,0.1578,0.4992], 143.832],   // roof -d
    [[16.45,19.07,3.45,9.27,294.10,297.70], [0.8577,0.2087,0.4698], 155.018],   // roof +d
    [[6.63,8.97,8.44,10.79,279.50,288.50], [-0.6467,0.7627,-0.0038], 0.364],   // block rear -d
    [[13.41,15.43,8.74,10.81,280.20,288.20], [0.6465,0.7629,-0.0004], 15.800],   // block rear +d
    [[2.23,4.20,-0.21,4.80,276.60,289.20], [-0.9900,0.1372,-0.0319], -13.253],   // tooth slot -d
    [[2.16,4.25,-0.84,3.36,251.30,258.90], [-0.8998,0.4328,-0.0540], -17.543]   // boss groove -d
];
// wing region around the mouth grown by g (collar / arm clearance): face offset, else 5 shifted copies (reported)
// cut `target` by the wing region around the mouth grown by g (collar / arm clearance) plus `extra` tools. Routes, each WITH
// its subtraction inside an attempt: face offset; thicken (every face outward by g, tool bodies not united); 5 shifted
// copies by g, united first (gap >= g / sqrt 2 on 45 deg faces, reported). Returns the route used.
function cutGrownWing(context is Context, id is Id, wing is Query, g is number, target is Query, extra is Query) returns string
{
    const cp = copyOf(context, id + "cp", wing);
    keepOnly(context, id + "k", cp, -30.0, 50.0, -60.0, 0.0, 195.0, 315.0, true);
    // exact route A: cut with the ungrown wing, then move the faces that cut left on the collar / arm (copies of the wing's
    // faces) back by g into the collar = an exact g gap, the collar's own faces untouched
    stage(context, "gw route cf");
    const why = new box("");
    if (attemptE(context, id + "cf", function(sid)
        {
            // the collar-box region of the wing first (its faces on the collar moved back by g), then the ungrown wing elsewhere
            const tc = copyOf(context, sid + "tc", cp);
            keepOnly(context, sid + "tk", tc, -8.0, 30.0, COL_T0 - 7.0, T_FRONT + 5.0, XZ[0] - COL_W - 7.0, XZ[1] + COL_W + 7.0, true);
            opBoolean(context, sid + "c", { "tools" : tc, "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION });
            const fs = qIntersection([qCreatedBy(sid + "c", EntityType.FACE), qOwnedByBody(qBodyType(target, BodyType.SOLID), EntityType.FACE)]);
            if (size(evaluateQuery(context, fs)) == 0) throw regenError("no wing faces on the collar");
            opOffsetFace(context, sid + "o", { "moveFaces" : fs, "offsetDistance" : -g * millimeter });
            opBoolean(context, sid + "c0", { "tools" : cp, "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION, "keepTools" : true });
            opBoolean(context, sid + "x", { "tools" : extra, "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION, "keepTools" : true });
        }, why))
    { opDeleteBodies(context, id + "cfd", { "entities" : qUnion([cp, extra]) });  return "collar faces offset " ~ g; }
    // exact route: only the wing region the collar can touch (box round the collar + 6), every face offset by g; the rest
    // of the cropped wing cuts ungrown (zero clearance away from the collar = the arm only passes it)
    const boxes = [[-8.0, 30.0, COL_T0 - 7.0, T_FRONT + 8.0, XZ[0] - COL_W - 7.0, XZ[1] + COL_W + 7.0], [-8.0, 30.0, COL_T0 - 7.0, T_FRONT + 5.0, XZ[0] - COL_W - 5.0, XZ[1] + COL_W + 5.0]];
    stage(context, "gw route cf failed: " ~ why[]);
    stage(context, "gw route box");
    for (var bi = 0; bi < size(boxes); bi += 1)
    {
        const b = boxes[bi];
        if (attempt(context, id + ("tb" ~ bi), function(sid)
            {
                const tc = copyOf(context, sid + "c", cp);
                keepOnly(context, sid + "k", tc, b[0], b[1], b[2], b[3], b[4], b[5], true);
                opOffsetFace(context, sid + "o", { "moveFaces" : qOwnedByBody(tc, EntityType.FACE), "offsetDistance" : g * millimeter });
                opBoolean(context, sid + "x", { "tools" : qUnion([tc, cp, extra]), "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION, "keepTools" : true });
                opDeleteBodies(context, sid + "d", { "entities" : tc });
            }))
        { opDeleteBodies(context, id + ("tbd" ~ bi), { "entities" : qUnion([cp, extra]) });  return "face offset " ~ g ~ " (collar box " ~ bi ~ ")"; }
    }
    stage(context, "gw route of");
    if (attempt(context, id + "of", function(sid)
        {
            opOffsetFace(context, sid + "o", { "moveFaces" : qOwnedByBody(cp, EntityType.FACE), "offsetDistance" : g * millimeter });
            opBoolean(context, sid + "c", { "tools" : qUnion([cp, extra]), "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION, "keepTools" : true });
        }))
    { opDeleteBodies(context, id + "d0", { "entities" : qUnion([cp, extra]) });  return "face offset " ~ g; }
    stage(context, "gw route th");
    if (attempt(context, id + "th", function(sid)
        {
            opThicken(context, sid + "t", { "entities" : qOwnedByBody(cp, EntityType.FACE), "thickness1" : g * millimeter, "thickness2" : 0 * millimeter });
            opBoolean(context, sid + "c", { "tools" : qUnion([cp, qCreatedBy(sid + "t", EntityType.BODY), extra]), "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION, "keepTools" : true });
            opDeleteBodies(context, sid + "d", { "entities" : qCreatedBy(sid + "t", EntityType.BODY) });
        }))
    { opDeleteBodies(context, id + "d1", { "entities" : qUnion([cp, extra]) });  return "thicken " ~ g; }
    stage(context, "gw route copies");
    var qs = [cp];
    const dirs = [dirD(), -dirD(), vector(0, 0, 1), vector(0, 0, -1), -dirT()];
    for (var i = 0; i < size(dirs); i += 1)
    {
        const c = copyOf(context, id + ("m" ~ i), cp);
        opTransform(context, id + ("mt" ~ i), { "bodies" : c, "transform" : transform(dirs[i] * g * millimeter) });
        qs = append(qs, c);
    }
    opBoolean(context, id + "u", { "tools" : qUnion(qs), "operationType" : BooleanOperationType.UNION });
    opBoolean(context, id + "c", { "tools" : qUnion([qBodyType(qUnion(qs), BodyType.SOLID), extra]), "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION });
    warn(context, "collar clearance: face offset and thicken failed, 5 shifted copies used (gap >= " ~ r1(g / sqrt(2)) ~ " on 45 deg faces)");
    return "shifted copies";
}
// the outer face of the wing (S d') at the pin (t' PIN_T, z)
function pinFace(context is Context, wing is Query, z is number) returns number
{
    // lane 8: the countersink is already cut, so seat the head from the cone itself: 8 rays down the pin axis at r 3.2 (inside
    // the countersink, outside the Ø5.5 bore); the deepest hit is the cone, where r 3.2 sits CSK_H - 0.45 below the cone's top
    // (= the outer face on the axis, as the wing's pinHoles measured it). Then axial s -> the kit's d' (PQ frame).
    const ax = pinAxis(1);
    const cw = QS(XD[1] + XCLR, PIN_T, z);
    const up = normalize(cross(ax, vector(0, 0, 1)));  const vv = cross(ax, up);
    var smin = undefined;
    for (var k = 0; k < 8; k += 1)
    {
        const a = k * PI / 4 * radian;
        const off = (up * cos(a) + vv * sin(a)) * 3.2;
        if (off[2] > 1.6) continue;                                     // the bore's teardrop roof runs out through the top of the cone
        const hk = evRaycast(context, { "entities" : wing, "ray" : line((cw + ax * 40 + off) * millimeter, -ax) });
        if (size(hk) > 0) { const sk = 40 - hk[0].distance / millimeter;  smin = smin == undefined ? sk : min(smin, sk); }
    }
    if (smin == undefined) throw regenError("Side pad X: countersink not found at the pin z " ~ z);
    const so = smin + CSK_H - 0.45;                                     // cone: r = 2.75 + (s - (so - CSK_H))
    const a = pinAxisF();  const l = leanV();
    const ma = norm(vector(a[0] + l[0] * a[2], a[1] + l[1] * a[2], a[2]));
    return XD[1] + XCLR + so * dot(a, dirD()) / ma;
}
// teardrop (point down) polygon (t', z) of radius r at (t, z)
function tearPoly(t is number, z is number, r is number) returns array
{
    var o = [];
    for (var a = -45.0; a <= 225.01; a += 15.0) o = append(o, [t + r * cos(a * degree), z + r * sin(a * degree)]);
    return append(o, [t, z - r * sqrt(2)]);
}
// convex edges of `body` whose midpoint lies in the S box (d0..d1, t0..t1, z0..z1); smooth edges never count
function convexIn(context is Context, body is Query, b is array, sx is number) returns array
{
    var out = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        if (evEdgeConvexity(context, { "edge" : e }) != EdgeConvexityType.CONVEX) continue;
        const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter;
        const q = toS(vector(sx * o[0], o[1], o[2]));
        if (q[0] > b[0] && q[0] < b[1] && q[1] > b[2] && q[1] < b[3] && q[2] > b[4] && q[2] < b[5]) out = append(out, e);
    }
    return out;
}

// Built on the LEFT side; `wing` = the left wing X (or the mirrored copy of the right one). zs = +1 LOW, -1 HIGH.
export function buildCarrierX(context is Context, id is Id, wing is Query, drop is number, zs is number, showCarbon is boolean) returns map
{
    const zp = C - zs * drop;
    stage(context, "carrier: plug");
    const plug = plugBody(context, id + "plug", PLUG_T0, 0.0, false);
    const K = id + "pk";
    // cam grooves: the teardrop boss + BOSS_CLR swept through the motion, seen from the plug
    const poses = finePoses();
    const gp = sweptPoly(tearPoly(BOSS[0], BOSS[1], BOSS[2] + BOSS_CLR), poses, false, 0.5);
    const hB = sockHW(BOSS[0]);
    stage(context, "carrier: cam grooves");
    tzPrismF(context, K + "gi", gp, XD[0] - 3.0, XDC - hB + BOSS[3] + BOSS_CLR);
    tzPrismF(context, K + "go", gp, XDC + hB - BOSS[3] - BOSS_CLR, XD[1] + 3.0);
    // tooth recesses: the side teeth + TOOTH_CLR swept through the motion
    const tq = [[TOOTH[0] - TOOTH_CLR, TOOTH[2] - TOOTH_CLR - 0.6], [TOOTH[1] + TOOTH_CLR, TOOTH[2] - TOOTH_CLR - 0.6], [TOOTH[1] + TOOTH_CLR, TOOTH[3] + TOOTH_CLR], [TOOTH[0] - TOOTH_CLR, TOOTH[3] + TOOTH_CLR]];   // lane 16: bottom 0.6 lower (the 45 deg underside runs into the tapered wall below z0: 0.08 mm3 / 0.22 deep at z 274.4 with the 13-high teeth; not a bearing face)
    const rp = sweptPoly(tq, poses, false, 0.5);
    const hT = sockHW(TOOTH[1]);
    stage(context, "carrier: tooth recesses");
    tzPrismF(context, K + "ri", rp, XD[0] - 3.0, XDC - hT + TOOTH[4] + TOOTH_CLR);
    tzPrismF(context, K + "ro", rp, XDC + hT - TOOTH[4] - TOOTH_CLR, XD[1] + 3.0);
    // catch pocket (+ lift), catch spring pocket, rod channel, return spring pockets
    const tc = (CATCH[2] + CATCH[3]) / 2;
    stage(context, "carrier: pockets");
    tipBox(context, K + "cp", CATCH[0] - 0.2, CATCH[1] + 0.2, CATCH[2] - 0.2, CATCH[3] + 0.2, XZ[0] - 3.0, CATCH_Z[1] + TRAVEL + 0.2);
    // lane 9: the catch spring sits round the catch's stem (d' STEM[0]); the stem rises through a Ø5 hole in the spring seat to
    // a C-slot head that the shaft's paddle lifts; the head and the paddle swing in cavities above the seat
    const pz = SHAFT[1] - PAD_B[0] * sin(-PAD_B[1] * degree);                  // paddle tip centre z at rest
    const sFloor = pz - PAD_B[2] - STEM[4];  const sCeil = pz + PAD_B[2] + STEM[3];
    const seatTop = sFloor;                                                    // spring seat plate: CATCH_Z[1] + CATCH_SPR_L .. sFloor
    cylAx(context, K + "cs", Q(STEM[0], tc, CATCH_Z[1]), Q(STEM[0], tc, CATCH_Z[1] + CATCH_SPR_L), SPR_R);
    cylAx(context, K + "sh", Q(STEM[0], tc, CATCH_Z[1] + CATCH_SPR_L - 0.5), Q(STEM[0], tc, seatTop + 0.5), STEM[1] + 0.3);
    tipBox(context, K + "hc", STEM[0] - STEM[1] - 0.3, STEM[0] + STEM[1] + 0.3, tc - STEM[1] - 0.3, tc + STEM[1] + 0.3, seatTop, sCeil + STEM[2] + LIFT_B + 0.3);
    tipBox(context, K + "pc", SHAFT[0], SHAFT[0] + PAD_B[0] + PAD_B[2] + 0.6, PAD_B[3] - 0.4, PAD_B[4] + 0.4, seatTop, SHAFT[1] + PAD_B[0] * sin((PAD_B[1] + ARM_B[2]) * degree) + PAD_B[2] + 0.5);
    // lane 10: the shaft goes in from the plug's REAR face (inside the mouth, hidden when seated): bore from the blind front end
    // to the rear face, paddle keyway from the paddle's seat to the rear face (closed by the rear key plug). No front channel.
    cylAx(context, K + "sb", Q(SHAFT[0], SHAFT[3] - 0.5, SHAFT[1]), Q(SHAFT[0], XT_END + 1.0, SHAFT[1]), SH_BORE);
    tipBox(context, K + "kw", SHAFT[0], SHAFT[0] + PAD_B[0] + PAD_B[2] + 0.4, PAD_B[3], XT_END + 1.0, seatTop + 0.1, SHAFT[1] + 1.3 + 0.4);   // paddle keyway (rear insertion)
    for (var i = 0; i < 2; i += 1) cylAx(context, K + ("rs" ~ i), Q(XDC, RET_T0, RET_Z[i]), Q(XDC, XT_END + 1.0, RET_Z[i]), SPR_R);
    // lane 9 (step 4): the socket walls taper in over t' -1..9 (swept guide wedges): inner wall d' <= 2.5 + 0.11 (t' + 1),
    // outer >= 19.33 - 0.135 (t' + 1) over z 214-297 (l9/sockwall.py, left wing, mv fa051ea2). The plug's sides get the same
    // taper + XCLR (lane 8's wing-crop cut never reached the plug; a wing boolean on the united carrier ran > 15 min).
    dtPrism(context, K + "ti", [[XD[0] - 6.0, -2.0], [2.5 + XCLR + 0.11 * (-1.0), -2.0], [2.5 + XCLR + 0.11 * (XT_END + 1.5), XT_END + 0.5], [XD[0] - 6.0, XT_END + 0.5]], XZ[0] - 2.0, XZ[1] + 2.0);
    dtPrism(context, K + "to", [[19.33 - XCLR - 0.135 * (-1.0), -2.0], [XD[1] + 6.0, -2.0], [XD[1] + 6.0, XT_END + 0.5], [19.33 - XCLR - 0.135 * (XT_END + 1.5), XT_END + 0.5]], XZ[0] - 2.0, XZ[1] + 2.0);
    // lane 12: reliefs (box minus the half-space n.p <= c, built in Q with S coordinates like every K tool)
    for (var i = 0; i < size(RELIEF); i += 1)
    {
        const r = RELIEF[i];  const b = r[0];  const n = r[1];
        const rid = K + ("rel" ~ i);
        tipBox(context, rid + "b", b[0], b[1], b[2], b[3], b[4], b[5]);
        const nw = normalize(dirD() * n[0] + dirT() * n[1] + vector(0, 0, 1) * n[2]);
        const o = Q(r[2] * n[0], r[2] * n[1], r[2] * n[2]);
        // (all under rid: an op on a sibling id between K ops makes every later K op fail with a bare 'Execution error')
        fCuboid(context, rid + "hs", { "corner1" : v3(-2000, -2000, -2000), "corner2" : v3(2000, 2000, 0) });
        opTransform(context, rid + "ht", { "bodies" : solids(context, rid + "hs"), "transform" : toWorld(coordSystem(o * millimeter, perpendicularVector(nw), nw)) });
        opBoolean(context, rid + "hc", { "tools" : solids(context, rid + "hs"), "targets" : solids(context, rid + "b"), "operationType" : BooleanOperationType.SUBTRACTION });
    }
    stage(context, "carrier: pin holes + nuts");
    // static pins: Ø5.5 through the plug's parent side, real M5 nut in a hex pocket entered from the plug's inner face
    var dO = [];
    for (var i = 0; i < 2; i += 1)
    {
        const d = pinFace(context, wing, PIN_Z[i]);
        dO = append(dO, d);
        const nd = d - PIN_LEN;
        stage(context, "pin " ~ i ~ " face d' " ~ r1(d) ~ ", nut h " ~ r1(nd + NUT_T + 0.2 - (XD[0] - 2.0)));
        // lane 9: hole + nut pocket on the TRUE pin axis (world, PW / pinAxis), not sheared (the sheared pocket tilted the nut)
        cylAx(context, id + ("pn" ~ i) + "h", PW(nd + 3.5, PIN_Z[i]), PW(XD[1] + 1.0, PIN_Z[i]), M5_CLEAR / 2);
        hexRibsR(context, id + ("pn" ~ i) + "n", vector(0, 0, 0) + PW((XD[0] - 2.0 + nd + NUT_T + 0.2) / 2, PIN_Z[i]), pinAxis(1), M5_NUT_AF, nd + NUT_T + 0.2 - (XD[0] - 2.0), i == 0 ? 30 : 0);   // z222: flat toward the catch pocket (>= 0.8)
    }
    stage(context, "carrier: pegs");
    // pegs in the return spring pockets (the spring's end coil screws on: captive)
    for (var i = 0; i < 2; i += 1) cylAx(context, id + ("peg" ~ i), Q(XDC, RET_T0 - 0.2, RET_Z[i]), Q(XDC, RET_T0 + PEG_L, RET_Z[i]), PEG_R);
    stage(context, "carrier: bearing bands (lane 13)");
    // lane 13: d' BEARING BANDS (lead decision 2): flat d' faces BAND13 off the socket wall's closest point (S, l13/bands13.py on
    // the 70b4c457 export), throat + back, ramped RAMP13 at the ends; built before the K cuts so the grooves / recesses / pockets
    // cut through them. Faces in d' only: a d' face rotating about the d' pitch axis stays in its plane (no new sweep overlap).
    {
        var bq = [plug];
        for (var bi = 0; bi < size(BANDS13); bi += 1)
        {
            const b = BANDS13[bi];
            for (var sdi = 0; sdi < 2; sdi += 1)
            {
                const sg = sdi == 0 ? -1 : 1;
                const face = sdi == 0 ? b[2] + BAND13 : b[3] - BAND13;
                const din = sdi == 0 ? b[4] : b[5];
                const tm = (b[0] + b[1]) / 2;  const zm = (XZ[0] + XZ[1]) / 2;  const hz = XZ[1] - XZ[0] - 2 * XA;
                const bid = id + ("bd" ~ bi ~ "_" ~ sdi);
                rrLoft(context, bid, [
                    { "c" : Q(din, tm, zm), "n" : dirD() * sg, "w" : b[1] - b[0] + 2 * RAMP13, "h" : hz + 2 * RAMP13, "r" : RAMP13 + 1.0, "x" : dirT() },
                    { "c" : Q(face, tm, zm), "n" : dirD() * sg, "w" : b[1] - b[0], "h" : hz, "r" : 1.0, "x" : dirT() }], false, false);
                bq = append(bq, solids(context, bid));
            }
        }
        opBoolean(context, id + "bdu", { "tools" : qUnion(bq), "operationType" : BooleanOperationType.UNION });
    }
    stage(context, "carrier: plug cuts");
    opTransform(context, id + "pks", { "bodies" : qUnion([solids(context, K), plug, solids(context, id + "peg0"), solids(context, id + "peg1")]), "transform" : shearS() });
    opBoolean(context, id + "pkc", { "tools" : solids(context, K), "targets" : plug, "operationType" : BooleanOperationType.SUBTRACTION });
    opBoolean(context, id + "pnc", { "tools" : qUnion([solids(context, id + "pn0"), solids(context, id + "pn1")]), "targets" : plug, "operationType" : BooleanOperationType.SUBTRACTION });
    opBoolean(context, id + "pgu", { "tools" : qUnion([plug, solids(context, id + "peg0"), solids(context, id + "peg1")]), "operationType" : BooleanOperationType.UNION });
    // lane 9: lane 8's 'plug side clearance' cut (wing crop +- XCLR) removed: it removed 0.04 mm3 and now fails; the
    // carrier x wing overlap is measured locally on the STLs instead (see PROGRESS, step 4).

    // ---- collar + button lobe = ONE loft (lane 9, button B), arm + tenon (world) ----
    // Sections normal to t' from the nose (t' -41) to t' -14 (into the wing; the rear is then trimmed by COL_REAR = an exact
    // >= 0.25 gap to the wing's front, no boolean with the wing). The parent side is trimmed by the |x| = KIT_XMAX plane
    // (ONE flat face carried forward); the button sits flush in it.
    stage(context, "carrier: collar loft");
    const fx = function(t) { return (KIT_XMAX - Q(0, t, 0)[0]) / dirD()[0]; };        // d' of the trim plane at t' (z-free in Q)
    // lane 14 (D1): HI carriers: nose section d' 4.2 -> 2.5, z 229..253 -> 227..255, R 2.0 -> 2.5, so the rising arm leaves through
    // the cap's flat middle (the old rounded corner left a near-tangent sliver no R1.5 round could take); LO keeps the old nose
    const nose = zs < 0 ? [2.5, 227.0, 255.0, 2.5] : [4.2, 229.0, 253.0, 2.0];
    const cl = [[-42.4, nose[0], fx(-42.4) + 3.0, nose[1], nose[2], nose[3]], [-41.0, 3.0, fx(-41.0) + 3.0, 224.0, 258.0, 3.0], [-38.5, 2.5, fx(-38.5) + 3.0, 218.0, 266.0, 5.0],
                [-33.0, 2.5, fx(-33.0) + 3.0, 213.0, 273.0, 7.0], [-27.0, 2.5, fx(-27.0) + 3.0, 209.0, 288.0, 9.0],
                [COL_T0, XDC - XA - COL_W, XDC + XA + COL_W, XZ[0] - COL_W, XZ[1] + COL_W, 10.0], [-14.0, XDC - XA - COL_W, XDC + XA + COL_W, XZ[0] - COL_W, XZ[1] + COL_W, 10.0],
                [-9.0, XDC - XA - COL_W, XDC + XA + COL_W, XZ[0] - COL_W, XZ[1] + COL_W, 10.0]];   // lane 12: to t' -9 (the lip ring is clipped by the collar's outline)
    var csecs = [];
    for (var c in cl) csecs = append(csecs, { "c" : Q((c[1] + c[2]) / 2, c[0], (c[3] + c[4]) / 2), "n" : dirT(), "w" : c[2] - c[1], "h" : c[4] - c[3], "r" : c[5], "x" : dirD() });
    rrLoft(context, id + "col", csecs, false, false);
    opTransform(context, id + "cps", { "bodies" : solids(context, id + "col"), "transform" : shearS() });
    // lane 13: NO lip ring (DEVIATION: lane 12's lofts and lane 13's offset/thicken of the mouth faces both fail in Onshape; see
    // PROGRESS session 14). The collar keeps the rear plane COL_REAR_NORING (>= 0.25 to the wing front).
    var ring = qNothing();
    stage(context, "carrier: arm");
    const p = armPath(C, zp);
    var secs = [];
    const us = [-5.0, 0.0, p.L / 6, 2 * p.L / 6, 3 * p.L / 6, 4 * p.L / 6, 5 * p.L / 6, p.L];
    for (var i = 0; i < size(us); i += 1)
        secs = append(secs, sec(armCentre(p, us[i]), armAt(p, us[i]).t, ARM_W, i <= 3 ? ARM_H : ARM_H_END, ARM_R));
    rrLoft(context, id + "arm", secs, true, true);
    const xe = armAt(p, p.L).p[0];
    rrLoft(context, id + "ten", [sec(vector(xe + 0.5, YAX, zp), vector(-1, 0, 0), TEN_W, TEN_H, TEN_R), sec(vector(xe - TEN_L, YAX, zp), vector(-1, 0, 0), TEN_W, TEN_H, TEN_R)], false, false);
    const oq = qUnion([solids(context, id + "col"), solids(context, id + "arm"), solids(context, id + "ten")]);
    opBoolean(context, id + "ou", { "tools" : oq, "operationType" : BooleanOperationType.UNION });
    const outer = one(context, oq, "collar + arm");
    stage(context, "carrier: arm root (before the trims, lane 9)");
    var rootE = [];
    for (var e in evaluateQuery(context, qIntersection([qOwnedByBody(outer, EntityType.EDGE), qAdjacent(qCreatedBy(id + "arm", EntityType.FACE), AdjacencyType.EDGE, EntityType.EDGE)])))
        if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONCAVE && size(evaluateQuery(context, qIntersection([qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE), qCreatedBy(id + "ten", EntityType.FACE)]))) == 0) rootE = append(rootE, e);   // lane 8: not round the tenon (hidden in the depth piece)
    const rr = size(rootE) > 0 ? roundEdgesR(context, id + "ar", rootE, "arm root round", 1, [ROOT_R, 2.0, 1.5]) : 0;
    // the wing's front at the mouth (for the round box below)
    const f1 = rayS(context, wing, XD[0] - XCLR - 0.3, -60.0, XZC, 0, 1);
    const f2 = rayS(context, wing, XD[1] + XCLR + 0.3, -60.0, XZC, 0, 1);
    if (f1 == undefined || f2 == undefined) throw regenError("Side pad X: the wing's front at the mouth was not found");
    const tCut = min(f1[1], f2[1]) - 0.3;
    stage(context, "carrier: rear plane + parent face");
    {
        // rear trim: everything behind t' = a + b d' + c z (normal n in Q), then the parent-face trim |x| >= KIT_XMAX (world)
        const CR = size(evaluateQuery(context, ring)) > 0 ? COL_REAR : COL_REAR_NORING;   // lane 12: no ring -> the old plane (>= 0.25 to the wing front)
        const o = Q(XDC, CR[0] + CR[1] * XDC + CR[2] * XZC, XZC);
        const n = normalize(dirT() - dirD() * CR[1] - vector(0, 0, 1) * CR[2]);
        fCuboid(context, id + "rp", { "corner1" : v3(-300, -300, 0), "corner2" : v3(300, 300, 300) });
        opTransform(context, id + "rpt", { "bodies" : solids(context, id + "rp"), "transform" : shearS() * toWorld(coordSystem(o * millimeter, normalize(cross(vector(0, 0, 1), n)), n)) });
        fCuboid(context, id + "xt", { "corner1" : v3(KIT_XMAX, -400, -400), "corner2" : v3(KIT_XMAX + 300, 400, 800) });
        const v0 = evVolume(context, { "entities" : outer }) / millimeter ^ 3;
        const bb = evBox3d(context, { "topology" : solids(context, id + "rp") });
        stage(context, "trim: outer " ~ r1(v0) ~ " mm3, rear tool box " ~ toString(bb.minCorner / millimeter) ~ ".." ~ toString(bb.maxCorner / millimeter) ~ ", plane o " ~ toString(o) ~ " n " ~ toString(n));
        opBoolean(context, id + "trm", { "tools" : qUnion([solids(context, id + "rp"), solids(context, id + "xt")]), "targets" : outer, "operationType" : BooleanOperationType.SUBTRACTION });
        var vs = "";
        for (var b in evaluateQuery(context, qBodyType(qUnion([outer, qCreatedBy(id + "col", EntityType.BODY), qCreatedBy(id + "arm", EntityType.BODY), qCreatedBy(id + "ten", EntityType.BODY)]), BodyType.SOLID))) vs = vs ~ r1(evVolume(context, { "entities" : b }) / millimeter ^ 3) ~ " ";
        stage(context, "trim: after " ~ vs);
    }
    const growRoute = "rear plane t' = " ~ COL_REAR[0] ~ " + " ~ COL_REAR[1] ~ " d' + " ~ COL_REAR[2] ~ " z (>= 0.25 to the wing front)";
    var outerB = outer;
    {
        var big = undefined;  var bv = 0;  var crumbs = [];
        for (var b in evaluateQuery(context, qBodyType(qUnion([outer, qCreatedBy(id + "col", EntityType.BODY), qCreatedBy(id + "arm", EntityType.BODY), qCreatedBy(id + "ten", EntityType.BODY)]), BodyType.SOLID)))
        {
            const v = evVolume(context, { "entities" : b }) / millimeter ^ 3;
            if (v > bv) { if (big != undefined) crumbs = append(crumbs, big); big = b; bv = v; } else crumbs = append(crumbs, b);
        }
        if (size(crumbs) > 0)
        {
            var cv = 0;  for (var c in crumbs) cv += evVolume(context, { "entities" : c }) / millimeter ^ 3;
            if (cv > 5) warn(context, "collar trim left " ~ size(crumbs) ~ " loose pieces (" ~ r1(cv) ~ " mm3)");
            opDeleteBodies(context, id + "dcr", { "entities" : qUnion(crumbs) });
        }
        outerB = big;
    }
    if (!attempt(context, id + "cur", function(sid) { opBoolean(context, sid + "u", { "tools" : qUnion([outerB, plug, ring]), "operationType" : BooleanOperationType.UNION }); }))
    {
        warn(context, "lip ring: union with the carrier failed: carrier built WITHOUT the ring");
        try silent { opDeleteBodies(context, id + "lrdu", { "entities" : ring }); }
        ring = qNothing();
        opBoolean(context, id + "cu", { "tools" : qUnion([outerB, plug]), "operationType" : BooleanOperationType.UNION });
    }
    var body = one(context, qContainsPoint(qBodyType(qUnion([outerB, plug, ring]), BodyType.SOLID), QS(15.0, -8.0, 228.0) * millimeter), "carrier");   // lane 9: (XDC, 0, XZC) is now in a return-spring pocket
    // child-safe rounds on the collar / pod / trim (before the button bore)
    stage(context, "carrier: collar rounds");
    var ce = convexIn(context, body, [-15.0, 30.0, -44.0, tCut + 1.0, 195.0, 315.0], 1);   // lane 12: + 1.0 (the lip ring's outer back edge, t' to -14.2 on the parent side)
    if (KIT_CONTROL && size(ce) > 0)
    {
        // lane 17 negative control: skip the WHOLE collar round (leaving one edge out of the batch did not work: the fillet's tangent
        // propagation rounded it with its neighbours), so its edges stay sharp; the kit re-check must list them
        var where = "";
        for (var e in ce) { const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter;  where = where ~ " (" ~ r1(o[0]) ~ " " ~ r1(o[1]) ~ " " ~ r1(o[2]) ~ ")"; }
        setVariable(context, "gbgCtl", "KIT_CONTROL: collar round skipped, " ~ size(ce) ~ " edges left sharp at" ~ where);
        ce = [];
    }
    const cr = size(ce) > 0 ? roundEdgesR(context, id + "cr", ce, "collar round", 1, [3.0, 2.5, 2.0, 1.5]) : 0;
    // lane 17: kit-side D1 RE-CHECK (lane 16's wing fix, applied to the carrier): after the rounds, any convex edge >= 10 deg left
    // in the collar / pod / trim zone is a WARNING with its location (KIT_CONTROL skips the round: this must then warn)
    {
        var left = [];  var where = "";
        for (var e in convexIn(context, body, [-15.0, 30.0, -44.0, tCut + 1.0, 195.0, 315.0], 1))
        {
            var a = 0;  try silent { a = edgeDihedral(context, e); }
            if (a < 10) continue;
            left = append(left, e);
            const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter;
            if (size(left) <= 12) where = where ~ " (" ~ r1(o[0]) ~ " " ~ r1(o[1]) ~ " " ~ r1(o[2]) ~ " " ~ round(a) ~ " deg)";
        }
        if (size(left) > 0) warn(context, "collar D1 re-check: " ~ size(left) ~ " convex edges >= 10 deg still SHARP:" ~ where);
    }
    // root round where the arm leaves the collar's front face
    // lane 17 (the coupon / kit warning 'tenon end round'): that R1 round on the tenon's tip never succeeded (the carbon pins end
    // flush at the tip, the joint-nut slot is 1.0 inside it) and the tip is hidden in the depth piece's sleeve: the call is dropped
    // (no geometry change: the failed attempt was aborted), so the kit and the coupon no longer warn.

    // ---- button B (lane 9): the r5b cap (crowned 12 x 24 stadium), flange, tell sleeve, set flush in the parent face and
    // pressing along world -x (built in Q along +x, sheared with the kit). Its back has a pocket that takes the shaft arm's
    // tip sphere: the press face is normal to the press (press_b.py). Fitted from outside: sleeve squeezed in (split), cap
    // flange snaps past the lip (0.1 per side).
    stage(context, "carrier: button");
    const pc = Q(BTN_D, T_BTN, Z_BTN);
    const FD = BTN_X - CROWN;
    const capD = [FD - BT_THK, FD];
    const L = id + "bt";
    const sx3 = function(sid, x0, x1, w, h)
    {
        const r = rrProfile(context, sid + "p", vector(x0, pc[1], Z_BTN), vector(1, 0, 0), w, h, w / 2, vector(0, 1, 0));
        opExtrude(context, sid + "e", { "entities" : r, "direction" : vector(1, 0, 0), "endBound" : BoundingType.BLIND, "endDepth" : (x1 - x0) * millimeter });
        opDeleteBodies(context, sid + "d", { "entities" : qCreatedBy(sid + "p", EntityType.BODY) });
    };
    sx3(L + "cb", capD[0], FD + CROWN + 0.2, BT_W, BT_H);
    // lane 11: no flange (the 0.1/side ledge past the lip is deleted): the button is captive on the release arm (jaws below)
    sx3(L + "so", capD[0] + FL_T, capD[0] + FL_T + SL_H, SL_OUT, BT_H + 1.4 + SL_G);
    sx3(L + "si", capD[0], FD + 1, SL_IN, BT_H + 0.4 + SL_G);
    fCuboid(context, L + "sg", { "corner1" : v3(capD[0] - 1, pc[1] - SL_SPLIT / 2, Z_BTN - BT_H / 2 - 3.0), "corner2" : v3(FD + 1, pc[1] + SL_SPLIT / 2, Z_BTN - BT_H / 2 + 2.5) });   // sleeve split (squeezed in past the lip)
    const M = id + "bm";
    opBoolean(context, M + "slg", { "tools" : qUnion([solids(context, L + "si"), solids(context, L + "sg")]), "targets" : solids(context, L + "so"), "operationType" : BooleanOperationType.SUBTRACTION });
    const RZ = ((BT_H / 2) * (BT_H / 2) + CROWN * CROWN) / (2 * CROWN);  const RT = ((BT_W / 2) * (BT_W / 2) + CROWN * CROWN) / (2 * CROWN);
    cylAx(context, M + "cz", vector(FD + CROWN - RZ, pc[1] - 20, Z_BTN), vector(FD + CROWN - RZ, pc[1] + 20, Z_BTN), RZ);
    cylAx(context, M + "ct", vector(FD + CROWN - RT, pc[1], Z_BTN - 30), vector(FD + CROWN - RT, pc[1], Z_BTN + 30), RT);
    intersectInto(context, M + "ix", solids(context, L + "cb"), solids(context, M + "cz"));
    intersectInto(context, M + "iy", solids(context, L + "cb"), solids(context, M + "ct"));
    {
        var ridge = [];
        for (var e in evaluateQuery(context, qOwnedByBody(solids(context, L + "cb"), EntityType.EDGE)))
        {
            const fs = evaluateQuery(context, qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE));
            var curved = 0;
            for (var f in fs) if (!(evSurfaceDefinition(context, { "face" : f }) is Plane) && size(evaluateQuery(context, qIntersection([f, qCreatedBy(L + "cb", EntityType.FACE)]))) == 0) curved += 1;
            if (curved == 2) ridge = append(ridge, e);
        }
        var crr = 0;
        for (var r0 in [8.0, 5.0, 3.0])
            if (crr == 0 && size(ridge) > 0 && attempt(context, M + ("crr" ~ r0), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(ridge), "radius" : r0 * millimeter }); }))
                crr = r0;
        if (crr == 0) warn(context, "button crown ridge round failed (" ~ size(ridge) ~ " edges)");
    }
    // the shaft arm's tip at rest (on the button's axis line, so the press makes no tilt moment)
    const dTip = SHAFT[0] + ARM_B[0] * sin(ARM_B[1] * degree);  const zTip = SHAFT[1] + ARM_B[0] * cos(ARM_B[1] * degree);
    const tArm = T_BTN + (BTN_D - dTip) * AXH[1] / TH[1];
    const cTip = Q(dTip, tArm, zTip);
    const xF = cTip[0] + ARM_B[3] + 0.1;                                          // press face of the cap-back pocket (0.1 gap at rest)
    const ySl = ARM_B[0] * sin(ARM_B[1] * degree) * AXH[1];  const zRise = ARM_B[0] * (1 - cos(ARM_B[1] * degree));
    // lane 11: JAWS on the cap back hold the arm's tip pin: back bar (JAW[0]) behind the pin, two walls, roof; the slot is open
    // BELOW only (the pin slides up into it before the button goes in). The tip moves y -ySl, z +zRise relative to the button over
    // the stroke; it can only leave downward = the arm turning past rest, which the hub lug's stop wall prevents. The block and
    // block is clipped by the d' plane JAW[3] (no wall on the -d' side; the back bar hangs from the roof and the +y wall) so the
    // jaw's travel cavity keeps >= 1.2 to the lobe's child skin at full press.
    const ys0 = cTip[1] - ySl - ARM_B[3] - JAW[5];  const ys1 = cTip[1] + ARM_B[3] + JAW[5];
    const xJi = cTip[0] - ARM_B[3] - JAW[4];  const xJb = xJi - JAW[0];
    const zSt = zTip + ARM_B[3] + zRise + 0.4;  const zJb = zTip + JAW[2];  const zJt = zSt + JAW[1];
    fCuboid(context, M + "jb", { "corner1" : v3(xJb, ys0 - JAW[1], zJb), "corner2" : v3(capD[0] + 0.01, ys1 + JAW[1], zJt) });
    tipBox(context, M + "jc", -20.0, JAW[3], -60.0, 0.0, zJb - 2.0, zJt + 2.0);
    opBoolean(context, M + "jcx", { "tools" : solids(context, M + "jc"), "targets" : solids(context, M + "jb"), "operationType" : BooleanOperationType.SUBTRACTION });
    fCuboid(context, M + "tp", { "corner1" : v3(xJi, ys0, zTip - 2.5), "corner2" : v3(xF, ys1, zSt) });
    stage(context, "button: union");
    const bparts = qUnion([solids(context, L + "cb"), solids(context, M + "jb")]);
    opBoolean(context, M + "bu", { "tools" : bparts, "operationType" : BooleanOperationType.UNION });
    const button = one(context, bparts, "button");
    // lane 11: relief in the cap back for the arm hub + lug at full press (the cap hit the hub at full press since lane 9: 7.0 mm3 on
    // the 18362330 export; the stroke stopped short of 3.5). Box in the button frame: hub + lug swept over the stroke + 0.3.
    {
        const hub = Q(SHAFT[0], tArm, SHAFT[1]);
        fCuboid(context, M + "hr", { "corner1" : v3(capD[0] - 1.0, hub[1] - 3.3, SHAFT[1] - 2.9), "corner2" : v3(hub[0] + 0.7958 * LUG[2] + 0.61 * ARM_T + TRAVEL + 0.3, hub[1] + 0.606 * LUG[2] + 0.8 * ARM_T + 0.3, zTip - 2.4) });   // up to the press pocket (the bar at full press)
    }
    opBoolean(context, M + "tpc", { "tools" : qUnion([solids(context, M + "tp"), solids(context, M + "hr")]), "targets" : button, "operationType" : BooleanOperationType.SUBTRACTION });
    {
        var rim = [];
        for (var e in evaluateQuery(context, qOwnedByBody(button, EntityType.EDGE)))
        {
            const bb = evBox3d(context, { "topology" : e });
            const mid = (bb.minCorner + bb.maxCorner) / 2 / millimeter;
            if (mid[0] > FD - 1.2 && size(evaluateQuery(context, qIntersection([qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE), qCreatedBy(L + "cb", EntityType.FACE)]))) > 0) rim = append(rim, e);
        }
        var rimR = 0;
        for (var r0 in [0.4, 0.3])
            if (rimR == 0 && size(rim) > 0 && attempt(context, M + ("rim" ~ round(r0 * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(rim), "radius" : r0 * millimeter }); }))
                rimR = r0;
        if (rimR == 0) warn(context, "button face rim round failed (" ~ size(rim) ~ " edges)");
    }
    stage(context, "button: sleeve, cuts");
    const sleeve = one(context, solids(context, L + "so"), "tell sleeve");
    stage(context, "kb 0");
    opTransform(context, M + "bsh", { "bodies" : qUnion([button, sleeve]), "transform" : shearS() });
    // carrier cuts: lip opening, sleeve recess, flange travel (Q, sheared); arm sweep; nose channel (shaft + arm go in from the front)
    const KB = id + "bc";
    sx3(KB + "lip", FD - LIP - 0.05, KIT_XMAX + 3.0, LIP_W, BT_H + 0.6);
    sx3(KB + "cbr", capD[0] + FL_T, FD - LIP, SL_OUT + 0.2, BT_H + 1.6 + SL_G);
    sx3(KB + "fp", capD[0] - TRAVEL, capD[0] + FL_T + 0.01, FL_W + 1.0, BT_H + 1.2);
    const zEnd = SHAFT[1] + ARM_B[0];
    cylAx(context, KB + "sb", Q(SHAFT[0], SHAFT[3] - 0.5, SHAFT[1]), Q(SHAFT[0], T_FRONT + 1.0, SHAFT[1]), SH_BORE);   // lane 10: blind front end (no hole in the nose)
    tipBox(context, KB + "as", SHAFT[0] - 2.6, dTip + ARM_B[3] + 0.4, tArm - 2.0, tArm + 2.0, SHAFT[1] - 1.5, zEnd + 2.6);   // lane 11: floor 234.5 -> 236 (the lug's stop wall lies below)
    stage(context, "kb 1");
    // lane 11: jaw travel (rest -> full press, + 0.3), clipped at d' JAW[3] - TRAVEL * AXH[0] - 0.3 (the jaw's clip plane at full press)
    fCuboid(context, KB + "jt", { "corner1" : v3(xJb - TRAVEL - JAW[6], ys0 - JAW[1] - JAW[6], zJb - JAW[6]), "corner2" : v3(capD[0] + 0.05, ys1 + JAW[1] + JAW[6], zJt + JAW[6]) });
    tipBox(context, KB + "bjc", -20.0, JAW[3] - TRAVEL * AXH[0] - JAW[6], -60.0, 0.0, zJb - 2.0, zJt + 2.0);
    opBoolean(context, KB + "bjx", { "tools" : solids(context, KB + "bjc"), "targets" : solids(context, KB + "jt"), "operationType" : BooleanOperationType.SUBTRACTION });
    // lane 11: the arm goes in WITH the button along -x (tip pin hooked in the jaws): hub sweep along +x, lug pocket (turn to full
    // press) + lug sweep; the stop wall = the carrier left at d' < SHAFT[0] - LUG[0] / 2 - LUG[2] (also the insertion stop)
    stage(context, "kb 2");
    // hub sweep (s = 0.5..5 along +x, grown 0.25; bottom z SHAFT[1] - 2.85 stays above the stop wall) + lug sweep (s = 0.5..4.5)
    // NOTE (lane 11): ids under KB must all be created before any sibling id of KB (an op on id + "bjc" closed KB -> 'Execution error')
    for (var k = 0; k <= 10; k += 1)
    {
        const sx = 0.5 * k;
        cylAx(context, KB + ("hs" ~ k), Q(SHAFT[0] + sx * AXH[0], tArm - ARM_T - 0.25 + sx * TH[0], SHAFT[1]), Q(SHAFT[0] + sx * AXH[0], tArm + ARM_T + 0.25 + sx * TH[0], SHAFT[1]), k == 0 ? 2.8 : 2.85);
        if (k >= 1 && k <= 9)
            dzPrism(context, KB + ("ls" ~ k), lugPoly(LUG[0] - 2.0, LUG[1] + 2.0, LUG[2] + 0.2, sx * AXH[0]), tArm - ARM_T - 0.25 + sx * TH[0], tArm + ARM_T + 0.25 + sx * TH[0]);
    }
    stage(context, "kb lp");
    // lug pocket: the lug's turn to full press (LUG[0] - 30) .. the stop wall at LUG[1] + LUG[3]
    dzPrism(context, KB + "lp", lugPoly(LUG[0] - 35.0, LUG[1] + LUG[3], LUG[2] + 0.25, 0.0), tArm - ARM_T - 0.25, tArm + ARM_T + 0.25);
    stage(context, "kb 3");
    opTransform(context, KB + "sh", { "bodies" : solids(context, KB), "transform" : shearS() });
    stage(context, "kb 4");
    // lane 10: REAR KEY PLUG closes the paddle keyway + bore at the plug's rear face (t' RK_T0 .. XT_END), carrier cut by the box + NOSE_G;
    // two crush ribs (0.15 proud) on its +-z faces. Hidden in the socket when seated.
    const NB = id + "nb";
    const rk = [SHAFT[0] - SH_BORE - 0.4, SHAFT[0] + PAD_B[0] + PAD_B[2] + 0.4, RK_T0, XT_END + 1.0, min(seatTop + 0.1, SHAFT[1] - SH_BORE - 0.4), SHAFT[1] + 1.3 + 0.4];
    tipBox(context, NB + "g", rk[0] - NOSE_G, rk[1] + NOSE_G, rk[2] - NOSE_G, rk[3], rk[4] - NOSE_G, rk[5] + NOSE_G);
    tipBox(context, NB + "e", rk[0], rk[1], rk[2], rk[3], rk[4], rk[5]);
    opTransform(context, NB + "sh", { "bodies" : qUnion([solids(context, NB + "g"), solids(context, NB + "e")]), "transform" : shearS() });
    stage(context, "carrier: rear key plug");
    // the key plug = the box inside the plug's outer envelope (the carrier there is already hollow: keyway + bore)
    const env = plugBody(context, NB + "cp", PLUG_T0, 0.0, false);
    opTransform(context, NB + "cps", { "bodies" : env, "transform" : shearS() });
    intersectInto(context, NB + "ni", env, solids(context, NB + "e"));
    opBoolean(context, NB + "nc", { "tools" : solids(context, NB + "g"), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    const noseB0 = env;
    for (var i = 0; i < 2; i += 1)
    {
        const zr = i == 0 ? rk[4] - NOSE_G + 0.25 : rk[5] + NOSE_G - 0.25;
        cylAx(context, NB + ("rb" ~ i), Q((rk[0] + rk[1]) / 2, rk[2] + 0.3, zr), Q((rk[0] + rk[1]) / 2, XT_END - 0.3, zr), 0.4);
    }
    opTransform(context, NB + "rbs", { "bodies" : qUnion([solids(context, NB + "rb0"), solids(context, NB + "rb1")]), "transform" : shearS() });
    const rkq = qUnion([noseB0, solids(context, NB + "rb0"), solids(context, NB + "rb1")]);
    opBoolean(context, NB + "rbu", { "tools" : rkq, "operationType" : BooleanOperationType.UNION });
    const noseB = one(context, rkq, "rear key plug");
    stage(context, "button: carrier cuts");
    opBoolean(context, id + "bcut", { "tools" : solids(context, KB), "targets" : qUnion([body, noseB]), "operationType" : BooleanOperationType.SUBTRACTION, "keepTools" : true });
    opDeleteBodies(context, id + "bcd", { "entities" : solids(context, KB) });
    // lane 11: the shaft bore again on its own (in mv 23f2c0d9 the KB bore did not cut: shaft x carrier 83.5 mm3 at t' -23..-14.5)
    cylAx(context, id + "bsb", Q(SHAFT[0], SHAFT[3] - 0.5, SHAFT[1]), Q(SHAFT[0], T_FRONT + 1.0, SHAFT[1]), SH_BORE);
    opTransform(context, id + "bsbs", { "bodies" : solids(context, id + "bsb"), "transform" : shearS() });
    opBoolean(context, id + "bsbx", { "tools" : solids(context, id + "bsb"), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    // lane 17 (D1 kit re-check): the button opening's rim in the parent face (x KIT_XMAX) was a sharp 90 deg edge the thumb
    // slides over: round it R1.5 (fallback 1.0; the lip under it is 1.6 thick)
    {
        const pw = (shearS() * (pc * millimeter)) / millimeter;
        var rimE = [];
        for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
        {
            const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter;
            if (o[0] < KIT_XMAX - 0.05 || abs(o[1] - pw[1]) > LIP_W / 2 + 1.0 || abs(o[2] - Z_BTN) > (BT_H + 0.6) / 2 + 1.0) continue;
            if (evEdgeConvexity(context, { "edge" : e }) != EdgeConvexityType.CONVEX || edgeDihedral(context, e) < 10) continue;
            rimE = append(rimE, e);
        }
        var orr = 0;
        for (var r0 in [1.5, 1.0])
            if (orr == 0 && size(rimE) > 0 && attempt(context, id + ("orim" ~ round(r0 * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(rimE), "radius" : r0 * millimeter }); }))
                orr = r0;
        if (size(rimE) == 0 || orr == 0) warn(context, "button opening rim round failed (" ~ size(rimE) ~ " edges)");
        else if (orr < 1.5) warn(context, "button opening rim only R" ~ orr);
    }

    // ---- release shaft (turns: arm + paddle), catch (block + stem + C-slot head, lead-in chamfers) (Q, sheared) ----
    stage(context, "carrier: shaft + catch");
    const R = id + "rd";
    cylAx(context, R + "c", Q(SHAFT[0], SHAFT[3], SHAFT[1]), Q(SHAFT[0], SHAFT[4], SHAFT[1]), SHAFT[2]);
    stage(context, "sc 1");
    fCone(context, R + "s", { "bottomCenter" : Q(SHAFT[0], SHAFT[4], SHAFT[1]) * millimeter, "topCenter" : Q(SHAFT[0], SHAFT[4] + 1.25, SHAFT[1]) * millimeter, "bottomRadius" : SHAFT[2] * millimeter, "topRadius" : 0.5 * millimeter });   // pointed thrust end
    stage(context, "sc 2");
    cylAx(context, R + "h", Q(SHAFT[0], tArm - ARM_T, SHAFT[1]), Q(SHAFT[0], tArm + ARM_T, SHAFT[1]), 2.6);
    dzPrism(context, R + "lg", lugPoly(LUG[0], LUG[1], LUG[2], 0.0), tArm - ARM_T, tArm + ARM_T);   // lane 11: rest-stop lug (hub sector)
    stage(context, "sc 3");
    {
        const s0 = sin(ARM_B[1] * degree);  const c0 = cos(ARM_B[1] * degree);  const w = ARM_B[4] / 2;  const wt = BAR_WT / 2;
        dzPrism(context, R + "a", [[SHAFT[0] - w * c0, SHAFT[1] + w * s0], [SHAFT[0] + w * c0, SHAFT[1] - w * s0], [dTip + wt * c0, zTip - wt * s0], [dTip - wt * c0, zTip + wt * s0]], tArm - BAR_T, tArm + BAR_T);
        stage(context, "sc 4");
        opSphere(context, R + "t", { "center" : cTip * millimeter, "radius" : ARM_B[3] * millimeter });   // lane 11: tip sphere R1.8 (turns with the arm without changing its contact)
        stage(context, "sc 5");
        const pa = PAD_B[1] * degree;  const dP = SHAFT[0] + PAD_B[0] * cos(pa);  const zP = SHAFT[1] + PAD_B[0] * sin(pa);
        const n0 = [-sin(pa), cos(pa)];
        // top edge level with the tip's top inside the C-head (the sloped plate hit the head's ceiling bar, 0.48 mm3)
        dzPrism(context, R + "p", [[SHAFT[0] - 1.3 * n0[0], SHAFT[1] - 1.3 * n0[1]], [dP - PAD_B[2] * n0[0], zP - PAD_B[2] * n0[1]], [dP, zP + PAD_B[2]], [STEM[0] - STEM[1] - 0.4, zP + PAD_B[2]], [SHAFT[0] + 1.0, SHAFT[1] + 1.3]], PAD_B[3], PAD_B[4]);
        stage(context, "sc 6");
        cylAx(context, R + "pt", Q(dP, PAD_B[3], zP), Q(dP, PAD_B[4], zP), PAD_B[2]);
        stage(context, "sc 7");
    }
    // lane 10: the ARM is its own part (hub + arm + tip), dropped into its cavity through the button opening before the button;
    // the shaft (rear insertion) keys into the hub by a double-D (flats +-KEY_F) from its front end to the hub's rear face.
    const rq = qUnion([solids(context, R + "c"), solids(context, R + "s"), solids(context, R + "p"), solids(context, R + "pt")]);
    stage(context, "sc 8");
    opBoolean(context, R + "u", { "tools" : rq, "operationType" : BooleanOperationType.UNION });
    stage(context, "sc 9");
    const shaft = one(context, rq, "release shaft");
    for (var sg in [-1, 1])
        tipBox(context, R + ("kf" ~ (sg + 1)), SHAFT[0] - 3.0, SHAFT[0] + 3.0, SHAFT[3] - 1.0, tArm + ARM_T + 0.1, sg > 0 ? SHAFT[1] + KEY_F : SHAFT[1] - 5.0, sg > 0 ? SHAFT[1] + 5.0 : SHAFT[1] - KEY_F);
    opBoolean(context, R + "kfc", { "tools" : qUnion([solids(context, R + "kf0"), solids(context, R + "kf2")]), "targets" : shaft, "operationType" : BooleanOperationType.SUBTRACTION });
    const aq = qUnion([solids(context, R + "h"), solids(context, R + "a"), solids(context, R + "t"), solids(context, R + "lg")]);
    opBoolean(context, R + "au", { "tools" : aq, "operationType" : BooleanOperationType.UNION });
    const armP = one(context, aq, "shaft arm");
    // hub bore: the shaft's double-D + KEY_C
    cylAx(context, R + "hb", Q(SHAFT[0], tArm - 3.0, SHAFT[1]), Q(SHAFT[0], tArm + 3.0, SHAFT[1]), SHAFT[2] + KEY_C);
    for (var sg in [-1, 1])
        tipBox(context, R + ("hk" ~ (sg + 1)), SHAFT[0] - 3.0, SHAFT[0] + 3.0, tArm - 4.0, tArm + 4.0, sg > 0 ? SHAFT[1] + KEY_F + KEY_C : SHAFT[1] - 5.0, sg > 0 ? SHAFT[1] + 5.0 : SHAFT[1] - KEY_F - KEY_C);
    opBoolean(context, R + "hbx", { "tools" : qUnion([solids(context, R + "hk0"), solids(context, R + "hk2")]), "targets" : solids(context, R + "hb"), "operationType" : BooleanOperationType.SUBTRACTION });
    opBoolean(context, R + "hbc", { "tools" : solids(context, R + "hb"), "targets" : armP, "operationType" : BooleanOperationType.SUBTRACTION });
    stage(context, "sc 10");
    const Ct = id + "ca";
    tipBox(context, Ct + "b", CATCH[0], CATCH[1], CATCH[2], CATCH[3], CATCH_Z[0], CATCH_Z[1]);
    stage(context, "sc 11");
    cylAx(context, Ct + "st", Q(STEM[0], tc, CATCH_Z[1] - 0.5), Q(STEM[0], tc, sCeil + STEM[2]), STEM[1]);
    stage(context, "sc 12");
    tipBox(context, Ct + "sl", STEM[0] - STEM[1] - 1.0, STEM[0] + 1.0, tc - STEM[1] - 1.0, tc + STEM[1] + 1.0, sFloor, sCeil);   // C-slot, open toward -d', through in t'
    const cq = qUnion([solids(context, Ct + "b"), solids(context, Ct + "st")]);
    stage(context, "sc 13");
    opBoolean(context, Ct + "su", { "tools" : cq, "operationType" : BooleanOperationType.UNION });
    stage(context, "sc 14");
    const ctch = one(context, cq, "catch");
    stage(context, "sc 15");
    tzPrismF(context, Ct + "ch", [[CATCH[3] + 0.5, CATCH_Z[0] - 0.5], [CATCH[3] + 0.5, CATCH_Z[0] + 2.5], [CATCH[3] - 2.5, CATCH_Z[0] - 0.5]], CATCH[0] - 1, CATCH[1] + 1);
    stage(context, "sc 16");
    tzPrismF(context, Ct + "c2", [[CATCH[2] - 0.5, CATCH_Z[0] - 0.5], [CATCH[2] - 0.5, CATCH_Z[0] + 1.6], [CATCH[2] + 1.6, CATCH_Z[0] - 0.5]], CATCH[0] - 1, CATCH[1] + 1);   // lane 8: 1.1 chamfer, clears the notch floor round
    opBoolean(context, Ct + "x", { "tools" : qUnion([solids(context, Ct + "sl"), solids(context, Ct + "ch"), solids(context, Ct + "c2")]), "targets" : ctch, "operationType" : BooleanOperationType.SUBTRACTION });
    stage(context, "sc 17");
    // springs (reference tubes at their installed lengths)
    const Sp = id + "sp";
    cylAx(context, Sp + "c", Q(STEM[0], tc, CATCH_Z[1]), Q(STEM[0], tc, CATCH_Z[1] + CATCH_SPR_L), SPR[0] / 2);
    var retL = [];
    for (var i = 0; i < 2; i += 1)
    {
        // lane 8: seated length = pocket floor (RET_T0) to the socket back wall, measured at 4 points of the OD
        var tw = XT_END + XCLR;
        for (var o in [[SPR[0] / 2, 0], [-SPR[0] / 2, 0], [0, SPR[0] / 2], [0, -SPR[0] / 2]])
        {
            const h = rayS(context, wing, XDC + o[0], RET_T0, RET_Z[i] + o[1], 0, 1);
            if (h != undefined) tw = min(tw, h[1]);
        }
        retL = append(retL, r1(tw - 0.02 - RET_T0));
        cylAx(context, Sp + ("r" ~ i), Q(XDC, RET_T0, RET_Z[i]), Q(XDC, tw - 0.02, RET_Z[i]), SPR[0] / 2);
    }
    for (var k in ["c", "r0", "r1"]) cylAx(context, Sp + ("i" ~ k), Q(k == "c" ? STEM[0] : XDC, k == "c" ? tc : RET_T0 - 1, k == "c" ? CATCH_Z[1] - 1 : RET_Z[k == "r0" ? 0 : 1]), Q(k == "c" ? STEM[0] : XDC, k == "c" ? tc : XT_END + 2, k == "c" ? CATCH_Z[1] + CATCH_SPR_L + 1 : RET_Z[k == "r0" ? 0 : 1]), SPR[0] / 2 - SPR[1]);
    for (var k in ["c", "r0", "r1"]) opBoolean(context, Sp + ("x" ~ k), { "tools" : solids(context, Sp + ("i" ~ k)), "targets" : solids(context, Sp + k), "operationType" : BooleanOperationType.SUBTRACTION });
    // M5 x 20 DIN 7991 (reference), M5 nuts (reference), flush cone caps (printed, crush-rib stem in the Ø5.5 hole)
    var screws = [];  var nuts = [];  var caps = [];
    for (var i = 0; i < 2; i += 1)
    {
        const z = PIN_Z[i];  const d = dO[i];  const nd = d - PIN_LEN;
        fCone(context, id + ("sh" ~ i), { "bottomCenter" : PW(d - 2.7, z) * millimeter, "topCenter" : PW(d - 0.05, z) * millimeter, "bottomRadius" : 2.5 * millimeter, "topRadius" : 4.95 * millimeter });
        cylAx(context, id + ("ss" ~ i), PW(nd, z), PW(d - 2.6, z), 2.5);
        opBoolean(context, id + ("su" ~ i), { "tools" : qUnion([solids(context, id + ("sh" ~ i)), solids(context, id + ("ss" ~ i))]), "operationType" : BooleanOperationType.UNION });
        hexPrismR(context, id + ("nt" ~ i), vector(0, 0, 0) + PW(nd + NUT_T / 2, z), pinAxis(1), M5_NUT_AF, NUT_T, i == 0 ? 30 : 0);
        cylAx(context, id + ("nh" ~ i), PW(nd - 1, z), PW(nd + NUT_T + 1, z), 2.5);
        opBoolean(context, id + ("nx" ~ i), { "tools" : solids(context, id + ("nh" ~ i)), "targets" : solids(context, id + ("nt" ~ i)), "operationType" : BooleanOperationType.SUBTRACTION });
        fCone(context, id + ("ck" ~ i), { "bottomCenter" : PW(d - CSK_H, z) * millimeter, "topCenter" : PW(d - 0.05, z) * millimeter, "bottomRadius" : 2.75 * millimeter, "topRadius" : (2.75 + CSK_H - 0.05) * millimeter });
        cylAx(context, id + ("cm" ~ i), PW(d - CSK_H - 3.0, z), PW(d - CSK_H + 0.1, z), 2.6);   // lane 16: stem 5.0 -> 3.0 (it reached into the plug's path: up to 0.37 deep at phi -3; cut 1.3 still 0.14, cut 2.0 clears: l16/capsweep16_ca99.log)
        cylAx(context, id + ("cb" ~ i), PWt(d - CSK_H - 2.5, z, 2.6), PWt(d - CSK_H, z, 2.6), 0.3);
        opBoolean(context, id + ("cu" ~ i), { "tools" : qUnion([solids(context, id + ("ck" ~ i)), solids(context, id + ("cm" ~ i)), solids(context, id + ("cb" ~ i))]), "operationType" : BooleanOperationType.UNION });
        screws = append(screws, solids(context, id + ("sh" ~ i)));  nuts = append(nuts, solids(context, id + ("nt" ~ i)));  caps = append(caps, solids(context, id + ("ck" ~ i)));
    }
    var refs = [shaft, armP, ctch, solids(context, Sp + "c"), solids(context, Sp + "r0"), solids(context, Sp + "r1")];
    // lane 9: nuts on the true axis too (not sheared)                // lane 8: screws + caps are built on the TRUE pin axis (PW): a sheared cone tilts its seat 0.3 into the countersink
    opTransform(context, id + "rfs", { "bodies" : qUnion(refs), "transform" : shearS() });
    // tenon nut, pins
    tenonCuts(context, id + "tcut", body, xe, zp);
    var carbon = [];
    if (showCarbon)
    {
        for (var i = 0; i < size(TPIN); i += 1)
            cylAx(context, id + ("cf2" ~ i), vector(xe + TPIN_X0, YAX + TPIN[i][0], zp + TPIN[i][1]), vector(xe + TPIN_X0 + PIN_L, YAX + TPIN[i][0], zp + TPIN[i][1]), 1.0);
        carbon = evaluateQuery(context, qUnion([solids(context, id + "cf20"), solids(context, id + "cf21"), solids(context, id + "cf22"), solids(context, id + "cf23")]));
    }
    setVariable(context, "gbgCarrier", "collar clearance " ~ growRoute ~ ", collar R" ~ cr ~ " (" ~ size(ce) ~ " edges), arm root R" ~ rr ~ ", mouth cut t' " ~ r1(tCut) ~ ", pin faces d' " ~ roundToPrecision(dO[0], 2) ~ "/" ~ roundToPrecision(dO[1], 2) ~ ", return springs seated " ~ retL[0] ~ "/" ~ retL[1]);
    return { "carrier" : body, "button" : button, "sleeve" : sleeve, "rod" : shaft, "arm" : armP, "ctch" : ctch, "nose" : noseB,
             "springs" : [solids(context, Sp + "c"), solids(context, Sp + "r0"), solids(context, Sp + "r1")], "screws" : screws, "nuts" : nuts, "caps" : caps,
             "carbon" : carbon, "xe" : xe, "zp" : zp, "dO" : dO };
}
// the wing's pin holes (both positions): 90 deg countersink Ø10.4 + Ø5.5 through the outer wall into the socket. sx = side.
// pin axis: the socket wall's normal (the wall leans 3.2 deg; a horizontal axis would make the 1.5 entry arc cross the wall
// up to ~0.24 off its tangent point = up to ~33 deg). The kit's pin/nut features must use the same axis (TODO in the kit:
// unshear(pinAxis) in the S-as-F construction frame instead of dirD).
function pinAxis(sx is number) returns Vector
{
    const wn = normalize(cross(dirT(), tzS()));
    const n = wn[0] * AXH[0] + wn[1] * AXH[1] < 0 ? -wn : wn;        // pointing outboard (+d')
    return normalize(vector(sx * n[0], n[1], n[2]));
}
// the pin axis in the kit's construction frame (S-as-F, sheared after): unshear(pinAxis(1)); PQ(d, z) = the point on it whose
// d' is d (optionally shifted dt along t'), through the wall point (XD[1] + XCLR, PIN_T, z)
function pinAxisF() returns Vector
{
    const a = pinAxis(1);  const l = leanV();
    return normalize(vector(a[0] - l[0] * a[2], a[1] - l[1] * a[2], a[2]));
}
function PQ(d is number, z is number) returns Vector { return PQt(d, z, 0); }
// the same point after the S shear (world, mm numbers): solids built from PW are true circles round pinAxis(1)
function PW(d is number, z is number) returns Vector { return PWt(d, z, 0); }
function PWt(d is number, z is number, dt is number) returns Vector { return (shearS() * (PQt(d, z, dt) * millimeter)) / millimeter; }
function PQt(d is number, z is number, dt is number) returns Vector
{
    const a = pinAxisF();
    const w = XD[1] + XCLR;
    return Q(w, PIN_T + dt, z) + a * ((d - w) / dot(a, dirD()));
}
// static-pin holes: ONE revolve per pin = the Ø5.5 hole from inside the socket (entry edge rounded R1.5 by the pin-edge rounds
// pass), teardrop roof, plus the DIN 7991 countersink on the outer face. Axis = pinAxis.
function pinHoles(context is Context, id is Id, wing is Query, sx is number)
{
    var tools = [];
    var info = "";
    var sfs = [];
    for (var i = 0; i < 2; i += 1)
    {
        const z = PIN_Z[i];
        const ax = pinAxis(sx);
        const cS = QS(XD[1] + XCLR, PIN_T, z);
        const cw = vector(sx * cS[0], cS[1], cS[2]);                        // on the socket wall (mm)
        const h = evRaycast(context, { "entities" : wing, "ray" : line((cw + ax * 40) * millimeter, -ax) });
        if (size(h) == 0) throw regenError("Side Pad Wing X: no outer face at the pin z " ~ z);
        const so = 40 - h[0].distance / millimeter;                         // outer face along the axis from the wall
        // spot-face (owner review 3): the cone alone met the curved bulge in a crescent. A flat land of radius SF_R normal to the
        // axis, SF_D below the LOWEST point of the bulge over the flare circle -> the rim is a full circle; 45 deg flared wall,
        // rim rounded R1.5 after the cut. The head / cap sits flush on the land.
        const up = normalize(cross(ax, vector(0, 0, 1)));  const vv = cross(ax, up);
        var smin = so;  var smax = so;
        for (var k = 0; k < 12; k += 1)
        {
            const a = k * PI / 6 * radian;
            const off = (up * cos(a) + vv * sin(a)) * (SF_R + 0.4);
            const hk = evRaycast(context, { "entities" : wing, "ray" : line((cw + ax * 40 + off) * millimeter, -ax) });
            if (size(hk) > 0) { const sk = 40 - hk[0].distance / millimeter;  smin = min(smin, sk);  smax = max(smax, sk); }
        }
        const land = SF_ON ? smin - SF_D : so;               // OFF: plain countersink on the face (owner choice pending)
        const fh = smax - land + 2.0;
        sfs = append(sfs, [cw, ax, land]);
        fCone(context, id + ("sf" ~ i), { "bottomCenter" : (cw + ax * land) * millimeter, "topCenter" : (cw + ax * (land + fh)) * millimeter, "bottomRadius" : SF_R * millimeter, "topRadius" : (SF_R + fh) * millimeter });
        info = info ~ "pin z" ~ z ~ ": wall " ~ r1(so) ~ " (" ~ r1(land - CSK_H) ~ " after the spot-face " ~ r1(so - land) ~ " + countersink; rim s " ~ r1(smin) ~ ".." ~ r1(smax) ~ "); ";
        // countersink cone (from the land)
        const ca = cw + ax * (land - CSK_H);  const cb = cw + ax * (land + 0.5);
        fCone(context, id + ("k" ~ i), { "bottomCenter" : ca * millimeter, "topCenter" : cb * millimeter, "bottomRadius" : 2.75 * millimeter, "topRadius" : (2.75 + CSK_H + 0.5) * millimeter });
        // hole + rounded entry, revolved
        const rh = M5_CLEAR / 2;
        const x0 = -0.25;
        const sk = newSketchOnPlane(context, id + ("s" ~ i), { "sketchPlane" : plane(cw * millimeter, up, ax) });
        const P = function(x, y) { return vector(x, y) * millimeter; };
        // D1 (lane 5): NO trumpet: its near-flat run-out (r0 ~9 at x0) cut a 0.25-deep disk into the socket's curved bottom round
        // (z 213-218 knife edges at d 19.6). Plain bore from inside the socket; the entry edge lies on the flat wall (bore bottom
        // z 219.25 > round start 218.5) and gets R1.5 from the 'pin hole edges' rounds pass.
        skLineSegment(sk, "a", { "start" : P(x0, 0), "end" : P(x0, rh) });
        skLineSegment(sk, "d", { "start" : P(x0, rh), "end" : P(so + 0.5, rh) });
        skLineSegment(sk, "e", { "start" : P(so + 0.5, rh), "end" : P(so + 0.5, 0) });
        skLineSegment(sk, "f", { "start" : P(so + 0.5, 0), "end" : P(x0, 0) });
        skSolve(sk);
        opRevolve(context, id + ("h" ~ i), { "entities" : qSketchRegion(id + ("s" ~ i)), "axis" : line(cw * millimeter, ax), "angleForward" : 2 * PI * radian });
        opDeleteBodies(context, id + ("sd" ~ i), { "entities" : qCreatedBy(id + ("s" ~ i), EntityType.BODY) });
        // F2b: teardrop roof on the bore (prints upright, no flat ceiling)
        tdHole(context, id + ("td" ~ i), cw + ax * x0, cw + ax * (so + 0.5), rh, vector(0, 0, 1));   // from inside the socket: no end cap in the bore
        if (!SF_ON) opDeleteBodies(context, id + ("sfd" ~ i), { "entities" : solids(context, id + ("sf" ~ i)) });
        tools = concatenateArrays([tools, [solids(context, id + ("k" ~ i)), solids(context, id + ("sf" ~ i)), solids(context, id + ("h" ~ i)), solids(context, id + ("td" ~ i) + "ex")]]);
    }
    opBoolean(context, id + "cut", { "tools" : qUnion(tools), "targets" : wing, "operationType" : BooleanOperationType.SUBTRACTION });
    // spot-face rims (convex edges of the flared walls) R1.5
    for (var i = 0; i < (SF_ON ? 2 : 0); i += 1)
    {
        var rim = [];
        const cw = sfs[i][0];  const ax = sfs[i][1];  const land = sfs[i][2];
        for (var e in evaluateQuery(context, qAdjacent(qCreatedBy(id + "cut", EntityType.FACE), AdjacencyType.EDGE, EntityType.EDGE)))
        {
            const m = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter - cw;
            const a = dot(m, ax);  const r = norm(m - ax * a);
            if (a > land + 0.15 && r > SF_R + 0.15 && r < SF_R + 8.0 && evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX) rim = append(rim, e);
        }
        var rr = 0;
        for (var r0 in [2.0, 1.5])
            if (rr == 0 && size(rim) > 0 && attempt(context, id + ("sfr" ~ i ~ "r" ~ round(r0 * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(rim), "radius" : r0 * millimeter, "tangentPropagation" : true }); }))
                rr = r0;
        info = info ~ "spot-face rim z" ~ PIN_Z[i] ~ " R" ~ rr ~ " (" ~ size(rim) ~ " edges); ";
        if (rr == 0) warn(context, "spot-face rim round failed at the pin z " ~ PIN_Z[i] ~ " (" ~ size(rim) ~ " edges)");
    }
    setVariable(context, "gbgPins", info);
}
// round a group of edges with the largest radius in rs that works on ALL of them at once (no per-edge mix); 0 = none worked
function roundGroup(context is Context, id is Id, edges is array, rs is array) returns number
{
    for (var r0 in rs)
        if (attempt(context, id + ("g" ~ round(r0 * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(edges), "radius" : r0 * millimeter }); }))
            return r0;
    return 0;
}

// =============================================== CHECK ===============================================
// volume and S-frame box of the overlap of two bodies (copies; nothing is left behind)
function overlapInfo(context is Context, id is Id, a is Query, b is Query) returns string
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
function clashes(context is Context, id is Id, names is array, kit is array, others is array, detail is boolean) returns string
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
// =============================================== LAYOUTS ===============================================
// move a body so that its bounding box sits with min corner at (x, y, 0); optional rotation first
function place(context is Context, id is Id, b is Query, x is number, y is number, pre is Transform) returns number
{
    opTransform(context, id + "r", { "bodies" : b, "transform" : pre });
    const bb = evBox3d(context, { "topology" : b });
    const mn = bb.minCorner / millimeter;  const mx = bb.maxCorner / millimeter;
    opTransform(context, id + "t", { "bodies" : b, "transform" : transform(vector(x - mn[0], y - mn[1], -mn[2]) * millimeter) });
    return mx[0] - mn[0];
}
// rotation that turns direction `from` to `to` (unit vectors)
function turn(from is Vector, to is Vector) returns Transform
{
    const a = normalize(from);  const b = normalize(to);
    const c = cross(a, b);
    if (norm(c) < 1e-9) return dot(a, b) > 0 ? identityTransform() : rotationAround(line(v3(0, 0, 0), perpendicularVector(a)), 180 * degree);
    return rotationAround(line(v3(0, 0, 0), normalize(c)), acos(max(-1, min(1, dot(a, b)))));
}
function deleteChairExcept(context is Context, id is Id, keep is array)
{
    const del = qSubtraction(qBodyType(qEverything(EntityType.BODY), BodyType.SOLID), qUnion(keep));
    if (size(evaluateQuery(context, del)) > 0) opDeleteBodies(context, id, { "entities" : del });
}


// =============================================== ONE SIDE OF THE KIT (X) ===============================================
// cfg: s, drop, zs, padOff, deg, xs (depth), foam, cushion, carbon, engrave. Built on the left (the right wing mirrored), mirrored back.
function wingPoint(s is number) returns Vector { const p = Q(9, 20, 300); return vector(s * p[0], p[1], p[2]); }
function findWing(context is Context, s is number) returns Query
{
    const hit = evaluateQuery(context, qContainsPoint(qBodyType(qEverything(EntityType.BODY), BodyType.SOLID), wingPoint(s) * millimeter));
    if (size(hit) != 1) throw regenError("Side pad X: the " ~ (s > 0 ? "left" : "right") ~ " wing was not found (put 'GbG Side Pad Wing X (chair)' before this feature)");
    return hit[0];
}
function depthCode(xs is number) returns string { for (var i = 0; i < size(DEPTHS); i += 1) if (abs(DEPTHS[i] - xs) < 0.1) return "D" ~ i; return "D?"; }
export function buildSideX(context is Context, id is Id, cfg is map) returns map
{
    const s = cfg.s;
    var w = findWing(context, s);
    var src = w;
    if (s < 0) { src = copyOf(context, id + "wm", w); opTransform(context, id + "wmx", { "bodies" : src, "transform" : mirX() }); }
    const car = buildCarrierX(context, id + "car", src, cfg.drop, cfg.zs, cfg.carbon);
    if (s < 0) opDeleteBodies(context, id + "dwm", { "entities" : src });
    const xs = cfg.xs == undefined ? DEPTHS[0] : cfg.xs;
    const zc = car.zp + cfg.padOff;
    const dp = buildDepth(context, id + "dep", car.zp, car.xe, cfg.deg, xs);
    const pad = buildPadShell(context, id + "pad", xs, zc);
    const ring = buildClipRing(context, id + "ring", xs, zc);
    var soft = {};
    if (cfg.cushion) soft = buildCushion(context, id + "cush", xs, zc, cfg.foam);
    var padSet = [pad, ring];
    if (cfg.cushion) padSet = concatenateArrays([padSet, [soft.foam, soft.cover]]);
    const rot = padRot(car.zp, cfg.deg, xs);
    if (cfg.deg != 0) opTransform(context, id + "prot", { "bodies" : qUnion(padSet), "transform" : rot });
    const S = sideL(s);
    const nm = {
        "carrier" : "GBG-SP-AR-" ~ S ~ "-" ~ armCode(cfg.drop) ~ "-" ~ flipCode(cfg.zs) ~ "-r5c carrier",
        "button" : "GBG-SP-BT-r5c button", "sleeve" : "GBG-SP-TS-r5c tell sleeve (orange)",
        "rod" : "GBG-SP-RD-r5c release shaft", "arm" : "GBG-SP-RA-r5c release arm", "ctch" : "GBG-SP-CT-r5c catch", "nose" : "GBG-SP-RK-r5c rear key plug",
        "depth" : "GBG-SP-DP-" ~ depthCode(xs) ~ "-" ~ tiltCode(cfg.deg, s) ~ "-r5c depth piece",
        "pad" : "GBG-SP-PD-r5c pad shell", "ring" : "GBG-SP-RG-r5c clip ring" };
    var jobs = [];
    if (cfg.engrave)
    {
        // carrier: plug's inner face (d' -1.5 side) at mid height, hidden in the socket
        jobs = append(jobs, [car.carrier, QS(XD[0], -12.0, 236.0), dirT(), -dirD(), "AR-" ~ S ~ "-" ~ armCode(cfg.drop) ~ "-" ~ flipCode(cfg.zs) ~ " r5c", 3.0]);
        const xb = shellXi(PS_Y, xs) + SHELL_T;
        var o = vector(xb, (DV_FRONT + FOOT_Y[1]) / 2 + 1, car.zp);  var n = vector(-1, 0, 0);
        if (cfg.deg != 0) { o = (rot * (o * millimeter)) / millimeter;  n = rot.linear * n; }
        jobs = append(jobs, [dp, o, vector(0, 1, 0), n, "DP-" ~ depthCode(xs) ~ "-" ~ tiltCode(cfg.deg, s) ~ " r5c", 2.6]);
        var op = vector(shellXi(10, xs), 10, zc);  var np = vector(-1, 0, 0);
        if (cfg.deg != 0) { op = (rot * (op * millimeter)) / millimeter;  np = rot.linear * np; }
        jobs = append(jobs, [pad, op, vector(0, 1, 0), np, "PD r5c", 5.0]);
        // lane 14 (F1): the catch, on its child-side face (d' CATCH[0], leaned with the blade), text along the lean
        const ez = normalize(dirD() * LD + dirT() * LT + vector(0, 0, 1));
        jobs = append(jobs, [car.ctch, QS(CATCH[0], (CATCH[2] + CATCH[3]) / 2, 224.0), ez, normalize(cross(ez, dirT())), "CT r5c", 2.5]);
    }
    var all = [car.carrier, car.button, car.sleeve, car.rod, car.arm, car.ctch, car.nose, dp, pad, ring];
    all = concatenateArrays([all, car.springs, car.screws, car.nuts, car.caps, car.carbon]);
    if (cfg.cushion) all = concatenateArrays([all, [soft.foam, soft.cover]]);
    if (s < 0) opTransform(context, id + "mir", { "bodies" : qUnion(all), "transform" : mirX() });
    for (var i = 0; i < size(jobs); i += 1)
    {
        const j = jobs[i];
        const m = s < 0 ? -1 : 1;
        engrave(context, id + ("e" ~ i), j[0], vector(m * j[1][0], j[1][1], j[1][2]), vector(m * j[2][0], j[2][1], j[2][2]), vector(m * j[3][0], j[3][1], j[3][2]), j[4], j[5], 0.4);
    }
    var out = mergeMaps(car, { "depth" : dp, "pad" : pad, "ring" : ring, "zc" : zc, "names" : nm, "all" : all, "s" : s });
    if (cfg.cushion) { out.foam = soft.foam;  out.cover = soft.cover; }
    return out;
}
function nameSideX(context is Context, r is map, foam is number)
{
    for (var k in ["carrier", "button", "sleeve", "rod", "arm", "ctch", "nose", "depth", "pad", "ring"]) name(context, r[k], r.names[k]);
    // review appearances: button + tell sleeve orange, printed kit parts light blue-grey, bought hardware steel grey
    paint(context, qUnion([r.button, r.sleeve]), color(1.0, 0.42, 0.16));
    paint(context, qUnion([r.carrier, r.rod, r.arm, r.ctch, r.nose, r.depth, r.pad, r.ring, qUnion(r.caps)]), color(0.70, 0.76, 0.84));
    const sp = ["catch", "return 1", "return 2"];
    for (var i = 0; i < 3; i += 1) { name(context, r.springs[i], "GBG-SP-SP-r5c spring OD 6 x 0.6 x 16 (" ~ sp[i] ~ ", reference, bought)"); paint(context, r.springs[i], color(0.6, 0.62, 0.65)); }
    for (var i = 0; i < 2; i += 1)
    {
        name(context, r.screws[i], "GBG-SP-HW-M5x20K static pin M5x20 DIN 7991 z " ~ PIN_Z[i] ~ " (reference, stock)");
        name(context, r.nuts[i], "GBG-SP-HW-M5N nut M5 z " ~ PIN_Z[i] ~ " (reference, stock)");
        name(context, r.caps[i], "GBG-SP-PC-r5c pin cap z " ~ PIN_Z[i] ~ " (fit when the pin is not used)");
        paint(context, qUnion([r.screws[i], r.nuts[i]]), color(0.55, 0.57, 0.6));
    }
    for (var i = 0; i < size(r.carbon); i += 1) name(context, r.carbon[i], "GBG-SP-CF2-r5c carbon pin Ø2 x " ~ PIN_L);
    if (size(r.carbon) > 0) paint(context, qUnion(r.carbon), color(0.15, 0.16, 0.17));
    if (r.foam != undefined)
    {
        name(context, r.foam, "GBG-SP-FM-" ~ foam ~ "-r5c foam " ~ foam ~ " mm (reference, not printed)");
        name(context, r.cover, "GBG-SP-CV-r5c neoprene cover 3 mm (reference, not printed)");
        paint(context, r.foam, color(0.85, 0.85, 0.55));  paint(context, r.cover, color(0.13, 0.17, 0.30));
    }
}
// lane 13: the carrier set of one side: AR-{L|R}-{S,L}-{LO,HI}-r5c, each with its carbon pins (named with the carrier code);
// everything else the carrier build makes is deleted. The same plug + collar + button pod on all of them.
function buildCarrierSetX(context is Context, id is Id, s is number, carbon is boolean, engr is boolean) returns string
{
    var out = "";
    for (var drop in DROPS) for (var zs in [1, -1])
    {
        const code = "AR-" ~ sideL(s) ~ "-" ~ armCode(drop) ~ "-" ~ flipCode(zs);
        const sid = id + ("cs" ~ armCode(drop) ~ flipCode(zs));
        stage(context, "carrier set " ~ code);
        var src = findWing(context, s);
        if (s < 0) { src = copyOf(context, sid + "wm", src); opTransform(context, sid + "wmx", { "bodies" : src, "transform" : mirX() }); }
        const car = buildCarrierX(context, sid + "car", src, drop, zs, carbon);
        if (s < 0) opDeleteBodies(context, sid + "dwm", { "entities" : src });
        opDeleteBodies(context, sid + "dx", { "entities" : qUnion(concatenateArrays([[car.button, car.sleeve, car.rod, car.arm, car.ctch, car.nose], car.springs, car.screws, car.nuts, car.caps])) });
        const keep = concatenateArrays([[car.carrier], car.carbon]);
        if (s < 0) opTransform(context, sid + "mir", { "bodies" : qUnion(keep), "transform" : mirX() });
        if (engr)
        {
            const m = s < 0 ? -1 : 1;  const o = QS(XD[0], -12.0, 236.0);  const xd = dirT();  const n = -dirD();
            engrave(context, sid + "e", car.carrier, vector(m * o[0], o[1], o[2]), vector(m * xd[0], xd[1], xd[2]), vector(m * n[0], n[1], n[2]), code ~ " r5c", 3.0, 0.4);
        }
        name(context, car.carrier, "GBG-SP-" ~ code ~ "-r5c carrier");
        paint(context, car.carrier, color(0.70, 0.76, 0.84));
        for (var i = 0; i < size(car.carbon); i += 1) name(context, car.carbon[i], "GBG-SP-CF2-r5c carbon pin Ø2 x " ~ PIN_L ~ " (" ~ code ~ ")");
        if (size(car.carbon) > 0) paint(context, qUnion(car.carbon), color(0.15, 0.16, 0.17));
        var cs = "";  try silent { cs = getVariable(context, "gbgCarrier"); }
        out = out ~ code ~ ": " ~ cs ~ ". ";
        if (KIT_AUDIT) out = out ~ kitAudit(context, [car.carrier], [code]) ~ ". ";
    }
    return out;
}
// lane 14, F3: TEST COUPON. Socket slice = the left wing as built, cropped to the S box COUPON_W (the whole socket: mouth, throat,
// teeth, cam bosses, catch notch, pin holes); plug end = the LEFT LONG/LOW carrier as built, cropped to COUPON_P (the arm and
// tenon cut off at the collar's child side), with its own button, tell sleeve, release shaft + arm, catch, rear key plug and
// 3 springs (the same parts as the kit, so the click, the press force and the wobble are measured on the real geometry).
// Clearance ladder: 6 gauges 12 long (t'), sheared like the socket so they enter the real throat: P = the plug's section at a
// per-side clearance of 0.25 / 0.35 / 0.45 (the 0.35 one is the kit's XCLR); B = the throat bands' d' flats at 0.10 / 0.15
// / 0.25 per side (BAND13, the wobble's coupon variable). Each gauge is engraved on its front face with its step.
const COUPON_W = [-8.0, 30.0, -22.0, 16.0, 194.0, 316.0];
const COUPON_P = [0.5, 32.0, -46.0, 14.0, 196.0, 314.0];
const COUPON_SHIFT = [150.0, 0.0, 0.0];
const LADDER_P = [0.25, 0.35, 0.45];  const LADDER_B = [0.10, 0.15, 0.25];  const GAUGE_L = 12.0;
function buildCouponX(context is Context, id is Id, engr is boolean) returns string
{
    var out = "";
    const wing = findWing(context, 1);
    stage(context, "coupon: plug end (carrier L-L-LO)");
    const car = buildCarrierX(context, id + "car", wing, DROPS[1], 1, false);
    const drop = qUnion(concatenateArrays([car.screws, car.nuts, car.caps, car.carbon]));
    if (size(evaluateQuery(context, drop)) > 0) opDeleteBodies(context, id + "dx", { "entities" : drop });
    keepOnly(context, id + "pc", car.carrier, COUPON_P[0], COUPON_P[1], COUPON_P[2], COUPON_P[3], COUPON_P[4], COUPON_P[5], true);
    var plugEnd = undefined;  var bv = 0;  var crumbs = [];
    for (var b in evaluateQuery(context, qBodyType(qUnion([car.carrier, qCreatedBy(id + "car", EntityType.BODY)]), BodyType.SOLID)))
    {
        if (size(evaluateQuery(context, qIntersection([qUnion([b]), qUnion([car.button, car.sleeve, car.rod, car.arm, car.ctch, car.nose, qUnion(car.springs)])]))) > 0) continue;
        const v = evVolume(context, { "entities" : b }) / millimeter ^ 3;
        if (v > bv) { if (plugEnd != undefined) crumbs = append(crumbs, plugEnd); plugEnd = b; bv = v; } else if (v < 50) crumbs = append(crumbs, b);
    }
    if (plugEnd == undefined) throw regenError("coupon: the plug end was not found after the crop");
    if (size(crumbs) > 0) opDeleteBodies(context, id + "dcr", { "entities" : qUnion(crumbs) });
    out = out ~ "plug end " ~ r1(bv) ~ " mm3; ";
    stage(context, "coupon: socket slice");
    const sl = copyOf(context, id + "ws", wing);
    keepOnly(context, id + "wc", sl, COUPON_W[0], COUPON_W[1], COUPON_W[2], COUPON_W[3], COUPON_W[4], COUPON_W[5], true);
    var slice = undefined;  var sv = 0;  var sc = [];
    for (var b in evaluateQuery(context, qBodyType(qCreatedBy(id + "ws", EntityType.BODY), BodyType.SOLID)))
    {
        const v = evVolume(context, { "entities" : b }) / millimeter ^ 3;
        if (v > sv) { if (slice != undefined) sc = append(sc, slice); slice = b; sv = v; } else sc = append(sc, b);
    }
    if (slice == undefined) throw regenError("coupon: the socket slice is empty");
    if (size(sc) > 0) opDeleteBodies(context, id + "dsc", { "entities" : qUnion(sc) });
    out = out ~ "socket slice " ~ r1(sv) ~ " mm3; ";
    stage(context, "coupon: clearance ladder");
    var gauges = [];  var gnames = [];
    const t0 = -60.0;
    for (var k = 0; k < 6; k += 1)
    {
        const isP = k < 3;  const c = isP ? LADDER_P[k] : LADDER_B[k - 3];
        const w = isP ? (XD[1] - XD[0]) + 2 * (XCLR - c) : (BANDS13[0][3] - BANDS13[0][2]) - 2 * c;
        const h = (XZ[1] - XZ[0]) + 2 * (XCLR - (isP ? c : XCLR));
        const r = isP ? w / 2 : min(XA, w / 2 - 0.1);
        const ta = t0 - k * (GAUGE_L + 6.0);
        const gid = id + ("g" ~ k);
        const dc = isP ? (XD[0] + XD[1]) / 2 : (BANDS13[0][2] + BANDS13[0][3]) / 2;
        rrLoft(context, gid, [{ "c" : Q(dc, ta, XZC), "n" : dirT(), "w" : w, "h" : h, "r" : r, "x" : dirD() }, { "c" : Q(dc, ta + GAUGE_L, XZC), "n" : dirT(), "w" : w, "h" : h, "r" : r, "x" : dirD() }], false, false);
        const g = qUnion(evaluateQuery(context, solids(context, gid)));        // the gauge body itself (the engraving's tools are made under another id)
        const lbl = (isP ? "P" : "B") ~ toString(c);
        if (engr) engrave(context, gid + "e", g, Q(dc, ta, XZC), dirD(), -dirT(), lbl, 4.0, 0.4);
        opTransform(context, gid + "sh", { "bodies" : g, "transform" : shearS() });
        gauges = append(gauges, g);  gnames = append(gnames, "GBG-SP-CPN-G-" ~ lbl ~ "-r5c coupon gauge (" ~ (isP ? "plug clearance " : "band clearance ") ~ c ~ " per side)");
        out = out ~ lbl ~ " w " ~ r1(w) ~ "; ";
    }
    if (engr)
    {
        engrave(context, id + "ep", plugEnd, QS(XD[0], -12.0, 236.0), dirT(), -dirD(), "CPN-P r5c", 3.0, 0.4);
        engrave(context, id + "ew", slice, QS(11.0, -3.0, COUPON_W[4]), dirT(), vector(0, 0, -1), "CPN-W r5c", 4.0, 0.4);
    }
    name(context, plugEnd, "GBG-SP-CPN-P-r5c coupon plug end");
    name(context, slice, "GBG-SP-CPN-W-r5c coupon socket slice");
    name(context, car.button, "GBG-SP-BT-r5c button (coupon)");  name(context, car.sleeve, "GBG-SP-TS-r5c tell sleeve (orange) (coupon)");
    name(context, car.rod, "GBG-SP-RD-r5c release shaft (coupon)");  name(context, car.arm, "GBG-SP-RA-r5c release arm (coupon)");
    name(context, car.ctch, "GBG-SP-CT-r5c catch (coupon)");  name(context, car.nose, "GBG-SP-RK-r5c rear key plug (coupon)");
    const sp = ["catch", "return 1", "return 2"];
    for (var i = 0; i < 3; i += 1) name(context, car.springs[i], "GBG-SP-SP-r5c spring OD 6 x 0.6 x 16 (" ~ sp[i] ~ ", coupon, bought)");
    for (var k = 0; k < 6; k += 1) name(context, gauges[k], gnames[k]);
    paint(context, qUnion([car.button, car.sleeve]), color(1.0, 0.42, 0.16));
    paint(context, qUnion(concatenateArrays([[plugEnd, slice, car.rod, car.arm, car.ctch, car.nose], gauges])), color(0.70, 0.76, 0.84));
    const all = qUnion(concatenateArrays([[plugEnd, slice, car.button, car.sleeve, car.rod, car.arm, car.ctch, car.nose], car.springs, gauges]));
    opTransform(context, id + "mv", { "bodies" : all, "transform" : transform(vector(COUPON_SHIFT[0], COUPON_SHIFT[1], COUPON_SHIFT[2]) * millimeter) });
    return out ~ "moved +" ~ COUPON_SHIFT[0] ~ " in x";
}
// lane 17 (reviewer finding 3): clearance of the LEFT kit to the left arm rest over the connect motion, every carrier (S/L x LO/HI)
// x depth D0-D3 x tilt 0/+-8/+-15 x pad screw up/low (foam 20 + cover). The arm rest is copied once per pose with the INVERSE
// pose (the kit stays put), so each body is measured with evDistance against ARP pose copies. Poses: straight push sh 60..12 at
// PHI0, push + rotate to (PHI_ROT, 0), pure rotation to 0 (1 deg steps). Per setting: seated min, min over the motion, and whether
// the gap is >= 12 at some pose and < 12 later (closing through 12), and < 5 later (closing through 5); the worst body is named.
function armPoses() returns array
{
    var out = [];
    for (var sh = 60.0; sh > S_CAM + 0.01; sh -= 12.0) out = append(out, [PHI0, sh]);
    for (var k = 0; k <= 6; k += 1) out = append(out, [PHI0 + (PHI_ROT - PHI0) * k / 6, S_CAM * (1 - k / 6)]);
    for (var k = 1; k <= 9; k += 1) out = append(out, [PHI_ROT * (1 - k / 9), 0.0]);
    return out;
}
function armRestCheck(context is Context, id is Id, s is number, drop0 is number, zs0 is number) returns string
{
    stage(context, "arm-rest check: find the arm rest");
    var ar = undefined;
    for (var b in evaluateQuery(context, qBodyType(qEverything(EntityType.BODY), BodyType.SOLID)))
    {
        // the arm rest of side s by its box (left: x 60..165, z 0..198; right: mirrored; part names are not visible to the feature)
        var ok = false;
        try silent { const bb = evBox3d(context, { "topology" : b });  const lo = bb.minCorner / millimeter;  const hi = bb.maxCorner / millimeter;
                     const x0 = s > 0 ? lo[0] : -hi[0];  const x1 = s > 0 ? hi[0] : -lo[0];
                     ok = x0 > 50 && x0 < 70 && x1 > 160 && x1 < 170 && lo[2] < 5 && hi[2] > 190 && hi[2] < 205; }
        if (ok) ar = b;
    }
    if (ar == undefined) throw regenError("arm-rest check: " ~ (s > 0 ? "left" : "right") ~ "_arm_rest not found");
    if (s < 0) { ar = copyOf(context, id + "arm", ar);  opTransform(context, id + "armx", { "bodies" : ar, "transform" : mirX() }); }
    const poses = armPoses();
    var arp = [];
    for (var i = 0; i < size(poses); i += 1)
    {
        stage(context, "arm-rest check: pose copy " ~ i);
        const cp = copyOf(context, id + ("arp" ~ i), ar);
        const T = poseT(poses[i][0], poses[i][1]);
        opTransform(context, id + ("arpt" ~ i), { "bodies" : cp, "transform" : inverse(T) });
        arp = append(arp, cp);
    }
    // min distance of `bodies` to the arm rest at each pose -> [d per pose], worst body index per pose
    const prof = function(bodies is array) returns map
    {
        var d = [];  var wb = [];
        for (var i = 0; i < size(arp); i += 1)
        {
            var m = 1e9;  var w = -1;
            for (var j = 0; j < size(bodies); j += 1)
            {
                const v = evDistance(context, { "side0" : arp[i], "side1" : bodies[j] }).distance / millimeter;
                if (v < m) { m = v;  w = j; }
            }
            d = append(d, m);  wb = append(wb, w);
        }
        return { "d" : d, "w" : wb };
    };
    const verdict = function(d is array) returns map
    {
        var mx = 0;  var c12 = false;  var c5 = false;  var mn = 1e9;
        for (var i = 0; i < size(d); i += 1)
        {
            if (i >= 5) { if (mx >= 12 && d[i] < 12) c12 = true;  if (mx >= 5 && d[i] < 5) c5 = true; }   // the turn starts at pose 5 (end of the straight push)
            mx = max(mx, d[i]);  mn = min(mn, d[i]);
        }
        var push = 1e9;  for (var i = 0; i < 5; i += 1) push = min(push, d[i]);
        return { "t" : "seat " ~ f2(d[size(d) - 1]) ~ " min " ~ f2(mn) ~ " push " ~ f2(push) ~ (c12 ? " CLOSES12" : "") ~ (c5 ? " CLOSES5" : ""), "c" : c12 || c5 };
    };
    var out = "";  var worst = 1e9;  var nBad = 0;  var n = 0;
    var wing = findWing(context, s);
    if (s < 0) { wing = copyOf(context, id + "wm", wing);  opTransform(context, id + "wmx", { "bodies" : wing, "transform" : mirX() }); }
    for (var drop in [drop0]) for (var zs in [zs0])
    {
        const code = sideL(s) ~ "-" ~ armCode(drop) ~ "-" ~ flipCode(zs);
        const cid = id + ("c" ~ armCode(drop) ~ flipCode(zs));   // no "-" in an Id
        stage(context, "arm-rest check " ~ code);
        const car = buildCarrierX(context, cid + "car", wing, drop, zs, false);
        opDeleteBodies(context, cid + "dx", { "entities" : qUnion(concatenateArrays([[car.button, car.sleeve, car.rod, car.arm, car.ctch, car.nose], car.springs, car.screws, car.nuts, car.caps])) });
        const pc = prof([car.carrier]);
        const vc = verdict(pc.d);
        if (pc.d[size(pc.d) - 1] < 12 || vc.c) nBad += 1;
        out = out ~ code ~ " carrier: " ~ vc.t ~ "; ";
        worst = min(worst, pc.d[size(pc.d) - 1]);
        for (var po in [PAD_OFF, -PAD_OFF]) for (var xs in DEPTHS) for (var deg in [0, 8, -8, 15, -15])
        {
            const sid = cid + ("s" ~ n);  n += 1;
            const zc = car.zp + po;
            const dp = buildDepth(context, sid + "dep", car.zp, car.xe, deg, xs);
            const pad = buildPadShell(context, sid + "pad", xs, zc);
            const ring = buildClipRing(context, sid + "ring", xs, zc);
            const soft = buildCushion(context, sid + "cush", xs, zc, 20);
            if (deg != 0) opTransform(context, sid + "prot", { "bodies" : qUnion([pad, ring, soft.foam, soft.cover]), "transform" : padRot(car.zp, deg, xs) });
            const pr = prof([dp, pad, ring, soft.cover]);
            const nm = ["depth", "pad", "ring", "cover"];
            const v = verdict(pr.d);
            const seat = pr.d[size(pr.d) - 1];
            worst = min(worst, seat);
            if (seat < 12 || v.c) nBad += 1;
            out = out ~ code ~ " " ~ (po > 0 ? "up" : "lo") ~ " " ~ depthCode(xs) ~ " " ~ deg ~ ": " ~ v.t ~ " (" ~ nm[pr.w[size(pr.w) - 1]] ~ "); ";
            opDeleteBodies(context, sid + "del", { "entities" : qUnion([dp, pad, ring, soft.foam, soft.cover]) });
        }
        opDeleteBodies(context, cid + "dc", { "entities" : qUnion(concatenateArrays([[car.carrier], car.carbon])) });
    }
    opDeleteBodies(context, id + "darp", { "entities" : qUnion(arp) });
    if (s < 0) opDeleteBodies(context, id + "dwm", { "entities" : qUnion([wing, ar]) });
    return "ARMREST " ~ sideL(s) ~ "-" ~ armCode(drop0) ~ "-" ~ flipCode(zs0) ~ ": 1 carrier + " ~ n ~ " pad settings, " ~ nBad ~ " below 12 seated or closing; worst seated " ~ f2(worst) ~ " -- " ~ out;
}
// F8: every setting of one side (2 arms x LO/HI x 2 pad screw x `depths` x 5 tilts) against itself and the real chair
function checkAllX(context is Context, id is Id, definition is map, s is number, depths is array) returns string
{
    var out = "";  var nBad = 0;  var maxX = 0;  var n = 0;
    const others = evaluateQuery(context, qBodyType(qEverything(EntityType.BODY), BodyType.SOLID));
    for (var drop in DROPS) for (var zs in [1, -1]) for (var po in [PAD_OFF, -PAD_OFF]) for (var xs in depths) for (var deg in [0, 8, -8, 15, -15])
    {
        const sid = id + ("chk" ~ n);  n += 1;
        var msg = "";
        startFeature(context, sid, definition);
        try
        {
            const r = buildSideX(context, sid + "k", { "s" : s, "drop" : drop, "zs" : zs, "padOff" : po, "deg" : deg, "xs" : xs, "foam" : 30, "cushion" : true, "carbon" : false, "engrave" : false });
            const kit = concatenateArrays([[r.carrier, r.button, r.sleeve, r.rod, r.ctch, r.depth, r.pad, r.ring, r.foam, r.cover], r.springs, r.screws]);
            const names = ["carrier", "button", "sleeve", "rod", "ctch", "depth", "pad", "ring", "foam", "cover", "spring c", "spring r1", "spring r2", "screw 1", "screw 2"];
            for (var b in kit) maxX = max(maxX, abs(s > 0 ? evBox3d(context, { "topology" : b }).maxCorner[0] / millimeter : evBox3d(context, { "topology" : b }).minCorner[0] / millimeter));
            msg = clashes(context, sid + "cl", names, kit, others, n <= 1);
            opTransform(context, sid + "press", { "bodies" : r.button, "transform" : transform(vector(-s, 0, 0) * TRAVEL * millimeter) });
            for (var cc in evCollision(context, { "tools" : r.button, "targets" : qUnion(others) })) if (cc["type"] == ClashType.INTERFERE) { msg = msg ~ "PRESSED button x chair, ";  break; }
        }
        catch (e) { msg = "BUILD FAILED " ~ toString(e) ~ " at " ~ stageOf(context); }
        abortFeature(context, sid);
        if (msg != "") { nBad += 1; out = out ~ armCode(drop) ~ "-" ~ flipCode(zs) ~ "-" ~ (po > 0 ? "up" : "lo") ~ "-" ~ depthCode(xs) ~ "-" ~ deg ~ ": " ~ msg ~ "; "; }
    }
    return sideL(s) ~ ": " ~ n ~ " settings, " ~ nBad ~ " with clashes; kit |x| max " ~ r1(maxX) ~ " (arm rest 165)" ~ (out == "" ? "" : " -- " ~ out);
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
        annotation { "Name" : "D3b check: inner face vs the original wing", "Default" : false }
        definition.d3b is boolean;
        annotation { "Name" : "D5/D1/web checks (no D3b/D4)", "Default" : false }
        definition.d5 is boolean;
        annotation { "Name" : "D3c: fill the old W2 holes", "Default" : true }
        definition.w2fill is boolean;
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
            if (definition.stop != XStop.FULL && s < 0) continue;
            const orig = copyOf(context, sid + "orig", wing);   // D1 rounds skip the original edges; checks compare against it
            // D3c (owner 2026-11-22): the old W2 M5 clamp-bolt holes + child-side counterbores filled, the inner face healed across
            if (definition.w2fill)
            {
                try { fillW2(context, sid + "w2", wing, s); }
                catch (e) { throw regenError("W2 fill failed at " ~ stageOf(context) ~ ": " ~ toString(e)); }
            }
            else setVariable(context, "gbgW2info", "D3c W2 fill OFF (WIP, owner wants it filled: see HANDOFF); ");
            var src = wing;
            if (s < 0)
            {
                src = copyOf(context, sid + "src", wing);
                opTransform(context, sid + "srcx", { "bodies" : src, "transform" : mirX() });
            }
            const dbg = definition.stop != XStop.FULL && definition.stop != XStop.LEFTFULL;
            var t = {};
            try { t = wingX(context, sid + "x", src); }
            catch (e) { throw regenError("Side Pad Wing X failed at " ~ stageOf(context) ~ ": " ~ toString(e)); }
            if (s < 0)
            {
                opDeleteBodies(context, sid + "dsrc", { "entities" : src });
                opTransform(context, sid + "tm", { "bodies" : qUnion([t.bulge, t.socket, t.notch, t.inserts, t.cheek]), "transform" : mirX() });
            }
            if (definition.stop == XStop.TOOLS)
            {
                var vol = "";
                for (var b in evaluateQuery(context, qBodyType(t.bulge, BodyType.SOLID))) vol = vol ~ r1(evVolume(context, { "entities" : b }) / millimeter ^ 3) ~ " ";
                name(context, t.bulge, "DEBUG bulge loft");  name(context, t.socket, "DEBUG socket tool");  name(context, t.inserts, "DEBUG inserts");  name(context, t.notch, "DEBUG notch");
                var bd = "";  try silent { bd = getVariable(context, "gbgBulge"); }
                opDeleteBodies(context, sid + "origd", { "entities" : orig });
                reportFeatureInfo(context, id, "DEBUG: bulge loft volumes " ~ vol ~ "; socket bodies " ~ size(evaluateQuery(context, qBodyType(t.socket, BodyType.SOLID))) ~ " | " ~ bd);
                return;
            }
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
                if (k == size(steps) - 1 && !dbg)
                {
                    // the bulge's crossing with the blade where it fades out: one concave edge loop, rounded R BULGE_FIL (smaller with a warning)
                    stage(context, "crossing edges");
                    var cross = [];
                    if (definition.rCross) for (var e in evaluateQuery(context, qIntersection([qOwnedByBody(wq, EntityType.EDGE), qAdjacent(qCreatedBy(sid + "x" + "bl", EntityType.FACE), AdjacencyType.EDGE, EntityType.EDGE)])))
                        if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONCAVE) cross = append(cross, e);
                    stage(context, "crossing dihedrals");
                    cross = realEdges(context, cross, sideL(s) ~ " bulge crossing", s);
                    stage(context, "crossing round");
                    const cr = size(cross) > 0 ? roundEdgesR(context, sid + "bx", cross, sideL(s) ~ " bulge crossing round", s, [BULGE_FIL, 3.0, 2.0, 1.5]) : 0;
                    info = info ~ sideL(s) ~ ": bulge crossing " ~ size(cross) ~ " edges R" ~ cr ~ "; ";
                }
            }
            if (dbg)
            {
                for (var k = nSteps; k < size(steps); k += 1) opDeleteBodies(context, sid + ("dleft" ~ k), { "entities" : steps[k][1] });
                opDeleteBodies(context, sid + "origd", { "entities" : orig });
                reportFeatureInfo(context, id, "DEBUG stopped after " ~ steps[nSteps - 1][0] ~ ": wing volume " ~ r1(evVolume(context, { "entities" : wq }) / millimeter ^ 3));
                return;
            }
            stage(context, "pin holes " ~ sideL(s));
            {
                var perr = "";
                try { pinHoles(context, sid + "pin", wq, s); } catch (e) { perr = toString(e); }
                if (perr != "") throw regenError("Side Pad Wing X: pin holes failed: " ~ perr);
            }
            stage(context, "post " ~ sideL(s));
            try
            {
                const w2 = [wq];
                // rolled lip on the mouth
                stage(context, "lip edges");
                // the lip itself is geometry (socket loft); what is left at the mouth: seams (< 10 deg) recorded, real edges rounded
                const lip0 = definition.rLip ? lipEdges(context, w2[0], s) : [];
                stage(context, "lip dihedrals");
                const lip = realEdges(context, lip0, sideL(s) ~ " mouth", s);
                stage(context, "lip round");
                const lr = size(lip) > 0 ? roundEdgesR(context, sid + "lipe", lip, sideL(s) ~ " mouth edges round", s, [LIP_R, 2.5, 2.0, 1.5]) : 0;
                const lr2 = lr;
                stage(context, "pin hole edges");
                const pe = pinEdges(context, w2[0], s);
                const pe2 = realEdges(context, pe, sideL(s) ~ " pin hole entries", s);
                const pr = size(pe2) > 0 ? roundEdgesR(context, sid + "pine", pe2, sideL(s) ~ " pin hole edges (socket side)", s, [1.5]) : 0;

                info = info ~ sideL(s) ~ ": pin hole edges R" ~ pr ~ "; ";
                // D1: every remaining edge >= 10 deg in the change zone (teeth, bosses, catch notch, socket corners) rounded R1.5+
                stage(context, "D1 rounds");
                // lane 16: roundEdgesR's per-edge fallback skipped every edge whose query had gone stale after an earlier fillet
                // (52 of 63 on the r5c wing, the side-tooth fronts among them) and still reported success. Now: repeat the pass
                // on a FRESH edge list until none is left, then re-check; anything still sharp is a WARNING with its location.
                var sh = sharpEdges(context, w2[0], orig, s);
                const nCav = size(sh.edges) - size(convexOnly(context, sh.edges));
                sh.edges = convexOnly(context, sh.edges);       // lane 16: convex only (the finger hazard); concave fillets added wing material into the plug's tooth recesses
                const n0 = size(sh.edges);  var d1r = 99;  var pass = 0;
                var todo = d1Todo(context, sh.edges, s);
                while (size(todo) > 0 && pass < 6)
                {
                    const rr = roundEdgesR(context, sid + ("d1r" ~ pass), todo, sideL(s) ~ " D1 rounds pass " ~ (pass + 1), s, [2.0, 1.5]);
                    if (rr > 0) d1r = min(d1r, rr);
                    sh = sharpEdges(context, w2[0], orig, s);
                    sh.edges = convexOnly(context, sh.edges);   // later passes + the re-check: CONVEX edges only (the finger hazard); a
                    todo = d1Todo(context, sh.edges, s);         // concave fillet adds wing material into the plug's recesses (1.0 mm3 at the taller teeth)
                    pass += 1;
                }
                if (size(sh.edges) > 0)
                {
                    var where = "";  var k = 0;
                    for (var e in sh.edges) { k += 1;  if (k > 12) break;  const q = sP(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin, s);  where = where ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " " ~ round(edgeDihedral(context, e)) ~ " deg)"; }
                    warn(context, sideL(s) ~ " D1: " ~ size(sh.edges) ~ " edges >= 10 deg still SHARP after " ~ pass ~ " round passes:" ~ where);
                }
                info = info ~ sideL(s) ~ ": D1 rounds " ~ n0 ~ " edges in " ~ pass ~ " passes, R" ~ (d1r == 99 ? 0 : d1r) ~ "+, " ~ size(sh.edges) ~ " left sharp, " ~ nCav ~ " concave edges not rounded (" ~ sh.csk ~ " countersink edges left for the DIN 7991 head/cap); ";
                if (definition.d3b || definition.d5)
                {
                    stage(context, "checks");
                    if (definition.d3b)
                    {
                        info = info ~ sideL(s) ~ " D3b inner face vs original: " ~ faceDeviation(context, orig, w2[0], s, "inner") ~ "; ";
                        info = info ~ sideL(s) ~ " D4 rest of the wing vs original: " ~ faceDeviation(context, orig, w2[0], s, "rest") ~ "; ";
                    }
                    info = info ~ sideL(s) ~ " D1 audit: " ~ sharpAudit(context, w2[0], orig, s) ~ "; ";
                    info = info ~ sideL(s) ~ " D5 walls: " ~ socketWalls(context, w2[0], s, sid) ~ "; ";
                    info = info ~ sideL(s) ~ " " ~ webChecks(context, w2[0], orig, s) ~ "; ";
                    info = info ~ sideL(s) ~ " " ~ printAudit(context, w2[0], orig, s) ~ " ";
                    info = info ~ sideL(s) ~ " " ~ fitReport(context, w2[0], s) ~ " ";
                    info = info ~ sideL(s) ~ " " ~ w2Fair(context, w2[0], s) ~ "; ";
                    const wb = evBox3d(context, { "topology" : w2[0] });
                    info = info ~ sideL(s) ~ " wing |x| max " ~ r1(max(abs(wb.minCorner[0]), abs(wb.maxCorner[0])) / millimeter) ~ "; ";
                }
                opDeleteBodies(context, sid + "origd", { "entities" : orig });
                stage(context, "name");
                name(context, w2[0], (s > 0 ? "left_wing" : "right_wing") ~ " (reprint GBG-SP-WG-" ~ sideL(s) ~ "-r5c)");
                info = info ~ sideL(s) ~ ": lip = loft R" ~ LIP_R ~ "; mouth edges " ~ size(lip0) ~ " (" ~ size(lip) ~ " real, R" ~ lr2 ~ "); ";
            }
            catch (e) { throw regenError("Side Pad Wing X post-processing failed at " ~ stageOf(context) ~ ": " ~ toString(e)); }
        }
        var msg = "";
        try silent { msg = getVariable(context, "gbgSkipped"); }
        var w2i = "";  try silent { w2i = getVariable(context, "gbgW2info"); }
        info = w2i ~ info;
        if (msg != "") reportFeatureWarning(context, id, "Finish skipped: " ~ msg ~ " |INFO| " ~ info);
        else
        {
            var sm = "";  try silent { sm = getVariable(context, "gbgSeams"); }
            var so = "";  try silent { so = getVariable(context, "gbgLip") ~ " | " ~ getVariable(context, "gbgSocket"); }
            reportFeatureInfo(context, id, info ~ " | " ~ sm ~ " | " ~ so);
        }
    }, { "dropSupports" : true, "stop" : XStop.FULL, "rCross" : true, "rLip" : true, "d3b" : false, "d5" : false, "w2fill" : true });


function dropOf(a is SidePadArm) returns number { return a == SidePadArm.SHORT ? DROPS[0] : DROPS[1]; }
function zsOf(k is SidePadKit) returns number { return k == SidePadKit.LOW ? 1 : -1; }
function offOf(p is SidePadPadPos) returns number { return p == SidePadPadPos.UPPER ? PAD_OFF : -PAD_OFF; }
export enum SidePadDepth { annotation { "Name" : "D0 (pad back x 104)" } D0, annotation { "Name" : "D1 (x 92)" } D1, annotation { "Name" : "D2 (x 80)" } D2, annotation { "Name" : "D3 (x 68)" } D3 }
function xsOf(d is SidePadDepth) returns number { return d == SidePadDepth.D0 ? DEPTHS[0] : (d == SidePadDepth.D1 ? DEPTHS[1] : (d == SidePadDepth.D2 ? DEPTHS[2] : DEPTHS[3])); }
export enum XCheck { annotation { "Name" : "Off" } OFF,
    annotation { "Name" : "Left, D0 + D1 (80 settings)" } L01, annotation { "Name" : "Left, D2 + D3 (80 settings)" } L23,
    annotation { "Name" : "Right, D0 + D1 (80 settings)" } R01, annotation { "Name" : "Right, D2 + D3 (80 settings)" } R23,
    annotation { "Name" : "Carrier set, left: the 4 carriers S/L x LO/HI + carbon pins (builds only those)" } CAR_L,
    annotation { "Name" : "Carrier set, right: the 4 carriers S/L x LO/HI + carbon pins (builds only those)" } CAR_R,
    annotation { "Name" : "Test coupon (F3): socket slice + plug end + clearance ladder (builds only those)" } COUPON,
    annotation { "Name" : "Arm-rest clearance, ONE carrier (below) x D0-D3 x 5 tilts x 2 pad screws over the connect motion (builds nothing)" } ARMREST }
// lane 18: the arm-rest check runs one carrier at a time (the 4-carrier run did not finish in 25 min); right = the mirrored right wing
// and the mirrored right arm rest, in the left frame
export enum XArmCar { annotation { "Name" : "L-S-LO" } LSLO, annotation { "Name" : "L-S-HI" } LSHI, annotation { "Name" : "L-L-LO" } LLLO, annotation { "Name" : "L-L-HI" } LLHI,
    annotation { "Name" : "R-S-LO" } RSLO, annotation { "Name" : "R-S-HI" } RSHI, annotation { "Name" : "R-L-LO" } RLLO, annotation { "Name" : "R-L-HI" } RLHI }
export enum XPins { annotation { "Name" : "Static pins fitted (M5 x 20 + nuts)" } PINS, annotation { "Name" : "Pins not used: flush caps fitted" } CAPS }

// lane 17: D1 re-check on the KIT bodies (lane 16 found the rounds routine's per-edge fallback skipping stale edges while it
// still reported "all >= R1.5"; nothing re-checked the kit). Per body: (a) convex (or variable) B-rep edges with dihedral >= 10 deg
// = no round at all; (b) convex faces with a curvature radius < 1.45 mm = a round below R1.5. Each hit: world point (mm), outward
// normal (edge: the mean of its two faces' normals), size (edge length / face area). Counts go into the info; the list goes into
// the variable gbgKitSharp and, with KIT_AUDIT_RPT (scratch only), into report parts.
const KIT_AUDIT = true;  const KIT_AUDIT_RPT = false;  const KIT_CONTROL = false;   // KIT_CONTROL (scratch only): leave one collar edge unrounded -> the re-check must list it
function nrm(context is Context, f is Query, p is Vector) returns Vector
{
    const d = evDistance(context, { "side0" : f, "side1" : p });
    return evFaceTangentPlane(context, { "face" : f, "parameter" : d.sides[0].parameter }).normal;
}
function f2(x is number) returns number { return roundToPrecision(x, 2); }
function kitSharp(context is Context, body is Query, tag is string) returns map
{
    var ne = 0;  var nf = 0;  var lst = "";  var len = 0;
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        var cv = EdgeConvexityType.CONVEX;  try silent { cv = evEdgeConvexity(context, { "edge" : e }); }
        if (cv == EdgeConvexityType.CONCAVE || cv == EdgeConvexityType.SMOOTH) continue;
        var a = 0;  try silent { a = edgeDihedral(context, e); }
        if (a < 10) continue;
        var tl = undefined;  try silent { tl = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }); }
        if (tl == undefined) continue;
        const fs = evaluateQuery(context, qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE));
        var n = vector(0, 0, 0);  try silent { for (var f in fs) n = n + nrm(context, f, tl.origin); }
        if (norm(n) > 1e-9) n = normalize(n);
        const L = evLength(context, { "entities" : e }) / millimeter;
        const o = tl.origin / millimeter;
        ne += 1;  len += L;
        lst = lst ~ tag ~ " E " ~ r1(o[0]) ~ " " ~ r1(o[1]) ~ " " ~ r1(o[2]) ~ " " ~ f2(n[0]) ~ " " ~ f2(n[1]) ~ " " ~ f2(n[2]) ~ " " ~ round(a) ~ " " ~ r1(L) ~ (cv == EdgeConvexityType.VARIABLE ? " var" : "") ~ ";";
    }
    for (var f in evaluateQuery(context, qOwnedByBody(body, EntityType.FACE)))
    {
        var sd = undefined;  try silent { sd = evSurfaceDefinition(context, { "face" : f }); }
        if (sd is Plane) continue;
        var rMin = 99;  var at = undefined;  var nn = undefined;
        for (var uv in [vector(0.5, 0.5), vector(0.25, 0.5), vector(0.75, 0.5), vector(0.5, 0.25), vector(0.5, 0.75)])
        {
            try silent
            {
                const c = evFaceCurvature(context, { "face" : f, "parameter" : uv });
                const k = max(abs(c.minCurvature * millimeter), abs(c.maxCurvature * millimeter));
                if (k < 1 / 1.45) continue;
                const tp = evFaceTangentPlane(context, { "face" : f, "parameter" : uv });
                const dirK = abs(c.maxCurvature * millimeter) >= abs(c.minCurvature * millimeter) ? c.maxDirection : c.minDirection;
                // convex: a point on the tangent plane, a little along the most-curved direction, is outside the body
                const q = tp.origin + dirK * (0.4 / k) * millimeter;
                if (evDistance(context, { "side0" : body, "side1" : q }).distance > 0.002 * millimeter && 1 / k < rMin) { rMin = 1 / k;  at = tp.origin / millimeter;  nn = tp.normal; }
            }
        }
        if (at == undefined) continue;
        nf += 1;
        lst = lst ~ tag ~ " F " ~ r1(at[0]) ~ " " ~ r1(at[1]) ~ " " ~ r1(at[2]) ~ " " ~ f2(nn[0]) ~ " " ~ f2(nn[1]) ~ " " ~ f2(nn[2]) ~ " R" ~ f2(rMin) ~ " " ~ r1(evArea(context, { "entities" : f }) / millimeter ^ 2) ~ ";";
    }
    return { "ne" : ne, "nf" : nf, "len" : len, "lst" : lst };
}
function kitAudit(context is Context, bodies is array, tags is array) returns string
{
    var sum = "";  var all = "";
    for (var i = 0; i < size(bodies); i += 1)
    {
        if (size(evaluateQuery(context, bodies[i])) == 0) continue;
        const r = kitSharp(context, bodies[i], tags[i]);
        sum = sum ~ tags[i] ~ " " ~ r.ne ~ "e/" ~ r1(r.len) ~ "mm+" ~ r.nf ~ "f ";
        all = all ~ r.lst;
    }
    var pv = "";  try silent { pv = getVariable(context, "gbgKitSharp"); }
    setVariable(context, "gbgKitSharp", pv ~ all);
    return "kit D1 re-check (convex edges >= 10 deg / rounds < R1.45): " ~ sum;
}

// report text also into tiny marker part names far from the chair (readable from the parts list)
function reportParts(context is Context, id is Id, rep is string)
{
    const ch = splitIntoCharacters(rep);
    var k = 0;  var i = 0;
    while (i < size(ch))
    {
        var piece = "";
        for (var j = i; j < min(i + 200, size(ch)); j += 1) piece = piece ~ ch[j];
        fCuboid(context, id + ("rp" ~ k), { "corner1" : v3(2000 + 2 * k, 2000, 0), "corner2" : v3(2001 + 2 * k, 2001, 1) });
        name(context, qCreatedBy(id + ("rp" ~ k), EntityType.BODY), "RPT" ~ (k < 10 ? "0" : "") ~ k ~ " " ~ piece);
        i += 200;  k += 1;
    }
}

annotation { "Feature Type Name" : "GbG Side Pad X kit (r5c)", "Feature Type Description" : "Round 5c kit for mount X: carrier (plug + collar + pod + r5b arm + tenon), r5b button + tell sleeve, rod, catch, springs, static pins / caps, depth piece D0-D3 with tilt foot, pad, clip ring, reference foam + cover. Needs 'GbG Side Pad Wing X (chair)' before it." }
export const gbgSidePadX = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Side", "Default" : SidePadSide.BOTH }
        definition.side is SidePadSide;
        annotation { "Name" : "Left: arm", "Default" : SidePadArm.LONG }
        definition.arm is SidePadArm;
        annotation { "Name" : "Left: LOW / HIGH" }
        definition.kit is SidePadKit;
        annotation { "Name" : "Left: pad position", "Default" : SidePadPadPos.LOWER }
        definition.padPos is SidePadPadPos;
        annotation { "Name" : "Left: depth" }
        definition.depth is SidePadDepth;
        annotation { "Name" : "Left: tilt" }
        definition.tilt is SidePadTilt;
        annotation { "Name" : "Right: arm" }
        definition.rArm is SidePadArm;
        annotation { "Name" : "Right: LOW / HIGH", "Default" : SidePadKit.HIGH }
        definition.rKit is SidePadKit;
        annotation { "Name" : "Right: pad position" }
        definition.rPadPos is SidePadPadPos;
        annotation { "Name" : "Right: depth" }
        definition.rDepth is SidePadDepth;
        annotation { "Name" : "Right: tilt" }
        definition.rTilt is SidePadTilt;
        annotation { "Name" : "Static pins" }
        definition.pins is XPins;
        annotation { "Name" : "Foam (reference cushion)", "Default" : SidePadFoam.F20 }
        definition.foam is SidePadFoam;
        annotation { "Name" : "Show foam + cover (reference, not printed)", "Default" : true }
        definition.cushion is boolean;
        annotation { "Name" : "Show carbon pins", "Default" : true }
        definition.carbon is boolean;
        annotation { "Name" : "Engrave part numbers", "Default" : true }
        definition.engrave is boolean;
        annotation { "Name" : "Check every setting against the chair (slow; builds nothing)" }
        definition.checkSet is XCheck;
        if (definition.checkSet == XCheck.ARMREST)
        {
            annotation { "Name" : "Arm-rest check: carrier" }
            definition.arCar is XArmCar;
        }
    }
    {
        setVariable(context, "gbgSkipped", "");
        if (definition.checkSet == XCheck.CAR_L || definition.checkSet == XCheck.CAR_R)
        {
            var rep = "";
            try { rep = buildCarrierSetX(context, id + "set", definition.checkSet == XCheck.CAR_L ? 1 : -1, definition.carbon, definition.engrave); }
            catch (e)
            {
                const em = "Carrier set failed at " ~ stageOf(context) ~ ": " ~ toString(e);
                setVariable(context, "gbgKitErr", em);
                reportFeatureWarning(context, id, em);
                return;
            }
            var msg = "";  try silent { msg = getVariable(context, "gbgSkipped"); }
            if (KIT_AUDIT_RPT) { var ks = "";  try silent { ks = getVariable(context, "gbgKitSharp"); }  reportParts(context, id + "ka", "WARN[" ~ msg ~ "] INFO[" ~ rep ~ "] LIST[" ~ ks ~ "]"); }
            if (msg != "") reportFeatureWarning(context, id, "CARRIER SET: " ~ msg ~ " |INFO| " ~ rep);
            else reportFeatureInfo(context, id, "CARRIER SET: " ~ rep);
            return;
        }
        if (definition.checkSet == XCheck.COUPON)
        {
            var rep = "";
            try { rep = buildCouponX(context, id + "cpn", definition.engrave); }
            catch (e)
            {
                const em = "Coupon failed at " ~ stageOf(context) ~ ": " ~ toString(e);
                setVariable(context, "gbgKitErr", em);
                reportFeatureWarning(context, id, em);
                return;
            }
            var msg = "";  try silent { msg = getVariable(context, "gbgSkipped"); }
            if (KIT_AUDIT_RPT) reportParts(context, id + "ka", "WARN[" ~ msg ~ "] INFO[" ~ rep ~ "]");
            if (msg != "") reportFeatureWarning(context, id, "COUPON: " ~ msg ~ " |INFO| " ~ rep);
            else reportFeatureInfo(context, id, "COUPON: " ~ rep);
            return;
        }
        if (definition.checkSet == XCheck.ARMREST)
        {
            var rep = "";
            const ac = definition.arCar;
            const acS = (ac == XArmCar.LSLO || ac == XArmCar.LSHI || ac == XArmCar.LLLO || ac == XArmCar.LLHI) ? 1 : -1;
            const acD = (ac == XArmCar.LSLO || ac == XArmCar.LSHI || ac == XArmCar.RSLO || ac == XArmCar.RSHI) ? DROPS[0] : DROPS[1];
            const acZ = (ac == XArmCar.LSLO || ac == XArmCar.LLLO || ac == XArmCar.RSLO || ac == XArmCar.RLLO) ? 1 : -1;
            try { rep = armRestCheck(context, id + "arc", acS, acD, acZ); }
            catch (e) { rep = "ARMREST failed at " ~ stageOf(context) ~ ": " ~ toString(e); }
            reportFeatureInfo(context, id, rep);
            reportParts(context, id + "rp", rep);
            return;
        }
        if (definition.checkSet != XCheck.OFF)
        {
            const c = definition.checkSet;
            const s = (c == XCheck.L01 || c == XCheck.L23) ? 1 : -1;
            const ds = (c == XCheck.L01 || c == XCheck.R01) ? [DEPTHS[0], DEPTHS[1]] : [DEPTHS[2], DEPTHS[3]];
            const rep = "CHECK " ~ checkAllX(context, id, definition, s, ds);
            reportFeatureInfo(context, id, rep);
            reportParts(context, id, rep);
            return;
        }
        const foam = foamMM(definition.foam);
        var info = "";
        for (var s in [1, -1])
        {
            if ((s > 0 && definition.side == SidePadSide.RIGHT) || (s < 0 && definition.side == SidePadSide.LEFT)) continue;
            const cfg = s > 0 ? { "drop" : dropOf(definition.arm), "zs" : zsOf(definition.kit), "padOff" : offOf(definition.padPos), "deg" : tiltDeg(definition.tilt), "xs" : xsOf(definition.depth) }
                              : { "drop" : dropOf(definition.rArm), "zs" : zsOf(definition.rKit), "padOff" : offOf(definition.rPadPos), "deg" : tiltDeg(definition.rTilt), "xs" : xsOf(definition.rDepth) };
            var r = {};
            try
            {
                r = buildSideX(context, id + (s > 0 ? "L" : "R"), mergeMaps(cfg, { "s" : s, "foam" : foam, "cushion" : definition.cushion, "carbon" : definition.carbon, "engrave" : definition.engrave }));
                stage(context, "name side");
                nameSideX(context, r, foam);
                if (KIT_AUDIT)
                {
                    stage(context, "kit D1 re-check");
                    const S = sideL(s);
                    info = info ~ S ~ " " ~ kitAudit(context, [r.carrier, r.button, r.sleeve, r.rod, r.arm, r.ctch, r.nose, r.depth, r.pad, r.ring, r.caps[0], r.caps[1]],
                        [S ~ "car", S ~ "btn", S ~ "slv", S ~ "shaft", S ~ "rarm", S ~ "catch", S ~ "key", S ~ "depth", S ~ "pad", S ~ "ring", S ~ "cap222", S ~ "cap266"]) ~ "; ";
                }
                stage(context, "pins / caps");
                const dq = definition.pins == XPins.PINS ? qUnion(r.caps) : qUnion(concatenateArrays([r.screws, r.nuts]));
                if (size(evaluateQuery(context, dq)) > 0) opDeleteBodies(context, id + ("dpc" ~ s), { "entities" : dq });
                else warn(context, "pins / caps to remove not found");
            }
            catch (e)
            {
                const em = "Side pad X failed at " ~ stageOf(context) ~ ": " ~ toString(e);
                setVariable(context, "gbgKitErr", em);
                reportFeatureWarning(context, id, em);
                return;
            }
            var cs = "";  try silent { cs = getVariable(context, "gbgCarrier"); }
            info = info ~ sideL(s) ~ ": pad centre z " ~ r1(r.zc) ~ ", top " ~ r1(r.zc + PAD_H / 2) ~ "; " ~ cs ~ ". ";
        }
        // light clash pass, THIS setting only (owner review 1): every solid pair evCollision flags as INTERFERE gets its
        // intersection volume (copies, deleted) -> variable gbgClash "a X b v mm3 @ x,y,z"
        if (CLASH_REPORT && definition.checkSet == XCheck.OFF)
        {
            stage(context, "clash report");
            var rep = "";
            const bs = evaluateQuery(context, qBodyType(qEverything(EntityType.BODY), BodyType.SOLID));
            var k = 0;
            for (var i = 0; i < size(bs) - 1; i += 1)
            {
                var rest = [];
                for (var j = i + 1; j < size(bs); j += 1) rest = append(rest, bs[j]);
                var seen = {};
                var cs = [];
                try silent { cs = evCollision(context, { "tools" : bs[i], "targets" : qUnion(rest) }); }
                for (var c in cs)
                {
                    if (c["type"] != ClashType.INTERFERE) continue;
                    const tb = c["targetBody"];
                    const key = toString(tb);
                    if (seen[key] != undefined) continue;
                    seen[key] = true;
                    k += 1;
                    const cid = id + ("clash" ~ k);
                    var v = -1;  var at = "";
                    try silent
                    {
                        opPattern(context, cid + "a", { "entities" : bs[i], "transforms" : [identityTransform()], "instanceNames" : ["a"] });
                        opPattern(context, cid + "b", { "entities" : tb, "transforms" : [identityTransform()], "instanceNames" : ["b"] });
                        opBoolean(context, cid + "i", { "tools" : qUnion([qCreatedBy(cid + "a", EntityType.BODY), qCreatedBy(cid + "b", EntityType.BODY)]), "operationType" : BooleanOperationType.INTERSECTION });
                        const rq = qBodyType(qCreatedBy(cid + "a", EntityType.BODY), BodyType.SOLID);
                        v = evVolume(context, { "entities" : rq }) / millimeter ^ 3;
                        const bb = evBox3d(context, { "topology" : rq });
                        const m = (bb.minCorner + bb.maxCorner) / 2 / millimeter;
                        at = r1(m[0]) ~ "," ~ r1(m[1]) ~ "," ~ r1(m[2]) ~ " size " ~ r1((bb.maxCorner[0] - bb.minCorner[0]) / millimeter) ~ "x" ~ r1((bb.maxCorner[1] - bb.minCorner[1]) / millimeter) ~ "x" ~ r1((bb.maxCorner[2] - bb.minCorner[2]) / millimeter);
                    }
                    try silent { opDeleteBodies(context, cid + "d", { "entities" : qUnion([qCreatedBy(cid + "a", EntityType.BODY), qCreatedBy(cid + "b", EntityType.BODY)]) }); }
                    if (v > 0.001 || v < 0)
                        rep = rep ~ getProperty(context, { "entity" : bs[i], "propertyType" : PropertyType.NAME }) ~ " X " ~ getProperty(context, { "entity" : tb, "propertyType" : PropertyType.NAME }) ~ " v " ~ (v < 0 ? "?" : toString(round(v * 1000) / 1000)) ~ " @ " ~ at ~ "; ";
                }
            }
            setVariable(context, "gbgClash", rep == "" ? "none" : rep);
        }
        var msg = "";
        try silent { msg = getVariable(context, "gbgSkipped"); }
        var w2i = "";  try silent { w2i = getVariable(context, "gbgW2info"); }
        info = w2i ~ info;
        var ctl = "";  try silent { ctl = getVariable(context, "gbgCtl"); }
        if (ctl != "") info = info ~ ctl ~ "; ";
        if (KIT_AUDIT_RPT) { var ks = "";  try silent { ks = getVariable(context, "gbgKitSharp"); }  var sk = "";  try silent { sk = getVariable(context, "gbgSkipped"); }  reportParts(context, id + "ka", "WARN[" ~ sk ~ "] INFO[" ~ info ~ "] LIST[" ~ ks ~ "]"); }
        setVariable(context, "gbgKitInfo", "WARN[" ~ msg ~ "] INFO[" ~ info ~ "]");
        if (msg != "") reportFeatureWarning(context, id, "Finish skipped: " ~ msg ~ " |INFO| " ~ info);
        else reportFeatureInfo(context, id, info);
    }, { "side" : SidePadSide.BOTH, "arm" : SidePadArm.LONG, "kit" : SidePadKit.LOW, "padPos" : SidePadPadPos.LOWER, "depth" : SidePadDepth.D0, "tilt" : SidePadTilt.T0,
         "rArm" : SidePadArm.SHORT, "rKit" : SidePadKit.HIGH, "rPadPos" : SidePadPadPos.UPPER, "rDepth" : SidePadDepth.D0, "rTilt" : SidePadTilt.T0, "pins" : XPins.PINS,
         "foam" : SidePadFoam.F20, "cushion" : true, "carbon" : true, "engrave" : true, "checkSet" : XCheck.OFF });
