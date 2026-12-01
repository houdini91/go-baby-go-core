// l54: MCP stub for the E residual fin (LO collar front, S d' -1.5 t' -37 z 284). Per variant: collar loft (stations as given) ->
// shearS -> collar round (all convex edges, R3/2.5/2/1.5 = the build's ceC radii) -> round 2 (convex >= 10 deg, R1.5/1.0) ->
// list the edges left >= 10 deg in the fin box (S d' -5..2, t' -38.5..-33.5, z 278..292) and the whole body.
annotation { "Feature Type Name" : "GbG stub l54 fin" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        const cases = [
            { "nm" : "A LO now", "bl" : [[-37.0, 0.45], [-35.0, 0.8], [-34.0, 0.95]], "sm" : 0, "trim" : 0 },
            { "nm" : "B LO +st -36 0.64", "bl" : [[-37.0, 0.45], [-36.0, 0.64], [-35.0, 0.8], [-34.0, 0.95]], "sm" : 0, "trim" : 0 },
            { "nm" : "C LO start tangent 0.3", "bl" : [[-37.0, 0.45], [-35.0, 0.8], [-34.0, 0.95]], "sm" : 0.3, "trim" : 0 },
            { "nm" : "D LO front trim t' -36.6", "bl" : [[-37.0, 0.45], [-35.0, 0.8], [-34.0, 0.95]], "sm" : 0, "trim" : -36.6 },
            { "nm" : "E HI now (ctl)", "bl" : [[-35.0, 0.8], [-34.0, 0.95]], "sm" : 0, "trim" : 0 } ];
        for (var k = 0; k < size(cases); k += 1)
        {
            if (definition.caseN >= 0 && definition.caseN != k) continue;
            const c = cases[k];  const L = id + ("v" ~ k);
            var res = "";
            try
            {
                setVariable(context, "gbgLowR", "");
                var st = [];
                for (var b in c.bl) st = append(st, { "t" : b[0], "cs" : colBlend(b[1]) });
                for (var t in COL_HOLD_TS) st = append(st, { "t" : t, "cs" : colHold() });
                for (var t in COL_OUT_T) st = append(st, { "t" : t, "cs" : COL_OUT });
                colLoftM(context, L + "col", st, c.sm);
                opTransform(context, L + "sh", { "bodies" : solids(context, L + "col"), "transform" : shearS() });
                if (c.trim != 0)
                {
                    tipBox(context, L + "tb", -40.0, 40.0, -60.0, c.trim, 150.0, 360.0);
                    opTransform(context, L + "tbs", { "bodies" : qCreatedBy(L + "tb" + "b", EntityType.BODY), "transform" : shearS() });
                    opBoolean(context, L + "tbc", { "tools" : qCreatedBy(L + "tb" + "b", EntityType.BODY), "targets" : solids(context, L + "col"), "operationType" : BooleanOperationType.SUBTRACTION });
                }
                const body = solids(context, L + "col");
                const n0 = size(evaluateQuery(context, body));
                const pre = finEdges(context, body);
                var cv = [];  for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE))) if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX) cv = append(cv, e);
                const r1v = roundEdgesR(context, L + "cr", cv, "collar round", 1, [3.0, 2.5, 2.0, 1.5]);
                var p2 = [];  for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE))) if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX && edgeDihedral(context, e) >= 10) p2 = append(p2, e);
                const r2v = size(p2) > 0 ? roundEdgesR(context, L + "cr2", p2, "round 2", 1, [1.5, 1.0]) : -1;
                const post = finEdges(context, body);
                var lowR = "";  try silent { lowR = getVariable(context, "gbgLowR"); }
                res = "solids " ~ n0 ~ " | pre: " ~ pre ~ " | round1 R" ~ r1v ~ " on " ~ size(cv) ~ " | round2 R" ~ r2v ~ " on " ~ size(p2) ~ " | POST: " ~ post ~ " | lowR " ~ lowR;
            }
            catch (e) { res = "THROW " ~ toString(e); }
            println("CASE " ~ c.nm ~ " -> " ~ res);
        }
    }, { "caseN" : -1 });
// edges >= 10 deg: count + length in the fin box, the worst 3 there (S d t z, L, dihedral), and the count on the whole body
export function finEdges(context is Context, body is Query) returns string
{
    var nb = 0;  var lb = 0;  var nall = 0;  var lst = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        var a = -1;  try silent { a = edgeDihedral(context, e); }
        if (a >= 0 && a < 10) continue;
        nall += 1;
        const q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter);
        if (q[0] > -5 && q[0] < 2 && q[1] > -38.5 && q[1] < -33.5 && q[2] > 278 && q[2] < 292)
        {
            const l = evLength(context, { "entities" : e }) / millimeter;
            nb += 1;  lb += l;  lst = append(lst, "(" ~ r1(q[0]) ~ " " ~ r1(q[1]) ~ " " ~ r1(q[2]) ~ " L" ~ r1(l) ~ " " ~ r1(a) ~ "deg)");
        }
    }
    return "box " ~ nb ~ " edges " ~ r1(lb) ~ " mm " ~ toString(lst) ~ "; body >=10deg " ~ nall;
}
export function colLoftM(context is Context, id is Id, st is array, sm is number)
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
    if (sm > 0) di = append(di, { "profileIndex" : 0, "vector" : dirT(), "magnitude" : sm, "tangentToPlane" : false });
    opLoft(context, id + "loft", { "profileSubqueries" : profs, "bodyType" : ToolBodyType.SOLID, "derivativeInfo" : di });
    opDeleteBodies(context, id + "dsk", { "entities" : qUnion(sks) });
}
