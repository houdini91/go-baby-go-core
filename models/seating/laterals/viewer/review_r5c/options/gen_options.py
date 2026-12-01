# Button-placement design studies A and B as mesh edits on the REAL r5c carrier (Onshape microversion 43a901a2, STLs in
# ../cad/stl). DESIGN STUDIES ONLY: they show the look; the CAD lane rebuilds the chosen one exactly in Onshape.
#   A: the pod re-lofted as one smooth shape out of the collar and the arm (same button position and press direction, d').
#      The land around the cap continues rearward through a faired thumb cove in the collar, so the cap no longer notches
#      the collar's front wall; the pod's top runs up into the collar face (no ledge); its bottom runs down over the stem into
#      the arm (no abrupt end at z 228).
#   B: no pod. The collar's flat parent-side face (the |x| = 164.5 trim face) is carried forward as ONE flat face and the
#      button is set flush in it (crown at |x| 164.5), pressing straight in (-x), normal to that face.
# Method: a fine local signed-distance field of the real carrier in a box round the button (S frame, 0.25 mm), the new shape
# blended in with smooth unions (fillets), re-meshed and spliced into the exact carrier; the real cavities (bore, lip, stem
# slot, rod channel) are cut back exactly with manifold3d.  Run: ../../../../../../.venv... (any python with trimesh+manifold3d)
import json, math, sys, time
from common import *
from sdf import Grid, smin, smax, sm
from scenes import save
t0 = time.time()
def box(d0, d1, t0, t1, z0, z1): return mf.Manifold.cube([d1 - d0, t1 - t0, z1 - z0]).translate([d0, t0, z0])
def log(*a): print(f'[{time.time() - t0:6.1f}s]', *a, flush=True)
carW = to_mf(load('GBG-SP-AR-L-L-LO-r5c carrier')); car = xf(carW, W2S)
btnW = to_mf(load('GBG-SP-BT-r5c button')); tellW = to_mf(load('GBG-SP-TS-r5c tell sleeve (orange)'))
# ---- the real cavities round the button (boxes chosen inside the old pod / arm, verified by volume)
cav_bore = box(5.3, 12.0, -35.5, -19.6, 230.0, 258.6) - car                              # bore + lip + sleeve seat (below d' 12)
cav_stem = (box(4.0, 13.0, -30.8, -24.2, 216.4, 229.0) + box(4.0, 12.65, -30.8, -24.2, 228.0, 232.0)) - car                               # the stem slot (d' 4.2..12.8)
foot = box(8.84, 13.44, -33.3, -26.2, 211.9, 218.7)                                      # pocket for the stem's foot (sat OUTSIDE the old arm)
cav_rod = max((box(4.5, 9.5, -29.5, -13.0, 212.0, 217.0) - car).decompose(), key=lambda m: m.volume())
# the bore's opening at the face, run out through the new land / cove so the cap is free
P_D = np.array([[0, 0, 1, 0], [0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1]], float)        # swap d <-> z (self-inverse)
open_cs = xf(cav_bore ^ box(0, 20, -40, -15, 231.3, 260), P_D).slice(11.9)                                                   # the plain 12.6 x 24.6 stadium bore
bore_out = xf(mf.Manifold.extrude(open_cs, 13.0).translate([0, 0, 11.9]), P_D)
log('cavities', round(cav_bore.volume(), 1), round(cav_stem.volume(), 1), round(cav_rod.volume(), 1))
# ---- local SDF of the real carrier
LO, HI = np.array([-49.0, -50.0, 165.0]), np.array([27.0, -12.0, 307.0])           # all of the carrier in front of t' -12 (the cut at -12 is inside the socket)
G = Grid(car, LO, HI, h=0.25, blur=0)
from scipy.ndimage import gaussian_filter
_wd = np.sqrt(((G.T + 27.5) / 1.0) ** 2 + ((G.Z - 240.0) / 1.3) ** 2)                 # distance from the button zone
_w = sm((_wd - 30.0) / 20.0)                                                            # 0 round the button/collar .. 1 out on the arm
G.F = ((1 - _w) * gaussian_filter(G.F, 4.0) + _w * gaussian_filter(G.F, 10.0)).astype(np.float32)   # 1 mm blur near the button, 2.5 mm out on the arm (hides the export's facets); log('grid', G.F.shape)
D, T, Z = G.D, G.T, G.Z
XW = S2W[0, 0] * D + S2W[0, 1] * T + S2W[0, 2] * Z + S2W[0, 3]          # world x of every voxel
def sqc(t, z, tc, zc, at, az, n=4.0):                                     # superellipse "distance" in (t, z), + inside
    r = ((np.abs(t - tc) / at) ** n + (np.abs(z - zc) / az) ** n) ** (1.0 / n); return (1.0 - r) * min(at, az)
T_B, Z_B, D_F = -27.5, 244.0, 13.2
# ================= A =================
dz_top = np.where(Z > 236.0, (Z - 236.0) - 0.75 * np.maximum(T - T_B, 0), Z - 236.0)    # top end rises rearward into the collar
outA = sqc(T, dz_top + 236.0, T_B, 236.0, 12.5, 28.5) + 0.35 * (D_F - D)                # gentle draft, wider inboard
faceA = D_F + 1.75 * sm((229.0 - Z) / 7.0) - D                                           # land 13.2 round the cap, swelling to 14.95 over the stem
plane = 164.5 - XW                                                                         # the carrier's |x| 164.5 trim (+ inboard)
podA = smin(smin(smin(faceA, outA, 4.0), D - 2.5, 5.0), plane, 3.0)                                       # rounded face edge R~2, rounded inner side
podA = np.minimum(podA, -19.0 - T)                                                        # ends inside the collar
FA = smax(G.F, podA, 6.0)                                                                 # one smooth shape: fillets into collar + arm
win = sqc(T, Z, -31.0, 244.2, 14.2, 16.4, 5.0)                                            # land window t' -45..-16.8, z 227.8..260.6
scoop = smin(D - D_F, win, 5.0)
FA = smin(FA, -scoop, 2.5)                                                                # thumb cove: rounded rim on the collar
FA = np.minimum(FA, plane)
log('A field')
# ================= B =================
XP = 164.5
outB = sqc(T, Z, -28.5, 241.0, 12.5, 27.0) + 0.30 * (16.0 - D)
bodyB = smin(smin(plane, outB, 4.0), D - 2.5, 5.0)
bodyB = np.minimum(bodyB, -17.0 - T)
FB = smax(G.F, bodyB, 6.0)
FB = np.minimum(FB, plane + 0.0)                                                          # nothing beyond the face
log('B field')
inner = mf.Manifold.cube([HI[0] - LO[0] - 1.2, HI[1] - LO[1] - 0.6 + 10, HI[2] - LO[2] - 1.2]).translate([LO[0] + 0.6, LO[1] - 10, LO[2] + 0.6])   # open at the front, cut at t' HI-0.6
def splice(F):
    # the whole carrier in front of t' -12 is re-meshed from the field (so A/B/now-remeshed read the same, no seams on show);
    # behind t' -12 (the plug, inside the socket) it stays the exact Onshape mesh
    m = G.mesh(F, simp=0.0005, smooth=16)
    return (car - inner) + (m ^ inner)
newA = splice(FA); log('A mesh', newA.status())
newA = newA - cav_bore - bore_out - cav_stem - foot - cav_rod
newA = max(newA.decompose(), key=lambda m: m.volume())
# ---- B: the real button cap + tell sleeve, turned about z so they press along -x, crown at x 164.5
th = math.atan2(AXH[1], AXH[0])                                                            # angle of d' from +x (deg ~37.3)
capW = btnW ^ xf(box(7.9, 20, -40, -15, 230.5, 260), S2W)                                 # the cap (stem removed)
cb = np.array(capW.bounding_box()); cc = (cb[:3] + cb[3:]) / 2
def Rz(a, c):
    c_, s_ = math.cos(a), math.sin(a); R = np.eye(4); R[:2, :2] = [[c_, -s_], [s_, c_]]
    Tm = np.eye(4); Tm[:3, 3] = c; Ti = np.eye(4); Ti[:3, 3] = -np.asarray(c); return Tm @ R @ Ti
TB_C = -27.5                                                                                # cap centre t' (same as today)
capR = xf(capW, Rz(-th, cc))
MB = Rz(-th, cc)
for it in range(6):                                                                         # put the cap's S centre at (t', z) = (TB_C, 244), crown at x 164.5
    cS = np.array(xf(xf(capW, MB), W2S).bounding_box()); c3 = (cS[:3] + cS[3:]) / 2
    sh = S2W[:3, :3] @ np.array([0.0, TB_C - c3[1], Z_B - c3[2]]); Mt = np.eye(4); Mt[:3, 3] = sh; MB = Mt @ MB
    dx = XP - xf(capW, MB).bounding_box()[3]; Mt = np.eye(4); Mt[0, 3] = dx; MB = Mt @ MB
capB = xf(capW, MB); tellB = xf(tellW, MB)
toolB = xf(xf(cav_bore + bore_out, S2W), MB)
capS = xf(capB, W2S); bS = np.array(capS.bounding_box()); cS = (bS[:3] + bS[3:]) / 2
xS = np.array([AXH[0], -AXH[1] / 1.0, 0.0]); xS = np.array([0.79577626, -0.6083053 * 0 - 0.60559074, 0.0])   # world +x in S (d', t')
u = cS - 3.2 * xS                                                                           # under the cap's centre
def blk(c, hd, ht, z0, z1): return box(c[0] - hd, c[0] + hd, c[1] - ht, c[1] + ht, z0, z1)
stemB_S = mf.Manifold.batch_hull([blk(u, 1.1, 2.5, 232.5, 236.0), box(7.9, 10.1, -30.0, -25.0, 213.0, 217.0)])   # 2.2 plate down to the rod's front end
STROKE = 3.0
pocketB = mf.Manifold.batch_hull([blk(u, 1.4, 2.8, 232.0, 236.5), blk(u - STROKE * xS, 1.4, 2.8, 232.0, 236.5),
                                  box(7.6, 10.4, -30.3, -24.7, 212.5, 217.5), box(7.6 - STROKE * 0.796, 10.4, -30.3, -24.7 + STROKE * 0.606, 212.5, 217.5)])
log('B parts placed; cap S bbox', np.round(bS, 2))
newB = splice(FB) - xf(toolB, W2S) - cav_rod - pocketB - xf(capB.hull(), W2S)
newB = max(newB.decompose(), key=lambda m: m.volume())
log('B mesh', newB.status())
out = {}
for k, m in [('A_carrier', xf(newA, S2W)), ('B_carrier', xf(newB, S2W)), ('B_cap', capB), ('B_tell', tellB), ('B_stem', xf(stemB_S, S2W))]:
    save(k, m); bb = m.bounding_box(); out[k] = dict(x_max=round(bb[3], 2), vol=round(m.volume(), 1))
out['B_cap_centre_S'] = np.round((bS[:3] + bS[3:]) / 2, 2).tolist(); out['theta_deg'] = round(math.degrees(th), 2)
out['clash_A_button'] = round((xf(newA, S2W) ^ btnW).volume(), 2); out['clash_A_tell'] = round((xf(newA, S2W) ^ tellW).volume(), 2)
out['clash_B_stem'] = round((newB ^ stemB_S).volume(), 2); out['clash_B_cap'] = round((xf(newB, S2W) ^ capB).volume(), 2); out['clash_B_tell'] = round((xf(newB, S2W) ^ tellB).volume(), 2)
out['orig_carrier_vol'] = round(carW.volume(), 1)
json.dump(out, open('options.json', 'w'), indent=1); log(json.dumps(out))
