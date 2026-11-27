annotation { "Feature Type Name" : "GbG stub test" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        // lane 40: rear roll x R8 skin blend. V0 = lane 39 (control: must leave sharp corner edges); V1 = option (a) ONE fused
        // cutter (rolls + skin) with its concave junction rounded on the tool; V2 = option (c) roll R8; V3 = (a) + (c).
        const cases = [ { "n" : "V0 l39", "R" : 4.5, "fuse" : false }, { "n" : "V1 fused", "R" : 4.5, "fuse" : true },
                        { "n" : "V2 rollR8", "R" : 8.0, "fuse" : false }, { "n" : "V3 fused R8", "R" : 8.0, "fuse" : true } ];
        for (var k = 0; k < size(cases); k += 1)
        {
            if (definition.caseN >= 0 && definition.caseN != k) continue;
            const c = cases[k];
            const cid = id + ("c" ~ k);
            setVariable(context, "gbgSkipped", "");  setVariable(context, "gbgLowR", "");
            var r = "";
            try
            {
                const fx = function(t) { return (SKIN_X - Q(0, t, 0)[0]) / dirD()[0]; };
                const nose = [4.2, 229.0, 253.0, 2.0];
                const NOSE_DD = (KIT_XMAX - SKIN_X) / dirD()[0];
                var cl = [[-42.4, nose[0] - NOSE_DD, fx(-42.4) + 3.0, nose[1], nose[2], nose[3]], [-41.0, 3.0 - NOSE_DD, fx(-41.0) + 3.0, 224.0, 258.0, 3.0], [-38.5, 2.5 - NOSE_DD / 2, fx(-38.5) + 3.0, 218.0, 266.0, 5.0],
                    [-33.0, 2.5, fx(-33.0) + 3.0, 213.0, 273.0, 7.0], [-27.0, 2.5, fx(-27.0) + 3.0, 209.0, 288.0, 9.0],
                    [COL_T0, XDC - XA - COL_W, XDC + XA + COL_W, XZ[0] - COL_W, XZ[1] + COL_W, 10.0], [-14.0, XDC - XA - COL_W, XDC + XA + COL_W, XZ[0] - COL_W, XZ[1] + COL_W, 10.0],
                    [-9.0, XDC - XA - COL_W, XDC + XA + COL_W, XZ[0] - COL_W, XZ[1] + COL_W, 10.0]];
                var csecs = [];
                for (var s in cl) csecs = append(csecs, { "c" : Q((s[1] + s[2]) / 2, s[0], (s[3] + s[4]) / 2), "n" : dirT(), "w" : s[2] - s[1], "h" : s[4] - s[3], "r" : s[5], "x" : dirD() });
                rrLoft(context, cid + "col", csecs, false, false);
                opTransform(context, cid + "cps", { "bodies" : solids(context, cid + "col"), "transform" : shearS() });
                const outer = solids(context, cid + "col");
                if (k == 0)
                {   // loft profile (top / bottom z at d' 10) before any cut
                    var pr = "";
                    for (var t = -28.0; t <= -18.0; t += 1.0)
                    {
                        var th = "-";
                        try silent { const h = evRaycast(context, { "entities" : outer, "ray" : line(QS(10.0, t, 330.0) * millimeter, vector(0, 0, -1)), "closest" : false });
                            if (size(h) >= 2) th = roundToPrecision(h[0].intersection[2] / millimeter, 2) ~ "/" ~ roundToPrecision(h[size(h) - 1].intersection[2] / millimeter, 2); }
                        pr = pr ~ " t" ~ t ~ ":" ~ th;
                    }
                    println("PROFILE top/bottom z at d' 10:" ~ pr);
                }
                // trim (as buildCarrierX): rear plane, skin x box, facet, (+ rolls unless fused)
                const CR = [COL_REAR_NORING[0] - (NECK - 0.25), COL_REAR_NORING[1], COL_REAR_NORING[2]];
                const o = Q(XDC, CR[0] + CR[1] * XDC + CR[2] * XZC, XZC);
                const n = normalize(dirT() - dirD() * CR[1] - vector(0, 0, 1) * CR[2]);
                fCuboid(context, cid + "rp", { "corner1" : v3(-300, -300, 0), "corner2" : v3(300, 300, 300) });
                opTransform(context, cid + "rpt", { "bodies" : solids(context, cid + "rp"), "transform" : shearS() * toWorld(coordSystem(o * millimeter, normalize(cross(vector(0, 0, 1), n)), n)) });
                fCuboid(context, cid + "xt", { "corner1" : v3(SKIN_X, -400, -400), "corner2" : v3(SKIN_X + 300, 400, 800) });
                sBox(context, cid + "pt", PATCH_D, 80.0, -80.0, 40.0, 150.0, 350.0);
                var rolls = [];
                for (var kk = 0; kk < 2; kk += 1)
                {
                    const sg = kk == 0 ? 1 : -1;  const zt = (kk == 0 ? XZ[1] + COL_W : XZ[0] - COL_W) + sg * COL_ROLL[1];
                    const zc = zt - sg * c.R;  const tc = COL_ROLL[2] - c.R;
                    const RL = cid + ("rl" ~ kk);
                    sBox(context, RL + "b", -2.2, 40.0, tc, tc + 30.0, kk == 0 ? zc : zc - 40.0, kk == 0 ? zc + 40.0 : zc);
                    cylAx(context, RL + "c", QS(-12.0, tc, zc), QS(42.0, tc, zc), c.R);
                    opBoolean(context, RL + "x", { "tools" : solids(context, RL + "c"), "targets" : qCreatedBy(RL + "b" + "b", EntityType.BODY), "operationType" : BooleanOperationType.SUBTRACTION });
                    rolls = append(rolls, qCreatedBy(RL + "b" + "b", EntityType.BODY));
                }
                var trimTools = [solids(context, cid + "rp"), solids(context, cid + "xt"), qCreatedBy(cid + "pt" + "b", EntityType.BODY)];
                if (!c.fuse) trimTools = concatenateArrays([trimTools, rolls]);
                opBoolean(context, cid + "trm", { "tools" : qUnion(trimTools), "targets" : outer, "operationType" : BooleanOperationType.SUBTRACTION });
                sBox(context, cid + "pl", XD[0], XD[1], PLUG_T0, XT_END, XZ[0], XZ[1]);
                opBoolean(context, cid + "u", { "tools" : qUnion([outer, qCreatedBy(cid + "pl" + "b", EntityType.BODY)]), "operationType" : BooleanOperationType.UNION });
                const body = qBodyType(qUnion([outer, qCreatedBy(cid + "pl" + "b", EntityType.BODY)]), BodyType.SOLID);
                var cut = skinCutter(context, cid + "skc");
                var fr = "-";
                if (c.fuse)
                {   // ONE cutter: skin (x box + R8 spandrel) U top roll U bottom roll; round its concave junction edges on the TOOL
                    opBoolean(context, cid + "fu", { "tools" : qUnion(concatenateArrays([[cut], rolls])), "operationType" : BooleanOperationType.UNION });
                    cut = qBodyType(qUnion(concatenateArrays([[cut], rolls])), BodyType.SOLID);
                    var je = [];
                    for (var e in evaluateQuery(context, qOwnedByBody(cut, EntityType.EDGE)))
                    {
                        var q = [0, 0, 0];  var cc = false;
                        try silent { cc = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONCAVE;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); }
                        if (cc && q[1] > -30.0 && q[1] < -14.0 && (q[2] < 216.0 || q[2] > 290.0) && q[2] > 150.0 && q[2] < 360.0) je = append(je, e);
                    }
                    fr = size(je) ~ " tool junction edges: R" ~ (size(je) > 0 ? roundEdgesR(context, cid + "jr", je, "tool junction", 1, [3.0, 2.0, 1.5]) : 0) ~ ", tool solids " ~ size(evaluateQuery(context, cut));
                }
                opBoolean(context, cid + "skcc", { "tools" : cut, "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
                const bq = qContainsPoint(qBodyType(qCreatedBy(cid, EntityType.BODY), BodyType.SOLID), QS(15.0, -8.0, 228.0) * millimeter);
                const nb = size(evaluateQuery(context, bq));
                const ce = convexIn(context, bq, [-40.0, 30.0, -44.0, -12.1, 165.0, 315.0], 1);
                var ceC = [];  for (var e in ce) { var q = [0, 0, 0];  try silent { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); }  if (!(q[0] < -2.0 || q[2] < 195.0)) ceC = append(ceC, e); }
                const cr = size(ceC) > 0 ? roundEdgesR(context, cid + "cr", ceC, "collar round", 1, [3.0, 2.5, 2.0, 1.5]) : 0;
                var post = [];
                for (var e in convexIn(context, bq, [-40.0, 30.0, -44.0, -12.1, 165.0, 315.0], 1)) { var a = -1;  try silent { a = edgeDihedral(context, e); }  if (a < 0 || a >= 10) post = append(post, e); }
                const r2 = size(post) > 0 ? roundEdgesR(context, cid + "cr2", post, "collar round 2", 1, [1.5, 1.0]) : -1;
                // left: convex edges >= 10 deg in the two corner zones (t' -28..-15, z < 214 or > 296)
                var left = "";  var nl = 0;
                for (var e in convexIn(context, bq, [-40.0, 30.0, -28.0, -15.0, 165.0, 315.0], 1))
                {
                    var a = -1;  var q = [0, 0, 0];  var l = 0;
                    try silent { a = edgeDihedral(context, e);  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);  l = evLength(context, { "entities" : e }) / millimeter; }
                    if ((q[2] < 214.0 || q[2] > 296.0) && (a < 0 || a >= 10)) { nl += 1;  left = left ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(l) ~ " a " ~ r1(a) ~ ")"; }
                }
                r = "solids " ~ nb ~ ", " ~ fr ~ ", collar round R" ~ cr ~ " on " ~ size(ceC) ~ ", round2 R" ~ r2 ~ " on " ~ size(post) ~ ", corner sharp-left " ~ nl ~ ":" ~ left ~ ", vol " ~ roundToPrecision(evVolume(context, { "entities" : bq }) / millimeter ^ 3, 0);
            }
            catch (e) { r = "THROW " ~ toString(e); }
            var skipped = "";  try silent { skipped = getVariable(context, "gbgSkipped"); }
            var low = "";  try silent { low = getVariable(context, "gbgLowR"); }
            println("CASE " ~ c.n ~ " -> " ~ r ~ " | skipped [" ~ skipped ~ "] | lowR [" ~ low ~ "]");
        }
    }, { "caseN" : -1 });
