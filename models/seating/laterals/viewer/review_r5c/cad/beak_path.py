# Does the X plug (with its beak) fit through the X socket along the spec's motion?
# Motion (gen_xi.py): phase A = tilted PHI0 = -15 deg (nose up), slid straight in along the tilted axis to sh = 12;
# phase B = the last 12 mm of push while rotating -15 -> 0 about the pitch axis (TP, ZP). Pose (phi, sh) maps plug-local
# (t, z) to S: rotate by phi about (TP, ZP), then slide out by sh along (cos phi, sin phi) reversed (inverse of to_local).
# Uses the mock's own meshes (xi_kit.stl seated, xi_wing.stl) from the main checkout. Run with the main checkout's venv:
#   $GBG_VENV/bin/python beak_path.py   (GBG_VENV default: <viewer>/.venv)
import sys, json, math, numpy as np
import os; MAIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')   # the viewer/ folder
sys.path.insert(0, MAIN + '/options')
from lib5 import to_mf, tf, W2S, box, T_FRONT
import trimesh
TP, ZP, PHI0, S_CAM = T_FRONT - 1.0, 304.0, -15.0, 12.0
kit = tf(to_mf(trimesh.load(MAIN + '/exhaust/xi_kit.stl')), W2S)
wing = tf(to_mf(trimesh.load(MAIN + '/exhaust/xi_wing.stl')), W2S)
plug = kit ^ box(-30, 40, T_FRONT - 3.0, 40, 150, 330)              # the part that enters the wing (collar face onward)
beak = kit ^ box(-30, 40, 9.0, 40, 299.0, 330)                       # beak: behind the plug rear (t' > 9) and above the plug top (z > 299)
def pose(m, phi, sh):
    c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    # rotate (t, z) about (TP, ZP) by phi, then slide out: t -= sh c, z -= sh s  (S frame: x = d', y = t', z = z)
    R = np.array([[1, 0, 0, 0], [0, c, -s, TP - TP * c + ZP * s], [0, s, c, ZP - TP * s - ZP * c], [0, 0, 0, 1]], float)
    T = np.eye(4); T[1, 3] = -sh * c; T[2, 3] = -sh * s
    return tf(m, T @ R)
out = {'phase A (phi -15, sliding in)': [], 'phase B (cam: rotate + push)': []}
for sh in (60, 50, 40, 35, 30, 25, 20, 16, 12):
    p = pose(plug, PHI0, sh); b = pose(beak, PHI0, sh)
    bb = (b ^ wing); out['phase A (phi -15, sliding in)'].append(dict(sh=sh, plug_clash_mm3=round((p ^ wing).volume(), 1), beak_clash_mm3=round(bb.volume(), 1),
          beak_clash_box=[round(v, 1) for v in bb.bounding_box()] if bb.volume() > 0.05 else None))
for k in np.linspace(0, 1, 7):
    phi, sh = PHI0 * (1 - k), S_CAM * (1 - k)
    p = pose(plug, phi, sh); b = pose(beak, phi, sh); bb = b ^ wing
    out['phase B (cam: rotate + push)'].append(dict(phi=round(phi, 1), sh=round(sh, 1), plug_clash_mm3=round((p ^ wing).volume(), 1), beak_clash_mm3=round(bb.volume(), 1),
          beak_clash_box=[round(v, 1) for v in bb.bounding_box()] if bb.volume() > 0.05 else None))
bbk = beak.bounding_box(); out['beak_seated_S_box'] = [round(v, 1) for v in bbk]
# the beak's highest point along phase A, vs the socket ceiling it must pass under (mouth top inside the lip)
tops = []
for sh in np.linspace(12, 60, 25):
    q = pose(beak, PHI0, sh).bounding_box(); tops.append((round(sh, 1), round(q[5], 1), round(q[1], 1), round(q[4], 1)))
out['beak_top_z_along_phase_A (sh, z_max, t_min, t_max)'] = tops
print(json.dumps(out, indent=1)); json.dump(out, open('beak_path.json', 'w'), indent=1)
