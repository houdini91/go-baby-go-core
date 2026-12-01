import sys
import os; P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'featurescript', 'gbg_sidepad_r5c.fs')
s = open(P).read()
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit(f'expected {cnt} x, found {n}: {old[:100]!r}')
    s = s.replace(old, new)
LAT = "car.button, car.bolt, car.tell"
rep('''        "button" : "GBG-SP-BT-r5c button", "sleeve" : "GBG-SP-TS-r5c tell sleeve (orange)",
        "rod" : "GBG-SP-RD-r5c release shaft", "arm" : "GBG-SP-RA-r5c release arm", "ctch" : "GBG-SP-CT-r5c catch", "nose" : "GBG-SP-RK-r5c rear key plug",''',
    '''        "button" : "GBG-SP-BT-r5c button", "bolt" : "GBG-SP-BL-r5c bolt", "tell" : "GBG-SP-TS-r5c tell strip (orange)",''')
rep('''        // lane 14 (F1): the catch, on its child-side face (d' CATCH[0], leaned with the blade), text along the lean
        const ez = normalize(dirD() * LD + dirT() * LT + vector(0, 0, 1));
        jobs = append(jobs, [car.ctch, QS(CATCH[0], (CATCH[2] + CATCH[3]) / 2, 224.0), ez, normalize(cross(ez, dirT())), "CT r5c", 2.5]);
''', '')
rep("var all = [car.carrier, car.button, car.sleeve, car.rod, car.arm, car.ctch, car.nose, dp, pad, ring];", "var all = [car.carrier, " + LAT + ", dp, pad, ring];")
rep('''    for (var k in ["carrier", "button", "sleeve", "rod", "arm", "ctch", "nose", "depth", "pad", "ring"]) name(context, r[k], r.names[k]);
    // review appearances: button + tell sleeve orange, printed kit parts light blue-grey, bought hardware steel grey
    paint(context, qUnion([r.button, r.sleeve]), color(1.0, 0.42, 0.16));
    paint(context, qUnion([r.carrier, r.rod, r.arm, r.ctch, r.nose, r.depth, r.pad, r.ring, qUnion(r.caps)]), color(0.70, 0.76, 0.84));
    const sp = ["catch", "return 1", "return 2"];
    for (var i = 0; i < 3; i += 1) { name(context, r.springs[i], "GBG-SP-SP-r5c spring OD 6 x 0.6 x 16 (" ~ sp[i] ~ ", reference, bought)"); paint(context, r.springs[i], color(0.6, 0.62, 0.65)); }''',
'''    for (var k in ["carrier", "button", "bolt", "tell", "depth", "pad", "ring"]) name(context, r[k], r.names[k]);
    // review appearances (lane 27): the tell orange; the button in chair colour with the printed kit parts (light blue-grey); bought
    // hardware steel grey
    paint(context, r.tell, color(1.0, 0.42, 0.16));
    paint(context, qUnion([r.carrier, r.button, r.bolt, r.depth, r.pad, r.ring, qUnion(r.caps)]), color(0.70, 0.76, 0.84));
    nameSprings(context, r.springs, "reference, bought");''')
rep('''// lane 13: the carrier set of one side:''', '''// lane 27: the ONE spring type, 2 per carrier (bolt, button)
function nameSprings(context is Context, sp is array, what is string)
{
    const nm = ["bolt", "button"];
    for (var i = 0; i < size(sp); i += 1) { name(context, sp[i], "GBG-SP-SP-r5c spring MW OD 6 x 0.35 x 45 (" ~ nm[i] ~ ", " ~ what ~ ")"); paint(context, sp[i], color(0.6, 0.62, 0.65)); }
}
// lane 13: the carrier set of one side:''')
rep('''opDeleteBodies(context, sid + "dx", { "entities" : qUnion(concatenateArrays([[car.button, car.sleeve, car.rod, car.arm, car.ctch, car.nose], car.springs, car.screws, car.nuts, car.caps])) });''',
    '''opDeleteBodies(context, sid + "dx", { "entities" : qUnion(concatenateArrays([[''' + LAT + '''], car.springs, car.screws, car.nuts, car.caps])) });''')
rep('''opDeleteBodies(context, cid + "dx", { "entities" : qUnion(concatenateArrays([[car.button, car.sleeve, car.rod, car.arm, car.ctch, car.nose], car.springs, car.screws, car.nuts, car.caps])) });''',
    '''opDeleteBodies(context, cid + "dx", { "entities" : qUnion(concatenateArrays([[''' + LAT + '''], car.springs, car.screws, car.nuts, car.caps])) });''')
rep('''qUnion([car.button, car.sleeve, car.rod, car.arm, car.ctch, car.nose, qUnion(car.springs)])''', '''qUnion([''' + LAT + ''', qUnion(car.springs)])''')
rep('''    name(context, car.button, "GBG-SP-BT-r5c button (coupon)");  name(context, car.sleeve, "GBG-SP-TS-r5c tell sleeve (orange) (coupon)");
    name(context, car.rod, "GBG-SP-RD-r5c release shaft (coupon)");  name(context, car.arm, "GBG-SP-RA-r5c release arm (coupon)");
    name(context, car.ctch, "GBG-SP-CT-r5c catch (coupon)");  name(context, car.nose, "GBG-SP-RK-r5c rear key plug (coupon)");
    const sp = ["catch", "return 1", "return 2"];
    for (var i = 0; i < 3; i += 1) name(context, car.springs[i], "GBG-SP-SP-r5c spring OD 6 x 0.6 x 16 (" ~ sp[i] ~ ", coupon, bought)");''',
'''    name(context, car.button, "GBG-SP-BT-r5c button (coupon)");  name(context, car.bolt, "GBG-SP-BL-r5c bolt (coupon)");
    name(context, car.tell, "GBG-SP-TS-r5c tell strip (orange) (coupon)");
    nameSprings(context, car.springs, "coupon, bought");''')
rep('''    paint(context, qUnion([car.button, car.sleeve]), color(1.0, 0.42, 0.16));
    paint(context, qUnion(concatenateArrays([[plugEnd, slice, car.rod, car.arm, car.ctch, car.nose], gauges])), color(0.70, 0.76, 0.84));
    const all = qUnion(concatenateArrays([[plugEnd, slice, car.button, car.sleeve, car.rod, car.arm, car.ctch, car.nose], car.springs, gauges]));''',
'''    paint(context, car.tell, color(1.0, 0.42, 0.16));
    paint(context, qUnion(concatenateArrays([[plugEnd, slice, car.button, car.bolt], gauges])), color(0.70, 0.76, 0.84));
    const all = qUnion(concatenateArrays([[plugEnd, slice, ''' + LAT + '''], car.springs, gauges]));''')
# coupon text
rep('''// teeth, cam bosses, catch notch, pin holes); plug end = the LEFT LONG/LOW carrier as built, cropped to COUPON_P (the arm and
// tenon cut off at the collar's child side), with its own button, tell sleeve, release shaft + arm, catch, rear key plug and
// 3 springs (the same parts as the kit, so the click, the press force and the wobble are measured on the real geometry).''',
'''// bolt pocket, pin holes); plug end = the LEFT LONG/LOW carrier as built, cropped to COUPON_P (the arm and tenon cut off at the
// collar's child side), with its own button, bolt, tell strip and 2 springs (lane 27: the same parts as the kit, so the click, the
// press force, the return, the insertion and the wobble are measured on the real geometry).''')
# arm-rest poses: the straight push (lane 27)
rep('''    for (var sh = 60.0; sh > S_CAM + 0.01; sh -= 12.0) out = append(out, [PHI0, sh]);
    for (var k = 0; k <= 6; k += 1) out = append(out, [PHI0 + (PHI_ROT - PHI0) * k / 6, S_CAM * (1 - k / 6)]);
    for (var k = 1; k <= 9; k += 1) out = append(out, [PHI_ROT * (1 - k / 9), 0.0]);''',
'''    for (var sh = 60.0; sh > 0.01; sh -= 6.0) out = append(out, [0.0, sh]);      // lane 27: straight push, no turn
    for (var sh in [4.0, 2.0, 0.0]) out = append(out, [0.0, sh]);''')
rep('''            if (i >= 5) { if (mx >= 12 && d[i] < 12) c12 = true;  if (mx >= 5 && d[i] < 5) c5 = true; }   // the turn starts at pose 5 (end of the straight push)''',
    '''            if (mx >= 12 && d[i] < 12) c12 = true;  if (mx >= 5 && d[i] < 5) c5 = true;   // lane 27: the whole straight push''')
rep('''        var push = 1e9;  for (var i = 0; i < 5; i += 1) push = min(push, d[i]);''', '''        var push = mn;''')
rep('''// x depth D0-D3 x tilt 0/+-8/+-15 x pad screw up/low (foam 20 + cover). The arm rest is copied once per pose with the INVERSE
// pose (the kit stays put), so each body is measured with evDistance against ARP pose copies. Poses: straight push sh 60..12 at
// PHI0, push + rotate to (PHI_ROT, 0), pure rotation to 0 (1 deg steps).''', '''// x depth D0-D3 x tilt 0/+-8/+-15 x pad screw up/low (foam 20 + cover). The arm rest is copied once per pose with the INVERSE
// pose (the kit stays put), so each body is measured with evDistance against ARP pose copies. Poses (lane 27): the straight push
// sh 60 -> 0 along the plug axis (no turn).''')
rep('''            const kit = concatenateArrays([[r.carrier, r.button, r.sleeve, r.rod, r.ctch, r.depth, r.pad, r.ring, r.foam, r.cover], r.springs, r.screws]);
            const names = ["carrier", "button", "sleeve", "rod", "ctch", "depth", "pad", "ring", "foam", "cover", "spring c", "spring r1", "spring r2", "screw 1", "screw 2"];''',
'''            const kit = concatenateArrays([[r.carrier, r.button, r.bolt, r.tell, r.depth, r.pad, r.ring, r.foam, r.cover], r.springs, r.screws]);
            const names = ["carrier", "button", "bolt", "tell", "depth", "pad", "ring", "foam", "cover", "spring bolt", "spring button", "screw 1", "screw 2"];''')
rep('''opTransform(context, sid + "press", { "bodies" : r.button, "transform" : transform(vector(-s, 0, 0) * TRAVEL * millimeter) });''',
    '''opTransform(context, sid + "press", { "bodies" : r.button, "transform" : transform(vector(-s * dirD()[0], -dirD()[1], 0) * STROKE * millimeter) });   // lane 27: the button presses along -d' (sheared: z part ~0)''')
rep('''kitAudit(context, [r.carrier, r.button, r.sleeve, r.rod, r.arm, r.ctch, r.nose, r.depth, r.pad, r.ring, r.caps[0], r.caps[1]],
                        [S ~ "car", S ~ "btn", S ~ "slv", S ~ "shaft", S ~ "rarm", S ~ "catch", S ~ "key", S ~ "depth", S ~ "pad", S ~ "ring", S ~ "cap222", S ~ "cap266"])''',
    '''kitAudit(context, [r.carrier, r.button, r.bolt, r.tell, r.depth, r.pad, r.ring, r.caps[0], r.caps[1]],
                        [S ~ "car", S ~ "btn", S ~ "bolt", S ~ "tell", S ~ "depth", S ~ "pad", S ~ "ring", S ~ "cap222", S ~ "cap266"])''')
rep('''"Round 5c kit for mount X: carrier (plug + collar + pod + r5b arm + tenon), r5b button + tell sleeve, rod, catch, springs, stati''',
    '''"Round 5c kit for mount X (Concept A, straight push): carrier (prismatic plug + collar with the button facet + r5b arm + tenon), bolt, button, tell strip, 2 springs, stati''')
rep('''"Round 5c mount X: closed exhaust socket in the wing's leading edge (bulge, swept socket, side teeth, cam bosses, catch notch, rolled lip). Replaces the r5 wing feature."''',
    '''"Round 5c mount X: closed exhaust socket in the wing's leading edge (bulge, socket, rolled lip, bolt pocket in the grown parent-side bulge). Replaces the r5 wing feature."''')
open(P, 'w').write(s); print('ok')
