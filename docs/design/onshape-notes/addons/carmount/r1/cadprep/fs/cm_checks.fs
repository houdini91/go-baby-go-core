FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
//@cm-import cm_chairmods
//@cm-import cm_back

// ================================================================================================================
// cm_checks: (1) STATIC checks from the constants alone (no geometry: run in the stub in < 1 s, cheap to re-run when
// round 12 lands); (2) a light runtime clash report (overlap volumes by subtraction on copies, never evCollision).
// Heavy checks (trap probe, pinch, strength, print audit) stay LOCAL on the exported STLs (skill: references/checks.md).
// A FAIL here is a DESIGN finding: reported (feature warning / stub println), never "fixed" in CAD (skill §0).
// ================================================================================================================

export function row(nm is string, ok, val, lim is string, note is string) returns map
{
    return { "name" : nm, "ok" : ok, "text" : nm ~ ": " ~ (ok == undefined ? "INFO" : (ok ? "PASS" : "FAIL")) ~ " " ~ toString(val) ~ " (" ~ lim ~ ") " ~ note };
}
export function inHead(a is number, b is number, m is number) returns boolean
{
    for (var h in RAIL_HEADS_Y) if (a >= h[0] + m - EPS && b <= h[1] - m + EPS) return true;
    return false;
}
export function clearOfHeads(a is number, b is number, m is number) returns boolean
{
    for (var h in RAIL_HEADS_Y) if (b > h[0] - m + EPS && a < h[1] + m - EPS) return false;
    return true;
}

export function staticChecks() returns array
{
    var R = [];
    // teeth: held under a head at every position, clear of the heads at the drop
    for (var t in TEETH_Y)
    {
        for (var p in POSITIONS)
            R = append(R, row("teeth " ~ toString(t) ~ " held at +" ~ p, inHead(t[0] - p, t[1] - p, HOLD_MARGIN[0]), [t[0] - p, t[1] - p], ">= " ~ HOLD_MARGIN[0] ~ " inside a head", ""));
        R = append(R, row("teeth " ~ toString(t) ~ " pass at the drop", clearOfHeads(t[0] - POS_DROP, t[1] - POS_DROP, HOLD_MARGIN[1]), [t[0] - POS_DROP, t[1] - POS_DROP], ">= " ~ HOLD_MARGIN[1] ~ " clear of the heads", ""));
    }
    // click dimples = tooth centres at each position, inside the straight part of a head
    var want = [];
    for (var t in TEETH_Y) for (var p in POSITIONS) want = append(want, (t[0] + t[1]) / 2 - p);
    var okC = size(want) == size(CLICK_Y);
    for (var w in want) { var f = false;  for (var c in CLICK_Y) if (abs(c - w) < MERGE_TOL) f = true;  okC = okC && f; }
    R = append(R, row("click dimples at the tooth centres", okC, CLICK_Y, "want " ~ toString(want), ""));
    var okD = true;
    for (var c in CLICK_Y) okD = okD && inHead(c - DIMPLE_R, c + DIMPLE_R, RAIL_LEADIN);
    R = append(R, row("dimples in the straight rail", okD, CLICK_Y, "inside a head past the lead-in", ""));
    R = append(R, row("click engages", CLICK_BUMP_H > RAIL_C + EPS, CLICK_BUMP_H, "> slide clearance " ~ RAIL_C, "bump height vs the per-side clearance: equal = no interference = no click (unless the chair is pushed to one side)"));
    // lock holes line up at every position; the rail is cut over the spool bolts
    var okL = true;
    for (var p in POSITIONS) for (var y in LOCK_CHAIR_Y) { var f = false;  for (var r in LOCK_RUNNER_Y) if (abs(y - p - r) < MERGE_TOL) f = true;  okL = okL && f; }
    R = append(R, row("lock holes line up at 0 / +25", okL, LOCK_RUNNER_Y, "chair - pos in runner set", ""));
    var okS = true;
    for (var y in SPOOL_Y) okS = okS && clearOfHeads(y - SPOT_D / 2, y + SPOT_D / 2, 0);
    R = append(R, row("rail clear of the spool spot faces", okS, SPOOL_Y, "no head over Ø" ~ SPOT_D, ""));
    // chair pan ligaments along each runner line: lock counterbores, access holes, today's other holes (fill envelope)
    var holes = [];
    for (var y in LOCK_CHAIR_Y) holes = append(holes, [y, CB_D]);
    for (var y in ACCESS_Y) holes = append(holes, [y, ACCESS_D]);
    for (var y in CHAIR_HOLE_TODAY_Y) { var used = false;  for (var yl in LOCK_CHAIR_Y) if (abs(yl - y) < CB_D / 2) used = true;  if (!used) holes = append(holes, [y, CHAIR_FILL[0]]); }
    var lig = BIG;
    for (var i = 0; i < size(holes); i += 1) for (var j = i + 1; j < size(holes); j += 1)
        lig = min(lig, abs(holes[i][0] - holes[j][0]) - (holes[i][1] + holes[j][1]) / 2);
    R = append(R, row("chair pan ligament (min)", lig >= LIG_MIN - EPS, r1(lig), ">= " ~ LIG_MIN, "counterbores / access / today's holes on one line"));
    // runner ligaments: washer pocket vs spool spot face, along y
    var ligR = BIG;
    for (var y in LOCK_RUNNER_Y) for (var s in SPOOL_Y) ligR = min(ligR, abs(y - s) - WASHER_SLOT_Y / 2 - SPOT_D / 2);
    R = append(R, row("runner ligament lock pocket / spool well", ligR >= LIG_MIN - EPS, r1(ligR), ">= " ~ LIG_MIN, ""));
    // kit-off traps in the runner lock bores (Ø6.6 part below the flare, down to the washer pocket)
    for (var y in LOCK_RUNNER_Y)
    {
        const d = railTopAt(y) - FLARE[1] - NUT_TOP_Z;
        const trap = M6_BORE >= TRAP[0] && M6_BORE <= TRAP[1] && d >= TRAP[2];
        R = append(R, row("trap lock bore y " ~ y, !trap, r1(d), "Ø" ~ M6_BORE ~ " deeper than " ~ TRAP[2] ~ " is a trap", ""));
    }
    R = append(R, row("windows never trap", WIN_MIN_H >= TRAP[1] - EPS, WIN_MIN_H, ">= " ~ TRAP[1], "round12 d12 filters > 11"));
    for (var W in LAYER_WIN)
        R = append(R, row("layer window " ~ 2 * W[1] ~ " wide", 2 * W[1] < TRAP[0] || 2 * W[1] >= TRAP[1], 2 * W[1], "< " ~ TRAP[0] ~ " or >= " ~ TRAP[1], ""));
    R = append(R, row("zip slots below the trap band", ZIP_TAIL[2] < TRAP[0] && 2 * FOOT_ZIP[2] < TRAP[0], [ZIP_TAIL[2], 2 * FOOT_ZIP[2]], "< " ~ TRAP[0], ""));
    // lock bolt: tip inside the nut; parked bolt resting on the detent is clear of the channel
    const tip = UNDER_HEAD - LOCK_BOLT_L;
    R = append(R, row("lock bolt M6x" ~ LOCK_BOLT_L ~ " tip inside the nut", tip >= NUT_BOT_Z - EPS && tip <= NUT_TOP_Z - WASHER_T - EPS, r1(tip), "nut z " ~ r1(NUT_BOT_Z) ~ ".." ~ r1(NUT_TOP_Z - WASHER_T), "owner rule: screw tips end inside the nut"));
    R = append(R, row("parked bolt tip above the channel", PARK_DETENT[1] >= CHANNEL_H + EPS, PARK_DETENT[1], ">= channel " ~ CHANNEL_H, "lift " ~ r1(PARK_DETENT[1] - tip) ~ " (D-cm-050: about " ~ PARK_LIFT ~ ")"));
    // tacks: one screw at every tilt reaches the seat; the head passes the Ø13 hole and sits in the flare (0 deg)
    for (var tilt in TILTS)
    {
        const flat = abs(tilt) < EPS;
        const zh = flat ? railTopAt(ACCESS_Y[0]) - FLARE[1] : zBot(tilt, ACCESS_Y[0]) + TACK_RECESS[2];
        const embed = zBot(tilt, ACCESS_Y[0]) - (zh - TACK[1]);
        R = append(R, row("tack " ~ TACK[0] ~ "x" ~ TACK[1] ~ " bite at " ~ tilt, embed >= TACK_EMBED_MIN - EPS, r1(embed), ">= " ~ TACK_EMBED_MIN, flat ? "head on the flare floor" : "head in the recess (through window W1)"));
    }
    R = append(R, row("tack head passes", TACK[2] <= ACCESS_D - EPS && TACK[2] <= FLARE[0] - EPS && TACK[2] <= TACK_RECESS[0] - EPS, TACK[2], "< access Ø" ~ ACCESS_D ~ ", flare Ø" ~ FLARE[0] ~ ", recess Ø" ~ TACK_RECESS[0], ""));
    // back: the chair slides POSITIONS[1] along its OWN y (tilted): the key moves p*cos(tilt) toward the seat back
    for (var tilt in TILTS)
    {
        const p = POSITIONS[size(POSITIONS) - 1];
        var lay = 0;
        for (var t in LAYERS) if (abs(t - p) < EPS) lay = t;
        const gap = p * cosD(tilt) - lay;
        R = append(R, row("back gap at +" ~ p ~ ", " ~ tilt ~ " deg", gap >= -EPS && gap <= BACK_GAP_MAX + EPS, r1(gap), "0.." ~ BACK_GAP_MAX ~ " (< 0 = the layer is too thick: the chair stops short)",
                          "the key also rises " ~ r1(p * sinD(tilt)) ~ " against the stack"));
    }
    // stack order: part j behind part i docks only if j's front tongue lane is in i's rear sockets <=> t_i < t_j
    var okO = true;
    for (var i = 0; i < size(LAYERS); i += 1)
        for (var j = 0; j < size(LAYERS); j += 1)
        {
            if (i == j) continue;
            var fits = false;
            for (var s in LAYER_CODE[1][i]) if (s == LAYER_CODE[0][j]) fits = true;
            okO = okO && (fits == (LAYERS[i] < LAYERS[j]));
        }
    var okF = true;
    for (var i = 0; i < size(LAYERS); i += 1) { var f = false;  for (var s in LAYER_CODE[1][i]) if (s == size(LANE[0]) - 1) f = true;  okF = okF && f; }
    R = append(R, row("stack ascending only, foot behind any layer", okO && okF, LAYER_CODE, "domino lanes", ""));
    for (var tilt in TILTS) { var ok = true;  try { stackSeq(CAR_STACK[0][tiltIx(tilt)] + POSITIONS[size(POSITIONS) - 1]); } catch (e) { ok = false; }
        R = append(R, row("stack for +25 buildable at " ~ tilt, ok, LAYERS, "", "")); }
    // print + envelope
    R = append(R, row("nut pocket bridge", NUT_SLOT_Y <= BRIDGE_MAX + EPS, NUT_SLOT_Y, "<= " ~ BRIDGE_MAX, ""));
    R = append(R, row("chair channel roof bridge (pan-down print)", 2 * SLOT_HW <= BRIDGE_MAX + EPS, 2 * SLOT_HW, "<= " ~ BRIDGE_MAX, "ID idea 9: OPEN (peaked roof or print orientation)"));
    R = append(R, row("kit |x|", RUN_XO <= KIT_X_MAX && FOOT[2] + FOOT[3] / 2 <= KIT_X_MAX, max(RUN_XO, FOOT[2] + FOOT[3] / 2), "<= " ~ KIT_X_MAX, ""));
    R = append(R, row("nut fits the snug pocket", NUT_AF <= NUT_SLOT_Y - EPS, [NUT_AF, NUT_SLOT_Y], "AF < pocket", "flats bear; crush ribs hold it"));
    R = append(R, row("spool boss fits the hole saw", SPOOL_BOSS[0] - 2 * SPOOL_BOSS[1] < HOLE_SAW, SPOOL_BOSS[0] - 2 * SPOOL_BOSS[1], "< Ø" ~ HOLE_SAW, ""));
    R = append(R, row("chin / nose edge round", undefined, R_NOSE, "info", "TODO: the runner edge round is one radius (R_GEN) everywhere; R_NOSE on the chin is not built yet"));
    const lip = lipPts(0);
    R = append(R, row("chair tooth lip (z top)", undefined, r1(lip[2][1]), "info", "45 deg lip: thin tooth, re-prove the hold-down (ID idea 1 kill check)"));
    R = append(R, row("spool axis vs runner bore", undefined, SPOOL_AXIS_CAR ? "car" : "chair z", "info", "spools are placed car-vertical: at 15/30 deg the axes differ by the tilt"));
    return R;
}
export function checkText(R is array, onlyFails is boolean) returns string
{
    var s = "";  var nf = 0;
    for (var r in R) { if (r.ok == false) nf += 1;  if (!onlyFails || r.ok == false) s = s ~ r.text ~ "\n"; }
    return "STATIC CHECKS: " ~ nf ~ " FAIL of " ~ size(R) ~ "\n" ~ s;
}
// runtime: overlap volume of each [label, a, b]; > 0 is reported
export function clashText(context is Context, id is Id, pairs is array) returns string
{
    var s = "";  var k = 0;
    for (var p in pairs)
    {
        const v = overlapVol(context, id + ("o" ~ k), p[1], p[2]);
        s = s ~ "CLASH " ~ p[0] ~ ": " ~ roundToPrecision(v, 1) ~ " mm3" ~ (v > MERGE_TOL ? " <-- " : "") ~ "\n";
        k += 1;
    }
    return s;
}
