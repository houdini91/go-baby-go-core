#!/usr/bin/env python3
"""Build render-resolution concept meshes (h 1.2) for the ID sketches -> mesh_r/*.stl. One at a time (memory)."""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parts as P
from shapely.geometry import Polygon
import sdf8 as S

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mesh_r'); os.makedirs(OUT, exist_ok=True)
H = 1.1


def save(name, f, b, h=H):
    p = os.path.join(OUT, name + '.stl')
    if os.path.exists(p): return
    for hh in (h, h + 0.13, h - 0.17):
        try:
            m = P.build(f, b, hh)
            if len(m.faces): m.export(p); print(name, len(m.faces)); return
        except Exception as e: print('retry', name, e)


def twin(xc):
    """runner-up B: one of two narrow slotted wedges (spine + its own pill foot) at x = xc."""
    sp = Polygon([(xc - 14, 46), (xc + 14, 46), (xc + 14, 120), (xc - 14, 120)]).buffer(-13.5, 1).buffer(13.5, 24)
    ft = Polygon([(xc - 22, 34), (xc + 22, 34), (xc + 22, 120), (xc - 22, 120)]).buffer(-21, 1).buffer(21, 24)
    a = P.slab_y(sp, -7, 48.4, 3.0); c = P.slab_y(ft, 49, 59, 4.0)
    q = lambda p: np.stack([p[:, 0], p[:, 2], p[:, 1]], -1)
    def f(p):
        d = S.smin(a(p), c(p), 1.0)
        for zz in (50, 104): d = S.ssub(d, S.cyl_z(q(p), (xc, zz), 5.2, 0, 110 + 0.0875 * zz + 52), 1.0)
        return d
    return f, (xc - 24, 100, 30, xc + 24, 185, 125)


if __name__ == '__main__':
    job = sys.argv[1]
    if job == 'runners':
        for s in (1, -1):
            save(f'runL_{s}', *P.runner(0, s, tail=60))
            save(f'runS_{s}', *P.runner(0, s, tail=0))
    if job == 'run20':
        save('run20_1', *P.runner(20, 1, tail=0))
    if job == 'spools':
        for s in (1, -1):
            save(f'spoolR_{s}', *P.spool((45 * s, 54.5), -12)); save(f'spoolT_{s}', *P.spool((45 * s, 140), -12))
    if job == 'stack':
        for n, f, b in P.back_stack([15, 30], 4.0, 0.0): save('stack_' + n, f, b)
    if job == 'stackx':
        for n, f, b in P.back_stack([15, 30], 4.0, 26.0): save('stackx_' + n, f, b)
    if job == 'twin':
        for xc in (-34, 34): save(f'twin_{xc}', *twin(xc))
