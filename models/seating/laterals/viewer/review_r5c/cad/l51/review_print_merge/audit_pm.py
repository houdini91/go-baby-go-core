# review_print_merge (l51): print audit of EVERY printed part of stl_l51 in its PRINT_GUIDE orientation.
# A) skill print_audit.audit (support regions to-bed / on-part / INTERNAL, bridges <= 11 by minor width)
# B) the bridge-aware audit from latch_checks.py s8 (flat patch = bridge only if span <= 11 AND material under both ends),
#    run on the button in the STATED orientation (-t' face down) and, as the negative control, in the lane-51 one (z-high face down,
#    must reproduce the 7 unsupported regions).
# usage: <core venv>/python audit_pm.py <stl_l51 dir>
import sys, os, numpy as np, trimesh, networkx as nx
from trimesh.ray.ray_triangle import RayMeshIntersector
CK = os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks'); sys.path.insert(0, CK)
import print_audit as pa, sframe
D = sys.argv[1]
TP = np.array([-0.60404, 0.79398, -0.06886])  # +t' in world for the LEFT parts (the button's -t' facet normal, negated; 129.5 mm2 facet)
PARTS = [
    ('GBG-SP-AR-L-L-LO-r5c carrier.stl', '0,0,1', 'carrier upright as fitted (PRINT_GUIDE)', None),
    ('left_wing.stl', '0,0,1', 'wing upright, socket region only (S box as l14)', [-6, 30, -22, 16, 195, 320]),
    ('GBG-SP-BT-r5c button.stl', ','.join(map(str, TP)), "button -t' face down (PRINT_GUIDE)", None),
    ('GBG-SP-BT-r5c button.stl', '0,0,-1', 'button z-high face down (lane 51 audit, control)', None),
    ('GBG-SP-BL-r5c bolt.stl', '0,0,1', 'bolt z up (PRINT_GUIDE)', None),
    ('GBG-SP-BL-r5c bolt.stl', '0,0,-1', 'bolt z down (symmetric alt)', None),
    ('GBG-SP-TS-r5c tell strip (orange).stl', '0,0,1', "tell strip flat (largest flat; guide says d' face)", None),
    ('GBG-SP-DP-D1-T0-r5c depth piece.stl', '-1,0,0', 'depth piece joint end down (l14 vector)', None),
    ('GBG-SP-PD-r5c pad shell.stl', '0.99748,-0.07054,0.00706', 'pad shell child side down (l14 vector)', None),
    ('GBG-SP-RG-r5c clip ring.stl', '0,-0.00796,0.99997', 'clip ring bottom end (l14 vector)', None),
]
for (f, up, words, box) in PARTS:
    r = pa.audit(os.path.join(D, f), up)
    R = r['regions']
    if box is not None:
        R = [g for g in R if (lambda s: box[0] <= s[0] <= box[1] and box[2] <= s[1] <= box[3] and box[4] <= s[2] <= box[5])(sframe.toS(np.array([g['at']]))[0])]
    sm = {k: round(sum(g['area'] for g in R if g['kind'] == k), 1) for k in ('SUPPORT-to-bed', 'SUPPORT-on-part', 'SUPPORT-internal')}
    real = [g for g in R if g['kind'].startswith('SUPPORT') and not (g['min_angle'] >= 35.0 and g['width'] <= 3.0)]
    mb = max((g['width'] for g in R if g['kind'] == 'bridge'), default=0.0)
    print(f"A {words:55s} h {r['height']:6.1f} bed {r['bed_area']:7.1f} | bridges max {mb:5.2f} | to-bed {sm['SUPPORT-to-bed']:7.1f} on-part {sm['SUPPORT-on-part']:6.1f} INTERNAL {sm['SUPPORT-internal']:6.1f} | real {len(real)}")
    for g in real:
        print('     ', g['kind'], g['area'], 'deg', g['min_angle'], 'w', g['width'], 'S', [round(float(x), 1) for x in sframe.toS(np.array([g['at']]))[0]])

def audit_b(m, up, nm):
    m = m.copy(); up = np.asarray(up, float); up /= np.linalg.norm(up)
    R_ = trimesh.geometry.align_vectors(up, [0, 0, 1.0]); m.apply_transform(R_)
    n = m.face_normals[:, 2]; c = m.triangles_center; bed = m.bounds[0, 2]; a_ = m.area_faces
    hi = c[:, 2] > bed + 0.3
    slope = (n < -0.7072) & (n > -0.985) & hi; flat = (n <= -0.985) & hi
    fl = np.where(flat)[0]; idx = {f: i for i, f in enumerate(fl)}
    G = nx.Graph(); G.add_nodes_from(range(len(fl)))
    for f1, f2 in m.face_adjacency:
        if f1 in idx and f2 in idx and abs(c[f1, 2] - c[f2, 2]) < 0.3: G.add_edge(idx[f1], idx[f2])
    Rm = RayMeshIntersector(m); br = []; bad = []
    for comp in nx.connected_components(G):
        fs = fl[list(comp)]; A = a_[fs].sum()
        if A < 0.5: continue
        P = m.triangles[fs].reshape(-1, 3); ctr0 = P[:, :2].mean(0); best = None; okb = None
        for th in np.radians(np.arange(0, 180, 5)):
            d2 = np.array([np.cos(th), np.sin(th)]); pr = P[:, :2] @ d2; span = pr.max() - pr.min()
            if best is None or span < best: best = span
            if span > 11.0: continue
            ctr = ctr0 - (ctr0 @ d2) * d2; sup = 0
            for e2 in (ctr + (pr.min() - 0.4) * d2, ctr + (pr.max() + 0.4) * d2):
                lc, _, _ = Rm.intersects_location(np.array([[e2[0], e2[1], P[:, 2].mean() + 0.05]]), np.array([[0, 0, -1.0]]))
                sup += int(len(lc) > 0) or int(P[:, 2].mean() - bed < 0.35)
            if sup == 2 and (okb is None or span < okb): okb = span
        h = P[:, 2].mean() - bed
        (br if okb is not None else bad).append((round(float(A), 1), round(float(okb if okb else best), 1), round(float(h), 1)))
    contact = a_[(n < -0.985) & (c[:, 2] < bed + 0.05)].sum()
    print(f"B {nm:55s} bed contact {contact:6.1f} mm2 | sloped 45-80 {a_[slope].sum():6.1f} mm2 | bridges {len(br)} (max {max([b[1] for b in br], default=0):.1f}) | UNSUPPORTED {len(bad)} {sorted(bad, reverse=True)}")
btn = trimesh.load(os.path.join(D, 'GBG-SP-BT-r5c button.stl'), force='mesh'); btn.apply_scale(1000.0)
audit_b(btn, TP, "button -t' face down (stated)")
audit_b(btn, [0, 0, -1.0], 'button z-high face down (lane 51 = control)')
audit_b(btn, [0, 0, 1.0], 'button z up (lane 51 zup)')
# candidate fix: the +t' (rear, 213.9 mm2 facet) face down
audit_b(btn, -TP, "button +t' face down (candidate)")
audit_b(btn, [0.79238, 0.60742, -0.05641], "button -d' face down (candidate, 170.9 mm2 facet)")
