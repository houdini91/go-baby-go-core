# lane 28: close-up of the button patch looking along the facet normal (d', tilted 20 deg), from l11/render.py; the LEFT button + bolt
# can be retracted by U along -d' (the captured foot: a bolt short by U holds the button down by ~U - 0.2) to show the orange tell.
# Colours: button chair-coloured (owner rule), tell strip orange. usage: <py> l28/render_tell.py <stl dir> <out.png> <U>
import sys, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D, OUT, UU = sys.argv[1], sys.argv[2], float(sys.argv[3])
src = open(os.path.join(H, '..', 'l11', 'render.py')).read()
src = src.replace("D, OUT, VIEW = sys.argv[1], sys.argv[2], sys.argv[3]", "VIEW = 'facet'")
src = src.replace("COL = [('button', (1.0, 0.42, 0.16)), ('tell sleeve', (1.0, 0.42, 0.16)),", "COL = [('button', (0.70, 0.76, 0.84)), ('tell', (1.0, 0.42, 0.16)),")
AXH = np.r_[sframe.AXH, 0.0] if hasattr(sframe, 'AXH') else None
dvec = sframe.QS(1.0, 0.0, 244.0) - sframe.QS(0.0, 0.0, 244.0)
src = src.replace("    meshes.append((n, m, colour(n)))", "    if UU and m.vertices[:, 0].mean() > 0 and ('button' in n or 'bolt' in n): m.apply_translation(-UU * DVEC)\n    meshes.append((n, m, colour(n)))")
tv = dvec / np.linalg.norm(dvec); tilt = np.array([0.0, 0.0, 0.35]); vv = tv + tilt
src = src.replace("     'childside': np.array([-1.0, 0.0, 0.0])}[VIEW]", "     'childside': np.array([-1.0, 0.0, 0.0]), 'facet': VV}[VIEW]")
btn = [os.path.join(D, f) for f in os.listdir(D) if f.startswith('GBG-SP-BT')]
import trimesh
bm = [trimesh.load(f, force='mesh') for f in btn]; bm = [m for m in bm if m.vertices[:, 0].mean() > 0][0]; bm.apply_scale(1000.0)
ns = {'__name__': '__main__', 'D': D, 'OUT': OUT, 'DVEC': dvec, 'UU': UU, 'VV': vv, 'BTNV': bm.vertices}
src = src.replace("if zoomuv: u0, u1, v0, v1 = zoomuv", "pb = BTNV @ R_; qb = BTNV @ U; zoomuv = [pb.min() - 14, pb.max() + 14, qb.min() - 12, qb.max() + 12]\nif zoomuv: u0, u1, v0, v1 = zoomuv")
exec(compile(src, 'render.py', 'exec'), ns)
