FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");

// ---------------- chair / wing-tip frame (v1.1) ----------------
export const P0 = [131.3, 80.7];  export const AXH = [0.79577626, 0.60559074];  export const TH = [-0.6083053, 0.79370313];
export const D_SHIFT = 2.0;
export const Z0 = 227.8;  export const SHEAR = [0.8 / 32.9, 2.7 / 32.9];  export const ZREF = 244.25;
export function solids(context is Context, of is Id) returns Query { return qBodyType(qCreatedBy(of, EntityType.BODY), BodyType.SOLID); }
// wing-tip frame point (mm vector)
export function Q(d is number, t is number, z is number) returns Vector
{
    const dd = d + D_SHIFT;
    return vector(P0[0] + dd * AXH[0] + t * TH[0] + (ZREF - Z0) * SHEAR[0], P0[1] + dd * AXH[1] + t * TH[1] + (ZREF - Z0) * SHEAR[1], z);
}
export function dirD() returns Vector { return normalize(vector(AXH[0], AXH[1], 0)); }
export function dirT() returns Vector { return normalize(vector(TH[0], TH[1], 0)); }
// lane 47: COL_DL removed (the spline loft carries the collar to the wing outline)
// lane 46: COL_ROLL (lane 37 roll cutters R4.5) removed: the loft carries the roll (COL_DL)
// lane 47 (D-sp-021/022, audit #1 #2 #7 #8): the collar is ONE smooth loft of closed-spline sections (COL_N points of a rounded
// polygon, uniform arc length, every section starting on its parent side at mid-height), so no section seams / facet lines run
// down the collar. Its rear stations COL_OUT_T = the wing's leading-face outline (concepts/S dims.json collar_rear_outline_proposed,
// the ps1d wing section at t' -13.5; clipped at z 204.5 like the approved mock-up; the parent side pushed out to d' 26.5 so the
// skin plane x SKIN_X makes the parent face to the seam). [d', z, corner R], counter-clockwise from the child-bottom corner.
// COL_DL (the lane 41 rear roll) is removed (lane 47).
export const COL_N = 96;
export const COL_OUT = [[-6.7, 204.5, 2.5], [14.9, 204.5, 4.0], [26.5, 212.5, 2.0], [26.5, 306.7, 2.0], [8.3, 333.6, 3.0], [-7.05, 328.8, 3.0]];
export const COL_OUT_T = [-13.0];   // lane 47 MCP A: two equal stations (-14 / -12.5) met the rear face at 54 deg (seam R1.5 failed): ONE station 1.2 behind the seam with the loft's end tangent along t' (COL_END_MAG), so the side runs into the seam parallel to the wing's sides
export const COL_END_MAG = 1.0;  export const COL_START_MAG = 0.0;   // lane 47: fs47c tried a start tangent 0.5 along +t' (nose cap edges then took R1.5) but the long skin x roof edge (t' -42..-14, z ~306) fell from R1.5 to R0.5: OFF (0 = no start condition)
// lane 47 (S3 + lead): the collar's child half holds the wing outline straight forward from the seam to COL_EXT_T (one parameter),
// child face on the D3b tip-tangent plane d' = COL_D3B[0] + COL_D3B[1] z (+ COL_D3B_IN inside it), tapering to the seam outline
// (COL_OUT, child d' ~ -6.06 - 0.00305 z) over the last stations; in front of COL_EXT_T the loft blends into the nose / arm.
export const COL_BLEND = [[-37.0, 0.45], [-35.0, 0.8], [-34.0, 0.95]];  export const COL_BLEND_C = [5.0, 245.0];   // MCP D: rect -38.5 -> hold -33 gave LOFT_INVALID: 2 blend stations = the hold outline scaled s about COL_BLEND_C (the -38.5 rect dropped)
// l52d E (child-side knife edge, stl_l51 t' -35..-37 d' -2..-5 z 277-307, 128 mm): 0.8 at -35 -> 1.0 at -33 bent the loft's iso-curves
// back ~1.7 mm in t' (a fold the collar rounds could not take, l52d/E/loftemu.py chord). The -34 station 0.95 = the l51 surface there (0.957),
// so the look holds; emulated folds 0 for LO and HI (chord / centripetal / uniform). -37 / -35 stay the COL_START_T stations.
export const COL_EXT_T = -33.0;  export const COL_HOLD_TS = [-33.0, -28.0, -23.0, -18.0];  export const COL_D3B = [-6.53, -0.00323];  export const COL_D3B_IN = 0.05;
// lane 47: a blend station = the hold outline scaled s about COL_BLEND_C (corner radii scaled, >= 1.5)
export function colBlend(s is number) returns array { return colBlendC(s, COL_BLEND_C); }
export function colBlendC(s is number, c is array) returns array
{
    var k = [];
    for (var p in colHold()) k = append(k, [c[0] + (p[0] - c[0]) * s, c[1] + (p[1] - c[1]) * s, max(1.5, p[2] * s)]);
    return k;
}
// S5 (concepts/S5 PROOFS.md): NO nose stations. The collar loft STARTS at a COL_BLEND station (COL_START_T: LO -37, HI -35), so its
// front is a flat start cap that the arm passes through; the arm root round + the collar rounds then leave 0 sharp edges (MCP B/D/E,
// LO-S/LO-L/HI-S/HI-L). The old nose (lane 47 MCP E: stations at -42.4/-41 = a 4 mm fin on the arm) left 7 sharp cap edges and made
// the #11 root crease (d' -6.2 t' -23.1 z 205) refuse R1.5; buried-nose (S4 colBlendC2) and apex-vertex lofts were LOFT_INVALID (MCP A).
// HI starts at -35: from -37 the high arm leaves 4 cap-edge slivers (t' -37, z 261-280) that take no R1.5 (MCP B/D).
export const COL_START_T = [-37.0, -35.0];   // [LO, HI]: the first COL_BLEND station used
export function colStations(zs is number) returns array
{
    const t0 = zs < 0 ? COL_START_T[1] : COL_START_T[0];
    var cs = [];
    for (var b in COL_BLEND) if (b[0] >= t0 - 0.01) cs = append(cs, { "t" : b[0], "cs" : colBlend(b[1]) });
    if (size(cs) == 0 || abs(cs[0].t - t0) > 0.01) throw regenError("collar: COL_START_T " ~ t0 ~ " is not a COL_BLEND station");
    for (var t in COL_HOLD_TS) cs = append(cs, { "t" : t, "cs" : colHold() });
    for (var t in COL_OUT_T) cs = append(cs, { "t" : t, "cs" : COL_OUT });
    return cs;
}
// lane 47 (S3): the hold outline = COL_OUT with its child side on the D3b plane line (+ COL_D3B_IN)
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
// lane 47: COL_N points [d', z] round a rounded polygon (corners [d, z, r], counter-clockwise), uniform in arc length, starting where
// the path crosses z = mid-height on its +d' (parent) side
export function rpolyPts(cs is array, n is number) returns array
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
    var di = [{ "profileIndex" : size(st) - 1, "vector" : dirT(), "magnitude" : COL_END_MAG, "tangentToPlane" : false }];
    if (COL_START_MAG > 0) di = append(di, { "profileIndex" : 0, "vector" : dirT(), "magnitude" : COL_START_MAG, "tangentToPlane" : false });
    try { opLoft(context, id + "loft", { "profileSubqueries" : profs, "bodyType" : ToolBodyType.SOLID, "derivativeInfo" : di }); }
    catch (e) { throw regenError("collar: the spline loft failed (" ~ size(st) ~ " stations): " ~ toString(e)); }
    opDeleteBodies(context, id + "dsk", { "entities" : qUnion(sks) });
    if (size(evaluateQuery(context, solids(context, id))) != 1) throw regenError("collar: the spline loft gave " ~ size(evaluateQuery(context, solids(context, id))) ~ " solids");
}

// ---- stub test feature (stub_col.fs) ----
// l53: MCP stub for patch E (COL_BLEND -34 station): the collar loft for LO (zs 1) and HI (zs -1), each must be 1 solid, no LOFT_INVALID
annotation { "Feature Type Name" : "GbG stub l53 col" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        const cases = [ { "zs" : 1, "nm" : "LO" }, { "zs" : -1, "nm" : "HI" } ];
        for (var k = 0; k < size(cases); k += 1)
        {
            const c = cases[k];
            var res = "";
            try
            {
                const st = colStations(c.zs);
                var ts = [];  for (var s in st) ts = append(ts, s.t);
                colLoft(context, id + ("c" ~ k), st);
                const b = solids(context, id + ("c" ~ k));
                const bb = evBox3d(context, { "topology" : b, "tight" : true });
                res = "ok stations " ~ toString(ts) ~ " solids " ~ size(evaluateQuery(context, b)) ~ " vol " ~ roundToPrecision(evVolume(context, { "entities" : b }) / (millimeter ^ 3), 1)
                      ~ " bbox " ~ toString(bb.minCorner / millimeter) ~ ".." ~ toString(bb.maxCorner / millimeter);
            }
            catch (e) { res = "THROW " ~ toString(e); }
            println("CASE " ~ c.nm ~ " -> " ~ res);
        }
    }, { "caseN" : -1 });
