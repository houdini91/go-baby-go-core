# lane 19: the pin holes seen square to the face (orthographic ray cast along -axis, wing only) + 2 sections through each hole.
# usage: pinview.py <stl dir> <tag>  -> l19/pinview_<tag>.png, l19/pinsec_<tag>.png
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = sys.argv[:1] + [sys.argv[1]] + sys.argv[2:]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pinalign.py')).read().split('out = []')[0]
exec(src)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
TAG = sys.argv[2] if len(sys.argv) > 2 else 'x'
HERE = os.path.dirname(os.path.abspath(__file__))
fig, axs = plt.subplots(2, 4, figsize=(20, 10.5))
fs, fa = plt.subplots(4, 2, figsize=(14, 24))
for j, right in enumerate((False, True)):
    wing = ld('right_wing.stl' if right else 'left_wing.stl', right)
    carf = [f for f in os.listdir(D) if 'carrier' in f and f.endswith('.stl') and ('-R-' in f) == right][0]
    car = ld(carf, right)
    sc = {z: ld([f for f in files('GBG-SP-HW-M5x20K', right) if ('z %d ' % z) in f][0], right) for z in (222, 266)}
    nu = {z: ld([f for f in files('GBG-SP-HW-M5N', right) if ('z %d ' % z) in f][0], right) for z in (222, 266)}
    for i, z in enumerate((222.0, 266.0)):
        cw = QS(19.85, -3.2, z); a = A0; u, v = frame(a)   # u ~ horizontal (t'-ish), v ~ down
        if right: u = -u   # keep the image as seen from the parent side (mirror back)
        for k, (W, lab) in enumerate(((7.5, 'hole'), (16.0, 'surroundings'))):
            n = 260; g = np.linspace(-W, W, n); X, Y = np.meshgrid(g, g)
            o = cw + a * 30 + X.reshape(-1, 1) * u + (-Y.reshape(-1, 1)) * v
            cen = wing.triangles_center; wl = cen - cw; sl = wl @ a; rl = np.linalg.norm(wl - np.outer(sl, a), axis=1)
            wm = wing.submesh([np.where((rl < W * 1.5 + 2) & (sl > -3) & (sl < 30))[0]], append=True)
            img = np.full(n * n, np.nan); dep = np.full(n * n, np.nan)
            LOC = []; IR = []; IT = []
            for c0 in range(0, len(o), 8000):
                l_, r_, t_ = wm.ray.intersects_location(o[c0:c0 + 8000], np.tile(-a, (len(o[c0:c0 + 8000]), 1)), multiple_hits=False)
                LOC.append(l_); IR.append(r_ + c0); IT.append(t_)
            loc = np.concatenate(LOC); ir = np.concatenate(IR); it = np.concatenate(IT)
            nn = wm.face_normals[it]; img[ir] = np.clip(nn @ a, 0, 1) * 0.75 + 0.25 * np.clip(nn @ np.array([0.3, -0.3, 0.9]), 0, 1)
            dep[ir] = (loc - cw) @ a
            ax = axs[j, i * 2 + k]
            ax.imshow(img.reshape(n, n), cmap='gray', vmin=0, vmax=1, extent=[-W, W, -W, W], origin='lower')
            cs = ax.contour(g, g, dep.reshape(n, n), levels=np.arange(0, 14, 0.25 if k == 0 else 0.5), cmap='viridis', linewidths=0.5)
            for r in (2.75, 5.2, 5.6): ax.add_patch(plt.Circle((0, 0), r, fill=False, color='r', lw=0.6, ls='--'))
            ax.plot([0], [0], 'r+')
            ax.set_title('%s z %d %s: square to the pin axis, from the parent side\n(red dashed: Ø5.5 / Ø10.4 / land Ø11.2 on the axis; contours = depth s mm)' % ('R' if right else 'L', z, lab), fontsize=8)
            ax.set_xlabel('mm (horizontal, toward the front = ' + ('left' if right else 'right') + ')'); ax.set_ylabel('mm (up)')
        # sections: plane (a, vertical-ish v) and (a, u)
        for k, (pv, nm) in enumerate(((v, 'vertical'), (u, 'horizontal'))):
            nrm = np.cross(a, pv); ax = fa[j * 2 + i, k]
            for mesh, col in ((wing, 'k'), (car, 'tab:blue'), (sc[int(z)], 'tab:red'), (nu[int(z)], 'tab:green')):
                sec = mesh.section(plane_origin=cw, plane_normal=nrm)
                if sec is None: continue
                for seg in sec.discrete:
                    s_ = (seg - cw) @ a; p_ = (seg - cw) @ pv
                    if np.all(np.abs(p_) > 14) or np.all(s_ < -26) or np.all(s_ > 14): continue
                    ax.plot(s_, p_ * (-1 if nm == 'vertical' else 1), col, lw=0.8)
            ax.axhline(0, color='r', lw=0.4, ls='--'); ax.set_xlim(-25, 13); ax.set_ylim(-12, 12); ax.set_aspect('equal')
            ax.set_title('%s z %d section in the %s plane through the pin axis (x = s along the axis from the socket wall)\nblack wing, blue carrier, red screw, green nut' % ('R' if right else 'L', z, nm), fontsize=8)
fig.tight_layout(); fig.savefig(os.path.join(HERE, 'pinview_%s.png' % TAG), dpi=110)
fs.tight_layout(); fs.savefig(os.path.join(HERE, 'pinsec_%s.png' % TAG), dpi=90)
print('wrote', 'pinview_%s.png' % TAG, 'pinsec_%s.png' % TAG)
