"""Hip forward loss and rise at 10/20/30 deg vs rear-wall/rim height h_w (above the chair underside), F0 vs F1 rim pivot.
Imports fit_legroom geometry. Control: h_w = 0 must give ~0 forward loss for F0 (nothing to clear)."""
import sys, numpy as np
sys.argv = ['x', '/dev/null']
exec(open('fit_legroom.py').read().split("out = {'rows'")[0])
print(f"{'h_w':>4s} " + ' '.join(f'F0 {t}° (fwd,up)   F1 {t}° (fwd,up)' for t in (10, 20, 30)))
for hw in (0, 50, 100, 150, 200, 265, 310):
    row = []
    for th in (10, 20, 30):
        R, t, _ = place_f0(th, hw); h0 = R @ HIP + t
        R1 = rot(th); t1 = np.array([wall_y(hw), hw]) - R1 @ BACK(hw); h1 = R1 @ HIP + t1
        row.append(f"   ({HIP[0]-h0[0]:5.0f},{h0[1]-HIP[1]:4.0f})        ({HIP[0]-h1[0]:5.0f},{h1[1]-HIP[1]:4.0f})")
    print(f"{hw:4d} " + ''.join(row))
R, t, _ = place_f0(30, 0); print('CONTROL h_w 0, F0 30deg forward loss', round(HIP[0] - (R @ HIP + t)[0], 1), '(must be <= 0: tilting about the rear-bottom edge moves the hip BACK when no wall)')
