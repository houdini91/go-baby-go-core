FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
ChairPS::import(path : "eebd18e023b16dae39e5636d", version : "3abc695cef0ad4e9eccca153");   // l61: the wing source = Wing PS (sidepads-r5c-main: V16 Derived + wing base + wing lite)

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
export enum XStop { annotation { "Name" : "Full build" } FULL, annotation { "Name" : "Debug: tools only" } TOOLS, annotation { "Name" : "Debug: stop after the bulge" } BULGE, annotation { "Name" : "Debug: stop after the socket" } SOCKET, annotation { "Name" : "Debug: stop before the rounds" } INSERTS, annotation { "Name" : "Debug: left side only (full, with rounds)" } LEFTFULL }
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
// ---- lane 27 (Concept A E8, lanes 20-26): straight push, ONE bolt square to the socket's parent wall into a pocket in the grown
// parent-side bulge. S frame, latched: bolt t' BOLT[0..1], d' BOLT[2..3] (8.0 past the wall d' 19.85), z BOLT[4..5].
const BOLT = [-2.0, 8.8, 12.9, 27.85, 230.5, 257.5];
const POCKET = [0.2, 0.5, 0.0, 0.25];                            // pocket clearance: front t', rear t', tip d', z (l22/pocket_all.py)
// lane 32 (reviews2 mech-strength finding 4, UP-STOP): tip clearance 0.35 -> 0.0: latched, the bolt's top LANDS on the pocket floor
// (the wing), and the button lands on the bolt foot (tip bar 0.05 over it); the snap hooks get HOOK_FREE above their latched top, so
// a connect no longer slams the pair into the 0.5 hooks and the 4.45 N spring preload sits on the wing, not on the hooks. The hooks
// only retain the pair kit-off (cap then HOOK_FREE + 0.05 proud of the facet).
const GROW_P = 2.82;  const GROW_T = [-3.2, 10.3];  const GROW_Z = [229.25, 258.75];  const GROW_F = [11.0, 25.0, 15.0];  const GROW_D = [20.3, 3.0];   // lane 22 bulge growth over the pocket: plateau + C2 quintic fades (front / rear / z); parent wall only (weight 0 at d' <= 20.3, 1 at 23.3)
const BULGE = 13.5;  const BULGE_Z = [199.0, 338.0];  const BULGE_FT = 33.0;  const BULGE_IN = 0.4;  const BULGE_FIL = 4.0;   // spec starts at z 189.5: below z 199 the wing's inner corner meets the arm rest (no plain blade section to offset)   // l57: l56d bulge 320 / fade 15 DEFERRED (wing frozen = SCRATCH lane39 fs47i build): kept 338 / 33
const BULGE_ST = [199.0, 202.0, 206.0, 210.0, 214.0, 220.0, 225.0, 229.25, 240.0, 248.0, 258.75, 264.0, 270.0, 275.0, 285.0, 298.0, 308.0, 318.0, 324.0, 338.0];   // l57: l56d 320 stations deferred (wing frozen)
const LIP_R = 3.0;
const SOCK_T0 = -30.0;  const ROOF_T0 = 6.0;  const ROOF_RAMP = 3.0;  const ROOF_RR = 2.0;  const ROOF_ANG = 46.0;   // socket loft starts in front of the bulged face; teardrop roof ramps up from ROOF_T0 behind the mouth over ROOF_RAMP, ridge R ROOF_RR
const PIN_L = 22.0;                                             // Ø2 tenon pins (lane 8: 29 -> 22; at 16 into the curved LONG/LOW arm the lower inboard pin broke out of the arm side at x_e + 12.7)
// ---------------- arm (v1.1 path) ----------------
const TAPER_T = -14.0;  const DC = 9.4;  const YEND = 35.0;  const ARM_HOLD = 8.0;   // lane 17: LOW arms run level for 8 mm before the drop (arm-rest clearance)
const ARM_W = 22.0;  const ARM_H = 31.0;  const ARM_H_END = 30.0;  const ARM_R = 10.5;  const GROW = 3.0;  const ROOT_R = 2.5;  const ARM_ROOT_RS = [6.0, 5.0, 4.0, 3.0, 2.5, 2.0, 1.5];   // lane 47 (#11): LO carriers (the arm leaves the collar bottom): the largest blend that works, R6 first; HI keeps ROOT_R (MCP A: R4+ left 3 sliver edges on the small nose cap)   // arm root round (the 22 x 31 arm leaves 2.5 of nose face on the long arm)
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
const RING = [5.6, 7.6, 2.1];  const BARB = 0.6;  const UNDERCUT = 8.4;  // ring band, snap barb into an undercut to 8.4
// r5c-pad (2026-12-01, padding lane, ring_fit/): BARB 0.4 -> 0.6 (after ~0.2 print rounding per edge a 0.4 barb has no flat retention
// face left and can cam out at ~2-6 N; 0.6 keeps 0.2 flat = self-locking, pull-off then set by the lip: >= 40 N for any grip >= 2 mm,
// ESTIMATE), UNDERCUT 8.0 -> 8.4 (0.2 tip clearance; was 0), barb lead-in 45 deg x BARB_LEAD (was square: jams on the wall edge),
// 2 tool scoops in the ring's inner top edge (RING_SCOOP; release = twist a small flat screwdriver there, walk it round), and every
// band is a TRUE parallel offset of the outline (padOffsetYZ): the old scaled semi-axes left the cover 2.85 at the corners (5 % squeeze,
// no grip; stl_l61 section 2.7-2.9) vs 2.4 on the flats.
const BARB_LEAD = 0.6;  const RING_SCOOP = [2.0, 1.0, 6.0];     // barb lead-in chamfer (45 deg); scoop r, depth into the ring at the wall, length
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
    catch (e) { throw regenError(what ~ ": fillet " ~ r ~ " failed: " ~ toString(e)); }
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
// lane 35: lanes 32/33's detent spheres used fSphere with a Vector centre: fSphere's precondition wants a Query (MCP test: 'Precondition
// failed (definition.center is Query)', 0 bodies), and inside the kit that broke the build at 'latch: tools' ('Execution error', only
// Part 8..15 left). opSphere takes the Vector. The sphere is built AFTER the shear, centred on the sheared point (exact for a detent).
function fSphereS(context is Context, id is Id, c is Vector, r is number)
{
    opSphere(context, id, { "center" : shearS() * (c * millimeter), "radius" : r * millimeter });
    if (size(evaluateQuery(context, qCreatedBy(id, EntityType.BODY))) != 1) throw regenError("Side pad X: detent sphere not built");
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
    // lane 30: lane 29's silent skip replaced by named outcomes. Copy consumed = the target lies wholly inside `other` (nothing to trim:
    // recorded); target consumed = the intersection came out EMPTY (L-HI jog rib, lane 29: the kernel returned an empty intersection
    // of two overlapping solids) -> a named error, never a dead query handed to the next boolean.
    if (size(evaluateQuery(context, qCreatedBy(id + "c", EntityType.BODY))) == 0)
        warn(context, "intersectInto " ~ toString(id) ~ ": the target lies wholly inside the trim body (nothing trimmed)");
    else
        opBoolean(context, id + "b", { "tools" : qCreatedBy(id + "c", EntityType.BODY), "targets" : target, "operationType" : BooleanOperationType.SUBTRACTION });
    if (size(evaluateQuery(context, qBodyType(target, BodyType.SOLID))) == 0) throw regenError("intersectInto " ~ toString(id) ~ ": the intersection is EMPTY");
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
    catch (e) { throw regenError("Side pad: smooth loft failed at " ~ toString(id) ~ " (" ~ size(secs) ~ " sections): " ~ toString(e)); }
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
            const ln = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false });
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
    for (var e in edges) { var l = 0;  try { l = evLength(context, { "entities" : e }) / millimeter; } catch (err) { guardFail(context, "evLength (roundEdges)" ~ " " ~ toString(err), e); }  byLen = append(byLen, { "e" : e, "l" : l }); }
    byLen = sort(byLen, function(a, b) { return b.l - a.l; });
    var sorted = [];
    for (var m in byLen) sorted = append(sorted, m.e);
    for (var e in sorted)
    {
        k += 1;
        if (size(evaluateQuery(context, e)) == 0) continue;            // consumed by a neighbour's round
        const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;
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
//   4 BOLT POCKET (lane 27) in the parent wall, in the bulge grown locally by GROW_P (lane 22).
function ss5(x is number) returns number { const u = min(1, max(0, x)); return u * u * u * (u * (6 * u - 15) + 10); }
function bulgeB(z is number) returns number { return BULGE * ss5((z - BULGE_Z[0]) / 15.0) * ss5((BULGE_Z[1] - z) / BULGE_FT); }
// OUTBOARD ONLY (owner 2026-11-22): weight 0 for d' < 3 (the inner face and the front face inboard of the mouth stay the original
// wing), full outboard of d' 8 and in front of t' 16, faded to 0 by t' 36 on the outer face. The shift is along +d' (a stretch of the
// flat front face, a translation of the outer-front corner and the outer face).
function bulgeW(d is number, t is number) returns number { return ss5((d - 3.0) / 5.0) * ss5((36.0 - t) / 20.0); }
// lane 27: the lane-22 growth over the bolt pocket (l22/bulge_grow.py): GROW_P on the plateau, C2 quintic fades
// lane 37 (owner D-sp-012 'top bump: keep it, longer softer fades'): fades 10 / 12 / 12 -> 11 (front: from the leading face) / 25 (rear)
// / 15 (z); + bulge station z 275 inside the new upper fade (258.75 .. 273.75)
function fade1(x is number, a is number, b is number, fa is number, fb is number) returns number { return x < a ? ss5(1 - (a - x) / fa) : (x > b ? ss5(1 - (x - b) / fb) : 1.0); }
function growG(t is number, z is number) returns number { return GROW_P * fade1(t, GROW_T[0], GROW_T[1], GROW_F[0], GROW_F[1]) * fade1(z, GROW_Z[0], GROW_Z[1], GROW_F[2], GROW_F[2]); }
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
        const e0 = B * bulgeW(clean[i][0], clean[i][1]);
        const e = e0 + growG(clean[i][1], z) * min(1, max(0, (clean[i][0] + e0 - GROW_D[0]) / GROW_D[1]));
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
// socket half-width at t' (seated plug + XCLR; the guide wedges taper it over the last WEDGE_L)
function sockHW(t is number) returns number { return XA + XCLR - WEDGE * ss5((t - (XT_END - WEDGE_L)) / WEDGE_L); }
// rolled lip as geometry (lead decision 2026-11-22): the socket loft's sections are closed splines through LIP_N points of
// the stadium (same arc-length fraction at every station); every point grows outward by lipG(u), u = tf + LIP_R - t, with tf the
// wing's front face t' measured at that point (ray). lipG is a circle R LIP_R that crosses the front face at LIP_ANG to the
// face's plane and runs on straight in front of it, so the lip has no edge to fillet (the crossing angle is measured after).
const LIP_N = 48;  const LIP_ANG = 5.0;  const LIP_TILT = 3.5;   // lip radius per point: the largest of LIP_RS whose crossing sits where the face tilts <= LIP_TILT deg
const LIP_RS = [1.5];   // lane 47 (#9): one constant R1.5 lip all round (was [3.0, 2.5, 2.0, 1.5]). NOTE fs47d-g: this line once swallowed
const LIP_PIN_R = 2.0;   // the LIP_PIN_R declaration into its comment -> undefined -> 'wingX: socket tool: Execution error' (the wing X ERROR)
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
        throw regenError("Side Pad X: bulge loft failed (" ~ size(profs) ~ " stations; regions per station: " ~ rg ~ ") " ~ bd ~ " " ~ toString(e));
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
    // lane 27: bolt pocket in the parent wall (from inside the socket wall to the bolt tip + clearance)
    const pocket = sBox(context, id + "bpk", XD[1] + XCLR - WEDGE - 0.5, BOLT[3] + POCKET[2],   // lane 27: down past the rear guide wedge (the bolt's rear-top corner sat 0.4 inside it: 7.0 mm3)
        BOLT[0] - POCKET[0], BOLT[1] + POCKET[1], BOLT[4] - POCKET[3], BOLT[5] + POCKET[3]);
    // the old cheek (clamp flap, nut pocket, old pocket's outer wall) stands up to 24.6 proud: cut back to the plain blade
    // before the bulge goes on (the bulge refills the blade there)
    return { "bulge" : solids(context, id + "bl"), "socket" : tool, "pocket" : pocket, "cheek" : cheek };
}
// round edges with the largest radius from rs that works: all at once, then edge by edge (longest first); every edge that
// cannot take rs[last] is reported with its S-frame position (never skipped silently). Returns the smallest radius used or 0.
function roundEdgesR(context is Context, id is Id, edges is array, what is string, sx is number, rs is array) returns number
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
        if (size(evaluateQuery(context, e)) == 0) { stale += 1;  continue; }   // lane 16: consumed by an earlier fillet or re-created: counted, re-checked by the caller
        var q = [0, 0, 0];
        try { const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  q = toS(vector(sx * o[0], o[1], o[2])); } catch (err) { guardFail(context, "edge midpoint (roundEdgesR report)" ~ " " ~ toString(err), e); }   // lane 27: diagnostics never fail the build
        var got = 0;
        for (var rr in rs)
            if (got == 0 && attempt(context, id + ("e" ~ k ~ "_" ~ round(rr * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : e, "radius" : rr * millimeter, "tangentPropagation" : true }); }))
                got = rr;
        if (got > 0 && got < rs[0]) { var pv = "";  try silent { pv = getVariable(context, "gbgLowR"); }  setVariable(context, "gbgLowR", pv ~ what ~ " R" ~ got ~ " at d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(m.l) ~ "; "); }   // lane 29
        if (got == 0) { failed += 1;  var dh = -1;  try { dh = edgeDihedral(context, e); } catch (err) { guardFail(context, "dihedral (roundEdgesR report)" ~ " " ~ toString(err), e); }  where = where ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(m.l) ~ " dihedral " ~ r1(dh) ~ ")"; } else minR = min(minR, got);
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
    // lane 27: the bolt pocket (its mouth edges on the parent wall)
    return q[0] > XD[1] && q[1] > BOLT[0] - POCKET[0] - 1.0 && q[1] < BOLT[1] + POCKET[1] + 1.0 && q[2] > BOLT[4] - 1.5 && q[2] < BOLT[5] + 1.5;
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
            else if (q[0] > XD[1] && q[1] > BOLT[0] - 1.5 && q[1] < BOLT[1] + 1.5 && q[2] > BOLT[4] - 1.5 && q[2] < BOLT[5] + 1.5) k = "bolt pocket";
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
    // l58w: pre-filter by distance (lossless: the S-box test below keeps only faces whose sample point lies in d' <= 8 (the wing
    // ends at d' > -18 there), t' -12..12, z 215..275, i.e. within 37 of QS(-5, 0, 245); radius 40)
    const wc = QS(-5.0, 0.0, 245.0);
    for (var f in evaluateQuery(context, qWithinRadius(qOwnedByBody(wing, EntityType.FACE), vector(sx * wc[0], wc[1], wc[2]) * millimeter, 40 * millimeter)))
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
        var tl = undefined;  try silent { tl = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }); }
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
        var tl = undefined;  try silent { tl = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }); }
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
function sharpAudit(context is Context, built is Query, orig is Query, sx is number) returns string
{
    const r = sharpEdges(context, built, orig, sx);
    var where = "";  var n = 0;
    for (var e in r.edges)
    {
        n += 1;
        if (n > 60) break;
        const q = sP(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin, sx);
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
        const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;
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
        const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;
        const q = toS(vector(sx * o[0], o[1], o[2]));
        if (isPinEdge(context, e, sx)) continue;
        if (q[1] < T_FRONT + 3.0 && q[1] > T_FRONT - BULGE - 4.0 && q[0] > XD[0] - 3 && q[0] < XD[1] + 9 && q[2] > 200.5 && q[2] < XZ[1] + 22
            && evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX) out = append(out, e);
    }
    return out;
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
// TRUE inward parallel offset d of padOutlineYZ(zc, 0) (normal of |y/hy|^n + |z/hz|^n = 1); min outline radius 16.05 > 8.4, no cusps
function padOffsetYZ(zc is number, d is number) returns array
{
    var o = [];
    const ym = (PAD_Y0 + PAD_Y1) / 2;  const hy = (PAD_Y1 - PAD_Y0) / 2;  const hz = PAD_H / 2;
    for (var k = 0; k < 72; k += 1)
    {
        const a = 2 * PI * k / 72;
        const c = cos(a * radian);  const s = sin(a * radian);
        const py = hy * sgn(c) * abs(c) ^ (2 / SE_P);  const pz = hz * sgn(s) * abs(s) ^ (2 / SE_P);
        const gy = sgn(py) * abs(py / hy) ^ (SE_P - 1) / hy;  const gz = sgn(pz) * abs(pz / hz) ^ (SE_P - 1) / hz;
        const g = sqrt(gy * gy + gz * gz);
        o = append(o, [ym + py - d * gy / g, zc + pz - d * gz / g]);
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
    yzPrism(context, id + "o", padOffsetYZ(zc, i0), xs - 80, xs + 20);
    yzPrism(context, id + "i", padOffsetYZ(zc, i1), xs - 80, xs + 20);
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
            const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;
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
    const ring = one(context, qUnion([solids(context, id + "b" + "o"), solids(context, id + "s" + "o")]), "clip ring");
    // barb lead-in: 45 deg chamfer on the barb's inner bottom edge loop (the first contact with the groove's inner wall edge)
    const ym = (PAD_Y0 + PAD_Y1) / 2;
    const seed = qClosestTo(qOwnedByBody(ring, EntityType.EDGE), v3(shellXi(ym, xs) + SHELL_T - GROOVE_D + 0.15, ym, zc + PAD_H / 2 - RING[1] - BARB));
    const lead = qTangentConnectedEdges(seed);
    const ls = evaluateQuery(context, lead);
    var len = 0;
    for (var e in ls) len += evLength(context, { "entities" : e }) / millimeter;
    if (size(ls) == 0 || len < 200 || len > 300) throw regenError("clip ring: barb lead-in loop not found (" ~ size(ls) ~ " edges, L " ~ r1(len) ~ ")");
    try { opChamfer(context, id + "lead", { "entities" : lead, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : BARB_LEAD * millimeter }); }
    catch (err) { throw regenError("clip ring: barb lead-in chamfer " ~ BARB_LEAD ~ " failed: " ~ toString(err)); }
    // tool scoops (top and bottom centre: one is always low whatever the flip): a half-cylinder in the ring's inner top edge, axis on
    // the ring / wall line, RING_SCOOP[1] above the back face. Release: tip of a small flat screwdriver in, twist: the ring moves out by
    // BARB, the barb clears the undercut; walk the blade round. No grip edge for a child (flush, no undercut, 1.7 wide).
    for (var sz in [1, -1])
    {
        const zr = zc + sz * (PAD_H / 2 - RING[1]);  const xr = shellXi(ym, xs) + SHELL_T + RING_SCOOP[0] - RING_SCOOP[1];
        cylAx(context, id + ("sc" ~ (sz > 0 ? "t" : "b")), vector(xr, ym - RING_SCOOP[2] / 2, zr), vector(xr, ym + RING_SCOOP[2] / 2, zr), RING_SCOOP[0]);
    }
    opBoolean(context, id + "scc", { "tools" : qUnion([solids(context, id + "sct"), solids(context, id + "scb")]), "targets" : ring, "operationType" : BooleanOperationType.SUBTRACTION });
    return one(context, ring, "clip ring (after lead-in + scoops)");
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
    // hollow it: everything inside the cover that the shell + foam occupy.
    // lane 36 (owner: the foam showed through the cover): the hollow was a SHARP box (outline inset 0, child face at -foam) inside the
    // cover's R10 rim: its corner lay 10.26 from the round's centre (inset 7.5, -foam + 7), past the R10 skin, so the cover was cut
    // open along the whole rim and the foam showed. Now the hollow's child face sits CF_CLR past the foam and its child edges take the
    // round concentric with the cover's (R = rOut - 2.5 = 7.5 at foam 20, centre at inset 7.5, -foam + 7, as the cover's and the foam's): cover wall 2.5
    // all round (= its sides), foam >= CF_CLR (0.5) inside it everywhere (sides 0.5, face 0.5, rim 0.5). The shell seat (inset 0) is unchanged.
    const rOut = min(10.0, foam * 0.8 + 2);  const CF_CLR = 0.5;
    planStrip(context, id + "hs", xs, -foam - CF_CLR, SHELL_T + 2, zc - PAD_H / 2 - 6, zc + PAD_H / 2 + 6);
    yzPrism(context, id + "ho", padOutlineYZ(zc, 0), xs - 80, xs + 20);
    intersectInto(context, id + "h", solids(context, id + "ho"), solids(context, id + "hs"));
    {
        var hrim = [];
        for (var e in evaluateQuery(context, qOwnedByBody(solids(context, id + "ho"), EntityType.EDGE)))
            if (evBox3d(context, { "topology" : e }).maxCorner[0] < (shellXi(10, xs) - foam / 2) * millimeter) hrim = append(hrim, e);
        mustFillet(context, id + "hr", qUnion(hrim), rOut - 2.5, "cover hollow rim round (foam inside the cover)");   // no silent fallback: a failure is an error
    }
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
    // lane 33 (lead decision: STOWAGE): parking pockets for the spare pin caps in the sleeve floor (the face the tenon tip covers,
    // STEP_GAP away: hidden and captive once the kit is assembled). Each = the service seat: a 90 deg cone for the cap's cone + a
    // M5_CLEAR hole for its crush-rib stem (the same press fit as in the carrier). Two pockets at z +-6 (D1-D3); D0's pad nut pockets
    // reach to ~x 114 at z +-7..15, so D0 gets ONE pocket on the axis.
    {
        const xsb = xe - TEN_L - STEP_GAP;
        const zo = xs > 100.0 ? [0.0] : [-6.0, 6.0];
        for (var i = 0; i < size(zo); i += 1)
        {
            fCone(context, K + ("pk" ~ i), { "bottomCenter" : v3(xsb - CSK_H - 0.1, YAX, zp + zo[i]), "topCenter" : v3(xsb + 0.05, YAX, zp + zo[i]), "bottomRadius" : PIN_BR * millimeter, "topRadius" : (PIN_BR + CSK_H + 0.15) * millimeter });   // lane 37: the M3 cap
            cylAx(context, K + ("ph" ~ i), vector(xsb - CSK_H, YAX, zp + zo[i]), vector(xsb - CSK_H - 3.5, YAX, zp + zo[i]), PIN_BR);
        }
    }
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
// Carrier = prismatic plug (17 x 90 stadium, straight push, no turn) with the bolt channel, the bar slot (3 web slots between 2
// fixed ribs) and the button well + collar (plug + 4.5 all round; parent side = ONE facet: the plug face plane d' 19.5 faired into
// the |x| 164.5 face) + r5b arm + tenon; the collar ends at the 5.5 mm NECK in front of the wing. Separate parts (lane 26, two-part
// direct press): BOLT (+ its spring) and BUTTON (cap flush in the facet + skirt + bar of 3 webs + tip bar, 2 snap arms; + its
// spring), the orange TELL strip, 2 x the ONE spring type (STOCK Lee Spring CI 012EG 13 M, music wire OD 5.54 x 0.30 x 44.45, reference), 2 x M3x20 DIN 7991 (lane 37, was M5) + 2 x M3
// nut (reference), 2 x flush cone caps.
const PLUG_T0 = T_FRONT - 8.0;                                         // plug body starts inside the collar
const COL_W = 4.5;  const COL_T0 = T_FRONT - 9.0;               // collar: plug stadium + 4.5, front face 9 in front of the mouth
// lane 47: COL_DL removed (the spline loft carries the collar to the wing outline)
// lane 46: COL_ROLL (lane 37 roll cutters R4.5) removed: the loft carries the roll (COL_DL)
// lane 47 (D-sp-021/022, audit #1 #2 #7 #8): the collar is ONE smooth loft of closed-spline sections (COL_N points of a rounded
// polygon, uniform arc length, every section starting on its parent side at mid-height), so no section seams / facet lines run
// down the collar. Its rear stations COL_OUT_T = the wing's leading-face outline (concepts/S dims.json collar_rear_outline_proposed,
// the ps1d wing section at t' -13.5; clipped at z 204.5 like the approved mock-up; the parent side pushed out to d' 26.5 so the
// skin plane x SKIN_X makes the parent face to the seam). [d', z, corner R], counter-clockwise from the child-bottom corner.
// COL_DL (the lane 41 rear roll) is removed (lane 47).
const COL_N = 96;
const COL_OUT = [[-6.7, 204.5, 2.5], [14.9, 204.5, 4.0], [26.5, 212.5, 2.0], [26.5, 304.0, 2.0], [8.3, 320.0, 3.0], [-7.05, 317.1, 3.0]];   // l56d: top 333.6 -> 320 (owner, height study: z > 300 x 0.595; plug roof 303.5 keeps >= 6.5 of wall at d' 19.5)
const COL_OUT_T = [-13.0];   // lane 47 MCP A: two equal stations (-14 / -12.5) met the rear face at 54 deg (seam R1.5 failed): ONE station 1.2 behind the seam with the loft's end tangent along t' (COL_END_MAG), so the side runs into the seam parallel to the wing's sides
const COL_END_MAG = 1.0;
// lane 47 (S3 + lead): the collar's child half holds the wing outline straight forward from the seam to COL_EXT_T (one parameter),
// child face on the D3b tip-tangent plane d' = COL_D3B[0] + COL_D3B[1] z (+ COL_D3B_IN inside it), tapering to the seam outline
// (COL_OUT, child d' ~ -6.06 - 0.00305 z) over the last stations; in front of COL_EXT_T the loft blends into the nose / arm.
// l56d (design lane; l54 E fin + owner D mark / wavy top): NO blend stations. The l47-l54 front (hold outline scaled 0.45 -> 1 over
// 3-4 mm) made a flat start cap whose loft sides flared almost parallel to it: the cap loop took no round R3..1.0 on LO (l54 t_fin
// A-D) and the scaled stations rang 1.6 mm over the hold top (z 334.3 at t' -31). Now the collar is the hold section carried straight
// forward to COL_NOSE_T0 (same section at every front station: nothing to overshoot) and its front is CUT by colNoseCutter: the
// front face t' COL_FRONT_T [LO, HI] with the top / bottom front corners rounded R COL_NOSE_R about d' (shoulder tangents COL_NOSE_UP
// outside the outline). Every front edge is then a plane or cylinder meeting the collar sides / roof / x skin at >= 50 deg all
// round, so the collar rounds run round the nose in one pass (cad/l56d/PROOFS.md). The arm leaves through the face. LO and HI share
// the nose (HI was -35 only because the old cap left slivers from -37 on the high arm, MCP B/D: no cap now).
const COL_NOSE_T0 = -46.0;  const COL_FRONT_T = [-37.0, -37.0];  const COL_NOSE_R = 12.0;  const COL_NOSE_UP = 4.0;  const COL_NOSE_TR = -5.0;
const COL_EXT_T = -33.0;  const COL_HOLD_TS = [-33.0, -28.0, -23.0, -18.0];  const COL_D3B = [-6.53, -0.00323];  const COL_D3B_IN = 0.05;
const COL_Z1 = 340.0;                                          // lane 47: the collar-round boxes reach the outline's top (l56d: z 320)
// lane 47 (D-sp-021: NECK 5.5 -> SEAM): the collar's rear face copies the wing's leading face (two levels, ps1d: t' SEAM_T[0] for
// d' < SEAM_DSTEP[0], SEAM_T[1] for d' > SEAM_DSTEP[1], a ramp between) SEAM in front of it (concepts/S PROOFS A: nose overtravel
// +0.28, pull-back -0.20). The LO arm below d' SEAM_ARM_D keeps the old rear plane t' -20.0 (outside the wing outline).
const SEAM = 0.40;  const SEAM_T = [-14.3, -13.8];  const SEAM_DSTEP = [9.0, 10.0];  const SEAM_ARM_D = -7.6;  const SEAM_ARM_T = -20.0;
const SEAM_EDGE_R = [1.5];                                     // the collar's rear edge (both sides R1.5: an even soft V, lead D-sp-022)
const FACET_ON = false;                                        // lane 47 (#7): no 37 deg button facet: the parent face is the skin plane to the seam
const SF_ON = true;  const SF_R = 3.4;  const SF_D = 0.3;                             // pin spot-face: land radius (head Ø10.4 + 1.3), depth below the bulge's lowest point
const SF_RO = 4.7;  const SF_H3 = 2.5;                                             // lane 19: spot-face rim radius on the face (centred on the pin axis); loft run-on above the face plane
// lane 32 (reviews2 mech-strength finding 1): PIN_T -3.2 -> +5.0. At -3.2 the Ø5.5 bores + the 8 AF nut columns (inner face to the nut
// top) lined up with the bolt channel / tip-block slot: mesh sections 1.45-1.8 x fuse (l32/plug_sweep_ps1d.log). At +5.0 (rear of the
// latch zone, low moment) the local estimate (l32/plug_sweep.py PINMOVE -3.2,5 HEXFLAT NUT_TOP 13.6) gives the reviewer's method >= 2.06
// all along (min = the throat); both hexes now FLATS facing +-t' (rot 30): t' extent +-4.0, 1.0 under the plug's rear face (9.6-10.0).
// lane 37 (D-sp-012 D): M5 -> M3 x 20 DIN 7991 + M3 nut (home stock, chair size). The M5 head (r 4.95) at t' +5 reached t' 10 = the
// plug tip (~0.05 countersink wall, owner 'sphere'); the M3 head r 3.0 leaves XT_END - PIN_T - CSK_R2 = 2.0. Bore Ø3.4, countersink
// r PIN_BR .. CSK_R2 over CSK_H (90 deg), nut AF 5.5 x 2.4, spot-face land r SF_R.
const PIN_T = 5.0;  const PIN_Z = [222.0, 266.0];  const CSK_R2 = 3.0;  const CSK_H = 1.3;  const PIN_LEN = 20.0;  const NUT_T = 2.4;
const PIN_BR = 1.7;  const PIN_NUT_AF = 5.5;  const PIN_HEAD_R = 2.95;  const PIN_HEAD_K = 1.65;  const PIN_SHANK_R = 1.5;
const KIT_XMAX = 164.5;
// lane 39 (D-sp-016, lane 38 FLUSH SKIN): the collar + button parent side = the wing's skin plane x <= SKIN_X (wing face at the mouth
// 161.5: step -0.1..-0.4) in front of SKIN_T, meeting the button facet d' PATCH_D in an R SKIN_R crease (t' ~ -20.6), instead of the
// |x| 164.5 face (the +1.4..+3.0 ledge at the joint, l38/step_before_after.log). The skin cut runs on the WHOLE carrier (the plug's
// front reaches t' -22.3, in front of the crease); the button's top is the cut carrier (flush by construction).
const SKIN_X = 161.4;  const SKIN_T = -14.6;  const SKIN_R = 8.0;
// lane 39: d' of the finished skin at (t', z) in S: the facet d' PATCH_D behind the crease, the x = SKIN_X plane in front, the R SKIN_R
// blend between (edge selectors: the rim / cap / latch-inside tests are relative to this, not to the facet plane)
function skinD(t is number, z is number) returns number
{
    const d0 = skinDx(t, z, SKIN_X);
    return podIn(QS(d0, t, z)) ? skinDx(t, z, KIT_XMAX) : d0;   // lane 46 (D-sp-020): over the pod crown the top is the A surface
}
function skinDx(t is number, z is number, SX is number) returns number
{
    const x0 = QS(0, t, z)[0];  const xd = QS(1, t, z)[0] - x0;  const xt = QS(0, t + 1, z)[0] - x0;
    const dx = (SX - x0) / xd;  const m = -xt / xd;           // the x plane's d' here and its slope dd'/dt' (> 0)
    if (!FACET_ON) return dx;                                 // lane 47: no facet: the skin is the x plane
    const tc = t + (PATCH_D - dx) / m;  const A = atan(m);  const sb = SKIN_R * tan(A / 2);
    if (t >= tc + sb) return PATCH_D;
    if (t <= tc + sb - SKIN_R * sin(A)) return min(PATCH_D, dx);
    const u = t - (tc + sb);
    return PATCH_D - SKIN_R + sqrt(SKIN_R * SKIN_R - u * u);
}
// lane 39: the skin CUTTER (world solids, built under id): x >= SKIN_X plus the R SKIN_R crease blend made by CUTTING (the spandrel
// between the x plane, the facet plane d' PATCH_D and their R SKIN_R round, extruded along the crease line), minus the region
// t' >= SKIN_T. A fillet cannot make this round: the new crease (t' ~ -20.6) lies 1.2 in front of the collar's rear face, so the
// facet strip is narrower than the R8 set-back (2.7) at the collar ears (MCP stub l39: R8 / R5 / R3 fillets all failed). Exact
// planes (lane 38 l38/skin.py Kr): n1 = world x, n2 = grad d' (toS is affine).
function skinCutter(context is Context, id is Id) returns Query { return skinCutterX(context, id, SKIN_X); }
function skinCutterX(context is Context, id is Id, SX is number) returns Query
{
    if (!FACET_ON)
    {   // lane 47: no facet: the cutter is the x >= SX half-space in front of SKIN_T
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
    const CC = ((c1 - R) * cross(n2, u) + (c2 - R) * cross(u, n1) + dot(u, p0) * cross(n1, n2)) / dot(n1, cross(n2, u));   // n1.CC = c1 - R, n2.CC = c2 - R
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
// lane 46 (D-sp-020, owner: 'oval on a smooth pod'): the 12 x 24 oval button sits on a smooth raised POD; the rest of the collar is
// flush (skin x SKIN_X). The pod = the A collar (x <= KIT_XMAX, its R SKIN_R crease to the facet) kept inside a frustum whose axis is
// the skin normal (world x): a stadium (long axis z) CROWN at x POD_X[1] and a BASE on the skin x POD_X[0], ruled flanks (y 23 deg,
// z 28 deg to the skin: no shelf), centred on the button centre (S d' PATCH_D, t' STAD[0], z STAD[1]) projected along x. Sizes in
// the skin plane: crown = the 16 x 28 (t' x z) of the explainer, base = 28 x 40; a t' width w on the skin is w * POD_TY in y.
const POD_ON = false;   // lane 47 (D-sp-021 supersedes D-sp-020): no pod
const POD_X = [161.4, 164.6];  const POD_X0_DEEP = 150.0;  const POD_TY = 1.2566;          // crown plane just over the A top (164.5); dy/dt' along the skin at fixed x
const POD_CROWN = [16.0, 28.0];  const POD_BASE = [28.0, 40.0];  // t' width x z height (stadia)
const POD_R = [5.0, 4.0, 3.0, 2.0];  const POD_LOOSE_MAX = 12.0;                              // lane 46: fairing rounds tried on the pod's foot (concave) and crown (convex)
function podC() returns Vector { return QS(PATCH_D, STAD[0], STAD[1]); }
// stadium size (y width, z height) of the pod frustum at world x
function podWH(x is number) returns array
{
    const f = (x - POD_X[0]) / (POD_X[1] - POD_X[0]);
    return [(POD_BASE[0] + f * (POD_CROWN[0] - POD_BASE[0])) * POD_TY, POD_BASE[1] + f * (POD_CROWN[1] - POD_BASE[1])];
}
// world point p (mm vector) inside the pod CROWN footprint (projected along x)?
function podIn(p is Vector) returns boolean
{
    if (!POD_ON) return false;
    const c = podC();  const a = POD_CROWN[0] * POD_TY / 2;  const hz = POD_CROWN[1] / 2 - a;
    const dy = p[1] - c[1];  const dz = max(0, abs(p[2] - c[2]) - hz);
    return dy * dy + dz * dz <= a * a;
}
// the pod frustum (world solid): x from POD_X[0] - 1.0 (the flank runs on under the skin over the R SKIN_R crease spandrel) to POD_X[1] + 0.2
function podFrustum(context is Context, id is Id) returns Query
{
    const c = podC();
    var secs = [];
    for (var x in [POD_X[0] - 1.0, POD_X[1] + 0.2])
    {
        const wh = podWH(x);
        secs = append(secs, { "c" : vector(x, c[1], c[2]), "n" : vector(1, 0, 0), "w" : wh[0], "h" : wh[1], "r" : wh[0] / 2, "x" : vector(0, 1, 0) });
    }
    rrLoft(context, id, secs, false, false);
    // MCP l46 call 4: with the frustum ending at x POD_X[0] - 1 the crease spandrel's rear part (between the facet and the R8 blend,
    // behind the crease line) came out as a separate 9 mm3 pod piece that did not merge: the frustum now sits on a prism of its base
    // section down to x POD_X0_DEEP, so the pod piece is ONE lump that overlaps the flush carrier (a union of overlapping solids)
    const wb = podWH(POD_X[0] - 1.0);
    rrLoft(context, id + "pr", [{ "c" : vector(POD_X0_DEEP, c[1], c[2]), "n" : vector(1, 0, 0), "w" : wb[0], "h" : wb[1], "r" : wb[0] / 2, "x" : vector(0, 1, 0) },
                                 { "c" : vector(POD_X[0] - 1.0, c[1], c[2]), "n" : vector(1, 0, 0), "w" : wb[0], "h" : wb[1], "r" : wb[0] / 2, "x" : vector(0, 1, 0) }], false, false);
    const q = qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID);
    opBoolean(context, id + "pu", { "tools" : q, "operationType" : BooleanOperationType.UNION });
    if (size(evaluateQuery(context, q)) != 1) throw regenError("pod: the frustum + prism gave " ~ size(evaluateQuery(context, q)) ~ " solids");
    return q;
}
// lane 46: the pod is ADDED after the flush skin cut: (the carrier BEFORE the cut, `pre`) x frustum - C(KIT_XMAX), unioned into the
// flush carrier (MCP l46 call 1: sparing the frustum from the skin cutter gave BOOLEAN_NON_MANIFOLD_RESULT: the cutter's crease
// spandrel faces lie on the facet plane). Returns the carrier (re-found by its plug point); a failure throws (visible).
function podJoin(context is Context, id is Id, body is Query, pre is Query) returns Query
{
    const fr = podFrustum(context, id + "f");
    // everything OUTSIDE the frustum (a big box minus it) + the A cutter, subtracted from the uncut copy (a target keeps its identity;
    // MCP l46 call 2: after an INTERSECTION the result resolved to nothing)
    fCuboid(context, id + "o", { "corner1" : v3(-1000, -1000, -1000), "corner2" : v3(1000, 1000, 1000) });
    opBoolean(context, id + "om", { "tools" : fr, "targets" : solids(context, id + "o"), "operationType" : BooleanOperationType.SUBTRACTION });
    const ca = skinCutterX(context, id + "a", KIT_XMAX);
    opBoolean(context, id + "s", { "tools" : qUnion([solids(context, id + "o"), ca]), "targets" : pre, "operationType" : BooleanOperationType.SUBTRACTION });
    const pz = qBodyType(qUnion([pre, qCreatedBy(id + "s", EntityType.BODY)]), BodyType.SOLID);
    const np = size(evaluateQuery(context, pz));
    if (np == 0) throw regenError("pod: the pod piece is empty (frustum x carrier - A cutter)");
    const vp = evVolume(context, { "entities" : pz }) / millimeter ^ 3;
    opBoolean(context, id + "u", { "tools" : qUnion([body, pz]), "operationType" : BooleanOperationType.UNION });
    const all = evaluateQuery(context, qBodyType(qUnion([body, pz]), BodyType.SOLID));
    const m = evaluateQuery(context, qContainsPoint(qUnion(all), QS(15.0, -8.0, 228.0) * millimeter));
    if (size(m) != 1) throw regenError("pod: after the union " ~ size(m) ~ " solids hold the plug point (pod pieces " ~ np ~ ", " ~ r1(vp) ~ " mm3)");
    // MCP l46 calls 3-5: one pod piece stays loose after the union: 8.95 mm3 centred d' 19.5 t' -19.9 z 243.8 = at the crease line,
    // behind it (where the flush top is the facet + R8 blend), unchanged by a deeper frustum (call 5). It is listed (volume, S centre)
    // in gbgPodVol and deleted; more than POD_LOOSE_MAX throws (a real piece of the pod would be lost). CHECK the export there for a notch.
    var loose = [];  var lv = 0;  var ls = "";
    for (var b in all) if (size(evaluateQuery(context, qIntersection([b, m[0]]))) == 0)
    {
        const v = evVolume(context, { "entities" : b }) / millimeter ^ 3;  lv += v;  loose = append(loose, b);
        const bb = evBox3d(context, { "topology" : b });  const c = toS((bb.minCorner + bb.maxCorner) / 2 / millimeter);
        ls = ls ~ " (" ~ roundToPrecision(v, 2) ~ " mm3 at d " ~ r1(c[0]) ~ " t " ~ r1(c[1]) ~ " z " ~ r1(c[2]) ~ ")";
    }
    if (lv > POD_LOOSE_MAX) throw regenError("pod: loose pod pieces after the union:" ~ ls);
    if (size(loose) > 0) opDeleteBodies(context, id + "dl", { "entities" : qUnion(loose) });
    setVariable(context, "gbgPodVol", r1(vp) ~ " mm3 in " ~ np ~ " piece(s); loose deleted:" ~ (ls == "" ? " none" : ls));
    return m[0];
}
// lane 46: fair the pod: its foot (concave flank x skin) and crown (convex flank x A top) edges, inside the pod box, largest R of POD_R
// that works, edge by edge; what each got is recorded in gbgPod (read by the lane; never silent)
function podRounds(context is Context, id is Id, body is Query) returns string
{
    if (!POD_ON) return "";
    const c = toS(podC());
    var out = "";
    for (var conv in [false, true])
    {
        var es = [];
        for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
        {
            var q = [0, 0, 0];  var a = -1;  var cx = undefined;
            try silent { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);  a = edgeDihedral(context, e);  cx = evEdgeConvexity(context, { "edge" : e }); }
            if (cx == undefined || (cx == EdgeConvexityType.CONVEX) != conv || a < 10) continue;
            if (q[0] < 8.0 || q[1] < c[1] - 18.0 || q[1] > SKIN_T || abs(q[2] - c[2]) > 23.0) continue;
            es = append(es, e);
        }
        var k = 0;
        for (var e in es)
        {
            k += 1;
            if (size(evaluateQuery(context, e)) == 0) continue;
            var q = [0, 0, 0];  try silent { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); }
            var got = 0;
            for (var rr in POD_R)
                if (got == 0 && attempt(context, id + ((conv ? "v" : "c") ~ k ~ "_" ~ round(rr * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : e, "radius" : rr * millimeter, "tangentPropagation" : true }); }))
                    got = rr;
            out = out ~ (conv ? "crown" : "foot") ~ " R" ~ got ~ " at d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ "; ";
        }
    }
    setVariable(context, "gbgPod", out);
    return out;
}
// ---- lane 27: latch (lane 26 l26/final.py + sketch_twopart_8cb5.png), S frame, LATCHED; Q frame built, sheared with the kit
const PATCH_D = XD[1];                                           // the button facet = the plug's parent face plane d' 19.5 (37 deg to the |x| 164.5 face)
const NECK = 5.5;                                                // collar rear 5.5 in front of the wing (lane 20 pinch: straight push)
const STROKE = 8.9;  const REL = 8.3;                            // button / bolt stroke to the hard stop (skirt on the floor); bolt clears the wall at 8.3
// lane 37 (D-sp-012 B, owner 'the nice round oval-like button'): the cap is the r5b 12 x 24 STADIUM (long axis z, t' -27..-15,
// z 232..256, semicircle ends r 6, centred t' -21 / z 244) with a thumb scoop; BTN_T = its t' extent. BTN_Z stays the bar / tip-block z
// range (= the bolt foot, z 230.5..257.5): the bar under the cap is cut to the stadium, the tip block lives in the bolt channel.
const BTN_T = [-28.063, -16.146];  const BTN_Z = [230.5, 257.5];  const BTN_CLR = 0.45;   // lane 47 (D-sp-021, S/S2): the 15 x 32 oval projected along d' (t' 11.9 x z 32), gap 0.45
const STAD = [-22.1045, 244.0, 5.9585, 20.083];   // lane 47: oval t' centre, z centre, end radius, straight length (z 228..260)
const DISH = [1.2, 9.0, 26.0];   // l59b: UNUSED (C2: the dish is gone, the cap is the DOME)
// ---- l59b: C2 (D-sp-023, owner 'ring yes, domed cap (pillow), no inner oval'; lead 2026-12-01: ring 9.5, the ring its own part
// GBG-SP-TR-r5c, snapped in after the button, captive; snap arms removed: the ring retains the button). l55d/HANDOFF.md, proofs l55e.
// The l47 oval (STAD / BTN_T / BTN_CLR) is now the hidden PLATE under the ring (well, skirt, lugs, fin); the visible CAP is a separate
// 11 x 27 stadium on the face. Face frame: the plane x = SKIN_X; u across the cap, v along its long axis (tilted CAP2[4] in the face,
// = parallel to the wing's leading edge and to the S-frame lean); s = depth below the face ALONG d' (every C2 wall is a prism along d').
const CAP2 = [77.365, 244.0, 5.5, 8.0, 5.0];   // cap centre on the face (world y, z), end radius (11 wide), half straight length (27 long), tilt (deg)
const C2_EDGE = [84.49, 0.0875, 226.0];        // the face's rear edge (y = a + b (z - c), l55e); the ring is clipped 0.05 in front of it
const TRIM = [9.5, 1.8, 1.2, 0.15, 0.5];        // ring outer offset from the aperture (face), thickness along d', (unused: over the webs), seat clearance, cap gap (face)
const DOME = [0.2, 1.1, 1.5];                   // cap top = rim DOME[0] + DOME[1] (1 - (u/5.5)^2)(1 - (v/13.5)^2) over the ring, R DOME[2] roll-off (face-aligned): crown +1.3
const TELL2 = [3.5, 5.5, 8.5, 1.2, 0.8, 2.7];   // l55e tell: half arc length, window s0..s1 (along d'), thickness, set back behind the aperture wall, lip (strip top at s 2.8)
const TELL2_INS = 14.0;                         // l59b: window + pocket run on down to s 14: the strip goes in from the aperture below the window, then slides UP (+d') into the pocket (end bumps TELL_SNAP click)
const RHOOK = [19.0, 1.0, 2.5, 0.5, 8.8, 0.65, 0.15];   // l59b ring snap legs (one at each cap end, ESTIMATE): leg inner face |v|, thickness (v), half width (u), hook proud, hook catch s, flex room, clearance. L 7.0, strain 1.5 x 1.0 x 0.35 / 7^2 = 1.07 %
const C2_FREE = 0.25;                           // l59b: latched, the plate top sits this far under the ring (the bolt stays the up-stop; kit-off the ring stops the plate). 0.45 (= HOOK_FREE) cost 12.86 N press (guide overlap shorter); 0.25 -> 12.57 N mu .2 axial (l59b/proofs/f_l59b_*.log)
const PLATE_T1 = -16.85;                        // l59b: the plate's rear flat (t'); the well's rear wall (PLATE_T1 + BTN_CLR) ends 0.5 (face) under the ring's rear edge (was the oval's rear arc at BTN_T[1])
const LOWZ = [-26.9, 232.5];                    // l59b: carrier low zone t' >= LOWZ[0], z < LOWZ[1]: the well there is the aperture column only (the TELL2 wall); the plate is cut flush with the cap
const LUG_TOP_C2 = 13.5;                         // l62d: the lugs are built to this d' and cut to the plate top (print: the plate front bridges lug to lug)
const LUG_T1 = -27.36;                          // l59b: the lugs' rear t' (was BTN_T[0] + 1.0 = -27.06): >= BTN_CLR clear of the low-zone wall LOWZ[0]
// lane 47 (lead decision, NAMED EXCEPTION 'oval rear rim', like the D-sp-020 corners): the well rim along the oval's rear long edge
// (t' -15.7, z ~238-250, 20 mm) sits 1.9 mm (on the face) from the seam whose R1.5 wedge uses 3.0: it takes the largest of RIM_REAR_RS
// that fits along its whole length (S4 1: no oval move passes the force rules). Measured in the build: see gbgLowR / ACCEPTANCE.
const RIM_REAR_RS = [1.5, 1.0, 0.75, 0.5];   // fs47b: chord 11 left 2 mm to the rim: the cap's rear wedge (53 deg) took only R1 -> 9 (3 mm)   // lane 47 (S2 d): concave dish, deepest 1.2 at the oval centre, no tilt (axis = the skin normal, world x); chords on the face: across (y), along z
// lane 47 (S2 + S3 + lead 2026-11-28): TWO button springs (the one Lee type) at t' BSP_T, z BSP_Z, installed BSP_INST (lead: 14.3); carrier
// seat = the child face (D3b plane line) + 1.2; the button carries their tops in a LUG (t' LUG_T, bore r BSP_BORE, roof LUG_ROOF 1.0
// (lead), wall LUG_WALL) that runs forward of the oval under the collar skin (gap LUG_GAP); front floor WELL_FLOOR_F under t' < RIB2[0];
// a fixed RIB at t' RIB2[0]..RIB2[1] (top RIB2[2], z RIB2[3..4]) whose -t' face guides the button's fin (FIN_CLR); the button is
// notched over it (RIB_NOTCH); the web slots are roofed between the oval and the seam (WEB_ROOF: no slots in the skin, #4)
// l59b run 2 (MCP: the lug tops at t' -32.6 rose 0.7 into the ring's 1.8 thickness = trim x button clash latched): BSP_T -29.5 -> -28.2, lug tops 0.3 under the ring; press mu .2 axial 13.20 N (accepted band 12.3-13.3), return 3.88, l59b/proofs/f_l59b_r3_*.log
// l59b (C2, l55e patch): BSP_T -24.3 -> -29.5: springs forward under the trim ring; their lug pockets rise as CHIMNEYS to the ring's underside (covered by TRIM[0] 9.5); press mu .2 axial 12.26 N (l55d proofs/f_C2_0.log)
const BSP_T = -28.2;  const BSP_Z = [236.0, 252.0];  const BSP_INST = 14.3;  const BSP_SEAT_IN = 1.2;  const BSP_BORE = 2.8;  const BSP_PIN = [1.9, -1.0];   // l62s (AliExpress 304SS 0.3 x OD5 x 45): bore 6.2 -> 5.6 (OD 5.0 + 0.6), pin 4.4 -> 3.8 (ID 4.4 - 0.6)   // l53 (lead 2026-11-30, drop-in REAL: lugs 3 mm under the collar skin, 61 mm3, no path in): springs rearward so bore (r BSP_BORE) + lug sit inside the oval (front -27.4 > BTN_T[0] + BTN_CLR -27.61), bore rear -21.2 < RIB2[0] (no rib change); press ~13.2 N mu .2 (interp. l52d -24 13.27 / -25 12.90), accepted deviation 12.3-13.3   // was BSP_T -28.0
// l59b (l55e): LUG_T [-27.4, -21.2] -> [-32.6, -26.4] = BSP_T -+ BSP_BORE: lugsOut() true (the lugs run forward of the plate, in the chimneys)
const LUG_T = [-31.3, -25.1];  const LUG_ROOF = 1.0;  const LUG_WALL = 1.0;  const LUG_GAP = 0.3;   // l53: = the bore's t' extent, inside the oval: no lug forward of BTN_T[0], no lug pocket under the skin (lugsOut() false)   // was [-31.1, -27.6]  const LUG_ROOF = 1.0;  const LUG_WALL = 1.0;  const LUG_GAP = 0.3;
const WELL_FLOOR_F = -2.0;  const RIB2 = [-21.0, -19.35, 7.9, 237.0, 251.0];  const FIN_CLR = 0.15;  const RIB_NOTCH = 0.3;  const WEB_ROOF = 1.2;
function lugsOut() returns boolean { return LUG_T[0] < BTN_T[0]; }   // l53: a lug forward of the oval (under the skin) only if LUG_T says so
function bspSeat(z is number) returns number { return COL_D3B[0] + COL_D3B[1] * z + COL_D3B_IN + BSP_SEAT_IN; }
const BAR_D = [12.9, 19.2];  const TIP = [-5.3, -2.3, 16.75];  // skirt t' BTN_T[0]..SKIRT_T1; bar d'; tip block t' and tip-bar bottom d'
const WEBS = [[235.8, 240.1], [247.9, 252.2]];  const WEB_T = [-15.0, -5.0];  const WEB_CLR = 0.3;   // lane 37: 2 webs 4.3 x >= 6.8 deep in 4.9 slots (concepts/B: stall 1.02-1.16x at 6.8)
const WEB_OPEN_T1 = -14.0;   // l53: the web-slot mouth runs through the skin to here (the carrier skin ends at t' -14.2 over the webs, stl_l51)
const WEB_SLOT_T0 = -18.0;   // l59b: -17.0 -> -18.0 with the webs' front (PLATE_T1 - 0.65): the plate's rear is the flat PLATE_T1                                       // lane 37: the web slots start inside the stadium well (the stadium's rear arc is at t' -15.0..-15.4 over the webs)
const RIB_T0 = -14.7;  const RIB_T1 = -5.45;                     // the ribs (plug) run t' RIB_T0..RIB_T1 between the web slots
// lane 29 (looks: 'many lines around the button'): the CAP is carried rearward as a 2 mm PLATE over the web-slot mouths to CAP_T1, just
// under the start of the wing's mouth round (wall inner face d' 19.85 from t' -11.9, l29/mouth_probe.py), so the facet shows only the
// cap outline + its gap; under the plate the ribs are topped at RIB_LO (plate bottom - STROKE - 0.2). To keep the plug >= 2 x fuse
// at the lowered section (l29/plug_strength.py: 1.98 with the old slot floor) the web slots in the rib zone get a raised floor
// WEB_FLOOR (webs' bottom WEB_FLOOR + STROKE + 0.2): 2.02 / 2.04 x fuse at t' -11.8 / -13.27.
// lane 32 (reviews2 design-safety finding 4, PINCH): at full press the plate (t' -15..-12) returned UNDER the wing's mouth lip (the lip
// overhangs the plate's path from t' ~ -13.9: d' 20.9 at -13.5, 20.0 at -12.5; l32 PROGRESS) and closed on a 5.5 probe. The plate now
// ends 1.1 short of the lip = at the cap's own rear end (PLATE false: CAP_T1 = BTN_T[1]); the ribs run full height from RIB_T0 again
// and the 3 web slots (4.6, < 5) show in the facet between the cap and the mouth (t' -14.7 .. -12), partly under the lip.
const PLATE = false;
const CAP_T1 = -15.0;  const CAP_TH = 2.0;  const RIB_LO = XD[1] - CAP_TH - 8.9 - 0.2;  const WEB_FLOOR = 5.3;
// lane 29 (print: the z-low hook stood 0.75 proud of the base): the button prints with its z-HIGH face on the bed; the z-high snap arm
// is inset JOG so its hook tip is flush with that face, and the well's z-high wall bulges in by JOG over the arm's t' range (the 'jog':
// a rib of the thick wall, R1.5-able). The low arm is unchanged (its hook protrudes upward in the print).
const JOG = 0.0;  const JOG_RAMP = 2.4;   // lane 37: NO jog: the stadium button prints on its flat -t' face (12 x 6 straight side), not on a z face   // lane 31: 3.0 -> 2.4 so the whole jog (front crossing t' -23.3 .. rear crossing -14.9) lies on the flat facet (crease band t' < ~-24.3, l31/cap_profile.log) and ends before the rib zone (RIB_T0 -14.7)
// lane 29 note:   // lane 29: jog depth; straight ramps each side of the arm's t' range (~14 deg in plan). fs29e tried 2.0: worse (rim + cap rounds fell back to R0, 7 sharp edges)
// lane 29: prism of a closed (t', z) polygon at constant d', extruded along d' from d0 to d1 (Q frame, unsheared like tipBox); the
// sketch plane is spanned by Q's t' axis and world z. Exact planes: the fitted-spline jog of fs29c broke the opening-rim rounds.
function tzPolyPrism(context is Context, id is Id, pts is array, d0 is number, d1 is number)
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
// lane 37: the stadium (grown by g) as a prism along d' from d0 to d1 (Q frame, like tzPolyPrism; 2 lines + 2 arcs)
function tzStadium(context is Context, id is Id, g is number, d0 is number, d1 is number)
{
    const o = Q(d0, 0, 0);  const ex = normalize(Q(d0, 1, 0) - o);  const ez = vector(0, 0, 1);  const nn = normalize(cross(ex, ez));
    const p2 = function(t, z) { const p = Q(d0, t, z) - o;  return vector(dot(p, ex), dot(p, ez)) * millimeter; };
    const tc = STAD[0];  const r = STAD[2] + g;  const zl = STAD[1] - STAD[3] / 2;  const zh = STAD[1] + STAD[3] / 2;
    // lane 39 (print: the button prints on its -t' face; the z-end arcs left ~1.8 mm at > 45 deg over the bed): TEARDROP ends on the
    // -t' side: the arc from 45 deg is replaced by its 45 deg tangent down to the -t' line (0.08 r = 0.5 mm outside the old arc at the
    // two front corners); the well uses the same outline (+ BTN_CLR), so the gap stays even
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
// lane 37: the stadium's z ends over a t' range (grown by g): [highest bottom, lowest top] = where a z-end arm of that t' width fits inside
function stadZ(t0 is number, t1 is number, g is number) returns array
{
    const r = STAD[2] + g;  const w = max(abs(t0 - STAD[0]), abs(t1 - STAD[0]));
    const h = sqrt(max(0, r * r - w * w));
    return [STAD[1] - STAD[3] / 2 - h, STAD[1] + STAD[3] / 2 + h];
}
// ---- l59b: C2 face-frame helpers (world mm; the C2 parts are built in world after the S shear: d' = dirD() has no z part, so a
// prism along d' is the same before and after shearS). A face section (u, v) is sketched on x = const, extruded along -x and then
// sheared y += KY (x - SKIN_X) (KY = dirD y / x): exact prisms along d' whose section ON the face plane is the sketch.
function c2U() returns Vector { return vector(0, cos(CAP2[4] * degree), -sin(CAP2[4] * degree)); }
function c2V() returns Vector { return vector(0, sin(CAP2[4] * degree), cos(CAP2[4] * degree)); }
function c2O() returns Vector { return vector(SKIN_X, CAP2[0], CAP2[1]); }
function c2KY() returns number { return dirD()[1] / dirD()[0]; }
function c2Shear() returns Transform { return transform(matrix([[1, 0, 0], [c2KY(), 1, 0], [0, 0, 1]]), vector(0, -c2KY() * SKIN_X, 0) * millimeter); }
// world point (mm) -> [u, v, s]: projected along d' onto the face; s = depth below the face along d' (< 0 above it)
function c2UVS(p is Vector) returns array
{
    const s = (SKIN_X - p[0]) / dirD()[0];  const r = p + dirD() * s - c2O();
    return [dot(r, c2U()), dot(r, c2V()), s];
}
function c2EdgeU() returns number { return dot(vector(0, C2_EDGE[0] + C2_EDGE[1] * (CAP2[1] - C2_EDGE[2]) - CAP2[0], 0), c2U()); }   // u of the face's rear edge (parallel to v)
function c2Sd(u is number, v is number, r is number, h is number) returns number { const vc = min(max(v, -h), h);  return sqrt(u * u + (v - vc) * (v - vc)) - r; }
// is the world point under the trim ring's footprint (grown g on the face), at or below the face? (its edges are hidden / flush: never rounded)
function c2InRing(p is Vector, g is number) returns boolean
{
    const q = c2UVS(p);
    return q[2] > -0.3 && c2Sd(q[0], q[1], CAP2[2] + TRIM[4] + TRIM[0] + g, CAP2[3]) <= 0 && q[0] <= c2EdgeU() - 0.05 + TRIM[3] + g;
}
// clipped stadium sketch on the plane x = x0 (end radius r, end arcs at v = +-h, clipped at u <= uc when uc < r), extruded along -x by hx
function c2XPrism(context is Context, id is Id, r is number, h is number, uc is number, x0 is number, hx is number)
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
// prism along d' of the clipped stadium, from s0 to s1 (s = depth below the face along d')
function c2Prism(context is Context, id is Id, r is number, h is number, uc is number, s0 is number, s1 is number) returns Query
{
    c2XPrism(context, id, r, h, uc, SKIN_X - s0 * dirD()[0], (s1 - s0) * dirD()[0]);
    opTransform(context, id + "sh", { "bodies" : solids(context, id), "transform" : c2Shear() });
    return solids(context, id);
}
// prism along d' of a (u0..u1) x (v0..v1) rectangle, from s0 to s1
function c2Rect(context is Context, id is Id, u0 is number, u1 is number, v0 is number, v1 is number, s0 is number, s1 is number) returns Query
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
// annular sector around the aperture's z-low end-arc centre (u 0, v -CAP2[3]), radii r0..r1, angle a about the face's straight-down
// direction (-z), half angle ha (rad), from s0 to s1 along d' (a loft-free build: sector sketch on the face, extruded, sheared)
function c2Sector(context is Context, id is Id, r0 is number, r1 is number, ha is number, s0 is number, s1 is number) returns Query
{
    const x0 = SKIN_X - s0 * dirD()[0];
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(vector(x0, CAP2[0], CAP2[1]) * millimeter, vector(1, 0, 0), c2U()) });
    const a0 = atan2(-cos(CAP2[4] * degree), sin(CAP2[4] * degree));   // -z in (u, v)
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
// the face point of the sector's mid radius at angle a (rad) about the low-end centre, then down s along d' (world mm): the tell bumps
function c2SectorPt(r is number, a is number, s is number) returns Vector
{
    const a0 = atan2(-cos(CAP2[4] * degree), sin(CAP2[4] * degree)) / radian;
    return c2O() + c2U() * (r * cos((a0 + a) * radian)) + c2V() * (-CAP2[3] + r * sin((a0 + a) * radian)) - dirD() * s;
}
// the ring aperture's FACE-ALIGNED R rim (l55e: measured on the face, even all round): the tool removes, within R of the aperture
// (face) and R below the face, what lies inside a convex R round. = (aperture grown R, x-prism 0..R deep) - (a block whose inner top
// edge carries an R fillet). Not sheared (face-aligned on purpose).
function c2RimTool(context is Context, id is Id, ra is number, R is number) returns Query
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
// the DOME block: a single loft through sections across u (planes normal to v), top = SKIN_X + DOME[0] + DOME[1] (1-(u/5.5)^2)(1-(v/13.5)^2)
// (FACE coords, l55e: the crown sits at the cap centre in the face view), sides / bottom flat (trimmed by the cap column)
function c2DomeBlock(context is Context, id is Id) returns Query
{
    const a = CAP2[2];  const b = CAP2[2] + CAP2[3];
    const vs = [-b - 0.4, -b + 0.5, -11.0, -8.0, -5.0, -2.5, 0.0, 2.5, 5.0, 8.0, 11.0, b - 0.5, b + 0.4];
    var profs = [];
    for (var i = 0; i < size(vs); i += 1)
    {
        const v = vs[i];  const sid = id + ("s" ~ i);
        const sk = newSketchOnPlane(context, sid, { "sketchPlane" : plane((c2O() + c2V() * v) * millimeter, c2V(), -c2U()) });   // 2D (a, b) = (-u, x - SKIN_X)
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
// the visible CAP: the column along d' (s -4 .. sb, = the press direction) n the dome top, R DOME[2] roll-off on the dome rim.
// l59 (9b, MCP run 5): the old face-normal column n the d' column left 5 convex 65-67 deg edges on the cap side at s 0.2-0.4
// (u 3.6-5.5) where the two side faces crossed (shear 37 deg); one column along d' leaves none. Outline shift at the rim <= 0.15 (face).
function c2Cap(context is Context, id is Id, sb is number) returns Query
{
    c2Prism(context, id + "fc", CAP2[2], CAP2[3], 99.0, -4.0, sb);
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
    return fc;
}
// lane 29: the jog outline in (t', z) for a face at zf (button: BTN_Z[1]; carrier rib: z1 = the same outline BTN_CLR further out): flat
// JOG deep over the arm's t' range, straight ramps JOG_RAMP long running 0.5 on past the face (they cross it: no tangency), closed at zc
function jogPoly(zf is number, zc is number) returns array
{
    const a1 = SNAP[0] - 0.3;  const a2 = SNAP[1] + 0.3;  const k = JOG / JOG_RAMP;  const o = 0.5;
    return [[a1 - JOG_RAMP - o, zc], [a1 - JOG_RAMP - o, zf + k * o], [a1, zf - JOG], [a2, zf - JOG], [a2 + JOG_RAMP + o, zf + k * o], [a2 + JOG_RAMP + o, zc]];
}
// lane 28 (lead decision 1, C1 tell): the bolt FOOT is CAPTURED in the button's tip block (l28/captured.py): tip bar above (d' TIP[2]..),
// 0.7 front PLATE (t' TIP[0]..JAW[0], bears on the rib ends t' RIB_T1: the tip guide that stops the button racking when the bolt drags
// it), JAW below (d' BAR_D[0]..JAW[1]); the pocket is open to +t' and along z: bolt + button are pre-assembled by sliding the foot in
// along z, then drop in as a pair (z then held by the channel). A retracted bolt pulls the button down -> the orange tell shows.
const FOOT = [-4.45, 16.7, 14.6];                               // bolt foot: front t', top d' (0.05 under the tip bar), bottom d' (0.15 over the jaw)
const JAW = [-4.6, 14.45];                                       // button: plate rear face t' (0.15 in front of the foot), jaw top d'
// lane 28: the plug's inner face tapers out with the socket guide wedge (d' 2.5 + XCLR + 0.11 (t' + 1), lane 9): a flat channel floor
// at 3.7 left 0.01 skin at t' 7 and broke through behind it (l28/channel_skin_ps1a.log). The floor now follows the taper with >= 1.0
// skin (chFloor), and the bolt's underside rises with it (bolt bottom >= chFloor + STROKE + 0.2).
const CH_SKIN = 1.25;   // l52d (item 9): 1.0 -> 1.25 (rule >= 1.2 + 0.05 mesh margin; channel_skin 1.00 at t' -1..8 on stl_l51). Plug only gains material (plug sweep >= as before)
const CH_CLR = 0.15;  const CH_FLOOR = 3.7;                      // bolt channel clearance (COUPON VARIABLE 0.10 / 0.15 / 0.20), channel / bar-slot floor d'
const LEAD = 30.0;                                               // bolt top: 30 deg lead-in to the insertion direction from the front-top edge to the rear face
// well floor = child-side face + 1.2 under the skirt (l26/floor.log, L-L-LO 8cb5; the collar loft is the same on all carriers): [t', d']
// lane 47: FLOOR (the old child face + 1.2 under the skirt) removed: the front floor is WELL_FLOOR_F (S2)
// lane 32 (reviews2 finding 2, 'spring must be a stock item'): the 0.35 x 6 x 45 (index 16, likely custom) -> STOCK Lee Spring
// CI 012EG 13 M: music wire 0.30 (0.012"), OD 5.54, ID 4.93, free 44.45, rate 0.061 N/mm, solid 4.01, 12.14 / 10.14 coils, ends closed
// not ground, load at solid 2.49 N (leespring.com product page + US catalogue). l32/captured_CI012EG13M_LB19.4.log (l28/captured.py,
// bore drag 0.03): press 7.84 / 10.03, return 1.77, re-latch 1.99, insertion 11.6. Bore 6.6 -> 6.1 (Lee hole 5.94, rod 4.60); the top
// SPR_GRIP of each part's bore grips the end coil (the spring stays in its part: assembly is not blind); a guide pin up the button
// spring from its boss (BGUIDE) as the bolt spring's post (buckling: L0 / D 8.5).
const SPR_B = [5.0, 0.30, 45.0, 0.0561];  const SPR_ID = 4.4;  const SPR_BORE = 2.8;  const SPR_GRIP = [2.39, 1.2];   // l62s: AliExpress 304SS 0.3 x OD5 x 45, rate ESTIMATE (n 12 active, G 69 GPa) = SORTED to 0.0533-0.0589; bore 5.6, grip 4.78 (0.22 interference, as before)   // grip: r (OD 5.54 -> 0.22 interference), length at the bore top
// lane 47: BGUIDE removed (the button springs' guide pins are BSP_PIN)
const BSPR = [3.4, 244.0, 20.78];   // l62s: bolt installed 16.5 -> 16.2 (re-latch 1.50 at the sorted low end k 0.0533)   // l52d: bore top + 0.25 with CH_SKIN (the seat chFloor(3.4) rises 0.25): installed length stays 16.5, forces unchanged   // lane 47 (S2 f): installed 19.4 -> 16.5 (bore top 23.73 -> 20.83): re-latch 1.675
const BPOST = [1.9, 9.7];   // l62s: 4.4 -> 3.8 (spring ID 4.4)          // bolt spring guide post r, top d' (lane 35: restored; lane 32's BSPR edit had commented it out -> undefined at 'latch: carrier cuts')
// lane 47: CSPR (one button spring) removed: BSP_* (two springs)
// 2 snap arms at the skirt's z ends (lower / upper), hanging from under the cap: t' range, root d', bottom d', thickness (z), slot
// behind (z), hook protrusion (z). They flex in z with the beam axis along d' = in the layer plane of the z-up print; the hook's
// flat top under the well wall's ledge is the button's up-stop (latched); a 45 deg lead-in below. Arm L 8.1, wall interference
// 0.5 on assembly: strain 1.5 x 0.5 x 1.0 / 8.1^2 = 1.1 %.
// lane 31: the arms move REARWARD out of the crease band (t' -24.6..-21.6 -> -20.6..-17.6, the bar zone, cap top = the flat facet d' 19.5):
// the cap bridge over the arm is 2.5 under a flat top (it took only R1 under the crease round) and the jog's ramps no longer meet the
// crease R8 (2 rim edges took no round there). The arm hangs below the bar (bottom 12.9) to 9.4 as before; pressed it reaches d' 0.5,
// below the bar-zone floor CH_FLOOR: a floor POCKET under each arm (ARM_POCKET) to SNAP[3] - STROKE - 0.2 (child face ~ -2.4: skin ~2.7).
// L, thickness, hook unchanged: strain 1.5 x 0.5 x 1.0 / 7.6^2 = 1.30 %.
const HOOK_FREE = 0.45;   // lane 32: the snap ledge sits this far above the hook's latched top (the up-stop is the bolt on the pocket floor)
const SNAP = [-22.5, -19.5, 17.0, 9.4, 1.0, 0.8, 0.75];
// lane 37: per-arm t' ranges (low arm centred on the stadium end; the high arm 1.5 rearward, clear of the tell-flag stem t' -23.7..-22.2)
const SNAP_T = [[-22.5 + 0.6, -19.5 + 0.6], [-21.0, -18.0]];   // lane 39 (D-sp-016): low arm +0.6 rearward (cap skin over it 0.8 -> >= 1.2 under the flush skin, l38)   // lane 29: root d' 17.5 -> 17.0 (cap bridge over the arm 2.0 -> 2.5: the cap edge took only R1 there); L 7.8, strain 1.5 x 0.5 x 1.0 / 7.8^2 = 1.23 %
const TELL_LIP = 1.0;   // l52d (item 1): the recess keeps a lip over the strip's outer TELL_LIP in d' (flush with the well's low wall): latched, the 0.45 cap slit saw the strip at 25 deg (l51: 6 rays); 0.45 slit / tan 25 = 0.97 < TELL_LIP. The recess runs TELL_LIP longer at its inner end: the strip goes in there and slides out under the lip; the end bumps snap at the final place
const TELL_SNAP = [0.5, 0.3];   // lane 32: tell-strip end bump: radius, proud of the end face (recess clearance 0.15 -> 0.15 interference)
const TELL = [-22.4, -18.4, 11.2, 17.0, 1.2, 0.8];   // lane 39: front -23.6 -> -22.4: under the flush skin the recess roof at t' -23.7 was 0.19 mm (l39/tell_roof.log; >= 1.0 from -22.6)   // lane 37: t' -26.6..-15.4 -> -23.6..-18.4 (under the stadium's low end)   // lane 28: top 17.9 -> 17.0 (scr28d: 27 oblique rays saw orange LATCHED down the rim-round V); front -28.6 -> -26.6 (ps1a: 3 rays at the cap's front corner on the crease round)               // orange tell strip in the well's lower wall: t' range, d' range, thickness (z), set back from the wall (> the hook's 0.5 into it)
// lane 33 (owner 2026-11-26): STANDING-VIEW TELL on the collar TOP. An orange FLAG (separate printed part, snapped into a socket in the
// button's z-high face, so it moves with the button) rises through a channel in the collar to a head just under the collar top. A
// window (8 along d' x 3.2 along t') opens the top over the head's path: LATCHED the head sits TF_G past the window's +d' end, under
// the top skin (nothing orange shows); a button held down by a short bolt (u ~ shortfall - 0.2) slides the head -d' into the window
// (orange from u > TF_G, still in the window at full stroke). Site: the collar dome t' -24.0..-20.8 (top z 302.3..305.9; >= 1.2 skin over the cavity,
// l33/collar_top_ps1d.log), in front of the z-high snap arm; the window's -t' wall is chamfered 30 deg (a standing parent at the
// side-front (600, -350, 1300) looks ~30 deg off vertical, mostly along -t'). Assembly: press the button >= 2.3, drop the flag in
// through the window, push its foot into the button socket (2 detent bumps), release. Missing flag: the window never shows orange.
const TF_ON = false;   // lane 47 (#6 / #21, D-sp-022): the collar-top tell flag is dropped; the orange tell is the strip in the well
const TF_T = [-24.0, -20.8];  const TF_C = 0.3;                 // window / head cavity t'; clearance (the head is TF_T -+ TF_C)
const TF_WIN = [7.0 - 2.0, 15.0 - 2.0];   // lane 41 (lead decision, D-sp-017): the whole flag (window, head, stem, socket) 2.0 lower in d': at d' 15 the channel top 17.4 broke the flush skin (wall -0.7, l40/flag_wall.log); lowered, the wall is >= 1.3 over t' -24..-20.8
const TF_G = 0.1;   // latched head starts TF_G past the window's +d' end (own line: lane 39's comment swallowed it, fs39d 'flag channel: Execution error')
const TF_L = 2.0;   // head length along d' (own line, see TF_G)
const TF_HZ = [299.3, 300.8];  const TF_ST = -22.2;  const TF_FOOT = 252.4;   // lane 37: foot 254.6 -> 252.4 (the stadium's top at the stem is z 255.4..255.9)   // head z; stem t' end (stem t' TF_T[0] + TF_C .. TF_ST); stem bottom z
const TF_SNAP = [0.5, 0.25];  const TF_CH = 30.0;               // foot detent bump r, proud (0.15 interference over the 0.1 socket clearance); window -t' wall chamfer (deg)
const COL_REAR_NORING = [-14.7699, 0.023, 0.0005];                              // lane 12: collar rear plane t' = a + b d' + c z, now INSIDE the lip ring (the ring is the collar's back; was -14.7699 + 0.023 d' + 0.0005 z)
const BAND13 = 0.15;  const RAMP13 = 1.5;                                  // lane 13: bearing-band clearance per side (COUPON VARIABLE, F3 ladder) and end ramp
const BANDS13 = [[-11.0, -6.5, 2.246, 19.791, 4.6, 17.0], [2.0, 6.0, 3.20, 18.75, 4.6, 17.0]];   // t0, t1, -d' wall ref, +d' wall ref (face = ref -/+ BAND13), inner d' of the ramp (inside the plug)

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
    [[13.41,15.43,8.74,10.81,280.20,288.20], [0.6465,0.7629,-0.0004], 15.800]    // block rear +d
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
        const off = (up * cos(a) + vv * sin(a)) * 2.4;                  // lane 37: M3 (cone r 1.7 .. 3.0)
        if (off[2] > 1.6) continue;                                     // the bore's teardrop roof runs out through the top of the cone
        const hk = evRaycast(context, { "entities" : wing, "ray" : line((cw + ax * 40 + off) * millimeter, -ax) });
        if (size(hk) > 0) { const sk = 40 - hk[0].distance / millimeter;  smin = smin == undefined ? sk : min(smin, sk); }
    }
    if (smin == undefined) throw regenError("Side pad X: countersink not found at the pin z " ~ z);
    const so = smin + CSK_H - (2.4 - PIN_BR);                           // cone: r = PIN_BR + (s - (so - CSK_H)) (lane 37: M3)
    const a = pinAxisF();  const l = leanV();
    const ma = norm(vector(a[0] + l[0] * a[2], a[1] + l[1] * a[2], a[2]));
    return XD[1] + XCLR + so * dot(a, dirD()) / ma;
}
// convex edges of `body` whose midpoint lies in the S box (d0..d1, t0..t1, z0..z1); smooth edges never count
function convexIn(context is Context, body is Query, b is array, sx is number) returns array
{
    var out = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        var q = [0, 0, -1e9];                                            // lane 27: an odd edge is skipped, never fails the build
        try { if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX) { const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  q = toS(vector(sx * o[0], o[1], o[2])); } } catch (err) { guardFail(context, "convexIn edge scan" ~ " " ~ toString(err), e); }
        if (q[0] > b[0] && q[0] < b[1] && q[1] > b[2] && q[1] < b[3] && q[2] > b[4] && q[2] < b[5]) out = append(out, e);
    }
    return out;
}

// l52d (item 8): the collar-box rounds minus the tenon's own edges. Since lane 34 the tenon is joined BEFORE the collar rounds and its
// tip edges (d' -45..-34, t' -29..-15, z 171..195) fall in the collar box: the round (R2, tangent-propagated round the tip loop) cut the
// carbon-pin skin to 0.77..1.00 over the last 2 mm (carbon_skin 1.00 since fs37d; l16/l17 1.50/1.40). The tenon is hidden in the depth
// piece's sleeve (lane 8: 'not round the tenon'), so its edges take no round. Away from the tip the skin is 1.85 (stl_l51, ray probe).
function convexInK(context is Context, body is Query, b is array, sx is number, cid is Id) returns array
{
    const ten = qCreatedBy(cid + "ten", EntityType.FACE);
    var out = [];
    for (var e in convexIn(context, body, b, sx))
        if (size(evaluateQuery(context, qIntersection([qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE), ten]))) == 0) out = append(out, e);
    return out;
}

// lane 27 (lead / owner rule 'no silent fallbacks'): an edge whose evaluation throws is never skipped quietly: a named WARNING
// with its world location (or 'no box' when even the box fails), listed in the feature message.
function guardFail(context is Context, what is string, e)
{
    var at = "no box";
    try silent { const bb = evBox3d(context, { "topology" : e });  const m = (bb.minCorner + bb.maxCorner) / 2 / millimeter;  at = "world " ~ r1(m[0]) ~ "," ~ r1(m[1]) ~ "," ~ r1(m[2]); }
    var l = "?";  try silent { l = r1(evLength(context, { "entities" : e }) / millimeter); }                 // lane 28: + length and face count (diagnosis)
    var nf = "?";  try silent { nf = size(evaluateQuery(context, qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE))); }
    warn(context, "GUARD " ~ what ~ ": edge evaluation failed at " ~ at ~ " (L " ~ l ~ ", " ~ nf ~ " faces)");
}
// lane 28: the facet crease = a convex edge on the skin x SKIN_X face (lane 39; was |x| KIT_XMAX) AND the button facet plane d' PATCH_D
function isCrease(context is Context, e is Query) returns boolean
{
    var r = false;
    try { if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX)
            for (var u in [0.5, 0.1, 0.3, 0.7, 0.9])   // lane 29: 5 points (the midpoint alone missed the HI carriers' crease: 'no crease edge found' x 2 per side)
            {
                const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : u, "arcLengthParameterization" : false }).origin / millimeter;
                if (abs(o[0] - SKIN_X) < 0.3 && abs(toS(o)[0] - PATCH_D) < 0.3) { r = true;  break; }
            } }
    catch (err) { guardFail(context, "crease edge scan" ~ " " ~ toString(err), e); }
    return r;
}
// lane 47: the web-slot roof d' under the skin between the oval and the seam (skin at the oval's rear end minus WEB_ROOF)
function webRoof() returns number
{
    const q0 = QS(0, BTN_T[1] + BTN_CLR, 244.0);
    const q1 = QS(1, BTN_T[1] + BTN_CLR, 244.0);
    return (SKIN_X - q0[0]) / (q1[0] - q0[0]) - WEB_ROOF;
}
// l62d (9b): the 4 RIB ENDS at the web-slot mouths = where the slot walls (z WEBS -+ WEB_CLR) cut the collar's rear lip, whose top is
// the R SEAM_EDGE_R seam round (stl_l61: rear face S t' -14.20, round axis d' 21.36 t' -15.70, lip front -15.88). An R1.5 fillet on a
// slot-wall x round edge is DEGENERATE (the ball centre must lie ON the round's axis): l59 pre-pass 0/4, pass 2 fell back to R1. So the
// rolling-ball blend is BUILT: sphere S1 (the round's radius) centred on the round's axis R off the slot wall; cylinder C1 below it along
// the rear-face x slot-wall edge (axis dirD); cylinder C2 in front of it along the top x slot-wall edge. Each sector's material outside
// its blend body is cut with the well (wc). Every sector plane passes through the sphere centre, so the pieces meet on great circles.
// The round / top are read off the body; a missing or unexpected face THROWS (no silent fallback).
const RIB_END = true;
const RE_FIT = [21.36, -15.70];   // S (d', t') of the seam round's axis near the slots (stl_l61 fit): only the face-search point
// cuboid { (p - o).n in [0, L], |other components| <= L } (a bounded half-space through o)
function hsBox(context is Context, id is Id, o is Vector, n is Vector, L is number) returns Query
{
    const x = normalize(cross(n, abs(n[2]) < 0.9 ? vector(0, 0, 1) : vector(1, 0, 0)));
    fCuboid(context, id, { "corner1" : vector(-L, -L, 0) * millimeter, "corner2" : vector(L, L, L) * millimeter });
    opTransform(context, id + "x", { "bodies" : qCreatedBy(id, EntityType.BODY), "transform" : toWorld(coordSystem(o * millimeter, x, n)) });
    return qCreatedBy(id, EntityType.BODY);
}
// a + b + c (+ d) intersected, minus the blend body k: returns the sector tool (consumes the inputs)
function reSector(context is Context, id is Id, boxes is array, k is Query) returns Query
{
    opBoolean(context, id + "i", { "tools" : qUnion(boxes), "operationType" : BooleanOperationType.INTERSECTION });
    const q = qBodyType(qUnion(concatenateArrays([boxes, [qCreatedBy(id + "i", EntityType.BODY)]])), BodyType.SOLID);   // l62d MCP run 1: the survivor of an INTERSECTION is not found by its inputs' qCreatedBy alone
    setVariable(context, "gbgReStage", "sector " ~ size(evaluateQuery(context, q)) ~ " solids");
    if (size(evaluateQuery(context, q)) != 1) throw regenError("rib end: sector " ~ toString(id) ~ " is " ~ size(evaluateQuery(context, q)) ~ " solids");
    opBoolean(context, id + "k", { "tools" : k, "targets" : q, "operationType" : BooleanOperationType.SUBTRACTION });
    return q;
}
// the tools of ONE rib end: slot wall at world z = zw, material on the side s (+1 above, -1 below); body = the carrier before the latch cut
function ribEndTools(context is Context, id is Id, body is Query, zw is number, s is number) returns Query
{
    const ez = vector(0, 0, 1);  const D = dirD();
    const pr = QS(RE_FIT[0] + 1.06, RE_FIT[1] + 1.06, zw + s * 3.0);   // on the round, 45 deg between its rear and top tangents
    var cyl = undefined;  var rf = undefined;
    for (var f in evaluateQuery(context, qWithinRadius(qOwnedByBody(body, EntityType.FACE), pr * millimeter, 0.6 * millimeter)))
    {
        var sd = undefined;  try silent { sd = evSurfaceDefinition(context, { "face" : f }); }
        if (sd is Cylinder && abs(sd.radius / millimeter - SEAM_EDGE_R[0]) < 0.02) { cyl = sd;  rf = f; }
    }
    setVariable(context, "gbgReStage", "round " ~ (cyl != undefined));
    if (cyl == undefined) throw regenError("rib end z " ~ zw ~ ": no seam round (Cylinder R" ~ SEAM_EDGE_R[0] ~ ") within 0.6 of S " ~ r1(RE_FIT[0] + 1.06) ~ " " ~ r1(RE_FIT[1] + 1.06));
    const R = cyl.radius / millimeter;  const org = cyl.coordSystem.origin / millimeter;  var a = cyl.coordSystem.zAxis;
    const O = org + a * ((zw + s * R - org[2]) / a[2]);
    var nr = normalize(cross(D, leanV() + ez));  if (dot(nr, dirT()) < 0) nr = -nr;   // rear face (S t' = tP), outward
    const tP = SEAM_T[1] - SEAM;
    const er = dot(O - QS(20.0, tP, zw), nr) + R;
    setVariable(context, "gbgReStage", "rear off " ~ roundToPrecision(er, 4));
    if (abs(er) > 0.02) throw regenError("rib end z " ~ zw ~ ": the seam round is not tangent to the rear face S t' " ~ tP ~ " (off " ~ roundToPrecision(er, 3) ~ ")");
    var nt = undefined;  var nOther = 0;
    for (var f in evaluateQuery(context, qAdjacent(rf, AdjacencyType.EDGE, EntityType.FACE)))
    {
        var sd = undefined;  try silent { sd = evSurfaceDefinition(context, { "face" : f }); }
        if (!(sd is Plane)) { nOther += 1;  continue; }
        const tp = evFaceTangentPlane(context, { "face" : f, "parameter" : vector(0.5, 0.5) });
        if (abs(dot(tp.normal, a)) > 0.05 || dot(tp.normal, nr) > 0.9) continue;
        if (abs(dot(O - tp.origin / millimeter, tp.normal) + R) < 0.02) nt = tp.normal;
    }
    setVariable(context, "gbgReStage", "top " ~ (nt != undefined) ~ " nonplanar " ~ nOther);
    if (nt == undefined) throw regenError("rib end z " ~ zw ~ ": no planar top tangent to the seam round (" ~ nOther ~ " non-planar neighbours)");
    var et = normalize(cross(nt, ez));  if (dot(et, dirT()) > 0) et = -et;   // along the top x slot-wall edge, forward (-t')
    const sl = -s * ez;                                                       // toward the slot (the band side)
    if (dot(a, sl) < 0) a = -a;
    var m1 = normalize(cross(D, nr));  if (dot(m1, sl) < 0) m1 = -m1;
    var m2 = normalize(cross(et, nt));  if (dot(m2, sl) < 0) m2 = -m2;
    // T1: below O, behind O, in the band, above the plug face (S d' XD[1]); minus C1
    tipBox(context, id + "pa", XD[1], 40.0, -40.0, 20.0, zw - 20.0, zw + 20.0);
    opTransform(context, id + "pas", { "bodies" : qCreatedBy(id + "pa" + "b", EntityType.BODY), "transform" : shearS() });
    cylAx(context, id + "c1", O - D * 6.0, O + D * 0.5, R);
    const t1 = reSector(context, id + "t1", [hsBox(context, id + "h1a", O, -D, 2.5), hsBox(context, id + "h1b", O, nr, 2.5), hsBox(context, id + "h1c", O, m1, 2.5), qCreatedBy(id + "pa" + "b", EntityType.BODY)], qCreatedBy(id + "c1", EntityType.BODY));
    // TS: above O, behind O (Pi2), in the band (plane _|_ the round's axis); minus S1
    opSphere(context, id + "s1", { "center" : O * millimeter, "radius" : R * millimeter });   // world centre (fSphereS would shear it)
    const ts = reSector(context, id + "ts", [hsBox(context, id + "h2a", O, D, 2.5), hsBox(context, id + "h2b", O, -et, 2.5), hsBox(context, id + "h2c", O, a, 2.5)], qCreatedBy(id + "s1", EntityType.BODY));
    // T2: in front of O (to past the lip front), above O (top side), in the band; minus C2
    cylAx(context, id + "c2", O - et * 0.5, O + et * 1.5, R);
    const t2 = reSector(context, id + "t2", [hsBox(context, id + "h3a", O, et, 1.0), hsBox(context, id + "h3b", O, nt, 2.5), hsBox(context, id + "h3c", O, m2, 2.5)], qCreatedBy(id + "c2", EntityType.BODY));
    setVariable(context, "gbgReStage", "done");
    return qUnion([t1, ts, t2]);
}
function chFloor(t is number) returns number { return max(CH_FLOOR, XD[0] + XCLR + 0.11 * (t + 1.0) + CH_SKIN); }
function chT(d is number) returns number { return (d - CH_SKIN - XD[0] - XCLR) / 0.11 - 1.0; }    // t' where chFloor reaches d
// lane 27: the latch of lane 26 (two-part direct press, l26/final.py), cut into the carrier `body` (sheared, after its rounds) and
// built as separate parts. S frame, latched. Returns the button, bolt, tell, springs [bolt, button] and the parts to shear.
//   carrier: button WELL under the cap (skirt zone: floor = child face + 1.2; bar-head zone: floor CH_FLOOR) + 3 WEB SLOTS between 2
//     fixed ribs (t' RIB_T0..RIB_T1) + the TIP ZONE and BOLT CHANNEL (t' RIB_T1..bolt rear + CH_CLR), all open through the facet /
//     plug face; 2 snap RECESSES in the well's front wall (up-stop ledge); the TELL recess in the well's lower wall; the button
//     spring seat boss; the bolt spring guide post.
//   button: cap + skirt (bottom = floor + STROKE) + bar head + 3 webs + tip bar, spring bore, 2 snap arms (flex in t', in the layer
//     plane; printed z-up); its top = the facet itself (the prism cut by the uncut carrier: flush by construction).
//   bolt: 8 x 27 (t' x z) block + foot under the tip bar, 30 deg lead-in top, spring bore (teardrop up), front-top edge R1.5.
function latchX(context is Context, id is Id, body is Query) returns map
{
    stage(context, "latch: tools");
    const env = copyOf(context, id + "env", body);                       // the uncut carrier: the button's top = the facet
    const W = id + "w";                                                  // carrier cut tools (Q, sheared below)
    const z0 = STAD[1] - STAD[3] / 2 - STAD[2] - BTN_CLR;  const z1 = STAD[1] + STAD[3] / 2 + STAD[2] + BTN_CLR;   // lane 37: the stadium well's z ends
    // lane 47: front floor WELL_FLOOR_F to the rib, then the channel floor CH_FLOOR (S2)
    const wR = min(RIB_T0, PLATE_T1 + BTN_CLR);   // l59b: the well's rear wall = the plate's rear flat + BTN_CLR (under the trim ring)
    const well = [[30.0, BTN_T[0] - BTN_CLR], [WELL_FLOOR_F, BTN_T[0] - BTN_CLR], [WELL_FLOOR_F, RIB2[0]], [CH_FLOOR, RIB2[0]], [CH_FLOOR, wR], [30.0, wR]];
    dtPrism(context, W + "wl", well, z0, z1);
    // lane 37: the well is the stadium (+ BTN_CLR) in plan: the (d', t') profile prism cut to the stadium prism
    tzStadium(context, W + "ws", BTN_CLR, -12.0, 32.0);
    intersectInto(context, W + "wsi", solids(context, W + "wl"), qCreatedBy(W + "ws" + "ex", EntityType.BODY));
    // lane 37: the button spring now sits under the cap centre (t' -21), half over the bar zone (floor CH_FLOOR 3.7 > its seat 3.41):
    // a seat pocket (r SPR_BORE) down to the seat
    // lane 47: the RIB is left standing (cut out of the well tool), then per button spring: the lug pocket (forward of the well, under
    // the skin, from the front floor to the lug top + LUG_GAP) and the seat bore down to the carrier seat
    {
        tipBox(context, W + "rib", WELL_FLOOR_F - 1.0, RIB2[2], RIB2[0], RIB2[1], RIB2[3], RIB2[4]);
        opBoolean(context, W + "ribx", { "tools" : qCreatedBy(W + "rib" + "b", EntityType.BODY), "targets" : solids(context, W + "wl"), "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, solids(context, W + "wl"))) != 1) throw regenError("latch: the rib split the well tool");
    }
    for (var k = 0; k < 2; k += 1)
    {
        const z = BSP_Z[k];  const sd = bspSeat(z);  const hw = BSP_BORE + LUG_WALL;   // l59b: the chimney top is the ring seat (no lug-top + LUG_GAP roof)
        if (lugsOut()) tipBox(context, W + ("lp" ~ k), WELL_FLOOR_F, 30.0, LUG_T[0] - LUG_GAP, BTN_T[0] + 0.5, z - hw - LUG_GAP, z + hw + LUG_GAP);   // l59b: a CHIMNEY up to the ring seat (trimmed after the shear), was to top + LUG_GAP   // l53: none with the springs inside the oval
        cylAx(context, W + ("ls" ~ k), Q(sd, BSP_T, z), Q(WELL_FLOOR_F + 0.5, BSP_T, z), BSP_BORE);
    }
    // lane 31: the outer slots' z walls start at the WELL's walls (z0 / z1) where the well ends (CAP_T1 + BTN_CLR) and taper to the bolt
    // channel's (0.1 over t' -11.75..-5.35, 0.9 deg): the 0.1 step at the well's rear end left R0.5 rim pieces at the plate's rear
    // corners (t' -11.8, kit-off reachable, l30/edge_probe_ps1d.log); lane 29's step at the tip zone stays removed.
    for (var i = 0; i < size(WEBS); i += 1)   // lane 37: 2 plain slots (no tapered outer slots), from inside the stadium well
        tipBox(context, W + ("wsl" ~ i), WEB_FLOOR, webRoof(), WEB_SLOT_T0, RIB_T1 + 0.1, WEBS[i][0] - WEB_CLR, WEBS[i][1] + WEB_CLR);   // lane 47: roofed (no slot in the skin, #4)   // lane 29: raised floor (plug strength)
    for (var i = 0; i < size(WEBS); i += 1)   // l53 (drop-in rub 2.3 mm3, verify_dropin u 2..8): the roof left a 0.7 x 1.0 mm skin sliver over each web (t' -15.4..-14.4, d' 22.1..22.8, stl_l51 z 238 section) that the web must pass going in: open it from the oval's rear rim to the carrier's rear end (WEB_OPEN_T1); the slot mouth is the oval gap continued 1 mm over the web
        tipBox(context, W + ("wso" ~ i), webRoof() - 0.1, 30.0, BTN_T[1], WEB_OPEN_T1, WEBS[i][0] - WEB_CLR, WEBS[i][1] + WEB_CLR);
    // l59b: the snap-arm floor pockets are gone (no snap arms: the trim ring retains the button)
    dtPrism(context, W + "ch", [[CH_FLOOR, RIB_T1], [CH_FLOOR, chT(CH_FLOOR)], [chFloor(BOLT[1] + CH_CLR), BOLT[1] + CH_CLR], [30.0, BOLT[1] + CH_CLR], [30.0, RIB_T1]], BOLT[4] - CH_CLR, BOLT[5] + CH_CLR);   // lane 28: sloped floor
    // l59b: the old tell recess (TELL, well low wall) is replaced by TELL2 in the aperture's low wall (below)
    opTransform(context, W + "sh", { "bodies" : solids(context, W), "transform" : shearS() });
    stage(context, "latch: tools: W sheared");
    // ---- l59b C2 carrier tools (world, after the shear): chimneys trimmed under the ring seat, the low zone, the ring recess, the 2 ring
    // snap-leg slots, the TELL2 window + pocket (+ end dimples). Cut with the well (wc), before the opening-rim passes (which skip them).
    const C2W = id + "c2w";
    {
        const uc = c2EdgeU() - 0.05;   // the ring's rear clip (u)
        const ra = CAP2[2] + TRIM[4];   // aperture end radius (face)
        if (lugsOut()) for (var k = 0; k < 2; k += 1)
        {
            c2Prism(context, C2W + ("st" ~ k), 60.0, 60.0, 99.0, -30.0, TRIM[1]);   // everything above the ring seat
            opBoolean(context, C2W + ("stx" ~ k), { "tools" : solids(context, C2W + ("st" ~ k)), "targets" : solids(context, W + ("lp" ~ k)), "operationType" : BooleanOperationType.SUBTRACTION });
            if (size(evaluateQuery(context, solids(context, W + ("lp" ~ k)))) != 1) throw regenError("C2: chimney " ~ k ~ " is not one solid under the ring seat");
        }
        // l62d: the 4 rib ends (built rolling-ball R1.5 blend, cut with the well; the pre-pass / rim passes then find no edge there)
        if (RIB_END)
        {
            const ce = [[WEBS[0][0] - WEB_CLR, -1], [WEBS[0][1] + WEB_CLR, 1], [WEBS[1][0] - WEB_CLR, -1], [WEBS[1][1] + WEB_CLR, 1]];
            var nb = 0;
            for (var k = 0; k < size(ce); k += 1)
            {
                // a failed end is REPORTED (feature warning via gbgSkipped + gbgRibEnd) and its tools removed; the pre-pass / rim passes then
                // round it as before (R1 = the l61 state, listed in gbgLowR): visible, never silent
                try { ribEndTools(context, C2W + ("re" ~ k), body, ce[k][0], ce[k][1]);  nb += 1; }
                catch (e)
                {
                    warn(context, "rib end z " ~ ce[k][0] ~ " NOT built: " ~ toString(e));
                    try silent { opDeleteBodies(context, C2W + ("red" ~ k), { "entities" : qCreatedBy(C2W + ("re" ~ k), EntityType.BODY) }); }
                }
            }
            setVariable(context, "gbgRibEnd", "rib ends built " ~ nb ~ " of " ~ size(ce));
        }
        // low zone: t' >= LOWZ[0], z < LOWZ[1] the well is the aperture column only
        tipBox(context, C2W + "lz", -30.0, 40.0, LOWZ[0], PLATE_T1 + 1.0, 180.0, LOWZ[1]);
        opTransform(context, C2W + "lzs", { "bodies" : solids(context, C2W + "lz"), "transform" : shearS() });
        opBoolean(context, C2W + "lzx", { "tools" : c2Prism(context, C2W + "lzc", ra, CAP2[3], 99.0, -30.0, 40.0), "targets" : solids(context, C2W + "lz"), "operationType" : BooleanOperationType.SUBTRACTION });
        const nwl = size(evaluateQuery(context, solids(context, W + "wl")));
        opBoolean(context, C2W + "lzw", { "tools" : solids(context, C2W + "lz"), "targets" : solids(context, W + "wl"), "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, solids(context, W + "wl"))) != nwl) throw regenError("C2: the low zone split the well tool");
        // ring recess (the ring + TRIM[3] all round, flush: depth = the ring's thickness)
        c2Prism(context, C2W + "rc", ra + TRIM[0] + TRIM[3], CAP2[3], uc + TRIM[3], -5.0, TRIM[1]);
        // snap-leg slots (one per cap end): leg + flex room + clearance, and the catch recess under the ledge
        for (var k = 0; k < 2; k += 1)
        {
            const sg = k == 0 ? 1 : -1;  const vi = RHOOK[0] - RHOOK[5];  const vo = RHOOK[0] + RHOOK[1] + RHOOK[6];  const vh = RHOOK[0] + RHOOK[1] + RHOOK[3] + RHOOK[6];
            const sb = RHOOK[4] + RHOOK[3] + 0.5 + 0.3;   // hook bottom + 0.3
            c2Rect(context, C2W + ("hs" ~ k), -RHOOK[2] - RHOOK[6], RHOOK[2] + RHOOK[6], min(sg * vi, sg * vo), max(sg * vi, sg * vo), TRIM[1] - 0.01, sb);
            c2Rect(context, C2W + ("hr" ~ k), -RHOOK[2] - RHOOK[6], RHOOK[2] + RHOOK[6], min(sg * (vo - 0.01), sg * vh), max(sg * (vo - 0.01), sg * vh), RHOOK[4] - 0.05, sb);
        }
        // TELL2: window in the aperture's low wall (from inside the hole) and the strip pocket behind it, both on down to TELL2_INS
        const rs0 = ra + TELL2[4];  const ha = TELL2[0] / rs0;
        c2Sector(context, C2W + "tw", ra - 0.3, rs0 + 0.01, ha, TELL2[1], TELL2_INS);
        c2Sector(context, C2W + "tp", rs0 - 0.01, rs0 + TELL2[3] + 0.15, ha + 0.02, TELL2[1] - TELL2[5] - 0.15, TELL2_INS);
        for (var k = 0; k < 2; k += 1)   // end-wall dimples for the strip's end bumps (the strip clicks in at its final height)
        {
            const sg = k == 0 ? -1 : 1;  const rm = rs0 + TELL2[3] / 2;
            opSphere(context, C2W + ("td" ~ k), { "center" : c2SectorPt(rm, sg * (ha - (TELL_SNAP[0] - TELL_SNAP[1]) / rm), TELL2[1] - 1.5) * millimeter, "radius" : (TELL_SNAP[0] + 0.05) * millimeter });   // l59b run 2: concentric with the strip's bump (was on the pocket end wall: tell x carrier clash latched)
        }
    }
    // lane 30: the jog RIB on the well's z-high wall is made by NOT cutting it: the jog prism is subtracted from the well tool before the
    // carrier cut (B \ (W \ R) = (B \ W) u (R n B), the same solid). Lane 29 added R n env after the cut: on the L-HI collar the kernel
    // returned an EMPTY intersection of the overlapping rib and envelope (probe: both contain (d' 2..19, t' -23.1, z 257.4 / 257.9),
    // a direct INTERSECTION gave 0 bodies) and the union then threw BOOLEAN_BAD_INPUT at 'latch: carrier cuts' (both carrier tabs).
    if (JOG > 0)   // lane 37: no jog with the stadium button
    {
        const JR = id + "jr";
        tzPolyPrism(context, JR, jogPoly(z1, z1 + 0.3), -3.0, 30.0);   // lane 29: the jog outline (fs29d: straight ramps; fs29b box: 4 sharp corners; fs29c spline: rim rounds failed)
        opTransform(context, JR + "sh", { "bodies" : solids(context, JR), "transform" : shearS() });   // built after the W tools are sheared (lane 30: built before them, the tell-recess tipBox and the W shear threw 'Execution error')
        const nw = size(evaluateQuery(context, solids(context, W + "wl")));
        opBoolean(context, JR + "x", { "tools" : solids(context, JR), "targets" : solids(context, W + "wl"), "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, solids(context, W + "wl"))) != nw) throw regenError("latch: the jog rib split the well tool");
    }
    stage(context, "latch: tools: web slots");
    // lane 31: the 2 tapered outer web slots (tzPolyPrism after the W shear, sheared on their own: lane 30 saw a tzPolyPrism built before
    // the W shear make the shear throw)
    const WT = id + "wt";
    if (size(WEBS) == 3)   // lane 37: the 3-web layout only (2 webs: plain slots above)
    {
        const i2 = size(WEBS) - 1;
        if (PLATE)
        {
            tzPolyPrism(context, WT + "s0", [[RIB_T0 - 0.1, z0], [CAP_T1 + BTN_CLR, z0], [RIB_T1 + 0.1, BOLT[4] - CH_CLR], [RIB_T1 + 0.1, WEBS[0][1] + WEB_CLR], [RIB_T0 - 0.1, WEBS[0][1] + WEB_CLR]], WEB_FLOOR, 30.0);
            tzPolyPrism(context, WT + "s2", [[RIB_T0 - 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, BOLT[5] + CH_CLR], [CAP_T1 + BTN_CLR, z1], [RIB_T0 - 0.1, z1]], WEB_FLOOR, 30.0);
        }
        else
        {   // lane 32: no plate: the outer slots taper from the well walls at the well's end (RIB_T0 - 0.1) to the bolt channel's
            tzPolyPrism(context, WT + "s0", [[RIB_T0 - 0.1, z0], [RIB_T1 + 0.1, BOLT[4] - CH_CLR], [RIB_T1 + 0.1, WEBS[0][1] + WEB_CLR], [RIB_T0 - 0.1, WEBS[0][1] + WEB_CLR]], WEB_FLOOR, 30.0);
            tzPolyPrism(context, WT + "s2", [[RIB_T0 - 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, WEBS[i2][0] - WEB_CLR], [RIB_T1 + 0.1, BOLT[5] + CH_CLR], [RIB_T0 - 0.1, z1]], WEB_FLOOR, 30.0);
        }
        opTransform(context, WT + "sh", { "bodies" : solids(context, WT), "transform" : shearS() });
    }
    stage(context, "latch: tools: flag channel");
    // lane 33: tell-flag channel (the stem's swept path, from the well top), head cavity, and the window up through the collar top
    const TC = id + "tfc";
    if (TF_ON)   // lane 47: no flag
    {
        const h0 = TF_WIN[1] + TF_G;  const h1 = h0 + TF_L;
        tipBox(context, TC + "ch", h0 - STROKE - TF_C, h1 + TF_C, TF_T[0], TF_ST + TF_C, TF_FOOT + 1.0, TF_HZ[0] - 0.19);   // lane 37: from inside the stadium well (z1 - 0.5 was above its top at the stem)
        tipBox(context, TC + "cv", h0 - STROKE - TF_C, h1 + TF_C, TF_T[0], TF_T[1], TF_HZ[0] - 0.2, TF_HZ[1] + 0.3);
        tzPolyPrism(context, TC + "wn", [[TF_T[0], TF_HZ[1] + 0.29], [TF_T[1], TF_HZ[1] + 0.29], [TF_T[1], 320.0], [TF_T[0] - (320.0 - TF_HZ[1] - 0.29) * tan(TF_CH * degree), 320.0]], TF_WIN[0], TF_WIN[1]);
        opTransform(context, TC + "sh", { "bodies" : solids(context, TC), "transform" : shearS() });
    }
    stage(context, "latch: carrier cuts");
    opBoolean(context, id + "wc", { "tools" : qUnion([solids(context, W), qBodyType(qCreatedBy(WT, EntityType.BODY), BodyType.SOLID), solids(context, C2W)]), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });   // lane 36: the flag channel (TC) is cut AFTER the opening-rim rounds (below)
    // seats: button spring boss (floor -> CSPR[2]), bolt spring guide post (channel floor -> BPOST[1]), united with the carrier
    const SE = id + "se";
    cylAx(context, SE + "b", Q(bspSeat(BSP_Z[0]) - 0.3, BSP_T, BSP_Z[0]), Q(BSP_PIN[1], BSP_T, BSP_Z[0]), BSP_PIN[0]);   // lane 47: guide pins up the 2 button springs (seat -> BSP_PIN[1])
    cylAx(context, SE + "g", Q(bspSeat(BSP_Z[1]) - 0.3, BSP_T, BSP_Z[1]), Q(BSP_PIN[1], BSP_T, BSP_Z[1]), BSP_PIN[0]);
    cylAx(context, SE + "p", Q(chFloor(BSPR[0]) - 0.3, BSPR[0], BSPR[1]), Q(BPOST[1], BSPR[0], BSPR[1]), BPOST[0]);   // lane 28: from the sloped floor (it stuck 0.5 out of the plug's inner face into the wing)
    opTransform(context, SE + "sh", { "bodies" : qUnion([solids(context, SE + "b"), solids(context, SE + "g"), solids(context, SE + "p")]), "transform" : shearS() });
    opBoolean(context, SE + "u", { "tools" : qUnion([body, solids(context, SE + "b"), solids(context, SE + "g"), solids(context, SE + "p")]), "operationType" : BooleanOperationType.UNION });
    // l59 (9b): the 4 short (L 2.5) convex edges at the web-slot fronts (t' RIB_T0, d' ~22.5, z at the slot walls) took only R1 in
    // pass 2 (l59b MCP run 2: their ends met the pass-1 rim fillets). Rounded FIRST here, R1.5 edge by edge (expert order: short
    // edges before the rim that rolls over them). An edge that refuses R1.5 is left for pass 1 / 2 and still shows in gbgLowR.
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
        var nOk = 0;  var nCh = 0;  var k = 0;  var diag = "";
        for (var e in rf)
        {
            k += 1;
            if (size(evaluateQuery(context, e)) == 0) continue;
            if (attempt(context, id + ("rf" ~ k), function(sid) { opFillet(context, sid + "f", { "entities" : e, "radius" : 1.5 * millimeter, "tangentPropagation" : true }); })) { nOk += 1;  continue; }
            // MCP run 5: R1.5 alone failed on all 4: try the edge WITH its convex neighbours (one fillet: no vertex blend between two rounds)
            var ch = [e];
            for (var n in evaluateQuery(context, qAdjacent(e, AdjacencyType.VERTEX, EntityType.EDGE)))
            { var c = false;  try silent { c = evEdgeConvexity(context, { "edge" : n }) == EdgeConvexityType.CONVEX; }  if (c) ch = append(ch, n); }
            if (attempt(context, id + ("rc" ~ k), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(ch), "radius" : 1.5 * millimeter, "tangentPropagation" : true }); })) { nCh += 1;  continue; }
            if (k == 1)   // one failing edge described: its faces' S boxes (diagnosis for the next lane)
                for (var f in evaluateQuery(context, qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE)))
                {
                    var bx = "?";  try silent { const bb = evBox3d(context, { "topology" : f });  const a = toS(bb.minCorner / millimeter);  const b = toS(bb.maxCorner / millimeter);  bx = "d " ~ r1(a[0]) ~ ".." ~ r1(b[0]) ~ " t " ~ r1(a[1]) ~ ".." ~ r1(b[1]) ~ " z " ~ r1(a[2]) ~ ".." ~ r1(b[2]) ~ " A " ~ r1(evArea(context, { "entities" : f }) / millimeter ^ 2); }
                    diag = diag ~ " [face " ~ bx ~ "]";
                }
        }
        setVariable(context, "gbgRibFront", "rib-front pre-pass R1.5 on " ~ nOk ~ " alone + " ~ nCh ~ " as a chain, of " ~ size(rf) ~ diag);
    }
    // facet opening rim (cap outline + the web-slot tops in front of the mouth): R1.5 (finger-reachable)
    stage(context, "latch: opening rim");
    var rim = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        var q = [0, 0, 0];  var cv = false;
        try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "opening-rim edge scan" ~ " " ~ toString(err), e); }
        if (!cv) continue;
        if (c2InRing(QS(q[0], q[1], q[2]), 0.4)) continue;   // l59b: under the trim ring / its flush seam: never rounded
        if (q[0] > skinD(q[1], q[2]) - 0.6 && q[1] > BTN_T[0] - 2.0 && q[1] < BOLT[0] && q[2] > z0 - 1.5 && q[2] < z1 + 1.5) rim = append(rim, e);   // lane 39: relative to the skin   // lane 28: + the web-slot / rib-end / tip-zone edges on the plug face up to the bolt (scr28c: 8 left sharp at t' -14.7..-12.9)
    }
    var skRim1 = "";  try silent { skRim1 = getVariable(context, "gbgSkipped"); }   // l52d: pass 1 failures are retried by pass 2 (RIM_REAR_RS), which reports what is left (gbgSkipped) and any fallback radius (gbgLowR)
    const rimR = size(rim) > 0 ? roundEdgesR(context, id + "rim", rim, "button opening rim", 1, [1.5, 1.0]) : 0;   // batch, then edge by edge (each failure reported with its place)
    setVariable(context, "gbgSkipped", skRim1);   // l52d: fs47i warned "5 of 8 edges could not take R1" although pass 2 rounded them (mesh: R~0.5 at t' -15.5, stl_l51)
    if (size(rim) == 0) warn(context, "button opening rim: no edges found");
    // lane 28: a second pass over the opening (scr28d: 10 edges at the rib fronts t' -14.7 and the channel z ends on the plug face
    // were still >= 30 deg after the rim batch): every convex edge >= 10 deg left in the opening box, R1.5 / 1.0 / 0.5 edge by edge
    {
        var rim2 = [];
        for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
        {
            var q = [0, 0, 0];  var cv = false;
            try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "opening-rim pass 2 scan" ~ " " ~ toString(err), e); }
            if (cv && c2InRing(QS(q[0], q[1], q[2]), 0.4)) continue;   // l59b: under the trim ring
            if (!cv || !((q[0] > skinD(q[1], q[2]) - 1.6 || (q[0] > skinD(q[1], q[2]) - 3.5 && q[1] < BTN_T[0] + 1.5)) && q[1] > BTN_T[0] - 2.0 && q[1] < BOLT[0] && q[2] > z0 - 1.5 && q[2] < z1 + 1.5)) continue;   // lane 29: + from d' 16.0 at the front wall (its top edge lies on the crease round at d' ~16.8)
            var a = -1;  try { a = edgeDihedral(context, e); } catch (err) { guardFail(context, "dihedral (opening-rim pass 2)" ~ " " ~ toString(err), e); }
            if (a < 0 || a >= 10) rim2 = append(rim2, e);
        }
        if (size(rim2) > 0) roundEdgesR(context, id + "rim2", rim2, "button opening rim pass 2", 1, RIM_REAR_RS);
        stage(context, "latch: opening rim pass 2: " ~ size(rim2) ~ " edges");
    }
    // lane 36: the flag channel + head cavity + window, cut AFTER both opening-rim passes. Cut before them (lanes 33-35), the rim
    // fillets on the well mouth ran into the well ceiling beside the channel (d' 17.4..19.5) in 0.3-0.8 mm slivers no radius could take
    // (l35 gbgSkipped: rim 1 edge < R1, pass 2: 4 < R0.5 at t' -19..-25, z 257.8). The channel's own edges at the ceiling are at
    // d' <= 17.4: latch-inside (button flush), rounded where possible by collar round 3 (carrier, after latchX).
    stage(context, "latch: flag channel cut (after the rim)");
    if (TF_ON) opBoolean(context, id + "tcx", { "tools" : solids(context, TC), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    // lane 33: the tell window's top rim (finger-reachable on the collar top): R1.5 / 1.0 / 0.5 edge by edge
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

    // ---- BUTTON (Q, sheared at the end) ----
    stage(context, "latch: button");
    const B = id + "bt";
    // lane 47: skirt bottom = the front floor + STROKE (the fin; its rear face bears on the rib), bar behind it
    const bp = [[30.0, BTN_T[0]], [WELL_FLOOR_F + STROKE, BTN_T[0]], [WELL_FLOOR_F + STROKE, RIB2[0] - FIN_CLR], [BAR_D[0], RIB2[0] - FIN_CLR], [BAR_D[0], PLATE_T1], [30.0, PLATE_T1]];   // l59b: rear flat PLATE_T1 (was the oval's rear BTN_T[1])
    dtPrism(context, B + "sk", bp, min(BTN_Z[0], STAD[1] - STAD[3] / 2 - STAD[2]) - 0.5, max(BTN_Z[1], STAD[1] + STAD[3] / 2 + STAD[2]) + 0.5);   // lane 47: the oval's full z (228..260)
    // lane 37: cap + skirt + bar = the stadium in plan (the webs and the tip block stay outside it, behind)
    tzStadium(context, B + "st", 0, -12.0, 32.0);
    intersectInto(context, B + "sti", solids(context, B + "sk"), qCreatedBy(B + "st" + "ex", EntityType.BODY));
    // lane 33 (lead decision 2026-11-26, plate conflict): the cap ends at BTN_T[1] -15.0 (<= the lip start -13.8 - 1: l33/lip_start_ps1d.log,
    // no pinch under the lip) and the web TOPS rise flush with the facet (the button is trimmed to the uncut carrier below: top = d'
    // 19.5, was BAR_D[1] 19.2): the 3 slot mouths in front of the mouth read as one surface with hairline gaps (lane 28's fallback).
    // The fixed ribs already run full height. Under the wing the web tops clear the mouth wall (d' 19.85) by 0.35.
    for (var i = 0; i < size(WEBS); i += 1) tipBox(context, B + ("wb" ~ i), WEB_FLOOR + STROKE + 0.2, PATCH_D + 1.0, PLATE_T1 - 0.65, WEB_T[1], WEBS[i][0], WEBS[i][1]);   // l59b: from 0.65 inside the plate's rear flat (was WEB_T[0] - 1.5)   // lane 37: from 1.5 inside the stadium (its rear arc is at t' -15.0..-15.4 over the webs)   // lane 29: bottom raised with the slot floor
    if (PLATE) tipBox(context, B + "pl", PATCH_D - CAP_TH, 30.0, BTN_T[1] - 0.5, CAP_T1, BTN_Z[0], BTN_Z[1]);   // lane 29: the cap PLATE over the slot mouths (top = the facet, below)
    tipBox(context, B + "tb", TIP[2], BAR_D[1], TIP[0], TIP[1], BTN_Z[0], BTN_Z[1]);                 // tip bar (over the foot)
    tipBox(context, B + "tp", BAR_D[0], TIP[2] + 0.01, TIP[0], JAW[0], BTN_Z[0], BTN_Z[1]);          // lane 28: front plate
    tipBox(context, B + "tj", BAR_D[0], JAW[1], JAW[0] - 0.01, TIP[1], BTN_Z[0], BTN_Z[1]);          // lane 28: jaw (under the foot)
    opTransform(context, B + "sh", { "bodies" : solids(context, B), "transform" : shearS() });
    const bq = solids(context, B);
    opBoolean(context, B + "u", { "tools" : bq, "operationType" : BooleanOperationType.UNION });
    const button = one(context, bq, "button");
    intersectInto(context, B + "top", button, copyOf(context, B + "ec", env));   // the cap's top = the facet (flush)
    // ---- l59b C2: the plate is cut flush with the cap in the low zone, sunk C2_FREE under the ring everywhere under the ring, and the
    // domed cap (dome + face-aligned R roll-off, walls along d') rises through the ring's aperture
    {
        const C2B = id + "c2b";
        tipBox(context, C2B + "lz", -30.0, 40.0, LOWZ[0] - BTN_CLR, PLATE_T1 + 1.0, 180.0, LOWZ[1] + BTN_CLR);   // the plate zone only (the tip block / jaw at t' > -5.3 reach z 230.5)
        opTransform(context, C2B + "lzs", { "bodies" : solids(context, C2B + "lz"), "transform" : shearS() });
        opBoolean(context, C2B + "lzx", { "tools" : c2Prism(context, C2B + "lzc", CAP2[2], CAP2[3], 99.0, -30.0, 40.0), "targets" : solids(context, C2B + "lz"), "operationType" : BooleanOperationType.SUBTRACTION });
        c2Prism(context, C2B + "rz", CAP2[2] + TRIM[4] + TRIM[0] + TRIM[3], CAP2[3], c2EdgeU() - 0.05 + TRIM[3], -10.0, TRIM[1] + C2_FREE);
        opBoolean(context, C2B + "x", { "tools" : qUnion([solids(context, C2B + "lz"), solids(context, C2B + "rz")]), "targets" : button, "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) != 1) throw regenError("C2: the low / ring-zone cut left the button in " ~ size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) ~ " pieces");
        const cap = c2Cap(context, C2B + "cap", TRIM[1] + C2_FREE + 2.0);
        opBoolean(context, C2B + "u", { "tools" : qUnion([button, cap]), "operationType" : BooleanOperationType.UNION });
        if (size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) != 1) throw regenError("C2: the cap did not join the plate");
    }
    // lane 47: the 2 spring LUGS (forward under the skin) and the notch over the rib
    {
        const LG = id + "lg";
        for (var k = 0; k < 2; k += 1)
        {
            const z = BSP_Z[k];  const top = bspSeat(z) + BSP_INST + LUG_ROOF;  const hw = BSP_BORE + LUG_WALL;
            if (lugsOut()) tipBox(context, LG + ("l" ~ k), WELL_FLOOR_F + STROKE, top, LUG_T[0], LUG_T1, z - hw, z + hw);   // l59b: rear LUG_T1 (clear of the low-zone wall)   // l53: inside the oval the skirt itself carries the spring tops
            // l62d (print, 9b): the button prints on its -t' side with the lug fronts (t' LUG_T[0]) on the bed, 3.2 below the plate front:
            // the plate front hung unsupported (print_audit_l61: 83 mm2, span 4.9). The lugs now run up to the plate top: built to
            // LUG_TOP_C2 and trimmed by the ring-zone prism below (= the plate top plane, C2_FREE under the ring, as the plate), so the
            // plate front bridges lug to lug (z gap <= 8.4, both ends on a lug) and the lug tops continue the plate top (52.6 deg in print).
            // Inside the chimneys (which rise to the ring underside), under the ring: nothing visible changes.
            if (lugsOut() && LUG_TOP_C2 > top) tipBox(context, LG + ("p" ~ k), top - 0.5, LUG_TOP_C2, LUG_T[0], LUG_T1, z - hw, z + hw);
        }
        if (lugsOut())
        {
            opTransform(context, LG + "sh", { "bodies" : solids(context, LG), "transform" : shearS() });
            // l62d: the raised lugs are cut to the plate top (the ring zone above TRIM[1] + C2_FREE), exactly as the plate was
            const rzL = c2Prism(context, LG + "rz", CAP2[2] + TRIM[4] + TRIM[0] + TRIM[3], CAP2[3], c2EdgeU() - 0.05 + TRIM[3], -10.0, TRIM[1] + C2_FREE);
            opBoolean(context, LG + "rzx", { "tools" : rzL, "targets" : qUnion([qCreatedBy(LG + "p0" + "b", EntityType.BODY), qCreatedBy(LG + "p1" + "b", EntityType.BODY)]), "operationType" : BooleanOperationType.SUBTRACTION });
            opBoolean(context, LG + "u", { "tools" : qUnion([button, solids(context, LG)]), "operationType" : BooleanOperationType.UNION });
        }
        tipBox(context, LG + "n", WELL_FLOOR_F, RIB2[2] + STROKE + 0.1, RIB2[0] - FIN_CLR - 0.01, RIB2[1] + RIB_NOTCH, RIB2[3] - RIB_NOTCH, RIB2[4] + RIB_NOTCH);
        opTransform(context, LG + "nsh", { "bodies" : qCreatedBy(LG + "n" + "b", EntityType.BODY), "transform" : shearS() });
        opBoolean(context, LG + "nx", { "tools" : qCreatedBy(LG + "n" + "b", EntityType.BODY), "targets" : button, "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) != 1) throw regenError("latch: the lugs / rib notch left the button in " ~ size(evaluateQuery(context, qBodyType(button, BodyType.SOLID))) ~ " pieces");
    }
    // l59b: the DISH is gone (C2: the cap top is the DOME, owner 'a bulge, not an odd oval')
    // spring bore + snap arms (slot behind each arm, z gaps beside it; the hook is added back)
    const BC = id + "bc";
    for (var k = 0; k < 2; k += 1)   // lane 47: the 2 button-spring bores in the lugs (top = seat + BSP_INST), end-coil grip at the top
    {
        const z = BSP_Z[k];  const tp = bspSeat(z) + BSP_INST;
        tdHole(context, BC + ("sb" ~ k), Q(WELL_FLOOR_F + STROKE - 1.0, BSP_T, z), Q(tp - SPR_GRIP[1], BSP_T, z), BSP_BORE, vector(0, 0, -1));
        tdHole(context, BC + ("sg" ~ k), Q(tp - SPR_GRIP[1] - 0.1, BSP_T, z), Q(tp, BSP_T, z), SPR_GRIP[0], vector(0, 0, -1));
    }
    // l59b: NO snap arms (lead 2026-12-01: the trim ring retains the button: the plate and the lugs are wider than the aperture)
    opTransform(context, BC + "sh", { "bodies" : solids(context, BC), "transform" : shearS() });
    opBoolean(context, BC + "x", { "tools" : solids(context, BC), "targets" : button, "operationType" : BooleanOperationType.SUBTRACTION });
    const btn = one(context, button, "button");
    // lane 33: socket for the tell flag's foot in the z-high face (+ 2 detent dimples in its d' walls)
    const TK = id + "tfk";
    if (TF_ON)
    {
        const h0 = TF_WIN[1] + TF_G;  const h1 = h0 + TF_L;  const tc = (TF_T[0] + TF_C + TF_ST) / 2;
        tipBox(context, TK + "s", h0 - 0.1, h1 + 0.1, TF_T[0] + TF_C - 0.1, TF_ST + 0.1, TF_FOOT - 0.1, BTN_Z[1] + 1.0);
        opTransform(context, TK + "sh", { "bodies" : solids(context, TK), "transform" : shearS() });
        fSphereS(context, TK + "d0", Q(h0 - TF_SNAP[1] + TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0] + 0.05);   // lane 35: after the shear
        fSphereS(context, TK + "d1", Q(h1 + TF_SNAP[1] - TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0] + 0.05);
        opBoolean(context, TK + "x", { "tools" : solids(context, TK), "targets" : btn, "operationType" : BooleanOperationType.SUBTRACTION });
    }
    // cap top perimeter (finger-reachable): R1.5
    var cpe = [];
    for (var e in evaluateQuery(context, qOwnedByBody(btn, EntityType.EDGE)))
    {
        var q = [0, 0, 0];  var cv = false;                              // lane 27: an odd edge must not fail the build (BAD_GEOMETRY on scr27g)
        try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "cap-edge scan" ~ " " ~ toString(err), e); }
        if (!cv) continue;
        if (c2InRing(QS(q[0], q[1], q[2]), 0.4)) continue;   // l59b: the cap's rim is rounded in c2Cap; the plate is under the ring
        if ((q[0] > skinD(q[1], q[2]) - 1.5 || (q[0] > skinD(q[1], q[2]) - 3.5 && q[1] < BTN_T[0] + 1.5)) && q[1] < WEB_T[1] + 0.1) cpe = append(cpe, e);   // lane 39: relative to the skin   // lane 33: + the flush web tops (to the web ends)   // lane 29: + the cap's FRONT edge (it lies on the crease round at d' ~17: never selected, a 53 deg edge, l29/latch_reach_scr29d.log)   // the cap + plate only (webs / tip bar sit inside the plug slots); lane 29: + the plate
    }
    const cpR = size(cpe) > 0 ? roundEdgesR(context, id + "cpr", cpe, "button cap edge", 1, [1.5, 1.0]) : 0;

    // ---- BOLT ----
    stage(context, "latch: bolt");
    const BL = id + "bl";
    const dRear = BOLT[3] - (BOLT[1] - BOLT[0] - 1.5) * tan(LEAD * degree);   // lead-in from the front-top (after the R1.5) to the rear face
    const bRise = chT(BOLT[2] - STROKE - 0.2);                          // lane 28: the underside rises with the channel floor from here
    // l52d (item 9): with CH_SKIN 1.25 the rise starts at t' -3.7, in front of the bolt (BOLT[0] -2): the underside is then ONE line
    // from (chFloor(BOLT[0]) + STROKE + 0.2) at the front (13.09 vs 12.9) to the rear point (pressed clearance >= 0.2 all along, l52d/chcalc)
    const bF = max(BOLT[2], chFloor(BOLT[0]) + STROKE + 0.2);
    const bUnder = bRise > BOLT[0] + 0.05 ? [[BOLT[2], bRise]] : [];
    dtPrism(context, BL + "b", concatenateArrays([[[bF, BOLT[0]], [BOLT[3], BOLT[0]], [BOLT[3], BOLT[0] + 1.5], [dRear, BOLT[1]], [chFloor(BOLT[1]) + STROKE + 0.2, BOLT[1]]], bUnder]), BOLT[4], BOLT[5]);
    tipBox(context, BL + "f", FOOT[2], FOOT[1], FOOT[0], BOLT[0] + 0.01, BOLT[4], BOLT[5]);       // lane 28: the captured foot
    opTransform(context, BL + "sh", { "bodies" : solids(context, BL), "transform" : shearS() });
    const blq = solids(context, BL);
    opBoolean(context, BL + "u", { "tools" : blq, "operationType" : BooleanOperationType.UNION });
    const bolt = one(context, blq, "bolt");
    tdHole(context, BL + "sb", Q(BOLT[2] - 1.0, BSPR[0], BSPR[1]), Q(BSPR[2] - SPR_GRIP[1], BSPR[0], BSPR[1]), SPR_BORE, vector(0, 0, 1));
    tdHole(context, BL + "sg", Q(BSPR[2] - SPR_GRIP[1] - 0.1, BSPR[0], BSPR[1]), Q(BSPR[2], BSPR[0], BSPR[1]), SPR_GRIP[0], vector(0, 0, 1));   // lane 32: end-coil grip
    // lane 35: the grip tool (BL + "sg") was never sheared or cut: it stayed in the kit as a loose unnamed body ('Part 11' / 'Part 32')
    opTransform(context, BL + "sbs", { "bodies" : qUnion([solids(context, BL + "sb"), solids(context, BL + "sg")]), "transform" : shearS() });
    opBoolean(context, BL + "sbx", { "tools" : qUnion([solids(context, BL + "sb"), solids(context, BL + "sg")]), "targets" : bolt, "operationType" : BooleanOperationType.SUBTRACTION });
    // bolt tip edges (the pocket end: front-top edge + the top's z ends) R1.5
    var be = [];
    for (var e in evaluateQuery(context, qOwnedByBody(bolt, EntityType.EDGE)))
    {
        var q = [0, 0, 0];  var cv = false;                              // lane 27: an odd edge must not fail the build (BAD_GEOMETRY on scr27g)
        try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "bolt-tip edge scan" ~ " " ~ toString(err), e); }
        if (!cv) continue;
        if (q[0] > XD[1] + 0.5) be = append(be, e);
    }
    const bR = size(be) > 0 ? roundEdgesR(context, BL + "r", be, "bolt tip edges", 1, [1.5, 1.0]) : 0;

    // ---- l59b TELL2 (orange strip in the APERTURE's z-low wall under the ring, bent to the end arc, set back TELL2[4]; window s
    // TELL2[1..2]): latched the cap's low wall covers the window; pressed REL the window shows orange. End bumps click into the pocket's
    // end-wall dimples (TELL_SNAP: r, proud past the end face). In through the aperture below the window, then slid up +d'.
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
    // ---- lane 33: TELL FLAG (orange; stem + head; foot detent bumps on its d' faces; prints flat on its -t' face) ----
    const TFG = id + "tfg";
    if (TF_ON)
    {
        const h0 = TF_WIN[1] + TF_G;  const h1 = h0 + TF_L;  const tc = (TF_T[0] + TF_C + TF_ST) / 2;
        tipBox(context, TFG + "h", h0, h1, TF_T[0] + TF_C, TF_T[1] - TF_C, TF_HZ[0], TF_HZ[1]);
        tipBox(context, TFG + "s", h0, h1, TF_T[0] + TF_C, TF_ST, TF_FOOT, TF_HZ[0] + 0.01);
        opTransform(context, TFG + "sh", { "bodies" : solids(context, TFG), "transform" : shearS() });
        fSphereS(context, TFG + "b0", Q(h0 - TF_SNAP[1] + TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0]);   // lane 35: after the shear
        fSphereS(context, TFG + "b1", Q(h1 + TF_SNAP[1] - TF_SNAP[0], tc, TF_FOOT + 1.2), TF_SNAP[0]);
        opBoolean(context, TFG + "u", { "tools" : solids(context, TFG), "operationType" : BooleanOperationType.UNION });
    }
    const flag = TF_ON ? one(context, solids(context, TFG), "tell flag") : qNothing();

    // ---- l59b TRIM RING (GBG-SP-TR-r5c, printed face-down in the collar colour): the aperture (cap + TRIM[4]) offset TRIM[0] on the face,
    // clipped 0.05 in front of the face's rear edge, TRIM[1] thick along d', top = the carrier's skin (flush; it follows the collar
    // rounds near its front edge); aperture along d' with the face-aligned R DOME[2] rim; 2 snap legs (one per cap end) along d' into
    // the carrier slots (hook catch at s RHOOK[4], lead-in 45 deg). Pressed on along -d' AFTER the button: it is the plate's up-stop
    // kit-off and makes the button captive.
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
            // the hook: (v, s) profile on the plane u = -RHOOK[2] (2D = (v, x - SKIN_X) before the shear), extruded across u, sheared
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
    // ---- SPRINGS (reference tubes at their installed lengths: bolt 22.0, button 14.59) ----
    const SP = id + "sp";
    cylAx(context, SP + "b", Q(chFloor(BSPR[0]), BSPR[0], BSPR[1]), Q(BSPR[2], BSPR[0], BSPR[1]), SPR_B[0] / 2);
    cylAx(context, SP + "bi", Q(chFloor(BSPR[0]) - 1, BSPR[0], BSPR[1]), Q(BSPR[2] + 1, BSPR[0], BSPR[1]), SPR_ID / 2);
    cylAx(context, SP + "c", Q(bspSeat(BSP_Z[0]), BSP_T, BSP_Z[0]), Q(bspSeat(BSP_Z[0]) + BSP_INST, BSP_T, BSP_Z[0]), SPR_B[0] / 2);   // lane 47: 2 button springs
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
// lane 47: rounded rect [d0, d1, z0, z1, r] -> rounded-polygon corners (counter-clockwise from the child-bottom corner)
function rectCorners(d0 is number, d1 is number, z0 is number, z1 is number, r is number) returns array
{
    const rr = min(r, min(d1 - d0, z1 - z0) / 2 - 0.05);
    return [[d0, z0, rr], [d1, z0, rr], [d1, z1, rr], [d0, z1, rr]];
}
// l56d: the collar stations: the hold outline from COL_NOSE_T0 to the last hold station, then the wing outline (no front blend)
function colStations(zs is number) returns array
{
    var cs = [{ "t" : COL_NOSE_T0, "cs" : colHold() }];
    for (var t in COL_HOLD_TS) cs = append(cs, { "t" : t, "cs" : colHold() });
    for (var t in COL_OUT_T) cs = append(cs, { "t" : t, "cs" : COL_OUT });
    return cs;
}
// l56d: the NOSE CUTTER (Q, unsheared, solids under id): everything in front of the front face t' COL_FRONT_T, with the face's top /
// bottom corners rounded R COL_NOSE_R (cylinders along d', tangent COL_NOSE_UP above / below the outline's z range, so they meet
// the roof at >= 50 deg instead of tangent), extruded over d' -60..60. Bands above / below the outline and behind COL_NOSE_TR
// close the region without touching the collar.
function colNoseCutter(context is Context, id is Id, zs is number) returns Query
{
    const tf = zs < 0 ? COL_FRONT_T[1] : COL_FRONT_T[0];
    var z0 = 1e9;  var z1 = -1e9;  for (var p in COL_OUT) { z0 = min(z0, p[1]);  z1 = max(z1, p[1]); }
    const zb = z0 - COL_NOSE_UP;  const zt = z1 + COL_NOSE_UP;  const R = COL_NOSE_R;  const tr = COL_NOSE_TR;  const k = R * (1 - sqrt(0.5));
    if (tf + R >= tr - 1 || zt - R <= zb + R) throw regenError("collar nose cutter: COL_FRONT_T " ~ tf ~ " / COL_NOSE_R " ~ R ~ " do not fit");
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(Q(-60.0, 0, 0) * millimeter, dirD(), dirT()) });   // 2D = (t', z)
    const pa = [[-90.0, zb - 40.0], [-90.0, zt + 40.0], [tr, zt + 40.0], [tr, zt], [tf + R, zt]];
    for (var i = 0; i + 1 < size(pa); i += 1)
        skLineSegment(sk, "l" ~ i, { "start" : vector(pa[i][0], pa[i][1]) * millimeter, "end" : vector(pa[i + 1][0], pa[i + 1][1]) * millimeter });
    skArc(sk, "at", { "start" : vector(tf + R, zt) * millimeter, "mid" : vector(tf + k, zt - k) * millimeter, "end" : vector(tf, zt - R) * millimeter });
    skLineSegment(sk, "lf", { "start" : vector(tf, zt - R) * millimeter, "end" : vector(tf, zb + R) * millimeter });
    skArc(sk, "ab", { "start" : vector(tf, zb + R) * millimeter, "mid" : vector(tf + k, zb + k) * millimeter, "end" : vector(tf + R, zb) * millimeter });
    const pb = [[tf + R, zb], [tr, zb], [tr, zb - 40.0], [-90.0, zb - 40.0]];   // ends at pa[0]: one closed loop
    for (var i = 0; i + 1 < size(pb); i += 1)
        skLineSegment(sk, "m" ~ i, { "start" : vector(pb[i][0], pb[i][1]) * millimeter, "end" : vector(pb[i + 1][0], pb[i + 1][1]) * millimeter });
    skSolve(sk);
    opExtrude(context, id + "ex", { "entities" : qSketchRegion(id + "sk"), "direction" : dirD(), "endBound" : BoundingType.BLIND, "endDepth" : 120.0 * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
    const q = solids(context, id);
    if (size(evaluateQuery(context, q)) != 1) throw regenError("collar nose cutter: " ~ size(evaluateQuery(context, q)) ~ " solids (expected 1)");
    return q;
}
// lane 47 (S3): the hold outline = COL_OUT with its child side on the D3b plane line (+ COL_D3B_IN)
function colHold() returns array
{
    var k = [];
    for (var j = 0; j < size(COL_OUT); j += 1)
    {
        const p = COL_OUT[j];
        k = append(k, (j == 0 || j == size(COL_OUT) - 1) ? [COL_D3B[0] + COL_D3B[1] * p[1] + COL_D3B_IN, p[1], p[2]] : p);
    }
    return k;
}
// lane 47: COL_N points [d', z] round a rounded polygon (corners [d, z, r], counter-clockwise), uniform in arc length, starting where
// the path crosses z = mid-height on its +d' (parent) side
function rpolyPts(cs is array, n is number) returns array
{
    const m = size(cs);
    var segs = [];   // [kind 0 line / 1 arc, length, a, b | centre, r, a0, a1]
    var t1s = [];  var t2s = [];  var cen = [];  var rad = [];  var ang = [];
    for (var i = 0; i < m; i += 1)
    {
        const p = vector(cs[i][0], cs[i][1]);  const pa = vector(cs[(i + m - 1) % m][0], cs[(i + m - 1) % m][1]);  const pb = vector(cs[(i + 1) % m][0], cs[(i + 1) % m][1]);
        const u1 = normalize(pa - p);  const u2 = normalize(pb - p);
        const th = acos(max(-1, min(1, dot(u1, u2)))) / 2;               // half the corner angle (radian value)
        const r = cs[i][2];  const L = r / tan(th);
        t1s = append(t1s, p + u1 * L);  t2s = append(t2s, p + u2 * L);
        const cc = p + normalize(u1 + u2) * (r / sin(th));  cen = append(cen, cc);  rad = append(rad, r);
        const a0 = atan2((p + u1 * L - cc)[1], (p + u1 * L - cc)[0]);  var a1 = atan2((p + u2 * L - cc)[1], (p + u2 * L - cc)[0]);
        var da = (a1 - a0) / radian;  while (da < 0) da += 2 * PI;  while (da > 2 * PI) da -= 2 * PI;   // counter-clockwise turn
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
    // start: the first line segment going UP across zm (the parent side, counter-clockwise)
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
// lane 47: ONE loft through closed fitted splines (stations { t, cs }), sketched in Q on planes normal to t' (sheared by the caller)
function colLoft(context is Context, id is Id, st is array)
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
// Built on the LEFT side; `wing` = the left wing X (or the mirrored copy of the right one). zs = +1 LOW, -1 HIGH.
export function buildCarrierX(context is Context, id is Id, wing is Query, drop is number, zs is number, showCarbon is boolean) returns map
{
    const zp = C - zs * drop;
    stage(context, "carrier: plug");
    const plug = plugBody(context, id + "plug", PLUG_T0, 0.0, false);
    const K = id + "pk";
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
        cylAx(context, id + ("pn" ~ i) + "h", PW(nd + 2.0, PIN_Z[i]), PW(XD[1] + 1.0, PIN_Z[i]), PIN_BR);   // lane 37: M3
        hexRibsR(context, id + ("pn" ~ i) + "n", vector(0, 0, 0) + PW((XD[0] - 2.0 + nd + NUT_T + 0.2) / 2, PIN_Z[i]), pinAxis(1), PIN_NUT_AF, nd + NUT_T + 0.2 - (XD[0] - 2.0), 30);   // lane 32: both flats facing +-t' (t' extent 4.0: clear of the plug's rear face)
    }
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
    opTransform(context, id + "pks", { "bodies" : qUnion([solids(context, K), plug]), "transform" : shearS() });
    opBoolean(context, id + "pkc", { "tools" : solids(context, K), "targets" : plug, "operationType" : BooleanOperationType.SUBTRACTION });
    opBoolean(context, id + "pnc", { "tools" : qUnion([solids(context, id + "pn0"), solids(context, id + "pn1")]), "targets" : plug, "operationType" : BooleanOperationType.SUBTRACTION });

    // ---- collar + button lobe = ONE loft (lane 9, button B), arm + tenon (world) ----
    // Sections normal to t' from the nose (t' -41) to t' -14 (into the wing; the rear is then trimmed by COL_REAR = an exact
    // >= 0.25 gap to the wing's front, no boolean with the wing). The parent side is trimmed by the |x| = KIT_XMAX plane
    // (ONE flat face carried forward); the button sits flush in it.
    stage(context, "carrier: collar loft");
    // lane 47: the old rounded-rect stations (nose, -38.5, -33, -27, COL_T0; lanes 14 / 38 / 39) are replaced by the 6-corner stations below
    // lane 47: the collar = ONE closed-spline loft (colLoft): the front stations above (rounded rects as before), then the wing outline
    colLoft(context, id + "col", colStations(zs));   // l56d: the hold section carried forward, then the nose cut (colNoseCutter)
    opBoolean(context, id + "ncx", { "tools" : colNoseCutter(context, id + "ncut", zs), "targets" : solids(context, id + "col"), "operationType" : BooleanOperationType.SUBTRACTION });
    if (size(evaluateQuery(context, solids(context, id + "col"))) != 1) throw regenError("collar: the nose cut left " ~ size(evaluateQuery(context, solids(context, id + "col"))) ~ " solids");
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
    // lane 34: the tenon joins AFTER the rear / parent-face trims: lane 27's NECK move put the rear plane through the tenon tip (the +y
    // face cut back to y +2 over x_e - 13 .. - 6: the +y pin bores lay open, carbon_skin -3.6). The tenon sits inside the depth
    // piece's sleeve (hidden), so no collar trim applies to it.
    const oq = qUnion([solids(context, id + "col"), solids(context, id + "arm")]);
    opBoolean(context, id + "ou", { "tools" : oq, "operationType" : BooleanOperationType.UNION });
    const outer = one(context, oq, "collar + arm");
    stage(context, "carrier: arm root (before the trims, lane 9)");
    var rootE = [];
    for (var e in evaluateQuery(context, qIntersection([qOwnedByBody(outer, EntityType.EDGE), qAdjacent(qCreatedBy(id + "arm", EntityType.FACE), AdjacencyType.EDGE, EntityType.EDGE)])))
        if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONCAVE && size(evaluateQuery(context, qIntersection([qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE), qCreatedBy(id + "ten", EntityType.FACE)]))) == 0) rootE = append(rootE, e);   // lane 8: not round the tenon (hidden in the depth piece)
    const rr = size(rootE) > 0 ? roundEdgesR(context, id + "ar", rootE, "arm root round", 1, zs > 0 ? ARM_ROOT_RS : [ROOT_R, 2.0, 1.5]) : 0;
    // the wing's front at the mouth (for the round box below)
    const f1 = rayS(context, wing, XD[0] - XCLR - 0.3, -60.0, XZC, 0, 1);
    const f2 = rayS(context, wing, XD[1] + XCLR + 0.3, -60.0, XZC, 0, 1);
    if (f1 == undefined || f2 == undefined) throw regenError("Side pad X: the wing's front at the mouth was not found");
    const tCut = min(f1[1], f2[1]) - 0.3;
    stage(context, "carrier: rear plane + parent face");
    {
        // rear trim: everything behind t' = a + b d' + c z (normal n in Q), then the parent-face trim |x| >= KIT_XMAX (world)
        // lane 47: the SEAM prism (Q, sheared): everything behind the wing face's two levels minus SEAM (the LO arm: old plane)
        const tC = SEAM_T[0] - SEAM;  const tP = SEAM_T[1] - SEAM;
        dtPrism(context, id + "rp", [[-90.0, SEAM_ARM_T], [SEAM_ARM_D, SEAM_ARM_T], [SEAM_ARM_D, tC], [SEAM_DSTEP[0], tC], [SEAM_DSTEP[1], tP], [90.0, tP], [90.0, 80.0], [-90.0, 80.0]], 100.0, 420.0);
        opTransform(context, id + "rpt", { "bodies" : solids(context, id + "rp"), "transform" : shearS() });
        const o = Q(XDC, tC, XZC);  const n = dirT();
        fCuboid(context, id + "xt", { "corner1" : v3(POD_ON ? KIT_XMAX : SKIN_X, -400, -400), "corner2" : v3(400, 400, 800) });   // lane 46: the A face (the skin cut makes the flush skin outside the pod)   // lane 39: the skin (was KIT_XMAX)
        // lane 27: the button FACET = the plug's parent face plane d' PATCH_D carried forward until it meets the |x| KIT_XMAX face
        // (everything at d' > PATCH_D goes: behind the crease the x face is outside it, in front of it the x trim already cut it)
        if (FACET_ON) sBox(context, id + "pt", PATCH_D, 80.0, -80.0, 40.0, 150.0, 350.0);   // lane 47: no facet trim
        // lane 37 (D-sp-012 A1, owner 'a nice round groove like the pommel'): the collar's REAR rolls into the neck at the top ('ear')
        // and the bottom: R COL_ROLL quarter rounds made by cutting (box minus a cylinder along d'), not by fillets (fs37a: an R3-4
        // fillet of the rear perimeter failed: the ring narrows to 0 where it meets the facet; fs37b: extra loft sections broke the
        // collar rounds upstream). d' >= -2.2 only (the LO arm passes the rear plane at d' < -2); the child side keeps its ring (the
        // button-well floor = child face + 1.2) and the parent side is the facet (= the plug face). Rolls only remove material.
        // lane 46: the roll cutters (lane 37 A1) are gone: the loft carries the roll (COL_DL)
        const v0 = evVolume(context, { "entities" : outer }) / millimeter ^ 3;
        const bb = evBox3d(context, { "topology" : solids(context, id + "rp") });
        stage(context, "trim: outer " ~ r1(v0) ~ " mm3, rear tool box " ~ toString(bb.minCorner / millimeter) ~ ".." ~ toString(bb.maxCorner / millimeter) ~ ", plane o " ~ toString(o) ~ " n " ~ toString(n));
        opBoolean(context, id + "trm", { "tools" : qUnion([solids(context, id + "rp"), solids(context, id + "xt"), qCreatedBy(id + "pt" + "b", EntityType.BODY)]), "targets" : outer, "operationType" : BooleanOperationType.SUBTRACTION });
        var vs = "";
        for (var b in evaluateQuery(context, qBodyType(qUnion([outer, qCreatedBy(id + "col", EntityType.BODY), qCreatedBy(id + "arm", EntityType.BODY), qCreatedBy(id + "ten", EntityType.BODY)]), BodyType.SOLID))) vs = vs ~ r1(evVolume(context, { "entities" : b }) / millimeter ^ 3) ~ " ";
        stage(context, "trim: after " ~ vs);
    }
    {
        const tq = qBodyType(qCreatedBy(id + "ten", EntityType.BODY), BodyType.SOLID);
        if (size(evaluateQuery(context, tq)) != 1) throw regenError("Side pad X: the tenon is not one solid before its union (" ~ size(evaluateQuery(context, tq)) ~ ")");
        opBoolean(context, id + "tnu", { "tools" : qUnion([outer, tq]), "operationType" : BooleanOperationType.UNION });
    }
    const growRoute = "seam " ~ SEAM ~ " (rear t' " ~ (SEAM_T[0] - SEAM) ~ " / " ~ (SEAM_T[1] - SEAM) ~ " at d' " ~ SEAM_DSTEP[0] ~ "/" ~ SEAM_DSTEP[1] ~ "; spline loft to the wing outline, child hold to t' " ~ COL_EXT_T ~ ")";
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
    // lane 39 (D-sp-016): the skin cut on the whole carrier in front of SKIN_T (the plug's front, t' -22.3.., stood up to 1.3 over the
    // skin plane in front of the crease) WITH the R SKIN_R crease blend (skinCutter), before the collar rounds
    {
        const SK = id + "skc";
        const pre = POD_ON ? copyOf(context, SK + "pre", body) : qNothing();   // lane 46: the uncut carrier for the pod (D-sp-020)
        const cut = skinCutter(context, SK);
        const v0 = evVolume(context, { "entities" : body }) / millimeter ^ 3;
        opBoolean(context, SK + "c", { "tools" : cut, "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
        // scratch fs39a: the carrier's transient query died in this cut (0 solids): re-find it by its point among this carrier's
        // solids; any other piece the cut left is a crumb (deleted; > 5 mm3 warns with its volume)
        const all = evaluateQuery(context, qSubtraction(qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID), pre));   // lane 46: not the pod's source copy
        const main = evaluateQuery(context, qContainsPoint(qUnion(all), QS(15.0, -8.0, 228.0) * millimeter));
        var vs = "";  for (var b in all) vs = vs ~ " " ~ r1(evVolume(context, { "entities" : b }) / millimeter ^ 3);
        if (size(main) != 1) throw regenError("Side pad X: after the skin cut " ~ size(main) ~ " carrier solids hold the plug point (solids:" ~ vs ~ ")");
        var crumbs = [];  var cv = 0;
        for (var b in all) if (size(evaluateQuery(context, qIntersection([b, main[0]]))) == 0) { crumbs = append(crumbs, b);  cv += evVolume(context, { "entities" : b }) / millimeter ^ 3; }
        if (size(crumbs) > 0) { if (cv > 5) warn(context, "skin cut left " ~ size(crumbs) ~ " loose pieces (" ~ r1(cv) ~ " mm3)");  opDeleteBodies(context, SK + "dcr", { "entities" : qUnion(crumbs) }); }
        body = main[0];
        if (POD_ON) body = podJoin(context, SK + "pod", body, pre);   // lane 46 (D-sp-020): the raised pod round the button
        stage(context, "skin cut: carrier " ~ r1(v0) ~ " -> " ~ r1(evVolume(context, { "entities" : body }) / millimeter ^ 3) ~ " mm3 (solids" ~ vs ~ ")");
    }
    const rollR = "loft-carried (l41 iii)";   // lane 46
    stage(context, "carrier: pod rounds");
    const podR = podRounds(context, id + "pdr", body);
    // child-safe rounds on the collar / neck / trim (before the latch cuts)
    stage(context, "carrier: collar rounds");
    var ce = convexInK(context, body, [-40.0, 30.0, -44.0, tCut + 1.0, 165.0, COL_Z1], 1, id);   // lane 27: + the neck cut on the LO arm (d' to -38, z to 171)   // lane 12: + 1.0 (the lip ring's outer back edge, t' to -14.2 on the parent side)
    if (KIT_CONTROL && size(ce) > 0)
    {
        // lane 17 negative control: skip the WHOLE collar round (leaving one edge out of the batch did not work: the fillet's tangent
        // propagation rounded it with its neighbours), so its edges stay sharp; the kit re-check must list them
        var where = "";
        for (var e in ce) { const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  where = where ~ " (" ~ r1(o[0]) ~ " " ~ r1(o[1]) ~ " " ~ r1(o[2]) ~ ")"; }
        setVariable(context, "gbgCtl", "KIT_CONTROL: collar round skipped, " ~ size(ce) ~ " edges left sharp at" ~ where);
        ce = [];
    }
    var ceA = [];  var ceC = [];                                          // lane 27: the neck cut on the arm (d' < -2) rounds on its own
    // lane 39: no crease filter: the crease is cut (skinCutter); the collar's rear-face edges next to it must take the collar round (MCP stub)
    var ceR = [];                                                         // lane 47: the collar's rear (seam) edges: R SEAM_EDGE_R after the rest
    for (var e in ce) { var q = [0, 0, 0];  try { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "collar/arm split" ~ " " ~ toString(err), e); }  if (q[1] > SEAM_T[0] - SEAM - 0.6) ceR = append(ceR, e); else if ((q[0] < -2.0 && q[0] < COL_OUT[0][0] - 0.5) || q[2] < 195.0) ceA = append(ceA, e); else ceC = append(ceC, e); }
    const cr = size(ceC) > 0 ? roundEdgesR(context, id + "cr", ceC, "collar round", 1, [3.0, 2.5, 2.0, 1.5]) : 0;
    var seamR = 0;
    {
        var rq = [];   // re-scan: the collar round re-made the rear loop
        for (var e in convexInK(context, body, [-40.0, 30.0, -44.0, tCut + 1.0, 165.0, COL_Z1], 1, id)) { var q = [0, 0, 0];  try { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "seam edge scan" ~ " " ~ toString(err), e); }  if (q[1] > SEAM_T[0] - SEAM - 0.6) rq = append(rq, e); }
        if (KIT_CONTROL) rq = [];
        seamR = size(rq) > 0 ? roundEdgesR(context, id + "csr", rq, "collar seam edge", 1, SEAM_EDGE_R) : 0;
        if (size(rq) == 0) warn(context, "collar seam edge: no rear edges found");
    }
    // lane 28 (lead decision 3): the crease between the |x| face and the button facet: ONE soft round (largest that works), AFTER the
    // collar round (lane 30: and BEFORE the arm-side neck-cut round, below) (lane 27 filleted it first: the |x| face's top / bottom edges at t' -37 (z 268 / 217) then could not take R1.5)
    // lane 39: the crease round is CUT by skinCutter (before the collar rounds); here only a check that no sharp crease is left
    stage(context, "carrier: facet crease (cut R" ~ SKIN_R ~ ")");
    var crease = [];   // a SHARP crease = an edge on both planes, 25..50 deg (the 37 deg crease), longer than 5 (MCP stub: the rear-face edges beside the blend also lie on both planes)
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
        if (isCrease(context, e)) { var a = -1;  var l = 0;  try { a = edgeDihedral(context, e);  l = evLength(context, { "entities" : e }) / millimeter; } catch (err) { guardFail(context, "skin crease check" ~ " " ~ toString(err), e); }  if (a > 25 && a < 50 && l > 5) crease = append(crease, e); }
    const crR = size(crease) == 0 ? SKIN_R : 0;
    if (size(crease) > 0) warn(context, "skin crease: " ~ size(crease) ~ " SHARP crease edges left (x " ~ SKIN_X ~ " x facet d' " ~ PATCH_D ~ ") on the carrier drop " ~ drop ~ " " ~ (zs > 0 ? "LO" : "HI"));
    // lane 30: the arm-side neck-cut round AFTER the crease: on the HI carriers one of its edges (S d' -2.6 t' -20 z 284.6, 87.5 deg)
    // shares a vertex with the crease and its round took the crease with it ('no crease edge found' on both HI carriers per side since
    // lane 28; staged in scratch fs30h: crease edges 3 before the collar round, 3 after it, 0 after this round)
    const crA = size(ceA) > 0 ? roundEdgesR(context, id + "cra", ceA, "neck cut on the arm round", 1, [2.0, 1.5]) : 0;
    // lane 28 (decision 3, attempt 2): the crease fillet's ends meet the collar rounds in new SHARP edges (scr28b: 22 left >= 10 deg at
    // z ~205-211 / 283-301 + the arm-side neck cut at x ~115): round every convex edge >= 10 deg left in the collar box, once
    {
        var post = [];
        for (var e in convexInK(context, body, [-40.0, 30.0, -44.0, tCut + 1.0, 165.0, COL_Z1], 1, id))
        {
            var a = -1;  try { a = edgeDihedral(context, e); } catch (err) { guardFail(context, "dihedral (collar round 2)" ~ " " ~ toString(err), e); }
            if (a < 0 || a >= 10) post = append(post, e);
        }
        if (KIT_CONTROL) post = [];                                       // the negative control leaves the collar sharp: pass 2 must not hide it
        if (size(post) > 0) roundEdgesR(context, id + "cr2", post, "collar round 2 (after the crease)", 1, [1.5, 1.0]);
        stage(context, "collar round 2: " ~ size(post) ~ " edges");
    }
    // ---- lane 27: the latch (well, bar slot, bolt channel; button, bolt, tell, springs)
    const lt = latchX(context, id + "lx", body);
    // lane 36: collar round 3 (after the latch cuts): the flag channel / head cavity / window and the outer web slots leave convex
    // edges >= 10 deg in the collar box (l35: 23, the D1 re-check below listed them). Same set as the re-check (latch-inside edges
    // apart), R1.5 / 1.0 / 0.5 edge by edge; convex rounds only remove material, so no latch / flag clearance shrinks. Failures warn.
    {
        var post3 = [];
        for (var e in convexInK(context, body, [-40.0, 30.0, -44.0, tCut + 1.0, 165.0, COL_Z1], 1, id))
        {
            var qe = [0, 0, 0];  try { qe = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "edge midpoint (collar round 3)" ~ " " ~ toString(err), e); }
            if (qe[0] < skinD(qe[1], qe[2]) - 0.6 && qe[1] > BTN_T[0] - 1.5 && qe[2] > BTN_Z[0] - 3.0 && qe[2] < BTN_Z[1] + 3.0) continue;   // latch-inside: as the re-check
            if (c2InRing(QS(qe[0], qe[1], qe[2]), 0.4)) continue;   // l59b: under the trim ring (its slots, chimneys, tell pocket) / the ring's flush seam
            var a = -1;  try { a = edgeDihedral(context, e); } catch (err) { guardFail(context, "dihedral (collar round 3)" ~ " " ~ toString(err), e); }
            if (a < 0 || a >= 10) post3 = append(post3, e);
        }
        if (KIT_CONTROL) post3 = [];                                      // the negative control leaves the collar sharp: pass 3 must not hide it
        if (size(post3) > 0) roundEdgesR(context, id + "cr3", post3, "collar round 3 (after the latch cuts)", 1, [1.5, 1.0, 0.5]);
        stage(context, "collar round 3: " ~ size(post3) ~ " edges");
    }
    // lane 17: kit-side D1 RE-CHECK (lane 16's wing fix, applied to the carrier): after the rounds, any convex edge >= 10 deg left
    // in the collar / neck / facet zone is a WARNING with its location (KIT_CONTROL skips the round: this must then warn). Lane 27:
    // the latch's INSIDE edges (below the facet in the well / slots, d' < PATCH_D - 0.6 in the latch box) are not finger-reachable
    // with the button flush and are counted apart.
    var nIn = 0;
    stage(context, "carrier: collar D1 re-check");
    {
        var left = [];  var where = "";
        for (var e in convexInK(context, body, [-40.0, 30.0, -44.0, tCut + 1.0, 165.0, COL_Z1], 1, id))
        {
            const qe = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);   // (convexIn returned it: it evaluated there)
            if ((qe[0] < skinD(qe[1], qe[2]) - 0.6 && qe[1] > BTN_T[0] - 1.5 && qe[2] > BTN_Z[0] - 3.0 && qe[2] < BTN_Z[1] + 3.0) || c2InRing(QS(qe[0], qe[1], qe[2]), 0.4)) { nIn += 1;  continue; }   // l59b: + under the trim ring
            var a = -1;  try { a = edgeDihedral(context, e); } catch (err) { guardFail(context, "dihedral (collar D1 re-check)" ~ " " ~ toString(err), e); }
            if (a >= 0 && a < 10) continue;
            left = append(left, e);
            const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;
            if (size(left) <= 12) where = where ~ " (" ~ r1(o[0]) ~ " " ~ r1(o[1]) ~ " " ~ r1(o[2]) ~ " " ~ round(a) ~ " deg)";
        }
        if (size(left) > 0) warn(context, "collar D1 re-check: " ~ size(left) ~ " convex edges >= 10 deg still SHARP:" ~ where);
    }

    // M5 x 20 DIN 7991 (reference), M5 nuts (reference), flush cone caps (printed, crush-rib stem in the Ø5.5 hole)
    var screws = [];  var nuts = [];  var caps = [];
    for (var i = 0; i < 2; i += 1)
    {
        const z = PIN_Z[i];  const d = dO[i];  const nd = d - PIN_LEN;
        fCone(context, id + ("sh" ~ i), { "bottomCenter" : PW(d - PIN_HEAD_K, z) * millimeter, "topCenter" : PW(d - 0.05, z) * millimeter, "bottomRadius" : PIN_SHANK_R * millimeter, "topRadius" : PIN_HEAD_R * millimeter });
        cylAx(context, id + ("ss" ~ i), PW(nd, z), PW(d - PIN_HEAD_K + 0.1, z), PIN_SHANK_R);
        opBoolean(context, id + ("su" ~ i), { "tools" : qUnion([solids(context, id + ("sh" ~ i)), solids(context, id + ("ss" ~ i))]), "operationType" : BooleanOperationType.UNION });
        hexPrismR(context, id + ("nt" ~ i), vector(0, 0, 0) + PW(nd + NUT_T / 2, z), pinAxis(1), PIN_NUT_AF, NUT_T, 30);   // lane 32: = the pocket (flats +-t')
        cylAx(context, id + ("nh" ~ i), PW(nd - 1, z), PW(nd + NUT_T + 1, z), PIN_SHANK_R);
        opBoolean(context, id + ("nx" ~ i), { "tools" : solids(context, id + ("nh" ~ i)), "targets" : solids(context, id + ("nt" ~ i)), "operationType" : BooleanOperationType.SUBTRACTION });
        fCone(context, id + ("ck" ~ i), { "bottomCenter" : PW(d - CSK_H, z) * millimeter, "topCenter" : PW(d - 0.05, z) * millimeter, "bottomRadius" : PIN_BR * millimeter, "topRadius" : (PIN_BR + CSK_H - 0.05) * millimeter });
        cylAx(context, id + ("cm" ~ i), PW(d - CSK_H - 3.0, z), PW(d - CSK_H + 0.1, z), PIN_BR - 0.1);   // lane 16: stem 5.0 -> 3.0 (it reached into the plug's path: up to 0.37 deep at phi -3; cut 1.3 still 0.14, cut 2.0 clears: l16/capsweep16_ca99.log)
        cylAx(context, id + ("cb" ~ i), PWt(d - CSK_H - 2.5, z, PIN_BR - 0.1), PWt(d - CSK_H, z, PIN_BR - 0.1), 0.25);
        opBoolean(context, id + ("cu" ~ i), { "tools" : qUnion([solids(context, id + ("ck" ~ i)), solids(context, id + ("cm" ~ i)), solids(context, id + ("cb" ~ i))]), "operationType" : BooleanOperationType.UNION });
        screws = append(screws, solids(context, id + ("sh" ~ i)));  nuts = append(nuts, solids(context, id + ("nt" ~ i)));  caps = append(caps, solids(context, id + ("ck" ~ i)));
    }
    // tenon nut, pins
    tenonCuts(context, id + "tcut", body, xe, zp);
    var carbon = [];
    if (showCarbon)
    {
        for (var i = 0; i < size(TPIN); i += 1)
            cylAx(context, id + ("cf2" ~ i), vector(xe + TPIN_X0, YAX + TPIN[i][0], zp + TPIN[i][1]), vector(xe + TPIN_X0 + PIN_L, YAX + TPIN[i][0], zp + TPIN[i][1]), 1.0);
        carbon = evaluateQuery(context, qUnion([solids(context, id + "cf20"), solids(context, id + "cf21"), solids(context, id + "cf22"), solids(context, id + "cf23")]));
    }
    setVariable(context, "gbgCarrier", "collar " ~ growRoute ~ ", seam edge R" ~ seamR ~ ", rear roll " ~ rollR ~ ", pod [" ~ podR ~ "], facet crease R" ~ crR ~ ", collar R" ~ cr ~ " (" ~ size(ce) ~ " edges), arm root R" ~ rr ~ ", mouth cut t' " ~ r1(tCut) ~ ", pin faces d' " ~ roundToPrecision(dO[0], 2) ~ "/" ~ roundToPrecision(dO[1], 2) ~ ", " ~ lt.info ~ ", latch inside edges not rounded " ~ nIn);
    return { "carrier" : body, "button" : lt.button, "bolt" : lt.bolt, "tell" : lt.tell, "trim" : lt.trim, "flag" : lt.flag, "springs" : lt.springs, "screws" : screws, "nuts" : nuts, "caps" : caps,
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
function pinHoles(context is Context, id is Id, wing is Query, sx is number) { pinHolesR(context, id, wing, sx, true); }
// l58w: roundRims false = the spot-face rim edges are returned (wing lite rounds them in its own group, with a named error)
function pinHolesR(context is Context, id is Id, wing is Query, sx is number, roundRims is boolean) returns array
{
    var allRims = [];
    var tools = [];
    var info = "";
    var sfs = [];
    var meas = [];   // lane 47 (#5): pass 1 measures both pins, pass 2 builds with ONE rim radius (both rings the same size)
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
        // lane 19 (owner, r5c review: 'the outer hole is not aligned with the inner one', 'an odd shape of a hole'): the 45 deg flare
        // cone about the pin axis met the face -- tilted ~6 deg to the axis -- on a circle ~0.9 off the axis (toward the rear).
        // Now the flare is ONE smooth loft: land circle (r SF_R, normal to the axis) -> a circle of radius SF_RO lying in the plane
        // fitted to the uncut face at r SF_RO (24 rays, centred on the pin axis) -> a parallel circle SF_H3 above it. The rim
        // therefore meets the face on a circle centred on the axis; the land stays a full flat ring normal to the axis.
        var c0 = 0;  var gx = 0;  var gy = 0;  var nfp = 0;
        for (var k = 0; k < 24; k += 1)
        {
            const a = k * PI / 12 * radian;
            const hk = evRaycast(context, { "entities" : wing, "ray" : line((cw + ax * 40 + (up * cos(a) + vv * sin(a)) * SF_RO) * millimeter, -ax) });
            if (size(hk) > 0) { const sh = 40 - hk[0].distance / millimeter;  c0 += sh;  gx += sh * cos(a);  gy += sh * sin(a);  nfp += 1; }
        }
        if (nfp < 24) throw regenError("Side Pad Wing X: spot-face rim off the face at the pin z " ~ z ~ " (" ~ nfp ~ "/24 rays)");
        c0 = c0 / 24;  gx = gx / (12 * SF_RO);  gy = gy / (12 * SF_RO);  // plane s = c0 + gx X + gy Y (X along up, Y along vv)
        const nf = normalize(ax - up * gx - vv * gy);
        if (c0 - land < 0.2) throw regenError("Side Pad Wing X: spot-face plane below the land at the pin z " ~ z);
        // lane 47 (audit #5, owner 'outer ring off-centre'): the rim circle is centred where the VIEW line through the land centre
        // (world x = the parent's view) meets the face plane, so land and rim are concentric seen from the parent side.
        // Its radius holds the screw head's path (r PIN_HEAD_R + 0.3 along the axis, an ellipse 1 / cos(tilt) long in the face plane):
        // R = max(SF_RO, offset + (PIN_HEAD_R + 0.3) / cos(tilt) + 0.2), the larger of the two pins for both.
        const c2a = cw + ax * c0;  const lc = cw + ax * land;
        const vx = vector(sx, 0, 0);                                         // the parent's view (world x; MCP C: nf is ~ the axis on the bulge, so the view is NOT nf)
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
        // countersink cone (from the land)
        const ca = cw + ax * (land - CSK_H);  const cb = cw + ax * (land + 0.5);
        fCone(context, id + ("k" ~ i), { "bottomCenter" : ca * millimeter, "topCenter" : cb * millimeter, "bottomRadius" : PIN_BR * millimeter, "topRadius" : (PIN_BR + CSK_H + 0.5) * millimeter });
        // hole + rounded entry, revolved
        const rh = PIN_BR;                                                   // lane 37: M3 (was M5_CLEAR / 2)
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
        tdHole(context, id + ("td" ~ i), cw + ax * x0, cw + ax * (land - CSK_H), rh, vector(0, 0, 1));   // from inside the socket: no end cap in the bore; lane 19: ends at the countersink's bottom (it ran out through the cone: a point at 12 o'clock)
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
        "button" : "GBG-SP-BT-r5c button", "bolt" : "GBG-SP-BL-r5c bolt", "tell" : "GBG-SP-TS-r5c tell strip (orange)", "trim" : "GBG-SP-TR-r5c trim ring", "flag" : "GBG-SP-TF-r5c tell flag (orange)",
        "depth" : "GBG-SP-DP-" ~ depthCode(xs) ~ "-" ~ tiltCode(cfg.deg, s) ~ "-r5c depth piece",
        "pad" : "GBG-SP-PD-r5c pad shell", "ring" : "GBG-SP-RG-r5c clip ring" };
    var jobs = [];
    if (cfg.engrave)
    {
        // carrier: plug's inner face (d' -1.5 side) at mid height, hidden in the socket
        // lane 36 (owner: "have it or not, but no in between"; >= 3 mm characters, >= 1 mm margin on ONE clean hidden face): NO carrier
        // engraving. Lane 35's ran out of the socket past the mouth and across the band relief (partial, broken). The plug's inner face
        // (d' 2.5, l36/engrave_face_*.log depth map) is flat only on t' -6.0..-2.5 (3.5 wide) and -13.5..-11.5: a 3 mm text + 2 x 1 mm
        // margin needs 5. The part number is in the STL / file name and PRINT_GUIDE.
        const xb = shellXi(PS_Y, xs) + SHELL_T;
        var o = vector(xb, (DV_FRONT + FOOT_Y[1]) / 2 + 1, car.zp);  var n = vector(-1, 0, 0);
        if (cfg.deg != 0) { o = (rot * (o * millimeter)) / millimeter;  n = rot.linear * n; }
        // lane 36: NO depth-piece engraving: it was 2.6 mm high (< the owner's 3 mm minimum) and its face is not checked clean
        if (false) jobs = append(jobs, [dp, o, vector(0, 1, 0), n, "DP-" ~ depthCode(xs) ~ "-" ~ tiltCode(cfg.deg, s) ~ " r5c", 2.6]);
        // lane 37 (owner "whole or none"; l37 engrave_any.py): the 5 mm text at y 10 lay on the shell's curved flank (the face falls
        // 1.7 mm across it): 5 of 9 glyph walls 0.07-0.29 deep = PARTIAL. Now 4 mm text at y 42, z zc - 12, where the inner face is
        // flattest (the superellipse apex y YC_REF 34 .. 50, l37 depth map: 87.40-87.49), on the face's own TANGENT plane there
        // (raycast + face normal), so the 0.4 depth is full on every glyph.
        var op = vector(shellXi(42, xs) - 10, 42, zc - 12);  var ud = vector(1, 0, 0);  var tu = vector(0, 1, 0);
        if (cfg.deg != 0) { op = (rot * (op * millimeter)) / millimeter;  ud = rot.linear * ud;  tu = rot.linear * tu; }
        const ph = evRaycast(context, { "entities" : pad, "ray" : line(op * millimeter, ud) });
        if (size(ph) == 0) throw regenError("Side pad X: pad engraving face not found");
        const pn = evFaceTangentPlane(context, { "face" : ph[0].entity, "parameter" : ph[0].parameter }).normal;
        const np = dot(pn, ud) > 0 ? -pn : pn;                                            // out of the face, toward the child (-x on the left)
        jobs = append(jobs, [pad, ph[0].intersection / millimeter, normalize(tu - np * dot(tu, np)), np, "PD r5c", 4.0]);
    }
    var all = [car.carrier, car.button, car.bolt, car.tell, car.trim, car.flag, dp, pad, ring];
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
    for (var k in ["carrier", "button", "bolt", "tell", "trim", "flag", "depth", "pad", "ring"]) if (TF_ON || k != "flag") name(context, r[k], r.names[k]);   // lane 47: no flag
    // review appearances (lane 27): the tell orange; the button in chair colour with the printed kit parts (light blue-grey); bought
    // hardware steel grey
    paint(context, qUnion([r.tell, r.flag]), color(1.0, 0.42, 0.16));
    paint(context, qUnion([r.carrier, r.button, r.bolt, r.trim, r.depth, r.pad, r.ring, qUnion(r.caps)]), color(0.70, 0.76, 0.84));   // l59b: the trim ring in the collar colour
    paint(context, r.button, color(0.16, 0.18, 0.24));   // lane 36 (owner review): button cap shown CHARCOAL so it reads against the chair (display only: printed in the chair colour)
    nameSprings(context, r.springs, "reference, bought");
    for (var i = 0; i < 2; i += 1)
    {
        name(context, r.screws[i], "GBG-SP-HW-M3x20K static pin M3x20 DIN 7991 z " ~ PIN_Z[i] ~ " (reference, stock)");
        name(context, r.nuts[i], "GBG-SP-HW-M3N nut M3 z " ~ PIN_Z[i] ~ " (reference, stock)");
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
// lane 27: the ONE spring type, 2 per carrier (bolt, button)
function nameSprings(context is Context, sp is array, what is string)
{
    const nm = ["bolt", "button 1", "button 2"];   // lane 47: 2 button springs
    for (var i = 0; i < size(sp); i += 1) { name(context, sp[i], "GBG-SP-SP-r5c spring 304SS 0.30 x OD 5.0 x 45 (AliExpress, sorted) (" ~ nm[i] ~ ", " ~ what ~ ")"); paint(context, sp[i], color(0.6, 0.62, 0.65)); }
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
        opDeleteBodies(context, sid + "dx", { "entities" : qUnion(concatenateArrays([[car.button, car.bolt, car.tell, car.trim, car.flag], car.springs, car.screws, car.nuts, car.caps])) });
        const keep = concatenateArrays([[car.carrier], car.carbon]);
        if (s < 0) opTransform(context, sid + "mir", { "bodies" : qUnion(keep), "transform" : mirX() });
        // lane 36: no carrier engraving (see buildSideX: no clean face fits a whole 3 mm number; the code is in the file name)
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
// bolt pocket, pin holes); plug end = the LEFT LONG/LOW carrier as built, cropped to COUPON_P (the arm and tenon cut off at the
// collar's child side), with its own button, bolt, tell strip and 2 springs (lane 27: the same parts as the kit, so the click, the
// press force, the return, the insertion and the wobble are measured on the real geometry).
// Clearance ladder: 6 gauges 12 long (t'), sheared like the socket so they enter the real throat: P = the plug's section at a
// per-side clearance of 0.25 / 0.35 / 0.45 (the 0.35 one is the kit's XCLR); B = the throat bands' d' flats at 0.10 / 0.15
// / 0.25 per side (BAND13, the wobble's coupon variable). Each gauge is engraved on its front face with its step.
const COUPON_W = [-8.0, 30.0, -22.0, 16.0, 194.0, 316.0];
const COUPON_P = [0.5, 32.0, -46.0, 14.0, 196.0, 314.0];
const COUPON_SHIFT = [150.0, 0.0, 0.0];
const LADDER_P = [0.25, 0.35, 0.45];  const LADDER_B = [0.10, 0.15, 0.25];  const GAUGE_L = 12.0;
// lane 29 (lane 26 coupon spec): LATCH ladders, each a gauge tried in the coupon plug end / socket slice: C = the bolt's section in the
// bolt CHANNEL (z and rear clearance c per side; kit CH_CLR 0.15), K = the bolt's top in the wing POCKET (front clearance c; kit
// POCKET[0] 0.20), W = a web in a web SLOT (c per side; kit WEB_CLR 0.3). Spring-rate fixture: base + guide post, cap, stop sleeves
// at the installed lengths (button 14.5 / bolt 21.4 rounded to the lane 26 test points L 22 and L 13.4).
const LADDER_C = [0.10, 0.15, 0.20];  const LADDER_K = [0.15, 0.20, 0.30];  const LADDER_W = [0.2, 0.3, 0.4];  const SPR_STOPS = [16.2, 14.3];   // l62s: bolt 16.2   // lane 47: bolt 16.5, button 14.3   // lane 32: the stock spring's installed lengths (bolt 19.4, button 14.5): read F = k (44.45 - L) -> k 0.055-0.067 (Lee +-10 %)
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
        if (size(evaluateQuery(context, qIntersection([qUnion([b]), qUnion([car.button, car.bolt, car.tell, car.trim, car.flag, qUnion(car.springs)])]))) > 0) continue;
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
    stage(context, "coupon: latch ladders (lane 29)");
    for (var k = 0; k < 9; k += 1)
    {
        const kind = k < 3 ? "C" : (k < 6 ? "K" : "W");  const c = kind == "C" ? LADDER_C[k] : (kind == "K" ? LADDER_K[k - 3] : LADDER_W[k - 6]);
        const ta = t0 - (6 + k) * (GAUGE_L + 6.0);
        const gid = id + ("lg" ~ k);
        var b = [];   // d0, d1, t0, t1, z0, z1 (S, unsheared Q build)
        if (kind == "C") b = [8.0, 18.0, ta, ta + (BOLT[1] - BOLT[0]) + (CH_CLR - c), BOLT[4] - (CH_CLR - c), BOLT[5] + (CH_CLR - c)];
        else if (kind == "K") b = [8.0, 18.0, ta, ta + (BOLT[1] - BOLT[0]) + (POCKET[0] - c), BOLT[4], BOLT[5]];
        else b = [8.0, 20.0, ta, ta + GAUGE_L, 240.0 - (2.0 + WEB_CLR - c), 240.0 + (2.0 + WEB_CLR - c)];
        tipBox(context, gid, b[0], b[1], b[2], b[3], b[4], b[5]);
        const g = qUnion(evaluateQuery(context, solids(context, gid)));
        const lbl = kind ~ toString(c);
        if (engr) engrave(context, gid + "e", g, Q((b[0] + b[1]) / 2, b[2], (b[4] + b[5]) / 2), kind == "W" ? dirD() : vector(0, 0, 1), -dirT(), lbl, kind == "W" ? 2.5 : 3.5, 0.4);
        opTransform(context, gid + "sh", { "bodies" : g, "transform" : shearS() });
        gauges = append(gauges, g);
        gnames = append(gnames, "GBG-SP-CPN-G-" ~ lbl ~ "-r5c coupon gauge (" ~ (kind == "C" ? "bolt channel clearance " : (kind == "K" ? "bolt pocket front clearance " : "web slot clearance ")) ~ c ~ (kind == "K" ? ")" : " per side)"));
        out = out ~ lbl ~ "; ";
    }
    // the mu / lube variant: a second button + bolt (the same parts) for the PTFE-lubricated run, engraved PTFE on the bolt's z-low face
    stage(context, "coupon: PTFE pair (lane 29)");
    opPattern(context, id + "ptb", { "entities" : car.button, "transforms" : [transform(dirT() * -40.0 * millimeter)], "instanceNames" : ["b"] });
    opPattern(context, id + "ptl", { "entities" : car.bolt, "transforms" : [transform(dirT() * -40.0 * millimeter)], "instanceNames" : ["l"] });
    const ptB = qUnion(evaluateQuery(context, qCreatedBy(id + "ptb", EntityType.BODY)));  const ptL = qUnion(evaluateQuery(context, qCreatedBy(id + "ptl", EntityType.BODY)));
    if (size(evaluateQuery(context, ptB)) != 1 || size(evaluateQuery(context, ptL)) != 1) throw regenError("coupon: the PTFE pair copy was not found");
    if (engr) engrave(context, id + "pte", ptL, QS(BOLT[2] + 4.0, (BOLT[0] + BOLT[1]) / 2 - 40.0 * 1.0, BOLT[4]), dirT(), vector(0, 0, -1), "PTFE", 3.0, 0.3);
    // spring-rate fixture (world, beside the coupon; z up): base disk + guide post, pressing cap, 2 square stop sleeves
    stage(context, "coupon: spring fixture (lane 29)");
    const fc = QS(11.0, -150.0, 200.0);  const zb = fc[2];
    const SF = id + "sf";
    cylAx(context, SF + "b", vector(fc[0], fc[1], zb), vector(fc[0], fc[1], zb + 3.0), 13.0);
    cylAx(context, SF + "p", vector(fc[0], fc[1], zb + 2.9), vector(fc[0], fc[1], zb + 3.0 + 12.0), (SPR_ID - 0.6) / 2);
    opBoolean(context, SF + "bu", { "tools" : qUnion([solids(context, SF + "b"), solids(context, SF + "p")]), "operationType" : BooleanOperationType.UNION });
    const fBase = qUnion(evaluateQuery(context, solids(context, SF + "b")));
    cylAx(context, SF + "c", vector(fc[0] + 30.0, fc[1], zb), vector(fc[0] + 30.0, fc[1], zb + 4.0), 9.0);
    const fCap = qUnion(evaluateQuery(context, solids(context, SF + "c")));
    var fStops = [];
    for (var i = 0; i < size(SPR_STOPS); i += 1)
    {
        const xo = fc[0] + 55.0 + 18.0 * i;  const sid = SF + ("s" ~ i);
        fCuboid(context, sid + "c", { "corner1" : vector(xo - 5.5, fc[1] - 5.5, zb) * millimeter, "corner2" : vector(xo + 5.5, fc[1] + 5.5, zb + SPR_STOPS[i]) * millimeter });   // the sleeve under its own id (the hole is not under it: BOOLEAN_SAME_INPUT, fs29g coupon)
        cylAx(context, sid + "h", vector(xo, fc[1], zb - 1.0), vector(xo, fc[1], zb + SPR_STOPS[i] + 1.0), 3.6);
        opBoolean(context, sid + "x", { "tools" : solids(context, sid + "h"), "targets" : solids(context, sid + "c"), "operationType" : BooleanOperationType.SUBTRACTION });
        const st = qUnion(evaluateQuery(context, solids(context, sid + "c")));
        if (engr) engrave(context, sid + "e", st, vector(xo, fc[1] - 5.5, zb + SPR_STOPS[i] / 2), vector(0, 0, 1), vector(0, -1, 0), "L" ~ SPR_STOPS[i], 2.5, 0.3);
        fStops = append(fStops, st);
    }
    if (engr) engrave(context, SF + "be", fBase, vector(fc[0], fc[1] - 6.5, zb), vector(1, 0, 0), vector(0, 0, -1), "k .070-.095", 2.5, 0.3);
    if (engr)
    {
        // lane 39 (owner: the full label or none): CPN-P / CPN-W engravings REMOVED (engrave_any FAIL on fs37d: box not on one clean face)
    }
    name(context, plugEnd, "GBG-SP-CPN-P-r5c coupon plug end");
    name(context, slice, "GBG-SP-CPN-W-r5c coupon socket slice");
    name(context, car.button, "GBG-SP-BT-r5c button (coupon)");  name(context, car.bolt, "GBG-SP-BL-r5c bolt (coupon)");
    name(context, car.tell, "GBG-SP-TS-r5c tell strip (orange) (coupon)");  name(context, car.trim, "GBG-SP-TR-r5c trim ring (coupon)");
    if (TF_ON) opDeleteBodies(context, id + "tfdel", { "entities" : car.flag });   // lane 47: no flag   // lane 33: the coupon tests the plug / latch, not the collar-top tell
    nameSprings(context, car.springs, "coupon, bought");
    for (var k = 0; k < size(gauges); k += 1) name(context, gauges[k], gnames[k]);
    name(context, ptB, "GBG-SP-BT-r5c button (coupon, PTFE)");  name(context, ptL, "GBG-SP-BL-r5c bolt (coupon, PTFE)");
    name(context, fBase, "GBG-SP-CPN-SF-B-r5c spring fixture base + post");  name(context, fCap, "GBG-SP-CPN-SF-C-r5c spring fixture cap");
    for (var i = 0; i < size(fStops); i += 1) name(context, fStops[i], "GBG-SP-CPN-SF-L" ~ SPR_STOPS[i] ~ "-r5c spring fixture stop sleeve L " ~ SPR_STOPS[i]);
    paint(context, car.tell, color(1.0, 0.42, 0.16));
    paint(context, qUnion(concatenateArrays([[plugEnd, slice, car.button, car.bolt, car.trim, ptB, ptL, fBase, fCap], gauges, fStops])), color(0.70, 0.76, 0.84));
    const all = qUnion(concatenateArrays([[plugEnd, slice, car.button, car.bolt, car.tell, car.trim, ptB, ptL, fBase, fCap], car.springs, gauges, fStops]));
    opTransform(context, id + "mv", { "bodies" : all, "transform" : transform(vector(COUPON_SHIFT[0], COUPON_SHIFT[1], COUPON_SHIFT[2]) * millimeter) });
    return out ~ "moved +" ~ COUPON_SHIFT[0] ~ " in x";
}
// lane 17 (reviewer finding 3): clearance of the LEFT kit to the left arm rest over the connect motion, every carrier (S/L x LO/HI)
// x depth D0-D3 x tilt 0/+-8/+-15 x pad screw up/low (foam 20 + cover). The arm rest is copied once per pose with the INVERSE
// pose (the kit stays put), so each body is measured with evDistance against ARP pose copies. Poses (lane 27): the straight push
// sh 60 -> 0 along the plug axis (no turn). Per setting: seated min, min over the motion, and whether
// the gap is >= 12 at some pose and < 12 later (closing through 12), and < 5 later (closing through 5); the worst body is named.
function armPoses() returns array
{
    var out = [];
    for (var sh = 60.0; sh > 0.01; sh -= 6.0) out = append(out, [0.0, sh]);      // lane 27: straight push, no turn
    for (var sh in [4.0, 2.0, 0.0]) out = append(out, [0.0, sh]);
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
            if (mx >= 12 && d[i] < 12) c12 = true;  if (mx >= 5 && d[i] < 5) c5 = true;   // lane 27: the whole straight push
            mx = max(mx, d[i]);  mn = min(mn, d[i]);
        }
        var push = mn;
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
        opDeleteBodies(context, cid + "dx", { "entities" : qUnion(concatenateArrays([[car.button, car.bolt, car.tell, car.trim, car.flag], car.springs, car.screws, car.nuts, car.caps])) });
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
            const kit = concatenateArrays([TF_ON ? [r.carrier, r.button, r.bolt, r.tell, r.trim, r.flag, r.depth, r.pad, r.ring, r.foam, r.cover] : [r.carrier, r.button, r.bolt, r.tell, r.trim, r.depth, r.pad, r.ring, r.foam, r.cover], r.springs, r.screws]);
            const names = concatenateArrays([TF_ON ? ["carrier", "button", "bolt", "tell", "trim", "flag"] : ["carrier", "button", "bolt", "tell", "trim"], ["depth", "pad", "ring", "foam", "cover", "spring bolt", "spring button 1", "spring button 2", "screw 1", "screw 2"]]);   // lane 47: no flag
            for (var b in kit) maxX = max(maxX, abs(s > 0 ? evBox3d(context, { "topology" : b }).maxCorner[0] / millimeter : evBox3d(context, { "topology" : b }).minCorner[0] / millimeter));
            msg = clashes(context, sid + "cl", names, kit, others, n <= 1);
            opTransform(context, sid + "press", { "bodies" : r.button, "transform" : transform(vector(-s * dirD()[0], -dirD()[1], 0) * STROKE * millimeter) });   // lane 27: the button presses along -d' (sheared: z part ~0)
            for (var cc in evCollision(context, { "tools" : r.button, "targets" : qUnion(others) })) if (cc["type"] == ClashType.INTERFERE) { msg = msg ~ "PRESSED button x chair, ";  break; }
        }
        catch (e) { msg = "BUILD FAILED " ~ toString(e) ~ " at " ~ stageOf(context); }
        abortFeature(context, sid);
        if (msg != "") { nBad += 1; out = out ~ armCode(drop) ~ "-" ~ flipCode(zs) ~ "-" ~ (po > 0 ? "up" : "lo") ~ "-" ~ depthCode(xs) ~ "-" ~ deg ~ ": " ~ msg ~ "; "; }
    }
    return sideL(s) ~ ": " ~ n ~ " settings, " ~ nBad ~ " with clashes; kit |x| max " ~ r1(maxX) ~ " (arm rest 165)" ~ (out == "" ? "" : " -- " ~ out);
}

// =============================================== FEATURES ===============================================
annotation { "Feature Type Name" : "GbG Side Pad Wing X (chair)", "Feature Type Description" : "Round 5c mount X: closed exhaust socket in the wing's leading edge (bulge, socket, rolled lip, bolt pocket in the grown parent-side bulge). Replaces the r5 wing feature." }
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
                opTransform(context, sid + "tm", { "bodies" : qUnion([t.bulge, t.socket, t.pocket, t.cheek]), "transform" : mirX() });
            }
            if (definition.stop == XStop.TOOLS)
            {
                var vol = "";
                for (var b in evaluateQuery(context, qBodyType(t.bulge, BodyType.SOLID))) vol = vol ~ r1(evVolume(context, { "entities" : b }) / millimeter ^ 3) ~ " ";
                name(context, t.bulge, "DEBUG bulge loft");  name(context, t.socket, "DEBUG socket tool");  name(context, t.pocket, "DEBUG bolt pocket");
                var bd = "";  try silent { bd = getVariable(context, "gbgBulge"); }
                opDeleteBodies(context, sid + "origd", { "entities" : orig });
                reportFeatureInfo(context, id, "DEBUG: bulge loft volumes " ~ vol ~ "; socket bodies " ~ size(evaluateQuery(context, qBodyType(t.socket, BodyType.SOLID))) ~ " | " ~ bd);
                return;
            }
            opBoolean(context, sid + "chk", { "tools" : t.cheek, "targets" : wing, "operationType" : BooleanOperationType.SUBTRACTION });
            const steps = [["bulge", t.bulge, BooleanOperationType.UNION],
                           ["socket", t.socket, BooleanOperationType.SUBTRACTION], ["bolt pocket", t.pocket, BooleanOperationType.SUBTRACTION]];
            var wq = wing;
            const nSteps = definition.stop == XStop.BULGE ? 1 : (definition.stop == XStop.SOCKET ? 2 : size(steps));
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
                var todo = sh.edges;
                while (size(todo) > 0 && pass < 6)
                {
                    const rr = roundEdgesR(context, sid + ("d1r" ~ pass), todo, sideL(s) ~ " D1 rounds pass " ~ (pass + 1), s, [2.0, 1.5]);
                    if (rr > 0) d1r = min(d1r, rr);
                    sh = sharpEdges(context, w2[0], orig, s);
                    sh.edges = convexOnly(context, sh.edges);   // later passes + the re-check: CONVEX edges only (the finger hazard); a
                    todo = sh.edges;         // concave fillet adds wing material into the plug's recesses (1.0 mm3 at the taller teeth)
                    pass += 1;
                }
                if (size(sh.edges) > 0)
                {
                    var where = "";  var k = 0;
                    for (var e in sh.edges) { k += 1;  if (k > 12) break;  const q = sP(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin, s);  where = where ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " " ~ round(edgeDihedral(context, e)) ~ " deg)"; }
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


// =============================================== WING LITE (l58w) ===============================================
// Lean replacement for gbgSidePadWingX (Concept A, straight push), which stays in this file as the reference for now.
// gbgSidePadWingBase (its own feature, so the wing edits after it do not replay it): drop the modelled wing print supports and
// fill the old W2 holes (fillW2, unchanged).
// gbgSidePadWingLite, per side; the tools are built on the LEFT frame and mirrored for the right side:
//   1 BULGE: ONE loft through WL_TAB (stations generated LOCALLY from the V16 wing by cad/l58w/gen_table.py = a port of the
//     fs47i plain-blade reference + bulgeProfile; top z 320 with a 15 mm top fade (owner, l56d), outboard only, the child-side
//     face untouched). Guard: the WL_GUARD points (plain V16 wing, never changed here) must lie within WL_GUARD_TOL of the wing
//     this runs on, else a visible error (the table belongs to the V16 wing).
//   2 SOCKET: the seated plug + XCLR, prismatic: closed-spline sections (stadium mouth, teardrop roof ramp with tangent ends,
//     teardrop prism, guide-wedge tip), the back loop rounded R1.5 on the tool. It matches today's plug (plugBody + XCLR).
//     A shallow 8 deg mouth flare (WL_FLARE) keeps the kit collar clear of the front face, where the fs47i lip used to.
//   3 BOLT POCKET and 4 PIN HOLES: the fs47i tools (same boxes, axes and spot-face land).
//   5 ROUNDS: 5 groups, each ONE fillet (one retry where a fallback radius is listed), a named error on failure:
//     bulge crossing R4 (R3), socket mouth R1.5 (replaces the rolled-lip loft; owner-accepted), bolt pocket mouth R2 (R1.5),
//     pin hole entries R1.5, spot-face rims R2 (R1.5).
//   No checks inside the feature: D1/D3b/D4/D5/print/fit run on the export (cad/l58w/wl_checks.py + the skill's checks).
// l58w: bulge stations (S frame [d', t'] per z), generated by cad/l58w/gen_table.py from the V16 left wing (chair_mesh/chair_left_wing.stl):
// the fs47i reference + bulgeProfile ported, top z 320.0, top fade 15.0 (owner l56d). Regenerate, never hand-edit.
const WL_TAB = [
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
// plain V16 wing points (S frame [d', t', z]; front face inboard of the mouth and the child-side face) that wing lite never touches
const WL_GUARD = [[-6.000, -14.275, 290.0], [-4.179, 10.000, 290.0], [-6.000, -14.266, 305.0], [-4.228, 10.000, 305.0], [-6.000, -14.256, 320.0], [-4.277, 10.000, 320.0]];
const WL_GUARD_TOL = 0.05;
// l58w MCP run 4: a trailing comment once swallowed WL_MOUTH_RS.. WL_RIM_RS (same trap as LIP_PIN_R): one const per line here
const WL_CROSS_AFTER = false;
const WL_CROSS_RS = [4.0, 3.0, 2.0];   // lead l58w: R2 accepted (concave crossing, not a finger edge); then edge by edge, see wlRoundCross
const WL_MOUTH_RS = [1.5];
const WL_POCKET_RS = [2.0, 1.5];
const WL_PIN_RS = [1.5];
const WL_RIM_RS = [2.0, 1.5];
const WL_BACK_R = 1.5;
// l60 (9b): the pocket's rear face (fs47i: t' BOLT[1] + POCKET[1] = 9.3) sat 0.2 in front of where the socket's R1.5 back-loop round
// starts on the guide-wedge ramp (t' ~9.5): no room for the R1.5 pocket-mouth round, the right side (real V16) failed on that 27.6 edge.
// Wing lite's pocket now runs THROUGH the socket's back end (t' 10.35) to WL_POCKET_T1, and its inner face sits at d' WL_POCKET_D0 on the
// flat back face (inside the socket void everywhere in front of it): the sliver edge is gone, the mouth = front 90 deg edge, two z chains,
// and one 90 deg edge on the back face. Wing only (the kit never enters t' > 10.35); wall to the bulge surface >= 3.9 at t' 13.5.
const WL_POCKET_D0 = 16.0;
const WL_POCKET_T1 = 13.5;
// l58w fit fix: the kit's collar rear face sits 0.0-0.07 INTO the plain front face round the mouth's bottom (d' 9.6-10.4 and 17, z 205-212:
// it was laid against the fs47i rolled lip, which recessed the face there by 0.12-0.3). A shallow mouth flare on the socket tool gives
// it back: a ruled cone from the section grown WL_FLARE[2] at t' WL_FLARE[0] (in front of the face) to the plain section at
// t' WL_FLARE[1] (8 deg to the face: 0.77 deep x 5.5 wide on the plain front, 0.38 x 2.7 on the bulged front). Its edge with the face
// meets at ~8 deg (a seam, not rounded); its edge with the socket wall takes the R1.5 mouth round.
const WL_FLARE = [T_FRONT - 0.5, T_FRONT + 0.77, 9.0];
const WL_CL = [[7.0, 30.0], [5.0, 10.0], [5.0, -10.0]];      // bulge profile closing path through the wing's interior (as bulgeProfile)
const WL_NQ = 8;  const WL_NS = 24;  const WL_NT = 40;           // socket section points: per bottom quarter arc, per side, over the top half

function wlSide(s is number) returns string { return s > 0 ? "left" : "right"; }
function wlFind(context is Context, s is number) returns Query
{
    const hit = evaluateQuery(context, qContainsPoint(qBodyType(qEverything(EntityType.BODY), BodyType.SOLID), wingPoint(s) * millimeter));
    if (size(hit) != 1) throw regenError("Wing lite: the " ~ wlSide(s) ~ " wing was not found (" ~ size(hit) ~ " solids at the probe point)");
    return hit[0];
}
// the table belongs to the V16 wing: every guard point (S frame) must lie on this wing
function wlGuard(context is Context, wing is Query, s is number)
{
    for (var k = 0; k < size(WL_GUARD); k += 1)
    {
        const g = WL_GUARD[k];  const p = QS(g[0], g[1], g[2]);
        const d = evDistance(context, { "side0" : wing, "side1" : vector(s * p[0], p[1], p[2]) * millimeter }).distance / millimeter;
        if (d > WL_GUARD_TOL) throw regenError("Wing lite: the " ~ wlSide(s) ~ " wing is not the V16 wing the bulge table was made from (guard point " ~ k ~ " at d' " ~ g[0] ~ " t' " ~ g[1] ~ " z " ~ g[2] ~ " is " ~ roundToPrecision(d, 3) ~ " mm off; limit " ~ WL_GUARD_TOL ~ ")");
    }
}
// round one group of edges: one fillet per radius in rs (rs[0], then one retry), a named error if none takes
function wlRound(context is Context, id is Id, edges is array, rs is array, what is string) returns number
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
    // l59 (9b, real V16 B-rep: 'right bolt pocket mouth: round failed on 6 edges', R2 and R1.5 as a group): edge by edge, longest
    // first, each at the largest of rs that takes (never below rs' last, >= 1.5); any edge that takes none still throws (no silent fallback)
    var byLen = [];
    for (var e in edges) { var L = 0;  try silent { L = evLength(context, { "entities" : e }) / millimeter; }  byLen = append(byLen, { "e" : e, "l" : L }); }
    byLen = sort(byLen, function(a, b) { return b.l - a.l; });
    var rmin = 99;  var txt = "";  var left = "";
    for (var k = 0; k < size(byLen); k += 1)
    {
        const e = byLen[k].e;
        if (size(evaluateQuery(context, e)) == 0) { txt = txt ~ " #" ~ k ~ " consumed";  continue; }
        var got = 0;
        for (var i = 0; i < size(rs); i += 1)
        {
            const r = rs[i];
            if (got == 0 && attemptE(context, id + ("e" ~ k ~ "_" ~ i), function(fid) { opFillet(context, fid + "f", { "entities" : e, "radius" : r * millimeter, "tangentPropagation" : true }); }, new box("")))
                got = r;
        }
        txt = txt ~ " #" ~ k ~ " L" ~ r1(byLen[k].l) ~ " R" ~ got;
        if (got > 0) rmin = min(rmin, got);
        else
        {
            var at = "";   // l59: where (S frame, |x| so both sides read alike) + dihedral, for the next fix
            try silent { const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  const q = toS(vector(abs(o[0]), o[1], o[2]));  at = " at d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " dh " ~ r1(edgeDihedral(context, e)); }
            left = left ~ " L" ~ r1(byLen[k].l) ~ at;
        }
    }
    if (left != "") throw regenError("Wing lite: " ~ what ~ ": round failed on " ~ size(edges) ~ " edges as a group (" ~ why ~ ") and edge by edge on:" ~ left);
    var pv = "";  try silent { pv = getVariable(context, "gbgWlEdgewise"); }
    setVariable(context, "gbgWlEdgewise", pv ~ what ~ " edge by edge:" ~ txt ~ "; ");
    return rmin == 99 ? rs[size(rs) - 1] : rmin;
}
// edges of `body` between a face in `a` and a face not in `a` (optionally only CONVEX ones)
function wlBorder(context is Context, body is Query, a is Query, convexOnly is boolean) returns array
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
// edges of `body` between a face in `a` and a face in `b`
function wlBetween(context is Context, body is Query, a is Query, b is Query) returns array
{
    const fa = qIntersection([qOwnedByBody(body, EntityType.FACE), a]);
    const fb = qIntersection([qOwnedByBody(body, EntityType.FACE), b]);
    return evaluateQuery(context, qIntersection([qAdjacent(fa, AdjacencyType.EDGE, EntityType.EDGE), qAdjacent(fb, AdjacencyType.EDGE, EntityType.EDGE)]));
}
// ---- 1 bulge: one profile per WL_TAB station (S points -> world spline at z; closed through the wing's interior)
function wlProfile(context is Context, id is Id, st is array) returns Query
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
function wlBulge(context is Context, id is Id) returns Query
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
// ---- 2 socket. Roof radius rho(theta) about the top arc centre (S frame: x = d' - XDC, y = z - arc centre): the stadium arch
// (rho = a) outside the flanks' tangent points, the two 46 deg (world) flanks, the ROOF_RR ridge round; the same roof as roofSection
function wlRoof(a is number) returns map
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
function wlRho(r is map, th is number) returns number          // th in radians (plain number), 0 = +d', PI/2 = up
{
    const a = r.a;
    if (th <= r.thR || th >= r.thL) return a;
    if (th <= r.thtR) return a / cos((th - r.thR) * radian);
    if (th >= r.thtL) return a / cos((r.thL - th) * radian);
    const u = vector(cos(th * radian), sin(th * radian));
    const b = dot(u, r.cc);
    return b + sqrt(b * b - dot(r.cc, r.cc) + ROOF_RR * ROOF_RR);
}
// closed section points (sketch x = d' - XDC, y = z - XZC): stadium half-width a, half-height hz, roof fraction f (0 = stadium,
// 1 = full teardrop roof), counter-clockwise from the bottom; the same point count and order at every station
function wlSecPts(a is number, hz is number, f is number) returns array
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
function wlSection(context is Context, id is Id, t is number, a is number, hz is number, f is number) returns Query
{
    const sk = newSketchOnPlane(context, id, { "sketchPlane" : plane(Q(XDC, t, XZC) * millimeter, -dirT(), dirD()) });
    var sp = [];
    for (var q in wlSecPts(a, hz, f)) sp = append(sp, q * millimeter);
    sp = append(sp, sp[0]);
    skFitSpline(sk, "sp", { "points" : sp });
    skSolve(sk);
    return qSketchRegion(id);
}
// the socket tool (UNSHEARED, S-as-F; the caller shears it): mouth prism (stadium) SOCK_T0 .. r0, roof ramp r0 .. r1 (loft, tangent
// to both prisms), roof prism r1 .. tA, guide-wedge tip tA .. tB (loft, tangent at tA, as plugBody). Back loop R WL_BACK_R.
function wlSocket(context is Context, id is Id) returns Query
{
    const c = XCLR;  const a = XA + c;  const hz = (XZ[1] - XZ[0]) / 2 + c;
    const r0 = T_FRONT + ROOF_T0;  const r1 = r0 + ROOF_RAMP;  const tA = XT_END - WEDGE_L;  const tB = XT_END + c;
    const s0 = wlSection(context, id + "s0", SOCK_T0, a, hz, 0);
    opExtrude(context, id + "e0", { "entities" : s0, "direction" : dirT(), "endBound" : BoundingType.BLIND, "endDepth" : (r0 - SOCK_T0) * millimeter });
    // l58w MCP run 2: two sections with tangentToPlane at both ends -> LOFT_START_CONDITIONS_FAILED. Now 4 sections, roof fraction
    // f = smoothstep (0, 0.26, 0.74, 1) at r0, +1, +2, r1: the spline loft eases in and out without end conditions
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
// ---- all tools of one side, LEFT frame, sheared; the right side mirrors them
function wlTools(context is Context, id is Id) returns map
{
    const cheek = sBox(context, id + "chk", 17.0, 40.0, -20.0, 16.0, 207.0, 276.0);
    const bulge = wlBulge(context, id + "bl");
    const sock = wlSocket(context, id + "sk");
    opTransform(context, id + "skh", { "bodies" : sock, "transform" : shearS() });
    const pocket = sBox(context, id + "bpk", WL_POCKET_D0, BOLT[3] + POCKET[2], BOLT[0] - POCKET[0], WL_POCKET_T1, BOLT[4] - POCKET[3], BOLT[5] + POCKET[3]);
    return { "cheek" : cheek, "bulge" : bulge, "socket" : sock, "pocket" : pocket };
}
// one side: returns the finished wing and the radii used
// the bulge crossing (CONCAVE by construction): the group at WL_CROSS_RS; if the group fails, edge by edge (longest first, fresh
// query each time) at WL_CROSS_RS + 1.5. A concave edge that takes none stays unrounded and is REPORTED (feature info + gbgSkipped):
// MCP runs 3-4 (stub wing): the 3 crossing edges (one 320 mm loop whose dihedral runs down to 0 at the fades) refused R4/R3/R2 as a
// group, before and after the socket cut. Lead l58w: smallest change, R >= 1.5 where it takes, logged, no question to the owner.
function wlRoundCross(context is Context, id is Id, edges is array, what is string, s is number) returns map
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
// crossing edges of the bulge with the blade: concave, >= 10 deg (< 10 = a seam, counted); diagnostics in gbgWlCross
function wlCross(context is Context, w is Query, bulgeF is Query, s is number, tag is string) returns array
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
// the default build (WL_CROSS_AFTER: the crossing is rounded after the socket cut, see WL_CROSS_RS)
export function wingLiteSide(context is Context, sid is Id, s is number) returns map
{
    return wingLiteSideO(context, sid, s, { "crossAfter" : WL_CROSS_AFTER, "soft" : false });
}
// opt.crossAfter: round the bulge crossing after the socket cut (else right after the bulge union); opt.soft (STUB ONLY): a failed
// round group is recorded in gbgWlSoft and the build goes on (the feature always runs soft = false: a failed group throws)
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
    // 1 cheek cut + bulge union
    try { opBoolean(context, sid + "b0", { "tools" : t.cheek, "targets" : wing, "operationType" : BooleanOperationType.SUBTRACTION }); }
    catch (e) { throw regenError("Wing lite " ~ wlSide(s) ~ ": cheek cut failed: " ~ toString(e)); }
    try { opBoolean(context, sid + "b1", { "tools" : qUnion([wing, t.bulge]), "operationType" : BooleanOperationType.UNION }); }
    catch (e) { throw regenError("Wing lite " ~ wlSide(s) ~ ": bulge union failed: " ~ toString(e)); }
    one(context, W, "Wing lite " ~ wlSide(s) ~ ": wing after the bulge");
    const bulgeF = qUnion([qCreatedBy(sid + "t" + "bl", EntityType.FACE), qCreatedBy(sid + "b1", EntityType.FACE)]);
    var cross = [];  var rX = 0;  var cxt = "";
    const cross0 = wlCross(context, one(context, W, "wing"), bulgeF, s, wlSide(s) ~ " crossing after the union");
    if (!opt.crossAfter) { cross = cross0;  if (size(cross) > 0) { const c = wlRoundCross(context, sid + "rx", cross, wlSide(s) ~ " bulge crossing", s);  rX = c.r;  cxt = c.txt; } }
    // 2 socket (+ the crossing round when crossAfter) + mouth R1.5
    cutW(sid + "b2", t.socket, "socket");
    const sockF = qUnion([qCreatedBy(sid + "t" + "sk", EntityType.FACE), qCreatedBy(sid + "b2", EntityType.FACE)]);
    if (opt.crossAfter)
    {
        cross = wlCross(context, one(context, W, "wing"), bulgeF, s, wlSide(s) ~ " crossing after the socket");
        if (size(cross) > 0) { const c = wlRoundCross(context, sid + "rx", cross, wlSide(s) ~ " bulge crossing (after the socket)", s);  rX = c.r;  cxt = c.txt; }
    }
    var mouth = [];  var mseams = 0;
    for (var e in wlBorder(context, one(context, W, "wing"), sockF, false)) { if (edgeDihedral(context, e) < 10) { mseams += 1;  continue; }  mouth = append(mouth, e); }   // the flare's ~8 deg edge with the face = a seam
    const rM = rnd(sid + "rm", mouth, WL_MOUTH_RS, wlSide(s) ~ " socket mouth");
    // 3 bolt pocket + its mouth (convex edges between the pocket and the socket wall)
    cutW(sid + "b3", t.pocket, "bolt pocket");
    const pockF = qUnion([qCreatedBy(sid + "t" + "bpk", EntityType.FACE), qCreatedBy(sid + "b3", EntityType.FACE)]);
    var pm = [];
    for (var e in wlBetween(context, one(context, W, "wing"), pockF, sockF)) { var cv = EdgeConvexityType.CONCAVE;  try silent { cv = evEdgeConvexity(context, { "edge" : e }); }  if (cv == EdgeConvexityType.CONVEX) pm = append(pm, e); }
    const rP = rnd(sid + "rp", pm, WL_POCKET_RS, wlSide(s) ~ " bolt pocket mouth");
    // 4 pin holes (fs47i: same axes, land and spot-face; rims returned, rounded here)
    var rims = [];
    try { rims = pinHolesR(context, sid + "pin", one(context, W, "wing"), s, false); }
    catch (e) { throw regenError("Wing lite " ~ wlSide(s) ~ ": pin holes failed: " ~ toString(e)); }
    const rR = rnd(sid + "rr", rims, WL_RIM_RS, wlSide(s) ~ " spot-face rims");   // first: the rim edges were found right after the cut
    const pinF = qCreatedBy(sid + "pin", EntityType.FACE);
    const pe = wlBetween(context, one(context, W, "wing"), pinF, sockF);
    const rE = rnd(sid + "re", pe, WL_PIN_RS, wlSide(s) ~ " pin hole entries");
    const wf = one(context, W, "Wing lite " ~ wlSide(s) ~ ": finished wing");
    return { "wing" : wf, "info" : wlSide(s) ~ ": crossing " ~ size(cross) ~ " edges R" ~ rX ~ " [" ~ cxt ~ "]" ~ (opt.crossAfter ? " (after the socket)" : "") ~ ", mouth " ~ size(mouth) ~ " R" ~ rM ~ " (" ~ mseams ~ " flare seams), pocket mouth " ~ size(pm) ~ " R" ~ rP ~ ", pin entries " ~ size(pe) ~ " R" ~ rE ~ ", rims " ~ size(rims) ~ " R" ~ rR ~ "; " };
}
function wlDropSupports(context is Context, id is Id) returns number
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
    if (size(sup) > 0) opDeleteBodies(context, id, { "entities" : qUnion(sup) });
    return size(sup);
}

annotation { "Feature Type Name" : "GbG Side Pad Wing base (r5c)", "Feature Type Description" : "Wing prep for the r5c side pads: removes the modelled wing print supports and fills the old W2 M5 clamp holes (both wings). Put it before 'GbG Side Pad Wing lite (r5c)'." }
export const gbgSidePadWingBase = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Remove the modelled wing print supports (support_left/right_wing)", "Default" : true }
        definition.dropSupports is boolean;
        annotation { "Name" : "Fill the old W2 holes", "Default" : true }
        definition.w2fill is boolean;
    }
    {
        const n = definition.dropSupports ? wlDropSupports(context, id + "dropSup") : 0;
        if (definition.w2fill)
            for (var s in [1, -1])
            {
                const wing = wlFind(context, s);
                try { fillW2(context, id + (s > 0 ? "L" : "R") + "w2", wing, s); }
                catch (e) { throw regenError("Wing base " ~ wlSide(s) ~ ": W2 fill failed at " ~ stageOf(context) ~ ": " ~ toString(e)); }
            }
        var w2i = "";  try silent { w2i = getVariable(context, "gbgW2info"); }
        reportFeatureInfo(context, id, "supports removed: " ~ n ~ "; " ~ (definition.w2fill ? w2i : "W2 fill OFF"));
    }, { "dropSupports" : true, "w2fill" : true });

annotation { "Feature Type Name" : "GbG Side Pad Wing lite (r5c)", "Feature Type Description" : "Mount X wing for the r5c side pads (Concept A, straight push), lean build: bulge (station table, top z 320), prismatic socket with a teardrop roof, bolt pocket, pin holes, 5 grouped rounds. Needs 'GbG Side Pad Wing base (r5c)' before it; no checks inside (they run on the export)." }
export const gbgSidePadWingLite = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Side", "Default" : SidePadSide.BOTH }
        definition.side is SidePadSide;
    }
    {
        var info = "";
        for (var s in [1, -1])
        {
            if ((s > 0 && definition.side == SidePadSide.RIGHT) || (s < 0 && definition.side == SidePadSide.LEFT)) continue;
            const r = wingLiteSide(context, id + (s > 0 ? "L" : "R"), s);
            name(context, r.wing, (s > 0 ? "left_wing" : "right_wing") ~ " (reprint GBG-SP-WG-" ~ sideL(s) ~ "-r5c)");
            info = info ~ r.info;
        }
        var ew = "";  try silent { ew = getVariable(context, "gbgWlEdgewise"); }   // l59: rounds that went edge by edge (all >= 1.5)
        reportFeatureInfo(context, id, "Wing lite: " ~ info ~ (ew == "" ? "" : " | " ~ ew));
    }, { "side" : SidePadSide.BOTH });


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
        var tl = undefined;  try silent { tl = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }); }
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

annotation { "Feature Type Name" : "GbG Side Pad X kit (r5c)", "Feature Type Description" : "Round 5c kit for mount X (Concept A, straight push): carrier (prismatic plug + collar with the button facet + r5b arm + tenon), bolt, button, tell strip, 2 springs, static pins / caps, depth piece D0-D3 with tilt foot, pad, clip ring, reference foam + cover. Needs 'GbG Side Pad Wing X (chair)' before it." }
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
        setVariable(context, "gbgLowR", "");   // l52d: kit-only list of rounds that fell back below their first radius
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
                    info = info ~ S ~ " " ~ kitAudit(context, [r.carrier, r.button, r.bolt, r.tell, r.trim, r.flag, r.depth, r.pad, r.ring, r.caps[0], r.caps[1]],
                        [S ~ "car", S ~ "btn", S ~ "bolt", S ~ "tell", S ~ "trim", S ~ "flag", S ~ "depth", S ~ "pad", S ~ "ring", S ~ "cap222", S ~ "cap266"]) ~ "; ";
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
        { var lowR = "";  try silent { lowR = getVariable(context, "gbgLowR"); }  if (lowR != "") msg = msg ~ (msg == "" ? "" : "; ") ~ "rounds below their first radius (fallback taken, l52d): " ~ lowR; }   // no silent fallbacks: a sub-R1.5 round is a Finish warning with its place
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

// ===================================================================================================================
// l53 (kit-only Part Studio "Side pads – Kit r5c"): the chair + both wings come from the already-built SCRATCH lane39 PS (fs47i wing),
// instantiated from its cached build (like a Derived feature: the UI picker hung on this workspace, and the REST derive JSON was refused).
// The kit feature (gbgSidePadX) follows in the same Part Studio, so findWing / armRestCheck see the same bodies at the same placement.
// Only FS-kit (this file = gbg_sidepad_r5c.fs + this tail, with the ChairPS import after the header) carries it; FS1 does not.
// ===================================================================================================================
const CHAIR_PARTS = ["left_arm_rest", "base", "left_wing", "top_back", "mid_back", "right_arm_rest", "right_wing"];   // the 7 chair parts of SCRATCH lane39 PS (names; their count is checked)
const CHAIR_KIT_FID = "FwBY1a6kBSCoXQn_2";   // l53: the kit feature (gbgSidePadX) of SCRATCH lane39 PS: its bodies are NOT imported (getProperty is refused during a regen, so parts are picked by creating feature, not by name)
annotation { "Feature Type Name" : "GbG chair import (wing source: Wing PS)" }
export const gbgChairImport = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Keep all bodies (debug)" } definition.keepAll is boolean; }
    {
        // method 1: instantiator (as std Derived); method 2 (named, reported): build() + opMergeContexts. Both errors are kept in gbgImpErr.
        var how = "instantiate";  var err = "";
        var q = qNothing();
        try
        {
            const inst = newInstantiator(id + "i");
            q = addInstance(inst, { "buildFunction" : ChairPS::build, "partQuery" : qSubtraction(qBodyType(qEverything(EntityType.BODY), BodyType.SOLID), qCreatedBy(makeId(CHAIR_KIT_FID), EntityType.BODY)), "configuration" : {} } as PartStudioData, { "name" : "c" });
            instantiate(context, inst);
        }
        catch (e1)
        {
            err = "instantiate: " ~ toString(e1);
            how = "build+merge";
            try
            {
                const before = evaluateQuery(context, qEverything(EntityType.BODY));
                const ctx = ChairPS::build();
                opMergeContexts(context, id + "m", { "contextFrom" : ctx });
                q = qSubtraction(qBodyType(qEverything(EntityType.BODY), BodyType.SOLID), qUnion(before));
            }
            catch (e2) { err = err ~ " | build+merge: " ~ toString(e2);  setVariable(context, "gbgImpErr", err);  throw regenError("chair import failed: " ~ err); }
        }
        setVariable(context, "gbgImpErr", how ~ (err == "" ? "" : " (after " ~ err ~ ")"));
        const got = evaluateQuery(context, qBodyType(q, BodyType.SOLID));
        if (size(got) != size(CHAIR_PARTS)) throw regenError("chair import (" ~ how ~ "): " ~ size(got) ~ " solids, want the " ~ size(CHAIR_PARTS) ~ " chair parts " ~ toString(CHAIR_PARTS));
        const kept = got;  const del = [];
        reportFeatureInfo(context, id, "chair import (" ~ how ~ "): " ~ size(kept) ~ " chair parts, " ~ size(del) ~ " other bodies dropped");
    }, { "keepAll" : false });
