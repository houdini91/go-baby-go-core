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
        P = append(P, pt(yn + CHIN_NOSE[0], -min(CHIN_NOSE[1], dep), rv, 0));    // kit8: the underside bends into the nose here
        P = append(P, pt(yn, -CHIN_SHAPE[1], CHIN_NOSE_R, 0));                   // R4 + R4 does not fit on the 6 mm nose face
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

// plan-view nose (d13 runner_plan, #27): seen from above, the outboard front corner is an R NOSE_PLAN_R bullet and the inboard
// front a line tangent to it at TD_BETA from the print-up axis (+x), running to the bed face. Cutter (x, y) extruded through z.
// (d13's 0.5 mm bed strip and R2 soften at the bed corner are left to the bed chamfer; d13's R15 plan tail is NOT modelled:
// the "0" position mark sits on the flat outboard face at y 110.)
export function nosePlanTan() returns Vector                 // tangent point of the inboard line on the bullet
{
    const R = NOSE_PLAN_R;  const b = TD_BETA * degree;
    return vector(RUN_X - R * sin(b), RUN_NOSE_Y + R - R * cos(b));
}
export function noseCutter(context is Context, id is Id) returns Query
{
    const R = NOSE_PLAN_R;  const yn = RUN_NOSE_Y + NOSE_PLAN_SET;  const b = TD_BETA * degree;   // set back: never tangent to the nose face
    const T = nosePlanTan() + vector(0, NOSE_PLAN_SET);
    const xe = RUN_XB - OVR;
    const ye = T[1] + (T[0] - xe) * tan(b);                  // the tangent line where it leaves past the bed face
    const P = [pt(RUN_XO + OVR, yn - OVR, 0, 0), pt(RUN_XO + OVR, yn + R, 0, 0), pt(RUN_XO, yn + R, 0, 0), pt(RUN_XO, yn, R, 0),
               pt(RUN_X - R * tan(b / 2), yn, R, 0), pt(xe, ye, 0, 0), pt(xe, yn - OVR, 0, 0)];
    return polyPrism(context, id, vector(0, 0, -BIG), vector(1, 0, 0), vector(0, 1, 0), P, undefined, 2 * BIG);
}
// the outer-round edge set: every edge lying on the side walls (outboard face, nose bullet, inboard nose line), i.e. where a wall
// meets a profile face. Not in it: the two vertical wall-to-wall tangency lines (outboard face / bullet, bullet / inboard line)
// and anything on the bed face (the bed chamfer takes those).
export function sideWallEdges(context is Context, body is Query) returns Query
{
    const R = NOSE_PLAN_R;  const b = TD_BETA * degree;  const T = nosePlanTan();
    const c = vector(RUN_X, RUN_NOSE_Y + R + NOSE_PLAN_SET);  const nl = vector(sin(b), cos(b));
    const T2 = vector(T[0], T[1] + NOSE_PLAN_SET);
    var out = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        const tl = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 });
        const p = tl.origin / millimeter;  const q = vector(p[0], p[1]);
        if (abs(tl.direction[2]) > 1 - MERGE_TOL && (norm(q - vector(RUN_XO, c[1])) < MERGE_TOL || norm(q - T2) < MERGE_TOL)) continue;
        const onOut = abs(p[0] - RUN_XO) < MERGE_TOL;
        const onBullet = abs(norm(q - c) - R) < MERGE_TOL && p[1] <= c[1] + MERGE_TOL && p[0] >= T[0] - MERGE_TOL;
        const onLine = abs(dot(nl, q - T2)) < MERGE_TOL && p[0] <= T[0] + MERGE_TOL && p[0] > RUN_XB + MERGE_TOL;
        if (onOut || onBullet || onLine) out = append(out, e);
    }
    return qUnion(out);
}

// the solid runner: profile prism, plan nose, outer rounds, bed chamfer, rail heads, click dimples
export function runnerBody(context is Context, id is Id, tilt is number, car is number) returns map
{
    stage(context, "runner " ~ tilt ~ ": profile");
    const P = runnerProfile(tilt, car);
    var body = polyPrism(context, id + "pf", vector(RUN_XB, 0, 0), vector(0, 1, 0), vector(0, 0, 1), P, undefined, RUN_W);
    stage(context, "runner " ~ tilt ~ ": plan nose");
    cutAway(context, id + "np", body, noseCutter(context, id + "nc"), "runner " ~ tilt ~ " plan nose");
    stage(context, "runner " ~ tilt ~ ": outer rounds");
    const outer = faceOn(context, body, vector(RUN_XO, 0, 0), vector(1, 0, 0));
    if (nOf(context, outer) != 1) throw regenError("runner " ~ tilt ~ ": outboard face not found (" ~ nOf(context, outer) ~ ")");
    const walls = sideWallEdges(context, body);
    // ONE radius for the whole outer loop (the loop is one tangent chain: Onshape will not fillet part of it, smoke 3), RUN_R_OUTER.
    // d13 clamps per location; RUN_R_OUTER is d13's smallest, and on chin runners also <= R_PROF_CONVEX (the chin's R4 profile arcs:
    // R6 / R5.5 failed in Onshape, R4 built in smoke 1). DEVIATION rows in fsequiv. Below it = a visible warning (R_MIN), except on
    // chin runners: the chin is in the child's leg band (owner rule R8-10, DEV-6), so a failed round there is a kit error (guardFail).
    const chin = CAR_O[car][tiltIx(tilt)] > 0;
    var r = RUN_R_OUTER[car][tiltIx(tilt)];
    if (chin)
    {
        try { roundTry(context, id + "ro", walls, [r], "runner " ~ tilt ~ " outer edges (chin runner)"); }
        catch (e) { guardFail(context, "runner " ~ tilt ~ " outer edges (chin runner, leg band): R" ~ r ~ " failed: " ~ toString(e)); }
    }
    else
        r = roundTry(context, id + "ro", walls, [r, R_MIN], "runner " ~ tilt ~ " outer edges");
    stage(context, "runner " ~ tilt ~ ": bed chamfer");
    const bed = faceOn(context, body, vector(RUN_XB, 0, 0), vector(-1, 0, 0));
    bedChamfer(context, id + "bc", edgesOf(bed), BED_CHAMFER_DEG, "runner " ~ tilt);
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

// (x, z) section of a pocket layer z0..z1 open at the bed side x = xa, its outboard end at xe a TENT (peak +x = up in print,
// flanks TD_BETA from +x, i.e. 50 deg from the bed): no flat ceiling in print (round 13 lane A print fix)
export function tentPts(xa is number, xe is number, z0 is number, z1 is number) returns array
{
    const zm = (z0 + z1) / 2;  const hh = (z1 - z0) / 2;
    return [pt(xa, z0, 0, 0), pt(xe, z0, 0, 0), pt(xe + hh * tanD(RIGHT_ANGLE - TD_BETA), zm, 0, 0), pt(xe, z1, 0, 0), pt(xa, z1, 0, 0)];
}
// lock stations (LOCK_RUNNER_Y): Ø6.6 teardrop bore, Ø13 x 3 teardrop flare at the top, washer + nut pocket from the INNER face
// (nut layer NUT_SLOT_Y wide: the flats bear; 2 crush ribs keep the nut in when the runner is turned).
// Round 13 cap15 (d13 lock_cutters): under a rail head the bore teardrop is capped at BORE_CAP above BORE_CAP_Z (full below)
// and the flare at FLARE_CAP; the station with no head keeps the full bore and the FLARE_CAP_OPEN flare.
export function lockTools(context is Context, id is Id) returns Query
{
    var tl = [];
    var k = 0;
    const up = vector(1, 0, 0);
    const xa = RUN_XB - NUT_POCKET_OVERRUN;
    const hw = WASHER_SLOT_Y / 2;  const nh = NUT_SLOT_Y / 2;
    for (var y in LOCK_RUNNER_Y)
    {
        const zt = railTopAt(y);
        const head = zt > EPS;
        const sid = id + ("s" ~ k);
        const zb = NUT_BOT_Z - BORE_BELOW_NUT;
        if (head)
        {
            tl = append(tl, tdPrism(context, sid + "b", vector(RUN_X, y, BORE_CAP_Z), vector(RUN_X, y, zb), M6_BORE / 2, up, 0));
            tl = append(tl, tdPrism(context, sid + "bc", vector(RUN_X, y, zt + OVR), vector(RUN_X, y, BORE_CAP_Z - OVR), M6_BORE / 2, up, BORE_CAP));
        }
        else tl = append(tl, tdPrism(context, sid + "b", vector(RUN_X, y, zt + OVR), vector(RUN_X, y, zb), M6_BORE / 2, up, 0));
        tl = append(tl, tdPrism(context, sid + "f", vector(RUN_X, y, zt + OVR), vector(RUN_X, y, zt - FLARE[1]), FLARE[0] / 2, up, head ? FLARE_CAP : FLARE_CAP_OPEN));
        tl = append(tl, xzPrism(context, sid + "w", 0, y - hw, tentPts(xa, RUN_X + hw, NUT_TOP_Z - WASHER_T, NUT_TOP_Z), 2 * hw));
        const nut = xzPrism(context, sid + "n", 0, y - nh, tentPts(xa, RUN_X + NUT_HEX_END, NUT_BOT_Z, NUT_BOT_Z + NUT_H), 2 * nh);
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

// spool stations: Ø21 spot face (deep teardrop well on tilt runners so the bolt stays short) + Ø6.6 bore through + the pill
// socket for the spool key (round 13), aligned to the runner bottom face (car-horizontal at every tilt), drafted SOCKET[4]
export function spoolTools(context is Context, id is Id, tilt is number) returns Query
{
    if (SPOOL_AXIS_CAR) guardFail(context, "SPOOL_AXIS_CAR = true (car-vertical spool bores) is not built: MISSING_CONSTANTS question");
    var tl = [];
    var k = 0;
    const up = vector(1, 0, 0);
    const a = (SOCKET[0] - SOCKET[1]) / 2;
    const tv = carBack(tilt);  const nin = carUp(tilt);
    for (var y in SPOOL_Y)
    {
        const zt = railTopAt(y);
        const well = max(SPOT_DEPTH, -zBot(tilt, y) - SPOOL_GRIP);
        tl = append(tl, tdPrism(context, id + ("w" ~ k), vector(RUN_X, y, zt + OVR), vector(RUN_X, y, zt - well), SPOT_D / 2, up, WELL_CAP));
        tl = append(tl, tdPrism(context, id + ("b" ~ k), vector(RUN_X, y, zt + OVR), vector(RUN_X, y, zBot(tilt, y - SPOT_D / 2) - OVR), M6_BORE / 2, up, 0));
        const c = vector(RUN_X, y, zBot(tilt, y));
        const h0 = -OVR;  const h1 = SOCKET[2] + SOCKET[3];          // heights along the bottom-face normal (0 = the face)
        const w0 = (SOCKET[1] + 2 * SOCKET[3]) / 2 - (h0 + SOCKET[5]) * tanD(SOCKET[4]);
        const w1 = (SOCKET[1] + 2 * SOCKET[3]) / 2 - (h1 + SOCKET[5]) * tanD(SOCKET[4]);
        tl = append(tl, polyLoft(context, id + ("k" ~ k), c + nin * h0, pillTdPts(a, w0), c + nin * h1, pillTdPts(a, w1), vector(1, 0, 0), tv));
        k += 1;
    }
    return qUnion(tl);
}

// bays [y0, y1] minus the keep intervals K ([k0, k1] each)
export function splitBays(bays is array, K is array) returns array
{
    var out = bays;
    for (var kk in K)
    {
        var nx = [];
        for (var b in out)
        {
            if (kk[1] <= b[0] || kk[0] >= b[1]) { nx = append(nx, b);  continue; }
            if (kk[0] > b[0]) nx = append(nx, [b[0], kk[0]]);
            if (kk[1] < b[1]) nx = append(nx, [kk[1], b[1]]);
        }
        out = nx;
    }
    return out;
}

// relief windows (15/30 deg; 0 deg has the belly): the profile minus the keep zones, OPENED by WIN_R (d13: every point covered by
// a 2 WIN_R disc, so never a finger trap through the 30 mm runner). Polygons in (y, z); [] at 0 deg. Round 12/13 keeps: a solid post
// WIN_POST under the -33.4 lock station; small-car chin runners keep the seat-edge zone ye - CHIN_KEEP[0] .. ye + CHIN_KEEP[1].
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
    var keeps = [WIN_POST];
    if (o > 0) keeps = append(keeps, [CHAIR_FRONT_Y + o - CHIN_KEEP[0], CHAIR_FRONT_Y + o + CHIN_KEEP[1]]);
    bays = splitBays(bays, keeps);
    var out = [];
    for (var c in bays)
    {
        const y0 = c[0];  const y1 = min(c[1], WIN_TAIL_Y);
        if (y1 - y0 < 2 * WIN_R) continue;
        var P = rectPts(y0, -BIG, y1, WIN_BAND_Z, 0);
        P = clipHalf(P, t, -1, -(zb0 + WIN_FLANGE), 0);                           // solid bottom strip
        P = clipHalf(P, fw[1], fw[2], noseD(tilt) - WIN_NOSE_KEEP, 0);            // solid nose
        if (size(P) < MIN_POLY) continue;
        // d13 runner_window12: the window is the region OPENED by WIN_R (every point covered by a 2 WIN_R disc: no finger trap,
        // corners R WIN_R; a part too thin for the disc, e.g. the 8.2 end against the WIN_POST keep, is dropped, not squeezed)
        const R = openConvex(P, WIN_R);
        if (size(R) < MIN_POLY || polyArea(R) < WIN_MIN_AREA) continue;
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

// small-car chin runners (round 13): CHIN_RELIEF[2] relief under the runner across the seat front corner ye (full width)
export function chinRelief(context is Context, id is Id, tilt is number, car is number) returns Query
{
    const ye = CHAIR_FRONT_Y + CAR_O[car][tiltIx(tilt)] + CHIN_RELIEF[0];
    return boxW(context, id, vector(RUN_XB - OVR, ye - CHIN_RELIEF[1], -BIG), vector(RUN_XO + OVR, ye + CHIN_RELIEF[1], zBot(tilt, ye - CHIN_RELIEF[0]) + CHIN_RELIEF[2]));
}

// ONE runner: side +1 geometry, mirrored for side -1. Chair frame, position 0 (the layout moves it). No labels.
// Returns { body, r (outer round built), windows (count), info (text) }.
export function buildRunner(context is Context, id is Id, tilt is number, car is number, side is number) returns map
{
    const rb = runnerBody(context, id + "bd", tilt, car);
    const body = rb.body;
    stationCuts(context, id, body, tilt);
    const nw = reliefCuts(context, id, body, tilt, car);
    if (side < 0) opTransform(context, id + "mi", { "bodies" : body, "transform" : mirX() });
    return { "body" : body, "r" : rb.r, "windows" : nw,
             "info" : "runner " ~ tilt ~ " deg side " ~ side ~ ": outer R" ~ rb.r ~ ", " ~ nw ~ " window(s)" };
}
// the lock + spool stations (split out of buildRunner so the MCP stubs stay <= 30 KB; same order and ids)
export function stationCuts(context is Context, id is Id, body is Query, tilt is number)
{
    stage(context, "runner " ~ tilt ~ ": lock stations");
    cutAway(context, id + "lk", body, lockTools(context, id + "lt"), "runner lock stations");
    stage(context, "runner " ~ tilt ~ ": spool stations");
    cutAway(context, id + "sc", body, spoolTools(context, id + "st", tilt), "runner spool stations");
}
// chin relief, windows (+ mouth rounds) and the tail zip slot; returns the window count (split out of buildRunner, same logic)
export function reliefCuts(context is Context, id is Id, body is Query, tilt is number, car is number) returns number
{
    // round 13: no tack recess at -58.4 (the rear tack goes down the rear spool bore, chair off)
    if (CAR_O[car][tiltIx(tilt)] > 0)
    {
        stage(context, "runner " ~ tilt ~ ": chin relief");
        cutAway(context, id + "cr", body, chinRelief(context, id + "ct", tilt, car), "runner chin relief");
    }
    stage(context, "runner " ~ tilt ~ ": windows");
    const wins = windowPolys(tilt, car);
    var wt = [];
    var used = [];
    for (var i = 0; i < size(wins); i += 1)
    {
        try { cornerData(wins[i], "w" ~ i); }
        catch (e) { guardFail(context, "runner " ~ tilt ~ " window " ~ i ~ ": WIN_R corners do not fit (" ~ toString(e) ~ ")"); }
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
        if (size(we) == 0) guardFail(context, "runner " ~ tilt ~ ": window mouth edges not found (mouths would be left sharp)");
        try { roundTry(context, id + "wr", qUnion(we), [R_MIN], "runner " ~ tilt ~ " window mouths"); }
        catch (e) { guardFail(context, "runner " ~ tilt ~ ": window mouths not rounded R" ~ R_MIN ~ " (" ~ toString(e) ~ ")"); }
    }
    stage(context, "runner " ~ tilt ~ ": tail zip slot");
    cutAway(context, id + "zc", body, zipTools(context, id + "zt", tilt), "runner tail zip slot");
    return size(used);
}
