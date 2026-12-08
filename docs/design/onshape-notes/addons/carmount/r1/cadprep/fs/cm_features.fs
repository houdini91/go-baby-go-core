FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
//@cm-import cm_runner
//@cm-import cm_spool
//@cm-import cm_back
//@cm-import cm_chairmods
//@cm-import cm_labels
//@cm-import cm_checks

// ================================================================================================================
// cm_features: the two features the KIT-ONLY Part Studio references (ARCH.md):
//   1. "GbG CM chair base (car-ready)" : car-ready changes on the chair base DERIVED from chair Main (base body only).
//   2. "GbG CM kit"                    : runners, spools, back (key, layers, foot), review layout / print layout / coupons.
// Review layout (owner rule): the FITTED side at the chosen position; the other side out of its channel at the drop
// position (+POS_DROP) and EXPLODE_DZ below; back docked; a car-seat block from the car profile.
// ================================================================================================================

export enum CmTilt { annotation { "Name" : "0°" } T0, annotation { "Name" : "15°" } T15, annotation { "Name" : "30°" } T30 }
export enum CmCar { annotation { "Name" : "Small car (CLA45, chin)" } S, annotation { "Name" : "Jeep Wrangler" } M, annotation { "Name" : "Dune Racer" } L }
export enum CmSide { annotation { "Name" : "Left (+x)" } LEFT, annotation { "Name" : "Right (-x)" } RIGHT, annotation { "Name" : "Both" } BOTH }
export enum CmPos { annotation { "Name" : "Position 0" } P0, annotation { "Name" : "Position +25" } P25, annotation { "Name" : "Drop (+50)" } DROP }
export enum CmView { annotation { "Name" : "Review (fitted + exploded)" } REVIEW, annotation { "Name" : "Print layout" } PRINT, annotation { "Name" : "Coupons" } COUPONS }

export function tiltOf(t is CmTilt) returns number { return t == CmTilt.T0 ? TILTS[0] : (t == CmTilt.T15 ? TILTS[1] : TILTS[2]); }
export function carOf(c is CmCar) returns number { return c == CmCar.S ? carIx("S") : (c == CmCar.M ? carIx("M") : carIx("L")); }
export function posOf(p is CmPos) returns number { return p == CmPos.P0 ? POSITIONS[0] : (p == CmPos.P25 ? POSITIONS[1] : POS_DROP); }
export function col(role is string) returns Color { const c = COLORS[role];  return color(c[0], c[1], c[2], c[3]); }
export function tilt2(tilt is number) returns string { const t = toString(round(tilt));  return length(t) < 2 ? "0" ~ t : t; }

// part names (proposed numbers, owner OK pending)
export function runnerName(tilt is number, car is number, side is number) returns string
{
    return PN.runner ~ tilt2(tilt) ~ (CAR_O[car][tiltIx(tilt)] > 0 ? "C" : "") ~ "-" ~ sideCode(side) ~ " runner " ~ tiltCode(tilt) ~ " (" ~ CAR_KEYS[car] ~ ")";
}

// D-cm-056 fit table (owner): a car is built only at its listed tilts (S 0; M 0/15/30; L 0). Anything else is a kit error,
// raised before any geometry is made.
export function inFitTable(tilt is number, car is number) returns boolean
{
    for (var t in FIT_TILTS[car]) if (abs(t - tilt) < EPS) return true;
    return false;
}
export function fitGuard(context is Context, tilt is number, car is number)
{
    if (!inFitTable(tilt, car))
        guardFail(context, "runner " ~ tiltCode(tilt) ~ " car " ~ CAR_KEYS[car] ~ ": not in the fit table (D-cm-056: " ~ CAR_KEYS[car] ~ " " ~ toString(FIT_TILTS[car]) ~ ")");
}

// ---------------- the kit: every part as [label, query] in the chair frame (layout applied)
export function buildKit(context is Context, id is Id, cfg is map) returns array
{
    fitGuard(context, cfg.tilt, cfg.car);
    const tilt = cfg.tilt;  const car = cfg.car;  const pos = cfg.pos;
    var parts = [];
    var sides = cfg.side == CmSide.LEFT ? [1] : (cfg.side == CmSide.RIGHT ? [-1] : [1, -1]);
    const fitted = sides[0];
    for (var s in sides)
    {
        const sid = id + ("side" ~ (s + 1));
        const fit = s == fitted || !cfg.explode;
        const shift = fit ? vector(0, pos, 0) : vector(0, POS_DROP, EXPLODE_DZ);
        const r = buildRunner(context, sid + "run", tilt, car, s);
        if (cfg.labels) runnerLabels(context, sid + "lab", r.body, tilt, s);
        name(context, r.body, runnerName(tilt, car, s));
        paint(context, r.body, col("runner"));
        opTransform(context, sid + "mv", { "bodies" : r.body, "transform" : moveBy(shift) });
        parts = append(parts, [runnerName(tilt, car, s), r.body, "runner"]);
        if (cfg.spools)
        {
            const bhs = SPOOL_BOSS_H[CAR_KEYS[car] ~ round(tilt)];      // [L front, L rear, R front, R rear]
            var k = 0;
            for (var y in SPOOL_Y)
            {
                const bh = bhs[(s > 0 ? 0 : size(SPOOL_Y)) + k];
                if (bh == undefined)    // designed: the station is over air / at the seat curl for this car + tilt
                {
                    warn(context, "no spool at " ~ sideCode(s) ~ " y " ~ y ~ " for car " ~ CAR_KEYS[car] ~ " at " ~ tilt ~ " deg (SPOOL_BOSS_H undefined)");
                    k += 1;
                    continue;
                }
                const sp = buildSpool(context, sid + ("sp" ~ k), bh, tilt);
                if (cfg.labels) spoolLabel(context, sid + ("spl" ~ k), sp, PN.spool ~ "-" ~ CAR_KEYS[car]);
                name(context, sp, PN.spool ~ "-" ~ CAR_KEYS[car] ~ " spool");
                paint(context, sp, col("spool"));
                opTransform(context, sid + ("spm" ~ k), { "bodies" : sp, "transform" : moveBy(shift) * spoolPlace(tilt, s, y, bh) });
                parts = append(parts, ["spool " ~ sideCode(s) ~ " y" ~ y, sp]);
                k += 1;
            }
        }
    }
    if (cfg.back) parts = concatenateArrays([parts, buildBack(context, id + "back", tilt, car, pos == POS_DROP ? POSITIONS[0] : pos, cfg)]);
    return parts;
}

// key (rides in the chair: never moves), layers + foot (car-fixed: shifted with the runners), optional seat block
export function buildBack(context is Context, id is Id, tilt is number, car is number, pos is number, cfg is map) returns array
{
    var parts = [];
    const key = buildKey(context, id + "key", tilt);
    if (cfg.labels) keyLabel(context, id + "kl", key, tilt);
    name(context, key, PN.key ~ tilt2(tilt) ~ " back key " ~ tiltCode(tilt));
    paint(context, key, col("back"));
    parts = append(parts, ["key", key]);
    const tr = stackFrame(tilt);
    const carShift = moveBy(vector(0, pos, 0));
    const d0 = CAR_STACK[car][tiltIx(tilt)];
    const depth = d0 + (pos > EPS ? POSITIONS[size(POSITIONS) - 1] : 0);
    const seq = stackSeq(depth);
    const xsb = d0 + FOOT[0];                                 // seat back (local X), set at position 0
    var a = xsb - FOOT[0] - depth;
    for (var t in seq)
    {
        const lid = id + ("lay" ~ round(t));
        const l = buildLayer(context, lid, t, tilt);
        if (cfg.labels) layerLabel(context, lid + "lab", l, t, tilt);
        name(context, l, PN.layer ~ round(t) ~ "-" ~ tilt2(tilt) ~ " layer " ~ round(t));
        paint(context, l, col("back"));
        opTransform(context, lid + "mv", { "bodies" : l, "transform" : carShift * tr * moveBy(vector(a, 0, 0)) });
        parts = append(parts, ["layer " ~ t, l]);
        a += layerT(t, tilt);
    }
    const f = buildFoot(context, id + "foot", tilt);
    if (cfg.labels) footLabel(context, id + "fl", f, tilt);
    name(context, f, PN.foot ~ "-" ~ tilt2(tilt) ~ " foot");
    paint(context, f, col("back"));
    opTransform(context, id + "fmv", { "bodies" : f, "transform" : carShift * tr * moveBy(vector(a, 0, 0)) });
    parts = append(parts, ["foot", f]);
    if (cfg.seat)
    {
        // seat block (reference, not printed): top = the runner underside plane - SEAT_GAP, back face = the foot rear face
        const pb = inverse(tr) * (v3(RUN_X, RUN_TAIL_Y, zBot(tilt, RUN_TAIL_Y)));
        const zs = pb[2] / millimeter - SEAT_GAP;
        const hw = SEAT_BLOCK[0] / 2;  const th = SEAT_BLOCK[1];
        const sq = boxW(context, id + "seat", vector(xsb - CAR_SEAT_D[car], -hw, zs - th), vector(xsb, hw, zs));
        const sb = boxW(context, id + "sback", vector(xsb, -hw, zs - th), vector(xsb + th, hw, zs + SEAT_BLOCK[2]));
        opTransform(context, id + "smv", { "bodies" : qUnion([sq, sb]), "transform" : carShift * tr });
        name(context, sq, "REF car seat " ~ CAR_KEYS[car] ~ " (ESTIMATE)");
        name(context, sb, "REF car seat back " ~ CAR_KEYS[car] ~ " (ESTIMATE)");
        paint(context, qUnion([sq, sb]), col("seat"));
    }
    return parts;
}

// print layout: every part of one set in its print orientation, side by side on z 0 along +x
export function printLayout(context is Context, id is Id, parts is array) returns string
{
    var x = 0;  var rep = "";  var k = 0;
    for (var p in parts)
    {
        const q = p[1];
        var rot = identityTransform();
        if (size(p) > 2 && p[2] == "runner")
        {   // inboard face down: side +1 (inboard normal -x) about y by -90; side -1 by +90
            const bb = evBox3d(context, { "topology" : q });
            const sgnx = bb.maxCorner[0] > 0 * millimeter ? 1 : -1;
            rot = rotationAround(line(v3(0, 0, 0), vector(0, 1, 0)), -sgnx * RIGHT_ANGLE * degree);
        }
        opTransform(context, id + ("r" ~ k), { "bodies" : q, "transform" : rot });
        const bb = evBox3d(context, { "topology" : q });
        opTransform(context, id + ("t" ~ k), { "bodies" : q, "transform" : transform(vector(x * millimeter - bb.minCorner[0], -bb.minCorner[1], -bb.minCorner[2])) });
        x += (bb.maxCorner[0] - bb.minCorner[0]) / millimeter + RUN_W;
        rep = rep ~ p[0] ~ "; ";
        k += 1;
    }
    return "PRINT (TODO: key, layer, foot and spool orientations; runners are on their inboard face): " ~ rep;
}

// rail + tooth slide / click coupon (ID idea 1 kill check): a runner-top slice with one rail head and a chair slice
export function railCoupon(context is Context, id is Id) returns array
{
    const L = COUPON[0];  const tl = TEETH_Y[0][1] - TEETH_Y[0][0];  const yc = L / 2;
    var r = boxW(context, id + "rb", vector(RUN_XB, 0, -COUPON[1]), vector(RUN_XO, L, 0));
    r = unite(context, id + "ru", r, railHead(context, id + "rh", 0, L), "coupon runner");
    var dm = [];
    for (var sx in [-1, 1]) dm = append(dm, sphereW(context, id + ("dm" ~ (sx + 1)), vector(RUN_X + sx * (RAIL_TOP / 2 + DIMPLE_X_OFF), yc, DIMPLE_Z), DIMPLE_R));
    cutAway(context, id + "dmc", r, qUnion(dm), "coupon dimples");
    var c = boxW(context, id + "cb", vector(RUN_X - COUPON[2] / 2, 0, 0), vector(RUN_X + COUPON[2] / 2, L, PAN_TOP_Z));
    const ch = boxW(context, id + "ch", vector(RUN_X - SLOT_HW, -OVR, -OVR), vector(RUN_X + SLOT_HW, L + OVR, CHANNEL_H));
    var teeth = [];
    for (var sx in [-1, 1])
    {
        const P = sx > 0 ? lipPts(0) : mirrorPts(lipPts(0));
        teeth = append(teeth, xzPrism(context, id + ("t" ~ (sx + 1)), RUN_X, yc - tl / 2, P, tl));
        const cb = clickBumpXZ(sx);          // the chair bump on the tooth's 45 deg face (as chairMods)
        teeth = append(teeth, sphereW(context, id + ("bp" ~ (sx + 1)), vector(RUN_X + cb[0], yc, cb[1]), DIMPLE_R));
    }
    cutAway(context, id + "tc", ch, qUnion(teeth), "coupon channel minus tooth");
    cutAway(context, id + "cc", c, ch, "coupon chair slice");
    opTransform(context, id + "cm", { "bodies" : c, "transform" : moveBy(vector(0, 0, PAN_TOP_Z)) });   // lifted: printed + tested apart
    name(context, r, PN.coupon ~ "-RAIL runner slice");
    name(context, c, PN.coupon ~ "-TOOTH chair slice");
    paint(context, qUnion([r, c]), col("coupon"));
    return [["coupon runner", r], ["coupon chair", c]];
}

export function reportAll(context is Context, id is Id, head is string, parts is array, checks is boolean)
{
    var s = head;
    for (var p in parts) s = s ~ "\n" ~ partLine(context, p[0], p[1]);
    if (checks) s = s ~ "\n" ~ checkText(staticChecks(), true);
    setVariable(context, "cmReport", s);
    const w = warnings(context);
    if (w != "") reportFeatureWarning(context, id, "WARN: " ~ w ~ " |INFO| " ~ s);
    else reportFeatureInfo(context, id, s);
}

annotation { "Feature Type Name" : "GbG CM chair base (car-ready)", "Feature Type Description" : "Car mount: channels + teeth, today's holes + x-axis bore bands filled, lock holes (detent, snug Ø18.4 counterbore), Ø13 access hole, back T-slot on the DERIVED chair base. Put a Derived feature (chair Main, base only) above it." }
export const gbgCmChairBase = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Report static checks", "Default" : true }
        definition.checks is boolean;
    }
    {
        setVariable(context, "cmWarn", "");
        var out = {};
        try { out = chairMods(context, id + "cm", findBase(context)); }
        catch (e) { const em = "Chair base failed at " ~ stageOf(context) ~ ": " ~ toString(e);  kitErr(context, em);  reportFeatureWarning(context, id, em);  return; }
        name(context, out.base, PN.base ~ " chair base (car-ready)");
        reportAll(context, id, out.info, [["base", out.base]], definition.checks);
    });

annotation { "Feature Type Name" : "GbG CM kit", "Feature Type Description" : "Car mount kit: runners (tilt 0/15/30, per car), spools, back key + layers 11/25/44 + foot; review layout (one side fitted, the other exploded), print layout, coupons. Needs 'GbG CM chair base (car-ready)' above it only for the review clash report." }
export const gbgCmKit = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "View", "Default" : CmView.REVIEW }
        definition.view is CmView;
        annotation { "Name" : "Tilt", "Default" : CmTilt.T0 }
        definition.tilt is CmTilt;
        annotation { "Name" : "Car profile", "Default" : CmCar.M }
        definition.car is CmCar;
        annotation { "Name" : "Side (first = fitted)", "Default" : CmSide.BOTH }
        definition.side is CmSide;
        annotation { "Name" : "Chair position", "Default" : CmPos.P0 }
        definition.pos is CmPos;
        annotation { "Name" : "Explode the other side (review rule)", "Default" : true }
        definition.explode is boolean;
        annotation { "Name" : "Spools", "Default" : true }
        definition.spools is boolean;
        annotation { "Name" : "Back (key, layers, foot)", "Default" : true }
        definition.back is boolean;
        annotation { "Name" : "Car seat block (reference)", "Default" : true }
        definition.seat is boolean;
        annotation { "Name" : "Labels and marks", "Default" : true }
        definition.labels is boolean;
        annotation { "Name" : "Report static checks", "Default" : true }
        definition.checks is boolean;
        annotation { "Name" : "Report clashes with the chair base", "Default" : false }
        definition.clash is boolean;
    }
    {
        setVariable(context, "cmWarn", "");
        const cfg = { "tilt" : tiltOf(definition.tilt), "car" : carOf(definition.car), "side" : definition.side, "pos" : posOf(definition.pos),
                      "explode" : definition.explode, "spools" : definition.spools, "back" : definition.back,
                      "seat" : definition.seat && definition.view == CmView.REVIEW, "labels" : definition.labels };
        var parts = [];  var head = "";
        try
        {
            if (definition.view == CmView.COUPONS) { parts = railCoupon(context, id + "cpn");  head = "COUPONS"; }
            else
            {
                parts = buildKit(context, id + "kit", cfg);
                head = "KIT " ~ tiltCode(cfg.tilt) ~ " car " ~ CAR_KEYS[cfg.car] ~ " pos " ~ cfg.pos;
                if (definition.view == CmView.PRINT) head = printLayout(context, id + "prn", parts);
                else if (definition.clash)
                {
                    var base = undefined;
                    try silent { base = findBase(context); }
                    if (base == undefined) guardFail(context, "clash report asked for, but no chair base found");
                    else
                    {
                        var pairs = [];
                        for (var p in parts) pairs = append(pairs, [p[0] ~ " x base", p[1], base]);
                        head = head ~ "\n" ~ clashText(context, id + "clash", pairs);
                    }
                }
            }
        }
        catch (e)
        {
            const em = "Kit failed at " ~ stageOf(context) ~ ": " ~ toString(e);
            kitErr(context, em);                                   // postPush() fails on any gbgKitErr text (ONSHAPE_PLAN 2a)
            reportFeatureWarning(context, id, em);
            return;
        }
        reportAll(context, id, head, parts, definition.checks);
    });
