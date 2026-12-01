"""l55e local proofs on the APPROXIMATE concept meshes (each with a negative control that must come back red)."""
import json, numpy as np, trimesh, manifold3d as m3
from load import man, tmof
import build_e as B
from build_e import D, XS, P
out = {}
cap = B.cap_mesh(); ring = B.ring_solid(); ap = B.aperture_cut()
capS = B.cap_mesh(step=0.2)   # sweep copy (coarser grid; the prism walls are exact either way)
# 1. ring drop-in AFTER the button: the ring comes in along -d' from 15 mm out, the button latched (and pushed fully in).
def sweep(ringM, capM, us=np.arange(15.0, -0.001, -0.5)):
    w = 0.0
    for u in us: w = max(w, (ringM.translate((D * u).tolist()) ^ capM).volume())
    return w
print('sweep start', flush=True); out['ring_dropin_mm3'] = round(sweep(ring, capS), 4)
out['ring_dropin_mm3_cap_at_release'] = round(sweep(ring, capS.translate((-D * 8.3).tolist())), 4)
# control: the same ring but its aperture walls along x (face normal) instead of d' -> must collide with the cap column
o = B.ring_outline(); o = np.r_[o, [[B.y_edge(o[-1, 1]) - 0.05, o[-1, 1]], [B.y_edge(o[0, 1]) - 0.05, o[0, 1]]]]
ring_x = B.to_world(B.prism_q(o, -P['ring_t'] * D[0], 0.0)) - m3.Manifold.extrude(m3.CrossSection([B.stad_pts(P['w'] + 2 * P['gap'], P['l'] + 2 * P['gap']).tolist()]), 30).transform([[0, 0, 1, XS - 20], [1, 0, 0, 0], [0, 1, 0, 0]])
out['CTL_ring_dropin_xwalls_mm3'] = round(sweep(ring_x, capS), 3)
# 2. cap-ring gap along the stroke (pinch at the ring gap): min clearance between cap and ring for u 0..8.9 (cap moves along -d')
from scipy.spatial import cKDTree
rT = tmof(ring); pts = rT.sample(400000, return_index=False)
pts = pts[np.linalg.norm((pts[:, 1:] - [B.YC, 244.0]), axis=1) < 22]
CP = tmof(cap).sample(400000, return_index=False)
def mingap(capM, shift):
    return float(cKDTree(CP + shift).query(pts)[0].min())
print(out, flush=True); g = {round(u, 2): round(mingap(None, -D * u), 3) for u in (0.0, 1.0, 2.0, 4.0, 6.0, 8.3, 8.9)}
out['cap_ring_gap_by_stroke'] = g
# control: the same cap moving along -x (not along its walls) closes the gap to 0 -> the instrument sees a closing gap
gc = {u: round(mingap(None, np.array([-u, 0, 0])), 3) for u in (0.0, 1.0, 2.0)}
out['CTL_gap_cap_moving_along_x'] = gc
# 3. dome geometry: crown, rim, slopes; print audit of the dome in the button's print pose (z-high end on the bed: up = -z)
cT = tmof(cap); fn = cT.face_normals; cc = cT.triangles_center
top = (cc[:, 0] > XS - 1.31) & (fn[:, 0] > 0.05)
nz = -fn[top, 2]   # . up (up = -z world)
ang_down = np.degrees(np.arcsin(np.clip(-nz, -1, 1)))   # >0: facing the bed
out['dome'] = dict(crown_above_ring=round(float(cT.bounds[1, 0] - XS), 3), crown_x=round(float(cT.bounds[1, 0]), 2),
                   max_face_slope_deg=round(float(np.degrees(np.arccos(fn[top & (cc[:, 0] > XS + 0.2), 0].min()))), 1),
                   print_zhigh_down_max_downfacing_deg=round(float(ang_down.max()), 1), print_overhang_area_gt45_mm2=round(float(cT.area_faces[top][ang_down > 45].sum()), 2))
# centred? crown location vs cap centre in the face view
i = np.argmax(cT.vertices[:, 0]); out['dome']['crown_yz'] = [round(float(v), 2) for v in cT.vertices[i, 1:]]; out['dome']['cap_centre_yz'] = [round(B.YC, 2), 244.0]
# profile across (u) and along (v) through the centre, height above the ring
def prof(axis):
    r = []
    for s in np.linspace(-1, 1, 11):
        u, v = (s * P['w'] / 2, 0) if axis == 'u' else (0, s * P['l'] / 2)
        c, s_ = np.cos(B.TILT), np.sin(B.TILT); y, z = B.YC + u * c + v * s_, 244 - u * s_ + v * c
        r.append(round(float(B.H_of(np.array(y), np.array(z))), 2))
    return r
out['dome']['profile_across_u'] = prof('u'); out['dome']['profile_along_v'] = prof('v')
# 4. lug pockets vs the ring: springs t' BSP_T, pocket r 4.4 (bore 3.1 + wall 1.0 + gap 0.3) at z 236 / 252, seat overlap >= 1.0
a = np.linspace(0, 2 * np.pi, 720)
def lug_excess(bt, lr=4.4):
    yb = 70.86 + (bt + 28.063) * 1.2583; m = -9
    for zb in (236, 252):
        m = max(m, B.sd_stad(yb + lr * 1.2583 * np.cos(a), zb + lr * np.sin(a), P['w'] + 2 * P['gap'], P['l'] + 2 * P['gap']).max())
    return float(m)
out['lug_pocket_beyond_aperture_face_mm'] = {bt: round(lug_excess(bt), 2) for bt in (-29.5, -28.0, -27.0, -26.4)}
out['ring_off_needed_for_BSP_-29.5'] = round(lug_excess(-29.5) + 1.0, 2)
# ring outline vs the collar's flat face (front edge): min margin
car = B.ld('GBG-SP-AR-L-L-LO-r5c carrier.stl'); fnn = car.face_normals; c2 = car.triangles_center
fs = car.submesh([np.where((fnn[:, 0] > 0.999) & (np.abs(c2[:, 0] - 161.4) < 0.05))[0]], append=True)
for off in (5.5, 9.5):
    ro = B.ring_outline(off); mm = []
    for y, z in ro:
        s = fs.section([0, 0, 1], [161.4, 0, z])
        if s is None: continue
        ys = s.vertices[:, 1]; mm.append(y - ys.min())
    out['ring_front_margin_to_face_edge_off%.1f' % off] = round(float(min(mm)), 2)
out['kit_xmax'] = round(max(float(cT.bounds[1, 0]), float(car.bounds[1, 0])), 2)
print(json.dumps(out, indent=1)); json.dump(out, open('proofs_e.json', 'w'), indent=1)
