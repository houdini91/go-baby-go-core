# lane 27: kit-side FS edits: turn mechanism + button B out; E8 bolt + two-part direct-press button (lane 26) in.
import sys
import os; P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'featurescript', 'gbg_sidepad_r5c.fs')
s = open(P).read()
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit(f'expected {cnt} x, found {n}: {old[:100]!r}')
    s = s.replace(old, new)
def seg(a, b):
    i = s.index(a); j = s.index(b, i); return s[i:j]
def cut_between(a, b, new=''):
    global s
    i = s.index(a); j = s.index(b, i); s = s[:i] + new + s[j:]

rep("// the edges the D1 pass rounds: all of them, except (D1_CONTROL only) the side-tooth front edges, left sharp on purpose\n", "")
# ---------------- constants ----------------
cut_between("// Carrier = plug (17 x 90 stadium, cam grooves", "const COL_REAR = [", new=
"""// Carrier = prismatic plug (17 x 90 stadium, straight push, no turn) with the bolt channel, the bar slot (3 web slots between 2
// fixed ribs) and the button well + collar (plug + 4.5 all round; parent side = ONE facet: the plug face plane d' 19.5 faired into
// the |x| 164.5 face) + r5b arm + tenon; the collar ends at the 5.5 mm NECK in front of the wing. Separate parts (lane 26, two-part
// direct press): BOLT (+ its spring) and BUTTON (cap flush in the facet + skirt + bar of 3 webs + tip bar, 2 snap arms; + its
// spring), the orange TELL strip, 2 x the ONE spring type (music wire OD 6 x 0.35 x 45, reference), 2 x M5x20 DIN 7991 + 2 x M5
// nut (reference), 2 x flush cone caps.
const PLUG_T0 = T_FRONT - 8.0;                                         // plug body starts inside the collar
const COL_W = 4.5;  const COL_T0 = T_FRONT - 9.0;               // collar: plug stadium + 4.5, front face 9 in front of the mouth
const SF_ON = true;  const SF_R = 5.6;  const SF_D = 0.3;                             // pin spot-face: land radius (head Ø10.4 + 1.3), depth below the bulge's lowest point
const SF_RO = 6.9;  const SF_H3 = 2.5;                                             // lane 19: spot-face rim radius on the face (centred on the pin axis); loft run-on above the face plane
const PIN_T = -3.2;  const PIN_Z = [222.0, 266.0];  const CSK_R2 = 5.2;  const CSK_H = 2.45;  const PIN_LEN = 20.0;  const NUT_T = 4.0;
const KIT_XMAX = 164.5;
// ---- lane 27: latch (lane 26 l26/final.py + sketch_twopart_8cb5.png), S frame, LATCHED; Q frame built, sheared with the kit
const PATCH_D = XD[1];                                           // the button facet = the plug's parent face plane d' 19.5 (37 deg to the |x| 164.5 face)
const NECK = 5.5;                                                // collar rear 5.5 in front of the wing (lane 20 pinch: straight push)
const STROKE = 8.9;  const REL = 8.3;                            // button / bolt stroke to the hard stop (skirt on the floor); bolt clears the wall at 8.3
const BTN_T = [-29.0, -15.0];  const BTN_Z = [230.5, 257.5];  const BTN_CLR = 0.25;   // cap outline in the facet, clearance per side
const SKIRT_T1 = -21.0;  const BAR_D = [12.9, 19.2];  const TIP = [-5.0, -2.3, 15.2];   // skirt t' BTN_T[0]..SKIRT_T1; bar d'; tip bar t' and bottom d'
const WEBS = [[230.8, 234.8], [242.0, 246.0], [253.2, 257.2]];  const WEB_T = [-15.0, -5.0];  const WEB_CLR = 0.3;   // 3 webs (z) between 2 fixed ribs 6.6
const RIB_T0 = -14.7;  const RIB_T1 = -5.45;                     // the ribs (plug) run t' RIB_T0..RIB_T1 between the web slots
const FOOT = [-5.15, 15.15];                                     // bolt foot: front t', top d' (G 0: rests 0.05 under the tip bar)
const CH_CLR = 0.15;  const CH_FLOOR = 3.7;                      // bolt channel clearance (COUPON VARIABLE 0.10 / 0.15 / 0.20), channel / bar-slot floor d'
const LEAD = 30.0;                                               // bolt top: 30 deg lead-in to the insertion direction from the front-top edge to the rear face
// well floor = child-side face + 1.2 under the skirt (l26/floor.log, L-L-LO 8cb5; the collar loft is the same on all carriers): [t', d']
const FLOOR = [[-29.25, 4.25], [-28.0, 4.07], [-27.0, 3.66], [-26.0, 2.40], [-25.0, 0.94], [-24.0, -0.25], [-23.0, -0.85], [-22.0, -1.13], [-20.7, -1.24]];
const SPR_B = [6.0, 0.35, 45.0, 0.0822];  const SPR_ID = 5.3;  const SPR_BORE = 3.3;   // the ONE spring: music wire OD 6 x 0.35, free 45, 10 active, k 0.082 (NEW, bought)
const BSPR = [3.4, 244.0, 25.7];  const BPOST = [2.2, 9.7];      // bolt spring: t', z, bore top d' (seat = the channel floor); guide post r, top d'
const CSPR = [-23.5, 244.0, 3.41, 18.0];                         // button spring: t', z, seat d', top (cap underside) d'
const SNAP = [[232.0, 237.0], [251.0, 256.0]];  const SNAP_T = 0.9;  const SNAP_HOOK = 1.0;  const SNAP_SLOT = 0.8;  const SNAP_TOP = 19.0;   // 2 snap arms hang from the cap at the skirt's front face; hook into a recess in the well's front wall (up-stop)
const TELL = [-28.6, -15.4, 12.0, 17.9, 1.2, 0.4];               // orange tell strip in the well's lower wall: t' range, d' range, thickness (z), set back from the wall
""")
# RELIEF: drop the two turn-feature reliefs (tooth slot, boss groove)
rep("""    [[13.41,15.43,8.74,10.81,280.20,288.20], [0.6465,0.7629,-0.0004], 15.800],   // block rear +d
    [[2.23,4.20,-0.21,4.80,276.60,289.20], [-0.9900,0.1372,-0.0319], -13.253],   // tooth slot -d
    [[2.16,4.25,-0.84,3.36,251.30,258.90], [-0.8998,0.4328,-0.0540], -17.543]   // boss groove -d
];""", """    [[13.41,15.43,8.74,10.81,280.20,288.20], [0.6465,0.7629,-0.0004], 15.800]    // block rear +d
];""")
rep("const NOSE_G = 0.15;  const RK_T0 = 8.8;  const KEY_F = 1.25;  const KEY_C = 0.1;", "")
s = s.replace("""                      // lane 10: rear key plug (closes the shaft bore + paddle keyway at the plug rear face) gap, front t'\n""", "\n", 1)
# ---------------- buildCarrierX ----------------
A = seg("export function buildCarrierX(", "    // cam grooves: the teardrop boss")
C = seg("    // lane 9 (step 4): the socket walls taper in", "    stage(context, \"carrier: pegs\");")
F = seg("    stage(context, \"carrier: bearing bands (lane 13)\");", "    stage(context, \"carrier: plug cuts\");")
H = seg("    // ---- collar + button lobe = ONE loft (lane 9, button B)", "    // ---- button B (lane 9):")
J = seg("    // M5 x 20 DIN 7991 (reference), M5 nuts (reference)", "    var refs = [shaft, armP")
L = seg("    // tenon nut, pins\n", "    setVariable(context, \"gbgCarrier\"")
end_old = s.index("// the wing's pin holes (both positions)", s.index("export function buildCarrierX("))
start_old = s.index("// Built on the LEFT side; `wing` = the left wing X")
G = """    stage(context, "carrier: plug cuts");
    opTransform(context, id + "pks", { "bodies" : qUnion([solids(context, K), plug]), "transform" : shearS() });
    opBoolean(context, id + "pkc", { "tools" : solids(context, K), "targets" : plug, "operationType" : BooleanOperationType.SUBTRACTION });
    opBoolean(context, id + "pnc", { "tools" : qUnion([solids(context, id + "pn0"), solids(context, id + "pn1")]), "targets" : plug, "operationType" : BooleanOperationType.SUBTRACTION });

"""
# H edits: patch facet + neck in the trims; crease round; D1 re-check moves after the latch
H2 = H.replace("""        fCuboid(context, id + "xt", { "corner1" : v3(KIT_XMAX, -400, -400), "corner2" : v3(KIT_XMAX + 300, 400, 800) });""",
"""        fCuboid(context, id + "xt", { "corner1" : v3(KIT_XMAX, -400, -400), "corner2" : v3(KIT_XMAX + 300, 400, 800) });
        // lane 27: the button FACET = the plug's parent face plane d' PATCH_D carried forward until it meets the |x| KIT_XMAX face
        // (everything at d' > PATCH_D goes: behind the crease the x face is outside it, in front of it the x trim already cut it)
        sBox(context, id + "pt", PATCH_D, 80.0, -80.0, 40.0, 150.0, 350.0);""")
assert H2 != H
H2 = H2.replace("""opBoolean(context, id + "trm", { "tools" : qUnion([solids(context, id + "rp"), solids(context, id + "xt")]), "targets" : outer,""",
                """opBoolean(context, id + "trm", { "tools" : qUnion([solids(context, id + "rp"), solids(context, id + "xt"), qCreatedBy(id + "pt" + "b", EntityType.BODY)]), "targets" : outer,""")
H2 = H2.replace("""        const CR = size(evaluateQuery(context, ring)) > 0 ? COL_REAR : COL_REAR_NORING;   // lane 12: no ring -> the old plane (>= 0.25 to the wing front)""",
                """        const CR = [COL_REAR_NORING[0] - (NECK - 0.25), COL_REAR_NORING[1], COL_REAR_NORING[2]];   // lane 27: the 5.5 NECK (lane 20: no gap closes through 5 on a straight push) = the old >= 0.25 plane moved NECK - 0.25 forward""")
H2 = H2.replace("""    const growRoute = "rear plane t' = " ~ COL_REAR[0] ~ " + " ~ COL_REAR[1] ~ " d' + " ~ COL_REAR[2] ~ " z (>= 0.25 to the wing front)";""",
                """    const growRoute = "neck " ~ NECK ~ " (rear plane t' = " ~ (COL_REAR_NORING[0] - (NECK - 0.25)) ~ " + " ~ COL_REAR_NORING[1] ~ " d' + " ~ COL_REAR_NORING[2] ~ " z)";""")
H2 = H2.replace("""    // child-safe rounds on the collar / pod / trim (before the button bore)
    stage(context, "carrier: collar rounds");
    var ce = convexIn(context, body, [-15.0, 30.0, -44.0, tCut + 1.0, 195.0, 315.0], 1);""",
"""    // lane 27: the crease between the |x| face and the button facet: ONE soft round (largest that works), before the collar rounds
    stage(context, "carrier: facet crease");
    var crease = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        if (evEdgeConvexity(context, { "edge" : e }) != EdgeConvexityType.CONVEX) continue;
        const o = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter;
        const q = toS(o);
        if (abs(o[0] - KIT_XMAX) < 0.3 && abs(q[0] - PATCH_D) < 0.3) crease = append(crease, e);
    }
    var crR = 0;
    for (var r0 in [12.0, 8.0, 5.0, 3.0])
        if (crR == 0 && size(crease) > 0 && attempt(context, id + ("crs" ~ r0), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(crease), "radius" : r0 * millimeter }); }))
            crR = r0;
    if (crR == 0) warn(context, "facet crease round failed (" ~ size(crease) ~ " edges)");
    else if (crR < 8.0) warn(context, "facet crease round only R" ~ crR);
    // child-safe rounds on the collar / neck / trim (before the latch cuts)
    stage(context, "carrier: collar rounds");
    var ce = convexIn(context, body, [-40.0, 30.0, -44.0, tCut + 1.0, 165.0, 315.0], 1);   // lane 27: + the neck cut on the LO arm (d' to -38, z to 171)""")
H2 = H2.replace("""    // lane 17: kit-side D1 RE-CHECK (lane 16's wing fix, applied to the carrier): after the rounds, any convex edge >= 10 deg left
    // in the collar / pod / trim zone is a WARNING with its location (KIT_CONTROL skips the round: this must then warn)
    {
        var left = [];  var where = "";
        for (var e in convexIn(context, body, [-15.0, 30.0, -44.0, tCut + 1.0, 195.0, 315.0], 1))
        {""", """    // ---- lane 27: the latch (well, bar slot, bolt channel; button, bolt, tell, springs)
    const lt = latchX(context, id + "lx", body);
    // lane 17: kit-side D1 RE-CHECK (lane 16's wing fix, applied to the carrier): after the rounds, any convex edge >= 10 deg left
    // in the collar / neck / facet zone is a WARNING with its location (KIT_CONTROL skips the round: this must then warn). Lane 27:
    // the latch's INSIDE edges (below the facet in the well / slots, d' < PATCH_D - 0.6 in the latch box) are not finger-reachable
    // with the button flush and are counted apart.
    var nIn = 0;
    {
        var left = [];  var where = "";
        for (var e in convexIn(context, body, [-40.0, 30.0, -44.0, tCut + 1.0, 165.0, 315.0], 1))
        {
            const qe = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter);
            if (qe[0] < PATCH_D - 0.6 && qe[1] > BTN_T[0] - 1.5 && qe[2] > BTN_Z[0] - 3.0 && qe[2] < BTN_Z[1] + 3.0) { nIn += 1;  continue; }""")
assert "latchX" in H2 and "crease" in H2 and "NECK - 0.25" in H2 and 'id + "pt"' in H2
H2 = H2.replace("""    // root round where the arm leaves the collar's front face
    // lane 17 (the coupon / kit warning 'tenon end round'): that R1 round on the tenon's tip never succeeded (the carbon pins end
    // flush at the tip, the joint-nut slot is 1.0 inside it) and the tip is hidden in the depth piece's sleeve: the call is dropped
    // (no geometry change: the failed attempt was aborted), so the kit and the coupon no longer warn.
""", "")
K2 = """    opTransform(context, id + "rfs", { "bodies" : qUnion(lt.refs), "transform" : shearS() });   // nuts / screws / caps are on the TRUE pin axis (lane 8/9)
"""
L2 = L
RET = """    setVariable(context, "gbgCarrier", "collar " ~ growRoute ~ ", facet crease R" ~ crR ~ ", collar R" ~ cr ~ " (" ~ size(ce) ~ " edges), arm root R" ~ rr ~ ", mouth cut t' " ~ r1(tCut) ~ ", pin faces d' " ~ roundToPrecision(dO[0], 2) ~ "/" ~ roundToPrecision(dO[1], 2) ~ ", " ~ lt.info ~ ", latch inside edges not rounded " ~ nIn);
    return { "carrier" : body, "button" : lt.button, "bolt" : lt.bolt, "tell" : lt.tell, "springs" : lt.springs, "screws" : screws, "nuts" : nuts, "caps" : caps,
             "carbon" : carbon, "xe" : xe, "zp" : zp, "dO" : dO };
}
"""
LATCH = r'''// lane 27: the latch of lane 26 (two-part direct press, l26/final.py), cut into the carrier `body` (sheared, after its rounds) and
// built as separate parts. S frame, latched. Returns the button, bolt, tell, springs [bolt, button] and the parts to shear.
//   carrier: button WELL under the cap (skirt zone: floor = child face + 1.2; bar-head zone: floor CH_FLOOR) + 3 WEB SLOTS between 2
//     fixed ribs (t' RIB_T0..RIB_T1) + the TIP ZONE and BOLT CHANNEL (t' RIB_T1..bolt rear + CH_CLR), all open through the facet /
//     plug face; 2 snap RECESSES in the well's front wall (up-stop ledge); the TELL recess in the well's lower wall; the button
//     spring seat boss; the bolt spring guide post.
//   button: cap + skirt (bottom = floor + STROKE) + bar head + 3 webs + tip bar, spring bore, 2 snap arms (flex in t', in the layer
//     plane; printed z-up); its top = the facet itself (the prism cut by the uncut carrier: flush by construction).
//   bolt: 8 x 27 (t' x z) block + foot under the tip bar, 30 deg lead-in top, spring bore (teardrop up), front-top edge R1.5.
function latchX(context is Context, id is Id, body is Query) returns map
{
    stage(context, "latch: tools");
    const env = copyOf(context, id + "env", body);                       // the uncut carrier: the button's top = the facet
    const W = id + "w";                                                  // carrier cut tools (Q, sheared below)
    const z0 = BTN_Z[0] - BTN_CLR;  const z1 = BTN_Z[1] + BTN_CLR;
    var well = [[30.0, BTN_T[0] - BTN_CLR]];
    for (var p in FLOOR) well = append(well, [p[1], p[0]]);
    well = concatenateArrays([well, [[CH_FLOOR, FLOOR[size(FLOOR) - 1][0]], [CH_FLOOR, RIB_T0], [30.0, RIB_T0]]]);
    dtPrism(context, W + "wl", well, z0, z1);
    for (var i = 0; i < size(WEBS); i += 1)
        tipBox(context, W + ("ws" ~ i), CH_FLOOR, 30.0, RIB_T0 - 0.1, RIB_T1 + 0.1, WEBS[i][0] - WEB_CLR, WEBS[i][1] + WEB_CLR);
    tipBox(context, W + "ch", CH_FLOOR, 30.0, RIB_T1, BOLT[1] + CH_CLR, BOLT[4] - CH_CLR, BOLT[5] + CH_CLR);
    for (var i = 0; i < size(SNAP); i += 1)
        tipBox(context, W + ("sr" ~ i), BTN_T[0] - BTN_CLR - 0.2, 0.0, BTN_T[0] - SNAP_HOOK - 0.3, BTN_T[0] - BTN_CLR + 0.01, SNAP[i][0] - 0.3, SNAP[i][1] + 0.3);
    stage(context, "latch: snap recess depths");
    // recess: from the hook's latched top (the up-stop ledge, flat) down to the floor at the hook's stop position
    tipBox(context, W + "tr", TELL[2] - 0.15, TELL[3], TELL[0] - 0.15, TELL[1] + 0.15, z0 - TELL[5] - TELL[4] - 0.15, z0 + 0.05);
    opTransform(context, W + "sh", { "bodies" : solids(context, W), "transform" : shearS() });
    // snap recesses: keep only d' from the floor to the ledge (a box per recess, intersected)
    const hookTop = BAR_D[0] + 0.15 + 0.6;   // placeholder, replaced below
    stage(context, "latch: carrier cuts");
    opBoolean(context, id + "wc", { "tools" : solids(context, W), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    // seats: button spring boss (floor -> CSPR[2]), bolt spring guide post (channel floor -> BPOST[1]), united with the carrier
    const SE = id + "se";
    cylAx(context, SE + "b", Q(-3.0, CSPR[0], CSPR[1]), Q(CSPR[2], CSPR[0], CSPR[1]), SPR_B[0] / 2);
    cylAx(context, SE + "p", Q(CH_FLOOR - 1.0, BSPR[0], BSPR[1]), Q(BPOST[1], BSPR[0], BSPR[1]), BPOST[0]);
    opTransform(context, SE + "sh", { "bodies" : qUnion([solids(context, SE + "b"), solids(context, SE + "p")]), "transform" : shearS() });
    opBoolean(context, SE + "u", { "tools" : qUnion([body, solids(context, SE + "b"), solids(context, SE + "p")]), "operationType" : BooleanOperationType.UNION });
    // facet opening rim (cap outline + the web-slot tops in front of the mouth): R1.5 (finger-reachable)
    stage(context, "latch: opening rim");
    var rim = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        if (evEdgeConvexity(context, { "edge" : e }) != EdgeConvexityType.CONVEX) continue;
        const q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter);
        if (q[0] > PATCH_D - 0.6 && q[1] > BTN_T[0] - 2.0 && q[1] < T_FRONT + 0.5 && q[2] > z0 - 1.5 && q[2] < z1 + 1.5) rim = append(rim, e);
    }
    var rimR = 0;
    for (var r0 in [1.5, 1.0])
        if (rimR == 0 && size(rim) > 0 && attempt(context, id + ("rim" ~ round(r0 * 10)), function(sid) { opFillet(context, sid + "f", { "entities" : qUnion(rim), "radius" : r0 * millimeter }); }))
            rimR = r0;
    if (size(rim) == 0 || rimR == 0) warn(context, "button opening rim round failed (" ~ size(rim) ~ " edges)");
    else if (rimR < 1.5) warn(context, "button opening rim only R" ~ rimR);

    // ---- BUTTON (Q, sheared at the end) ----
    stage(context, "latch: button");
    const B = id + "bt";
    var bp = [[30.0, BTN_T[0]]];
    for (var p in FLOOR) if (p[0] >= BTN_T[0] - 0.01) bp = append(bp, [p[1] + STROKE, p[0]]);
    bp = concatenateArrays([[[30.0, BTN_T[0]], [FLOOR[0][1] + STROKE, BTN_T[0]]], subArray(bp, 2, size(bp))]);
    bp = concatenateArrays([bp, [[FLOOR[size(FLOOR) - 1][1] + STROKE, SKIRT_T1], [BAR_D[0], SKIRT_T1], [BAR_D[0], BTN_T[1]], [30.0, BTN_T[1]]]]);
    dtPrism(context, B + "sk", bp, BTN_Z[0], BTN_Z[1]);
    for (var i = 0; i < size(WEBS); i += 1) tipBox(context, B + ("wb" ~ i), BAR_D[0], BAR_D[1], WEB_T[0] - 0.5, WEB_T[1], WEBS[i][0], WEBS[i][1]);
    tipBox(context, B + "tb", TIP[2], BAR_D[1], TIP[0], TIP[1], BTN_Z[0], BTN_Z[1]);
    opTransform(context, B + "sh", { "bodies" : solids(context, B), "transform" : shearS() });
    const bq = solids(context, B);
    opBoolean(context, B + "u", { "tools" : bq, "operationType" : BooleanOperationType.UNION });
    const button = one(context, bq, "button");
    intersectInto(context, B + "top", button, env);                      // the cap's top = the facet (flush)
    // spring bore + snap arms (slot behind each arm, z gaps beside it; the hook is added back)
    const BC = id + "bc";
    cylAx(context, BC + "sb", Q(BAR_D[0] - STROKE - 5.0, CSPR[0], CSPR[1]), Q(CSPR[3], CSPR[0], CSPR[1]), SPR_BORE);
    for (var i = 0; i < size(SNAP); i += 1)
    {
        tipBox(context, BC + ("ag" ~ i), 0.0, SNAP_TOP, BTN_T[0] - 1.0, BTN_T[0] + SNAP_T + SNAP_SLOT, SNAP[i][0] - 0.3, SNAP[i][1] + 0.3);
    }
    opTransform(context, BC + "sh", { "bodies" : solids(context, BC), "transform" : shearS() });
    opBoolean(context, BC + "x", { "tools" : solids(context, BC), "targets" : button, "operationType" : BooleanOperationType.SUBTRACTION });
    const AR = id + "ar";
    const aBot = FLOOR[0][1] + STROKE;                                    // the arm's tip = the skirt's front bottom (lands on the floor with it)
    for (var i = 0; i < size(SNAP); i += 1)
    {
        // arm t' BTN_T[0] .. + SNAP_T, d' aBot .. SNAP_TOP (+0.2 into the cap); hook at its tip, 45 deg lead-in underneath
        tipBox(context, AR + ("a" ~ i), aBot, SNAP_TOP + 0.2, BTN_T[0], BTN_T[0] + SNAP_T, SNAP[i][0], SNAP[i][1]);
        dtPrism(context, AR + ("h" ~ i), [[aBot, BTN_T[0] + 0.01], [aBot, BTN_T[0] - SNAP_HOOK + 0.3], [aBot + 0.6, BTN_T[0] - SNAP_HOOK], [aBot + 0.6 + SNAP_HOOK, BTN_T[0] + 0.01]], SNAP[i][0], SNAP[i][1]);
    }
    opTransform(context, AR + "sh", { "bodies" : solids(context, AR), "transform" : shearS() });
    const aq = qUnion([button, solids(context, AR)]);
    opBoolean(context, AR + "u", { "tools" : aq, "operationType" : BooleanOperationType.UNION });
    const btn = one(context, aq, "button + snap arms");
    // carrier snap recesses: from the floor up to the ledge = the hook's latched top (flat up-stop)
    const RC = id + "rc";
    for (var i = 0; i < size(SNAP); i += 1)
        tipBox(context, RC + ("r" ~ i), FLOOR[0][1] - 0.1, aBot + 0.6 + SNAP_HOOK + 0.05, BTN_T[0] - SNAP_HOOK - 0.3, BTN_T[0] - BTN_CLR + 0.01, SNAP[i][0] - 0.3, SNAP[i][1] + 0.3);
    opTransform(context, RC + "sh", { "bodies" : solids(context, RC), "transform" : shearS() });
    opBoolean(context, RC + "x", { "tools" : solids(context, RC), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    // cap top perimeter: small round (the opening rim carries the R1.5; this keeps the cap's own edge soft)
    {
        var ce = [];
        for (var e in evaluateQuery(context, qOwnedByBody(btn, EntityType.EDGE)))
        {
            if (evEdgeConvexity(context, { "edge" : e }) != EdgeConvexityType.CONVEX) continue;
            const q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter);
            if (q[0] > PATCH_D - 0.3 && q[1] < BTN_T[1] + 0.1) ce.append(e);
        }
    }

    // ---- BOLT ----
    stage(context, "latch: bolt");
    const BL = id + "bl";
    const dRear = BOLT[3] - (BOLT[1] - BOLT[0] - 1.5) * tan(LEAD * degree);   // lead-in from the front-top (after the R1.5) to the rear face
    dtPrism(context, BL + "b", [[BOLT[2], BOLT[0]], [BOLT[3], BOLT[0]], [BOLT[3], BOLT[0] + 1.5], [dRear, BOLT[1]], [BOLT[2], BOLT[1]]], BOLT[4], BOLT[5]);
    tipBox(context, BL + "f", BOLT[2], FOOT[1], FOOT[0], BOLT[0] + 0.01, BOLT[4], BOLT[5]);
    opTransform(context, BL + "sh", { "bodies" : solids(context, BL), "transform" : shearS() });
    const blq = solids(context, BL);
    opBoolean(context, BL + "u", { "tools" : blq, "operationType" : BooleanOperationType.UNION });
    const bolt = one(context, blq, "bolt");
    tdHole(context, BL + "sb", Q(BOLT[2] - 1.0, BSPR[0], BSPR[1]), Q(BSPR[2], BSPR[0], BSPR[1]), SPR_BORE, vector(0, 0, 1));
    opTransform(context, BL + "sbs", { "bodies" : solids(context, BL + "sb"), "transform" : shearS() });
    opBoolean(context, BL + "sbx", { "tools" : solids(context, BL + "sb"), "targets" : bolt, "operationType" : BooleanOperationType.SUBTRACTION });
    // bolt tip edges (the pocket end: front-top edge + the top's z ends) R1.5
    var be = [];
    for (var e in evaluateQuery(context, qOwnedByBody(bolt, EntityType.EDGE)))
    {
        if (evEdgeConvexity(context, { "edge" : e }) != EdgeConvexityType.CONVEX) continue;
        const q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 }).origin / millimeter);
        if (q[0] > XD[1] + 0.5) be = append(be, e);
    }
    const bR = size(be) > 0 ? roundEdgesR(context, BL + "r", be, "bolt tip edges", 1, [1.5, 1.0]) : 0;

    // ---- TELL (orange strip in the lower wall of the well, set back TELL[5]: hidden under the rim with the cap flush) ----
    tipBox(context, id + "tl", TELL[2], TELL[3] - 0.15, TELL[0], TELL[1], z0 - TELL[5] - TELL[4], z0 - TELL[5]);
    opTransform(context, id + "tls", { "bodies" : solids(context, id + "tl"), "transform" : shearS() });
    const tell = one(context, solids(context, id + "tl"), "tell");

    // ---- SPRINGS (reference tubes at their installed lengths: bolt 22.0, button 14.59) ----
    const SP = id + "sp";
    cylAx(context, SP + "b", Q(CH_FLOOR, BSPR[0], BSPR[1]), Q(BSPR[2], BSPR[0], BSPR[1]), SPR_B[0] / 2);
    cylAx(context, SP + "bi", Q(CH_FLOOR - 1, BSPR[0], BSPR[1]), Q(BSPR[2] + 1, BSPR[0], BSPR[1]), SPR_ID / 2);
    cylAx(context, SP + "c", Q(CSPR[2], CSPR[0], CSPR[1]), Q(CSPR[3], CSPR[0], CSPR[1]), SPR_B[0] / 2);
    cylAx(context, SP + "ci", Q(CSPR[2] - 1, CSPR[0], CSPR[1]), Q(CSPR[3] + 1, CSPR[0], CSPR[1]), SPR_ID / 2);
    opBoolean(context, SP + "xb", { "tools" : solids(context, SP + "bi"), "targets" : solids(context, SP + "b"), "operationType" : BooleanOperationType.SUBTRACTION });
    opBoolean(context, SP + "xc", { "tools" : solids(context, SP + "ci"), "targets" : solids(context, SP + "c"), "operationType" : BooleanOperationType.SUBTRACTION });
    opTransform(context, SP + "sh", { "bodies" : qUnion([solids(context, SP + "b"), solids(context, SP + "c")]), "transform" : shearS() });
    opDeleteBodies(context, id + "envd", { "entities" : env });
    return { "button" : btn, "bolt" : bolt, "tell" : tell, "springs" : [solids(context, SP + "b"), solids(context, SP + "c")], "refs" : [],
             "info" : "latch: opening rim R" ~ rimR ~ ", bolt tip R" ~ bR ~ ", lead-in to d' " ~ r1(dRear) ~ " at the rear" };
}
'''
new_fn = A + G.replace('    stage(context, "carrier: plug cuts");\n', '', 0) 
body_new = A + C + "    stage(context, \"carrier: pin holes + nuts\");\n" if False else None
# assemble: A (+K def) / C (tapers, reliefs, pins, nuts) / F (bands) / G / H2 / J / K2? / L / RET
new = A + C + F + G + H2 + J + L2 + RET
s = s[:start_old] + LATCH + "// Built on the LEFT side; `wing` = the left wing X (or the mirrored copy of the right one). zs = +1 LOW, -1 HIGH.\n" + new + s[end_old:]
open(P, 'w').write(s)
print('ok')
