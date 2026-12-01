FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
export function r1(x) returns number { return roundToPrecision(x, 1); }
// attempt that records why it failed (box[] = the error / feature error text)
export function attemptE(context is Context, id is Id, fn is function, why is box) returns boolean
{
    var ok = false;
    startFeature(context, id);
    try { fn(id); const fe = getFeatureError(context, id); ok = fe == undefined; if (!ok) why[] = toString(fe); }
    catch (e) { why[] = toString(e); }
    if (ok) { endFeature(context, id); return true; }
    abortFeature(context, id);
    return false;
}
// round one group of edges: one fillet per radius in rs (rs[0], then one retry), a named error if none takes
export function wlRound(context is Context, id is Id, edges is array, rs is array, what is string) returns number
{
    if (size(edges) == 0) throw regenError("Wing lite: " ~ what ~ ": no edges found to round");
    var why = "";
    for (var i = 0; i < size(rs); i += 1)
    {
        const r = rs[i];
        const w = new box("");
        if (attemptE(context, id + ("r" ~ i), function(fid) { opFillet(context, fid + "f", { "entities" : qUnion(edges), "radius" : r * millimeter, "tangentPropagation" : true }); }, w))
            return r;
        why = why ~ " R" ~ r ~ ": " ~ w[];
    }
    // l59 (9b, real V16 B-rep: 'right bolt pocket mouth: round failed on 6 edges', R2 and R1.5 as a group): edge by edge, longest
    // first, each at the largest of rs that takes (never below rs' last, >= 1.5); any edge that takes none still throws (no silent fallback)
    var byLen = [];
    for (var e in edges) { var L = 0;  try silent { L = evLength(context, { "entities" : e }) / millimeter; }  byLen = append(byLen, { "e" : e, "l" : L }); }
    byLen = sort(byLen, function(a, b) { return b.l - a.l; });
    var rmin = 99;  var txt = "";  var left = "";
    for (var k = 0; k < size(byLen); k += 1)
    {
        const e = byLen[k].e;
        if (size(evaluateQuery(context, e)) == 0) { txt = txt ~ " #" ~ k ~ " consumed";  continue; }
        var got = 0;
        for (var i = 0; i < size(rs); i += 1)
        {
            const r = rs[i];
            if (got == 0 && attemptE(context, id + ("e" ~ k ~ "_" ~ i), function(fid) { opFillet(context, fid + "f", { "entities" : e, "radius" : r * millimeter, "tangentPropagation" : true }); }, new box("")))
                got = r;
        }
        txt = txt ~ " #" ~ k ~ " L" ~ r1(byLen[k].l) ~ " R" ~ got;
        if (got > 0) rmin = min(rmin, got); else left = left ~ " L" ~ r1(byLen[k].l);
    }
    if (left != "") throw regenError("Wing lite: " ~ what ~ ": round failed on " ~ size(edges) ~ " edges as a group (" ~ why ~ ") and edge by edge on:" ~ left);
    var pv = "";  try silent { pv = getVariable(context, "gbgWlEdgewise"); }
    setVariable(context, "gbgWlEdgewise", pv ~ what ~ " edge by edge:" ~ txt ~ "; ");
    return rmin == 99 ? rs[size(rs) - 1] : rmin;
}

// ---- stub test feature (stub_wlr.fs) ----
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
