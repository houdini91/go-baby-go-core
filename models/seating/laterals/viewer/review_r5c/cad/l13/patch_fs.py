# lane 13: apply the lane-13 edits to the FeatureScript (lip ring 13 = offset/thicken of the mouth faces; d' bearing bands).
# usage: python3 l13/patch_fs.py <in.fs> <out.fs> [--no-ring]
import sys
src, dst = sys.argv[1], sys.argv[2]; RING = '--no-ring' not in sys.argv
s = open(src).read()
def rep(old, new, count=1):
    global s
    assert s.count(old) >= 1, old[:80]
    s = s.replace(old, new, count)
# ---- bands ----
rep('const NOSE_G = 0.15;', '''const BAND13 = 0.15;  const RAMP13 = 1.5;                                  // lane 13: bearing-band clearance per side (COUPON VARIABLE, F3 ladder) and end ramp
const BANDS13 = [[-11.0, -6.5, 2.246, 19.791, 4.6, 17.0], [2.0, 6.0, 3.20, 18.75, 4.6, 17.0]];   // t0, t1, -d' wall ref, +d' wall ref (face = ref -/+ BAND13), inner d' of the ramp (inside the plug)
const NOSE_G = 0.15;''')
rep('''    stage(context, "carrier: plug cuts");
    opTransform(context, id + "pks",''', '''    stage(context, "carrier: bearing bands (lane 13)");
    // lane 13: d' BEARING BANDS (lead decision 2): flat d' faces BAND13 off the socket wall's closest point (S, l13/bands13.py on
    // the 70b4c457 export), throat + back, ramped RAMP13 at the ends; built before the K cuts so the grooves / recesses / pockets
    // cut through them. Faces in d' only: a d' face rotating about the d' pitch axis stays in its plane (no new sweep overlap).
    {
        var bq = [plug];
        for (var bi = 0; bi < size(BANDS13); bi += 1)
        {
            const b = BANDS13[bi];
            for (var sdi = 0; sdi < 2; sdi += 1)
            {
                const sg = sdi == 0 ? -1 : 1;
                const face = sdi == 0 ? b[2] + BAND13 : b[3] - BAND13;
                const din = sdi == 0 ? b[4] : b[5];
                const tm = (b[0] + b[1]) / 2;  const zm = (XZ[0] + XZ[1]) / 2;  const hz = XZ[1] - XZ[0] - 2 * XA;
                const bid = id + ("bd" ~ bi ~ "_" ~ sdi);
                rrLoft(context, bid, [
                    { "c" : Q(din, tm, zm), "n" : dirD() * sg, "w" : b[1] - b[0] + 2 * RAMP13, "h" : hz + 2 * RAMP13, "r" : RAMP13 + 1.0, "x" : dirT() },
                    { "c" : Q(face, tm, zm), "n" : dirD() * sg, "w" : b[1] - b[0], "h" : hz, "r" : 1.0, "x" : dirT() }], false, false);
                bq = append(bq, solids(context, bid));
            }
        }
        opBoolean(context, id + "bdu", { "tools" : qUnion(bq), "operationType" : BooleanOperationType.UNION });
    }
    stage(context, "carrier: plug cuts");
    opTransform(context, id + "pks",''')
if RING:
    anchor = "// wing region around the mouth grown by g (collar / arm clearance)"
    fn = '''// lane 13: LIP RING by OFFSET + THICKEN of the wing's own mouth faces (no loft, no boolean with the wing): a copy of the wing is
// cropped to the mouth box (S: d' LR13[0..1], t' LR13[2..3], z LR13[4..5]); its faces that came from the wing (not the crop
// planes) are offset LR13[6] off the wing and thickened LR13[7] away from it. Returns the solid(s) (WORLD).
const LR13 = [-3.0, 25.0, -18.0, -9.3, 203.0, 307.0, 0.375, 2.5];
function lipRing13(context is Context, id is Id, wing is Query) returns Query
{
    const cp = copyOf(context, id + "cp", wing);
    keepOnly(context, id + "k", cp, LR13[0], LR13[1], LR13[2], LR13[3], LR13[4], LR13[5], true);
    const wf = qSubtraction(qOwnedByBody(cp, EntityType.FACE), qCreatedBy(id + "k" + "trim", EntityType.FACE));
    const nf = size(evaluateQuery(context, wf));
    if (nf == 0) throw regenError("lip ring 13: no wing faces in the mouth box");
    var made = qNothing();  var sgn = 0;  var log = "";
    // route A: extract with offset, thicken away from the wing; route B: thicken the faces themselves twice (gap layer
    // LR13[6], full LR13[6] + LR13[7]) and subtract the gap layer. Each route with both normal signs.
    for (var route in ["A", "B"])
    for (var s in [1, -1])
    {
        if (sgn != 0) continue;
        const sid = id + (route ~ (s > 0 ? "p" : "n"));
        var step = "start";
        try
        {
            var th = qNothing();
            if (route == "A")
            {
                step = "extract";
                opExtractSurface(context, sid + "x", { "faces" : wf, "offset" : s * LR13[6] * millimeter });
                const sh = qCreatedBy(sid + "x", EntityType.BODY);
                step = "thicken";
                opThicken(context, sid + "t", { "entities" : sh, "thickness1" : (s > 0 ? LR13[7] : 0) * millimeter, "thickness2" : (s > 0 ? 0 : LR13[7]) * millimeter });
                opDeleteBodies(context, sid + "dx", { "entities" : sh });
                th = solids(context, sid + "t");
            }
            else
            {
                step = "thicken full";
                const T = LR13[6] + LR13[7];
                opThicken(context, sid + "t", { "entities" : wf, "thickness1" : (s > 0 ? T : 0) * millimeter, "thickness2" : (s > 0 ? 0 : T) * millimeter });
                step = "thicken gap";
                opThicken(context, sid + "g", { "entities" : wf, "thickness1" : (s > 0 ? LR13[6] : 0) * millimeter, "thickness2" : (s > 0 ? 0 : LR13[6]) * millimeter });
                step = "subtract gap";
                opBoolean(context, sid + "s", { "tools" : solids(context, sid + "g"), "targets" : solids(context, sid + "t"), "operationType" : BooleanOperationType.SUBTRACTION });
                th = solids(context, sid + "t");
            }
            step = "distance";
            const dist = evDistance(context, { "side0" : th, "side1" : wing }).distance / millimeter;
            log = log ~ route ~ s ~ ": dist " ~ roundToPrecision(dist, 3) ~ "; ";
            if (dist > 0.3) { made = th;  sgn = s; }
            else opDeleteBodies(context, sid + "dt", { "entities" : th });
        }
        catch (e)
        {
            log = log ~ route ~ s ~ " failed at " ~ step ~ ": " ~ toString(e) ~ "; ";
            try silent { opDeleteBodies(context, sid + "dd", { "entities" : qUnion([qCreatedBy(sid + "x", EntityType.BODY), qCreatedBy(sid + "t", EntityType.BODY), qCreatedBy(sid + "g", EntityType.BODY)]) }); }
        }
    }
    opDeleteBodies(context, id + "dcp", { "entities" : cp });
    if (sgn == 0) throw regenError("lip ring 13 (" ~ nf ~ " faces): " ~ log);
    setVariable(context, "gbgRing13", "faces " ~ nf ~ ", " ~ log);
    return made;
}
'''
    rep(anchor, fn + anchor)
    rep('''        ring = lipRing(context, id + "lr");
        ringStep = "shear";
        opTransform(context, id + "lrs", { "bodies" : ring, "transform" : shearS() });
        ringStep = "clip to the collar outline";''', '''        ring = lipRing13(context, id + "lr", wing);   // lane 13: offset + thicken of the mouth faces (world; no shear needed)
        ringStep = "clip to the collar outline";''')
    rep('''        ringStep = "done";''', '''        ringStep = "trial union with the collar";
        {
            const tc = copyOf(context, id + "lrtc", qUnion([solids(context, id + "col"), ring]));
            opBoolean(context, id + "lrtu", { "tools" : tc, "operationType" : BooleanOperationType.UNION });
            opDeleteBodies(context, id + "lrtd", { "entities" : qCreatedBy(id + "lrtc", EntityType.BODY) });
        }
        ringStep = "done";''')
    rep('''qUnion([qCreatedBy(id + "lr", EntityType.BODY), qCreatedBy(id + "lrc", EntityType.BODY), qCreatedBy(id + "lrx", EntityType.BODY)])''', '''qUnion([qCreatedBy(id + "lr", EntityType.BODY), qCreatedBy(id + "lrc", EntityType.BODY), qCreatedBy(id + "lrx", EntityType.BODY), qCreatedBy(id + "lrtc", EntityType.BODY)])''')
exec(open(__file__.replace('patch_fs.py', 'patch_carrierset.py')).read())
if not RING:
    # lane 13: the lip ring is a DEVIATION (two bounded tries failed, see PROGRESS): remove lane 12's lofted ring (its data, its
    # function and its always-failing guarded call) so the kit builds without that warning; the collar keeps the old rear plane.
    L = s.split('\n')
    i0 = next(i for i, l in enumerate(L) if l.startswith("// lane 12: LIP RING profiles"))
    L = L[:i0] + L[i0 + 4:]
    a = next(i for i, l in enumerate(L) if l.startswith("const LIPRING = ["))
    b = next(i for i, l in enumerate(L) if l.startswith("// wing region around the mouth grown by g"))
    L = L[:a] + L[b:]
    s = '\n'.join(L)
    a = s.index('    stage(context, "carrier: lip ring (lane 12)");'); b = s.index('    stage(context, "carrier: arm");')
    s = s[:a] + """    // lane 13: NO lip ring (DEVIATION: lane 12's lofts and lane 13's offset/thicken of the mouth faces both fail in Onshape; see
    // PROGRESS session 14). The collar keeps the rear plane COL_REAR_NORING (>= 0.25 to the wing front).
    var ring = qNothing();
""" + s[b:]
open(dst, 'w').write(s); print('wrote', dst, len(s))
