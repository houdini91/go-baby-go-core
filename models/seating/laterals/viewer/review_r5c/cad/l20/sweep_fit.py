# lane 20, Concept A feasibility: does a ONE-PIECE slider whose bolt travels along the button's press direction U = -x fit in the
# plug? In the S frame U = (-0.796, +0.608) (d', t'): retracting moves the bolt INBOARD and REARWARD. For a bolt of width w_n
# (normal to U), engagement e (along U, past the wall d' 19.85), guided length g inside the plug, stroke to the hard stop
# e + 0.9: scan the pocket's front-face position t_f (where it meets the wall) and check
#   (1) the bolt swept over the stroke stays inside the plug: rear-inboard corner t' <= XT_END - 1.2 (plug rear wall);
#   (2) the pocket's deepest corner keeps >= 2.5 skin to the wing's outer face (+ BULGE_ADD, total bulge <= 15) (outer face
#       ray-cast on left_wing.stl at z 232/244/256);
#   (3) the pocket opening stays >= 3.7 behind the mouth face (t' >= -10.5: the R3 lip roll + 0.7);
#   (4) bearing flat = (e - setbacks) x (h - 3): the wall edge between the socket wall and a face // U is 52.6 deg (R1.5 setback
#       1.5 / tan 26.3 = 3.04), the bolt tip R1.5 (1.5).
# The same for a bolt that travels SQUARE to the wall (along -d'): no t' sweep, 90 deg wall edge (setback 1.5).
# usage: <py> l20/sweep_fit.py
import sys, os, math, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
w = sframe.loadS('left_wing.stl')
def outer(t):
    ds = []
    for z in (232, 244, 256):
        loc, _, _ = w.ray.intersects_location([[11.0, t, z]], [[1, 0, 0]])
        h = sorted(x for x in loc[:, 0] if x > 11)
        ds.append(h[1] if len(h) > 1 else 99)
    return min(ds)
T_OPEN_MIN = -10.5; WALL = 19.85; XT_END = 10.0; BULGE_ADD = 1.5; SKIN = 2.5; H_B = 24.0
def check(mode, e, w_n, g):
    if mode == 'U':
        u = np.array([-0.7958, 0.6083]); setb = 1.5 / math.tan(math.radians(52.6 / 2))
    else:
        u = np.array([-1.0, 0.0]); setb = 1.5
    nrm = np.array([-u[1], u[0]]) if mode == 'U' else np.array([0.0, 1.0])
    if nrm[1] < 0: nrm = -nrm
    L = e + 0.35 + g; stroke = e + 0.9
    flat = (e - setb - 1.5) * (H_B - 3.0)
    ok_t = []
    for tf in np.arange(-8.0, 9.01, 0.25):
        p_front_wall = np.array([WALL, tf])                       # front side of the bolt meets the wall here
        tip_front = p_front_wall - u * e                             # latched tip (front corner)
        in_front = tip_front + u * L                                # inboard end, front corner (latched)
        in_rear = in_front + nrm * (w_n / abs(nrm @ np.array([0, 1])) * abs(nrm[1]) if False else 0) + nrm * w_n
        in_rear_pressed = in_rear + u * stroke
        tip_rear = tip_front + np.array([0.0, w_n / abs(nrm[1])])     # tip end face // the wall (d' const): its rear corner at the same depth
        c1 = in_rear_pressed[1] <= XT_END - 1.2 and in_rear[1] <= XT_END - 1.2
        deep = [tip_front, tip_rear]
        skins = [outer(p[1]) + BULGE_ADD - (p[0] + 0.35) for p in deep]
        c2 = min(skins) >= SKIN
        t_open = min(tf, tip_front[1]); c3 = t_open >= T_OPEN_MIN
        if c1 and c2 and c3: ok_t.append((round(tf, 2), round(min(skins), 2), round(in_rear_pressed[1], 2)))
    return L, stroke, flat, ok_t
print("mode e   w_n  g  | bolt L  stroke  bearing flat mm2 | feasible t_f (t_f, min skin, swept rear t')")
for mode in ('U', 'D'):
    for e in (6.0, 7.0, 8.0):
        for w_n in (6.0, 8.0):
            for g in (3.0,):
                L, st, fl, ok = check(mode, e, w_n, g)
                print(f"{mode:4s} {e:3.1f} {w_n:4.1f} {g:3.1f} | {L:5.2f} {st:6.2f} {fl:8.1f} | " + (f"{len(ok)} positions, t_f {ok[0][0]}..{ok[-1][0]}, e.g. {ok[len(ok)//2]}" if ok else "NONE"))
# why U fails (e 7, w_n 6, g 3): per t_f the three numbers
u = np.array([-0.7958, 0.6083]); nrm = np.array([0.6083, 0.7958]); e, w_n, g = 7.0, 6.0, 3.0; L = e + 0.35 + g; st = e + 0.9
print("U e 7 w_n 6: t_f | swept rear-inboard corner t' (<= 8.8) | min pocket skin (>= 2.5, with +1.5 bulge) | opening front t' (>= -10.5)")
for tf in np.arange(-8.0, 9.01, 2.0):
    tip = np.array([WALL, tf]) - u * e; inr = tip + u * L + nrm * w_n
    sk = min(outer(p[1]) + BULGE_ADD - (p[0] + 0.35) for p in (tip, tip + np.array([0.0, w_n / 0.7958])))
    print(f"  {tf:5.1f} | {(inr + u * st)[1]:6.2f} | {sk:5.2f} | {min(tf, tip[1]):6.2f}")
