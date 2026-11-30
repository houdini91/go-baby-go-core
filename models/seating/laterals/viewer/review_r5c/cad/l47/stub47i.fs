// lane 47 stub A: collar = spline loft to the wing outline (rectCorners/colChild/rpolyPts/colLoft) + arm + arm root round (ARM_ROOT_RS)
// + SEAM prism trim + x trim + REAL plug + skin cut (no facet) + collar rounds (ceC [3..1.5], seam edge SEAM_EDGE_R, arm-side, round 2)
// as buildCarrierX; prints rear-face t' (rays -t'), outline extents at t' -15, sharp edges left, R per pass, skipped. LO-S and HI-L.
annotation { "Feature Type Name" : "GbG stub test" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        const cases = [[22.0, 1], [44.0, 1], [44.0, -1]];
        for (var k = 0; k < size(cases); k += 1)
        {
            if (definition.caseN >= 0 && definition.caseN != k) continue;
            const drop = cases[k][0];  const zs = cases[k][1];  const zp = C - zs * drop;
            const cid = id + ("c" ~ k);
            setVariable(context, "gbgSkipped", "");  setVariable(context, "gbgLowR", "");
            var r = "";
            try
            {
                                const nose = zs < 0 ? [2.5, 227.0, 255.0, 2.5] : [4.2, 229.0, 253.0, 2.0];
                const NOSE_DD = (KIT_XMAX - SKIN_X) / dirD()[0];
                var cs = [];
                {
                    const fx = function(t) { return (SKIN_X - Q(0, t, 0)[0]) / dirD()[0]; };
                    const nose = zs < 0 ? [2.5, 227.0, 255.0, 2.5] : [4.2, 229.0, 253.0, 2.0];
                    const NOSE_DD = (KIT_XMAX - SKIN_X) / dirD()[0];
                    for (var c in [[-42.4, nose[0] - NOSE_DD, fx(-42.4) + 3.0, nose[1], nose[2], nose[3]], [-41.0, 3.0 - NOSE_DD, fx(-41.0) + 3.0, 224.0, 258.0, 3.0], [-38.5, 2.5 - NOSE_DD / 2, fx(-38.5) + 3.0, 218.0, 266.0, 5.0]])
                        cs = append(cs, { "t" : c[0], "cs" : rectCorners(c[1], c[2], c[3], c[4], c[5]) });
                }
                for (var b in COL_BLEND) cs = append(cs, { "t" : b[0], "cs" : colBlend(b[1]) });
                for (var t in COL_HOLD_TS) cs = append(cs, { "t" : t, "cs" : colHold() });
                for (var t in COL_OUT_T) cs = append(cs, { "t" : t, "cs" : COL_OUT });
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
                const rr = size(rootE) > 0 ? roundEdgesR(context, cid + "ar", rootE, "arm root round", 1, ARM_ROOT_RS) : 0;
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
                var ceA = [];  var ceC = [];
                for (var e in convexIn(context, bq, ebx, 1)) { var q = [0, 0, 0];  try silent { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); }  if (q[1] > SEAM_T[0] - SEAM - 0.6) continue; else if ((q[0] < -2.0 && q[0] < COL_OUT[0][0] - 0.5) || q[2] < 195.0) ceA = append(ceA, e); else ceC = append(ceC, e); }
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
                const bb = evBox3d(context, { "topology" : bq });
                var lowR = "";  try silent { lowR = getVariable(context, "gbgLowR"); }
                r = "solids " ~ size(all) ~ " | arm root R" ~ rr ~ " (" ~ size(rootE) ~ ") | collar R" ~ cr ~ " (" ~ size(ceC) ~ ") seam R" ~ seamR ~ " (" ~ size(rq) ~ ") arm-side R" ~ crA ~ " (" ~ size(ceA) ~ ") round2 " ~ n2
                    ~ " | x max " ~ r1(bb.maxCorner[0] / millimeter) ~ " | LOWR [" ~ lowR ~ "] | SHARP-LEFT " ~ nl ~ ":" ~ left;
            }
            catch (e) { r = "THROW " ~ toString(e) ~ " stage " ~ stageOf(context); }
            var skipped = "";  try silent { skipped = getVariable(context, "gbgSkipped"); }
            println("L47I case " ~ k ~ " drop " ~ drop ~ " zs " ~ zs ~ " -> " ~ r ~ " | skipped [" ~ skipped ~ "]");
        }
    }, { "caseN" : -1 });
