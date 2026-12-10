#!/usr/bin/env python3
"""carmount CAD prep: HANDOFF/constants.json -> cm_constants.fs (+ MISSING_CONSTANTS.md).

Re-run when round 12 rewrites round8/HANDOFF/constants.json:
    python3 gen_constants.py                       # default json, writes cm_constants.fs + MISSING_CONSTANTS.md
    python3 gen_constants.py --json <file>         # another constants.json
    python3 gen_constants.py --strict              # exit 1 if ANY constant still comes from the provisional table
Exit codes: 0 ok; 1 strict and provisional values used; 2 a REQUIRED key is missing / malformed (loud, nothing written).

Resolution per FS constant, in this order:
  1. constants.json (first alias path that holds a usable value; {"value": ...} wrappers and descriptive strings handled)
     - STALE: a round-11 value that a CLOSED decision superseded (D-cm-050) is replaced by the decision value and reported.
  2. the PROVISIONAL table below (each value cites where it comes from: round12/work/d12.py in progress, d11.py, kit8.py,
     NOTES.md, chair_mesh measurement, place() estimates) -> listed in MISSING_CONSTANTS.md for the design lead.
  3. REQUIRED with no provisional value -> exit 2.
All lengths mm, angles deg, unitless in FS (helpers multiply by millimeter), exactly like the r5c side-pad FS.
Python 3 stdlib only. Writes only next to this file."""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_JSON = os.path.abspath(os.path.join(HERE, '../../round8/HANDOFF/constants.json'))
D12 = 'round12/work/d12.py L (in progress, 2026-12-04)'
D11 = 'round11/work/d11.py'
K8 = 'round8/work/kit8.py K'
PL = 'round8/work/build11.place() ESTIMATE car shells, run 2026-12-04'


def tilt_poly_rail(root, top, h, flank):
    """45 deg lip + straight top (D-cm-050 #6): [(x, z)], x across the rail, z up from the runner top; -0.5 = overlap into the runner"""
    lip = (top - root) / 2.0 * math.tan(math.radians(flank))
    if lip > h + 1e-9:
        raise SystemExit('RAIL: flank %.1f deg cannot reach the top width within h %.1f' % (flank, h))
    r, t = root / 2.0, top / 2.0
    return [[-r, -0.5], [r, -0.5], [r, 0.0], [t, round(lip, 4)], [t, h], [-t, h], [-t, round(lip, 4)], [-r, 0.0]]


# ----------------------------------------------------------------------------------------------- the spec
# (name, json alias paths, provisional value or None (= REQUIRED), cite, unit, why, question for the design lead or '')
R = []
def c(name, src, prov, cite, unit, why, ask=''):
    R.append(dict(name=name, src=src, prov=prov, cite=cite, unit=unit, why=why, ask=ask))

# --- layout from constants.json (REQUIRED in round 11 already)
c('TILTS', ['TILTS'], None, '', 'deg', 'the three runner / key tilts (D-cm-045 #13)')
c('POSITIONS', ['POSITIONS'], None, '', 'mm', 'chair positions on the fixed runners (0 / +25 forward)')
c('RAIL_ROOT', ['RAIL_DOVETAIL.root', 'RAIL.root', 'RAIL_PROFILE.root'], None, '', 'mm', 'rail width at the runner top')
c('RAIL_TOP', ['RAIL_DOVETAIL.top', 'RAIL.top', 'RAIL_PROFILE.top'], None, '', 'mm', 'rail width at its top (under the chair lips)')
c('RAIL_H', ['RAIL_DOVETAIL.h', 'RAIL.h', 'RAIL_PROFILE.h'], None, '', 'mm', 'rail height above the runner top')
c('RAIL_C', ['RAIL_DOVETAIL.clearance', 'RAIL.clearance', 'RAIL_PROFILE.clearance'], None, '', 'mm', 'slide clearance per side (chair slot = rail + this)')
c('RAIL_LEADIN', ['RAIL_DOVETAIL.leadin', 'RAIL.leadin'], None, '', 'mm', 'tapered entry at the front of each rail head (the teeth enter here)')
c('RAIL_HEADS_Y', ['RAIL_HEADS_Y'], None, '', 'mm', 'rail heads A/B (runner y); open ahead of A (TF drop), break over the front spool bolt, B stops before the rear spool')
c('TEETH_Y', ['TEETH_CHAIR_Y'], None, '', 'mm', 'chair teeth TF/TR (chair y), 18 long; held under the heads at 0/+25, pass the gaps at the drop')
c('CLICK_Y', ['CLICK_DIMPLES_Y'], None, '', 'mm', 'click dimples in the rail flanks = tooth centres at 0 / +25')
c('SPOOL_Y', ['SPOOL_Y'], None, '', 'mm', 'spool stations (runner y)')
c('LOCK_CHAIR_Y', ['LOCK_CHAIR_Y'], None, '', 'mm', 'chair M6 lock holes on the flat pan (-33.4 is today\'s hole)')
c('LOCK_RUNNER_Y', ['LOCK_RUNNER_Y'], None, '', 'mm', 'runner lock stations: pos 0 uses -33.4/-8.4, +25 uses -58.4/-33.4')
c('ACCESS_Y', ['ACCESS_Y'], None, '', 'mm', 'Ø13 pan access holes = tack points (rear tack through the spare lock bore -58.4, front through the spool bore 16)')
c('R_GEN', ['R.general'], None, '', 'mm', 'general outer round on the runner')
c('RUN_R_OUTER', ['RUNNER.r_outer'], [[4.0, 4.0, 4.0], [5.0, 6.0, 6.0], [5.0, 6.0, 6.0]], 'round13/work/d13.py outer_round_min (constants13 CAD)', 'mm',
  'outer-loop round of the runner per car x tilt: d13 rounds R_GEN (R_NOSE on the chin), clamped by the local section thickness; the FS rounds the whole loop (one tangent chain) with ONE radius = d13\'s smallest, down to 0.5, and on chin runners <= 4 (d13.fs_outer_round: what Onshape builds, smokes 1-3; DEVIATION rows in fsequiv)')
c('R_NOSE', ['R.nose_chin'], None, '', 'mm', 'nose / chin round (child-leg reach)')
c('R_MIN', ['R.min'], None, '', 'mm', 'minimum round on any finger-reachable edge (owner rule)')

# --- provisional (not in round-11 constants.json); D-cm-050 values from round 12 d12.py where it already has them
c('RAIL_FLANK_DEG', ['RAIL_DOVETAIL.flank_deg', 'RAIL.flank_deg', 'RAIL_PROFILE.flank_deg'], 45.0, 'D-cm-050 #6; ' + D12 + ' rail_prof', 'deg', '45 deg lip then straight top: prints on the side without support on the sliding face')
c('RAIL_TAIL_TAPER', ['RAIL_DOVETAIL.tail_taper', 'RAIL.tail_taper'], 3.0, D12 + ' rail_heads (rear end taper 3)', 'mm', 'rear end of each head tapers (no square, child-reachable rail end)')
c('RAIL_TAPER_SCALE', ['RAIL_DOVETAIL.taper_scale'], [0.62, 0.6], D11 + ' rail_heads b = a*[0.62, 0.6]', '-', 'end-section scale (x, z) of the lead-in / tail taper lofts')
c('DIMPLE_R', ['CLICK.dimple_r', 'CLICK_DIMPLES.r'], 1.5, D12 + ' rail_heads', 'mm', 'click dimple sphere radius')
c('DIMPLE_X_OFF', ['CLICK.dimple_x_off'], 1.1, D12 + ' rail_heads (xc +- (9 + 1.1))', 'mm', 'rail dimple sphere centre x, from the rail top half-width (round 13: on the 45 deg flank normal at its midpoint, 0.6 deep)')
c('DIMPLE_Z', ['CLICK.dimple_z'], 4.5, D12 + ' rail_heads', 'mm', 'rail dimple sphere centre height (round 13: below the 45 deg flank midpoint along its normal)')
c('CLICK_BUMP_H', ['CLICK.bump_h'], 0.4, 'round11 constants.json CLICK_DIMPLES_Y.why (0.4 bump on the tooth)', 'mm', 'bump on the chair tooth that drops into the dimple', 'Bump shape on the tooth is not drawn anywhere (sphere R1.5 0.4 proud assumed).')
c('CHANNEL_H', ['CHANNEL_H', 'CHAIR_CHANNEL.h'], 6.4, D11 + ' L channel_h', 'mm', 'chair channel height = rail 6 + 0.4')
c('CHANNEL_Y', ['CHAIR_CHANNEL.y'], [-100.0, 125.0], D12 + ' chair12 slot along_y(-100, 125)', 'mm', 'channel runs through the base front to back')
c('TOOTH_LEADIN', ['CHAIR_CHANNEL.tooth_leadin'], 1.5, 'NEW (cadprep): 45 deg lead-in on the tooth ends', 'mm', 'tooth ends meet the rail head lead-in', 'Tooth end lead-in not specified anywhere; 1.5 x 45 deg assumed.')
c('RUN_X', ['RUN_X', 'RUNNER.x'], 45.0, D11 + ' XR; frame string in constants.json', 'mm', 'runner / rail centre |x|')
c('RUN_W', ['RUNNER.w'], 30.0, K8 + ' run_w', 'mm', 'runner width (inboard face = print bed)')
c('RUN_NOSE_Y', ['RUNNER.nose_y'], -88.0, K8 + ' run_nose', 'mm', 'uncut runner nose (the nose plane trims it per tilt)')
c('RUN_TAIL_Y', ['RUNNER.tail_y'], 118.0, K8 + ' run_tail', 'mm', 'runner tail')
c('RUN_H0', ['RUNNER.h0'], 16.0, K8 + ' run_h0 (D-cm-033 note: 16 fits washer + nut)', 'mm', 'runner height at the tail (0 deg height)')
c('BELLY', ['RUNNER.belly'], 1.0, K8 + ' belly', 'mm', '0 deg arched belly between the spool lands (rear), 0.8x ahead of the front land')
c('BELLY_FRONT', ['RUNNER.belly_front'], 0.8, K8 + ' runner_profile (0.8 x belly ahead of the front land)', 'mm', '0 deg front belly (only when nothing overhangs)')
c('CHIN_SHAPE', ['RUNNER.chin_shape'], [0.35, 6.0], K8 + ' runner_profile (flat third, nose at z -6)', '-/mm', '[flat fraction of the chin underside, nose bottom depth] small-car chin')
c('CHIN_NOSE', ['RUNNER.chin_nose'], [6.0, 10.0], K8 + ' runner_profile chin (yn + 6, -min(10, dep))', 'mm',
  '[y behind the nose, depth cap] the chin underside bends here into the nose (#27: the FS skipped this kit8 point; chin front was ~5 mm fuller)')
c('CHIN_NOSE_R', ['RUNNER.chin_nose_r'], 3.5, 'NEW (cadprep, #27 smoke 5): cornerData fit', 'mm',
  'side-view corner at (nose, -6) on chin runners: the largest that fits on the 6 mm nose face next to R_PROF_CONVEX (R4 + R4 did not, smoke 5); kit8 opens it by 4, FS within 0.27 (fsequiv)')
c('FIT_TILTS', ['FIT.tilts'], None, 'constants.json FIT_TABLE (D-cm-056, owner)', 'deg',
  'per car (CAR_KEYS order) the tilts the kit may be built at; buildKit refuses any other runner with a kit error before building')
c('NOSE_PLAN_R', ['RUNNER.nose_plan_r'], 15.0, 'round13/work/d13.py NOSE_PLAN_R (runner_plan)', 'mm',
  'plan-view (from above) nose: outboard front corner R15 bullet, inboard a line tangent to it at TD_BETA from the print-up axis (#27)')
c('NOSE_PLAN_SET', ['RUNNER.nose_plan_set'], 0.1, 'NEW (cadprep, #27): CAD robustness', 'mm',
  'the plan bullet sits this far behind the nose plane so the cut is never tangent to the profile nose face (d13: tangent; 0.1 deviation)')
c('BELLY_LAND', ['RUNNER.belly_land'], 24.0, K8 + ' runner_profile (spool +-24)', 'mm', 'flat land each side of a spool station before the belly starts')
c('NOSE_SKI', ['RUNNER.nose_ski'], [30.0, 5.0, 8.0, 7.0], K8 + ' runner_profile (o <= 0)', 'mm', '[length, lift, tip inset, tip z offset]: ski tip over the seat when nothing overhangs')
c('R_PROF_CONVEX', ['RUNNER.r_convex'], 4.0, K8 + ' runner_profile buffer(-4,+4)', 'mm', 'side-view convex corners')
c('R_PROF_CONCAVE', ['RUNNER.r_concave'], 8.0, K8 + ' runner_profile buffer(+8,-8)', 'mm', 'side-view concave corners (>= R_GEN so the edge fillet rolls through)')
c('R_PROF_SKI', ['RUNNER.r_ski'], 20.0, 'NEW (cadprep): smooth ski transition', 'mm', 'the gentle bottom-to-ski turn')
c('BED_CHAMFER', ['RUNNER.bed_chamfer', 'PRINT.bed_chamfer'], 1.0, K8 + ' bed_chamfer', 'mm', 'small chamfer at every bed edge (owner rule: chamfer, not fillet)')
c('CHIN_GAP', ['RUNNER.chin_gap'], 3.0, K8 + ' chin_gap', 'mm', 'chin back face ahead of the car seat edge')
c('NOSE_MARGIN', ['NOSE_CUT.margin'], 2.0, 'constants.json NOSE_CUT text (2 mm behind the chair front)', 'mm', 'runner nose plane, square to the car, this far behind the chair front')
c('CHAIR_FRONT_Y', ['CHAIR.front_y'], -90.0, 'chair_mesh base + arm rests min y (measured 2026-12-04)', 'mm', 'chair front (base and arm rests, z 0): the most-forward chair point at every tilt is (y -90, z 0)')
c('CHAIR_REAR_Y0', ['CHAIR.rear_y0'], 110.0, 'chair_mesh base max y at z<5 (110.0); round5 SHEAR', 'mm', 'chair rear plane y at z 0')
c('CHAIR_REAR_LEAN', ['CHAIR.rear_lean'], 0.0875, 'round5 chairmod SHEAR (y = 110 + 0.0875 z)', '-', 'rear plane lean dy/dz (about 5 deg)')
c('PAN_TOP_Z', ['CHAIR.pan_top'], 20.0, 'NOTES.md (seat pan 20 thick, z 0..20)', 'mm', 'seat pan top')
c('CHAIR_FIND_PT', ['CHAIR.find_pt'], [0.0, 0.0, 10.0], 'NOTES.md (pan solid at x 0, z 10)', 'mm', 'a point inside the derived base body only (findBase)')
c('CHAIR_HOLE_TODAY_Y', ['CHAIR_HOLES_TODAY_Y', 'CHAIR.holes_y'], [-33.4, 54.5], 'kit8 chair_m6_y; NOTES.md says (+-45, -33) and (+-45, 54)', 'mm', 'today\'s chair M6 holes at x +-CHAIR_HOLE_TODAY_X (round 13: all 4 filled; the chair mods probe reports the real centres)')
c('CHAIR_HOLE_TODAY_D', ['CHAIR.hole_d'], 6.3, 'NOTES.md', 'mm', 'today\'s chair hole Ø')
c('CHAIR_FILL', ['CHAIR.fill'], [21.6, 0.5, 19.9], D12 + ' chair12 (fill r 10.8, z 0.5..19.9)', 'mm', '[Ø, z0, z1] today\'s -33.4 hole + counterbore filled before the snug pocket is cut')
c('M6_BORE', ['M6.bore'], 6.6, K8 + ' m6_bore', 'mm', 'M6 clearance')
c('CB_D', ['LOCK.cb_d', 'LOCK_COUNTERBORE.d'], 20.4, 'D-cm-050 #1; ' + D12, 'mm', 'snug chair counterbore: the 2 Ø18 washers bear on its wall (round 13: Ø18.4)')
c('CB_DEPTH', ['LOCK.cb_depth', 'LOCK_COUNTERBORE.depth'], 6.6, 'D-cm-050 #1; ' + D12, 'mm', '2 washers 3.2 + ISO 7380 head 3.3 + 0.1: head flush')
c('WASHER_T', ['LOCK.washer_t'], 1.6, D12, 'mm', 'Ø18 washer thickness')
c('WASHERS', ['LOCK.washers'], 2, D12, '-', 'washers under each lock head')
c('PARK_LIFT', ['PARK.lift'], 20.0, 'D-cm-050 #2; ' + D12, 'mm', 'parked bolt lift')
c('PARK_DETENT', ['PARK.detent'], [6.4, 7.4, 5.8], D12 + ' detent (z0, z1, Ø)', 'mm', 'detent lip at the chair hole bottom: Ø5.8 below z 7.4 (the channel removes z < 6.4) holds a lifted bolt', 'Detent Ø5.8 on M6 threads: hold and release forces unproven (coupon).')
c('FLARE', ['FLARE', 'LOCK.flare'], [13.0, 3.0], 'D-cm-050 #14; ' + D12, 'mm', '[Ø, depth] flare at the top of each runner lock bore (trap fix + bolt finds the hole)')
c('NUT_TOP_Z', ['NUT_POCKET.top_z', 'LOCK.nut_top_z'], -6.0, D12 + ' zt_n (all tilts)', 'mm', 'top of the washer layer in the runner pocket (z)', 'Mech idea 1 said tilt runners get the nut 8 deeper; d12 keeps -6 at every tilt. Confirm.')
c('NUT_H', ['NUT_POCKET.nut_h'], 5.2, K8 + ' nut_h', 'mm', 'M6 nut height')
c('NUT_AF', ['NUT_POCKET.af'], 10.0, K8 + ' nut_af', 'mm', 'M6 nut across flats')
c('NUT_SLOT_Y', ['NUT_POCKET.nut_y'], 10.2, 'D-cm-050 #1; ' + D12, 'mm', 'nut layer width in y: the flats bear (no spin, carries shear)')
c('WASHER_SLOT_Y', ['NUT_POCKET.washer_y'], 20.6, D12, 'mm', 'washer layer width in y (Ø18 washer under the nut)')
c('NUT_HEX_END', ['NUT_POCKET.hex_end'], 5.9, D12 + ' (corner at xc + 5.77)', 'mm', 'pocket end past the bore axis (hex corner)')
c('NUT_POCKET_OVERRUN', ['NUT_POCKET.overrun'], 6.0, D12 + ' (xb - 6)', 'mm', 'tool runs this far outside the inner face')
c('NUT_RIB', ['NUT_POCKET.rib'], [0.3, 0.15], 'FORM_LANGUAGE crush ribs; r5c NUT_RIB', 'mm', '[rib r, interference] 2 crush ribs on the nut flats (nut stays when the runner is turned)')
c('BORE_BELOW_NUT', ['LOCK.bore_below'], 3.0, D12 + ' (zb_n - 3)', 'mm', 'clearance bore below the nut')
c('LOCK_BOLT_L', ['LOCK.bolt_l'], 25.0, 'BOM round11 says M6x30 "length to confirm in CAD"', 'mm', 'lock bolt length (ISO 7380 M6)', 'BOM lists M6 x 30: with the d12 pocket the tip ends 0.6 below the nut (rule: tip inside the nut). x25 ends inside. Pick.')
c('ACCESS_D', ['ACCESS.d'], 13.0, 'D-cm-046 #4', 'mm', 'pan access hole Ø')
c('TACK', ['TACK'], [4.5, 30.0, 9.0, 3.0], D12 + ' tack (d, L, head Ø, head h)', 'mm', 'one wood-screw type (pan head) for tacks and the foot')
c('SPOT_D', ['SPOOL_STATION.spot_d'], 21.0, K8 + ' spot_d', 'mm', 'spool-bolt spot face Ø (ISO 7380 + Ø18 washer flush)')
c('SPOT_DEPTH', ['SPOOL_STATION.spot_depth'], 5.2, K8 + ' spot_depth', 'mm', 'spot-face depth (0 deg)')
c('SPOOL_GRIP', ['SPOOL_STATION.grip'], 9.8, K8 + ' runner (well = max(spot, -zbot - 9.8))', 'mm', 'tilt runners: teardrop well so the spool bolt stays short')
c('WELL_CAP', ['SPOOL_STATION.well_cap'], 12.0, K8 + ' teardrop cap', 'mm', 'teardrop peak flattened at this distance (short bridge)')
c('SPOOL_AXIS_CAR', ['SPOOL_STATION.axis_car'], False, K8 + ' (bores along chair z); round 13 d13 spool13_sdf: the spool bore + nut follow the runner bore', '-', 'false = spool bores along chair z; round 13 resolved the mismatch: the spool bore + nut run along it, the boss / plate / key stay car-vertical')
c('WIN_BAND_Z', ['WINDOWS.band_z'], -20.0, 'D-cm-048/050 #7; ' + D12, 'mm', 'rail + nut band stays solid down to this z')
c('WIN_FLANGE', ['WINDOWS.flange'], 10.0, D12, 'mm', 'solid bottom strip')
c('WIN_SPOOL_KEEP', ['WINDOWS.spool_keep'], 15.0, D12, 'mm', 'solid +- around each spool well')
c('WIN_NOSE_KEEP', ['WINDOWS.nose_keep'], 12.0, D12, 'mm', 'solid nose (from the nose plane)')
c('WIN_TAIL_Y', ['WINDOWS.tail_y'], 81.0, D12 + ' keep sbox(81, ..)', 'mm', 'solid behind this y')
c('WIN_R', ['WINDOWS.r'], 7.0, 'round13/work/d13.py WIN_R (R7 opening; d12 had soften 6)', 'mm', 'pill-corner radius (d13: every window point is covered by a 14 disc)')
c('WIN_MIN_AREA', ['WINDOWS.min_area'], 150.0, D12, 'mm2', 'smaller pieces are dropped (reported)')
c('ZIP_TAIL', ['RUNNER.zip_tail'], [6.0, 12.0, 4.5], K8 + ' tail pill zip slot', 'mm', '[from tail, length x, width y] vertical zip slot (4.5 < 5.5: no trap)')
c('MARK_Y', ['MARKS'], [110.0, 85.0, 60.0], 'D-cm-050 #12; ' + D12 + ' marks', 'mm', 'position lines 0 / 25 / DROP: the chair rear-bottom edge (y 110 at z 0) lines up')
c('MARK_TXT', ['MARKS_TXT'], ['0', '25', 'DROP'], D12, '-', 'texts of the position lines')
c('MARK_LINE', ['MARKS_LINE'], [1.2, -12.0, -4.0, 2.2], D12 + ' runner_marks', 'mm', '[width, z0, z1, depth] engraved position line')
c('MARK_TXT_H', ['MARKS_TXT_H'], [3.6, 1.4], D12, 'mm', '[text height, gap to its line]')
c('LABEL_POS', ['LABELS.pos'], [30.0, -20.0, -8.0, -13.0], D12 + ' runner_marks', 'mm', '[label y, FRONT arrow y, z at 0 deg, z at 15/30 deg]')
c('LABEL_H', ['LABELS.h'], [4.0, 5.0], D12, 'mm', '[0 deg, 15/30 deg] label text height')
c('ARROW', ['LABELS.arrow'], [[10.0, 2.0, 4.0, 4.0], [12.0, 2.4, 5.0, 5.0]], D12 + ' arrow_poly', 'mm', '[length, shaft w, head w, head l] at 0 deg / tilt')
c('ENGRAVE_D', ['LABELS.depth'], 0.6, D12 + ' (emboss = 0.6 deep grooves)', 'mm', 'label depth (engraved; d12 engraves, the brief said embossed)', 'Labels: engraved (d12) or raised? Engraved assumed.')
c('FONT', ['LABELS.font'], 'OpenSans-Regular.ttf', 'r5c engrave()', '-', 'Onshape font file')
c('SPOOL_BOSS', ['SPOOL.boss'], [40.0, 0.25, 3.0, 2.0], K8 + ' boss_d, -0.25, cone_h, R2 top', 'mm', '[Ø, clearance per side, root cone h, top round]')
c('SPOOL_PLATE', ['SPOOL.plate'], [60.0, 8.0, 12.0, 2.5], K8 + ' plate, plate_t, corner 12, top R2.5', 'mm', '[size, thickness, corner R, top edge R]')
c('SPOOL_BOSS_H', ['SPOOL_BOSS_H', 'SPOOL.boss_h'], {'%s%d' % (k, t): [12.0, 12.0, 12.0, 12.0] for k in 'SML' for t in (0, 15, 30)},
  'NEW (cadprep) placeholder; round 13 constants13 boss_heights() derives it from the ESTIMATE seat shells', 'mm',
  'boss height above the plate per car + tilt ("M15"), stations [L front, L rear, R front, R rear]; undefined = no spool there (over air / the curl)',
  'Boss heights come from the ESTIMATE car shells: re-derive from measured seats before printing.')
c('HOLE_SAW', ['SPOOL.hole_saw'], 41.0, K8, 'mm', 'hole saw Ø (boss Ø40 - 2*0.25 fits)')
c('TSLOT', ['BACK.tslot', 'TSLOT'], [20.0, 30.0, 3.0, 7.0], 'page10; ' + D11 + ' rail_toolT', 'mm', '[mouth, head, lip, depth] chair T-slot (open at the bottom, top lip cut)')
c('TSLOT_Z', ['BACK.tslot_z'], [-2.0, 146.0], D11 + ' rail_toolT', 'mm', 'T-slot z range; 45 deg roof at the top')
c('TSLOT_LEADIN', ['BACK.tslot_leadin'], 2.0, 'page10 ("CAD adds a lead-in chamfer at the bottom")', 'mm', 'lead-in at the slot bottom')
c('KEY_C', ['BACK.key_c'], 0.4, D12 + ' key12_car', 'mm', 'key T clearance per side')
c('SPINE', ['BACK.spine'], [80.0, 66.0, 40.0], K8 + ' SPINE_S, spine_h, spine_w', 'mm', '[key centre chair z, height, width]')
c('KEY_T_TOP', ['BACK.key_t_min'], 12.0, K8 + ' key_t_min', 'mm', 'key thickness (u) at its top')
c('KEY_FRONT_GAP', ['BACK.key_front_gap'], 0.0, 'NEW (cadprep)', 'mm', 'key body front face vs the chair rear plane', 'd12 key12_car puts the body front 1.5 INSIDE the rear plane (yrp - 1.5) over v +-20: that overlaps the chair outside the slot mouth. 0 assumed.')
c('TONGUE_TILT', ['BACK.tongue'], [[8.4, 1.8], [6.8, 3.2], [5.2, 4.6]], 'D-cm-050 #11/#13; ' + D12 + ' tongue {0,15,30}', 'mm', '[root width, depth] per tilt: tilt-coded tapered tongue on the key rear face')
c('TAPER_DEG', ['BACK.taper'], 20.0, D12, 'deg', 'tongue flank angle')
c('TONGUE_WR', ['BACK.tongue_w'], [-29.0, 3.0], D12, 'mm', 'tongue w range about the key centre')
c('GROOVE_C', ['BACK.groove_c'], 0.4, D12 + ' tongue_poly(theta, 0.4)', 'mm', 'groove = tongue grown by this')
c('GROOVE_WR', ['BACK.groove_w'], [-34.0, 16.0], D12, 'mm', 'groove w range (open at the bottom)')
c('LANE', ['BACK.lanes'], [[-15.0, -7.5, 7.5, 15.0], [3.0, 5.0, 2.5, -28.0, 0.2, 0.4]], K8 + ' domino; ' + D12 + ' key relief', 'mm', '[[v of A, B, C, F], [neck, head, height, stop w, socket clearance, key relief]]')
c('LAYERS', ['LAYERS', 'BACK.layers'], [11.0, 25.0, 44.0], 'D-cm-050 #10 (supersedes 11/22/44)', 'mm', 'stack layers; ascending order only')
c('LAYER_CODE', ['BACK.layer_code'], [[0, 1, 2], [[1, 2, 3], [2, 3], [3]]], K8 + ' STACK_CODE; ' + D12, '-', '[front tongue lane per layer 11/25/44, rear socket lanes per layer] (foot: tongue F = 3)')
c('LAYER_R', ['BACK.layer_r'], 1.5, K8 + ' slab r', 'mm', 'layer edge round')
c('STACK_SCREW', ['BACK.stack_screw'], [24.0, 11.2, 3.8], D12 + ' stack_screw_w, head pocket Ø11.2 x 3.8', 'mm', '[w, head pocket Ø, depth] M6 ISO 7380 stack screw (D-cm-050 #8)')
c('FOOT', ['BACK.foot'], [14.0, 90.0, 60.0, 30.0, 18.0], K8 + ' foot_t, foot_h, foot_lobe_x, lobe 30, waist inset 18', 'mm', '[t, h, lobe x, lobe w, waist inset]')
c('FOOT_R', ['BACK.foot_r'], [10.0, 6.0], K8 + ' foot soften 10, front R_child*0.75', 'mm', '[outline soften R, front edge R]')
c('FOOT_SCREW', ['BACK.foot_screw'], [[-30.0, 0.0, 30.0], [5.0, 10.0, 3.5]], D12 + ' foot12_sdf', 'mm', '[[w rows], [clearance Ø, pocket Ø, pocket depth]] 4 used + 2 spare pan-head points')
c('FOOT_NUT_U', ['BACK.foot_nut_u'], [4.0, 9.4], D12, 'mm', 'foot M6 nut pocket u range (round 13: the nut drops in from the top)')
c('FOOT_ZIP', ['BACK.foot_zip'], [47.0, 1.75, 2.25], K8, 'mm', '[v, half straight, r] vertical zip slots through the lobes (round 13: tent roof, flanks TD_BETA; centre FOOT_ZIP_DEEPER behind mid-thickness)')
c('CAR_KEYS', ['CARS.keys'], ['S', 'M', 'L'], PL, '-', 'car profiles: small Mercedes CLA45, Jeep Wrangler, Dune Racer')
c('CAR_O', ['CARS.o'], [[32.7, 55.5, 65.2], [-119.7, -96.9, -87.2], [-119.7, -96.9, -87.2]], PL, 'mm', 'chair front past the seat edge per car x tilt (o > 0 -> chin)', 'Car numbers are ESTIMATE shells; replace with measured seats when available.')
c('CHIN_DEPTH', ['CHIN_DEPTH'], [[52.0, 59.0, 62.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]], 'round13/work/d13.py runner_sdf: kit8 chin_depth(ceil(o) + 25) from CARS.o (constants13 CAD)', 'mm', 'chin section depth per car x tilt (sized for +25)')
c('CAR_SEAT_D', ['CARS.seat_d'], [203.2, 355.6, 355.6], PL, 'mm', 'seat depth (review seat block)')
c('SEAT_GAP', ['CARS.boss_proud', 'SPOOL.proud'], 2.5, K8 + ' boss_proud', 'mm', 'runner bottom above the seat (spool boss = hard stop)')
c('POS_DROP', ['DROP', 'POSITIONS_DROP'], 50.0, 'POSITIONS.why ("drop at +50"); ' + D11, 'mm', 'drop position (+50)')
c('EXPLODE_DZ', ['REVIEW.explode_dz'], -70.0, 'owner review rule (60-80 mm out along the insertion path)', 'mm', 'exploded side: at the drop position, this far below')
c('SEAT_BLOCK', ['REVIEW.seat_block'], [300.0, 40.0, 260.0], 'NEW (cadprep)', 'mm', '[width, thickness, back height] review car-seat block')
c('CAR_STACK', ['CARS.stack0'], [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]], PL + '; round12 place12 fwd0 (stack 0 for S/M/L at 0/15/30)', 'mm', 'layer stack at position 0 per car x tilt (+25 adds the 25 layer)')
c('COLORS', ['REVIEW.colors'], {'runner': [0.2, 0.45, 0.8, 1.0], 'spool': [0.25, 0.25, 0.28, 1.0], 'back': [0.95, 0.55, 0.15, 1.0],
                                 'base': [0.6, 0.35, 0.75, 1.0], 'seat': [0.55, 0.55, 0.55, 0.35], 'coupon': [0.3, 0.7, 0.4, 1.0]},
  'NEW (cadprep), page-14 palette roles', 'rgba', 'review colours by role')
c('COUPON', ['COUPONS.rail'], [50.0, 20.0, 40.0], 'ID idea 1 kill check (50 mm rail coupon)', 'mm', '[length, block height, chair slice width] rail + tooth slide/click coupon')
c('PROBE', ['CHAIR.probe'], [0.3, 3.0], 'NEW (cadprep)', 'mm', '[radius tolerance, search radius] today\'s chair hole probe')
c('LIG_MIN', ['CHECKS.ligament'], 4.0, 'D-cm-047 (ligaments >= 4)', 'mm', 'minimum ligament')
c('TRAP', ['CHECKS.trap'], [5.5, 12.0, 10.0], 'owner rule', 'mm', '[w min, w max, depth] kit-off finger trap band')
c('BRIDGE_MAX', ['CHECKS.bridge'], 11.0, 'owner print rule (page10: bridges <= 11)', 'mm', 'longest allowed bridge')
c('KIT_X_MAX', ['CHECKS.x_max'], 165.0, 'owner rule', 'mm', 'kit |x| limit')
c('HOLD_MARGIN', ['CHECKS.hold'], [1.0, 2.0], 'round11 proofs (held >= 1 under the heads, >= 2 clear in the gaps)', 'mm', '[held, passes]')
c('BACK_GAP_MAX', ['CHECKS.back_gap'], 2.0, 'round11 NOTE (rule <= 2)', 'mm', 'back gap at +25')
c('TACK_EMBED_MIN', ['CHECKS.tack_embed'], 8.0, 'NEW (cadprep)', 'mm', 'tack tip at least this far into the seat skin/foam', 'Minimum tack bite into the seat not specified; 8 assumed.')
c('PN', ['PART_NUMBERS'], {'runner': 'GBG-CM-RUN', 'spool': 'GBG-CM-SPL', 'key': 'GBG-CM-KEY', 'layer': 'GBG-CM-LAY', 'foot': 'GBG-CM-FOOT',
                          'base': 'GBG-CH-BASE-CR', 'coupon': 'GBG-CM-CPN'}, 'NEW (cadprep), side-pad style GBG-SP-*', '-',
  'part-number stems (+ tilt / size / side / car suffix)', 'Part numbers are proposals (owner OK needed, as for GBG-SP-*).')

# --- round 13 (lane B, #25): read from constants.json CAD.<NAME> (constants13.py fills it from the d13 model the proofs ran on)
D13 = 'round13/work/d13.py (lane A, proofs13_l)'
c('BED_CHAMFER_DEG', ['PRINT.bed_chamfer_deg'], 35.0, D13 + ' BED_CH_FIX', 'deg', 'bed chamfer angle on runner + foot: its face 55 deg from the bed (print fix)')
c('KIT_CHAMFER_DEG', ['PRINT.kit_chamfer_deg'], 40.0, D13 + ' layer12_sdf / spool13_sdf (kit8 bed_chamfer_deg)', 'deg', 'bed chamfer angle on the layers and the spool plate (the kit value; runner + foot use BED_CHAMFER_DEG)')
c('SPOOL_KEY', ['SPOOL.key_kit'], [1.5, 1.6, 1.2], D13 + ' SPOOL_KEY_KIT (kit8.pill_key)', 'mm', '[edge round, click bump radius, bump centre inset from the flank] spool pill key on the boss top (SOCKET dims, no clearance)')
c('SPOOL_NUT_AF', ['SPOOL.nut_af'], 10.3, D13 + ' spool13_sdf (nut_af + 2 x SPOOL_NUT_C)', 'mm', 'spool hidden-nut pocket across flats (square to the bore, bottom flush with the plate underside)')
c('TD_BETA', ['LOCK_HOLES_RUNNER.teardrop_flank_from_peak_deg'], 40.0, D13 + ' TD_BETA', 'deg', 'teardrop / tent flank angle from the print-up axis (50 deg from the bed)')
c('BORE_CAP', ['LOCK_HOLES_RUNNER.bore_cap_x'], 3.85, D13 + ' lock_cutters cap15', 'mm', 'lock-bore teardrop cap above BORE_CAP_Z at the stations under a rail head (wall to the 45 deg flank >= 1.5)')
c('BORE_CAP_Z', ['LOCK_HOLES_RUNNER.bore_cap_from_z'], -1.5, D13 + ' lock_cutters cap15', 'mm', 'z from which the lock-bore teardrop is capped (below it: full teardrop, 1.73 to the rail root corner)')
c('FLARE_CAP', ['LOCK_HOLES_RUNNER.flare_cap_x'], 6.6, D13 + ' lock_cutters cap15', 'mm', 'Ø13 flare teardrop cap at the stations under a rail head (wall to the flank 1.70, to the click dimple 1.60)')
c('FLARE_CAP_OPEN', ['LOCK_HOLES_RUNNER.flare_cap_open'], 7.5, D13 + ' FLARE_CAP_OPEN', 'mm', 'flare teardrop cap at the station with no rail head (-58.4)')
c('SOCKET', ['SPOOL_STATION.socket_dims'], [26.0, 10.0, 3.5, 0.2, 20.0, 3.0], D13 + ' pill socket (kit8 key_L, key_W, key_H, sock_c, key_draft; SOCK_DATUM)', 'mm/deg', '[length, width, depth, clearance, draft, datum] spool-key pill socket in the runner bottom, aligned to the bottom face; the draft runs from `datum` below that face (kit8.pill_key)')
c('CHIN_RELIEF', ['RUNNER.chin_relief'], [0.5, 4.5, 2.5], D13 + ' CHIN_RELIEF', 'mm', '[y offset from the seat edge ye, half length, height] relief under small-car chin runners across the seat front corner')
c('FOOT_MEMBRANE', ['FOOT_MEMBRANE.u_d'], [2.1, 2.5, 7.0], D13 + ' FOOT_MEMBRANE_U / _R', 'mm', '[u0, u1, Ø] sacrificial bridge between the front M6 hole and the nut pocket (pierced at assembly)')
c('FOOT_NUT_AF', ['BACK.foot_nut_af'], 10.3, D13 + ' foot12_sdf hexr (5.15 flats)', 'mm', 'foot nut pocket across flats (nut drops in from the top)')
c('FOOT_BLIND_WALL', ['BACK.foot_blind_wall'], 1.0, D13 + ' foot12_sdf (blind M6 hole to Tt - 1)', 'mm', 'wall left behind the blind stack-screw hole at the seat-back face')
c('FOOT_ZIP_DEEPER', ['BACK.foot_zip_deeper'], 1.5, D13 + ' foot12_sdf (slot centre 1.5 deeper)', 'mm', 'zip-slot centre this far behind mid-thickness so its 50 deg roof keeps a 2.9 wall')
c('BORE_FILL', ['CHAIR_FILL.x_axis_bore_box'], [-17.77, 8.0, 6.9, 15.9, 18.0], D13 + ' BORE_FILL_BOX + BORE_BAND_HW', 'mm', '[y, y size, z0, z1, band half-width about each runner axis] D-cm-054 x-axis bore fill (bands only)')
c('CHAIR_HOLE_TODAY_X', ['CHAIR.holes_x'], 45.0, D13 + ' TODAY_HOLE_X', 'mm', 'today\'s chair M6 holes |x| (filled; the new lock holes are at RUN_X)')
c('WIN_POST', ['WINDOWS.post_y'], [-39.4, -27.4], D13 + ' WIN_POST', 'mm', '[y0, y1] solid post under the -33.4 lock station')
c('CHIN_KEEP', ['WINDOWS.chin_keep'], [25.0, 15.0], D13 + ' CHIN_KEEP', 'mm', '[ahead, behind] the seat edge ye: solid on small-car chin runners')
c('VENT25', ['BACK.vents25'], [[13.5, 2.0, 2.5], [-20.0, -8.0, 4.0]], D13 + ' layer12_sdf', 'mm', '[[u centre, half straight, r], [w centres]] three 5 mm side vents through the 25 layer (teardrop roof)')
c('DIAMOND44', ['BACK.diamond44'], [23.0, -8.0, 13.1, 11.0, 3.0], D13 + ' layer12_sdf', 'mm', '[u centre, w centre, half height u, half width w, corner round] 50 deg diamond window through the 44 layer')

# derived (FS expressions over the constants above; no new numbers)
DERIVED = [
    ('SLOT_HW', 'RAIL_TOP / 2 + RAIL_C', 'mm', 'chair channel half width where there is no tooth'),
    ('CB_FLOOR', 'PAN_TOP_Z - CB_DEPTH', 'mm', 'counterbore floor z'),
    ('UNDER_HEAD', 'CB_FLOOR + WASHERS * WASHER_T', 'mm', 'lock bolt under-head z (head flush)'),
    ('NUT_BOT_Z', 'NUT_TOP_Z - WASHER_T - NUT_H', 'mm', 'runner nut bottom z'),
    ('RUN_XB', 'RUN_X - RUN_W / 2', 'mm', 'runner inboard (bed) face x, side +1'),
    ('RUN_XO', 'RUN_X + RUN_W / 2', 'mm', 'runner outboard face x, side +1'),
    ('KEY_TOP_S', 'SPINE[0] + SPINE[1] / 2', 'mm', 'key top along the rear plane'),
]

STALE = {   # round-11 value in constants.json superseded by a CLOSED decision -> decision value
    'ACCESS_Y': ([16.0, 44.0], [-58.4, 16.0], 'D-cm-050 #5: rear tack through the spare lock bore -58.4; the Ø4.5 hole at 44 is gone'),
}
REQUIRED_SHAPE = {'TILTS': 3, 'POSITIONS': 2, 'RAIL_HEADS_Y': 2, 'TEETH_Y': 2, 'SPOOL_Y': 2, 'LOCK_CHAIR_Y': 2, 'LOCK_RUNNER_Y': 3, 'ACCESS_Y': 1, 'CLICK_Y': 4}   # round 13: one access hole (y 16)


# ----------------------------------------------------------------------------------------------- resolution
def walk(data, path):
    cur = data.get('constants', data)
    for part in path.split('.'):
        if isinstance(cur, dict) and 'value' in cur and part not in cur:
            cur = cur['value']
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    if isinstance(cur, dict) and 'value' in cur:
        cur = cur['value']
    return cur


def usable(v, prov):
    """a json value is usable if its type matches what the FS needs (a descriptive string is not)"""
    if v is None:
        return False
    if prov is None:
        return isinstance(v, (int, float, list))
    if isinstance(prov, bool):
        return isinstance(v, bool)
    if isinstance(prov, (int, float)):
        return isinstance(v, (int, float)) and not isinstance(v, bool)
    if isinstance(prov, list):
        return isinstance(v, list) and len(v) == len(prov)
    if isinstance(prov, str):
        return isinstance(v, str)
    if isinstance(prov, dict):
        return isinstance(v, dict)
    return False


def fs_lit(v):
    if v is None:                     # json null inside a value (e.g. a spool station over air) -> FS undefined
        return 'undefined'
    if isinstance(v, bool):
        return 'true' if v else 'false'
    if isinstance(v, (int, float)):
        f = float(v)
        return str(int(f)) if f == int(f) and abs(f) < 1e9 else repr(round(f, 6))
    if isinstance(v, str):
        return '"' + v.replace('"', '\\"') + '"'
    if isinstance(v, list):
        return '[' + ', '.join(fs_lit(x) for x in v) + ']'
    if isinstance(v, dict):
        return '{ ' + ', '.join('"%s" : %s' % (k, fs_lit(x)) for k, x in v.items()) + ' }'
    raise SystemExit('cannot write %r' % (v,))


def resolve(data):
    out, missing, stale, errors = [], [], [], []
    for e in R:
        got, where = None, None
        for p in ['CAD.' + e['name']] + e['src']:          # round 13: the CAD block (from d13) first, then the legacy alias paths
            v = walk(data, p)
            if usable(v, e['prov']):
                got, where = v, 'constants.json:' + p
                break
        if got is not None and e['name'] in STALE:
            old, new, why = STALE[e['name']]
            if [float(x) for x in got] == old:
                stale.append((e['name'], got, new, why)); got, where = new, 'STALE r11 value replaced: ' + why
        if got is None:
            if e['prov'] is None:
                errors.append('%s: REQUIRED, none of %s in constants.json' % (e['name'], e['src'])); continue
            got, where = e['prov'], 'PROVISIONAL: ' + e['cite']
            missing.append(e)
        if e['name'] in REQUIRED_SHAPE and (not isinstance(got, list) or len(got) < REQUIRED_SHAPE[e['name']]
                                            or (e['name'] != 'ACCESS_Y' and len(got) != REQUIRED_SHAPE[e['name']])):
            errors.append('%s: expected %d entries, got %r' % (e['name'], REQUIRED_SHAPE[e['name']], got))
        out.append((e, got, where))
    return out, missing, stale, errors


def main(argv):
    src = DEFAULT_JSON
    if '--json' in argv:
        src = argv[argv.index('--json') + 1]
    strict = '--strict' in argv
    data = json.load(open(src))
    out, missing, stale, errors = resolve(data)
    if errors:
        print('gen_constants: FAILED (nothing written):', file=sys.stderr)
        for e in errors:
            print('  ' + e, file=sys.stderr)
        return 2
    vals = {e['name']: v for e, v, _ in out}
    # the rail section is built from root / top / h + the flank (one place, so a round-12 change lands everywhere)
    prof = tilt_poly_rail(vals['RAIL_ROOT'], vals['RAIL_TOP'], vals['RAIL_H'], vals['RAIL_FLANK_DEG'])
    L = ['FeatureScript 3112;', 'import(path : "onshape/std/common.fs", version : "3112.0");', '',
         '// ================================================================================================================',
         '// cm_constants: GENERATED by cadprep/fs/gen_constants.py from %s -- DO NOT EDIT, re-run the script.' % os.path.relpath(src, HERE),
         '// concept: %s' % str(data.get('concept', ''))[:150],
         '// frame: chair frame, mm, z up, -y front, z 0 = chair underside = runner top, runners at x +-RUN_X; runner y = chair y at position 0.',
         '// Units: lengths mm, angles deg (unitless numbers; helpers multiply by millimeter / degree).',
         '// PROVISIONAL = not in constants.json yet (MISSING_CONSTANTS.md); STALE = round-11 value replaced by a closed decision.',
         '// ================================================================================================================', '']
    for e, v, where in out:
        tag = '' if where.startswith('constants.json') else ('  [PROVISIONAL]' if where.startswith('PROVISIONAL') else '  [STALE->decision]')
        L.append('// %s%s -- %s (%s)' % (e['why'], tag, where, e['unit']))
        L.append('export const %s = %s;' % (e['name'], fs_lit(v)))
    L.append('// rail section [x, z] (from RAIL_ROOT / RAIL_TOP / RAIL_H / RAIL_FLANK_DEG; z -0.5 overlaps into the runner)')
    L.append('export const RAIL_PROF = %s;' % fs_lit(prof))
    L.append('')
    L.append('// ---- derived (expressions only, no new numbers)')
    for n, ex, unit, why in DERIVED:
        L.append('// %s (%s)' % (why, unit))
        L.append('export const %s = %s;' % (n, ex))
    open(os.path.join(HERE, 'cm_constants.fs'), 'w').write('\n'.join(L) + '\n')

    M = ['# MISSING_CONSTANTS: what the FS needs that constants.json does not hold yet', '',
         'Generated by `gen_constants.py` from `%s` (%s). Re-run after round 12 rewrites constants.json; `--strict` fails while this list is non-empty.' % (os.path.relpath(src, HERE), data.get('decision', '')[:80]),
         'Every value below is in `cm_constants.fs` as **PROVISIONAL** with its source. To close one: add it to constants.json under one of the listed paths (any of them is read).', '']
    if stale:
        M += ['## STALE round-11 values replaced by a closed decision', '', '| name | constants.json | used | why |', '|---|---|---|---|']
        for n, old, new, why in stale:
            M.append('| `%s` | %s | %s | %s |' % (n, old, new, why))
        M.append('')
    asks = [e for e in missing if e['ask']]
    M += ['## Questions for the design lead (%d)' % len(asks), '']
    for e in asks:
        M.append('- **`%s`** = `%s`: %s' % (e['name'], fs_lit(e['prov']), e['ask']))
    M += ['', '## All provisional constants (%d of %d)' % (len(missing), len(R)), '',
          '| name | provisional value | unit | from | read from (json paths) | why |', '|---|---|---|---|---|---|']
    for e in missing:
        M.append('| `%s` | `%s` | %s | %s | %s | %s |' % (e['name'], fs_lit(e['prov']), e['unit'], e['cite'], ', '.join('`%s`' % p for p in e['src']), e['why']))
    open(os.path.join(HERE, 'MISSING_CONSTANTS.md'), 'w').write('\n'.join(M) + '\n')

    n_json = sum(1 for _, _, w in out if w.startswith('constants.json'))
    print('cm_constants.fs: %d constants (%d from constants.json, %d STALE->decision, %d PROVISIONAL) + RAIL_PROF + %d derived'
          % (len(out), n_json, len(stale), len(missing), len(DERIVED)))
    for n, old, new, why in stale:
        print('  STALE %s: %s -> %s (%s)' % (n, old, new, why))
    if strict and missing:
        print('STRICT: %d provisional constants (MISSING_CONSTANTS.md)' % len(missing), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
