FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
//@cm-import cm_geom

// ================================================================================================================
// cm_spool: SPOOL (GBG-CM-SPL), clamps the car seat skin from below; the runner's M6 spool bolt goes into its hidden nut.
// Round 13 (d13 spool13_sdf): kit8 spool (Ø40 boss for the Ø41 hole saw, 45 deg self-centring root cone, 60 x 60 plate under
// the skin) + the PILL KEY back on the boss top (SOCKET dims, no clearance, click bumps 0.4 proud of the drafted flank, D-cm-056), and the M6 bore + hidden nut
// pocket along the RUNNER bore axis (chair-vertical): at 15/30 deg it leans by the tilt, the plate shifts to keep the nut
// inside it. Local frame = car frame at the spool: plate bed face z 0 (PRINTS PLATE-DOWN), boss axis +z, boss top (the hard
// stop under the runner) at z = SPOOL_PLATE[1] + bossH.
// ================================================================================================================

export function spoolTop(bossH is number) returns number { return SPOOL_PLATE[1] + bossH; }
// the runner bore axis in the spool frame (spoolPlace turns the spool by the tilt about x)
export function spoolAxis(tilt is number) returns Vector { return vector(0, sinD(tilt), cosD(tilt)); }

// hex pocket outline (flats facing +-v, across flats af, corners on +-u), centred at (u0, v0)
export function hexPts(u0 is number, v0 is number, af is number) returns array
{
    const h = af / 2;  const e = af * HEX_R_PER_AF;
    return [pt(u0 + e, v0, 0, 0), pt(u0 + e / 2, v0 + h, 0, 0), pt(u0 - e / 2, v0 + h, 0, 0),
            pt(u0 - e, v0, 0, 0), pt(u0 - e / 2, v0 - h, 0, 0), pt(u0 + e / 2, v0 - h, 0, 0)];
}

// the pill key on the boss top (kit8 pill_key, long axis x): drafted stadium SOCKET[0] x SOCKET[1] (draft from SOCKET[5] below
// the boss top, like the socket: the clearance is SOCKET[3] per side at every height), top edges SPOOL_KEY[0], a click bump
// (radius SPOOL_KEY[1], centre SPOOL_KEY[2] inside the DRAFTED flank: SPOOL_KEY[1] - SPOOL_KEY[2] proud) on each long flank at half height
export function spoolKey(context is Context, id is Id, top is number) returns Query
{
    const a = (SOCKET[0] - SOCKET[1]) / 2;  const H = SOCKET[2];
    const w0 = SOCKET[1] / 2 - (SOCKET[5] - OVR) * tanD(SOCKET[4]);
    const w1 = SOCKET[1] / 2 - (SOCKET[5] + H) * tanD(SOCKET[4]);
    var key = polyLoft(context, id + "k", vector(0, 0, top - OVR), rectPts(-a - w0, -w0, a + w0, w0, w0), vector(0, 0, top + H), rectPts(-a - w1, -w1, a + w1, w1, w1), vector(1, 0, 0), vector(0, 1, 0));
    roundTry(context, id + "kr", edgesOf(faceOn(context, key, vector(0, 0, top + H), vector(0, 0, 1))), [SPOOL_KEY[0], R_MIN], "spool key top edges");
    const yh = SOCKET[1] / 2 - (SOCKET[5] + H / 2) * tanD(SOCKET[4]);   // the DRAFTED flank at half height (D-cm-056: bumps 0.4 proud)
    var bumps = [];
    for (var s in [-1, 1]) bumps = append(bumps, sphereW(context, id + ("bp" ~ (s + 1)), vector(0, s * (yh - SPOOL_KEY[2]), top + H / 2), SPOOL_KEY[1]));
    return unite(context, id + "ku", key, qUnion(bumps), "spool key + click bumps");
}

export function buildSpool(context is Context, id is Id, bossH is number, tilt is number) returns Query
{
    if (bossH <= SPOOL_BOSS[2]) guardFail(context, "spool: boss height " ~ bossH ~ " <= its root cone " ~ SPOOL_BOSS[2]);
    const top = spoolTop(bossH);
    const ax = spoolAxis(tilt);
    const pbot = vector(0, 0, top) - ax * (top / ax[2]);          // where the bore axis meets the plate underside (z 0)
    stage(context, "spool: plate");
    const ps = SPOOL_PLATE[0] / 2;  const tp = SPOOL_PLATE[1];  const yc = pbot[1] / 2;
    if (abs(pbot[1]) + SPOOL_NUT_AF * HEX_R_PER_AF > ps) guardFail(context, "spool " ~ tilt ~ ": the nut pocket leaves the plate (bore exit y " ~ r1(pbot[1]) ~ ")");
    const plate = polyPrism(context, id + "pl", vector(0, 0, 0), vector(1, 0, 0), vector(0, 1, 0), rectPts(-ps, yc - ps, ps, yc + ps, SPOOL_PLATE[2]), undefined, tp);
    roundTry(context, id + "pr", edgesOf(faceOn(context, plate, vector(0, 0, tp), vector(0, 0, 1))), [SPOOL_PLATE[3], R_MIN], "spool plate top edges");
    bedChamfer(context, id + "pc", edgesOf(faceOn(context, plate, vector(0, 0, 0), vector(0, 0, -1))), KIT_CHAMFER_DEG, "spool plate");
    stage(context, "spool: boss + key");
    const rb = SPOOL_BOSS[0] / 2 - SPOOL_BOSS[1];
    const boss = cylW(context, id + "bo", vector(0, 0, tp - OVR), vector(0, 0, top), rb);
    roundTry(context, id + "br", edgesOf(faceOn(context, boss, vector(0, 0, top), vector(0, 0, 1))), [SPOOL_BOSS[3], R_MIN], "spool boss top edge");
    const cone = coneW(context, id + "cn", vector(0, 0, tp), rb + SPOOL_BOSS[2], vector(0, 0, tp + SPOOL_BOSS[2]), rb);
    const s = unite(context, id + "u", plate, qUnion([boss, cone, spoolKey(context, id + "ky", top)]), "spool");
    stage(context, "spool: bore + nut (runner bore axis)");
    const bore = cylW(context, id + "bb", pbot - ax * OVR, vector(0, 0, top) + ax * ((SOCKET[2] + OVR) / ax[2]), M6_BORE / 2);   // through the key
    // hex square to the bore, its bottom on the plate underside (flush), NUT_H measured along z (d13: NUT_H / cos tilt along the axis)
    const yd = cross(ax, vector(1, 0, 0));
    const hex = polyPrism(context, id + "hx", pbot - ax * OVR, vector(1, 0, 0), yd, hexPts(0, 0, SPOOL_NUT_AF), ax, NUT_H / ax[2] + OVR);
    cutAway(context, id + "c", s, qUnion([bore, hex]), "spool bore + nut pocket");
    return s;
}

// spool placement (chair frame): its boss top centre on the runner underside at station y, boss axis along the car vertical
// (the plate lies under the tilted seat skin, the key in the runner's pill socket); its bore lines up with the runner bore.
export function spoolPlace(tilt is number, side is number, y is number, bossH is number) returns Transform
{
    const p = vector(side * RUN_X, y, zBot(tilt, y));
    return moveBy(p) * rotationAround(line(v3(0, 0, 0), vector(1, 0, 0)), tilt * degree) * moveBy(vector(0, 0, -spoolTop(bossH)));
}
