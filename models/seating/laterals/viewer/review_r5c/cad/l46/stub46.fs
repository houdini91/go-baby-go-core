// lane 46 stub: collar (l41 iii sections COL_DL) + trims (rear plane, x KIT_XMAX, facet) + REAL plug + podSkinCutter + podRounds +
// collar rounds as the main FS (round 1 [3..0.5] per edge, 2 [1.5, 1.0]); prints pod rounds, low-R edges, sharp-left, pod height
annotation { "Feature Type Name" : "GbG stub test" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        const cid = id + "c";
        setVariable(context, "gbgSkipped", "");  setVariable(context, "gbgLowR", "");  setVariable(context, "gbgPod", "");
        var r = "";
        try
        {
            const fx = function(t) { return (SKIN_X - Q(0, t, 0)[0]) / dirD()[0]; };
            const nose = [4.2, 229.0, 253.0, 2.0];
            const NOSE_DD = (KIT_XMAX - SKIN_X) / dirD()[0];
            var cl = [[-42.4, nose[0] - NOSE_DD, fx(-42.4) + 3.0, nose[1], nose[2], nose[3]], [-41.0, 3.0 - NOSE_DD, fx(-41.0) + 3.0, 224.0, 258.0, 3.0], [-38.5, 2.5 - NOSE_DD / 2, fx(-38.5) + 3.0, 218.0, 266.0, 5.0],
                [-33.0, 2.5, fx(-33.0) + 3.0, 213.0, 273.0, 7.0], [-27.0, 2.5, fx(-27.0) + 3.0, 209.0, 288.0, 9.0], [COL_T0, XDC - XA - COL_W, XDC + XA + COL_W, XZ[0] - COL_W, XZ[1] + COL_W, 10.0]];
            for (var s in COL_DL) cl = append(cl, [s[0], XDC - XA - COL_W, XDC + XA + COL_W, XZ[0] - COL_W + s[1], XZ[1] + COL_W - s[1], 10.0]);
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
            fCuboid(context, cid + "xt", { "corner1" : v3(KIT_XMAX, -400, -400), "corner2" : v3(400, 400, 800) });
            sBox(context, cid + "pt", PATCH_D, 80.0, -80.0, 40.0, 150.0, 350.0);
            opBoolean(context, cid + "trm", { "tools" : qUnion([solids(context, cid + "rp"), solids(context, cid + "xt"), qCreatedBy(cid + "pt" + "b", EntityType.BODY)]), "targets" : outer, "operationType" : BooleanOperationType.SUBTRACTION });
            const plug = plugBody(context, cid + "plug", PLUG_T0, 0.0, false);
            opTransform(context, cid + "pks", { "bodies" : plug, "transform" : shearS() });
            opBoolean(context, cid + "u", { "tools" : qUnion([outer, plug]), "operationType" : BooleanOperationType.UNION });
            // l46 call 5 BUG (fixed here, not re-run): b0 must be EVALUATED before the copy; as a lazy query the skin cut below also hit
            // `pre` (it holds the plug point too), so call 5 measured a flush-only carrier (PROUD 0). The main FS uses one(...) (evaluated).
            const b0 = evaluateQuery(context, qContainsPoint(qBodyType(qCreatedBy(cid, EntityType.BODY), BodyType.SOLID), QS(15.0, -8.0, 228.0) * millimeter))[0];
            const pre = copyOf(context, cid + "pre", b0);
            const cut = skinCutter(context, cid + "skc");
            opBoolean(context, cid + "skcc", { "tools" : cut, "targets" : b0, "operationType" : BooleanOperationType.SUBTRACTION });
            const b1 = evaluateQuery(context, qContainsPoint(qSubtraction(qBodyType(qCreatedBy(cid, EntityType.BODY), BodyType.SOLID), pre), QS(15.0, -8.0, 228.0) * millimeter));
            const bq = podJoin(context, cid + "pod", b1[0], pre);
            const nb = size(b1);
            var pv = "";  try silent { pv = getVariable(context, "gbgPodVol"); }
            const nAll = pv ~ " / all " ~ size(evaluateQuery(context, qBodyType(qCreatedBy(cid, EntityType.BODY), BodyType.SOLID)));
            // pod height: x of the top along -x rays at (y, z) around the button centre (proud = x - SKIN_X)
            const pc = podC();  var ph = "";
            for (var dz in [0.0, 10.0, -10.0, 16.0])
                for (var dy in [-14.0, -10.0, -6.0, -2.0, 2.0])
                {
                    var hx = "-";
                    try silent { const h = evRaycast(context, { "entities" : bq, "ray" : line(vector(200.0, pc[1] + dy, pc[2] + dz) * millimeter, vector(-1, 0, 0)), "closest" : true });
                        if (size(h) > 0) hx = roundToPrecision(h[0].intersection[0] / millimeter - SKIN_X, 2); }
                    ph = ph ~ " (" ~ dy ~ "," ~ dz ~ ")" ~ hx;
                }
            const podR = podRounds(context, cid + "pdr", bq);
            const ebx = [-40.0, 30.0, -44.0, -12.1, 165.0, 315.0];
            var ceC = [];  for (var e in convexIn(context, bq, ebx, 1)) { var q = [0, 0, 0];  try silent { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); }  if (!(q[0] < -2.0 || q[2] < 195.0)) ceC = append(ceC, e); }
            const cr = size(ceC) > 0 ? roundEdgesR(context, cid + "cr", ceC, "collar round", 1, [3.0, 2.5, 2.0, 1.5, 1.0, 0.75, 0.5]) : 0;
            var post = [];
            for (var e in convexIn(context, bq, ebx, 1)) { var a = -1;  var q = [0, 0, 0];  try silent { a = edgeDihedral(context, e);  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); }  if ((a < 0 || a >= 10) && q[0] >= -2.0 && q[2] >= 195.0) post = append(post, e); }
            const n2 = size(post);
            if (n2 > 0) roundEdgesR(context, cid + "cr2", post, "collar round 2", 1, [1.5, 1.0, 0.75, 0.5]);
            var left = "";  var nl = 0;
            for (var e in convexIn(context, bq, ebx, 1))
            {
                var a = -1;  var q = [0, 0, 0];  var l = 0;
                try silent { a = edgeDihedral(context, e);  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);  l = evLength(context, { "entities" : e }) / millimeter; }
                if (q[0] >= -2.0 && q[2] >= 195.0 && (a < 0 || a >= 10)) { nl += 1;  left = left ~ " (d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(l) ~ " a " ~ r1(a) ~ ")"; }
            }
            var lowR = "";  try silent { lowR = getVariable(context, "gbgLowR"); }
            r = "solids " ~ nb ~ "/" ~ nAll ~ " | PROUD (dy,dz)x-161.4:" ~ ph ~ " | POD ROUNDS [" ~ podR ~ "] | round1 R" ~ cr ~ " on " ~ size(ceC) ~ ", round2 on " ~ n2 ~ " | LOWR [" ~ lowR ~ "] | SHARP-LEFT " ~ nl ~ ":" ~ left ~ " | vol " ~ roundToPrecision(evVolume(context, { "entities" : bq }) / millimeter ^ 3, 0);
        }
        catch (e) { r = "THROW " ~ toString(e) ~ " stage " ~ stageOf(context); }
        var skipped = "";  try silent { skipped = getVariable(context, "gbgSkipped"); }
        println("L46 -> " ~ r ~ " | skipped [" ~ skipped ~ "]");
    }, { "caseN" : 0 });
