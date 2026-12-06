#!/usr/bin/env python3
"""Write the ROUND-11 CONCEPT meshes as a fake Onshape export (STL in METRES, binary + 1 ASCII part, Onshape-style names incl. ' (1)' copies),
in the pose contract of ONSHAPE_PLAN.md (chair frame, installed, chair at position 0), so run_cm_checks.sh can be proven before CAD.

Reads round11/work (d11.py, cache11/) and round8 read-only; writes only into <out>. Nothing is rebuilt that is not cached,
except the manifold booleans d11 does in memory (chair11, runner11 rail heads).
Concept limits (they are the concept's, not the runner's): layers are 11/22/44 (round 11; D-cm-050 made them 11/25/44), the key is
the round-8 dovetail key (not yet a T), runners are plain blocks without rounds or windows.
usage: <venv>/python make_concept_export.py <out dir>"""
import os, sys, json
import numpy as np, trimesh
W = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../round11/work'))
sys.path.insert(0, W)
import d11
from d11 import B, KT, L as LAY, runner11, chair11, key11, tf

OUT = os.path.abspath(sys.argv[1]); os.makedirs(OUT, exist_ok=True)


def put(m, name, ascii=False):
    """metres; BINARY except where ascii=True (Onshape exports ASCII; the ASCII hardware part proves the loader reads both, binary keeps the
    concept folder ~5x smaller: the SDF concept meshes are far denser than an Onshape fine export)"""
    q = m.copy(); q.apply_scale(0.001)
    q.export(os.path.join(OUT, name + '.stl'), file_type='stl_ascii' if ascii else 'stl')


B.chair_parts()
info = {}
put(chair11()['plain'], 'base')                                   # the car-ready base (derived base + mods), as Onshape would name it
for th in (0, 15, 30):
    fwd0 = {0: 0.0, 15: 1.0, 30: 4.5}[th]
    M0, i0 = B.place('M', th, fwd0)
    front0 = max(float(tf(B.P.MESHES['chair_' + n], M0).vertices[:, 1].max()) for n in ('base', 'left_arm_rest', 'right_arm_rest'))
    r, _ = runner11(th, max(i0['o'], 0), M0, front0, 1)              # x +45 (L)
    l = r.copy(); l.apply_transform(np.diag([-1.0, 1, 1, 1]))
    a, b = (r, l) if th != 15 else (l, r)                           # Onshape names the two copies at random
    put(a, f'GBG-CM-RN-T{th} runner'); put(b, f'GBG-CM-RN-T{th} runner (1)')
    Mi = np.linalg.inv(M0)
    SM = B.stack_to_car(i0)
    k = key11(th, False).copy(); k.apply_transform(Mi @ SM)          # stack frame -> car -> chair frame
    put(k, f'GBG-CM-KY-T{th} key')
    info[th] = dict(o=i0['o'], stack=i0['stack'], residual=i0['residual'], room=i0['room'])
    if th == 0:
        # reference stack behind the key at position 0, T0 Jeep frame: 11 + 22 + 44 then the foot (pose contract: all layers fitted)
        u = 0.0
        for t in (11, 22, 44):
            m = trimesh.load(os.path.join(W, 'cache11', f'layer_{t}.stl'))
            m = m.copy(); m.apply_transform(Mi @ SM @ B.T(u, 0, 0)); put(m, f'GBG-CM-LY-{t} layer'); u += t
        f = trimesh.load(os.path.join(W, 'cache11', 'foot.stl')); f.apply_transform(Mi @ SM @ B.T(u, 0, 0)); put(f, 'GBG-CM-FT foot')
        for i in range(4):
            p = os.path.join(W, 'cache11', f'spool_M_0_0.0_{i}.stl')
            if os.path.exists(p):
                s = trimesh.load(p); s.apply_transform(Mi); put(s, 'GBG-CM-SP spool' + (f' ({i})' if i else ''))
# one hardware reference part, to prove the loader ignores it
h = B.m_iso7380(6, 30); h.apply_translation((45, -33.4, 15)); put(h, 'M6x30 ISO 7380 lock bolt (reference, stock)', ascii=True)
json.dump(dict(note='round-11 concept meshes as a fake export (make_concept_export.py)', places=info), open(os.path.join(OUT, 'CONCEPT.json'), 'w'), indent=1, default=float)
print('wrote', OUT, sorted(os.listdir(OUT)))
