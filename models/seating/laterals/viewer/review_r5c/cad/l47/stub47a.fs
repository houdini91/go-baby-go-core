// lane 47 stub A: collar = spline loft to the wing outline (rectCorners/colChild/rpolyPts/colLoft) + arm + arm root round (ARM_ROOT_RS)
// + SEAM prism trim + x trim + REAL plug + skin cut (no facet) + collar rounds (ceC [3..1.5], seam edge SEAM_EDGE_R, arm-side, round 2)
// as buildCarrierX; prints rear-face t' (rays -t'), outline extents at t' -15, sharp edges left, R per pass, skipped. LO-S and HI-L.
annotation { "Feature Type Name" : "GbG stub test" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        const cases = [[22.0, 1], [44.0, -1]];
        for (var k = 0; k < size(cases); k += 1)
        {
            if (definition.caseN >= 0 && definition.caseN != k) continue;
            const drop = cases[k][0];  const zs = cases[k][1];  const zp = C - zs * drop;
            const cid = id + ("c" ~ k);
            setVariable(context, "gbgSkipped", "");  setVariable(context, "gbgLowR", "");
            var r = "";
            try
            {
                const fx = function(t) { return (SKIN_X - Q(0, t, 0)[0]) / dirD()[0]; };
                const nose = zs < 0 ? [2.5, 227.0, 255.0, 2.5] : [4.2, 229.0, 253.0, 2.0];
                const NOSE_DD = (KIT_XMAX - SKIN_X) / dirD()[0];
                var cl = [[-42.4, nose[0] - NOSE_DD, fx(-42.4) + 3.0, nose[1], nose[2], nose[3]], [-41.0, 3.0 - NOSE_DD, fx(-41.0) + 3.0, 224.0, 258.0, 3.0], [-38.5, 2.5 - NOSE_DD / 2, fx(-38.5) + 3.0, 218.0, 266.0, 5.0],
                    [-33.0, 2.5, fx(-33.0) + 3.0, 213.0, 273.0, 7.0], [-27.0, 2.5, fx(-27.0) + 3.0, 209.0, 288.0, 9.0], [COL_T0, XDC - XA - COL_W, XDC + XA + COL_W, XZ[0] - COL_W, XZ[1] + COL_W, 10.0]];
                var cs = [];
                for (var c in cl) if (c[0] < COL_OUT_T[0] - 0.01) cs = append(cs, { "t" : c[0], "cs" : rectCorners(c[1], c[2], c[3], c[4], c[5]) });
                for (var t in COL_OUT_T) cs = append(cs, { "t" : t, "cs" : COL_OUT });
                cs = colChild(cs);
                colLoft(context, cid + "col", cs);
                opTransform(context, cid + "cps", { "bodies" : solids(context, cid + "col"), "transform" : shearS() });
                const p = armPath(C, zp);
                var secs = [];
                const us = [-5.0, 0.0, p.L / 6, 2 * p.L / 6, 3 * p.L / 6, 4 * p.L / 6, 5 * p.L / 6, p.L];
                for (var i = 0; i < size(us); i += 1) secs = append(secs, sec(armCentre(p, us[i]), armAt(p, us[i]).t, ARM_W, i <= 3 ? ARM_H : ARM_H_END, ARM_R));
                rrLoft(context, cid + "arm", secs, true, true);
                const oq = qUnion([solids(context, cid + "col"), solids(context, cid + "arm")]);
                opBoolean(context, cid + "ou", { "tools" : oq, "operationType" : BooleanOperationType.UNION });
                const outer = one(context, oq, "collar + arm");
                var rootE = [];
                for (var e in evaluateQuery(context, qIntersection([qOwnedByBody(outer, EntityType.EDGE), qAdjacent(qCreatedBy(cid + "arm", EntityType.FACE), AdjacencyType.EDGE, EntityType.EDGE)])))
                    if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONCAVE) rootE = append(rootE, e);
                const rr = size(rootE) > 0 ? roundEdgesR(context, cid + "ar", rootE, "arm root round", 1, zs > 0 ? ARM_ROOT_RS : [ROOT_R, 2.0, 1.5]) : 0;
                const tC = SEAM_T[0] - SEAM;  const tP = SEAM_T[1] - SEAM;
                dtPrism(context, cid + "rp", [[-90.0, SEAM_ARM_T], [SEAM_ARM_D, SEAM_ARM_T], [SEAM_ARM_D, tC], [SEAM_DSTEP[0], tC], [SEAM_DSTEP[1], tP], [90.0, tP], [90.0, 80.0], [-90.0, 80.0]], 100.0, 420.0);
                opTransform(context, cid + "rpt", { "bodies" : solids(context, cid + "rp"), "transform" : shearS() });
                fCuboid(context, cid + "xt", { "corner1" : v3(SKIN_X, -400, -400), "corner2" : v3(400, 400, 800) });
                opBoolean(context, cid + "trm", { "tools" : qUnion([solids(context, cid + "rp"), solids(context, cid + "xt")]), "targets" : outer, "operationType" : BooleanOperationType.SUBTRACTION });
                const plug = plugBody(context, cid + "plug", PLUG_T0, 0.0, false);
                opTransform(context, cid + "pks", { "bodies" : plug, "transform" : shearS() });
                opBoolean(context, cid + "u", { "tools" : qUnion([outer, plug]), "operationType" : BooleanOperationType.UNION });
                const b0 = evaluateQuery(context, qContainsPoint(qBodyType(qCreatedBy(cid, EntityType.BODY), BodyType.SOLID), QS(15.0, -8.0, 228.0) * millimeter))[0];
                const cut = skinCutter(context, cid + "skc");
                opBoolean(context, cid + "skcc", { "tools" : cut, "targets" : b0, "operationType" : BooleanOperationType.SUBTRACTION });
                const all = evaluateQuery(context, qBodyType(qCreatedBy(cid, EntityType.BODY), BodyType.SOLID));
                const bq = evaluateQuery(context, qContainsPoint(qUnion(all), QS(15.0, -8.0, 228.0) * millimeter))[0];
                const tCut = -14.6;
                const ebx = [-40.0, 30.0, -44.0, tCut + 1.0, 165.0, COL_Z1];
                var ceA = [];  var ceC = [];  var ceR = [];
                for (var e in convexIn(context, bq, ebx, 1)) { var q = [0, 0, 0];  try silent { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); }  if (q[1] > SEAM_T[0] - SEAM - 0.6) ceR = append(ceR, e); else if ((q[0] < -2.0 && q[0] < COL_OUT[0][0] - 0.5) || q[2] < 195.0) ceA = append(ceA, e); else ceC = append(ceC, e); }
                const cr = size(ceC) > 0 ? roundEdgesR(context, cid + "cr", ceC, "collar round", 1, [3.0, 2.5, 2.0, 1.5]) : 0;
                var rq = [];
                for (var e in convexIn(context, bq, ebx, 1)) { var q = [0, 0, 0];  try silent { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); }  if (q[1] > SEAM_T[0] - SEAM - 0.6) rq = append(rq, e); }
                const seamR = size(rq) > 0 ? roundEdgesR(context, cid + "csr", rq, "collar seam edge", 1, SEAM_EDGE_R) : 0;
                const crA = size(ceA) > 0 ? roundEdgesR(context, cid + "cra", ceA, "neck cut on the arm round", 1, [2.0, 1.5]) : 0;
                var post = [];
                for (var e in convexIn(context, bq, ebx, 1)) { var a = -1;  try silent { a = edgeDihedral(context, e); }  if (a < 0 || a >= 10) post = append(post, e); }
                const n2 = size(post);
                if (n2 > 0) roundEdgesR(context, cid + "cr2", post, "collar round 2", 1, [1.5, 1.0]);
                var left = "";  var nl = 0;
                for (var e in convexIn(context, bq, ebx, 1))
                {
                    var a = -1;  var q = [0, 0, 0];  var l = 0;
                    try silent { a = edgeDihedral(context, e);  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);  l = evLength(context, { "entities" : e }) / millimeter; }
                    if (a < 0 || a >= 10) { nl += 1;  if (nl <= 14) left = left ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(l) ~ " a " ~ r1(a) ~ ")"; }
                }
                // rear face t' (rays along -t' from t' +5) and outline extents at t' -15.5
                var rf = "";
                for (var pt in [[-5.0, 250.0], [-5.0, 320.0], [0.0, 207.5], [5.0, 325.0], [12.0, 320.0], [22.0, 250.0], [22.5, 300.0], [20.0, 212.0]])
                {
                    var hv = "-";
                    try silent { const h = evRaycast(context, { "entities" : bq, "ray" : line(QS(pt[0], 5.0, pt[1]) * millimeter, -(QS(0, 1, pt[1]) - QS(0, 0, pt[1]))), "closest" : true });
                        if (size(h) > 0) hv = roundToPrecision(toS(h[0].intersection / millimeter)[1], 2); }
                    rf = rf ~ " (" ~ pt[0] ~ "," ~ pt[1] ~ ")" ~ hv;
                }
                var ex = "";
                for (var z in [215.0, 260.0, 310.0])
                {
                    var hm = "-";  var hp = "-";
                    try silent { const h = evRaycast(context, { "entities" : bq, "ray" : line(QS(-30.0, -15.5, z) * millimeter, QS(1, 0, z) - QS(0, 0, z)), "closest" : true });  if (size(h) > 0) hm = r1(toS(h[0].intersection / millimeter)[0]); }
                    try silent { const h = evRaycast(context, { "entities" : bq, "ray" : line(QS(40.0, -15.5, z) * millimeter, QS(0, 0, z) - QS(1, 0, z)), "closest" : true });  if (size(h) > 0) hp = r1(toS(h[0].intersection / millimeter)[0]); }
                    ex = ex ~ " z" ~ z ~ ": d' " ~ hm ~ ".." ~ hp;
                }
                for (var d in [0.0, 9.0, 18.0])
                {
                    var ht = "-";  var hb = "-";
                    try silent { const h = evRaycast(context, { "entities" : bq, "ray" : line(QS(d, -15.5, 360.0) * millimeter, normalize(QS(d, -15.5, 359.0) - QS(d, -15.5, 360.0))), "closest" : true });  if (size(h) > 0) ht = r1(h[0].intersection[2] / millimeter); }
                    try silent { const h = evRaycast(context, { "entities" : bq, "ray" : line(QS(d, -15.5, 150.0) * millimeter, normalize(QS(d, -15.5, 151.0) - QS(d, -15.5, 150.0))), "closest" : true });  if (size(h) > 0) hb = r1(h[0].intersection[2] / millimeter); }
                    ex = ex ~ " d" ~ d ~ ": z " ~ hb ~ ".." ~ ht;
                }
                const bb = evBox3d(context, { "topology" : bq });
                var lowR = "";  try silent { lowR = getVariable(context, "gbgLowR"); }
                r = "solids " ~ size(all) ~ " | arm root R" ~ rr ~ " (" ~ size(rootE) ~ ") | collar R" ~ cr ~ " (" ~ size(ceC) ~ ") seam R" ~ seamR ~ " (" ~ size(rq) ~ ") arm-side R" ~ crA ~ " (" ~ size(ceA) ~ ") round2 " ~ n2
                    ~ " | REAR t':" ~ rf ~ " | EXT t'-15.5:" ~ ex ~ " | x max " ~ r1(bb.maxCorner[0] / millimeter) ~ " | LOWR [" ~ lowR ~ "] | SHARP-LEFT " ~ nl ~ ":" ~ left ~ " | vol " ~ roundToPrecision(evVolume(context, { "entities" : bq }) / millimeter ^ 3, 0);
            }
            catch (e) { r = "THROW " ~ toString(e) ~ " stage " ~ stageOf(context); }
            var skipped = "";  try silent { skipped = getVariable(context, "gbgSkipped"); }
            println("L47A case " ~ k ~ " drop " ~ drop ~ " zs " ~ zs ~ " -> " ~ r ~ " | skipped [" ~ skipped ~ "]");
        }
    }, { "caseN" : -1 });
