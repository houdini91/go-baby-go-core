FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
//@cm-import cm_geom

// ================================================================================================================
// cm_spool: SPOOL (GBG-CM-SPL), clamps the car seat skin from below; the runner's M6 spool bolt goes into its hidden nut.
// kit8 spool(): Ø40 boss (Ø41 hole saw), 45 deg self-centring root cone, 60 x 60 plate under the skin, nut flush in the
// plate underside. Round 12: no pill key any more. Local frame: plate bed face z 0 (PRINTS PLATE-DOWN), axis +z,
// boss top (the hard stop under the runner) at z = SPOOL_PLATE[1] + bossH.
// ================================================================================================================

export function spoolTop(bossH is number) returns number { return SPOOL_PLATE[1] + bossH; }

// hex pocket outline (flats facing +-v, AF = NUT_SLOT_Y, corners at +-NUT_HEX_END), centred at (u0, v0)
export function hexPts(u0 is number, v0 is number) returns array
{
    const h = NUT_SLOT_Y / 2;  const e = NUT_HEX_END;
    return [pt(u0 + e, v0, 0, 0), pt(u0 + e / 2, v0 + h, 0, 0), pt(u0 - e / 2, v0 + h, 0, 0),
            pt(u0 - e, v0, 0, 0), pt(u0 - e / 2, v0 - h, 0, 0), pt(u0 + e / 2, v0 - h, 0, 0)];
}

export function buildSpool(context is Context, id is Id, bossH is number) returns Query
{
    if (bossH <= SPOOL_BOSS[2]) throw regenError("spool: boss height " ~ bossH ~ " <= its root cone " ~ SPOOL_BOSS[2]);
    stage(context, "spool: plate");
    const ps = SPOOL_PLATE[0] / 2;  const tp = SPOOL_PLATE[1];
    const plate = polyPrism(context, id + "pl", vector(0, 0, 0), vector(1, 0, 0), vector(0, 1, 0), rectPts(-ps, -ps, ps, ps, SPOOL_PLATE[2]), undefined, tp);
    roundTry(context, id + "pr", edgesOf(faceOn(context, plate, vector(0, 0, tp), vector(0, 0, 1))), [SPOOL_PLATE[3], R_MIN], "spool plate top edges");
    try { opChamfer(context, id + "pc", { "entities" : edgesOf(faceOn(context, plate, vector(0, 0, 0), vector(0, 0, -1))), "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : BED_CHAMFER * millimeter }); }
    catch (e) { throw regenError("spool bed chamfer failed: " ~ toString(e)); }
    stage(context, "spool: boss");
    const rb = SPOOL_BOSS[0] / 2 - SPOOL_BOSS[1];
    const top = spoolTop(bossH);
    const boss = cylW(context, id + "bo", vector(0, 0, tp - OVR), vector(0, 0, top), rb);
    roundTry(context, id + "br", edgesOf(faceOn(context, boss, vector(0, 0, top), vector(0, 0, 1))), [SPOOL_BOSS[3], R_MIN], "spool boss top edge");
    const cone = coneW(context, id + "cn", vector(0, 0, tp), rb + SPOOL_BOSS[2], vector(0, 0, tp + SPOOL_BOSS[2]), rb);
    const s = unite(context, id + "u", plate, qUnion([boss, cone]), "spool");
    stage(context, "spool: bore + nut");
    const bore = cylW(context, id + "bb", vector(0, 0, -OVR), vector(0, 0, top + OVR), M6_BORE / 2);
    const hex = polyPrism(context, id + "hx", vector(0, 0, -OVR), vector(1, 0, 0), vector(0, 1, 0), hexPts(0, 0), undefined, NUT_H + OVR);
    cutAway(context, id + "c", s, qUnion([bore, hex]), "spool bore + nut pocket");
    return s;
}

// spool placement (chair frame): its boss top centre on the runner underside at station y, axis along the car vertical
// (the plate lies under the tilted seat skin). NOTE the runner bore is chair-vertical (SPOOL_AXIS_CAR false): at 15/30 deg
// the two axes differ by the tilt -> MISSING_CONSTANTS question; the review shows it.
export function spoolPlace(tilt is number, side is number, y is number, bossH is number) returns Transform
{
    const p = vector(side * RUN_X, y, zBot(tilt, y));
    return moveBy(p) * rotationAround(line(v3(0, 0, 0), vector(1, 0, 0)), tilt * degree) * moveBy(vector(0, 0, -spoolTop(bossH)));
}
