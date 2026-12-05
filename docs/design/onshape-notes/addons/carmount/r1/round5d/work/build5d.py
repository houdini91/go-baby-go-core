#!/usr/bin/env python3
"""carmount r1 round 5d (D-cm-022): a CLEAN seat-out. APPROXIMATE CONCEPT meshes for static renders + the local checks.
Seat out = the page-8 aluminium ladder (2 x 6061-T6 30x30x2 side to side on the end shoes, D-cm-015/017) with the whole
printed stack (4 clips + 2 strips + 2 front pads + 2 rear pads) replaced by ONE printed SADDLE per side and angle:
  - RAIL (x 32..60) under the chair's two M6: top = the chair underside plane (the wedge, 0/10/20/30 deg), keys into the
    car-ready base's sockets (D-cm-018), an arch underneath sized to the LC3 moment, wraps both beams;
  - FRONT BLOCK (x 60..152) over the front beam: grips it only at x 130..152 (inboard relieved 1 mm), so the chair's
    front load reaches the beam near its supports (the page-7 pad role); a 45 deg fin joins it to the rail;
  - the 300 mm bridge now hangs UNDER the rear beam (same tube; under uplift its ends press up on the beam, no end bolts);
    one M6 per side ties saddle + rear beam + bridge at x +-45. Rear beam at car y >= 37 so the bridge clears the rear ledge.
  - prints on its inner face (x up): notches, windows and nut pockets are vertical prisms; teardrops; 45 deg roofs.
Fasteners: 4 x M6x35 (the chair's bolts) + 2 x M6x80 (stack), Ø20 washer under each nut; end shoes unchanged (8 x M5x25).
Reuses page8/work/build8.py (-> page7 build7 -> page4 build) as a library (read-only).
Writes work/assets/{meshes.b64.txt, scenes.json}, work/grams5d.json, work/saddle_meta.json, work/stl/saddle_<th>.stl."""
import base64, importlib.util, json, math, os, sys
import numpy as np
import manifold3d as mf

HERE = os.path.dirname(os.path.abspath(__file__))
R1 = os.path.abspath(os.path.join(HERE, '../..'))
spec = importlib.util.spec_from_file_location('b8', os.path.join(R1, 'page8/work/build8.py'))
B8 = importlib.util.module_from_spec(spec); spec.loader.exec_module(B8)
P, B7, CM = B8.P, B8.B7, B8.CM
box, cyl, xform, T, apply, add, inst = P.box, P.cyl, P.xform, P.T, P.apply, P.add, P.inst
MESHES = P.MESHES
OUT = os.path.join(HERE, 'assets')

# ------------------------------------------------------------------ constants (car frame mm, side +x; mirrored for -x)
X_IN, X_RI, X_OUT = 32.0, 60.0, 152.0                # inner face (= print bed), inner rail | front block, outer face
X_SNUG = 130.0                                        # front notch is snug only for x >= X_SNUG (inner part relieved)
X_STACK = 45.0                                        # the rear stack bolt (under the chair-bolt column)
CL, RELIEF = 0.3, 1.0
LIP_R = 3.0                                           # rear lip behind the rear tube (rear wall at y ~1.5)
FB_BACK, FB_FRONT = 6.0, 5.0                          # front block: wall behind / lip in front of the front tube
CHAIR_L, STACK_L = 35, 80                             # M6 x 35 (chair, 4) and M6 x 80 (rear beam + bridge, 2)
SKIN = 8.0                                            # plastic between the chair underside and the chair-bolt washer
FLOOR = 8.0                                           # plastic between the rear-tube top and the stack-bolt washer
B_IN = 13.33                                          # PETG hot bend allowable, in-layer (r5)
R_UP = 961.0                                          # LC3 rear-beam uplift per side with the rear beam at chair y 81 (r4c beam_forces)
BRIDGE_DY = 0.0                                       # bridge straight under the rear beam
YR_MIN = 37.0                                         # rear beam centre >= car y 37: the bridge under it clears the 20 mm rear ledge (page 8: 20)
STACK_DY = 6.0                                        # stack bolt 6 mm forward of the rear-beam centre (inside the tube)
RAIL_MIN_OVER_REAR = 23.0                             # rail top over the rear tube >= floor 8 + washer + nut + 7.6 cap
R_PROF = 7.0                                          # profile corner radius (concept; every visible edge round)
WASH_D, WASH_T, NUT_H = 20.5, 1.8, 5.6                # Ø20 washer + M6 nut pocket (clearance)


def cs_poly(poly):
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))
    if a < 0: poly = poly[::-1]
    return mf.CrossSection([np.array(poly, float)], mf.FillRule.Positive)


def roundcs(cs, r):
    return cs.offset(-r, mf.JoinType.Round, 2.0, 24).offset(r, mf.JoinType.Round, 2.0, 24)


def ext_x(cs, x0, x1):
    """CrossSection in (y, z) extruded along x from x0 to x1"""
    Mx = np.array([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]])
    return xform(mf.Manifold.extrude(cs, x1 - x0), Mx)


def ztop_at(M, y):
    """car z of the chair underside plane at car y (the plane is constant in x: tilt is about x)"""
    o = apply(M, (0, 0, 0)); nz = M[:3, :3] @ np.array([0, 0, 1.0])
    return float(o[2] - nz[1] / nz[2] * (y - o[1]))


def tube_cs(yc, zb, zt, grow=0.0):
    h = 15.0 + CL + grow
    return mf.CrossSection.square((2 * h, zt - zb + 60)).translate((yc - h, zb - 60 + CL + grow))


def teardrop(r, z0, z1, x, y, M=None, up=1):
    """hole along local z with a 45 deg peak toward local x sign `up` (= car +x = up in print)"""
    c = cyl(r, z0, z1, x, y, seg=20); k = box(min(x, x + up * r * 1.414), max(x, x + up * r * 1.414), y - 0.05, y + 0.05, z0, z1)
    return mf.Manifold.batch_hull([c, k]) if M is None else mf.Manifold.batch_hull([xform(c, M), xform(k, M)])


def pocket(x, y, z0, up, cap=11.0):
    """washer (Ø20) at local z [z0, z0+WASH_T] + nut above it, built in a frame whose z is the bolt axis; `up` (+1/-1) is
    the local-x sign of the print-up direction (car +x). Adds a 45 deg roof toward `up`, truncated at `cap` (flat <= 7)."""
    R = WASH_D / 2; h = max(R * math.sqrt(2) - cap, 0.5)
    w = cyl(R, z0, z0 + WASH_T, x, y, seg=32) + P.hexprism(10.4, z0 + WASH_T - 0.01, z0 + WASH_T + NUT_H, x, y)
    ap = box(x + up * cap - 0.05, x + up * cap + 0.05, y - h, y + h, z0, z0 + WASH_T + NUT_H)
    return mf.Manifold.batch_hull([w, ap])


def run_to(w, dx):
    """sweep a pocket along car x by dx (to the bed face)"""
    return mf.Manifold.batch_hull([w, w.translate((dx, 0, 0))])


def saddle(M, yf, yr, zb, zt, side=1):
    """ONE printed saddle (car frame, built for +x, mirrored for side -1). Printed on its inner face (x = X_IN down):
    every notch, window and nut slot is then a vertical prism. Returns (manifold, info)."""
    yr0 = max(yr - 15.0 - CL - LIP_R, 1.7); yf1 = yf + 15.0 + CL + FB_FRONT
    ye = float(apply(M, (0, -90, 0))[1])                         # chair front edge (car y)
    yn = min(ye, yf1)
    top = lambda y: ztop_at(M, y) - 0.15                   # 0.15 mm under the chair plane (no coplanar faces)
    def body(y0):
        poly = [(y0, zb), (yf1, zb), (yf1, zt + 8.0)]
        poly.append((yn, top(yn)) if yn < yf1 - 1 else (yf1, top(yf1)))
        poly.append((y0, top(y0)))
        return cs_poly(poly)
    yb0 = yf - 15.0 - CL - FB_BACK
    hp = sorted([apply(M, (hx, hy, 0)) for hx, hy in P.HOLES if apply(M, (hx, hy, 0))[0] > 0], key=lambda p: p[1])
    y_rear_bolt = float(hp[0][1])
    # rail: full profile, with an ARCH (open at the bottom) from the rear tube's cheek to the front block; the arch rises
    # in a haunch (quarter ellipse) to the top chord just in front of the rear chair bolt, so the uplift path stays deep
    rail = body(yr0)
    # the uplift path (rear beam pulls the saddle down at the stack bolt, the chair pulls it up at its rear bolt) needs the
    # full depth from the rear tube to the rear chair bolt: the arch starts at that bolt and rises in a haunch
    y0a, yb = y_rear_bolt + 8.0, yb0 - 8.0
    ys = yr + STACK_DY
    def chord(y):
        """top-chord depth needed at y: LC3 saddle moment (rear beam pulls 860 N down at the stack bolt, the chair's rear bolt
        pulls 1,062 up) on a solid 28-wide PETG section at 2 x (13.33 in-layer), + 4 mm; >= 24 (front chair-bolt nut)"""
        Mm = abs(R_UP * (y - ys) - 1062.0 * max(0.0, y - y_rear_bolt))
        return max(24.0, math.sqrt(6 * 2 * Mm / (B_IN * (X_RI - X_IN))) + 7.0)
    arch = None
    if yb - y0a > 30:
        yy = np.linspace(y0a + 30, yb, 24)
        zz = [top(y) - chord(y) for y in yy]
        if max(zz) - zb > 14:
            pts = [(y0a, zb - 20)]
            zh = zz[0]
            for t_ in np.linspace(0, np.pi / 2, 12)[1:]:
                pts.append((y0a + 30 - 30 * math.cos(t_), zb + (zh - zb) * math.sin(t_)))
            pts += list(zip(yy[1:], zz[1:])) + [(yb, zb - 20)]
            arch = cs_poly(pts) ^ cs_poly([(-50, zb - 30), (300, zb - 30), (300, top(300) - 24), (-50, top(-50) - 24)])
            if arch.area() > 100: rail = rail - arch
            else: arch = None
    rail = roundcs(rail, R_PROF)
    # front column window (shared by the rail and the front block, so the front is one ring tube along x):
    # the profile interior 5.5 mm in from every face, above the front tube + 8, clear of the chair-bolt bands
    blk = roundcs(body(yb0), R_PROF)
    dn = -(M[:3, :3] @ np.array([0, 0, 1.0]))
    bands = None
    for p in hp:
        q = p + dn * (CHAIR_L - P.CB_FLOOR + 4)
        bd = mf.CrossSection.batch_hull([mf.CrossSection.circle(WASH_D / 2 + 4.0, 24).translate((p[1], p[2])), mf.CrossSection.circle(WASH_D / 2 + 4.0, 24).translate((q[1], q[2]))])
        bands = bd if bands is None else bands + bd
    inner = blk.offset(-5.5, mf.JoinType.Round, 2.0, 24) - cs_poly([(-50, zb - 30), (300, zb - 30), (300, zt + 8), (-50, zt + 8)])
    inner_r = roundcs(inner - bands, 4.0) if bands is not None else roundcs(inner, 4.0)
    inner = roundcs(inner, 4.0)
    bw = inner if inner.area() > 150 else None
    rail_cs = rail - tube_cs(yr, zb, zt) - tube_cs(yf, zb, zt, RELIEF)
    if inner_r.area() > 150: rail_cs = rail_cs - inner_r
    g = ext_x(rail_cs, X_IN, X_RI)
    # front block: x X_RI..X_OUT over the front tube; relieved inboard of X_SNUG
    fb = None
    c = blk if bw is None else blk - bw
    fb = ext_x(c, X_RI - 2, X_OUT)
    relief = mf.Manifold.batch_hull([ext_x(tube_cs(yf, zb, zt, RELIEF), X_RI - 3, X_SNUG), ext_x(tube_cs(yf, zb, zt, 0.0), X_RI - 3, X_SNUG + RELIEF)])
    fb = fb - relief - ext_x(tube_cs(yf, zb, zt, 0.0), X_SNUG, X_OUT + 1)   # 45 deg step from the relief to the snug grip
    # 45 deg FIN: the block rises outward at 45 deg from the rail and meets the chair plane at X_SNUG (prints x-up)
    z_low = max(zt + 10.0, max(top(yb0), top(yf1)) - (X_SNUG - X_RI))
    fb = fb.trim_by_plane((1 / math.sqrt(2), 0, -1 / math.sqrt(2)), (X_RI - z_low) / math.sqrt(2))
    g = g + fb
    info = dict(front_edge_y=round(ye, 1), arch=bool(arch is not None), window_block=bool(bw is not None))
    # chair bolts: M6 x CHAIR_L from the chair counterbore floor (chair z 16) along the chair normal; washer + nut, slot to X_IN
    for hx, hy in P.HOLES:
        p = apply(M, (hx, hy, 0))
        if p[0] <= 0: continue
        g = g - teardrop(3.3, -(CHAIR_L - P.CB_FLOOR) - 3, 1, hx, hy, M, up=-1)      # chair x = car -x
        w = xform(pocket(hx, hy, -SKIN - WASH_T - NUT_H, -1), M)
        g = g - run_to(w, X_IN - 3 - p[0])
        k = (CM.key_sock(hx, hy) + box(hx - 12.6, hx + 12.6, hy - 4.6, hy + 4.6, -2.0, 0.5)) - teardrop(3.3, -3, 5, hx, hy, None, up=-1)
        g = g + xform(k, M)
    # the rear stack bolt: up from under the bridge, through bridge + rear beam; washer on an 8 mm floor, then the nut
    g = g - teardrop(3.3, zb - 5, zt + 60, X_STACK, ys)
    g = g - run_to(pocket(X_STACK, ys, zt + FLOOR, 1), X_IN - 3 - X_STACK)
    nut_top = zt + FLOOR + WASH_T + NUT_H
    info['plastic_above_stack_nut'] = round(top(ys) - nut_top, 1)
    info['y_rear_chair_bolt'] = round(y_rear_bolt, 1); info['y_stack'] = round(ys, 1); info['top_snug'] = round(top(yf), 1)
    info['rail_top_over_rear_tube'] = round(top(yr) - zt, 1)
    # keep the main body (drop slivers), report what was dropped
    parts = g.decompose()
    if len(parts) > 1:
        big = max(parts, key=lambda q: q.volume()); info['dropped_mm3'] = round(float(sum(q.volume() for q in parts) - big.volume()), 1)
        g = big
    if side < 0: g = xform(g, np.diag([-1, 1, 1, 1.0]))
    return g, info


# ------------------------------------------------------------------ scene
L_SADDLE = 'PETG printed: ONE saddle per side ({g:.0f} g), the whole seat-out stack in one part: drops over both beams, chair bolts straight into it'
L_TUBE = 'ALUMINIUM 6061-T6: 2 × 30×30×2 beams, side to side on the end shoes (as page 8)'
L_BRIDGE = 'ALUMINIUM: the 300 mm bridge, now hidden UNDER the rear beam'
L_SHOE = 'PETG printed: 4 end shoes on the side ledges (unchanged)'
L_CHAIR = 'CHAIR (light): the GbG chair; purple = car-ready base (keyed sockets)'
GRAMS = {}


def ctx(key='M'):
    cid, title = P.CARS[key]; B7.CUR[0] = key
    return B7.ctx_for(key, cid, title)


def layout(C, th):
    d, rim, sh = C['d'], C['rim'], C['sh']
    zb = sh + 4.0; zt = zb + 30.0; zc = zt + 38.0          # chair underside at 0 deg = page 8 (zt + bridge 30 + cap 8)
    MB = B7.pose_low(0, rim, zc); M = MB if th == 0 else B7.tilt_pose(th, rim, zc)
    yf = float(apply(MB, (0, -80, 0))[1]); yr = max(float(apply(MB, (0, 100, 0))[1]), YR_MIN)
    lift = max(0.0, RAIL_MIN_OVER_REAR - (ztop_at(M, yr) - zt))       # room for the rear stack nut (tilted chair dips at the back)
    M = T(0, 0, lift) @ M
    return dict(lift=round(lift, 1), zb=zb, zt=zt, zc=zc, MB=MB, M=M, yf=yf, yr=yr, wx=d['W'] / 2, Lt=round(d['W'] - 14.0))


def seat_out5d(C, th, labels=True, tag=None):
    key = C['key']; Lw = layout(C, th); M, yf, yr, zb, zt, wx, sh = Lw['M'], Lw['yf'], Lw['yr'], Lw['zb'], Lw['zt'], Lw['wx'], C['sh']
    tag = tag or f'{key}_{th}'
    lab = (lambda t: t) if labels else (lambda t: None)
    A = [inst(f'car_{key}_out', label=lab(B7.L_CAR_OUT), group='car', clip='car')]
    A += B8.chair_insts(M, lambda t: None, explode=(0, 0, 260))
    for it in A:
        if it['mesh'] == 'chair_base': it['label'] = lab(L_CHAIR)
    tn = f'altube_{key}'
    if tn not in MESHES: add(tn, B7.altube(Lw['Lt']), 'alu')
    if 'albridge' not in MESHES: add('albridge', B7.altube(300), 'alu')
    A.append(inst(tn, T(0, yf, zb), explode=(0, 70, -70), group='tube', label=lab(L_TUBE)))
    A.append(inst(tn, T(0, yr, zb), explode=(0, -70, -70), group='tube'))
    A.append(inst('albridge', T(0, yr + BRIDGE_DY, zb - 30), explode=(0, -70, -175), group='bridge', label=lab(L_BRIDGE)))
    # end shoes + bars + M5 (unchanged page-7/8 parts)
    if 'm5_25' not in MESHES: add('m5_25', P.screw(25, d=5, head_d=8.5, head_h=4), 'screw')
    if 'nut_m5' not in MESHES: add('nut_m5', P.nut(8, 4, 5), 'screw')
    for s in (-1, 1):
        for yb, end in ((yf, 'front'), (yr, 'rear')):
            ym = -30.0 if end == 'front' else 1.5 - yb
            sn = B7.part(f'shoe5d_{key}_{s}_{end}', B7.shoe7(s, ym).translate((s * wx, yb, sh)), 'end shoe')
            A.append(inst(sn, explode=(s * 60, 0, -40), group='shoe', label=(lab(L_SHOE) if (s < 0 and end == 'front') else None)))
            bn = B7.part(f'bar5d_{key}_{s}_{end}', xform(B7.bar7(ym), np.diag([s, 1, 1, 1.0])).translate((s * wx, yb, sh - 10.3)), 'backing bar')
            A.append(inst(bn, explode=(s * 60, 0, -90), group='shoe'))
            for xx, yy in B7.m5_xy(ym):
                A.append(inst('m5_25', T(s * (wx + xx), yb + yy, sh + 4), explode=(s * 60, 0, 40), group='shoebolt'))
                A.append(inst('nut_m5', T(s * (wx + xx), yb + yy, sh - 10.3 - 6 - 2), explode=(s * 60, 0, -120), group='shoebolt'))
    # saddles
    info = {}
    for s in (-1, 1):
        g, inf = saddle(M, yf, yr, zb, zt, s)
        n = B7.part(f'saddle_{tag}_{s}', g, f'saddle {th}°'); GRAMS.setdefault(th, B7.GRAMS[f'saddle {th}°'][-1])
        A.append(inst(n, explode=(s * 60, 0, 110), group='saddle', label=(lab(L_SADDLE.format(g=B7.GRAMS[f'saddle {th}°'][-1])) if s > 0 else None)))
        info = inf
    # bolts: M6 x 35 (chair, 4) + M6 x 80 (rear stack, 2), each with a Ø20 washer under its nut
    for nm, L in (('m6_c', CHAIR_L), ('m6_s', STACK_L)):
        if nm not in MESHES: add(nm, P.screw(L, washer_d=20), 'screw')
    if 'm6_su' not in MESHES: add('m6_su', xform(P.screw(STACK_L, washer_d=20), np.diag([1, -1, -1, 1.0])), 'screw')
    if 'nutw' not in MESHES: add('nutw', P.nut().translate((0, 0, WASH_T + 2.8)) + B7.washer().translate((0, 0, WASH_T)), 'screw')
    if 'nutw_d' not in MESHES: add('nutw_d', xform(P.nut().translate((0, 0, WASH_T + 2.8)) + B7.washer().translate((0, 0, WASH_T)), np.diag([1, 1, -1, 1.0])), 'screw')
    for hx, hy in P.HOLES:
        A.append(inst('m6_c', M @ T(hx, hy, P.CB_FLOOR), explode=(np.sign(apply(M, (hx, hy, 0))[0]) * 60, 0, 260), group='m6'))
        A.append(inst('nutw_d', M @ T(hx, hy, -SKIN), explode=(np.sign(apply(M, (hx, hy, 0))[0]) * 60 - np.sign(apply(M, (hx, hy, 0))[0]) * 70, 0, 110), group='nut'))
    ys = yr + STACK_DY
    for s in (-1, 1):
        A.append(inst('m6_su', T(s * X_STACK, ys, zb - 30), explode=(0, -70, -270), group='m6'))
        A.append(inst('nutw', T(s * X_STACK, ys, zt + FLOOR), explode=(s * 60 - s * 70, 0, 110), group='nut'))
    meta = dict(lift=Lw['lift'], yf=round(yf, 1), yr=round(yr, 1), zb=zb, zt=zt, zc=Lw['zc'], tube_len=Lw['Lt'], **info,
                fits=bool(apply(M, (0, -90, 0))[1] <= C['d']['ol'] - 10))
    return A, M, meta


CALLOUT = ('<b>Bolts, seat-out kit: one size, M6.</b> 4 × M6×35 (the chair\'s own bolts, into nuts held in the saddles) + '
           '2 × M6×80 (up through bridge and rear beam into the saddles). Ø20 washer under every nut. '
           'End shoes: 8 × M5×25 (unchanged).')


def main():
    B8.load_chair8()
    C = ctx('M')
    configs, facts = {}, {'M': dict(title=C['title'])}
    stl_dir = os.path.join(HERE, 'stl'); os.makedirs(stl_dir, exist_ok=True)
    for th in (0, 10, 20, 30):
        A, M, m = seat_out5d(C, th)
        configs[f's_{th}'] = dict(scene='s', angle=th, insts=A, callout=CALLOUT,
                                 title=f'Seat out, {"no tilt" if th == 0 else f"{th}° tilt"}: one saddle per side — {C["title"]}')
        facts['M'][f's{th}'] = m
        MESHES[f'saddle_M_{th}_1'].export(os.path.join(stl_dir, f'saddle_{th}.stl'))
    facts['M'].update(sh=C['sh'], W=C['d']['W'], ol=C['d']['ol'])
    json.dump({th: facts['M'][f's{th}'] for th in (0, 10, 20, 30)}, open(os.path.join(HERE, 'saddle_meta.json'), 'w'), indent=1)
    print('EMPTY', [n for n, t in MESHES.items() if len(t.faces) == 0])
    os.makedirs(OUT, exist_ok=True)
    P.write_glb(os.path.join(OUT, 'meshes.glb'), MESHES)
    raw = open(os.path.join(OUT, 'meshes.glb'), 'rb').read()
    open(os.path.join(OUT, 'meshes.b64.txt'), 'w').write(base64.b64encode(raw).decode())
    os.remove(os.path.join(OUT, 'meshes.glb'))
    json.dump(dict(configs=configs, facts=facts, kinds=P.KIND), open(os.path.join(OUT, 'scenes.json'), 'w'), separators=(',', ':'))
    G = {k: v for k, v in B7.GK.get('M', {}).items()}
    json.dump(dict(grams=G, facts=facts), open(os.path.join(HERE, 'grams5d.json'), 'w'), indent=1)
    print(json.dumps(facts['M'], indent=1))
    print({k: (min(v.values()), max(v.values())) for k, v in G.items()})
    print('meshes', len(MESHES), 'tris', sum(len(t.faces) for t in MESHES.values()))


if __name__ == '__main__':
    main()
