annotation { "Feature Type Name" : "GbG stub test" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        // C: collar loft (LO + HI noses, lane 39 NOSE_DT) + plug stand-in, the skin trims, then the R8 crease via isCrease
        for (var zs in [1, -1])
        {
            const cid = id + (zs > 0 ? "lo" : "hi");
            var r = "";
            try
            {
                const fx = function(t) { return (SKIN_X - Q(0, t, 0)[0]) / dirD()[0]; };
                const nose = zs < 0 ? [2.5, 227.0, 255.0, 2.5] : [4.2, 229.0, 253.0, 2.0];
                const NOSE_DT = [4.0, 4.0, 3.0];
                var cl = [[-42.4 + NOSE_DT[0], nose[0], fx(-42.4 + NOSE_DT[0]) + 3.0, nose[1], nose[2], nose[3]], [-41.0 + NOSE_DT[1], 3.0, fx(-41.0 + NOSE_DT[1]) + 3.0, 224.0, 258.0, 3.0], [-38.5 + NOSE_DT[2], 2.5, fx(-38.5 + NOSE_DT[2]) + 3.0, 218.0, 266.0, 5.0],
                    [-33.0, 2.5, fx(-33.0) + 3.0, 213.0, 273.0, 7.0], [-27.0, 2.5, fx(-27.0) + 3.0, 209.0, 288.0, 9.0],
                    [COL_T0, XDC - XA - COL_W, XDC + XA + COL_W, XZ[0] - COL_W, XZ[1] + COL_W, 10.0], [-14.0, XDC - XA - COL_W, XDC + XA + COL_W, XZ[0] - COL_W, XZ[1] + COL_W, 10.0]];
                var csecs = [];
                for (var c in cl) csecs = append(csecs, { "c" : Q((c[1] + c[2]) / 2, c[0], (c[3] + c[4]) / 2), "n" : dirT(), "w" : c[2] - c[1], "h" : c[4] - c[3], "r" : c[5], "x" : dirD() });
                rrLoft(context, cid + "col", csecs, false, false);
                opTransform(context, cid + "cps", { "bodies" : solids(context, cid + "col"), "transform" : shearS() });
                const outer = solids(context, cid + "col");
                sBox(context, cid + "rp", -100.0, 100.0, -20.0, 100.0, 0.0, 400.0);              // stand-in rear plane (t' -20)
                fCuboid(context, cid + "xt", { "corner1" : v3(SKIN_X, -400, -400), "corner2" : v3(SKIN_X + 300, 400, 800) });
                sBox(context, cid + "pt", PATCH_D, 80.0, -80.0, 40.0, 150.0, 350.0);
                opBoolean(context, cid + "trm", { "tools" : qUnion([qCreatedBy(cid + "rp" + "b", EntityType.BODY), solids(context, cid + "xt"), qCreatedBy(cid + "pt" + "b", EntityType.BODY)]), "targets" : outer, "operationType" : BooleanOperationType.SUBTRACTION });
                sBox(context, cid + "pl", XD[0], XD[1], PLUG_T0, XT_END, XZ[0], XZ[1]);             // plug stand-in (box, d' 2.5..19.5)
                opBoolean(context, cid + "u", { "tools" : qUnion([outer, qCreatedBy(cid + "pl" + "b", EntityType.BODY)]), "operationType" : BooleanOperationType.UNION });
                const body = qUnion([outer, qCreatedBy(cid + "pl" + "b", EntityType.BODY)]);
                var nb = size(evaluateQuery(context, qBodyType(body, BodyType.SOLID)));
                const cut = skinCutter(context, cid + "skc");
                opBoolean(context, cid + "skcc", { "tools" : cut, "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
                const bq = qBodyType(body, BodyType.SOLID);
                const bb = evBox3d(context, { "topology" : bq });
                var crease = [];
                for (var e in evaluateQuery(context, qOwnedByBody(bq, EntityType.EDGE))) if (isCrease(context, e)) crease = append(crease, e);
                var rr = "";
                try { const ce = filter(convexIn(context, bq, [-40.0, 30.0, -44.0, -14.0, 165.0, 315.0], 1), function(e) { return !isCrease(context, e); });
                      rr = "collar round on " ~ size(ce) ~ " edges: R" ~ roundEdgesR(context, cid + "cr", ce, "collar round", 1, [3.0, 2.5, 2.0, 1.5]); }
                catch (e2) { rr = "collar round THROW " ~ toString(e2); }
                var nz = "";
                for (var t in [-39.0, -38.0, -37.0, -36.0])
                {
                    var th = "-";
                    try silent { const hits = evRaycast(context, { "entities" : bq, "ray" : line(QS(40.0, t, 241.0) * millimeter, -dirD()), "closest" : false });
                        if (size(hits) >= 2) th = roundToPrecision(toS(hits[0].intersection / millimeter)[0], 2) ~ ".." ~ roundToPrecision(toS(hits[1].intersection / millimeter)[0], 2); }
                    nz = nz ~ " t'" ~ t ~ ":" ~ th;
                }
                r = "before-cut solids " ~ nb ~ ", after " ~ size(evaluateQuery(context, bq)) ~ ", x max " ~ roundToPrecision(bb.maxCorner[0] / millimeter, 2) ~ ", sharp crease edges " ~ size(crease) ~ ", " ~ rr ~ ", vol " ~ roundToPrecision(evVolume(context, { "entities" : bq }) / millimeter ^ 3, 0) ~ " | nose (d' hits)" ~ nz;
            }
            catch (e) { r = "THROW " ~ toString(e); }
            var skipped = "";  try silent { skipped = getVariable(context, "gbgSkipped"); }
            println((zs > 0 ? "LO" : "HI") ~ ": " ~ r ~ " | skipped [" ~ skipped ~ "]");
        }
    }, { "caseN" : -1 });
