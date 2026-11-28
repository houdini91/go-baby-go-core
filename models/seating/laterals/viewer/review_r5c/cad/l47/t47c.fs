FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");

// ---------------- chair / wing-tip frame (v1.1) ----------------
export const P0 = [131.3, 80.7];  export const AXH = [0.79577626, 0.60559074];  export const TH = [-0.6083053, 0.79370313];
export const D_SHIFT = 2.0;
export const Z0 = 227.8;  export const SHEAR = [0.8 / 32.9, 2.7 / 32.9];  export const ZREF = 244.25;
export const LD = 0.0565;  export const LT = 0.069;  export const ZC = 227.0;        // blade lean (measured on the original wing, gen_r5.py)
// ---------------- mount X (S frame; plug local frame = S at the seated pose) ----------------
export const XD = [2.5, 19.5];  export const XZ = [210.0, 300.0];  export const XT_END = 10.0;     // plug 17 x 90 stadium, mouth to t' 10
export const XCLR = 0.35;  export const LIPC = 0.25;  export const WEDGE = 1.5;  export const WEDGE_L = 6.0;

// ---------------- small helpers ----------------
export function v3(x, y, z) returns Vector { return vector(x, y, z) * millimeter; }
export function r1(x) returns number { return roundToPrecision(x, 1); }
export function solids(context is Context, of is Id) returns Query { return qBodyType(qCreatedBy(of, EntityType.BODY), BodyType.SOLID); }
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
// wing-tip frame point (mm vector)
export function Q(d is number, t is number, z is number) returns Vector
{
    const dd = d + D_SHIFT;
    return vector(P0[0] + dd * AXH[0] + t * TH[0] + (ZREF - Z0) * SHEAR[0], P0[1] + dd * AXH[1] + t * TH[1] + (ZREF - Z0) * SHEAR[1], z);
}
export function dirT() returns Vector { return normalize(vector(TH[0], TH[1], 0)); }
export function leanV() returns Vector { return vector(LD * AXH[0] + LT * TH[0], LD * AXH[1] + LT * TH[1], 0); }
// S-frame point -> world (mm vector)
export function QS(d is number, t is number, z is number) returns Vector { return Q(d + LD * (z - ZC), t + LT * (z - ZC), z); }
// LEANED sketch plane at d' = d0 (S frame), spanned by t' and the leaned z direction: S point (t', z) -> 2D coords
export function tzS() returns Vector { return leanV() + vector(0, 0, 1); }
// TEARDROP bore p0 -> p1, tip toward `up`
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
export const SF_ON = true;  export const SF_R = 3.4;  export const SF_D = 0.3;                             // pin spot-face: land radius (head Ø10.4 + 1.3), depth below the bulge's lowest point
export const SF_RO = 4.7;  export const SF_H3 = 2.5;                                             // lane 19: spot-face rim radius on the face (centred on the pin axis); loft run-on above the face plane
// lane 32 (reviews2 mech-strength finding 1): PIN_T -3.2 -> +5.0. At -3.2 the Ø5.5 bores + the 8 AF nut columns (inner face to the nut
// top) lined up with the bolt channel / tip-block slot: mesh sections 1.45-1.8 x fuse (l32/plug_sweep_ps1d.log). At +5.0 (rear of the
// latch zone, low moment) the local estimate (l32/plug_sweep.py PINMOVE -3.2,5 HEXFLAT NUT_TOP 13.6) gives the reviewer's method >= 2.06
// all along (min = the throat); both hexes now FLATS facing +-t' (rot 30): t' extent +-4.0, 1.0 under the plug's rear face (9.6-10.0).
// lane 37 (D-sp-012 D): M5 -> M3 x 20 DIN 7991 + M3 nut (home stock, chair size). The M5 head (r 4.95) at t' +5 reached t' 10 = the
// plug tip (~0.05 countersink wall, owner 'sphere'); the M3 head r 3.0 leaves XT_END - PIN_T - CSK_R2 = 2.0. Bore Ø3.4, countersink
// r PIN_BR .. CSK_R2 over CSK_H (90 deg), nut AF 5.5 x 2.4, spot-face land r SF_R.
export const PIN_T = 5.0;  export const PIN_Z = [222.0, 266.0];  export const CSK_R2 = 3.0;  export const CSK_H = 1.3;  export const PIN_LEN = 20.0;  export const NUT_T = 2.4;
export const PIN_BR = 1.7;  export const PIN_NUT_AF = 5.5;  export const PIN_HEAD_R = 2.95;  export const PIN_HEAD_K = 1.65;  export const PIN_SHANK_R = 1.5;
// the wing's pin holes (both positions): 90 deg countersink Ø10.4 + Ø5.5 through the outer wall into the socket. sx = side.
// pin axis: the socket wall's normal (the wall leans 3.2 deg; a horizontal axis would make the 1.5 entry arc cross the wall
// up to ~0.24 off its tangent point = up to ~33 deg). The kit's pin/nut features must use the same axis (TODO in the kit:
// unshear(pinAxis) in the S-as-F construction frame instead of dirD).
export function pinAxis(sx is number) returns Vector
{
    const wn = normalize(cross(dirT(), tzS()));
    const n = wn[0] * AXH[0] + wn[1] * AXH[1] < 0 ? -wn : wn;        // pointing outboard (+d')
    return normalize(vector(sx * n[0], n[1], n[2]));
}
// static-pin holes: ONE revolve per pin = the Ø5.5 hole from inside the socket (entry edge rounded R1.5 by the pin-edge rounds
// pass), teardrop roof, plus the DIN 7991 countersink on the outer face. Axis = pinAxis.
export function pinHoles(context is Context, id is Id, wing is Query, sx is number)
{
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
        // (along the face normal nf = the parent's view) meets the face plane, so land and rim are concentric seen from the parent side.
        // Its radius holds the screw head's path (r PIN_HEAD_R + 0.3 along the axis, an ellipse 1 / cos(tilt) long in the face plane):
        // R = max(SF_RO, offset + (PIN_HEAD_R + 0.3) / cos(tilt) + 0.2), the larger of the two pins for both.
        const c2a = cw + ax * c0;  const lc = cw + ax * land;
        const c2 = lc + nf * dot(c2a - lc, nf);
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
        var rr = 0;
        for (var r0 in [2.0, 1.5])
            if (rr == 0 && size(rim) > 0 && attempt(context, id + ("sfr" ~ i ~ "r" ~ round(r0 * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(rim), "radius" : r0 * millimeter, "tangentPropagation" : true }); }))
                rr = r0;
        info = info ~ "spot-face rim z" ~ PIN_Z[i] ~ " R" ~ rr ~ " (" ~ size(rim) ~ " edges); ";
        if (rr == 0) warn(context, "spot-face rim round failed at the pin z " ~ PIN_Z[i] ~ " (" ~ size(rim) ~ " edges)");
    }
    setVariable(context, "gbgPins", info);
}

// ---- stub test feature (stub47c.fs) ----
// lane 47 stub C: pinHoles (#5 concentric rims, 2-pass common R) on a stand-in wing (vertical cylinder R60 whose face passes the pin rays
// ~ x 161.5, like the bulged parent face); prints gbgPins / gbgPinRim / skipped, solids, volume removed
annotation { "Feature Type Name" : "GbG stub test" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        setVariable(context, "gbgSkipped", "");
        var r = "";
        try
        {
            fCylinder(context, id + "w", { "bottomCenter" : v3(101.5, 111.0, 190.0), "topCenter" : v3(101.5, 111.0, 300.0), "radius" : 60.0 * millimeter });
            const w = qCreatedBy(id + "w", EntityType.BODY);
            const v0 = evVolume(context, { "entities" : w }) / millimeter ^ 3;
            pinHoles(context, id + "ph", w, 1);
            var pins = "";  var rim = "";  try silent { pins = getVariable(context, "gbgPins");  rim = getVariable(context, "gbgPinRim"); }
            r = "solids " ~ size(evaluateQuery(context, qAllModifiableSolidBodies())) ~ " removed " ~ r1(v0 - evVolume(context, { "entities" : w }) / millimeter ^ 3) ~ " mm3 | " ~ rim ~ " | " ~ pins;
        }
        catch (e) { r = "THROW " ~ toString(e); }
        var skipped = "";  try silent { skipped = getVariable(context, "gbgSkipped"); }
        println("L47C -> " ~ r ~ " | skipped [" ~ skipped ~ "]");
    }, { "caseN" : -1 });
