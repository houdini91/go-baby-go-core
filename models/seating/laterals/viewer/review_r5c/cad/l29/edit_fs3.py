# lane 29, FS edit 3 (after scratch build scr29b): (a) the jog as a smooth S-wave (cosine ramps JOG_RAMP each side, a fitted spline) on
# the button AND the carrier rib (constant BTN_CLR between them) -- the box step left 4 sharp rib corners at the facet (D1 re-check);
# (b) snap-arm root 17.5 -> 17.0 (the cap bridge over the low arm only took R1: thicker bridge; arm L 7.8, strain 1.23 %);
# (c) opening-rim pass 2 from d' 16.0 (the well's front wall meets the crease round at d' ~16.8: a 53 deg knife edge, 30.6 mm, sharp on
# ps1b, l29/latch_reach_ps1b.log 'kit on, pressed').
import sys
P = sys.argv[1]; s = open(P).read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit(f'expected {n} x {a[:80]!r}, found {s.count(a)}')
    s = s.replace(a, b)
rep("const JOG = 0.75;\n",
    "const JOG = 0.75;  const JOG_RAMP = 3.5;  const JOG_EPS = 0.05;   // lane 29: jog depth; cosine ramps each side of the arm's t' range (plan curvature R >= 3.3 > the R1.5 rounds); tool overrun\n"
    "// lane 29: jog depth at t' (0 outside, JOG over the arm's t' range SNAP[0]-0.3..SNAP[1]+0.3, cosine ramps JOG_RAMP each side), + e at both\n"
    "function jogD(t is number, e is number) returns number\n"
    "{\n"
    "    const a1 = SNAP[0] - 0.3;  const a2 = SNAP[1] + 0.3;  const a0 = a1 - JOG_RAMP;  const a3 = a2 + JOG_RAMP;\n"
    "    if (t <= a0 || t >= a3) return 0;\n"
    "    if (t >= a1 && t <= a2) return JOG + e;\n"
    "    const s = t < a1 ? (t - a0) / JOG_RAMP : (a3 - t) / JOG_RAMP;\n"
    "    return (JOG + e) * (1 - cos(s * PI * radian)) / 2;\n"
    "}\n"
    "// lane 29: prism of the region between the curve z = zc(t') (fitted spline through (t', zc) pairs) and the line z = zcl, extruded along d'\n"
    "// from d0 to d1 (Q frame, unsheared like tipBox)\n"
    "function tzCurvePrism(context is Context, id is Id, curve is array, zcl is number, d0 is number, d1 is number)\n"
    "{\n"
    "    const o = Q(d0, 0, 0);  const ex = normalize(Q(d0, 1, 0) - o);  const ez = vector(0, 0, 1);  const nn = normalize(cross(ex, ez));\n"
    "    const p2 = function(t, z) { const p = Q(d0, t, z) - o;  return vector(dot(p, ex), dot(p, ez)) * millimeter; };\n"
    "    const sk = newSketchOnPlane(context, id + \"sk\", { \"sketchPlane\" : plane(o * millimeter, nn, ex) });\n"
    "    var pts = [];  for (var c in curve) pts = append(pts, p2(c[0], c[1]));\n"
    "    const n = size(curve);\n"
    "    skFitSpline(sk, \"c\", { \"points\" : pts });\n"
    "    skLineSegment(sk, \"r\", { \"start\" : pts[n - 1], \"end\" : p2(curve[n - 1][0], zcl) });\n"
    "    skLineSegment(sk, \"k\", { \"start\" : p2(curve[n - 1][0], zcl), \"end\" : p2(curve[0][0], zcl) });\n"
    "    skLineSegment(sk, \"f\", { \"start\" : p2(curve[0][0], zcl), \"end\" : pts[0] });\n"
    "    skSolve(sk);\n"
    "    opExtrude(context, id + \"ex\", { \"entities\" : qSketchRegion(id + \"sk\"), \"direction\" : dirD() * (dot(dirD(), nn) >= 0 ? 1 : -1) * (dot(dirD(), nn) >= 0 ? 1 : 1), \"endBound\" : BoundingType.BLIND, \"endDepth\" : (d1 - d0) / abs(dot(dirD(), nn)) * millimeter });\n"
    "    opDeleteBodies(context, id + \"dsk\", { \"entities\" : qCreatedBy(id + \"sk\", EntityType.BODY) });\n"
    "}\n"
    "function jogCurve(zf is number, e is number) returns array\n"
    "{\n"
    "    var c = [];  const a0 = SNAP[0] - 0.3 - JOG_RAMP;  const a3 = SNAP[1] + 0.3 + JOG_RAMP;\n"
    "    for (var i = 0; i <= 24; i += 1) { const t = a0 + (a3 - a0) * i / 24;  c = append(c, [t, zf + e - jogD(t, e)]); }\n"
    "    return c;\n"
    "}\n")
# carrier rib: the curve z = z1 + e - jogD (face BTN_CLR off the button's jog face), closed at z1 + 0.3, d' -3..30, then cut by env
rep("""        tipBox(context, JR, -3.0, 30.0, SNAP[0] - 0.3 + BTN_CLR, SNAP[1] + 0.3 - BTN_CLR, z1 - JOG, z1 + 0.01);""",
    """        tzCurvePrism(context, JR, jogCurve(z1, JOG_EPS), z1 + 0.3, -3.0, 30.0);   // lane 29: smooth S-wave rib (fs29c); was a box""")
# button jog: the curve z = BTN_Z[1] + e - jogD, closed at BTN_Z[1] + 1.0, over the whole d' of the button
rep("""        if (k == 1) tipBox(context, BC + "jg", SNAP[2] - 0.5, 30.0, SNAP[0] - 0.3, SNAP[1] + 0.3, zo, BTN_Z[1] + 1.0);   // lane 29: the jog through the cap above the arm""",
    """        if (k == 1) tzCurvePrism(context, BC + "jg", jogCurve(BTN_Z[1], JOG_EPS), BTN_Z[1] + 1.0, -6.0, 30.0);   // lane 29: the jog (smooth S-wave) through the whole button above / beside the arm""")
# (b) arm root 17.5 -> 17.0
rep("const SNAP = [-24.6, -21.6, 17.5, 9.4, 1.0, 0.8, 0.75];", "const SNAP = [-24.6, -21.6, 17.0, 9.4, 1.0, 0.8, 0.75];   // lane 29: root d' 17.5 -> 17.0 (cap bridge over the arm 2.0 -> 2.5: the cap edge took only R1 there); L 7.8, strain 1.5 x 0.5 x 1.0 / 7.8^2 = 1.23 %")
# (c) rim pass 2 from d' 16.0
rep("""            if (!cv || !(q[0] > PATCH_D - 1.6 && q[1] > BTN_T[0] - 2.0 && q[1] < BOLT[0] && q[2] > z0 - 1.5 && q[2] < z1 + 1.5)) continue;""",
    """            if (!cv || !(q[0] > PATCH_D - 3.5 && q[1] > BTN_T[0] - 2.0 && q[1] < BOLT[0] && q[2] > z0 - 1.5 && q[2] < z1 + 1.5)) continue;   // lane 29: from d' 16.0 (the front wall's top edge lies on the crease round at d' ~16.8)""")
open(P, 'w').write(s); print('ok')
