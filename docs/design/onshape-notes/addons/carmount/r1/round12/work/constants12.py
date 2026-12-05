#!/usr/bin/env python3
"""writes round8/HANDOFF/constants.json for the round-12 design (values from d12.L + proofs12.json). Every value carries its source."""
import json
from d12 import *
from place12 import depth
PJ = json.load(open(os.path.join(HERE, '..', 'proofs12.json')))
OUT = os.path.join(R1, 'round8', 'HANDOFF', 'constants.json')


def c(v, why, src='round12/work/d12.py L', kind='concept'):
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
    'RAIL_PROFILE': c(dict(root=12, top=18, h=6, flank_deg=45, straight_top=3, clearance=0.4, leadin=4, tail_taper=3, taper_scale=[0.62, 0.6]),
                      'D-cm-050 #6: 45 deg lip + 3 mm straight top, prints on the side. NOTE proofs12 strength: chair lip 1.07x (FAIL); variant 45 deg full to 24 top = 2.20x'),
    'RAIL_HEADS_Y': c(L['heads'], 'unchanged from round 11'),
    'TEETH_CHAIR_Y': c(L['teeth'], 'unchanged; held >= 1 at 0/+25, >= 2 clear at +50 (proofs12 layout PASS)'),
    'CLICK': c(dict(dimples_y=list(L['dimples']), dimple_r=1.5, dimple_depth=L['dimple_d'], dimple_z=4.5, bump_h=L['click_bump'], bump_r=1.5, interference=round(L['click_bump'] - L['rail_c'], 2)),
               'round-12 fix (cadprep #2): bump 0.7 vs clearance 0.4 = 0.3 interference; dimple 0.6 deep. Click force: printed 50 mm coupon'),
    'TOOTH_LEADIN': c(L['tooth_leadin'], '1.5 x 45 deg at each tooth end'),
    'CHANNEL': c(dict(half_w=SLOT_HW, h=L['channel_h'], y=[-100, 125]), 'chair channel 18.8 x 6.4'),
    'CHAIR_HOLES_TODAY_Y': c([-33.4, 54.5], 'MESH-measured on stl_l62 base: centres y -33.34..-33.39 and 54.49..54.54, Ø6.24-6.26 (proofs run 2026-12-05)', 'chair0_base section z 3 / 10', 'measured'),
    'CHAIR_FILL': c(dict(d=21.6, z=[0.5, 19.9]), "today's -33.4 hole + counterbore filled before the snug pocket is cut"),
    'LOCK': c(dict(chair_y=list(L['lock_chair']), runner_y=list(L['lock_runner']), cb_d=L['cb_d'], cb_depth=L['cb_depth'], washers=2, washer=f"M6 DIN 9021 6.4 x {L['washer_d']} x 1.6 (one washer type everywhere)",
                   bolt='M6 x 30 ISO 7380 (4 mm key)', bolt_l=30, tip_z=round(UNDER_HEAD - 30, 1), nut_top_z=L['zt_n'], nut_z=[round(L['zt_n'] - 1.6, 1), round(L['zb_n'], 1)],
                   nut_slot_y=L['nut_slot_y'], washer_slot_y=L['washer_slot_y'], pocket='inner face', bore=6.6, bore_below_nut=3),
              'D-cm-050 #1/#8. Bolt 30: tip ends 0.6 below the nut inside the 3 mm bore (full thread, nothing sticks out); x25 would engage 0.8 mm only. Nut top -6 at ALL tilts (the mech "8 deeper" was an alternative, not needed: 2.09x at the open rail). Ø18 washers: runner ligament -8.4 pocket to spool well 4.6 (Ø20 gave 3.6)'),
    'PARK': c(dict(lift=L['park_lift'], detent_z=[L['detent'][0], L['detent'][1]], detent_d=L['detent'][2], hold_N_target=5, release_N_target='< 30 (thumb)', parked_tip_z=round(UNDER_HEAD - 30 + L['park_lift'], 1)),
              'D-cm-050 #2. Forces are TARGETS (safety expert), unproven: coupon (5 N hold, thumb release, 200 cycles)'),
    'FLARE': c(dict(d=L['flare_d'], depth=L['flare_h']), 'D-cm-050 #14'),
    'ACCESS_Y': c(list(L['access']), 'D-cm-050 #5: rear tack through the spare lock bore -58.4; Ø13'),
    'ACCESS_D': c(13, 'D-cm-046 #4'),
    'TACK': c(dict(screw='4.5 x 30 pan head (also the foot screws)', d=4.5, L=30, head_d=9, head_h=3, recess=[L['tack_recess'][0], L['tack_recess'][1]], floor=L['tack_floor'], through_d=5,
                   recess_reachable_through_W1=PJ.get('layout', {}).get('tack_reach'), embed_min=8),
              'D-cm-050 #5/#8; TACK_EMBED_MIN 8 mm below the seat top (ESTIMATE rule). Small car: see proofs12 tacks (FAIL)'),
    'SPOOL_STATION': c(dict(y=list(K['spool_y']), spot_d=21, spot_depth=5.2, grip=9.8, well_cap=12, axis='chair-vertical (runner); the spool bore follows it, nut offset 20 tan(theta) = 0/5.4/11.5 in the plate'),
                       'cadprep #4: a car-vertical bore would exit the runner top at y +4 / -27 (front, 15/30) and 90 / 79 (rear): through rail head A, the -8.4 lock pocket and head B'),
    'SPOOL_BOSS_H': c(boss_heights(), 'boss height above the plate per car+tilt, stations [L front, L rear, R front, R rear] (None = station over air / at the curl). From the ESTIMATE seat shells', 'build11.spool_mesh method', 'ESTIMATE'),
    'WINDOWS': c(dict(band_z=-20, flange=10, spool_keep=15, nose_keep_from_cut=12, tail_y=81, post_y=[-39.4, -27.4], chin_keep='ye-25 .. ye+15 (small-car runners)', r=6, min_h=12, min_area=150),
                 'D-cm-050 #7 + round-12 fixes: nose keep measured from the real slanted nose cut; 12 mm post under -33.4 (Jeep band); chin keep (windowed chin 1.61x). min_h 12 (trap band ends at 12)'),
    'LABELS': c(dict(depth=0.6, engraved=True, runner='angle + side (+x = child LEFT) + FRONT arrow on the outer face', marks=dict(zip(['0', '25', 'DROP'], [110, 85, 60])), mark_line=[1.2, -12, -4, 2.2]),
                'D-cm-050 #12/#13: ENGRAVED 0.6 (no print problem on the side-printed runner); position lines 2.2 deep (the tail is round)'),
    'BACK': c(dict(tslot=[20, 30, 3, 7], key_c=0.4, key_front_gap=L['key_front_gap'], key_t_top=12, tongue={str(k): v for k, v in L['tongue'].items()}, taper=L['taper'], tongue_w=list(L['tongue_w']),
                   groove_c=0.4, groove_w=list(L['groove_w']), layers=[11, 25, 44], layer25_t={str(t): round(25 * math.cos(math.radians(t)), 2) for t in (0, 15, 30)},
                   stack_screw=dict(w=L['stack_screw_w'], head_pocket=[11.2, 3.8], screw='M6 ISO 7380', foot_nut_u=[2.5, 7.7], blind_to=13, lengths=BK.get('stack_screw')),
                   m5_back_lock=BK.get('back_lock_removal', {}).get('decision')),
              'D-cm-050 #9-#13. The 25 layer is 25 cos(tilt) thick (cadprep #1): the key moves 25 cos(tilt) toward the stack'),
    'CARS': c(dict(keys=['S', 'M', 'L'], o={k: [fwd0_for(k, t)[2]['o'] for t in (0, 15, 30)] for k in ('S', 'M', 'L')}, seat_d=[203.2, 355.6, 355.6], boss_proud=2.5),
              'ESTIMATE shells (place12)', 'place12', 'ESTIMATE'),
    'X_AXIS_BORE_BLOCKER': c(dict(y=-17.77, z=[7.33, 14.8], d=6.16, x=[-86.3, 86.4], channel_roof_ligament=0.93, lock_m8_4_pocket_to_bore=0.0, lock_m33_4_pocket_to_bore=4.04,
                                  feasible_two_bolt_layouts=0, scan='round12/work/lockscan12.py -> logs/lockscan12.json'),
                             'BLOCKER, OPEN (setup lane INTERFACE.md, confirmed on the l62 mesh at x 20/45/70: y -17.75..-17.94, z 7.33..14.75). Likely the pommel rod hole: treated as IN USE, not filled. No 2-bolt lock layout clears it (scan: 0 of ~23k pairs); the channel roof is 0.93 mm under it at every layout (rail head A passes under y -17.8). Owner decision needed.', 'BR + mesh', 'measured'),
    'CHECKS': c(dict(ligament=4, trap=[5.5, 12, 10], bridge=11, back_gap=2, hold=[1, 2], tack_embed=8, margin=2, hot_petg=dict(bend=13.33, shear=6, bear=8.33)), 'rules'),
}
doc = dict(concept='Runner + Spine, round 12 (D-cm-050): runner with a 45 deg rail (click), drop-and-slide, push back to the stack stop, 0/+25, 2 M6 per side with snug washer pockets and captive (parked) bolts, windows, T key + tilt-coded tongue, layers 11/25/44',
           decision='D-cm-050 (owner: all picks), D-cm-051 (round-12 results)', proofs='carmount/r1/round12/NOTE.md + proofs12.json',
           export_proved_on='concept meshes round12/work (kit8 SDF runners + manifold) + chair stl_l62 + ESTIMATE car shells',
           frame='chair frame: mm, z up, -y front, underside z 0 = runner top, runner x +-45 (+x = child LEFT). Runner y = chair y at position 0; +25 = chair 25 forward along its own axis',
           units='mm, N, deg', gate5='OPEN', constants=C_)
json.dump(doc, open(OUT, 'w'), indent=1, default=float)
print('wrote', OUT, len(C_))
