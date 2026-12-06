#!/usr/bin/env python3
"""round 8 gate-3 STRENGTH (paper, ESTIMATE) for the D-cm-033 kit, on the mech expert's conventions (experts/r8/mech/work/hand.py):
margin = allowable / stress >= 2, PETG hot (60 C): bend 13.33, shear 6, bearing 8.33 MPa; seat skin punching 3000 N at 1x
(60x60 plate, 2.5 mm PP, 5 MPa); plate bend 3486 N; self-tapper 88 N pull. Hard stop 1400 N at the CG, W 255 N.
CG in the chair frame (0, -50, 226.5): calibrated so 0 deg, pivot at the chair underside, o 0 gives the round-4 307 N.m.
Pivot = the runner's bottom at the seat edge (chair y -90 + o). The rear spool is at chair y 92 (runner station).
Each family carries a NEGATIVE CONTROL that must come out red. Writes strength8.json; prints the tables."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, HERE)
import kit8 as KT
K = KT.K
BEND, SHEAR, BEAR = 13.33, 6.0, 8.33
W, FS, CG = 255.0, 1400.0, (-50.0, 226.5)
PUNCH, PLATE = 3000.0, 3486.0
Ff = (2 * 1062 + 255) / 2                  # front-edge down force per runner at the hard stop (mech)
OUT = {'rows': [], 'controls': [], 'items': []}


def zb(theta, y): return -K['run_h0'] - (K['run_tail'] - y) * math.tan(math.radians(theta))


def chin_h(theta, o):
    ye = -90 + o
    return max(KT.chin_depth(o), -zb(theta, ye)) if o > 0 else -zb(theta, -90)


def rot(theta, y, z):
    """chair (y, z) -> car (forward, up): FLIP turns chair -y into car +y; Rx(theta) lifts the front"""
    c, s = math.cos(math.radians(theta)), math.sin(math.radians(theta))
    Y, Z = -y, z
    return c * Y - s * Z, s * Y + c * Z


def tip(theta, o, y_rear=96.0, cg=CG):
    ye = -90.0 + o
    pv = rot(theta, ye, zb(theta, ye)); cgc = rot(theta, *cg); rr = rot(theta, y_rear, zb(theta, y_rear))
    dz = cgc[1] - pv[1]; behind = pv[0] - cgc[0]           # CG height above the pivot; CG behind the pivot (restoring)
    Mt = FS * dz - W * behind
    L = pv[0] - rr[0]
    U = Mt / (2 * L)
    return dict(M=Mt, L=L, U=U, punch=PUNCH / U, plate=PLATE / U, static_U=max(0.0, -W * behind) / (2 * L))


def chin(theta, o, h=None):
    h = chin_h(theta, o) if h is None else h
    if o <= 0: return dict(h=h, sig=0.0, m=float('inf'))
    Z = 30 * h * h / 6; sig = Ff * (o + 10) / Z
    return dict(h=h, sig=sig, m=BEND / sig)


def run():
    print('== runner over air + rear anchor, per tilt and overhang (margin >= 2 hot) ==')
    print(f"{'theta':>5} {'o':>4} {'chin h':>7} {'chin x':>7} {'L':>6} {'U/anchor':>9} {'punch x':>8} {'plate x':>8} {'static N':>8}")
    omax = {}
    for th in (0, 10, 20, 30):
        for o in (0, 22, 40, 44, 66):
            c = chin(th, o); t = tip(th, o)
            row = dict(theta=th, o=o, chin_h=round(c['h'], 1), chin_m=round(min(c['m'], 99), 2), L=round(t['L'], 1), U=round(t['U']),
                       punch=round(t['punch'], 2), plate=round(t['plate'], 2), static_U=round(t['static_U'], 1))
            OUT['rows'].append(row)
            print(f"{th:5d} {o:4d} {c['h']:7.1f} {min(c['m'], 99):7.2f} {t['L']:6.1f} {t['U']:9.0f} {t['punch']:8.2f} {t['plate']:8.2f} {t['static_U']:8.1f}")
        om = 0
        for o in range(0, 121):
            if chin(th, o)['m'] >= 2 and tip(th, o)['punch'] >= 2 and tip(th, o)['plate'] >= 2: om = o
            else: break
        omax[th] = om
    OUT['o_max_2x'] = omax
    print('o max at >= 2x (chin, punching, plate):', omax)
    # ---- controls (must be red)
    c1 = Ff * (44 + 10) / (30 * 14 * 14 / 6); OUT['controls'].append(dict(name='flat 14 mm runner, no chin, o 44 (mech: flat strip)', value=round(BEND / c1, 2), red=BEND / c1 < 2))
    t2 = tip(0, 66, y_rear=-90 + 66 + 100 / math.cos(0)); OUT['controls'].append(dict(name='rear anchor at L 100 (mech: 1.76x), o 66, 0 deg', value=round(t2['punch'], 2), red=t2['punch'] < 2))
    # ---- other items (single numbers)
    items = []
    def add(name, m, src): items.append(dict(name=name, margin=round(m, 2), ok=m >= 2, src=src)); print(f'  {name:62s} {m:6.2f}x  {src}')
    print('== joints, spools, key, spine ==')
    add('chair -> runner: chair counterbore (1 mm deeper, 15 mm floor)', 2.2 * 15 / 16, 'mech 2.2x (round 4) x 15/16')
    add('chair -> runner: nut + O20 washer shear-out, 6 mm PETG', math.pi * 20 * 6 * SHEAR / 1062, 'pi*20*6*6 / 1062 N')
    U66 = tip(0, 66)['U']
    add('spool M6 washer punching through the runner (8.8 mm under the spot-face), o 66', math.pi * 20 * (K['run_h0'] - K['spot_depth']) * SHEAR * 0.85 / U66, 'x0.85 for the pill socket')
    add('spool boss forward (1400 N share), bearing + shear', 2.86, 'mech hand.log (carried)')
    F_key = FS / 4
    add('pill key flank bearing, 1400/4 N per key (bolts slipping)', BEAR / (F_key / (K['key_L'] * K['key_H'])), '26 x 3.5 flank')
    add('pill key base shear', SHEAR / (1.5 * F_key / (K['key_L'] * K['key_W'])), '26 x 10 base')
    add('front lock M5 (slot 5.0 instead of 5.5)', 3.15, 'round 5c 3.15x, slot width not in the path')
    add('back key holding in the rail (dovetail, no lip)', 2.46, 'round 5c 2.46x (T); 45 deg dovetail same lip area')
    print('== back stack: foot screw pull vs depth (90 foot, 4 x 4.5 self-tappers 88 N) ==')
    V, Pp = 76.0, 38.0
    stack = []
    for Hf, ns, ctl in ((90, 4, False), (90, 6, False), (60, 4, True)):
        lev = Hf - 8; top = 2
        for D in ((0, 11, 22, 33, 44, 55, 66) if not ctl else (66,)):
            Dk = D + K['foot_t'] + 10                        # lever from the key's rail line to the foot screws (key ~ 10 thick avg)
            # moment V*Dk taken by the top row (2 screws) against the bottom edge over lev; a 6-screw foot adds a middle
            # row at lev/2 (its share by stiffness, linear: 2*(lev/2)^2 / (2*lev^2) -> x1.25 capacity)
            kmid = 1.25 if ns == 6 else 1.0
            pull = Pp / ns + V * Dk / (top * lev * kmid)
            pull_c = 85 / ns + 85 * Dk / (top * lev * kmid)
            m, mc = 88 / pull, 88 / pull_c
            r = dict(foot=Hf, screws=ns, D=D, pull=round(pull, 1), margin=round(m, 2), margin_conservative=round(mc, 2))
            (OUT['controls'] if ctl else stack).append(dict(name=f'CONTROL 60 tall foot, D 66', value=round(m, 2), red=m < 2) if ctl else r)
            if not ctl: print(f'  {ns} screws D {D:3d}: pull {pull:5.1f} N/screw -> {m:4.2f}x (full 85 N up and out at once: {mc:4.2f}x)')
    OUT['stack'] = stack
    add('stack M5 tie (one through-screw, nut in the foot), D 66', math.pi * 10 * 10 * 6 * 30 / 1000 / (85 * 0.066), 'mech: 56 N.m capacity')
    add('domino pill keys between layers: 70 N lateral, 2 keys', BEAR / (70 / (2 * K['key_L'] * K['key_H'])), 'bearing')
    # hot creep (static, parked child) and the front-edge push (safety T1/T2)
    st = tip(0, 66)
    add('static parked child at o 66: rear-spool tension (creep), vs 1/10 of punching', (PUNCH / 10) / max(st['static_U'], 1e-6), f"{st['static_U']:.0f} N per spool")
    I = 30 * KT.chin_depth(66) ** 3 / 12; dfl = 251 * (66 + 10) ** 3 / (3 * 1500 * I)
    items.append(dict(name='front-edge deflection, 2 x 25.6 kg on y -90, o 66 (limit 2 mm)', margin=round(2 / dfl, 2), ok=dfl <= 2, src=f'{dfl:.2f} mm'))
    print(f'  front-edge deflection o 66: {dfl:.3f} mm (limit 2)')
    OUT['items'] = items
    print('== controls (must be red) ==')
    for c in OUT['controls']: print(f"  {c['name']:62s} {c['value']:6.2f}x  {'RED (ok)' if c['red'] else 'NOT RED -> UNDETERMINED'}")
    allok = all(i['ok'] for i in items) and all(r['margin'] >= 2 for r in stack if (r['screws'] == 4 and r['D'] <= 44) or (r['screws'] == 6)) and all(c['red'] for c in OUT['controls'])
    OUT['verdict'] = 'PASS within o_max' if allok else 'SEE TABLE'
    json.dump(OUT, open(os.path.join(HERE, 'strength8.json'), 'w'), indent=1)
    print('VERDICT', OUT['verdict'])


if __name__ == '__main__':
    run()
