# lane 14: F3 test coupon as a kit feature option (XCheck.COUPON): socket slice (the built wing cropped round the socket) +
# plug end (the LEFT LONG/LOW carrier cut back to the collar, with its button, tell sleeve, release shaft + arm, catch, rear
# key plug and the 3 springs) + a clearance ladder of 6 gauges (plug section at 0.25 / 0.35 / 0.45 per side; band flats at
# 0.10 / 0.15 / 0.25 per side), each engraved with its step. Everything is moved COUPON_SHIFT outboard of the chair.
# usage: python3 l14/patch_coupon.py <in.fs> <out.fs>
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)
rep('''    annotation { "Name" : "Carrier set, right: the 4 carriers S/L x LO/HI + carbon pins (builds only those)" } CAR_R }''',
    '''    annotation { "Name" : "Carrier set, right: the 4 carriers S/L x LO/HI + carbon pins (builds only those)" } CAR_R,
    annotation { "Name" : "Test coupon (F3): socket slice + plug end + clearance ladder (builds only those)" } COUPON }''')
rep('''        if (definition.checkSet != XCheck.OFF)
        {''', '''        if (definition.checkSet == XCheck.COUPON)
        {
            var rep = "";
            try { rep = buildCouponX(context, id + "cpn", definition.engrave); }
            catch (e)
            {
                const em = "Coupon failed at " ~ stageOf(context) ~ ": " ~ toString(e);
                setVariable(context, "gbgKitErr", em);
                reportFeatureWarning(context, id, em);
                return;
            }
            var msg = "";  try silent { msg = getVariable(context, "gbgSkipped"); }
            if (msg != "") reportFeatureWarning(context, id, "COUPON: " ~ msg ~ " |INFO| " ~ rep);
            else reportFeatureInfo(context, id, "COUPON: " ~ rep);
            return;
        }
        if (definition.checkSet != XCheck.OFF)
        {''')
anchor = '''// F8: every setting of one side'''
rep(anchor, '''// lane 14, F3: TEST COUPON. Socket slice = the left wing as built, cropped to the S box COUPON_W (the whole socket: mouth, throat,
// teeth, cam bosses, catch notch, pin holes); plug end = the LEFT LONG/LOW carrier as built, cropped to COUPON_P (the arm and
// tenon cut off at the collar's child side), with its own button, tell sleeve, release shaft + arm, catch, rear key plug and
// 3 springs (the same parts as the kit, so the click, the press force and the wobble are measured on the real geometry).
// Clearance ladder: 6 gauges 12 long (t'), sheared like the socket so they enter the real throat: P = the plug's section at a
// per-side clearance of 0.25 / 0.35 / 0.45 (the 0.35 one is the kit's XCLR); B = the throat bands' d' flats at 0.10 / 0.15
// / 0.25 per side (BAND13, the wobble's coupon variable). Each gauge is engraved on its front face with its step.
const COUPON_W = [-8.0, 30.0, -22.0, 16.0, 194.0, 316.0];
const COUPON_P = [0.5, 32.0, -46.0, 14.0, 196.0, 314.0];
const COUPON_SHIFT = [150.0, 0.0, 0.0];
const LADDER_P = [0.25, 0.35, 0.45];  const LADDER_B = [0.10, 0.15, 0.25];  const GAUGE_L = 12.0;
function buildCouponX(context is Context, id is Id, engr is boolean) returns string
{
    var out = "";
    const wing = findWing(context, 1);
    stage(context, "coupon: plug end (carrier L-L-LO)");
    const car = buildCarrierX(context, id + "car", wing, DROPS[1], 1, false);
    const drop = qUnion(concatenateArrays([car.screws, car.nuts, car.caps, car.carbon]));
    if (size(evaluateQuery(context, drop)) > 0) opDeleteBodies(context, id + "dx", { "entities" : drop });
    keepOnly(context, id + "pc", car.carrier, COUPON_P[0], COUPON_P[1], COUPON_P[2], COUPON_P[3], COUPON_P[4], COUPON_P[5], true);
    var plugEnd = undefined;  var bv = 0;  var crumbs = [];
    for (var b in evaluateQuery(context, qBodyType(qUnion([car.carrier, qCreatedBy(id + "car", EntityType.BODY)]), BodyType.SOLID)))
    {
        if (size(evaluateQuery(context, qIntersection([qUnion([b]), qUnion([car.button, car.sleeve, car.rod, car.arm, car.ctch, car.nose, qUnion(car.springs)])]))) > 0) continue;
        const v = evVolume(context, { "entities" : b }) / millimeter ^ 3;
        if (v > bv) { if (plugEnd != undefined) crumbs = append(crumbs, plugEnd); plugEnd = b; bv = v; } else if (v < 50) crumbs = append(crumbs, b);
    }
    if (plugEnd == undefined) throw regenError("coupon: the plug end was not found after the crop");
    if (size(crumbs) > 0) opDeleteBodies(context, id + "dcr", { "entities" : qUnion(crumbs) });
    out = out ~ "plug end " ~ r1(bv) ~ " mm3; ";
    stage(context, "coupon: socket slice");
    const sl = copyOf(context, id + "ws", wing);
    keepOnly(context, id + "wc", sl, COUPON_W[0], COUPON_W[1], COUPON_W[2], COUPON_W[3], COUPON_W[4], COUPON_W[5], true);
    var slice = undefined;  var sv = 0;  var sc = [];
    for (var b in evaluateQuery(context, qBodyType(qCreatedBy(id + "ws", EntityType.BODY), BodyType.SOLID)))
    {
        const v = evVolume(context, { "entities" : b }) / millimeter ^ 3;
        if (v > sv) { if (slice != undefined) sc = append(sc, slice); slice = b; sv = v; } else sc = append(sc, b);
    }
    if (slice == undefined) throw regenError("coupon: the socket slice is empty");
    if (size(sc) > 0) opDeleteBodies(context, id + "dsc", { "entities" : qUnion(sc) });
    out = out ~ "socket slice " ~ r1(sv) ~ " mm3; ";
    stage(context, "coupon: clearance ladder");
    var gauges = [];  var gnames = [];
    const t0 = -60.0;
    for (var k = 0; k < 6; k += 1)
    {
        const isP = k < 3;  const c = isP ? LADDER_P[k] : LADDER_B[k - 3];
        const w = isP ? (XD[1] - XD[0]) + 2 * (XCLR - c) : (BANDS13[0][3] - BANDS13[0][2]) - 2 * c;
        const h = (XZ[1] - XZ[0]) + 2 * (XCLR - (isP ? c : XCLR));
        const r = isP ? w / 2 : min(XA, w / 2 - 0.1);
        const ta = t0 - k * (GAUGE_L + 6.0);
        const gid = id + ("g" ~ k);
        const dc = isP ? (XD[0] + XD[1]) / 2 : (BANDS13[0][2] + BANDS13[0][3]) / 2;
        rrLoft(context, gid, [{ "c" : Q(dc, ta, XZC), "n" : dirT(), "w" : w, "h" : h, "r" : r, "x" : dirD() }, { "c" : Q(dc, ta + GAUGE_L, XZC), "n" : dirT(), "w" : w, "h" : h, "r" : r, "x" : dirD() }], false, false);
        const g = qUnion(evaluateQuery(context, solids(context, gid)));        // the gauge body itself (the engraving's tools are made under another id)
        const lbl = (isP ? "P" : "B") ~ toString(c);
        if (engr) engrave(context, gid + "e", g, Q(dc, ta, XZC), dirD(), -dirT(), lbl, 4.0, 0.4);
        opTransform(context, gid + "sh", { "bodies" : g, "transform" : shearS() });
        gauges = append(gauges, g);  gnames = append(gnames, "GBG-SP-CPN-G-" ~ lbl ~ "-r5c coupon gauge (" ~ (isP ? "plug clearance " : "band clearance ") ~ c ~ " per side)");
        out = out ~ lbl ~ " w " ~ r1(w) ~ "; ";
    }
    if (engr)
    {
        engrave(context, id + "ep", plugEnd, QS(XD[0], -12.0, 236.0), dirT(), -dirD(), "CPN-P r5c", 3.0, 0.4);
        engrave(context, id + "ew", slice, QS(11.0, -3.0, COUPON_W[4]), dirT(), vector(0, 0, -1), "CPN-W r5c", 4.0, 0.4);
    }
    name(context, plugEnd, "GBG-SP-CPN-P-r5c coupon plug end");
    name(context, slice, "GBG-SP-CPN-W-r5c coupon socket slice");
    name(context, car.button, "GBG-SP-BT-r5c button (coupon)");  name(context, car.sleeve, "GBG-SP-TS-r5c tell sleeve (orange) (coupon)");
    name(context, car.rod, "GBG-SP-RD-r5c release shaft (coupon)");  name(context, car.arm, "GBG-SP-RA-r5c release arm (coupon)");
    name(context, car.ctch, "GBG-SP-CT-r5c catch (coupon)");  name(context, car.nose, "GBG-SP-RK-r5c rear key plug (coupon)");
    const sp = ["catch", "return 1", "return 2"];
    for (var i = 0; i < 3; i += 1) name(context, car.springs[i], "GBG-SP-SP-r5c spring OD 6 x 0.6 x 16 (" ~ sp[i] ~ ", coupon, bought)");
    for (var k = 0; k < 6; k += 1) name(context, gauges[k], gnames[k]);
    paint(context, qUnion([car.button, car.sleeve]), color(1.0, 0.42, 0.16));
    paint(context, qUnion(concatenateArrays([[plugEnd, slice, car.rod, car.arm, car.ctch, car.nose], gauges])), color(0.70, 0.76, 0.84));
    const all = qUnion(concatenateArrays([[plugEnd, slice, car.button, car.sleeve, car.rod, car.arm, car.ctch, car.nose], car.springs, gauges]));
    opTransform(context, id + "mv", { "bodies" : all, "transform" : transform(vector(COUPON_SHIFT[0], COUPON_SHIFT[1], COUPON_SHIFT[2]) * millimeter) });
    return out ~ "moved +" ~ COUPON_SHIFT[0] ~ " in x";
}
''' + anchor)
open(dst, 'w').write(s)
