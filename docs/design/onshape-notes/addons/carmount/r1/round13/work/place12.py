"""round 12 placement: build11.place with the layer set 11/25/44 (D-cm-050 10B). Copy of round8/work/build11.place, only the
combo list changed. Returns (M chair->car, info) like B.place."""
import math, itertools
import numpy as np
from lib12 import B, K, P, T

LAYERS = (11.0, 25.0, 44.0)
SEQS = {}
for r in range(0, 4):
    for c in itertools.combinations(LAYERS, r):
        SEQS[sum(c)] = list(c)
DEPTHS = sorted(SEQS)                                    # 0 11 25 36 44 55 69 80


def depth(seq, theta):
    return sum(25.0 * math.cos(math.radians(theta)) if int(t) == 25 else t for t in seq)


def place12(key, theta, fwd, key_adds=(0.0, K['key_thick_add'])):
    C = B.ctx(key); d = C['d']; f = C['f']; D = d['D']
    R = B.Rx(theta) @ B.FLIP
    wall = 0.0
    s_top = B.SPINE_S + K['spine_h'] / 2
    pk = R @ np.array([0, B.yrp(s_top), s_top, 1.0])
    lean = math.radians(5.0 + theta)
    G0 = K['foot_t'] + K['key_t_min']
    ty = wall + G0 - pk[1] + fwd
    pose = lambda ty, tz: T(0, ty, tz) @ R
    xs_l = [K['run_x'] + dx for dx in (-13, 0, 13)] + [-K['run_x'] + dx for dx in (-13, 0, 13)]
    yy = np.linspace(K['run_nose'] + 8, K['run_tail'] - 4, 60)
    tt = math.tan(math.radians(theta))
    zb = lambda y: -K['run_h0'] - (K['run_tail'] - y) * tt
    M0 = pose(ty, 0.0)
    fe = B.apply(M0, (0, -90.0, 0)); o = float(fe[1] - D)
    best = -1e9
    for x in xs_l:
        for y in yy:
            if y < -90 + max(o, 0) + 0.5: continue
            p = B.apply(M0, (x, y, zb(y)))
            if p[1] > D or p[1] < 2: continue
            need = float(f(np.array([p[0]]), np.array([p[1]]))[0]) + K['boss_proud'] - p[2]
            best = max(best, need)
    M = pose(ty, best)
    pcen = M @ np.array([0, B.yrp(B.SPINE_S), B.SPINE_S, 1.0])
    y_top = float(pcen[1]) - (K['spine_h'] / 2) * math.tan(lean)
    G = float(y_top - wall)
    room = G - K['foot_t'] - K['key_t_min']
    combos = sorted({(dd, a) for dd in DEPTHS for a in key_adds}, key=lambda c: depth(SEQS[c[0]], theta) + c[1])
    pick = None
    for dd, a in combos:
        if depth(SEQS[dd], theta) + a <= room + 1e-6: pick = (dd, a)
    covered = room <= max(DEPTHS) + max(key_adds) + 2.0 and pick is not None
    residual = room - (depth(SEQS[pick[0]], theta) + pick[1]) if pick else None
    if pick and covered:
        M = T(0, -residual, 0) @ M
    fe = B.apply(M, (0, -90.0, 0)); o = float(fe[1] - D)
    sp = []
    for x in (-K['run_x'], K['run_x']):
        for ys in K['spool_y']:
            p = B.apply(M, (x, ys, zb(ys))); sp.append((float(p[0]), float(p[1]), float(p[2])))
    pc = M @ np.array([0, B.yrp(B.SPINE_S), B.SPINE_S, 1.0])
    y_kr = float(pc[1]) - (K['spine_h'] / 2) * math.tan(lean) - K['key_t_min'] - (pick[1] if pick else 0)
    info = dict(key=key, theta=theta, fwd=fwd, o=round(o, 1), D_seat=D, G_top=round(G, 1), room=round(room, 1),
                stack=pick[0] if pick else None, key_add=pick[1] if pick else None, residual=round(residual, 1) if residual is not None else None,
                covered=bool(covered), lift=round(best, 1), lean=lean, spools=sp, y_kr=y_kr, z_c=float(pc[2]), wall=wall,
                seq=SEQS.get(pick[0]) if pick else None)
    return M, info


def fwd0_for(key, theta):
    """smallest fwd >= 0 (0.5 steps) that is covered (same search as round11/work/ex2.py)"""
    for fwd in np.arange(0, 40, 0.5):
        M, info = place12(key, theta, float(fwd))
        if info['covered']: return float(fwd), M, info
    return None, None, None


if __name__ == '__main__':
    for key in ('S', 'M', 'L'):
        for th in (0, 15, 30):
            f0, M, i = fwd0_for(key, th)
            print(key, th, 'fwd0', f0, 'o', i['o'], 'stack', i['stack'], i['seq'], 'key_add', i['key_add'], 'res', i['residual'], 'room', i['room'], 'lift', i['lift'])
