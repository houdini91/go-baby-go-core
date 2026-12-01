import sys
import os; P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'featurescript', 'gbg_sidepad_r5c.fs')
s = open(P).read()
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit(f'expected {cnt} x, found {n}: {old[:100]!r}')
    s = s.replace(old, new)
rep("""    for (var i = 0; i < size(SNAP); i += 1)
        tipBox(context, W + ("sr" ~ i), BTN_T[0] - BTN_CLR - 0.2, 0.0, BTN_T[0] - SNAP_HOOK - 0.3, BTN_T[0] - BTN_CLR + 0.01, SNAP[i][0] - 0.3, SNAP[i][1] + 0.3);
    stage(context, "latch: snap recess depths");
    // recess: from the hook's latched top (the up-stop ledge, flat) down to the floor at the hook's stop position
""", "")
rep("""    // snap recesses: keep only d' from the floor to the ledge (a box per recess, intersected)
    const hookTop = BAR_D[0] + 0.15 + 0.6;   // placeholder, replaced below
""", "")
rep("""    cylAx(context, SE + "b", Q(-3.0, CSPR[0], CSPR[1]), Q(CSPR[2], CSPR[0], CSPR[1]), SPR_B[0] / 2);
    cylAx(context, SE + "p", Q(CH_FLOOR - 1.0, BSPR[0], BSPR[1]), Q(BPOST[1], BSPR[0], BSPR[1]), BPOST[0]);
    opTransform(context, SE + "sh", { "bodies" : qUnion([solids(context, SE + "b"), solids(context, SE + "p")]), "transform" : shearS() });""",
"""    cylAx(context, SE + "b", Q(-6.0, CSPR[0], CSPR[1]), Q(CSPR[2], CSPR[0], CSPR[1]), SPR_B[0] / 2);
    cylAx(context, SE + "p", Q(CH_FLOOR - 1.0, BSPR[0], BSPR[1]), Q(BPOST[1], BSPR[0], BSPR[1]), BPOST[0]);
    opTransform(context, SE + "sh", { "bodies" : qUnion([solids(context, SE + "b"), solids(context, SE + "p")]), "transform" : shearS() });
    intersectInto(context, SE + "bi", solids(context, SE + "b"), env);    // the boss never reaches past the child-side face (D3b)""")
rep("""    var bp = [[30.0, BTN_T[0]]];
    for (var p in FLOOR) if (p[0] >= BTN_T[0] - 0.01) bp = append(bp, [p[1] + STROKE, p[0]]);
    bp = concatenateArrays([[[30.0, BTN_T[0]], [FLOOR[0][1] + STROKE, BTN_T[0]]], subArray(bp, 2, size(bp))]);
    bp = concatenateArrays([bp, [[FLOOR[size(FLOOR) - 1][1] + STROKE, SKIRT_T1], [BAR_D[0], SKIRT_T1], [BAR_D[0], BTN_T[1]], [30.0, BTN_T[1]]]]);""",
"""    var bp = [[30.0, BTN_T[0]], [FLOOR[0][1] + STROKE, BTN_T[0]]];        // skirt bottom = floor + STROKE (latched)
    for (var p in FLOOR) if (p[0] > BTN_T[0] + 0.01 && p[0] < SKIRT_T1 - 0.01) bp = append(bp, [p[1] + STROKE, p[0]]);
    bp = concatenateArrays([bp, [[FLOOR[size(FLOOR) - 1][1] + STROKE, SKIRT_T1], [BAR_D[0], SKIRT_T1], [BAR_D[0], BTN_T[1]], [30.0, BTN_T[1]]]]);""")
rep("""        dtPrism(context, AR + ("h" ~ i), [[aBot, BTN_T[0] + 0.01], [aBot, BTN_T[0] - SNAP_HOOK + 0.3], [aBot + 0.6, BTN_T[0] - SNAP_HOOK], [aBot + 0.6 + SNAP_HOOK, BTN_T[0] + 0.01]], SNAP[i][0], SNAP[i][1]);""",
"""        dtPrism(context, AR + ("h" ~ i), [[aBot, BTN_T[0] + 0.01], [aBot + SNAP_HOOK, BTN_T[0] - SNAP_HOOK], [aBot + SNAP_HOOK + 0.4, BTN_T[0] - SNAP_HOOK], [aBot + SNAP_HOOK + 0.4, BTN_T[0] + 0.01]], SNAP[i][0], SNAP[i][1]);   // 45 deg lead-in below, flat up-stop on top""")
rep("""        tipBox(context, RC + ("r" ~ i), FLOOR[0][1] - 0.1, aBot + 0.6 + SNAP_HOOK + 0.05, BTN_T[0] - SNAP_HOOK - 0.3, BTN_T[0] - BTN_CLR + 0.01, SNAP[i][0] - 0.3, SNAP[i][1] + 0.3);""",
"""        tipBox(context, RC + ("r" ~ i), FLOOR[0][1] - 0.1, aBot + SNAP_HOOK + 0.4 + 0.05, BTN_T[0] - SNAP_HOOK - 0.3, BTN_T[0] - BTN_CLR + 0.01, SNAP[i][0] - 0.3, SNAP[i][1] + 0.3);""")
rep("""    // cap top perimeter: small round (the opening rim carries the R1.5; this keeps the cap's own edge soft)
    {
        var ce = [];
        for (var e in evaluateQuery(context, qOwnedByBody(btn, EntityType.EDGE)))
        {
            if (evEdgeConvexity(context, { "edge" : e }) != EdgeConvexityType.CONVEX) continue;
            const q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter);
            if (q[0] > PATCH_D - 0.3 && q[1] < BTN_T[1] + 0.1) ce.append(e);
        }
    }
""", """    // cap top perimeter (finger-reachable): R1.5
    var cpe = [];
    for (var e in evaluateQuery(context, qOwnedByBody(btn, EntityType.EDGE)))
    {
        if (evEdgeConvexity(context, { "edge" : e }) != EdgeConvexityType.CONVEX) continue;
        const q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter);
        if (q[0] > PATCH_D - 1.5) cpe = append(cpe, e);
    }
    const cpR = size(cpe) > 0 ? roundEdgesR(context, id + "cpr", cpe, "button cap edge", 1, [1.5, 1.0]) : 0;
""")
rep('''"info" : "latch: opening rim R" ~ rimR ~ ", bolt tip R" ~ bR''', '''"info" : "latch: opening rim R" ~ rimR ~ ", cap edge R" ~ cpR ~ ", bolt tip R" ~ bR''')
rep('''"springs" : [solids(context, SP + "b"), solids(context, SP + "c")], "refs" : [],''', '''"springs" : [solids(context, SP + "b"), solids(context, SP + "c")],''')
open(P, 'w').write(s); print('ok')
