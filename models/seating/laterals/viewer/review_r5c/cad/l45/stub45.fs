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
export function dirD() returns Vector { return normalize(vector(AXH[0], AXH[1], 0)); }
export function dirT() returns Vector { return normalize(vector(TH[0], TH[1], 0)); }
export function leanV() returns Vector { return vector(LD * AXH[0] + LT * TH[0], LD * AXH[1] + LT * TH[1], 0); }
// S -> F shear (about z = ZC) as a world transform
export function shearS() returns Transform
{
    const l = leanV();
    return transform(matrix([[1, 0, l[0]], [0, 1, l[1]], [0, 0, 1]]), vector(-ZC * l[0], -ZC * l[1], 0) * millimeter);
}
// S-frame point -> world (mm vector)
export function QS(d is number, t is number, z is number) returns Vector { return Q(d + LD * (z - ZC), t + LT * (z - ZC), z); }
// world point (mm vector) -> [d', t', z] in S
export function toS(p is Vector) returns array
{
    const bx = P0[0] + D_SHIFT * AXH[0] + (ZREF - Z0) * SHEAR[0];  const by = P0[1] + D_SHIFT * AXH[1] + (ZREF - Z0) * SHEAR[1];
    const rx = p[0] - bx;  const ry = p[1] - by;
    const det = AXH[0] * TH[1] - TH[0] * AXH[1];
    const d = (rx * TH[1] - TH[0] * ry) / det;  const t = (AXH[0] * ry - rx * AXH[1]) / det;
    return [d - LD * (p[2] - ZC), t - LT * (p[2] - ZC), p[2]];
}
// box in the wing-tip frame (unsheared)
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

// ---------------- smooth geometry (lines + tangent arcs, splines, ONE loft) ----------------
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
    opLoft(context, id + "loft", def);
    var sks = [];
    for (var i = 0; i < size(secs); i += 1) sks = append(sks, qCreatedBy(id + ("p" ~ i), EntityType.BODY));
    opDeleteBodies(context, id + "dsk", { "entities" : qUnion(sks) });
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
// =============================================== KIT X (r5c) ===============================================
// Carrier = prismatic plug (17 x 90 stadium, straight push, no turn) with the bolt channel, the bar slot (3 web slots between 2
// fixed ribs) and the button well + collar (plug + 4.5 all round; parent side = ONE facet: the plug face plane d' 19.5 faired into
// the |x| 164.5 face) + r5b arm + tenon; the collar ends at the 5.5 mm NECK in front of the wing. Separate parts (lane 26, two-part
// direct press): BOLT (+ its spring) and BUTTON (cap flush in the facet + skirt + bar of 3 webs + tip bar, 2 snap arms; + its
// spring), the orange TELL strip, 2 x the ONE spring type (STOCK Lee Spring CI 012EG 13 M, music wire OD 5.54 x 0.30 x 44.45, reference), 2 x M3x20 DIN 7991 (lane 37, was M5) + 2 x M3
// nut (reference), 2 x flush cone caps.
export const PLUG_T0 = T_FRONT - 8.0;                                         // plug body starts inside the collar
export const COL_W = 4.5;  export const COL_T0 = T_FRONT - 9.0;               // collar: plug stadium + 4.5, front face 9 in front of the mouth
export const COL_ROLL = [4.5, 0.4, -19.3];   // lane 37 (A1): rear roll radius, arc start above / below the collar's nominal top / bottom (the loft overshoots 0.2 there: fs37c left a 146 deg step), t' where the arc turns vertical (>= the rear plane's max over d': no sliver at the rear face)
export const KIT_XMAX = 164.5;
// lane 39 (D-sp-016, lane 38 FLUSH SKIN): the collar + button parent side = the wing's skin plane x <= SKIN_X (wing face at the mouth
// 161.5: step -0.1..-0.4) in front of SKIN_T, meeting the button facet d' PATCH_D in an R SKIN_R crease (t' ~ -20.6), instead of the
// |x| 164.5 face (the +1.4..+3.0 ledge at the joint, l38/step_before_after.log). The skin cut runs on the WHOLE carrier (the plug's
// front reaches t' -22.3, in front of the crease); the button's top is the cut carrier (flush by construction).
export const SKIN_X = 161.4;  export const SKIN_T = -14.6;  export const SKIN_R = 8.0;
// lane 39: the skin CUTTER (world solids, built under id): x >= SKIN_X plus the R SKIN_R crease blend made by CUTTING (the spandrel
// between the x plane, the facet plane d' PATCH_D and their R SKIN_R round, extruded along the crease line), minus the region
// t' >= SKIN_T. A fillet cannot make this round: the new crease (t' ~ -20.6) lies 1.2 in front of the collar's rear face, so the
// facet strip is narrower than the R8 set-back (2.7) at the collar ears (MCP stub l39: R8 / R5 / R3 fillets all failed). Exact
// planes (lane 38 l38/skin.py Kr): n1 = world x, n2 = grad d' (toS is affine).
export function skinCutter(context is Context, id is Id) returns Query
{
    const p0 = QS(10.0, -20.0, 244.0);  const s0 = toS(p0);
    const g = vector(toS(p0 + vector(1, 0, 0))[0] - s0[0], toS(p0 + vector(0, 1, 0))[0] - s0[0], toS(p0 + vector(0, 0, 1))[0] - s0[0]);
    const n1 = vector(1, 0, 0);  const c1 = SKIN_X;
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
    fCuboid(context, id + "x", { "corner1" : v3(SKIN_X, -400, -400), "corner2" : v3(SKIN_X + 300, 400, 800) });
    opBoolean(context, id + "xu", { "tools" : qUnion([solids(context, id + "x"), solids(context, id + "sp")]), "operationType" : BooleanOperationType.UNION });
    sBox(context, id + "r", -200.0, 200.0, SKIN_T, 300.0, -100.0, 600.0);
    opBoolean(context, id + "m", { "tools" : qCreatedBy(id + "r" + "b", EntityType.BODY), "targets" : solids(context, id + "x"), "operationType" : BooleanOperationType.SUBTRACTION });
    const q = solids(context, id + "x");
    if (size(evaluateQuery(context, q)) != 1) throw regenError("skin cutter: " ~ size(evaluateQuery(context, q)) ~ " solids (expected 1)");
    return q;
}
// lane 44 (D-sp-019 option B): the finished skin (x plane + R SKIN_R crease blend + facet d' PATCH_D) raised RISE_D (outward in d')
// near the collar's parent-side rear corner, smoothstep in t' from RISE_T[0] (0) to RISE_T[1] (full, at / in front of the rear plane),
// so the collar's rear face keeps a strip >= the rise all along z (no zero-width crescent at the plug arcs' tangency).
export const RISE_T = [-24.0, -19.5];
export function riseS(t is number) returns number
{
    const s = (t - RISE_T[0]) / (RISE_T[1] - RISE_T[0]);
    if (s <= 0) return 0;
    if (s >= 1) return 1;
    return s * s * (3 - 2 * s);
}
// the skin cutter with the rise: ONE extrusion along the crease line u of the region outside the raised skin profile (x line, the
// R SKIN_R arc, the facet line; each point moved RISE_D * riseS(t') along +d', fitted by ONE spline through the rise zone, exact line /
// arc outside it), minus t' >= SKIN_T. delta 0 = the lane 39 cutter's shape (x plane + spandrel), as one body.
export function skinCutterRise(context is Context, id is Id, delta is number) returns Query
{
    const p0 = QS(10.0, -20.0, 244.0);  const s0 = toS(p0);
    const g = vector(toS(p0 + vector(1, 0, 0))[0] - s0[0], toS(p0 + vector(0, 1, 0))[0] - s0[0], toS(p0 + vector(0, 0, 1))[0] - s0[0]);
    const n1 = vector(1, 0, 0);  const c1 = SKIN_X;
    const n2 = normalize(g);  const c2 = (PATCH_D - s0[0]) / norm(g) + dot(n2, p0);
    const u = normalize(cross(n1, n2));  const R = SKIN_R;
    const CC = ((c1 - R) * cross(n2, u) + (c2 - R) * cross(u, n1) + dot(u, p0) * cross(n1, n2)) / dot(n1, cross(n2, u));
    const V = CC + (n1 + n2) * (R / (1 + dot(n1, n2)));  const T1 = CC + n1 * R;  const T2 = CC + n2 * R;
    const O = CC - u * 300.0;  const ey = cross(u, n1);
    const p2 = function(P) { return vector(dot(P - CC, n1), dot(P - CC, ey)) * millimeter; };
    const Dd = vector(AXH[0], AXH[1], 0);
    const mv = function(P) { return P + Dd * (delta * riseS(toS(P)[1])); };
    const dX = normalize(T1 - V);  const dF = normalize(T2 - V);
    const Om = acos(max(-1, min(1, dot(n1, n2))));
    const arcP = function(w) { return CC + (n1 * sin((1 - w) * Om) + n2 * sin(w * Om)) * (R / sin(Om)); };
    // x line: t' at T1 + s dX is linear in s
    const tT1 = toS(T1)[1];  const kX = toS(T1 + dX)[1] - tT1;
    const s24 = (RISE_T[0] - tT1) / kX;
    if (s24 <= 0) throw regenError("skin rise: the rise start t' " ~ RISE_T[0] ~ " lies on the crease arc (T1 t' " ~ r1(tT1) ~ ")");
    // arc parameter where t' = RISE_T[1] (t' grows from T1 to T2 along the arc)
    if (toS(T2)[1] <= RISE_T[1]) throw regenError("skin rise: the arc ends before the rise end (T2 t' " ~ r1(toS(T2)[1]) ~ ")");
    var lo = 0.0;  var hi = 1.0;
    for (var i = 0; i < 40; i += 1) { const m = (lo + hi) / 2;  if (toS(arcP(m))[1] < RISE_T[1]) lo = m; else hi = m; }
    const w1 = hi;
    var pts = [];
    for (var i = 0; i <= 8; i += 1) pts = append(pts, mv(T1 + dX * (s24 * (1 - i / 8))));
    for (var i = 1; i <= 8; i += 1) pts = append(pts, mv(arcP(w1 * i / 8)));
    var L = 0;  for (var i = 1; i < size(pts); i += 1) L += norm(pts[i] - pts[i - 1]);
    var sp = [];  for (var P in pts) sp = append(sp, p2(P));
    const a1 = arcP(w1);  const tA = normalize(arcP(w1 + 1e-4) - a1);
    const tEnd = vector(dot(tA, n1), dot(tA, ey)) * (L * millimeter);
    const tSta = vector(dot(-dX, n1), dot(-dX, ey)) * (L * millimeter);
    const F0 = T1 + dX * 150.0;  const B = mv(T2) + dF * 60.0;
    const sk = newSketchOnPlane(context, id + "sk", { "sketchPlane" : plane(O * millimeter, u, n1) });
    skLineSegment(sk, "lx", { "start" : p2(F0), "end" : p2(pts[0]) });
    skFitSpline(sk, "sr", { "points" : sp, "startDerivative" : tSta, "endDerivative" : tEnd });
    skArc(sk, "a", { "start" : p2(mv(a1)), "mid" : p2(mv(arcP((w1 + 1) / 2))), "end" : p2(mv(T2)) });
    skLineSegment(sk, "lf", { "start" : p2(mv(T2)), "end" : p2(B) });
    skLineSegment(sk, "c1", { "start" : p2(B), "end" : p2(B + n2 * 150.0) });
    skLineSegment(sk, "c2", { "start" : p2(B + n2 * 150.0), "end" : p2(F0 + n1 * 150.0) });
    skLineSegment(sk, "c3", { "start" : p2(F0 + n1 * 150.0), "end" : p2(F0) });
    skSolve(sk);
    opExtrude(context, id + "x", { "entities" : qSketchRegion(id + "sk"), "direction" : u, "endBound" : BoundingType.BLIND, "endDepth" : 600.0 * millimeter });
    opDeleteBodies(context, id + "dsk", { "entities" : qCreatedBy(id + "sk", EntityType.BODY) });
    if (size(evaluateQuery(context, solids(context, id + "x"))) != 1) throw regenError("skin rise cutter: the profile extrusion was not ONE solid");
    sBox(context, id + "r", -200.0, 200.0, SKIN_T, 300.0, -100.0, 600.0);
    opBoolean(context, id + "m", { "tools" : qCreatedBy(id + "r" + "b", EntityType.BODY), "targets" : solids(context, id + "x"), "operationType" : BooleanOperationType.SUBTRACTION });
    const q = solids(context, id + "x");
    if (size(evaluateQuery(context, q)) != 1) throw regenError("skin rise cutter: " ~ size(evaluateQuery(context, q)) ~ " solids (expected 1)");
    return q;
}
// ---- lane 27: latch (lane 26 l26/final.py + sketch_twopart_8cb5.png), S frame, LATCHED; Q frame built, sheared with the kit
export const PATCH_D = XD[1];                                           // the button facet = the plug's parent face plane d' 19.5 (37 deg to the |x| 164.5 face)
export const NECK = 5.5;                                                // collar rear 5.5 in front of the wing (lane 20 pinch: straight push)
export const COL_REAR_NORING = [-14.7699, 0.023, 0.0005];                              // lane 12: collar rear plane t' = a + b d' + c z, now INSIDE the lip ring (the ring is the collar's back; was -14.7699 + 0.023 d' + 0.0005 z)
// convex edges of `body` whose midpoint lies in the S box (d0..d1, t0..t1, z0..z1); smooth edges never count
export function convexIn(context is Context, body is Query, b is array, sx is number) returns array
{
    var out = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        var q = [0, 0, -1e9];                                            // lane 27: an odd edge is skipped, never fails the build
        try { if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX) { const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  q = toS(vector(sx * o[0], o[1], o[2])); } } catch (err) { guardFail(context, "convexIn edge scan " ~ toString(err), e); }
        if (q[0] > b[0] && q[0] < b[1] && q[1] > b[2] && q[1] < b[3] && q[2] > b[4] && q[2] < b[5]) out = append(out, e);
    }
    return out;
}

// lane 27 (lead / owner rule 'no silent fallbacks'): an edge whose evaluation throws is never skipped quietly: a named WARNING
// with its world location (or 'no box' when even the box fails), listed in the feature message.
export function guardFail(context is Context, what is string, e)
{
    var at = "no box";
    try silent { const bb = evBox3d(context, { "topology" : e });  const m = (bb.minCorner + bb.maxCorner) / 2 / millimeter;  at = "world " ~ r1(m[0]) ~ "," ~ r1(m[1]) ~ "," ~ r1(m[2]); }
    var l = "?";  try silent { l = r1(evLength(context, { "entities" : e }) / millimeter); }                 // lane 28: + length and face count (diagnosis)
    var nf = "?";  try silent { nf = size(evaluateQuery(context, qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE))); }
    warn(context, "GUARD " ~ what ~ ": edge evaluation failed at " ~ at ~ " (L " ~ l ~ ", " ~ nf ~ " faces)");
}

// lane 45 option 1: rolling-ball CUT blend along a convex edge e of body: loft of spandrel sections (edge vertex, the two face
// tangent lines, the R arc) at N+1 stations, plus one station EXT beyond the rear end (larger t'), subtracted from body.
export function ballCut(context is Context, id is Id, body is Query, e is Query, R is number, EXT is number) returns string
{
    const fs = evaluateQuery(context, qAdjacent(e, AdjacencyType.EDGE, EntityType.FACE));
    if (size(fs) != 2) return "faces " ~ size(fs);
    const pa = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0 }).origin / millimeter;
    const pb = evEdgeTangentLine(context, { "edge" : e, "parameter" : 1 }).origin / millimeter;
    const rearAtEnd = toS(pb)[1] > toS(pa)[1];
    const N = 8;
    var us = [];  for (var i = 0; i <= N; i += 1) us = append(us, i / N);
    us = rearAtEnd ? append(us, 1 + 1e-9) : concatenateArrays([[-1e-9], us]);
    var profs = [];  var j = 0;
    for (var u in us)
    {
        const uu = max(0, min(1, u));
        const tl = evEdgeTangentLine(context, { "edge" : e, "parameter" : uu });
        var P = tl.origin / millimeter;  const tg = tl.direction;
        var nn = [];
        for (var f in fs) { const d = evDistance(context, { "side0" : f, "side1" : tl.origin });  nn = append(nn, evFaceTangentPlane(context, { "face" : f, "parameter" : d.sides[0].parameter }).normal); }
        if (u > 1) P = P + tg * EXT;
        if (u < 0) P = P - tg * EXT;
        const n0 = normalize(nn[0] - tg * dot(nn[0], tg));  const n1 = normalize(nn[1] - tg * dot(nn[1], tg));
        const C = P - (n0 + n1) * (R / (1 + dot(n0, n1)));
        const T0 = C + n0 * R;  const T1 = C + n1 * R;  const M = C + normalize(n0 + n1) * R;
        const g = 0.4;  const Vx = P + (n0 + n1) * g;  const T0x = T0 + n0 * g;  const T1x = T1 + n1 * g;
        const ey = cross(tg, n0);
        const p2 = function(X) { return vector(dot(X - P, n0), dot(X - P, ey)) * millimeter; };
        const sid = id + ("s" ~ j);  j += 1;
        const sk = newSketchOnPlane(context, sid, { "sketchPlane" : plane(P * millimeter, tg, n0) });
        skLineSegment(sk, "a", { "start" : p2(T0), "end" : p2(T0x) });
        skLineSegment(sk, "b", { "start" : p2(T0x), "end" : p2(Vx) });
        skLineSegment(sk, "c", { "start" : p2(Vx), "end" : p2(T1x) });
        skLineSegment(sk, "d", { "start" : p2(T1x), "end" : p2(T1) });
        skArc(sk, "r", { "start" : p2(T1), "mid" : p2(M), "end" : p2(T0) });
        skSolve(sk);
        profs = append(profs, qSketchRegion(sid));
    }
    opLoft(context, id + "lf", { "profileSubqueries" : profs, "bodyType" : ToolBodyType.SOLID });
    var sks = [];  for (var i = 0; i < j; i += 1) sks = append(sks, qCreatedBy(id + ("s" ~ i), EntityType.BODY));
    opDeleteBodies(context, id + "dsk", { "entities" : qUnion(sks) });
    opBoolean(context, id + "cut", { "tools" : solids(context, id + "lf"), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    return "ok";
}
// ---- stub test feature (stub_roll.fs) ----
export function batchR(context is Context, id is Id, edges is array, rs is array) returns number
{
    for (var rr in rs) if (attempt(context, id + ("b" ~ round(rr * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(edges), "radius" : rr * millimeter }); })) return rr;
    return 0;
}
export const XCLR = 0.35;  export const WEDGE = 1.5;  export const WEDGE_L = 6.0;
export function one(context is Context, q is Query, what is string) returns Query
{
    const b = evaluateQuery(context, qBodyType(q, BodyType.SOLID));
    if (size(b) != 1) throw regenError(what ~ ": expected 1 solid, found " ~ size(b));
    return b[0];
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
// plug blade (UNSHEARED): stadium (XA + grow) x (45 + grow) from t' t0 to XT_END + grow, guide-wedge taper WEDGE over the last
// WEDGE_L (one smooth loft, tangent to the straight part), rear edge round R3 (warning if it fails). Returns the solid.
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
// ---- lane 41 stub: collar loft + rear trims (+ rolls) + REAL plug (stadium, sheared) + skin cut + collar rounds (batched)
export function topBot(context is Context, body is Query, d is number, t is number) returns string
{
    var th = "-";
    try silent { const h = evRaycast(context, { "entities" : body, "ray" : line(QS(d, t, 340.0) * millimeter, normalize(QS(d, t, 0.0) - QS(d, t, 1.0))), "closest" : false });
        if (size(h) >= 2) th = roundToPrecision(h[0].intersection[2] / millimeter, 2) ~ "/" ~ roundToPrecision(h[size(h) - 1].intersection[2] / millimeter, 2); }
    return th;
}
annotation { "Feature Type Name" : "GbG stub test" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 9999] } as IntegerBoundSpec); }
    {
        // 0 = CONTROL (lane 39: loft + R4.5 roll cutters, must leave sharp corner edges); 1 = (ii) level loft end (extra section at
        // -21.8) + roll R2.5 from there; 2 = (iii) NO roll cutters: the loft's last sections carry the roll (top / bottom fall along the arc)
        const k = definition.caseN;
        const opt = floor(k / 1000);  const kb = k % 1000;  const RISE = kb >= 100 ? (kb - 100) / 10 : -1;  const kl = kb >= 100 ? 2 : kb;   // lane 45: opt 1 = ball cut, 2 = roll ended at d' ROLL_DEND   // lane 44: 1xx = case 2 order + rise (xx / 10 mm)
        const cid = id + ("c" ~ k);
        setVariable(context, "gbgSkipped", "");  setVariable(context, "gbgLowR", "");
        var r = "";
        try
        {
            const fx = function(t) { return (SKIN_X - Q(0, t, 0)[0]) / dirD()[0]; };
            const nose = [4.2, 229.0, 253.0, 2.0];
            const NOSE_DD = (KIT_XMAX - SKIN_X) / dirD()[0];
            const W0 = XDC - XA - COL_W;  const W1 = XDC + XA + COL_W;  const ZB = XZ[0] - COL_W;  const ZT = XZ[1] + COL_W;
            var cl = [[-42.4, nose[0] - NOSE_DD, fx(-42.4) + 3.0, nose[1], nose[2], nose[3]], [-41.0, 3.0 - NOSE_DD, fx(-41.0) + 3.0, 224.0, 258.0, 3.0], [-38.5, 2.5 - NOSE_DD / 2, fx(-38.5) + 3.0, 218.0, 266.0, 5.0],
                [-33.0, 2.5, fx(-33.0) + 3.0, 213.0, 273.0, 7.0], [-27.0, 2.5, fx(-27.0) + 3.0, 209.0, 288.0, 9.0], [COL_T0, W0, W1, ZB, ZT, 10.0]];
            var roll = undefined;
            if (k == 0) { cl = concatenateArrays([cl, [[-14.0, W0, W1, ZB, ZT, 10.0], [-9.0, W0, W1, ZB, ZT, 10.0]]]);  roll = [4.5, 0.4, -19.3]; }
            if (k == 1) { cl = concatenateArrays([cl, [[-21.8, W0, W1, ZB, ZT, 10.0], [-14.0, W0, W1, ZB, ZT, 10.0], [-9.0, W0, W1, ZB, ZT, 10.0]]]);  roll = [2.5, 0.3, -19.3]; }
            if (opt == 2) { cl = concatenateArrays([cl, [[-14.0, W0, W1, ZB, ZT, 10.0], [-9.0, W0, W1, ZB, ZT, 10.0]]]);  roll = [4.5, 0.4, -19.3]; }
            else if (kl == 2 || kl == 3 || kl == 4)
            {   // lane 43 (a''): k 4 keeps the crest to -19.9 (0.6 / 1.9) and continues the roll STRAIGHT (slope ~1.2 = ~50 deg) through the
                // rear plane (t' -19.44..-19.95), so the top / bottom meet the rear face at ~40 deg (>= 30), never tangent
                const dl = k == 4 ? [[-21.0, 0.6], [-19.9, 1.9], [-18.5, 3.6], [-14.0, 9.0]] : [[-21.0, 0.6], [-19.9, 1.9], [-18.5, 4.3], [-14.0, 4.3], [-9.0, 4.3]];
                for (var s in dl) cl = append(cl, [s[0], W0, W1, ZB + s[1], ZT - s[1], 10.0]);
            }
            var csecs = [];
            for (var s in cl) csecs = append(csecs, { "c" : Q((s[1] + s[2]) / 2, s[0], (s[3] + s[4]) / 2), "n" : dirT(), "w" : s[2] - s[1], "h" : s[4] - s[3], "r" : s[5], "x" : dirD() });
            rrLoft(context, cid + "col", csecs, false, false);
            opTransform(context, cid + "cps", { "bodies" : solids(context, cid + "col"), "transform" : shearS() });
            const outer = solids(context, cid + "col");
            const CR = [COL_REAR_NORING[0] - (NECK - 0.25), COL_REAR_NORING[1], COL_REAR_NORING[2]];
            const o = Q(XDC, CR[0] + CR[1] * XDC + CR[2] * XZC, XZC);
            const n = normalize(dirT() - dirD() * CR[1] - vector(0, 0, 1) * CR[2]);
            fCuboid(context, cid + "rp", { "corner1" : v3(-300, -300, 0), "corner2" : v3(300, 300, 300) });
            opTransform(context, cid + "rpt", { "bodies" : solids(context, cid + "rp"), "transform" : shearS() * toWorld(coordSystem(o * millimeter, normalize(cross(vector(0, 0, 1), n)), n)) });
            fCuboid(context, cid + "xt", { "corner1" : v3(SKIN_X, -400, -400), "corner2" : v3(SKIN_X + 300, 400, 800) });
            sBox(context, cid + "pt", PATCH_D, 80.0, -80.0, 40.0, 150.0, 350.0);
            if (RISE >= 0)
            {   // lane 44: the x / facet trims stay out of the rise zone (the raised skin cutter trims it after the union)
                for (var zb in ["zx", "zp"]) sBox(context, cid + zb, 15.0, 80.0, RISE_T[0] - 0.5, 40.0, 150.0, 350.0);
                opBoolean(context, cid + "zxs", { "tools" : qCreatedBy(cid + "zx" + "b", EntityType.BODY), "targets" : solids(context, cid + "xt"), "operationType" : BooleanOperationType.SUBTRACTION });
                opBoolean(context, cid + "zps", { "tools" : qCreatedBy(cid + "zp" + "b", EntityType.BODY), "targets" : qCreatedBy(cid + "pt" + "b", EntityType.BODY), "operationType" : BooleanOperationType.SUBTRACTION });
            }
            var tools = [solids(context, cid + "rp"), solids(context, cid + "xt"), qCreatedBy(cid + "pt" + "b", EntityType.BODY)];
            if (roll != undefined)
                for (var kk = 0; kk < 2; kk += 1)
                {
                    const sg = kk == 0 ? 1 : -1;  const zt = (kk == 0 ? ZT : ZB) + sg * roll[1];
                    const zc = zt - sg * roll[0];  const tc = roll[2] - roll[0];
                    const RL = cid + ("rl" ~ kk);
                    sBox(context, RL + "b", -2.2, opt == 2 ? 13.0 : 40.0, tc, tc + 30.0, kk == 0 ? zc : zc - 40.0, kk == 0 ? zc + 40.0 : zc);
                    cylAx(context, RL + "c", QS(-12.0, tc, zc), QS(42.0, tc, zc), roll[0]);
                    opBoolean(context, RL + "x", { "tools" : solids(context, RL + "c"), "targets" : qCreatedBy(RL + "b" + "b", EntityType.BODY), "operationType" : BooleanOperationType.SUBTRACTION });
                    tools = append(tools, qCreatedBy(RL + "b" + "b", EntityType.BODY));
                }
            opBoolean(context, cid + "trm", { "tools" : qUnion(tools), "targets" : outer, "operationType" : BooleanOperationType.SUBTRACTION });
            const plug = plugBody(context, cid + "plug", PLUG_T0, 0.0, false);
            opTransform(context, cid + "pks", { "bodies" : plug, "transform" : shearS() });
                            opBoolean(context, cid + "u", { "tools" : qUnion([outer, plug]), "operationType" : BooleanOperationType.UNION });
                var cut = RISE >= 0 ? skinCutterRise(context, cid + "skc", RISE) : skinCutter(context, cid + "skc");
                opBoolean(context, cid + "skcc", { "tools" : cut, "targets" : qSubtraction(qBodyType(qCreatedBy(cid, EntityType.BODY), BodyType.SOLID), cut), "operationType" : BooleanOperationType.SUBTRACTION });
            const bq = qContainsPoint(qBodyType(qCreatedBy(cid, EntityType.BODY), BodyType.SOLID), QS(15.0, -8.0, 228.0) * millimeter);
            const nb = size(evaluateQuery(context, bq));
            const nAll = size(evaluateQuery(context, qBodyType(qCreatedBy(cid, EntityType.BODY), BodyType.SOLID)));
            var prof = "";
            for (var t in [-27.0, -25.0, -24.0, -23.0, -22.0, -21.5, -21.0, -20.5, -20.0, -19.75, -19.5]) prof = prof ~ " " ~ t ~ ":" ~ topBot(context, bq, 10.0, t) ~ "," ~ topBot(context, bq, 15.0, t);
            var stp = "";
            for (var t in [-30.0, -27.0, -25.0, -24.0, -23.0, -22.0, -21.0, -20.5, -20.0, -19.7])
            {   // lane 44: the skin step = max over z of (the body's top along -x) - SKIN_X; and the top's d' along -d' at d' rays
                var mx = -99.0;  var dd = "";
                for (var z in [212.0, 222.0, 244.0, 270.0, 288.0, 298.0])
                {
                    const x0 = QS(0, t, z)[0];  const dq = (SKIN_X - x0) / (QS(1, t, z)[0] - x0);  const P = QS(dq, t, z) + vector(30.0, 0, 0);
                    try silent { const h = evRaycast(context, { "entities" : bq, "ray" : line(P * millimeter, vector(-1, 0, 0)), "closest" : true });  if (size(h) > 0) mx = max(mx, h[0].intersection[0] / millimeter - SKIN_X); }
                    try silent { const h2 = evRaycast(context, { "entities" : bq, "ray" : line(QS(40.0, t, z) * millimeter, -dirD()), "closest" : true });  if (size(h2) > 0) dd = dd ~ "/" ~ roundToPrecision(toS(h2[0].intersection / millimeter)[0], 2); }
                }
                stp = stp ~ " " ~ t ~ ": step " ~ roundToPrecision(mx, 2) ~ " d'" ~ dd;
            }
            const ebx = [-40.0, 30.0, -44.0, -12.1, 165.0, 315.0];
            const ce = convexIn(context, bq, ebx, 1);
            var ceC = [];  for (var e in ce) { var q = [0, 0, 0];  try silent { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); }  if (!(q[0] < -2.0 || q[2] < 195.0)) ceC = append(ceC, e); }
            var cpre = "";  var npre = 0;
            for (var e in convexIn(context, bq, [-40.0, 30.0, -28.0, -15.0, 165.0, 315.0], 1))
            {
                var a = -1;  var q = [0, 0, 0];  var l = 0;
                try silent { a = edgeDihedral(context, e);  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);  l = evLength(context, { "entities" : e }) / millimeter; }
                if (q[2] < 214.0 || q[2] > 296.0) { npre += 1;  cpre = cpre ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(l) ~ " a " ~ r1(a) ~ ")"; }
            }
            var bc = "";
            if (opt == 1)
            {   // lane 45: rolling-ball cut R2 along the roll x raised-skin corner edges, BEFORE the collar rounds
                var cs = [];
                for (var e in convexIn(context, bq, [15.0, 30.0, -25.5, -19.0, 195.0, 315.0], 1))
                {
                    var a = -1;  var q = [0, 0, 0];  var l = 0;
                    try silent { a = edgeDihedral(context, e);  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);  l = evLength(context, { "entities" : e }) / millimeter; }
                    if ((q[2] < 214.0 || q[2] > 296.0) && q[1] < -20.5 && a >= 45) cs = append(cs, { "e" : e, "s" : "(d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(l) ~ " a " ~ r1(a) ~ ")" });
                }
                var jb = 0;
                for (var m in cs)
                {
                    jb += 1;
                    const res = attempt(context, cid + ("bc" ~ jb), function(sid) { ballCut(context, sid, bq, m.e, 2.0, 1.5); }) ? "ok" : "FAIL";
                    bc = bc ~ " " ~ m.s ~ "=" ~ res;
                }
                bc = "BALLCUT " ~ size(cs) ~ ":" ~ bc ~ " || ";
                ceC = [];
                for (var e in convexIn(context, bq, ebx, 1)) { var q = [0, 0, 0];  try silent { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); }  if (!(q[0] < -2.0 || q[2] < 195.0)) ceC = append(ceC, e); }
            }
            var cr = size(ceC) > 0 ? batchR(context, cid + "cr", ceC, [3.0, 2.5, 2.0, 1.5]) : 0;
            var fails = "";  var nf = 0;
            if (cr == 0 && size(ceC) > 0)
            {   // as roundEdgesR: edge by edge, longest first, R1.5 only (keeps the ones that work)
                var byLen = [];
                for (var e in ceC) { var l = 0;  try silent { l = evLength(context, { "entities" : e }) / millimeter; }  byLen = append(byLen, { "e" : e, "l" : l }); }
                byLen = sort(byLen, function(x, y) { return y.l - x.l; });
                var j = 0;
                for (var m in byLen)
                {
                    j += 1;
                    if (size(evaluateQuery(context, m.e)) == 0) continue;
                    var q = [0, 0, 0];  var a = -1;
                    try silent { q = toS(evEdgeTangentLine(context, { "edge" : m.e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);  a = edgeDihedral(context, m.e); }
                    var got = 0;
                    for (var rr in [3.0, 2.5, 2.0, 1.5])
                        if (got == 0 && attempt(context, cid + ("ee" ~ j ~ "_" ~ round(rr * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : m.e, "radius" : rr * millimeter, "tangentPropagation" : true }); }))
                            got = rr;
                    if (got == 0)
                    { nf += 1;  fails = fails ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(m.l) ~ " a " ~ r1(a) ~ ")"; }
                }
                cr = -1;
                for (var ps = 0; ps < 2; ps += 1)
                {   // re-pass: rear corner edges re-created by neighbouring fillets (stale in the first pass)
                    var rp = [];
                    for (var e in convexIn(context, bq, [-2.0, 30.0, -28.0, -15.0, 195.0, 315.0], 1)) { var a = -1;  try silent { a = edgeDihedral(context, e); }  if (a < 0 || a >= 10) rp = append(rp, e); }
                    var jj = 0;
                    for (var e in rp)
                    {
                        jj += 1;
                        if (size(evaluateQuery(context, e)) == 0) continue;
                        var q = [0, 0, 0];  var a = -1;
                        try silent { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);  a = edgeDihedral(context, e); }
                        if (!attempt(context, cid + ("rp" ~ ps ~ "_" ~ jj), function(sid) { opFillet(context, sid + "f", { "entities" : e, "radius" : 1.5 * millimeter, "tangentPropagation" : true }); }))
                        { nf += 1;  fails = fails ~ " pass" ~ (ps + 2) ~ "(d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " a " ~ r1(a) ~ ")"; }
                    }
                }
            }
            const r2 = nf;
            const post = fails;
            var left = "";  var nl = 0;
            for (var e in convexIn(context, bq, ebx, 1))
            {
                var a = -1;  var q = [0, 0, 0];  var l = 0;
                try silent { a = edgeDihedral(context, e);  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);  l = evLength(context, { "entities" : e }) / millimeter; }
                if (q[0] >= -2.0 && q[2] >= 195.0 && (a < 0 || a >= 10)) { nl += 1;  left = left ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(l) ~ " a " ~ r1(a) ~ ")"; }
            }
            var cz = "";  var ncz = 0;
            for (var e in convexIn(context, bq, [-2.0, 30.0, -28.0, -15.0, 195.0, 315.0], 1))
            {
                var a = -1;  var q = [0, 0, 0];
                try silent { a = edgeDihedral(context, e);  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); }
                if ((q[2] < 214.0 || q[2] > 296.0) && (a < 0 || a >= 10)) { ncz += 1;  cz = cz ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " a " ~ r1(a) ~ ")"; }
            }
            var rz = "";  var nrz = 0;  var fw = "";
            for (var e in convexIn(context, bq, ebx, 1))
            {
                var a = -1;  var q = [0, 0, 0];
                try silent { a = edgeDihedral(context, e);  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); }
                if (q[0] >= -2.0 && q[2] >= 195.0 && (a < 0 || a >= 10))
                {
                    const s1 = " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " a " ~ r1(a) ~ ")";
                    if (q[1] >= -26.0) { nrz += 1;  rz = rz ~ s1; } else if (q[1] >= -36.0) fw = fw ~ s1;
                }
            }
            left = "REAR-ZONE(t'>=-26) SHARP " ~ nrz ~ ":" ~ rz ~ " || FWD(t' -36..-26) SHARP:" ~ fw ~ " || REAR-CORNER SHARP " ~ ncz ~ ":" ~ cz ~ " || ALL " ~ left;
            r = bc ~ "solids " ~ nb ~ "/" ~ nAll ~ ", corner edges before round " ~ npre ~ ":" ~ cpre ~ " || collar round R" ~ cr ~ " on " ~ size(ceC) ~ " (-1 = per edge), per-edge FAILED " ~ r2 ~ ":" ~ post ~ ", SHARP-LEFT (collar, >=10 deg) " ~ nl ~ ":" ~ left ~ " || STEP (x - SKIN_X, z 212/222/244/270/288/298 top d'):" ~ stp ~ " || top/bot z at d'10:" ~ prof ~ " || vol " ~ roundToPrecision(evVolume(context, { "entities" : bq }) / millimeter ^ 3, 0);
        }
        catch (e) { r = "THROW " ~ toString(e) ~ " stage " ~ stageOf(context); }
        var skipped = "";  try silent { skipped = getVariable(context, "gbgSkipped"); }
        println("CASE " ~ definition.caseN ~ " -> " ~ r ~ " | skipped [" ~ skipped ~ "]");
    }, { "caseN" : 1125 });
