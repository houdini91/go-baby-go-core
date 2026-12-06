# S-frame helpers mirroring gbg_sidepad_r5c.fs (Q, toS, shearS) for local checks on the exported STLs (metres -> mm).
# Skill copy of cad/l9/sframe.py (a1253fe) + STL-dir loader helpers (load_dir / side / left / right / pair) and a CLI:
#   python sframe.py <stl dir>    -> one line per STL: side (L/R/C by bbox centre x), units guess, bbox in mm.
# Onshape exports both sides under ONE name ('X.stl' and 'X (1).stl', which one is left is random): always pick a side by
# the bbox centre x (> 0 = LEFT), never by the '(1)' suffix. Exports are ASCII or binary, in METRES: scale 1000.
import numpy as np, trimesh, os
P0 = np.array([131.3, 80.7]); AXH = np.array([0.79577626, 0.60559074]); TH = np.array([-0.6083053, 0.79370313])
D_SHIFT = 2.0; Z0 = 227.8; SHEAR = np.array([0.8 / 32.9, 2.7 / 32.9]); ZREF = 244.25; LD = 0.0565; LT = 0.069; ZC = 227.0
STL = os.environ.get('GBG_STL_DIR') or os.environ.get('GBG_STL') or os.path.join(os.getcwd(), 'stl')   # env GBG_STL_DIR (repo name, fa56525) or ./stl; scripts usually pass the dir
def toS(p):
    p = np.atleast_2d(p); bx, by = P0 + D_SHIFT * AXH + (ZREF - Z0) * SHEAR
    rx, ry = p[:, 0] - bx, p[:, 1] - by; det = AXH[0] * TH[1] - TH[0] * AXH[1]
    d = (rx * TH[1] - TH[0] * ry) / det; t = (AXH[0] * ry - rx * AXH[1]) / det
    return np.c_[d - LD * (p[:, 2] - ZC), t - LT * (p[:, 2] - ZC), p[:, 2]]
def QS(d, t, z):
    d = d + LD * (z - ZC); t = t + LT * (z - ZC); dd = d + D_SHIFT
    xy = P0 + dd * AXH + t * TH + (ZREF - Z0) * SHEAR
    return np.array([xy[0], xy[1], z])
def load(name):
    m = trimesh.load(os.path.join(STL, name), force='mesh'); m.apply_scale(1000.0); return m
def loadS(name, mirror=False):
    m = load(name)
    if mirror: m.apply_transform(np.diag([-1, 1, 1, 1])); m.invert()
    v = toS(m.vertices); return trimesh.Trimesh(v, m.faces, process=False)

# ---- skill additions: loader by directory, metres -> mm, side by x
import glob as _glob, re as _re
def mm(m):
    """Scale a freshly loaded Onshape STL from metres to mm (a part bigger than 2 'units' is assumed to be mm already)."""
    if m.extents.max() < 2.0: m.apply_scale(1000.0)
    return m
def load_dir(d, name):
    """Load <d>/<name> ('.stl' optional) in mm."""
    f = os.path.join(d, name if name.endswith('.stl') else name + '.stl')
    return mm(trimesh.load(f, force='mesh'))
def side(m, name=''):
    """'L' / 'R' / 'C' for a mesh in mm, world frame. Chair parts by name, kit parts by the bbox centre x (> 0 = left)."""
    n = os.path.basename(name)
    if n.startswith('left_'): return 'L'
    if n.startswith('right_'): return 'R'
    if n[:-4] in ('base', 'mid_back', 'top_back'): return 'C'
    cx = m.bounds.mean(0)[0]
    return 'L' if cx > 1.0 else 'R' if cx < -1.0 else 'C'
def stem_of(name):
    """'GBG-SP-BT-r5c button (1).stl' -> 'GBG-SP-BT-r5c button' (Onshape's duplicate-name suffix and any '<element> - ' prefix dropped)."""
    n = os.path.basename(name)[:-4] if name.endswith('.stl') else os.path.basename(name)
    n = n.rsplit(' - ', 1)[-1]
    return _re.sub(r' \(\d+\)$', '', n)
def pick(d, stem, want='L'):
    """(file, mesh in mm) of the `want` side copy of <stem> in d; SystemExit if absent (a missing part is NOT a pass)."""
    for f in sorted(_glob.glob(os.path.join(_glob.escape(d), _glob.escape(stem) + '*.stl'))):
        if stem_of(f) != stem_of(stem + '.stl'): continue
        m = mm(trimesh.load(f, force='mesh'))
        if side(m, f) == want: return f, m
    raise SystemExit(f'NO {want} mesh for {stem!r} in {d} (could not look: not a pass)')
def left(d, stem): return pick(d, stem, 'L')
def right(d, stem): return pick(d, stem, 'R')
if __name__ == '__main__':
    import sys
    d = sys.argv[1] if len(sys.argv) > 1 else STL
    for f in sorted(_glob.glob(os.path.join(d, '*.stl'))):
        m = trimesh.load(f, force='mesh'); raw = m.extents.max(); m = mm(m)
        b = m.bounds
        print(f"{side(m, f)}  {'m->mm' if raw < 2 else 'mm   '}  x {b[0,0]:7.1f}..{b[1,0]:7.1f} y {b[0,1]:6.1f}..{b[1,1]:6.1f} z {b[0,2]:6.1f}..{b[1,2]:6.1f}  {os.path.basename(f)}")
