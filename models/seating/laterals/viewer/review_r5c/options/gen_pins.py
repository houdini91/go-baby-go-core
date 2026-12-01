# Pin-hole crescent study on the REAL r5c wing (kit off, outer face). DESIGN STUDY: rebuild in CAD.
# The two optional static pins (M5x20 DIN 7991, t' -7, z 222/266) are countersunk into the steep front of the bulge, so the
# 90 deg countersink breaks out on the low (front) side: a crescent.  Variants, all re-meshed the same way (fair comparison):
#   now: the real countersinks;  a: a flat full-circle land (spot face) at t' -7;  b: the pins moved rearward where the bulge
#   is flatter (high pin t' +2.5; low pin only to t' -3.2: the catch + its spring fill t' 2..8 below z 233); b2: both at t' -3.2;  c: the countersink
#   at t' -7 with its rim blended into the surface (R ~3).
import json, time
from common import *
from sdf import Grid, smin, smax, sm
from scenes import save
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import gaussian_filter
from trimesh.ray.ray_triangle import RayMeshIntersector
t0 = time.time()
def log(*a): print(f'[{time.time() - t0:6.1f}s]', *a, flush=True)
wtm = load('left_wing'); wing = xf(to_mf(wtm), W2S); wtm.apply_transform(W2S)
# ---- outer-face height d_o(t', z) by ray casting along -d', the current holes filled by cubic interpolation
ts = np.arange(-16, 16.01, 0.25); zs = np.arange(200, 290.01, 0.25); TT, ZZ = np.meshgrid(ts, zs, indexing='ij')
loc, idx, _ = RayMeshIntersector(wtm).intersects_location(np.c_[np.full(TT.size, 45.0), TT.ravel(), ZZ.ravel()], np.tile([-1.0, 0, 0], (TT.size, 1)), multiple_hits=False)
H = np.full(TT.size, np.nan); H[idx] = loc[:, 0]; H = H.reshape(TT.shape)
PC = [(-6.94, 221.6), (-6.94, 265.6)]
bad = np.isnan(H) | (H < 20)
for tp, zp in PC: bad |= np.hypot(TT - tp, ZZ - zp) < 6.3
from scipy.interpolate import griddata
reg = TT >= -13.5; fill = bad & reg
Hf = H.copy(); Hf[fill] = griddata(np.c_[TT[~bad], ZZ[~bad]], H[~bad], np.c_[TT[fill], ZZ[fill]], method='cubic')
Hi = RegularGridInterpolator((ts, zs), np.nan_to_num(Hf, nan=0.0), bounds_error=False, fill_value=0.0)
R_L = 5.5                                                                           # land radius (Ø10.4 countersink + 0.3 ring)
def land(tc, zc, R=R_L):
    m = np.hypot(TT - tc, ZZ - zc) <= R; v = Hf[m]; return float(np.nanmin(v)), float(np.nanmax(v))
scan = {f'z{zc:.0f}': {f'{tc:+.1f}': round(land(tc, zc)[1] - land(tc, zc)[0], 2) for tc in np.arange(-8, 8.01, 0.5)} for zc in (221.6, 265.6)}
log('land depth vs t', scan)
# ---- local field of the wing
LO, HI = np.array([12.0, -24.0, 203.0]), np.array([34.0, 16.0, 287.0])
G = Grid(wing, LO, HI, h=0.2, blur=0); G.F = gaussian_filter(G.F, 3.0).astype(np.float32)
D, T, Z = G.D, G.T, G.Z
Hg = Hi(np.stack(np.broadcast_arrays(T[0, :, :], Z[0, :, :]), -1).reshape(-1, 2)).reshape(T.shape[1], Z.shape[2])[None]
F0 = G.F
for tp, zp in PC:                                                                   # fill the real holes back to the face
    r = np.sqrt((T - tp) ** 2 + (Z - zp) ** 2)
    F0 = np.maximum(F0, np.minimum(np.minimum(6.4 - r, Hg - D), D - 16.6))
log('grid', G.F.shape)
def cs_tool(tp, zp, top):                                                           # 90 deg countersink (Ø10.4 at d' = top) + Ø5.5 hole
    r = np.sqrt((T - tp) ** 2 + (Z - zp) ** 2)
    return np.maximum(np.minimum(5.2 - r - (top - D), 40 - D), np.minimum(2.75 - r, 40 - D))
def land_tool(tp, zp, fl, R=R_L):
    r = np.sqrt((T - tp) ** 2 + (Z - zp) ** 2); return np.minimum(R - r, D - fl)
inner = mf.Manifold.cube((HI - LO - 1.0).tolist()).translate((LO + 0.5).tolist())
def build(F):
    m = G.mesh(F, simp=0.0005, smooth=14); return (wing - inner) + (m ^ inner)
out = {}; V = {}
V['now'] = G.F
# a: flat land at t' -7, floor at the disc's lowest surface point (full circle), countersink from the floor, rim R 1
Fa = F0.copy(); info = []
for tp, zp in PC:
    lo_, hi_ = land(tp, zp); Fa = smin(Fa, -land_tool(tp, zp, lo_), 1.5); Fa = np.minimum(Fa, -cs_tool(tp, zp, lo_)); info.append(dict(t=tp, z=zp, depth=round(hi_ - lo_, 2)))
V['a'] = Fa; out['a'] = info
# b: pins rearward
PB = [(-3.2, 221.6), (2.5, 265.6)]
Fb = F0.copy(); info = []
for tp, zp in PB:
    lo_, hi_ = land(tp, zp); Fb = smin(Fb, -land_tool(tp, zp, lo_), 1.5); Fb = np.minimum(Fb, -cs_tool(tp, zp, lo_)); info.append(dict(t=tp, z=zp, depth=round(hi_ - lo_, 2)))
V['b'] = Fb; out['b'] = info
# b2: both pins on one vertical line at t' -3.2 (as far rear as the low pin's nut can go: catch + catch spring at t' 2..8)
Fb2 = F0.copy(); info = []
for tp, zp in [(-3.2, 221.6), (-3.2, 265.6)]:
    lo_, hi_ = land(tp, zp); Fb2 = smin(Fb2, -land_tool(tp, zp, lo_), 1.5); Fb2 = np.minimum(Fb2, -cs_tool(tp, zp, lo_)); info.append(dict(t=tp, z=zp, depth=round(hi_ - lo_, 2)))
V['b2'] = Fb2; out['b2'] = info
# c: countersink as built (top at the head's top, d' ~27.8) with the rim blended into the surface
Fc = F0.copy()
for tp, zp in PC: Fc = smin(Fc, -cs_tool(tp, zp, 27.75), 6.0)
V['c'] = Fc
for k, F in V.items():
    m = build(F); save('pin_' + k, xf(m, S2W)); log(k, m.status())
out['scan_land_depth_R5.5'] = scan
json.dump(out, open('pin_study.json', 'w'), indent=1); log(json.dumps({k: out[k] for k in ('a', 'b', 'b2')}))
