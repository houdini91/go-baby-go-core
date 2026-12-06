FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
//@cm-import cm_geom

// ================================================================================================================
// cm_runner: the per-side RUNNER (GBG-CM-RUN), tilt 0/15/30, any car profile. Source of truth for the shape: round 11/12
// d11.py / d12.py (kit8 runner_profile + round-12 details). Built for side +1 (x > 0, inboard face x = RUN_XB = print bed),
// in the chair frame at position 0, then mirrored for side -1. Labels and marks are cm_labels (after the mirror).
// Prints ON ITS SIDE, inboard face on the bed: horizontal holes are teardrops with the peak toward +x (up in print),
// the rail has 45 deg flanks, the nut pockets open on the bed face.
// ================================================================================================================

// side profile [y, z, r, bulge] (chair frame, side +1, position 0): seat line, 0 deg bellies, ski nose or small-car chin,
// then the nose plane (square to the car, NOSE_MARGIN behind the chair front) clips the front.
export function runnerProfile(tilt is number, car is number) returns array
{
    const ti = tiltIx(tilt);
    const o = CAR_O[car][ti];
    const yn = RUN_NOSE_Y;  const yt = RUN_TAIL_Y;
    const rv = R_PROF_CONVEX;  const rc = R_PROF_CONCAVE;
    const flat = abs(tilt) < EPS;
    var P = [pt(yt, 0, rv, 0), pt(yt, zBot(tilt, yt), rv, 0)];
    if (flat)    // arched belly between the spool lands (kit8)
    {
        const a = SPOOL_Y[0] + BELLY_LAND;  const b = SPOOL_Y[1] - BELLY_LAND;
        P = append(P, pt(b, zBot(tilt, b), 0, BELLY));
        P = append(P, pt(a, zBot(tilt, a), 0, 0));
    }
    if (o <= 0)  // nothing overhangs: ski tip over the seat
    {
        const ys = yn + NOSE_SKI[0];  const zf = zBot(tilt, ys);
        if (flat)
        {
            const b2 = SPOOL_Y[0] - BELLY_LAND;
            P = append(P, pt(b2, zBot(tilt, b2), 0, BELLY_FRONT));
            P = append(P, pt(ys + BELLY_LAND, zBot(tilt, ys + BELLY_LAND), 0, 0));   // (kit8 ran the front belly to the ski start)
        }
        P = append(P, pt(ys, zf, R_PROF_SKI, 0));
        P = append(P, pt(yn + NOSE_SKI[2], zf + NOSE_SKI[1], rv, 0));
        P = append(P, pt(yn, min(-NOSE_SKI[1], zf + NOSE_SKI[3]), rv, 0));
    }
    else         // small car: the chair overhangs the seat edge -> chin hangs in front of the seat edge (sized for +25)
    {
        const ye = CHAIR_FRONT_Y + o;  const yc = ye - CHIN_GAP;
        const zeb = zBot(tilt, ye);
        const dep = max(CHIN_DEPTH[car][ti], -zeb + (flat ? R_GEN : 0));       // kit8: >= runner depth + 6 at 0 deg
        P = append(P, pt(yc, zeb, rc, 0));
        P = append(P, pt(yc, -dep, rv, 0));
        P = append(P, pt(yc - CHIN_SHAPE[0] * (yc - yn), -dep, rv, 0));
        P = append(P, pt(yn, -CHIN_SHAPE[1], rv, 0));
    }
    P = append(P, pt(yn, 0, rv, 0));
    const fw = carFwd(tilt);
    return clipHalf(dedupe(P), fw[1], fw[2], noseD(tilt), rv);
}

// rail section [x, z] scaled about the runner top centre (sx across, sz up); r 0 (a functional section, no curves)
export function railPts(sx is number, sz is number) returns array
{
    var P = [];
    for (var p in RAIL_PROF) P = append(P, pt(p[0] * sx, p[1] * sz, 0, 0));
    return P;
}
// one rail head y0..y1 (runner y): lead-in loft at the front (the teeth enter there), straight section, taper at the rear
export function railHead(context is Context, id is Id, y0 is number, y1 is number) returns Query
{
    const ya = y0 + RAIL_LEADIN;  const yb = y1 - RAIL_TAIL_TAPER;
    if (yb - ya < RAIL_LEADIN) throw regenError("rail head " ~ y0 ~ ".." ~ y1 ~ " is too short for its tapers");
    const full = railPts(1, 1);  const small = railPts(RAIL_TAPER_SCALE[0], RAIL_TAPER_SCALE[1]);
    const mid = xzPrism(context, id + "m", RUN_X, ya, full, yb - ya);
    const lin = xzLoft(context, id + "a", RUN_X, y0, small, ya, full);
    const lout = xzLoft(context, id + "b", RUN_X, yb, full, y1, small);
    return unite(context, id + "u", mid, qUnion([lin, lout]), "rail head " ~ y0);
}

// the solid runner: profile prism, outer rounds, bed chamfer, rail heads, click dimples
export function runnerBody(context is Context, id is Id, tilt is number, car is number) returns map
{
    stage(context, "runner " ~ tilt ~ ": profile");
    const P = runnerProfile(tilt, car);
    var body = polyPrism(context, id + "pf", vector(RUN_XB, 0, 0), vector(0, 1, 0), vector(0, 0, 1), P, undefined, RUN_W);
    stage(context, "runner " ~ tilt ~ ": outer rounds");
    const outer = faceOn(context, body, vector(RUN_XO, 0, 0), vector(1, 0, 0));
    if (nOf(context, outer) != 1) throw regenError("runner " ~ tilt ~ ": outboard face not found (" ~ nOf(context, outer) ~ ")");
    const r = roundTry(context, id + "ro", edgesOf(outer), [R_GEN, R_PROF_CONVEX, R_MIN], "runner " ~ tilt ~ " outer edges");
    stage(context, "runner " ~ tilt ~ ": bed chamfer");
    const bed = faceOn(context, body, vector(RUN_XB, 0, 0), vector(-1, 0, 0));
    try { opChamfer(context, id + "bc", { "entities" : edgesOf(bed), "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : BED_CHAMFER * millimeter }); }
    catch (e) { throw regenError("runner " ~ tilt ~ ": bed chamfer failed: " ~ toString(e)); }
    stage(context, "runner " ~ tilt ~ ": rail heads");
    var heads = [];
    for (var k = 0; k < size(RAIL_HEADS_Y); k += 1)
        heads = append(heads, railHead(context, id + ("rh" ~ k), RAIL_HEADS_Y[k][0], RAIL_HEADS_Y[k][1]));
    body = unite(context, id + "ru", body, qUnion(heads), "runner + rail heads");
    stage(context, "runner " ~ tilt ~ ": click dimples");
    var dm = [];
    var k = 0;
    for (var y in CLICK_Y)
        for (var sx in [-1, 1])
        {
            dm = append(dm, sphereW(context, id + ("dm" ~ k), vector(RUN_X + sx * (RAIL_TOP / 2 + DIMPLE_X_OFF), y, DIMPLE_Z), DIMPLE_R));
            k += 1;
        }
    cutAway(context, id + "dmc", body, qUnion(dm), "click dimples");
    return { "body" : body, "r" : r };
}

// lock stations (LOCK_RUNNER_Y): Ø6.6 teardrop bore, Ø13 x 3 flare at the top, washer + nut pocket from the INNER face
// (nut layer NUT_SLOT_Y wide: the flats bear; 2 crush ribs keep the nut in when the runner is turned)
export function lockTools(context is Context, id is Id) returns Query
{
    var tl = [];
    var k = 0;
    const up = vector(1, 0, 0);
    const xa = RUN_XB - NUT_POCKET_OVERRUN;
    const hw = WASHER_SLOT_Y / 2;  const nh = NUT_SLOT_Y / 2;
    const slope = (FLARE[0] / 2 - M6_BORE / 2) / FLARE[1];
    for (var y in LOCK_RUNNER_Y)
    {
        const zt = railTopAt(y);
        const sid = id + ("s" ~ k);
        tl = append(tl, tdPrism(context, sid + "b", vector(RUN_X, y, zt + OVR), vector(RUN_X, y, NUT_BOT_Z - BORE_BELOW_NUT), M6_BORE / 2, up, 0));
        tl = append(tl, coneW(context, sid + "f", vector(RUN_X, y, zt - FLARE[1]), M6_BORE / 2, vector(RUN_X, y, zt + OVR), FLARE[0] / 2 + OVR * slope));
        tl = append(tl, polyPrism(context, sid + "w", vector(0, 0, NUT_TOP_Z - WASHER_T), vector(1, 0, 0), vector(0, 1, 0),
                    [pt(xa, y - hw, 0, 0), pt(RUN_X + hw, y - hw, hw, 0), pt(RUN_X + hw, y + hw, hw, 0), pt(xa, y + hw, 0, 0)], undefined, WASHER_T));
        const nut = polyPrism(context, sid + "n", vector(0, 0, NUT_BOT_Z), vector(1, 0, 0), vector(0, 1, 0),
                    [pt(xa, y - nh, 0, 0), pt(RUN_X + NUT_HEX_END / 2, y - nh, 0, 0), pt(RUN_X + NUT_HEX_END, y, 0, 0),
                     pt(RUN_X + NUT_HEX_END / 2, y + nh, 0, 0), pt(xa, y + nh, 0, 0)], undefined, NUT_H);
        var ribs = [];
        for (var sy in [-1, 1])
        {
            const yr = y + sy * (nh + NUT_RIB[0] - NUT_RIB[1]);
            ribs = append(ribs, cylW(context, sid + ("r" ~ (sy + 1)), vector(xa, yr, NUT_BOT_Z + NUT_H / 2), vector(RUN_X, yr, NUT_BOT_Z + NUT_H / 2), NUT_RIB[0]));
        }
        cutAway(context, sid + "rc", nut, qUnion(ribs), "nut crush ribs");
        tl = append(tl, nut);
        k += 1;
    }
    return qUnion(tl);
}

// spool stations: Ø21 spot face (deep teardrop well on tilt runners so the bolt stays short) + Ø6.6 bore through
export function spoolTools(context is Context, id is Id, tilt is number) returns Query
{
    if (SPOOL_AXIS_CAR) throw regenError("SPOOL_AXIS_CAR = true (car-vertical spool bores) is not built yet: MISSING_CONSTANTS question");
    var tl = [];
    var k = 0;
    const up = vector(1, 0, 0);
    for (var y in SPOOL_Y)
    {
        const zt = railTopAt(y);
        const well = max(SPOT_DEPTH, -zBot(tilt, y) - SPOOL_GRIP);
        tl = append(tl, tdPrism(context, id + ("w" ~ k), vector(RUN_X, y, zt + OVR), vector(RUN_X, y, zt - well), SPOT_D / 2, up, WELL_CAP));
        tl = append(tl, tdPrism(context, id + ("b" ~ k), vector(RUN_X, y, zt + OVR), vector(RUN_X, y, zBot(tilt, y - SPOT_D / 2) - OVR), M6_BORE / 2, up, 0));
        k += 1;
    }
    return qUnion(tl);
}

// tack point at ACCESS_Y[0] (the spare lock bore): 0 deg = Ø5 through under the pocket (head on the flare floor);
// 15/30 deg = Ø10 x 6 recess on top of the bottom strip (reached through window W1) + Ø5 through its floor
export function tackTools(context is Context, id is Id, tilt is number) returns Query
{
    const y = ACCESS_Y[0];
    const zlow = zBot(tilt, y - TACK_RECESS[0]) - OVR;
    if (abs(tilt) < EPS)
        return cylW(context, id + "t", vector(RUN_X, y, zlow), vector(RUN_X, y, 0), TACK_RECESS[3] / 2);
    const z0 = zBot(tilt, y) + TACK_RECESS[2];
    return qUnion([cylW(context, id + "r", vector(RUN_X, y, z0), vector(RUN_X, y, z0 + TACK_RECESS[1] + OVR), TACK_RECESS[0] / 2),
                   cylW(context, id + "t", vector(RUN_X, y, zlow), vector(RUN_X, y, z0 + OVR), TACK_RECESS[3] / 2)]);
}

// relief windows (15/30 deg; 0 deg has the belly): the profile minus the keep zones, pill corners WIN_R, never lower than
// WIN_MIN_H (so never a finger trap through the 30 mm runner). Polygons in (y, z); [] at 0 deg.
export function windowPolys(tilt is number, car is number) returns array
{
    if (abs(tilt) < EPS) return [];
    const ti = tiltIx(tilt);
    const t = tanD(tilt);
    const zb0 = -RUN_H0 - RUN_TAIL_Y * t;                  // zBot(y) = zb0 + t * y
    const fw = carFwd(tilt);
    const o = CAR_O[car][ti];
    var bays = [[-BIG, SPOOL_Y[0] - WIN_SPOOL_KEEP]];
    for (var i = 0; i + 1 < size(SPOOL_Y); i += 1) bays = append(bays, [SPOOL_Y[i] + WIN_SPOOL_KEEP, SPOOL_Y[i + 1] - WIN_SPOOL_KEEP]);
    var out = [];
    for (var c in bays)
    {
        const y0 = c[0];  const y1 = min(c[1], WIN_TAIL_Y);
        if (y1 - y0 < 2 * WIN_R) continue;
        var P = rectPts(y0, -BIG, y1, WIN_BAND_Z, 0);
        P = clipHalf(P, t, -1, -(zb0 + WIN_FLANGE), 0);                           // solid bottom strip
        P = clipHalf(P, t, 0, WIN_BAND_Z - WIN_MIN_H - WIN_FLANGE - zb0, 0);      // never lower than WIN_MIN_H
        P = clipHalf(P, fw[1], fw[2], noseD(tilt) - WIN_NOSE_KEEP, 0);            // solid nose
        if (o > 0) P = clipHalf(P, -1, 0, -(CHAIR_FRONT_Y + o + WIN_NOSE_KEEP), 0);   // solid chin root
        if (size(P) < MIN_POLY || polyArea(P) < WIN_MIN_AREA) continue;
        var R = [];
        for (var p in P) R = append(R, pt(p[0], p[1], WIN_R, 0));
        out = append(out, R);
    }
    return out;
}

// vertical tail zip slot (4.5 wide: below the trap band) with a teardrop end toward +x (up in print)
export function zipTools(context is Context, id is Id, tilt is number) returns Query
{
    const y = RUN_TAIL_Y - ZIP_TAIL[0];
    const hl = ZIP_TAIL[1] / 2;  const hw = ZIP_TAIL[2] / 2;
    const zlow = zBot(tilt, y - hw) - OVR;
    const slot = polyPrism(context, id + "s", vector(0, 0, zlow), vector(1, 0, 0), vector(0, 1, 0), rectPts(RUN_X - hl, y - hw, RUN_X + hl, y + hw, hw), undefined, OVR - zlow);
    const tip = tdPrism(context, id + "t", vector(RUN_X + hl - hw, y, zlow), vector(RUN_X + hl - hw, y, OVR), hw, vector(1, 0, 0), 0);
    return qUnion([slot, tip]);
}

// ONE runner: side +1 geometry, mirrored for side -1. Chair frame, position 0 (the layout moves it). No labels.
// Returns { body, r (outer round built), windows (count), info (text) }.
export function buildRunner(context is Context, id is Id, tilt is number, car is number, side is number) returns map
{
    const rb = runnerBody(context, id + "bd", tilt, car);
    const body = rb.body;
    stage(context, "runner " ~ tilt ~ ": lock stations");
    cutAway(context, id + "lk", body, lockTools(context, id + "lt"), "runner lock stations");
    stage(context, "runner " ~ tilt ~ ": spool stations");
    cutAway(context, id + "sc", body, spoolTools(context, id + "st", tilt), "runner spool stations");
    stage(context, "runner " ~ tilt ~ ": tack point");
    cutAway(context, id + "tc", body, tackTools(context, id + "tt", tilt), "runner tack point");
    stage(context, "runner " ~ tilt ~ ": windows");
    const wins = windowPolys(tilt, car);
    var wt = [];
    var used = [];
    for (var i = 0; i < size(wins); i += 1)
    {
        try { cornerData(wins[i], "w" ~ i); }
        catch (e) { warn(context, "runner " ~ tilt ~ " window " ~ i ~ " not cut (" ~ toString(e) ~ ")");  continue; }
        wt = append(wt, polyPrism(context, id + ("wp" ~ i), vector(RUN_XB - OVR, 0, 0), vector(0, 1, 0), vector(0, 0, 1), wins[i], undefined, RUN_W + 2 * OVR));
        used = append(used, wins[i]);
    }
    if (size(wt) > 0)
    {
        cutAway(context, id + "wc", body, qUnion(wt), "runner windows");
        // window mouths on the outboard face: R_MIN at least (finger-reachable)
        const outer = faceOn(context, body, vector(RUN_XO, 0, 0), vector(1, 0, 0));
        var we = [];
        for (var e in evaluateQuery(context, edgesOf(outer)))
        {
            const m = edgeMid(context, e);
            for (var W in used) if (inOutline(W, m[1], m[2], WIN_R)) { we = append(we, e);  break; }
        }
        if (size(we) == 0) warn(context, "runner " ~ tilt ~ ": window mouth edges not found (mouths left sharp)");
        else
        {
            try { roundTry(context, id + "wr", qUnion(we), [R_MIN], "runner " ~ tilt ~ " window mouths"); }
            catch (e) { warn(context, toString(e)); }
        }
    }
    if (tilt > EPS)     // the tilt tack recess must open into a window, else the screw cannot be placed
    {
        const zr = zBot(tilt, ACCESS_Y[0]) + TACK_RECESS[2] + TACK_RECESS[1] + OVR;
        var open = false;
        for (var W in used) if (inOutline(W, ACCESS_Y[0], zr, 0)) open = true;
        if (!open) warn(context, "runner " ~ tilt ~ ": the tack recess at y " ~ ACCESS_Y[0] ~ " is NOT under a window (screw cannot be placed)");
    }
    stage(context, "runner " ~ tilt ~ ": tail zip slot");
    cutAway(context, id + "zc", body, zipTools(context, id + "zt", tilt), "runner tail zip slot");
    if (side < 0) opTransform(context, id + "mi", { "bodies" : body, "transform" : mirX() });
    return { "body" : body, "r" : rb.r, "windows" : size(used),
             "info" : "runner " ~ tilt ~ " deg side " ~ side ~ ": outer R" ~ rb.r ~ ", " ~ size(used) ~ " window(s)" };
}
