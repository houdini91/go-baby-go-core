#!/usr/bin/env python3
"""writes round8/HANDOFF/constants.json for the round-13 design (values from d13.L + proofs13.json). Every value carries its source."""
import json, os, sys, types
try:
    import gl12                              # EGL renderer (Linux); not needed here
except Exception:
    sys.modules['gl12'] = types.ModuleType('gl12')
for _a in sys.argv[1:]:                     # KEY=VALUE arguments (GATE5=...), as proofs13_l.py (env prefixes are refused in agent sessions)
    if '=' in _a: os.environ[_a.split('=', 1)[0]] = _a.split('=', 1)[1]
from d13 import *
import d13 as _d13
from place12 import depth
PJ = json.load(open(os.path.join(HERE, '..', 'proofs13.json')))
# lane A (carmount/r13-gate5-l): the chair-dependent proofs were re-run on the lane-A geometry with the repo chair STLs
# (proofs13_l.json['p13']); those results replace the laptop keys. Lane-A's own checks are read from proofs13_l.json directly.
PL = json.load(open(os.path.join(HERE, '..', 'proofs13_l.json')))
PJ.update(PL.get('p13', {}))
OUT = os.path.join(R1, 'round8', 'HANDOFF', 'constants.json')


def c(v, why, src='round13/work/d13.py L', kind='concept'):
    return dict(value=v, why=why, source=src, kind=kind)


def boss_heights():
    out = {}
    for key in ('S', 'M', 'L'):
        for th in (0, 15, 30):
            f0, M, info = fwd0_for(key, th)
            C = B.ctx(key); fs = C['f']; rows = []
            for i, (X, Y, Z) in enumerate(info['spools']):
                if Y > info['D_seat'] - 32 or Y < 8: rows.append(None); continue
                dy = 34 - Y if Y < 34 else 0.0
                xs = np.linspace(X - 30, X + 30, 9)[:, None]; ys = np.linspace(Y + dy - 30, Y + dy + 30, 9)[None, :]
                zin = float((fs(xs, ys) - K['skin']).min()); pz1 = zin - 0.3
                rows.append(round(Z - pz1, 1))
            out[f'{key}{th}'] = rows
    return out


S = PJ.get('strength', {}); BK = PJ.get('back', {})
C_ = {
    'TILTS': c([0, 15, 30], 'owner D-cm-045 #13'),
    'POSITIONS': c([0, 25], 'owner; drop at +50; push back until it stops (D-cm-050 #12)'),
    'POS_DROP': c(50, 'drop position'),
    'RUN_X': c(XR, 'round 13: runner, rail, lock bolts and spools at x +-41.5 (was 45): the 24.8 channel keeps 4.47 mm to the chair side M5 bores (y 36.7 / -75.8, inner end x 58.05 measured) and 4.86 to the pommel rod bores (x 22)'),
    'RAIL_PROFILE': c(dict(root=12, top=24, h=6, flank_deg=45, straight_top=0, clearance=0.4, leadin=4, tail_taper=3, taper_scale=[0.62, 0.6]),
                      'lead pick 1 (D-cm-053): 45 deg all the way to a 24 top. Lips 2.20x (teeth only), rear tooth 3.21x, rail coupon prints clean'),
    'RAIL_HEADS_Y': c(L['heads'], 'head B 31..84 (round 12)'),
    'TEETH_CHAIR_Y': c(L['teeth'], 'unchanged; held >= 1 at 0/+25, >= 2 clear at +50 (proofs12 layout PASS)'),
    'CLICK': c(dict(dimples_y=list(L['dimples']), dimple_r=1.5, dimple_depth=L['dimple_d'], dimple_on='45 deg flank at z 3, along the flank normal', bump_h=L['click_bump'], bump_r=CLICK_BUMP_R, interference=round(L['click_bump'] - L['rail_c'], 2),
                    bump_on='chair tooth 45 deg face at the flank midpoint, apex bump_h proud of the tooth face (d13.click_bump_centres)',
                    bump_centre_xz=[round(float(click_bump_centres(XR)[0][0] - XR), 4), round(float(click_bump_centres(XR)[0][1]), 4)]),
               'round-12 fix (cadprep #2): bump 0.7 vs clearance 0.4 = 0.3 interference; dimple 0.6 deep. Round 13 (8 Dec, review #23 #2): the bump modelled on the tooth face; proofs13_l click: sliding 0.298, seated 0.0 (control: buried bump 0). Click force: printed 50 mm coupon C1'),
    'TOOTH_LEADIN': c(L['tooth_leadin'], '1.5 x 45 deg at each tooth end'),
    'CHANNEL': c(dict(half_w=SLOT_HW, h=L['channel_h'], y=list(L['channel_y'])), 'chair channel 24.8 x 6.4, from y -51 (front closed: the rail never reaches ahead of chair y -47)'),
    'CHAIR_HOLES_TODAY_Y': c([-33.4, 54.5], 'MESH-measured on stl_l62 base: centres y -33.34..-33.39 and 54.49..54.54, Ø6.24-6.26 (proofs run 2026-12-05)', 'chair0_base section z 3 / 10', 'measured'),
    'CHAIR_FILL': c(dict(holes_x45=dict(y=[-33.43, 54.45], d=23.0, z=[0.3, 21.0]),
                         x_axis_bore=dict(y=-17.77, box_y=8.0, z=[6.9, 15.9], mode=_d13.BORE_FILL, x_bands=[[round(s * XR - _d13.BORE_BAND_HW, 1), round(s * XR + _d13.BORE_BAND_HW, 1)] for s in (-1, 1)])),
                    "round 13: today's 4 holes at x +-45 filled (new lock holes at x +-41.5). D-cm-054 (owner: 'fill it its fine'): the x-axis bore filled inside the runner bands "
                    "x +-(41.5 -+ 18); the bore stays open outboard / at the centre (stub 5.68 from every lock feature; channel-roof skin to the bore level 7.0; proofs13_l borefill PASS)"),
    'LOCK_HOLES_RUNNER': c(dict(mode=_d13.LOCK_HOLES, bore_cap_x=_d13.BORE_CAP, bore_cap_from_z=_d13.BORE_CAP_Z, flare_cap_x=_d13.FLARE_CAP, teardrop_flank_from_peak_deg=TD_BETA,
                                applies='stations under a rail head (y -33.4 / -8.4); -58.4 keeps the teardrop bore and the 7.5-capped flare', print_peak='+x (outboard, print up)'),
                           'review must-fix #1 (PR #23): 3D wall to the 45 deg flank / click dimple 1.60 (>= 1.5), uncapped control 0.0; print cost 0 (caps are bridges). proofs13_l railwall',
                           'round13/work/d13.py lock_cutters'),
    'FOOT_MEMBRANE': c(dict(u=[2.1, 2.5], d=7.0, modelled='explicit solid disc (the SDF step 0.5 lost it)', assembly='pierce with the M6 screw or a Ø6 drill'),
                       'review #7: rays along the M6 axis hit 2.1 / 2.5 on the production mesh; foot print 16.0 mm2 PASS. proofs13_l membrane', 'round13/work/d13.py stack_part'),
    'LOCK': c(dict(chair_y=list(L['lock_chair']), runner_y=list(L['lock_runner']), cb_d=L['cb_d'], cb_depth=L['cb_depth'], washers=2, washer=f"M6 DIN 9021 6.4 x {L['washer_d']} x 1.6 (one washer type everywhere)",
                   bolt='M6 x 30 ISO 7380 (4 mm key)', bolt_l=30, tip_z=round(UNDER_HEAD - 30, 1), nut_top_z=L['zt_n'], nut_z=[round(L['zt_n'] - 1.6, 1), round(L['zb_n'], 1)],
                   nut_slot_y=L['nut_slot_y'], washer_slot_y=L['washer_slot_y'], pocket='inner face', bore=6.6, bore_below_nut=3),
              'D-cm-050 #1/#8. Bolt 30: tip ends 0.6 below the nut inside the 3 mm bore (full thread, nothing sticks out); x25 would engage 0.8 mm only. Nut top -6 at ALL tilts (the mech "8 deeper" was an alternative, not needed: 2.09x at the open rail). Ø18 washers: runner ligament -8.4 pocket to spool well 4.6 (Ø20 gave 3.6)'),
    'PARK': c(dict(lift=L['park_lift'], detent_z=[L['detent'][0], L['detent'][1]], detent_d=L['detent'][2], hold_N_target=5, release_N_target='< 30 (thumb)', parked_tip_z=round(UNDER_HEAD - 30 + L['park_lift'], 1)),
              'D-cm-050 #2. Forces are TARGETS (safety expert), unproven: coupon (5 N hold, thumb release, 200 cycles)'),
    'FLARE': c(dict(d=L['flare_d'], depth=L['flare_h']), 'D-cm-050 #14'),
    'ACCESS_Y': c(list(L['access']), 'round 13: one Ø13 per side at y 16 (front tack + pilot); the -58.4 Ø13 is removed (rear tack goes down the rear spool bore with the chair off)'),
    'ACCESS_D': c(13, 'D-cm-046 #4'),
    'TACK': c(dict(screw='4.5 x 45 pan head (tacks AND foot screws: one type)', d=4.5, L=45, head_d=9, head_h=3, front='spool bore y 16, head on the spot-face / well floor, chair ON (through its Ø13)',
                   rear='spool bore y 96, head on the well floor, chair OFF (lifted at DROP; the front tacks hold the runner)', embed_min=8,
                   engagement=[(r['car'], r['theta'], r['tack'][:5], r['engagement_below_seat_top']) for r in PJ.get('tacks', {}).get('rows', [])]),
              'lead pick 5 (D-cm-053). Every allowed car/tilt bites >= 8 (fit table); S 30 fails but is not allowed'),
    'SPOOL_STATION': c(dict(y=list(K['spool_y']), spot_d=21, spot_depth=5.2, grip=9.8, well_cap=12, socket='pill socket 26 x 10 x 3.5 (+0.2) in the runner bottom, aligned to the bottom face (car-horizontal)',
                            axis='chair-vertical in the runner; the spool bore + hidden nut pocket follow it (spool13_sdf)'),
                       'round 13: pill socket restored (forward hard-stop share into the spool key). Nut offset in the plate 0 / 5.4 / 13-14.5 mm at 0 / 15 / 30 (spool13 mesh)'),
    'SPOOL_BOSS_H': c(boss_heights(), 'boss height above the plate per car+tilt, stations [L front, L rear, R front, R rear] (None = station over air / at the curl). From the ESTIMATE seat shells', 'build11.spool_mesh method', 'ESTIMATE'),
    'WINDOWS': c(dict(tack_well='none (round 13)', band_z=-20, flange=10, spool_keep=15, nose_keep_from_cut=12, tail_y=81, post_y=[-39.4, -27.4], chin_keep='ye-25 .. ye+15 (small-car runners)', r=6, min_h=12, min_area=150),
                 'D-cm-050 #7 + round-12 fixes: nose keep measured from the real slanted nose cut; 12 mm post under -33.4 (Jeep band); chin keep (windowed chin 1.61x). min_h 12 (trap band ends at 12)'),
    'LABELS': c(dict(depth=0.6, engraved=True, runner='angle + side (+x = child LEFT) + FRONT arrow on the outer face', marks=dict(zip(['0', '25', 'DROP'], [110, 85, 60])), mark_line=[1.2, -12, -4, 2.2]),
                'D-cm-050 #12/#13: ENGRAVED 0.6 (no print problem on the side-printed runner); position lines 2.2 deep (the tail is round)'),
    'BACK': c(dict(tslot=[20, 30, 3, 7], key_c=0.4, key_front_gap=L['key_front_gap'], key_t_top=12, tongue={str(k): v for k, v in L['tongue'].items()}, taper=L['taper'], tongue_w=list(L['tongue_w']),
                   groove_c=0.4, groove_w=list(L['groove_w']), layers=[11, 25, 44], layer25_t={str(t): round(25 * math.cos(math.radians(t)), 2) for t in (0, 15, 30)},
                   tongue_note='tongue runs w -45..3 (to the print base); key base trimmed flat, square to its print axis', tslot_roof_deg=55,
                   stack_screw=dict(w=L['stack_screw_w'], head_pocket=[11.2, 3.8], screw='M6 ISO 7380', foot_nut_u=[2.5, 7.7], blind_to=13, lengths=BK.get('stack_screw')),
                   m5_back_lock=BK.get('back_lock_removal', {}).get('decision')),
              'D-cm-050 #9-#13. The 25 layer is 25 cos(tilt) thick (cadprep #1): the key moves 25 cos(tilt) toward the stack'),
    'FIT_TABLE': c(PJ.get('fit_table', {}).get('allowed_tilts'), 'lead pick 6: a tilt is allowed in a car only if both positions clear the body and the seat (ESTIMATE shells). S 15/30 and L 15/30: the reclined back enters the rear wall at position 0', 'proofs13 carbody', 'ESTIMATE'),
    'PRINT': c(dict(car_ready_base='underside on the bed (as today: its holes along y have +z teardrops)', runner='inner face on the bed', key='bottom end on the bed (flat base, square to the T axis)', layers_foot='rear face on the bed', spool='plate down'), 'round 13 printcheck'),
    'PINCH_RULE': c("ignore designed-contact faces only where the gap is < 5.5 or enclosed; channel interior under the rail and the bolt-filled lock holes are enclosed (proofs13 KEEP_RULE)", 'lead pick 7'),
    'EDGES': c('CAD-only: kit_sharp.py on the Onshape export (validated lane 30); on SDF concept meshes its --rmin 3 control is not red (round 12)', 'lead pick 11'),
    'CUSHION_T': c(25, 'lead pick 12: assumed (no value in the chair files). Parked bolt head stands 19.9 above the pan: 5.1 of foam left over it = a visible lump (the tell)', 'assumed', 'ESTIMATE'),
    'CARS': c(dict(keys=['S', 'M', 'L'], o={k: [fwd0_for(k, t)[2]['o'] for t in (0, 15, 30)] for k in ('S', 'M', 'L')}, seat_d=[203.2, 355.6, 355.6], boss_proud=2.5),
              'ESTIMATE shells (place12)', 'place12', 'ESTIMATE'),
    'X_AXIS_BORE': c(dict(y=-17.77, z=[7.33, 14.8], d=6.16, status='FILLED inside the runner bands (D-cm-054, owner closed U3 6 Dec)', fallback_c=PJ.get('fallback_c')),
                     "D-cm-054. The one-bolt fallback (c) stays documented only: it does NOT work (0.93 roof + 1.05-1.48x)", 'BR + mesh', 'measured'),
    'CHECKS': c(dict(ligament=4, trap=[5.5, 12, 10], bridge=11, back_gap=2, hold=[1, 2], tack_embed=8, margin=2, hot_petg=dict(bend=13.33, shear=6, bear=8.33)), 'rules'),
}
def cad_block():
    """lane B (#25): every number the FeatureScript (cadprep/fs/gen_constants.py) reads, by its FS name, taken from the d13 model
    that the proofs ran on (L, K, d13 module constants) - never retyped. gen_constants.py reads CAD.<NAME> first."""
    import math as _m
    rp = L['rail_prof']; root = 2 * rp[1][0]; top = 2 * rp[3][0]; h = rp[3][1]
    flank = round(_m.degrees(_m.atan2(h, (top - root) / 2)), 4)
    zf = h / 2.0; xf = root / 2 + zf                         # d13 rail_heads: dimple seat on the 45 deg flank at (root/2 + h/2, h/2)
    off = (1.5 - L['dimple_d']) / _m.sqrt(2)                  # d13: sphere R1.5 centre pushed (1.5 - dimple depth) along the flank normal
    KK = KT.K
    return dict(
        RAIL_ROOT=root, RAIL_TOP=top, RAIL_H=h, RAIL_C=L['rail_c'], RAIL_FLANK_DEG=flank, RAIL_LEADIN=L['leadin'],
        RAIL_HEADS_Y=[list(x) for x in L['heads']], TEETH_Y=[list(x) for x in L['teeth']], CLICK_Y=list(L['dimples']),
        SPOOL_Y=list(K['spool_y']), LOCK_CHAIR_Y=list(L['lock_chair']), LOCK_RUNNER_Y=list(L['lock_runner']), ACCESS_Y=list(L['access']),
        R_GEN=KK['R_gen'], R_NOSE=KK['R_nose'], R_MIN=KK['R_min'],
        DIMPLE_R=1.5, DIMPLE_X_OFF=round(xf + off - top / 2, 4), DIMPLE_Z=round(zf - off, 4), CLICK_BUMP_H=L['click_bump'],
        CHANNEL_H=L['channel_h'], CHANNEL_Y=list(L['channel_y']), TOOTH_LEADIN=L['tooth_leadin'],
        RUN_X=XR, RUN_W=KK['run_w'], RUN_NOSE_Y=KK['run_nose'], RUN_TAIL_Y=KK['run_tail'], RUN_H0=KK['run_h0'], BELLY=KK['belly'],
        BED_CHAMFER=KK['bed_chamfer'], BED_CHAMFER_DEG=_d13.BED_CH_FIX, KIT_CHAMFER_DEG=KK['bed_chamfer_deg'], CHIN_GAP=KK['chin_gap'],
        PAN_TOP_Z=L['pan_top'], CB_D=L['cb_d'], CB_DEPTH=L['cb_depth'], WASHER_T=L['washer_t'], WASHERS=L['washers'],
        PARK_LIFT=L['park_lift'], PARK_DETENT=list(L['detent']), FLARE=[L['flare_d'], L['flare_h']],
        NUT_TOP_Z=L['zt_n'], NUT_H=KK['nut_h'], NUT_AF=KK['nut_af'], NUT_SLOT_Y=L['nut_slot_y'], WASHER_SLOT_Y=L['washer_slot_y'],
        M6_BORE=KK['m6_bore'], TACK=[L['tack']['d'], L['tack']['L'], L['tack']['head_d'], L['tack']['head_h']],
        SPOT_D=KK['spot_d'], SPOT_DEPTH=KK['spot_depth'], LAYERS=list(L['layers']), ACCESS_D=L['access_d'],
        TD_BETA=TD_BETA, BORE_CAP=_d13.BORE_CAP, BORE_CAP_Z=_d13.BORE_CAP_Z, FLARE_CAP=_d13.FLARE_CAP, FLARE_CAP_OPEN=_d13.FLARE_CAP_OPEN,
        SOCKET=[KK['key_L'], KK['key_W'], KK['key_H'], KK['sock_c'], KK['key_draft'], _d13.SOCK_DATUM],
        CHIN_RELIEF=list(_d13.CHIN_RELIEF), SPOOL_KEY=list(_d13.SPOOL_KEY_KIT), SPOOL_NUT_AF=KK['nut_af'] + 2 * _d13.SPOOL_NUT_C,
        FOOT_MEMBRANE=list(_d13.FOOT_MEMBRANE_U) + [2 * _d13.FOOT_MEMBRANE_R],
        BORE_FILL=list(_d13.BORE_FILL_BOX) + [_d13.BORE_BAND_HW], CHAIR_HOLE_TODAY_X=_d13.TODAY_HOLE_X,
        CHAIR_FILL=[2 * _d13.TODAY_FILL[0], _d13.TODAY_FILL[1], _d13.TODAY_FILL[2]],
        WIN_POST=list(_d13.WIN_POST), CHIN_KEEP=list(_d13.CHIN_KEEP),
        FOOT_NUT_AF=_d13.FOOT_NUT_AF, FOOT_NUT_U=list(_d13.FOOT_NUT_U), FOOT_BLIND_WALL=_d13.FOOT_BLIND_WALL, FOOT_ZIP_DEEPER=_d13.FOOT_ZIP_DEEPER,
        VENT25=[list(_d13.VENT25[0]), list(_d13.VENT25[1])], DIAMOND44=list(_d13.DIAMOND44),
        # #27 review (8 Dec): provisional FS constants that have a d13 source (named in d13, values unchanged)
        NUT_HEX_END=_d13.NUT_HEX_END, NUT_POCKET_OVERRUN=_d13.NUT_POCKET_OVERRUN, BORE_BELOW_NUT=_d13.BORE_BELOW_NUT,
        SPOOL_GRIP=_d13.SPOOL_GRIP, WELL_CAP=_d13.WELL_CAP, WIN_NOSE_KEEP=_d13.WIN_NOSE_KEEP, WIN_R=_d13.WIN_R, WIN_MIN_AREA=_d13.WIN_MIN_AREA,
        ZIP_TAIL=list(_d13.ZIP_TAIL), STACK_SCREW=[L['stack_screw_w']] + list(_d13.STACK_HEAD),
        FOOT_SCREW=[list(KK['foot_screw_z']), list(_d13.FOOT_SCREW_D)], FOOT_ZIP=list(_d13.FOOT_ZIP13),
        MARK_Y=[L['marks'][k] for k in ('0', '25', 'DROP')],
        # cars: CAR_O from the CARS dict (ESTIMATE shells), CHIN_DEPTH as d13 runner_sdf builds it (kit8 chin_depth(ceil(o) + 25), sized for +25)
        CAR_O=[list(C_['CARS']['value']['o'][k]) for k in ('S', 'M', 'L')],
        CHIN_DEPTH=[[float(KT.chin_depth(int(_m.ceil(o)) + 25)) if o > 0 else 0.0 for o in C_['CARS']['value']['o'][k]] for k in ('S', 'M', 'L')],
        # #27 smoke (8 Dec): the FS outer-loop round, ONE radius per runner = d13's smallest applied round, down to 0.5.
        NOSE_PLAN_R=_d13.NOSE_PLAN_R,
        # D-cm-056 fit table (owner): the tilts each car may be built at, by CAR_KEYS order; the kit feature refuses the rest
        FIT_TILTS=[list(PJ['fit_table']['allowed_tilts'][k]) for k in ('S', 'M', 'L')],
        # Smokes 2-3: on chin runners also <= d13.CHIN_LOOP_R_FS (4, what Onshape builds); a DEVIATION, reported by fsequiv
        RUN_R_OUTER=[[_d13.fs_outer_round(t, o) for t, o in zip((0, 15, 30), C_['CARS']['value']['o'][k])] for k in ('S', 'M', 'L')],
    )


C_['CAD'] = c(cad_block(), 'lane B (#25): the numbers the FeatureScript reads, by FS name, from the d13 model the proofs ran on (not retyped)', 'round13/work/d13.py L / K / module constants')
C_['TACK']['value']['engagement'] =[(r['car'], r['theta'], r['tack'][:5], r['engagement_below_seat_top']) for r in PJ.get('tacks', {}).get('rows', [])]
C_['FIT_TABLE'] = c(PJ.get('fit_table', {}).get('allowed_tilts'), 'D-cm-053-pre (car body = per-car fit-table rule): a tilt is allowed in a car only if both positions clear the body and the seat (ESTIMATE shells). '
                    'Lane A re-run on the repo chair STLs: S [0], M [0, 15, 30], L [0]', 'proofs13_l p13 carbody + fit13', 'ESTIMATE')
doc = dict(concept='Runner + Spine, round 13 (D-cm-050 + D-cm-053): runner at x +-41.5 with a 12/24/6 45 deg rail (click), drop-and-slide, push back to the stack stop, 0/+25, 2 M6 per side with snug washer pockets and captive (parked) bolts, windows, T key + tilt-coded tongue, layers 11/25/44',
           decision='D-cm-050 (owner), D-cm-053 (round-13 lead decisions), D-cm-054 (bore fill), D-cm-055 (gate 5 verdict), D-cm-056 (owner: DEV-1/2/3/5 + fit table as recommended; spool-key bumps on the drafted flank)',
           proofs='carmount/r1/round13/NOTE.md + proofs13_l.json (lane A; p13 = the chair-dependent proofs re-run) + proofs13.json (laptop record)',
           export_proved_on='concept meshes round13/work (kit8 SDF runners + manifold) + chair r1/meshes/stl_l62 (repo, baseref PASS) + ESTIMATE car shells (repo, = shells13)',
           freeze_blocked_by=[x for x in os.environ.get('FREEZE_BLOCKED_BY', '').split(';') if x],
           deferred_to_cad=[x for x in os.environ.get('DEFERRED_TO_CAD', '').split(';') if x],
           frame='chair frame: mm, z up, -y front, underside z 0 = runner top, runner x +-41.5 (+x = child LEFT). Runner y = chair y at position 0; +25 = chair 25 forward along its own axis',
           units='mm, N, deg', gate5=os.environ.get('GATE5', 'OPEN'), constants=C_)
json.dump(doc, open(OUT, 'w'), indent=1, default=float)
print('wrote', OUT, len(C_))
