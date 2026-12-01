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
