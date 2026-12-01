FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");

// ---------------- chair / wing-tip frame (v1.1) ----------------
export const P0 = [131.3, 80.7];  export const AXH = [0.79577626, 0.60559074];  export const TH = [-0.6083053, 0.79370313];
export const D_SHIFT = 2.0;
export const Z0 = 227.8;  export const SHEAR = [0.8 / 32.9, 2.7 / 32.9];  export const ZREF = 244.25;
export const LD = 0.0565;  export const LT = 0.069;  export const ZC = 227.0;        // blade lean (measured on the original wing, gen_r5.py)
export const T_FRONT = -14.27;                                         // the wing's leading-edge face (S), measured on the original
// ---------------- mount X (S frame; plug local frame = S at the seated pose) ----------------
export const XD = [2.5, 19.5];  export const XZ = [210.0, 300.0];  export const XT_END = 10.0;     // plug 17 x 90 stadium, mouth to t' 10
export const XDC = 11.0;  export const XA = 8.5;  export const XZC = 255.0;
export const XCLR = 0.35;  export const LIPC = 0.25;  export const WEDGE = 1.5;  export const WEDGE_L = 6.0;
// ---- lane 27 (Concept A E8, lanes 20-26): straight push, ONE bolt square to the socket's parent wall into a pocket in the grown
// parent-side bulge. S frame, latched: bolt t' BOLT[0..1], d' BOLT[2..3] (8.0 past the wall d' 19.85), z BOLT[4..5].
export const BOLT = [-2.0, 8.8, 12.9, 27.85, 230.5, 257.5];
export const POCKET = [0.2, 0.5, 0.0, 0.25];                            // pocket clearance: front t', rear t', tip d', z (l22/pocket_all.py)
export const SOCK_T0 = -30.0;  export const ROOF_T0 = 6.0;  export const ROOF_RAMP = 3.0;  export const ROOF_RR = 2.0;  export const ROOF_ANG = 46.0;   // socket loft starts in front of the bulged face; teardrop roof ramps up from ROOF_T0 behind the mouth over ROOF_RAMP, ridge R ROOF_RR

// ---------------- small helpers ----------------
export function v3(x, y, z) returns Vector { return vector(x, y, z) * millimeter; }
export function r1(x) returns number { return roundToPrecision(x, 1); }
export function solids(context is Context, of is Id) returns Query { return qBodyType(qCreatedBy(of, EntityType.BODY), BodyType.SOLID); }
export function one(context is Context, q is Query, what is string) returns Query
{
    const b = evaluateQuery(context, qBodyType(q, BodyType.SOLID));
    if (size(b) != 1) throw regenError(what ~ ": expected 1 solid, found " ~ size(b));
    return b[0];
}
// attempt that records why it failed (box[] = the error / feature error text)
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
// wing-tip frame point (mm vector)
export function Q(d is number, t is number, z is number) returns Vector
{
    const dd = d + D_SHIFT;
    return vector(P0[0] + dd * AXH[0] + t * TH[0] + (ZREF - Z0) * SHEAR[0], P0[1] + dd * AXH[1] + t * TH[1] + (ZREF - Z0) * SHEAR[1], z);
}
export function dirD() returns Vector { return normalize(vector(AXH[0], AXH[1], 0)); }
export function dirT() returns Vector { return normalize(vector(TH[0], TH[1], 0)); }
export function leanV() returns Vector { return vector(LD * AXH[0] + LT * TH[0], LD * AXH[1] + LT * TH[1], 0); }
// S -> F shear (about z = ZC) as a world transform
export function shearS() returns Transform
{
    const l = leanV();
    return transform(matrix([[1, 0, l[0]], [0, 1, l[1]], [0, 0, 1]]), vector(-ZC * l[0], -ZC * l[1], 0) * millimeter);
}
// world point (mm vector) -> [d', t', z] in S
export function toS(p is Vector) returns array
{
    const bx = P0[0] + D_SHIFT * AXH[0] + (ZREF - Z0) * SHEAR[0];  const by = P0[1] + D_SHIFT * AXH[1] + (ZREF - Z0) * SHEAR[1];
    const rx = p[0] - bx;  const ry = p[1] - by;
    const det = AXH[0] * TH[1] - TH[0] * AXH[1];
    const d = (rx * TH[1] - TH[0] * ry) / det;  const t = (AXH[0] * ry - rx * AXH[1]) / det;
    return [d - LD * (p[2] - ZC), t - LT * (p[2] - ZC), p[2]];
}
export function mirX() returns Transform { return mirrorAcross(plane(v3(0, 0, 0), vector(1, 0, 0))); }
// box in the wing-tip frame (unsheared)
export function tipBox(context is Context, id is Id, d0, d1, t0, t1, z0, z1)
{
    fCuboid(context, id + "b", { "corner1" : v3(0, 0, 0), "corner2" : v3(d1 - d0, t1 - t0, z1 - z0) });
    const o = Q(d0, t0, z0);
    const xf = transform(v3(o[0], o[1], o[2])) * toWorld(coordSystem(vector(0, 0, 0) * meter, dirD(), vector(0, 0, 1)));
    opTransform(context, id + "x", { "bodies" : qCreatedBy(id + "b", EntityType.BODY), "transform" : xf });
}
// loft between two (d', z) polygons in the planes t' = t0 and t' = t1 (S frame), then sheared into the leaned frame
// S box (sheared)
export function sBox(context is Context, id is Id, d0, d1, t0, t1, z0, z1) returns Query
{
    tipBox(context, id, d0, d1, t0, t1, z0, z1);
    opTransform(context, id + "sh", { "bodies" : qCreatedBy(id + "b", EntityType.BODY), "transform" : shearS() });
    return qCreatedBy(id + "b", EntityType.BODY);
}
// largest angle (deg) between the two faces' normals along an edge (5 samples): < 10 = a seam, not an edge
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
export const WL_POCKET_RS = [2.0, 1.5];
export const WL_BACK_R = 1.5;
// l60 (9b): the pocket's rear face (fs47i: t' BOLT[1] + POCKET[1] = 9.3) sat 0.2 in front of where the socket's R1.5 back-loop round
// starts on the guide-wedge ramp (t' ~9.5): no room for the R1.5 pocket-mouth round, the right side (real V16) failed on that 27.6 edge.
// Wing lite's pocket now runs THROUGH the socket's back end (t' 10.35) to WL_POCKET_T1, and its inner face sits at d' WL_POCKET_D0 on the
// flat back face (inside the socket void everywhere in front of it): the sliver edge is gone, the mouth = front 90 deg edge, two z chains,
// and one 90 deg edge on the back face. Wing only (the kit never enters t' > 10.35); wall to the bulge surface >= 3.9 at t' 13.5.
export const WL_POCKET_D0 = 16.0;
export const WL_POCKET_T1 = 13.5;
// l58w fit fix: the kit's collar rear face sits 0.0-0.07 INTO the plain front face round the mouth's bottom (d' 9.6-10.4 and 17, z 205-212:
// it was laid against the fs47i rolled lip, which recessed the face there by 0.12-0.3). A shallow mouth flare on the socket tool gives
// it back: a ruled cone from the section grown WL_FLARE[2] at t' WL_FLARE[0] (in front of the face) to the plain section at
// t' WL_FLARE[1] (8 deg to the face: 0.77 deep x 5.5 wide on the plain front, 0.38 x 2.7 on the bulged front). Its edge with the face
// meets at ~8 deg (a seam, not rounded); its edge with the socket wall takes the R1.5 mouth round.
export const WL_FLARE = [T_FRONT - 0.5, T_FRONT + 0.77, 9.0];
export const WL_NQ = 8;  export const WL_NS = 24;  export const WL_NT = 40;           // socket section points: per bottom quarter arc, per side, over the top half
// round one group of edges: one fillet per radius in rs (rs[0], then one retry), a named error if none takes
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
// edges of `body` between a face in `a` and a face in `b`
export function wlBetween(context is Context, body is Query, a is Query, b is Query) returns array
{
    const fa = qIntersection([qOwnedByBody(body, EntityType.FACE), a]);
    const fb = qIntersection([qOwnedByBody(body, EntityType.FACE), b]);
    return evaluateQuery(context, qIntersection([qAdjacent(fa, AdjacencyType.EDGE, EntityType.EDGE), qAdjacent(fb, AdjacencyType.EDGE, EntityType.EDGE)]));
}
// ---- 2 socket. Roof radius rho(theta) about the top arc centre (S frame: x = d' - XDC, y = z - arc centre): the stadium arch
// (rho = a) outside the flanks' tangent points, the two 46 deg (world) flanks, the ROOF_RR ridge round; the same roof as roofSection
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
export function wlRho(r is map, th is number) returns number          // th in radians (plain number), 0 = +d', PI/2 = up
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
// the socket tool (UNSHEARED, S-as-F; the caller shears it): mouth prism (stadium) SOCK_T0 .. r0, roof ramp r0 .. r1 (loft, tangent
// to both prisms), roof prism r1 .. tA, guide-wedge tip tA .. tB (loft, tangent at tA, as plugBody). Back loop R WL_BACK_R.
export function wlSocket(context is Context, id is Id) returns Query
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

// ---- stub test feature (stub_pk.fs) ----
// l60 stub: wing-lite bolt pocket mouth, OLD pocket (rear t' 9.3, d0 17.85) vs NEW (WL_POCKET_D0 / _T1, through the socket back).
// Block wing per case (S box), real wlSocket tool (sheared, mirrored for R), pocket cut, mouth edges as wingLiteSideO, wlRound(WL_POCKET_RS).
// CTL: NEW L with rs [9.0] must throw. Results return as numbered 250-char throws (failed fillets make notices; console is dropped).
annotation { "Feature Type Name" : "GbG stub l60 pocket" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        const cases = [ { "n" : "OLD-L", "s" : 1, "d0" : XD[1] + XCLR - WEDGE - 0.5, "t1" : BOLT[1] + POCKET[1], "rs" : WL_POCKET_RS },
                        { "n" : "OLD-R", "s" : -1, "d0" : XD[1] + XCLR - WEDGE - 0.5, "t1" : BOLT[1] + POCKET[1], "rs" : WL_POCKET_RS },
                        { "n" : "NEW-L", "s" : 1, "d0" : WL_POCKET_D0, "t1" : WL_POCKET_T1, "rs" : WL_POCKET_RS },
                        { "n" : "NEW-R", "s" : -1, "d0" : WL_POCKET_D0, "t1" : WL_POCKET_T1, "rs" : WL_POCKET_RS },
                        { "n" : "CTL-NEW-L-R9", "s" : 1, "d0" : WL_POCKET_D0, "t1" : WL_POCKET_T1, "rs" : [9.0] } ];
        var out = "";
        for (var k = 0; k < size(cases); k += 1)
        {
            const c = cases[k];  const cid = id + ("c" ~ k);
            var res = "";
            try
            {
                const W = sBox(context, cid + "w", -5.0, 34.0, T_FRONT, 30.0, 200.0, 310.0);
                const sock = wlSocket(context, cid + "sk");
                opTransform(context, cid + "skh", { "bodies" : sock, "transform" : shearS() });
                const pk = sBox(context, cid + "bpk", c.d0, BOLT[3] + POCKET[2], BOLT[0] - POCKET[0], c.t1, BOLT[4] - POCKET[3], BOLT[5] + POCKET[3]);
                if (c.s < 0) opTransform(context, cid + "m", { "bodies" : qUnion([W, sock, pk]), "transform" : mirX() });
                opBoolean(context, cid + "b2", { "tools" : sock, "targets" : W, "operationType" : BooleanOperationType.SUBTRACTION });
                const sockF = qUnion([qCreatedBy(cid + "sk", EntityType.FACE), qCreatedBy(cid + "b2", EntityType.FACE)]);
                opBoolean(context, cid + "b3", { "tools" : pk, "targets" : W, "operationType" : BooleanOperationType.SUBTRACTION });
                const pockF = qUnion([qCreatedBy(cid + "bpk", EntityType.FACE), qCreatedBy(cid + "b3", EntityType.FACE)]);
                const wb = one(context, W, "block");
                var pm = [];  var ei = "";
                for (var e in wlBetween(context, wb, pockF, sockF))
                {
                    var cv = EdgeConvexityType.CONCAVE;  try silent { cv = evEdgeConvexity(context, { "edge" : e }); }
                    if (cv != EdgeConvexityType.CONVEX) continue;
                    pm = append(pm, e);
                    const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;
                    const q = toS(vector(abs(o[0]), o[1], o[2]));
                    ei = ei ~ " [L" ~ r1(evLength(context, { "entities" : e }) / millimeter) ~ " d" ~ r1(q[0]) ~ " t" ~ r1(q[1]) ~ " z" ~ r1(q[2]) ~ " dh" ~ r1(edgeDihedral(context, e)) ~ "]";
                }
                setVariable(context, "gbgWlEdgewise", "");
                var rr = "";
                try { rr = "R" ~ wlRound(context, cid + "r", pm, c.rs, c.n ~ " pocket mouth"); } catch (e2) { rr = "THROW " ~ toString(e2); }
                var ew = "";  try silent { ew = getVariable(context, "gbgWlEdgewise"); }
                res = size(pm) ~ " edges" ~ ei ~ " -> " ~ rr ~ " {" ~ ew ~ "} vol " ~ roundToPrecision(evVolume(context, { "entities" : wb }) / millimeter ^ 3, 0);
            }
            catch (e) { res = "THROW " ~ toString(e); }
            out = out ~ " ##" ~ c.n ~ ": " ~ res;
        }
        const ch = splitIntoCharacters(out);
        var kk = 0;
        for (var i = 0; i < size(ch); i += 250)
        {
            var piece = "";
            for (var j = i; j < min(i + 250, size(ch)); j += 1) piece = piece ~ ch[j];
            try { throw regenError("SO" ~ (kk < 10 ? "0" : "") ~ kk ~ " " ~ piece); } catch (e) { }
            kk += 1;
        }
    }, { "caseN" : -1 });
