#!/usr/bin/env python3
"""round 8 fastener BOM per configuration (D-cm-035 item 3): from build11.place() (no meshing). Writes bom11.json.
Rules: real nuts, no printed threads, stock sizes, tips end inside the nut / <= 3 mm into a closed cavity (safety S9)."""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build11 as B
import kit8 as KT
K = KT.K
STD_M6 = [20, 25, 30, 35, 40, 45, 50, 55, 60]
STD_45 = [16, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90]


def up(L, std):
    for s in std:
        if s >= L - 0.01: return s
    return None


def spool_len(key, theta, info):
    C = B.ctx(key); f = C['f']; out = []
    t = math.tan(math.radians(theta))
    for (X, Y, Z), ys in zip(info['spools'], list(K['spool_y']) * 2):
        if Y > info['D_seat'] - 32 or Y < 8: continue
        th = K['run_h0'] + (K['run_tail'] - ys) * t                 # runner thickness at the station
        well = max(K['spot_depth'], th - 9.8)
        xs = np.linspace(X - 30, X + 30, 9)[:, None]; yy = np.linspace(Y - 30, Y + 30, 9)[None, :]
        pz1 = float((f(xs, yy) - K['skin']).min()) - 0.3; pz0 = pz1 - K['plate_t']
        head = (th - well) + 1.6 + (Z - pz0)                       # under-head plane to the plate bottom
        L = up(head - 1.0, STD_M6)                                 # nut pocket depth printed so the tip ends inside the nut
        out.append(dict(boss=round(Z - pz1, 1), grip=round(head, 1), L=L))
    return out


def config(name, key, theta, fwd):
    M, info = B.place(key, theta, fwd)
    D = info['stack']; seq = {0: [], 11: [11], 22: [22], 33: [11, 22], 44: [44], 55: [11, 44], 66: [22, 44]}[int(D)]
    sp = spool_len(key, theta, info)
    tack = 6 + D + K['foot_t'] + K['skin'] + 1.5
    tackL = up(tack - 1.5, STD_45); tack_spacer = 0.0
    if tackL - tack > 1.5: tack_spacer = round(tackL - tack, 1)
    rows = [
        ('M6 × 25 ISO 7380 button head', 4, 'chair → runner (from the seat side, flush in the counterbore)'),
        ('M6 × %s ISO 7380 button head' % '/'.join(str(x) for x in sorted({s['L'] for s in sp})), len(sp), 'runner → spool (spot-faced / well, flush)'),
        ('M6 nut (DIN 934)', 4 + len(sp), '4 captive in the runner side slots + 1 in each spool plate'),
        ('Ø20 × 1.6 washer, M6 (ISO 7093)', 4 + 4 + len(sp), 'under every M6 head and under the runner nuts'),
        ('M5 × 20 DIN 7991 countersunk', 1, 'front lock, in the captive slider'),
        ('M5 × %d ISO 7380 button head' % KT.SCREW_LEN[int(D)], 1, 'stack screw (key → foot nut), length by stack depth'),
        ('M5 nut (DIN 934)', 2, 'captive: key front (front lock) + foot (stack screw)'),
        ('4.5 × %d wood / self-tapping screw, T20' % tackL, 1, 'tack screw through the stack into the seat back' + (f' (+ {tack_spacer} mm printed spacer)' if tack_spacer else '')),
        ('4.5 × 25 countersunk self-tapper, T20', 4 if D <= 44 else 6, 'foot → seat back' + (' (all 6 points: deep stack)' if D > 44 else '')),
    ]
    extras = [('VHB tape 25 × 25 mm squares', 6, 'positioning tack: 4 under the runner bellies, 2 on the foot back'),
              ('optional: 3 mm rubber sheet, 60 Shore A', '2 strips 30 × 210 + 2 pads 30 × 90', 'under the runners (holes for the spool bosses) and the foot lobes')]
    return dict(name=name, car=key, theta=theta, fwd=fwd, o=info['o'], stack=D, layers=seq, key='thick' if info['key_add'] else 'thin',
                spools=sp, rows=rows, extras=extras, tack=dict(L=tackL, need=round(tack, 1), spacer=tack_spacer))


if __name__ == '__main__':
    out = []
    for nm, key, th, fwd in (('0°, no overhang (Jeep, flush)', 'M', 0, 0.0), ('0°, 60 mm overhang (small seat)', 'S', 0, 33.0),
                             ('30°, no overhang (Jeep, flush)', 'M', 30, 0.0), ('30°, ~60 mm overhang (small seat, flush)', 'S', 30, 0.0),
                             ('0°, deepest stack (Jeep, 66 mm forward)', 'M', 0, 66.0)):
        c = config(nm, key, th, fwd); out.append(c)
        print(nm, 'o', c['o'], 'stack', c['stack'], c['layers'], c['key'], 'spool M6', [s['L'] for s in c['spools']], 'boss', [s['boss'] for s in c['spools']], 'tack', c['tack'])
    per_depth = []
    for D in (0, 11, 22, 33, 44, 55, 66):
        tack = 6 + D + K['foot_t'] + K['skin'] + 1.5; L = up(tack - 1.5, STD_45)
        per_depth.append(dict(D=D, stack_M5=KT.SCREW_LEN[D], tack=L, tack_spacer=round(L - tack, 1) if L - tack > 1.5 else 0.0, foot_screws=4 if D <= 44 else 6))
    print(per_depth)
    json.dump(dict(configs=out, per_depth=per_depth), open(os.path.join(HERE, 'bom11.json'), 'w'), indent=1, default=float)
