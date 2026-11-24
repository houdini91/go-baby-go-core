# lane 14: SCRATCH-only experiment build for the HI carrier nose rounds (D1). Adds variable hooks to buildCarrierX's collar
# nose sections and round radii, plus a feature 'L14 nose experiment' that builds the HI carriers (left) for each variant and
# reports the warnings in RPT part names. usage: python3 l14/patch_exp.py <in.fs> <out.fs>
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
NOSE = '--nose' in sys.argv          # defaults = the lane-14 nose fix (V8) instead of the as-built nose
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)
NVDEF = ('''    var NV = { "t0" : -42.4, "d0" : 2.5, "r0" : 2.5, "t1" : -41.0, "d1" : 3.0, "z0" : 227.0, "z1" : 255.0 };''' if NOSE else
         '''    var NV = { "t0" : -42.4, "d0" : 4.2, "r0" : 2.0, "t1" : -41.0, "d1" : 3.0, "z0" : 229.0, "z1" : 253.0 };''')
rep('''    const cl = [[-42.4, 4.2, fx(-42.4) + 3.0, 229.0, 253.0, 2.0], [-41.0, 3.0, fx(-41.0) + 3.0, 224.0, 258.0, 3.0],''',
NVDEF + '''
    try silent { NV = mergeMaps(NV, getVariable(context, "l14nose")); }
    const cl = [[NV.t0, NV.d0, fx(NV.t0) + 3.0, NV.z0, NV.z1, NV.r0], [NV.t1, NV.d1, fx(NV.t1) + 3.0, 224.0, 258.0, 3.0],''')
rep('''roundEdgesR(context, id + "ar", rootE, "arm root round", 1, [ROOT_R, 2.0, 1.5])''',
    '''roundEdgesR(context, id + "ar", rootE, "arm root round", 1, NV.rsRoot == undefined ? [ROOT_R, 2.0, 1.5] : NV.rsRoot)''')
rep('''roundEdgesR(context, id + "cr", ce, "collar round", 1, [3.0, 2.5, 2.0, 1.5])''',
    '''roundEdgesR(context, id + "cr", ce, "collar round", 1, NV.rsCol == undefined ? [3.0, 2.5, 2.0, 1.5] : NV.rsCol)''')
s += '''

// ======== lane 14 SCRATCH experiment (never in Feature Studio 1) ========
const L14V = [
    { "n" : "V0 as built" },
    { "n" : "V1 big radii", "rsRoot" : [ROOT_R, 2.0, 1.5, 3.0, 4.0, 5.0], "rsCol" : [3.0, 2.5, 2.0, 1.5, 4.0, 5.0] },
    { "n" : "V2 nose fwd -43.6", "t0" : -43.6, "t1" : -42.0 },
    { "n" : "V3 nose d0 2.5 r2.5", "d0" : 2.5, "r0" : 2.5 },
    { "n" : "V4 nose fwd -44.5 d0 3.0", "t0" : -44.5, "d0" : 3.0, "t1" : -42.4, "d1" : 2.5 },
    { "n" : "V8 LO", "d0" : 2.5, "r0" : 2.5, "z0" : 227.0, "z1" : 255.0, "zs" : 1 },
    { "n" : "V0 LO (as built)", "zs" : 1 },
    { "n" : "V7 cap -41.8 d0 2.5", "t0" : -41.8, "d0" : 2.5, "r0" : 2.5, "t1" : -40.5, "d1" : 2.5 },
    { "n" : "V8 V3 + z 227..255", "d0" : 2.5, "r0" : 2.5, "z0" : 227.0, "z1" : 255.0 },
    { "n" : "V9 V3 + cap -43.0", "t0" : -43.0, "d0" : 2.5, "r0" : 2.5 }];
annotation { "Feature Type Name" : "L14 nose experiment" }
export const l14NoseExp = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "variants (csv idx)" } definition.vs is string; annotation { "Name" : "right side" } definition.right is boolean; }
    {
        var rep = "";
        const s = definition.right ? -1 : 1;
        var vi = [];  for (var c in splitIntoCharacters(definition.vs)) if (c != ",") vi = append(vi, stringToNumber(c));  // single-digit indices
        var k = 0;
        for (var v in vi) for (var drop in DROPS)
        {
            k += 1;
            const sid = id + ("x" ~ k);
            setVariable(context, "gbgSkipped", "");
            setVariable(context, "l14nose", L14V[v]);
            var msg = "";
            try
            {
                var src = findWing(context, s);
                if (s < 0) { src = copyOf(context, sid + "wm", src); opTransform(context, sid + "wmx", { "bodies" : src, "transform" : mirX() }); }
                buildCarrierX(context, sid + "car", src, drop, L14V[v].zs == undefined ? -1 : L14V[v].zs, false);
                try silent { msg = getVariable(context, "gbgSkipped"); }
                if (msg == "") msg = "CLEAN";
            }
            catch (e) { msg = "FAILED at " ~ stageOf(context) ~ ": " ~ toString(e); }
            rep = rep ~ "[" ~ L14V[v].n ~ " drop " ~ drop ~ ": " ~ msg ~ "] ";
            try silent { opDeleteBodies(context, sid + "del", { "entities" : qCreatedBy(sid, EntityType.BODY) }); }
        }
        reportFeatureInfo(context, id, rep);
        reportParts(context, id, rep);
    }, { "vs" : "0", "right" : false });
'''
open(dst, 'w').write(s)
