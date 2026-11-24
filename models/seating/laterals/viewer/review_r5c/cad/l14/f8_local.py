# lane 14 F8 (local part of the settings matrix): the 8 carriers AR-{L,R}-{S,L}-{LO,HI}-r5c (cad/stl/carriers, lane 13 export)
# against every chair part (own side + centre parts; mv 106226a5 export) and their own carbon pins (overlap with the carrier's material ~ 0: the pins sit in
# their bores; their skin >= 1.2 is lane 13's l13/carbon_skin.py). manifold3d intersection volumes, mm3. usage: <l10venv>/python l14/f8_local.py <carrier dir> <chair stl dir>
import sys, os, glob, numpy as np, trimesh, manifold3d as mf
def M(m): return mf.Manifold(mf.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
def L(p):
    m = trimesh.load(p, force='mesh'); m.apply_scale(1000.0); return m
CD, HD = sys.argv[1], sys.argv[2]
chair = {n: M(L(os.path.join(HD, n + '.stl'))) for n in ('left_wing', 'right_wing', 'left_arm_rest', 'right_arm_rest', 'base', 'mid_back', 'top_back')}
bad = 0
for p in sorted(glob.glob(os.path.join(CD, 'GBG-SP-AR-*-r5c carrier.stl'))):
    n = os.path.basename(p); code = n[7:n.index('-r5c')]; s = code.split('-')[1]
    cm = L(p); c = M(cm)
    row = []
    for k, w in chair.items():
        if (s == 'L' and k.startswith('right')) or (s == 'R' and k.startswith('left')): continue
        v = (c ^ w).volume(); row.append(f"{k} {v:.3f}")
        if v > 0.05 and not k.endswith('wing'): bad += 1
        if k.endswith('wing') and v > 0.05: bad += 1
    pins = sorted(glob.glob(os.path.join(CD, f'GBG-SP-CF2-r5c carbon pin*({code})*.stl')))
    po = max(((M(L(q)) ^ c).volume() for q in pins), default=-1)
    print(f"{code}: |x| max {np.abs(cm.vertices[:, 0]).max():6.2f}; " + ", ".join(row) + f"; carbon pins {len(pins)}, max overlap with the carrier material {po:.4f} mm3", flush=True)
print(f"NON-DELIBERATE OVERLAPS > 0.05 mm3: {bad} (the carrier x own wing residue 0.024-0.025 is the known deliberate plug-relief residue)")
