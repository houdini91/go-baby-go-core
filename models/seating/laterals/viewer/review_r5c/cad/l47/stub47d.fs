// lane 47 stub D: the S2/S3 button build. Carrier = collar spline loft (S3 hold to COL_EXT_T) + seam trim + x trim + REAL plug + skin
// cut (no arm, no collar rounds), then latchX (well, rib, lug pockets, 2 spring seats, roofed web slots, button with lugs + notch +
// dish, bolt, tell, 3 springs). Prints parts, volumes, interference (latched), fit margins (skin over the lug pockets, along world x =
// the skin normal), child skin under the seats, child face d' along t', skipped. + pinHoles on a stand-in bulge (face ~ normal to the axis).
annotation { "Feature Type Name" : "GbG stub test" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        setVariable(context, "gbgSkipped", "");  setVariable(context, "gbgLowR", "");
        var r = "";
        try
        {
            const cid = id + "c";
            const fx = function(t) { return (SKIN_X - Q(0, t, 0)[0]) / dirD()[0]; };
            const nose = [4.2, 229.0, 253.0, 2.0];
            const NOSE_DD = (KIT_XMAX - SKIN_X) / dirD()[0];
            var cl = [[-42.4, nose[0] - NOSE_DD, fx(-42.4) + 3.0, nose[1], nose[2], nose[3]], [-41.0, 3.0 - NOSE_DD, fx(-41.0) + 3.0, 224.0, 258.0, 3.0], [-38.5, 2.5 - NOSE_DD / 2, fx(-38.5) + 3.0, 218.0, 266.0, 5.0],
                [-33.0, 2.5, fx(-33.0) + 3.0, 213.0, 273.0, 7.0], [-27.0, 2.5, fx(-27.0) + 3.0, 209.0, 288.0, 9.0], [COL_T0, XDC - XA - COL_W, XDC + XA + COL_W, XZ[0] - COL_W, XZ[1] + COL_W, 10.0]];
            var cs = [];
            for (var c in cl) if (c[0] < COL_EXT_T - 0.5) cs = append(cs, { "t" : c[0], "cs" : rectCorners(c[1], c[2], c[3], c[4], c[5]) });
            for (var t in COL_HOLD_TS) cs = append(cs, { "t" : t, "cs" : colHold() });
            for (var t in COL_OUT_T) cs = append(cs, { "t" : t, "cs" : COL_OUT });
            colLoft(context, cid + "col", cs);
            opTransform(context, cid + "cps", { "bodies" : solids(context, cid + "col"), "transform" : shearS() });
            const outer = solids(context, cid + "col");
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
            const body = evaluateQuery(context, qContainsPoint(qBodyType(qCreatedBy(cid, EntityType.BODY), BodyType.SOLID), QS(15.0, -8.0, 228.0) * millimeter))[0];
            // child face d' along t' (rays +d' at z 236 / 252 / 300) BEFORE the latch: the S3 hold vs the D3b line
            var cf = "";
            for (var z in [236.0, 252.0, 300.0]) for (var t in [-36.0, -33.0, -31.0, -28.0, -24.0, -20.0, -16.0, -15.0])
            {
                var hv = "-";
                try silent { const h = evRaycast(context, { "entities" : body, "ray" : line(QS(-40.0, t, z) * millimeter, QS(1, t, z) - QS(0, t, z)), "closest" : true });  if (size(h) > 0) hv = roundToPrecision(toS(h[0].intersection / millimeter)[0] - (COL_D3B[0] + COL_D3B[1] * z), 2); }
                cf = cf ~ " z" ~ z ~ "t" ~ t ~ ":" ~ hv;
            }
            const lt = latchX(context, cid + "lx", body);
            // interference latched: button / bolt / tell / springs vs carrier, button vs bolt
            var clash = "";
            const parts = [["button", lt.button], ["bolt", lt.bolt], ["tell", lt.tell], ["spring0", lt.springs[0]], ["spring1", lt.springs[1]], ["spring2", lt.springs[2]]];
            for (var p in parts)
            {
                var v = 0;
                for (var cc in evCollision(context, { "tools" : p[1], "targets" : body })) if (cc["type"] == ClashType.INTERFERE) { try silent { v += 1; } }
                clash = clash ~ " " ~ p[0] ~ "x car " ~ v;
            }
            for (var cc in evCollision(context, { "tools" : lt.button, "targets" : lt.bolt })) if (cc["type"] == ClashType.INTERFERE) clash = clash ~ " btn x bolt!";
            // pressed to the stop: button vs carrier
            const pc = copyOf(context, cid + "pcp", lt.button);
            opTransform(context, cid + "pcm", { "bodies" : pc, "transform" : transform(-dirD() * STROKE * millimeter) });
            var np = 0;  for (var cc in evCollision(context, { "tools" : pc, "targets" : body })) if (cc["type"] == ClashType.INTERFERE) np += 1;
            clash = clash ~ " | PRESSED 8.9 btn x car " ~ np;
            // fit: carrier skin over the lug pockets along +x (from just inside the pocket top), and under the seats along -d'
            var fit = "";
            for (var k = 0; k < 2; k += 1) for (var t in [-31.3, -31.0, -30.0, -29.0])
            {
                const z = BSP_Z[k];  const top = bspSeat(z) + BSP_INST + LUG_ROOF + LUG_GAP;
                var hv = "-";
                try silent { const p0 = QS(top - 0.05, t, z);  const h = evRaycast(context, { "entities" : body, "ray" : line(p0 * millimeter, vector(1, 0, 0)), "closest" : true });  if (size(h) > 0) hv = roundToPrecision(161.4 - h[0].intersection[0] / millimeter, 2) ~ "/" ~ roundToPrecision(SKIN_X - (h[0].intersection[0] / millimeter), 2); }
                var bt = "-";
                try silent { const p0 = QS(top - 0.05, t, z);  const hs = evRaycast(context, { "entities" : body, "ray" : line(p0 * millimeter, vector(1, 0, 0)), "closest" : false });  if (size(hs) > 1) bt = roundToPrecision((hs[1].intersection[0] - hs[0].intersection[0]) / millimeter, 2); }
                fit = fit ~ " z" ~ z ~ "t" ~ t ~ " skin " ~ bt;
            }
            for (var k = 0; k < 2; k += 1)
            {
                const z = BSP_Z[k];  var hv = "-";
                try silent { const p0 = QS(bspSeat(z) + 0.05, BSP_T, z);  const hs = evRaycast(context, { "entities" : body, "ray" : line(p0 * millimeter, QS(0, BSP_T, z) - QS(1, BSP_T, z)), "closest" : false });  if (size(hs) > 1) hv = roundToPrecision(norm(hs[1].intersection - hs[0].intersection) / millimeter, 2); }
                fit = fit ~ " seat-skin z" ~ z ~ " " ~ hv;
            }
            var vols = "";
            for (var p in concatenateArrays([[["carrier", body]], parts])) vols = vols ~ " " ~ p[0] ~ " " ~ size(evaluateQuery(context, qBodyType(p[1], BodyType.SOLID))) ~ "/" ~ r1(evVolume(context, { "entities" : p[1] }) / millimeter ^ 3);
            var lowR = "";  try silent { lowR = getVariable(context, "gbgLowR"); }
            r = "BUTTON " ~ lt.info ~ " |" ~ vols ~ " | CLASH" ~ clash ~ " | FIT" ~ fit ~ " | CHILD (d' - D3b line)" ~ cf ~ " | LOWR [" ~ lowR ~ "]";
            // pins
            const ax = pinAxis(1);  const cS = QS(XD[1] + XCLR, PIN_T, 244.0);  const fp = cS + ax * 8.0;  const ah = normalize(vector(ax[0], ax[1], 0));
            const cc = fp - ah * 60.0;
            fCylinder(context, id + "w", { "bottomCenter" : v3(cc[0], cc[1], 190.0), "topCenter" : v3(cc[0], cc[1], 300.0), "radius" : 60.0 * millimeter });
            pinHoles(context, id + "ph", qCreatedBy(id + "w", EntityType.BODY), 1);
            var pins = "";  var rim = "";  try silent { pins = getVariable(context, "gbgPins");  rim = getVariable(context, "gbgPinRim"); }
            r = r ~ " | PINS " ~ rim ~ " | " ~ pins;
        }
        catch (e) { r = r ~ " THROW " ~ toString(e) ~ " stage " ~ stageOf(context); }
        var skipped = "";  try silent { skipped = getVariable(context, "gbgSkipped"); }
        println("L47D -> " ~ r ~ " | skipped [" ~ skipped ~ "]");
    }, { "caseN" : -1 });
