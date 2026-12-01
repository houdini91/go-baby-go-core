# lane 29, FS edit 1: (1) cap plate rearward over the slot mouths + ribs lowered under it + web-slot floor raised in the rib zone;
# (2) cap edge / low-R edge reporting; (3) robust crease detection + carrier code in the warning; (4) high-side snap jog (hook flush
# with the z-high face) + button printed z-high face down (spring-bore teardrop to -z).
import sys
P = sys.argv[1]; s = open(P).read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: raise SystemExit(f'expected {n} x {a[:70]!r}, found {c}')
    s = s.replace(a, b)
# ---- constants
rep("const RIB_T0 = -14.7;  const RIB_T1 = -5.45;                     // the ribs (plug) run t' RIB_T0..RIB_T1 between the web slots\n",
    "const RIB_T0 = -14.7;  const RIB_T1 = -5.45;                     // the ribs (plug) run t' RIB_T0..RIB_T1 between the web slots\n"
    "// lane 29 (looks: 'many lines around the button'): the CAP is carried rearward as a 2 mm PLATE over the web-slot mouths to CAP_T1, just\n"
    "// under the start of the wing's mouth round (wall inner face d' 19.85 from t' -11.9, l29/mouth_probe.py), so the facet shows only the\n"
    "// cap outline + its gap; under the plate the ribs are topped at RIB_LO (plate bottom - STROKE - 0.2). To keep the plug >= 2 x fuse\n"
    "// at the lowered section (l29/plug_strength.py: 1.98 with the old slot floor) the web slots in the rib zone get a raised floor\n"
    "// WEB_FLOOR (webs' bottom WEB_FLOOR + STROKE + 0.2): 2.02 / 2.04 x fuse at t' -11.8 / -13.27.\n"
    "const CAP_T1 = -12.0;  const CAP_TH = 2.0;  const RIB_LO = XD[1] - CAP_TH - 8.9 - 0.2;  const WEB_FLOOR = 5.3;\n"
    "// lane 29 (print: the z-low hook stood 0.75 proud of the base): the button prints with its z-HIGH face on the bed; the z-high snap arm\n"
    "// is inset JOG so its hook tip is flush with that face, and the well's z-high wall bulges in by JOG over the arm's t' range (the 'jog':\n"
    "// a rib of the thick wall, R1.5-able). The low arm is unchanged (its hook protrudes upward in the print).\n"
    "const JOG = 0.75;\n")
# ---- well: lowered rib zone under the plate
rep("well = concatenateArrays([well, [[CH_FLOOR, FLOOR[size(FLOOR) - 1][0]], [CH_FLOOR, RIB_T0], [30.0, RIB_T0]]]);",
    "well = concatenateArrays([well, [[CH_FLOOR, FLOOR[size(FLOOR) - 1][0]], [CH_FLOOR, RIB_T0], [RIB_LO, RIB_T0], [RIB_LO, CAP_T1 + BTN_CLR], [30.0, CAP_T1 + BTN_CLR]]]);   // lane 29: + the lowered-rib zone under the cap plate")
rep("tipBox(context, W + (\"ws\" ~ i), CH_FLOOR, 30.0, RIB_T0 - 0.1, RIB_T1 + 0.1, WEBS[i][0] - WEB_CLR, WEBS[i][1] + WEB_CLR);",
    "tipBox(context, W + (\"ws\" ~ i), WEB_FLOOR, 30.0, RIB_T0 - 0.1, RIB_T1 + 0.1, WEBS[i][0] - WEB_CLR, WEBS[i][1] + WEB_CLR);   // lane 29: raised floor (plug strength)")
# ---- button: plate + webs' bottom
rep("for (var i = 0; i < size(WEBS); i += 1) tipBox(context, B + (\"wb\" ~ i), BAR_D[0], BAR_D[1], WEB_T[0] - 0.5, WEB_T[1], WEBS[i][0], WEBS[i][1]);",
    "for (var i = 0; i < size(WEBS); i += 1) tipBox(context, B + (\"wb\" ~ i), WEB_FLOOR + STROKE + 0.2, BAR_D[1], WEB_T[0] - 0.5, WEB_T[1], WEBS[i][0], WEBS[i][1]);   // lane 29: bottom raised with the slot floor\n"
    "    tipBox(context, B + \"pl\", PATCH_D - CAP_TH, 30.0, BTN_T[1] - 0.5, CAP_T1, BTN_Z[0], BTN_Z[1]);   // lane 29: the cap PLATE over the slot mouths (top = the facet, below)")
# ---- spring bore teardrop -> -z (printed z-high face down)
rep("tdHole(context, BC + \"sb\", Q(BAR_D[0] - STROKE - 5.0, CSPR[0], CSPR[1]), Q(CSPR[3], CSPR[0], CSPR[1]), SPR_BORE, vector(0, 0, 1));   // horizontal in the z-up print: teardrop",
    "tdHole(context, BC + \"sb\", Q(BAR_D[0] - STROKE - 5.0, CSPR[0], CSPR[1]), Q(CSPR[3], CSPR[0], CSPR[1]), SPR_BORE, vector(0, 0, -1));   // lane 29: printed z-high face DOWN: teardrop points -z (up in the print)")
# ---- snap arms: z-high arm inset JOG (zo), gap / arm / hook from zo; jog cut through the cap above the arm
rep("""        const zo = k == 0 ? BTN_Z[0] : BTN_Z[1];  const sg = k == 0 ? 1 : -1;   // the arm's outer face; sg points into the button
        const za = zo + sg * (SNAP[4] + SNAP[5]);
        tipBox(context, BC + ("ag" ~ k), -5.0, SNAP[2], SNAP[0] - 0.3, SNAP[1] + 0.3, min(zo - sg * 1.0, za), max(zo - sg * 1.0, za));""",
    """        const zo = k == 0 ? BTN_Z[0] : BTN_Z[1] - JOG;  const sg = k == 0 ? 1 : -1;   // the arm's outer face; sg points into the button (lane 29: z-high arm inset JOG)
        const za = zo + sg * (SNAP[4] + SNAP[5]);
        tipBox(context, BC + ("ag" ~ k), -5.0, SNAP[2], SNAP[0] - 0.3, SNAP[1] + 0.3, min(zo - sg * 1.0 - (k == 1 ? JOG : 0), za), max(zo - sg * 1.0 - (k == 1 ? JOG : 0), za));
        if (k == 1) tipBox(context, BC + "jg", SNAP[2] - 0.5, 30.0, SNAP[0] - 0.3, SNAP[1] + 0.3, zo, BTN_Z[1] + 1.0);   // lane 29: the jog through the cap above the arm""")
rep("""        const zo = k == 0 ? BTN_Z[0] : BTN_Z[1];  const sg = k == 0 ? 1 : -1;
        tipBox(context, AR + ("a" ~ k)""",
    """        const zo = k == 0 ? BTN_Z[0] : BTN_Z[1] - JOG;  const sg = k == 0 ? 1 : -1;   // lane 29: z-high arm inset JOG
        tipBox(context, AR + ("a" ~ k)""")
# carrier snap recesses: z-high one moves in by JOG (the wall rib's face); the rib itself is added to the carrier first
rep("""        const zw = k == 0 ? z0 : z1;  const sg = k == 0 ? 1 : -1;
        tipBox(context, RC + ("r" ~ k)""",
    """        const zw = k == 0 ? z0 : z1 - JOG;  const sg = k == 0 ? 1 : -1;   // lane 29: z-high: the jog rib's face
        tipBox(context, RC + ("r" ~ k)""")
rep("""    opTransform(context, RC + "sh", { "bodies" : solids(context, RC), "transform" : shearS() });
    opBoolean(context, RC + "x", { "tools" : solids(context, RC), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });""",
    """    opTransform(context, RC + "sh", { "bodies" : solids(context, RC), "transform" : shearS() });
    {
        // lane 29: the jog RIB on the well's z-high wall over the arm's t' range (BTN_CLR to the button's jog faces), up to the facet
        const JR = id + "jr";
        tipBox(context, JR, -3.0, 30.0, SNAP[0] - 0.3 + BTN_CLR, SNAP[1] + 0.3 - BTN_CLR, z1 - JOG, z1 + 0.01);
        opTransform(context, JR + "sh", { "bodies" : solids(context, JR), "transform" : shearS() });
        intersectInto(context, JR + "ei", solids(context, JR), copyOf(context, JR + "ec", env));
        opBoolean(context, JR + "u", { "tools" : qUnion([body, solids(context, JR)]), "operationType" : BooleanOperationType.UNION });
    }
    opBoolean(context, RC + "x", { "tools" : solids(context, RC), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });""")
# the opening rim is rounded BEFORE the rib exists: round the rib's top edges at the facet here (finger-reachable)
rep("""    // cap top perimeter (finger-reachable): R1.5
    var cpe = [];""",
    """    {
        // lane 29: the jog rib's top edges at the facet (R1.5, like the opening rim)
        var jre = [];
        for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
        {
            var q = [0, 0, 0];  var cv = false;
            try { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "jog-rib edge scan", e); }
            if (cv && q[0] > PATCH_D - 1.6 && q[1] > SNAP[0] - 1.0 && q[1] < SNAP[1] + 1.0 && q[2] > z1 - JOG - 1.6 && q[2] < z1 + 1.6) jre = append(jre, e);
        }
        if (size(jre) > 0) roundEdgesR(context, id + "jrr", jre, "jog rib top", 1, [1.5, 1.0]);
        else warn(context, "jog rib: no top edges found");
    }
    // cap top perimeter (finger-reachable): R1.5
    var cpe = [];""")
# cap edge selection: the plate too (t' up to CAP_T1)
rep("if (q[0] > PATCH_D - 1.5 && q[1] < BTN_T[1] + 0.1) cpe = append(cpe, e);   // the cap only (webs / tip bar sit inside the plug slots)",
    "if (q[0] > PATCH_D - 1.5 && q[1] < CAP_T1 + 0.1) cpe = append(cpe, e);   // the cap + plate only (webs / tip bar sit inside the plug slots); lane 29: + the plate")
# ---- roundEdgesR: report every edge that got less than rs[0] (lane 29: 'cap edge R1' was not located)
rep("""        if (got == 0) { failed += 1;  var dh = -1;""",
    """        if (got > 0 && got < rs[0]) { var pv = "";  try silent { pv = getVariable(context, "gbgLowR"); }  setVariable(context, "gbgLowR", pv ~ what ~ " R" ~ got ~ " at d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ " L " ~ r1(m.l) ~ "; "); }   // lane 29
        if (got == 0) { failed += 1;  var dh = -1;""")
# ---- isCrease: any of 5 points on the edge (not just the midpoint), + adjacent planar faces test
rep("""    try { if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX) { const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  r = abs(o[0] - KIT_XMAX) < 0.3 && abs(toS(o)[0] - PATCH_D) < 0.3; } }
    catch (err) { guardFail(context, "crease edge scan", e); }
    return r;""",
    """    try { if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX)
            for (var u in [0.5, 0.1, 0.3, 0.7, 0.9])   // lane 29: 5 points (the midpoint alone missed the HI carriers' crease: 'no crease edge found' x 2 per side)
            {
                const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : u, "arcLengthParameterization" : false }).origin / millimeter;
                if (abs(o[0] - KIT_XMAX) < 0.3 && abs(toS(o)[0] - PATCH_D) < 0.3) { r = true;  break; }
            } }
    catch (err) { guardFail(context, "crease edge scan", e); }
    return r;""")
rep("""    if (size(crease) == 0) warn(context, "facet crease: no crease edge found (|x| " ~ KIT_XMAX ~ " x facet d' " ~ PATCH_D ~ ")");""",
    """    if (size(crease) == 0)
    {
        // lane 29: name the carrier and list the convex edges on the |x| face near the facet (diagnosis)
        var near = "";
        for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
        {
            try silent { if (evEdgeConvexity(context, { "edge" : e }) != EdgeConvexityType.CONVEX) continue;
                const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  const q = toS(o);
                if (o[0] > KIT_XMAX - 3.0 && q[0] > PATCH_D - 4.0) near = near ~ " (x " ~ r1(o[0]) ~ " d " ~ r1(q[0]) ~ " t " ~ r1(q[1]) ~ " z " ~ r1(q[2]) ~ ")"; }
        }
        warn(context, "facet crease: no crease edge found (|x| " ~ KIT_XMAX ~ " x facet d' " ~ PATCH_D ~ ") on the carrier drop " ~ drop ~ " " ~ (zs > 0 ? "LO" : "HI") ~ "; convex edges near:" ~ near);
    }""")
open(P, 'w').write(s); print('ok', len(s))
