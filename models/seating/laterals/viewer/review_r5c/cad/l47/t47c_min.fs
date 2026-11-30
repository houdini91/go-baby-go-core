FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");

export const P0 = [131.3, 80.7];  export const AXH = [0.79577626, 0.60559074];  export const TH = [-0.6083053, 0.79370313];
export const D_SHIFT = 2.0;
export const Z0 = 227.8;  export const SHEAR = [0.8 / 32.9, 2.7 / 32.9];  export const ZREF = 244.25;
export const LD = 0.0565;  export const LT = 0.069;  export const ZC = 227.0;
export const XD = [2.5, 19.5];  export const XZ = [210.0, 300.0];  export const XT_END = 10.0;
export const XCLR = 0.35;  export const LIPC = 0.25;  export const WEDGE = 1.5;  export const WEDGE_L = 6.0;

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
export function Q(d is number, t is number, z is number) returns Vector
{
    const dd = d + D_SHIFT;
    return vector(P0[0] + dd * AXH[0] + t * TH[0] + (ZREF - Z0) * SHEAR[0], P0[1] + dd * AXH[1] + t * TH[1] + (ZREF - Z0) * SHEAR[1], z);
}
export function dirT() returns Vector { return normalize(vector(TH[0], TH[1], 0)); }
export function leanV() returns Vector { return vector(LD * AXH[0] + LT * TH[0], LD * AXH[1] + LT * TH[1], 0); }
export function QS(d is number, t is number, z is number) returns Vector { return Q(d + LD * (z - ZC), t + LT * (z - ZC), z); }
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
export function pinHoles(context is Context, id is Id, wing is Query, sx is number)
{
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
        var rr = 0;
        for (var r0 in [2.0, 1.5])
            if (rr == 0 && size(rim) > 0 && attempt(context, id + ("sfr" ~ i ~ "r" ~ round(r0 * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(rim), "radius" : r0 * millimeter, "tangentPropagation" : true }); }))
                rr = r0;
        info = info ~ "spot-face rim z" ~ PIN_Z[i] ~ " R" ~ rr ~ " (" ~ size(rim) ~ " edges); ";
        if (rr == 0) warn(context, "spot-face rim round failed at the pin z " ~ PIN_Z[i] ~ " (" ~ size(rim) ~ " edges)");
    }
    setVariable(context, "gbgPins", info);
}

annotation { "Feature Type Name" : "GbG stub test" }
annotation { "Feature Type Name" : "GbG stub test" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        setVariable(context, "gbgSkipped", "");
        var r = "";
        try
        {
            const ax = pinAxis(1);  const cS = QS(XD[1] + XCLR, PIN_T, 244.0);  const fp = cS + ax * 8.0;  const ah = normalize(vector(ax[0], ax[1], 0));
            const cc = fp - ah * 60.0;   // stand-in bulge: vertical cylinder R60 whose face at the pins is ~ normal to the pin axis (the real bulge: ~6 deg)
            fCylinder(context, id + "w", { "bottomCenter" : v3(cc[0], cc[1], 190.0), "topCenter" : v3(cc[0], cc[1], 300.0), "radius" : 60.0 * millimeter });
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
