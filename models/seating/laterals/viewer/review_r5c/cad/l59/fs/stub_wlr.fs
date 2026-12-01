// l59 stub: wlRound group-then-edge-by-edge. A block with a slot; case A: the slot's 4 mouth edges R1.5 (group takes);
// case B: rs [9.0, 1.5] on the mouth + a 1 mm wide rib edge set (group R9 fails, edge by edge must give R1.5); CTL: rs [9.0] only -> throws.
annotation { "Feature Type Name" : "GbG stub l59 wlRound" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        for (var k = 0; k < 3; k += 1)
        {
            const cid = id + ("c" ~ k);
            fCuboid(context, cid + "b", { "corner1" : vector(0, 0, 0) * millimeter, "corner2" : vector(40, 30, 20) * millimeter });
            fCuboid(context, cid + "s", { "corner1" : vector(10, 10, 12) * millimeter, "corner2" : vector(30, 20, 25) * millimeter });
            opBoolean(context, cid + "x", { "tools" : qCreatedBy(cid + "s", EntityType.BODY), "targets" : qCreatedBy(cid + "b", EntityType.BODY), "operationType" : BooleanOperationType.SUBTRACTION });
            var es = [];
            for (var e in evaluateQuery(context, qOwnedByBody(qCreatedBy(cid + "b", EntityType.BODY), EntityType.EDGE)))
            {
                const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter;
                if (abs(o[2] - 20) < 0.01 && o[0] > 9 && o[0] < 31 && o[1] > 9 && o[1] < 21) es = append(es, e);
            }
            setVariable(context, "gbgWlEdgewise", "");
            const rs = k == 0 ? [1.5] : (k == 1 ? [9.0, 1.5] : [9.0]);
            var res = "";
            try { res = "R " ~ wlRound(context, cid + "r", es, rs, "case " ~ k); } catch (e) { res = "THROW " ~ toString(e); }
            var ew = "";  try silent { ew = getVariable(context, "gbgWlEdgewise"); }
            println("CASE " ~ k ~ " edges " ~ size(es) ~ " rs " ~ toString(rs) ~ " -> " ~ res ~ " | " ~ ew);
        }
    }, { "caseN" : -1 });
