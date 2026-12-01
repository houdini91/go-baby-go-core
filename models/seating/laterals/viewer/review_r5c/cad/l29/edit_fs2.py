# lane 29, FS edit 2: coupon additions (lane 26 coupon spec, item 4): latch clearance ladders (bolt/channel C, bolt/pocket K, web/rib W),
# a PTFE (mu / lube) button + bolt pair, a spring-rate fixture (base + post, cap, stop sleeves L 22 / L 13.4); every label engraved.
import sys
P = sys.argv[1]; s = open(P).read()
def rep(a, b):
    global s
    if s.count(a) != 1: raise SystemExit(f'expected 1 x {a[:70]!r}, found {s.count(a)}')
    s = s.replace(a, b)
rep("const LADDER_P = [0.25, 0.35, 0.45];  const LADDER_B = [0.10, 0.15, 0.25];  const GAUGE_L = 12.0;",
    "const LADDER_P = [0.25, 0.35, 0.45];  const LADDER_B = [0.10, 0.15, 0.25];  const GAUGE_L = 12.0;\n"
    "// lane 29 (lane 26 coupon spec): LATCH ladders, each a gauge tried in the coupon plug end / socket slice: C = the bolt's section in the\n"
    "// bolt CHANNEL (z and rear clearance c per side; kit CH_CLR 0.15), K = the bolt's top in the wing POCKET (front clearance c; kit\n"
    "// POCKET[0] 0.20), W = a web in a web SLOT (c per side; kit WEB_CLR 0.3). Spring-rate fixture: base + guide post, cap, stop sleeves\n"
    "// at the installed lengths (button 14.5 / bolt 21.4 rounded to the lane 26 test points L 22 and L 13.4).\n"
    "const LADDER_C = [0.10, 0.15, 0.20];  const LADDER_K = [0.15, 0.20, 0.30];  const LADDER_W = [0.2, 0.3, 0.4];  const SPR_STOPS = [22.0, 13.4];")
anchor = "    if (engr)\n    {\n        engrave(context, id + \"ep\", plugEnd,"
rep(anchor, '''    stage(context, "coupon: latch ladders (lane 29)");
    for (var k = 0; k < 9; k += 1)
    {
        const kind = k < 3 ? "C" : (k < 6 ? "K" : "W");  const c = kind == "C" ? LADDER_C[k] : (kind == "K" ? LADDER_K[k - 3] : LADDER_W[k - 6]);
        const ta = t0 - (6 + k) * (GAUGE_L + 6.0);
        const gid = id + ("lg" ~ k);
        var b = [];   // d0, d1, t0, t1, z0, z1 (S, unsheared Q build)
        if (kind == "C") b = [8.0, 18.0, ta, ta + (BOLT[1] - BOLT[0]) + (CH_CLR - c), BOLT[4] - (CH_CLR - c), BOLT[5] + (CH_CLR - c)];
        else if (kind == "K") b = [8.0, 18.0, ta, ta + (BOLT[1] - BOLT[0]) + (POCKET[0] - c), BOLT[4], BOLT[5]];
        else b = [8.0, 20.0, ta, ta + GAUGE_L, 240.0 - (2.0 + WEB_CLR - c), 240.0 + (2.0 + WEB_CLR - c)];
        tipBox(context, gid, b[0], b[1], b[2], b[3], b[4], b[5]);
        const g = qUnion(evaluateQuery(context, solids(context, gid)));
        const lbl = kind ~ toString(c);
        if (engr) engrave(context, gid + "e", g, Q((b[0] + b[1]) / 2, b[2], (b[4] + b[5]) / 2), kind == "W" ? dirD() : vector(0, 0, 1), -dirT(), lbl, kind == "W" ? 2.5 : 3.5, 0.4);
        opTransform(context, gid + "sh", { "bodies" : g, "transform" : shearS() });
        gauges = append(gauges, g);
        gnames = append(gnames, "GBG-SP-CPN-G-" ~ lbl ~ "-r5c coupon gauge (" ~ (kind == "C" ? "bolt channel clearance " : (kind == "K" ? "bolt pocket front clearance " : "web slot clearance ")) ~ c ~ (kind == "K" ? ")" : " per side)"));
        out = out ~ lbl ~ "; ";
    }
    // the mu / lube variant: a second button + bolt (the same parts) for the PTFE-lubricated run, engraved PTFE on the bolt's z-low face
    stage(context, "coupon: PTFE pair (lane 29)");
    opPattern(context, id + "pt", { "entities" : qUnion([car.button, car.bolt]), "transforms" : [transform(dirT() * -40.0 * millimeter)], "instanceNames" : ["p"] });
    var ptB = undefined;  var ptL = undefined;
    for (var b in evaluateQuery(context, qCreatedBy(id + "pt", EntityType.BODY)))
    {
        const bb = evBox3d(context, { "topology" : b });  const ext = (bb.maxCorner - bb.minCorner) / millimeter;
        if (ptB == undefined && evVolume(context, { "entities" : b }) > evVolume(context, { "entities" : car.bolt }) * 1.01) ptB = b; else ptL = b;
    }
    if (ptB == undefined || ptL == undefined) throw regenError("coupon: the PTFE pair copy was not found");
    if (engr) engrave(context, id + "pte", ptL, QS(BOLT[2] + 4.0, (BOLT[0] + BOLT[1]) / 2 - 40.0 * 1.0, BOLT[4]), dirT(), vector(0, 0, -1), "PTFE", 3.0, 0.3);
    // spring-rate fixture (world, beside the coupon; z up): base disk + guide post, pressing cap, 2 square stop sleeves
    stage(context, "coupon: spring fixture (lane 29)");
    const fc = QS(11.0, -150.0, 200.0);  const zb = fc[2];
    const SF = id + "sf";
    cylAx(context, SF + "b", vector(fc[0], fc[1], zb), vector(fc[0], fc[1], zb + 3.0), 13.0);
    cylAx(context, SF + "p", vector(fc[0], fc[1], zb + 2.9), vector(fc[0], fc[1], zb + 3.0 + 12.0), (SPR_ID - 0.6) / 2);
    opBoolean(context, SF + "bu", { "tools" : qUnion([solids(context, SF + "b"), solids(context, SF + "p")]), "operationType" : BooleanOperationType.UNION });
    const fBase = qUnion(evaluateQuery(context, solids(context, SF + "b")));
    cylAx(context, SF + "c", vector(fc[0] + 30.0, fc[1], zb), vector(fc[0] + 30.0, fc[1], zb + 4.0), 9.0);
    const fCap = qUnion(evaluateQuery(context, solids(context, SF + "c")));
    var fStops = [];
    for (var i = 0; i < size(SPR_STOPS); i += 1)
    {
        const xo = fc[0] + 55.0 + 18.0 * i;  const sid = SF + ("s" ~ i);
        fCuboid(context, sid, { "corner1" : vector(xo - 5.5, fc[1] - 5.5, zb) * millimeter, "corner2" : vector(xo + 5.5, fc[1] + 5.5, zb + SPR_STOPS[i]) * millimeter });
        cylAx(context, sid + "h", vector(xo, fc[1], zb - 1.0), vector(xo, fc[1], zb + SPR_STOPS[i] + 1.0), 3.6);
        opBoolean(context, sid + "x", { "tools" : solids(context, sid + "h"), "targets" : solids(context, sid), "operationType" : BooleanOperationType.SUBTRACTION });
        const st = qUnion(evaluateQuery(context, solids(context, sid)));
        if (engr) engrave(context, sid + "e", st, vector(xo, fc[1] - 5.5, zb + SPR_STOPS[i] / 2), vector(0, 0, 1), vector(0, -1, 0), "L" ~ SPR_STOPS[i], 2.5, 0.3);
        fStops = append(fStops, st);
    }
    if (engr) engrave(context, SF + "be", fBase, vector(fc[0], fc[1] - 9.0, zb), vector(1, 0, 0), vector(0, 0, -1), "k .070-.095", 3.0, 0.3);
    if (engr)
    {
        engrave(context, id + "ep", plugEnd,''')
rep('''    for (var k = 0; k < 6; k += 1) name(context, gauges[k], gnames[k]);''',
    '''    for (var k = 0; k < size(gauges); k += 1) name(context, gauges[k], gnames[k]);
    name(context, ptB, "GBG-SP-BT-r5c button (coupon, PTFE)");  name(context, ptL, "GBG-SP-BL-r5c bolt (coupon, PTFE)");
    name(context, fBase, "GBG-SP-CPN-SF-B-r5c spring fixture base + post");  name(context, fCap, "GBG-SP-CPN-SF-C-r5c spring fixture cap");
    for (var i = 0; i < size(fStops); i += 1) name(context, fStops[i], "GBG-SP-CPN-SF-L" ~ SPR_STOPS[i] ~ "-r5c spring fixture stop sleeve L " ~ SPR_STOPS[i]);''')
rep('''    paint(context, qUnion(concatenateArrays([[plugEnd, slice, car.button, car.bolt], gauges])), color(0.70, 0.76, 0.84));
    const all = qUnion(concatenateArrays([[plugEnd, slice, car.button, car.bolt, car.tell], car.springs, gauges]));''',
    '''    paint(context, qUnion(concatenateArrays([[plugEnd, slice, car.button, car.bolt, ptB, ptL, fBase, fCap], gauges, fStops])), color(0.70, 0.76, 0.84));
    const all = qUnion(concatenateArrays([[plugEnd, slice, car.button, car.bolt, car.tell, ptB, ptL, fBase, fCap], car.springs, gauges, fStops]));''')
open(P, 'w').write(s); print('ok')
