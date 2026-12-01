// ---- l56d stub (cad/l56d/proofs/stub_l56d.fs) ----
// The carrier's collar chain of buildCarrierX up to collar round 2 (before the latch): plug (no K cuts / pins / bands), collar loft
// (+ the l56d nose cut), arm, union, arm root round, rear seam prism + x skin trim, plug union, skin cut, collar round, seam round,
// neck-cut round, round 2. Then: every convex edge >= 10 deg left in the collar box (= the D1 re-check, latch not built), the
// low-R list, the top profile (rays down at d' 8.3 / 0 / 20, t' -40..-14) and the world x max. mode "old" = the l53/l54 collar
// (COL_OUT top 333.6, blend stations from t' -37 / -35): the negative control (l54 t_fin A: the LO cap edge takes no round).
export const O_OUT = [[-6.7, 204.5, 2.5], [14.9, 204.5, 4.0], [26.5, 212.5, 2.0], [26.5, 306.7, 2.0], [8.3, 333.6, 3.0], [-7.05, 328.8, 3.0]];
export function oHold() returns array
{
    var k = [];
    for (var j = 0; j < size(O_OUT); j += 1) { const p = O_OUT[j];  k = append(k, (j == 0 || j == size(O_OUT) - 1) ? [COL_D3B[0] + COL_D3B[1] * p[1] + COL_D3B_IN, p[1], p[2]] : p); }
    return k;
}
export function oStations(zs is number) returns array
{
    const t0 = zs < 0 ? -35.0 : -37.0;
    var cs = [];
    for (var b in [[-37.0, 0.45], [-35.0, 0.8], [-34.0, 0.95]]) if (b[0] >= t0 - 0.01)
    {
        var k = [];  for (var p in oHold()) k = append(k, [5.0 + (p[0] - 5.0) * b[1], 245.0 + (p[1] - 245.0) * b[1], max(1.5, p[2] * b[1])]);
        cs = append(cs, { "t" : b[0], "cs" : k });
    }
    for (var t in COL_HOLD_TS) cs = append(cs, { "t" : t, "cs" : oHold() });
    for (var t in COL_OUT_T) cs = append(cs, { "t" : t, "cs" : O_OUT });
    return cs;
}
export function sEdges(context is Context, es is array, n is number) returns string
{
    var s = "";  var k = 0;
    for (var e in es)
    {
        k += 1;  if (k > n) break;
        var q = [0, 0, 0];  var a = -1;  var l = 0;
        try silent { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);  a = edgeDihedral(context, e);  l = evLength(context, { "entities" : e }) / millimeter; }
        s = s ~ "(" ~ r1(q[0]) ~ " " ~ r1(q[1]) ~ " " ~ r1(q[2]) ~ " L" ~ r1(l) ~ " " ~ round(a) ~ "d)";
    }
    return s;
}
export function topZ(context is Context, body is Query, d is number, t is number) returns number
{
    const o = QS(d, t, 360.0);  const u = normalize(QS(d, t, 200.0) - o);
    var zt = -1;
    try silent { for (var h in evRaycast(context, { "entities" : body, "ray" : line(o * millimeter, u), "closest" : false })) zt = max(zt, h.intersection[2] / millimeter); }
    return zt;
}
// l56d CAD run 2: re-resolve the carrier after each round stage (run 2: evBox3d(body) CANNOT_COMPUTE_BBOX = stale query; a stale
// body also makes convexInK return 0 edges, i.e. a FALSE "LEFT 0")
export function carrierAt(context is Context, id is Id) returns Query
{
    return one(context, qContainsPoint(qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID), QS(15.0, -8.0, 228.0) * millimeter), "carrier after rounds");
}
export function stubCarrier(context is Context, id is Id, zs is number, drop is number, mode is string) returns string
{
    const zp = C - zs * drop;
    const plug = plugBody(context, id + "plug", PLUG_T0, 0.0, false);
    opTransform(context, id + "pks", { "bodies" : plug, "transform" : shearS() });
    if (mode == "old") colLoft(context, id + "col", oStations(zs));
    else
    {
        colLoft(context, id + "col", colStations(zs));
        opBoolean(context, id + "ncx", { "tools" : colNoseCutter(context, id + "ncut", zs), "targets" : solids(context, id + "col"), "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, solids(context, id + "col"))) != 1) throw regenError("nose cut: " ~ size(evaluateQuery(context, solids(context, id + "col"))) ~ " solids");
    }
    opTransform(context, id + "cps", { "bodies" : solids(context, id + "col"), "transform" : shearS() });
    const p = armPath(C, zp);
    var secs = [];
    const us = [-5.0, 0.0, p.L / 6, 2 * p.L / 6, 3 * p.L / 6, 4 * p.L / 6, 5 * p.L / 6, p.L];
    for (var i = 0; i < size(us); i += 1) secs = append(secs, sec(armCentre(p, us[i]), armAt(p, us[i]).t, ARM_W, i <= 3 ? ARM_H : ARM_H_END, ARM_R));
    rrLoft(context, id + "arm", secs, true, true);
    const oq = qUnion([solids(context, id + "col"), solids(context, id + "arm")]);
    opBoolean(context, id + "ou", { "tools" : oq, "operationType" : BooleanOperationType.UNION });
    const outer = one(context, oq, "collar + arm");
    var rootE = [];
    for (var e in evaluateQuery(context, qIntersection([qOwnedByBody(outer, EntityType.EDGE), qAdjacent(qCreatedBy(id + "arm", EntityType.FACE), AdjacencyType.EDGE, EntityType.EDGE)])))
        if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONCAVE) rootE = append(rootE, e);
    const rr = size(rootE) > 0 ? roundEdgesR(context, id + "ar", rootE, "arm root round", 1, zs > 0 ? ARM_ROOT_RS : [ROOT_R, 2.0, 1.5]) : 0;
    const tCut = T_FRONT - 0.3;   // stub: the wing's front at the mouth (rayS on the wing in the build)
    {
        const tC = SEAM_T[0] - SEAM;  const tP = SEAM_T[1] - SEAM;
        dtPrism(context, id + "rp", [[-90.0, SEAM_ARM_T], [SEAM_ARM_D, SEAM_ARM_T], [SEAM_ARM_D, tC], [SEAM_DSTEP[0], tC], [SEAM_DSTEP[1], tP], [90.0, tP], [90.0, 80.0], [-90.0, 80.0]], 100.0, 420.0);
        opTransform(context, id + "rpt", { "bodies" : solids(context, id + "rp"), "transform" : shearS() });
        fCuboid(context, id + "xt", { "corner1" : v3(SKIN_X, -400, -400), "corner2" : v3(400, 400, 800) });
        opBoolean(context, id + "trm", { "tools" : qUnion([solids(context, id + "rp"), solids(context, id + "xt")]), "targets" : outer, "operationType" : BooleanOperationType.SUBTRACTION });
    }
    var outerB = outer;
    {
        var big = undefined;  var bv = 0;  var crumbs = [];
        for (var b in evaluateQuery(context, qBodyType(qUnion([outer, qCreatedBy(id + "col", EntityType.BODY), qCreatedBy(id + "arm", EntityType.BODY)]), BodyType.SOLID)))
        { const v = evVolume(context, { "entities" : b }) / millimeter ^ 3;  if (v > bv) { if (big != undefined) crumbs = append(crumbs, big);  big = b;  bv = v; } else crumbs = append(crumbs, b); }
        if (size(crumbs) > 0) opDeleteBodies(context, id + "dcr", { "entities" : qUnion(crumbs) });
        outerB = big;
    }
    opBoolean(context, id + "cu", { "tools" : qUnion([outerB, plug]), "operationType" : BooleanOperationType.UNION });
    var body = one(context, qContainsPoint(qBodyType(qUnion([outerB, plug]), BodyType.SOLID), QS(15.0, -8.0, 228.0) * millimeter), "carrier");
    {
        const SK = id + "skc";
        const cut = skinCutter(context, SK);
        opBoolean(context, SK + "c", { "tools" : cut, "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
        const all = evaluateQuery(context, qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID));
        const main = evaluateQuery(context, qContainsPoint(qUnion(all), QS(15.0, -8.0, 228.0) * millimeter));
        if (size(main) != 1) throw regenError("after the skin cut " ~ size(main) ~ " solids hold the plug point");
        var crumbs = [];  for (var b in all) if (size(evaluateQuery(context, qIntersection([b, main[0]]))) == 0) crumbs = append(crumbs, b);
        if (size(crumbs) > 0) opDeleteBodies(context, SK + "dcr", { "entities" : qUnion(crumbs) });
        body = main[0];
    }
    const cbx = [-40.0, 30.0, -44.0, tCut + 1.0, 165.0, COL_Z1];   // l56d CAD run: was "box" (FS reserved word: compile "no features found", cf. l41)
    var ce = convexInK(context, body, cbx, 1, id);
    var ceA = [];  var ceC = [];  var ceR = [];
    for (var e in ce) { var q = [0, 0, 0];  try { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "split " ~ toString(err), e); }  if (q[1] > SEAM_T[0] - SEAM - 0.6) ceR = append(ceR, e); else if ((q[0] < -2.0 && q[0] < COL_OUT[0][0] - 0.5) || q[2] < 195.0) ceA = append(ceA, e); else ceC = append(ceC, e); }
    const cr = size(ceC) > 0 ? roundEdgesR(context, id + "cr", ceC, "collar round", 1, [3.0, 2.5, 2.0, 1.5]) : 0;
    body = carrierAt(context, id);
    var rq = [];
    for (var e in convexInK(context, body, cbx, 1, id)) { var q = [0, 0, 0];  try { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "seam scan " ~ toString(err), e); }  if (q[1] > SEAM_T[0] - SEAM - 0.6) rq = append(rq, e); }
    const seamR = size(rq) > 0 ? roundEdgesR(context, id + "csr", rq, "collar seam edge", 1, SEAM_EDGE_R) : 0;
    body = carrierAt(context, id);
    const crA = size(ceA) > 0 ? roundEdgesR(context, id + "cra", ceA, "neck cut on the arm round", 1, [2.0, 1.5]) : 0;
    body = carrierAt(context, id);
    var post = [];
    for (var e in convexInK(context, body, cbx, 1, id)) { var a = -1;  try { a = edgeDihedral(context, e); } catch (err) { guardFail(context, "dihedral r2 " ~ toString(err), e); }  if (a < 0 || a >= 10) post = append(post, e); }
    const r2 = size(post) > 0 ? roundEdgesR(context, id + "cr2", post, "collar round 2", 1, [1.5, 1.0]) : -1;
    body = carrierAt(context, id);
    var left = [];
    for (var e in convexInK(context, body, cbx, 1, id)) { var a = -1;  try silent { a = edgeDihedral(context, e); }  if (a < 0 || a >= 10) left = append(left, e); }
    var tz = "";
    for (var d in [8.3, 0.0, 20.0])
    {
        tz = tz ~ " d" ~ d ~ ":";
        for (var t = -40.0; t <= -14.0; t += 1.0) { const z = topZ(context, body, d, t);  tz = tz ~ (z < 0 ? " -" : " " ~ r1(z)); }
    }
    var xm = -1;  try silent { xm = evBox3d(context, { "topology" : body }).maxCorner[0] / millimeter; }   // l56d run 3: an uncaught-notice bbox failure dropped the whole console; -1 = could not look
    var vol = -1;  try silent { vol = evVolume(context, { "entities" : body }) / millimeter ^ 3; }
    var low = "";  try silent { low = getVariable(context, "gbgLowR"); }
    var sk = "";  try silent { sk = getVariable(context, "gbgSkipped"); }
    return "root R" ~ rr ~ " (" ~ size(rootE) ~ ") | collar R" ~ cr ~ " (" ~ size(ceC) ~ ") seam R" ~ seamR ~ " (" ~ size(rq) ~ ") neck R" ~ crA ~ " (" ~ size(ceA) ~ ") round2 R" ~ r2 ~ " (" ~ size(post) ~ ") "
         ~ "| LEFT >=10deg " ~ size(left) ~ ": " ~ sEdges(context, left, 14) ~ " | xmax " ~ r1(xm) ~ " vol " ~ r1(vol)
         ~ "\n   lowR [" ~ low ~ "]\n   skipped [" ~ sk ~ "]\n   topZ" ~ tz;
}
annotation { "Feature Type Name" : "GbG stub l56d" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        const cases = [ { "nm" : "CTL old L-LO", "zs" : 1, "drop" : 44.0, "mode" : "old" },
                        { "nm" : "new L-LO", "zs" : 1, "drop" : 44.0, "mode" : "new" },
                        { "nm" : "new S-LO", "zs" : 1, "drop" : 22.0, "mode" : "new" },
                        { "nm" : "new L-HI", "zs" : -1, "drop" : 44.0, "mode" : "new" },
                        { "nm" : "new S-HI", "zs" : -1, "drop" : 22.0, "mode" : "new" } ];
        for (var k = 0; k < size(cases); k += 1)
        {
            if (definition.caseN >= 0 && definition.caseN != k) continue;
            const c = cases[k];
            setVariable(context, "gbgLowR", "");  setVariable(context, "gbgSkipped", "");  setVariable(context, "gbgSeams", "");
            var res = "";
            try { res = stubCarrier(context, id + ("c" ~ k), c.zs, c.drop, c.mode); }
            catch (e) { res = "THROW " ~ toString(e) ~ " stage " ~ stageOf(context); }
            println("CASE " ~ c.nm ~ " -> " ~ res);
        }
    }, { "caseN" : -1 });
