#!/usr/bin/env python3
"""Pinch sweep: does any finger-accessible gap between a MOVING part and the fixed parts close through 5 mm?

Generalises cad/l20/pinch_push.py (lane 20, 5458378). Surface points of the moving part that lead the motion (normal . velocity
> --facing) and sit within --near of the fixed parts when seated are carried back along the connect path and forward to the seat;
a point "closes through 5" when its gap was >= 5 at some earlier pose and ends < 5 (rule PINCH-5: that area must be 0).
The 5-12 band area when seated is reported (information: the owner kept the 5 mm rule, pinch_rule page).

Paths (all end at the seated pose = the STL as exported):
  --push a,b,c --travel 60     straight push along +push (frame coords), starting `travel` back
  --turn axis --pivot p --deg D  a rotation of D degrees about `axis` through `pivot` (e.g. the r5c turn-in: --turn 1,0,0
                                --pivot 0,-15.27,304 --deg 15), optionally after a straight push (give both)
Negative control (always run): the same sweep with OVERTRAVEL, the seat pushed further along the last motion until the closest
  point ends at 4 mm. It must FAIL; if it does not, the instrument is blind (UNDETERMINED).

usage: python pinch.py <stl dir> --moving STEM[@L] --fixed STEM,STEM [--frame r5c_S] (--push 0,1,0 [--travel 60] | --turn ...)
                       [--keep "t < -13.77"] [--facing 0.3] [--near 30] [--n 50000] [--seed 1]
  --keep: a numpy expression in the frame's axis names (r5c_S: d, t, z; world: x, y, z) that selects the points to judge
          (e.g. outside the socket). Points inside the socket are guided, not finger-accessible.
"""
import os, sys, argparse, math
import numpy as np, trimesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gbg.common import part, frame, in_frame, Report, vec3, FRAME_AXES


def rot(axis, pivot, deg):
    return trimesh.transformations.rotation_matrix(math.radians(deg), axis, pivot)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('dir'); ap.add_argument('--moving', required=True); ap.add_argument('--fixed', required=True)
    ap.add_argument('--frame', default='world'); ap.add_argument('--push'); ap.add_argument('--travel', type=float, default=60.0)
    ap.add_argument('--turn'); ap.add_argument('--pivot', default='0,0,0'); ap.add_argument('--deg', type=float, default=0.0)
    ap.add_argument('--keep'); ap.add_argument('--facing', type=float, default=0.3); ap.add_argument('--near', type=float, default=30.0)
    ap.add_argument('--n', type=int, default=50000); ap.add_argument('--seed', type=int, default=1); ap.add_argument('--concept', default='')
    a = ap.parse_args()
    F = frame(a.frame); ax = FRAME_AXES.get(a.frame, ('x', 'y', 'z'))
    _, mv = part(a.dir, a.moving); mv = in_frame(mv, F)
    fx = trimesh.util.concatenate([in_frame(part(a.dir, s)[1], F) for s in a.fixed.split(',')])
    pq = trimesh.proximity.ProximityQuery(fx)
    UD = lambda q: np.concatenate([pq.on_surface(q[i:i + 5000])[1] for i in range(0, len(q), 5000)]) if len(q) else np.zeros(0)
    pts, fi = trimesh.sample.sample_surface_even(mv, a.n, seed=a.seed); a_pt = mv.area / len(pts); nr = mv.face_normals[fi]

    # the path: a list of 4x4 transforms applied to the SEATED points, from the start pose to the seat (identity last)
    poses = []
    if a.push:
        u = vec3(a.push); u /= np.linalg.norm(u)
        SH = [s for s in (60, 40, 30, 20, 15, 12, 10, 8, 6, 5, 4, 3, 2, 1, 0.5) if s <= a.travel] + [0.0]
        if a.travel > 60: SH = [a.travel] + SH
        lead = [trimesh.transformations.translation_matrix(-s * u) for s in SH]
    else:
        u = None; lead = [np.eye(4)]
    if a.turn:
        axis, piv = vec3(a.turn), vec3(a.pivot)
        th = [a.deg * f for f in (1, .8, .6, .5, .4, .3, .2, .15, .1, .05, .02, 0)]
        T0 = rot(axis, piv, th[0])
        poses = [T0 @ L for L in lead[:-1]] + [rot(axis, piv, t) for t in th]   # push in at the start angle, then turn
    else:
        poses = lead
    # velocity at the seat (last motion step) per point, for the 'leading face' filter
    Pm = trimesh.transform_points(pts, poses[-2]); vel = pts - Pm; vn = np.linalg.norm(vel, axis=1, keepdims=True); vel = vel / np.maximum(vn, 1e-12)
    g0 = UD(pts)
    env = {ax[0]: pts[:, 0], ax[1]: pts[:, 1], ax[2]: pts[:, 2], 'np': np}
    keep = eval(a.keep, {'__builtins__': {}}, env) if a.keep else np.ones(len(pts), bool)
    sel = ((nr * vel).sum(1) > a.facing) & (g0 < a.near) & keep
    P = pts[sel]
    print(f'{os.path.basename(a.moving)}: {sel.sum()} leading-face points within {a.near:g} of the fixed parts (~{sel.sum() * a_pt:.0f} mm2), '
          f'{len(poses)} poses' + (f', push {a.travel:g} along {np.round(u, 3)}' if u is not None else '') + (f', turn {a.deg:g} deg' if a.turn else ''))

    def sweep(extra=None):
        Ts = poses + ([extra] if extra is not None else [])
        G = np.array([UD(trimesh.transform_points(P, T)) for T in Ts])
        thru = ((np.maximum.accumulate(G, axis=0)[:-1] >= 5) & (G[1:] < 5)).any(axis=0)
        return G, thru

    G, thru = sweep(); seat = G[-1]
    area = thru.sum() * a_pt; band = ((seat >= 5) & (seat < 12)).sum() * a_pt; gmin = float(seat.min()) if len(seat) else float('nan')
    print(f'  closing through 5: {area:.0f} mm2' + (f" at {ax[0]} {P[thru,0].min():.1f}..{P[thru,0].max():.1f} {ax[1]} {P[thru,1].min():.1f}..{P[thru,1].max():.1f} {ax[2]} {P[thru,2].min():.0f}..{P[thru,2].max():.0f}" if thru.any() else ''))
    print(f'  seated: min gap {gmin:.2f}; 5-12 band {band:.0f} mm2 (information)')
    rep = Report('pinch', a.concept)
    rep.add('PINCH-5', round(area, 1), f'min seated gap {gmin:.2f}; 5-12 band seated {band:.0f} mm2')
    rep.info.update(points=int(sel.sum()), area_per_point=a_pt, min_seated_gap=gmin, band_5_12=band)
    # negative control: overtravel along the last motion until the closest point ends at 4 mm
    if len(P):
        def over(k):   # k mm further along the push, or k deg further round the turn
            if a.turn:
                return rot(vec3(a.turn), vec3(a.pivot), -math.copysign(k, a.deg))
            return trimesh.transformations.translation_matrix(k * u)
        k = 0.25; ctl_area = 0.0
        while k < 30:
            Tk = over(k)
            if UD(trimesh.transform_points(P, Tk)).min() < 4.0:
                _, th2 = sweep(Tk); ctl_area = th2.sum() * a_pt; break
            k *= 1.5
        rep.control(f"overtravel {k:.2f} {'deg' if a.turn else 'mm'} past the seat (closest point < 4 mm)", 'FAIL' if ctl_area > 0 else 'PASS', f'closing area {ctl_area:.0f} mm2')
    rep.finish()


if __name__ == '__main__':
    main()
