#!/usr/bin/env python3
"""round 11 gate-3 proofs (paper + concept meshes). Every check has a negative control that must come back red,
else UNDETERMINED. Writes proofs11.json. usage: proofs11.py [layout strength ahead clash drop trap]"""
import sys, json, time, subprocess
from d11 import *
sys.path.insert(0, os.path.join(R1, 'round8/work'))
import strength8 as S8
OUTJ = os.path.join(HERE, 'proofs11.json')
RES = json.load(open(OUTJ)) if os.path.exists(OUTJ) else {}
BEND, SHEAR, BEAR = 13.33, 6.0, 8.33
def save(): json.dump(RES, open(OUTJ, 'w'), indent=1, default=float)
def verdict(ok, red): return 'UNDETERMINED' if not red else ('PASS' if ok else 'FAIL')


def inside(a, b, m=0.0): return a[0] >= b[0] + m - 1e-9 and a[1] <= b[1] - m + 1e-9


def layout_check(teeth, heads, gaps_ok, drop, positions, clr=2.0, margin=1.0):
    """teeth (chair y) must be fully under one head at every position, and fully inside a free span (no rail) at drop"""
    rows = []
    free = []                                   # complement of heads in -200..200
    edges = sorted(heads); y = -200.0
    for a, b in edges: free.append((y, a)); y = b
    free.append((y, 200.0))
    ok = True
    for t in teeth:
        for p in positions:
            r = (t[0] - p, t[1] - p); held = any(inside(r, h, margin) for h in heads)
            rows.append(dict(tooth=t, pos=p, runner=r, held=held)); ok &= held
        r = (t[0] - drop, t[1] - drop); passes = any(inside(r, f, clr) for f in free)
        rows.append(dict(tooth=t, pos=f'drop {drop}', runner=r, passes=passes)); ok &= passes
    return ok, rows


def layout():
    ok, rows = layout_check(L['teeth'], L['heads'], None, L['drop'], L['positions'])
    # control: page13 sketch (gaps -55..-30 and 4..28, teeth 20 long at the gap centres, drop at +25, positions 0/+25 measured as slide)
    # page13: heads (-80,-55) (-30,4) (28,80); teeth centred in the gaps at drop; chair engaged after sliding back 25 -> "+25 not held"
    heads13 = [(-80.0, -55.0), (-30.0, 4.0), (28.0, 80.0)]
    teeth13 = [(-42.5 + 25 - 10, -42.5 + 25 + 10), (16.0 + 25 - 10, 16.0 + 25 + 10)]        # chair y (drop at +25)
    okc, rowsc = layout_check(teeth13, heads13, None, 25.0, (0.0,), margin=1.0)
    okc2, rowsc2 = layout_check(teeth13, heads13, None, 25.0, (0.0, -25.0), margin=1.0)      # page13 asked at 0 and +25 -> as teeth go 25 further
    # spool bolt heads vs rail: spot face Ø21 at 16 / 96 + 1.5 wall must be outside every head
    sp = [(y - L['spot_d'] / 2 - 1.5, y + L['spot_d'] / 2 + 1.5) for y in L['spool_y']]
    clear = all(h[1] <= s[0] or h[0] >= s[1] for h in L['heads'] for s in sp)
    ctl_clear = all(h[1] <= s[0] or h[0] >= s[1] for h in [(-80.0, 84.0)] for s in sp)     # a continuous rail (no break)
    # ligaments (runner y, along the runner centre line): holes Ø6.6, nut slots ±10.3 (Ø20 washer), spot faces Ø21, tack Ø4.5
    feats = [('lock', y, 3.3) for y in L['lock_runner']] + [('tack', L['access'][1], 2.25)] + [('spot', y, 10.5) for y in L['spool_y']]
    lig = []
    for i in range(len(feats)):
        for j in range(i + 1, len(feats)):
            a, b = feats[i], feats[j]; lig.append((a[0], a[1], b[0], b[1], round(abs(a[1] - b[1]) - a[2] - b[2], 1)))
    slots = [(y - 10.3, y + 10.3) for y in L['lock_runner']]
    slot_gap = round(min(slots[i + 1][0] - slots[i][1] for i in range(len(slots) - 1)), 1)
    # chair pan (top) ligaments: counterbores Ø21 at lock_chair, access Ø13 at access, filled hole 54.5
    cf = [('cb', y, 10.5) for y in L['lock_chair']] + [('acc', y, 6.5) for y in L['access']]
    cl = [(a[0], a[1], b[0], b[1], round(abs(a[1] - b[1]) - a[2] - b[2], 1)) for i, a in enumerate(cf) for b in cf[i + 1:]]
    # access hole to the tooth lips (xy, lip edge at x 6.4 from the channel centre)
    def acc_lip(ya):
        d = 1e9
        for t0, t1 in L['teeth']:
            yy = np.clip(ya, t0, t1); d = min(d, math.hypot(6.4, ya - yy) - 6.5)
        return round(d, 1)
    acc_lips = {ya: acc_lip(ya) for ya in L['access']}
    lig_ok = min(x[-1] for x in lig) >= 4 and min(x[-1] for x in cl) >= 4 and min(acc_lips.values()) >= 4
    ctl_lig = round(abs(54.5 - 44.0) - 10.5 - 6.5, 1)                                       # today's 54.5 counterbore kept -> red
    RES['layout'] = dict(
        teeth_hold=dict(rows=rows, ok=ok, control=dict(name='page13 sketch: gaps -55..-30 / 4..28, 20-long teeth, chair at 0 and +25', ok=okc2, rows=rowsc2, red=not okc2),
                        verdict=verdict(ok, not okc2)),
        spool_break=dict(ok=clear, control=dict(name='continuous rail -80..84', red=not ctl_clear), verdict=verdict(clear, not ctl_clear)),
        ligaments=dict(runner=lig, nut_slot_gap=slot_gap, chair=cl, access_to_lips=acc_lips, min_runner=min(x[-1] for x in lig), min_chair=min(x[-1] for x in cl),
                       control=dict(name="keep today's Ø21 counterbore at y 54.5 next to the Ø13 rear access at 44", mm=ctl_lig, red=ctl_lig < 4),
                       verdict=verdict(lig_ok, ctl_lig < 4)))
    save(); print(json.dumps({k: v['verdict'] for k, v in RES['layout'].items()}), 'min lig runner/chair', RES['layout']['ligaments']['min_runner'], RES['layout']['ligaments']['min_chair'], acc_lips, 'slot gap', slot_gap)


def strength():
    out = {}
    V = 850.0                                   # uplift per side (brief)
    # dovetail flank 26.6 deg from vertical: lip normal force N = V_lip / sin(26.6) (vertical part of the flank normal)
    ang = math.atan(((L['rail_top'] - L['rail_root']) / 2) / L['rail_h']); sv = math.sin(ang)
    flank = L['rail_h'] / math.cos(ang)
    def teeth_hold(n_lips, Lt):
        Vl = V / n_lips; N = Vl / sv
        bear = BEAR / (N / (flank * Lt))
        shear = SHEAR / (Vl / (L['channel_h'] * Lt))               # lip root on the slot wall
        Z = Lt * L['channel_h'] ** 2 / 6; bend = BEND / (N * 1.5 / Z)  # N at mid-lip, 1.5 mm lever
        rail_neck = BEND / (2 * Vl / (L['rail_root'] * Lt))       # rail root in tension, 2 lips per tooth
        return dict(bearing=round(bear, 2), lip_shear=round(shear, 2), lip_bend=round(bend, 2), rail_neck=round(rail_neck, 2))
    out['teeth_both_TF_TR (4 lips x 18)'] = teeth_hold(4, 18.0)
    out['teeth_TR_only (2 lips x 18, rear uplift on the rear tooth only)'] = teeth_hold(2, 18.0)
    ctl = teeth_hold(4, 6.0)
    t_ok = min(out['teeth_both_TF_TR (4 lips x 18)'].values()) >= 2
    out['teeth_control (4 lips x 6 mm)'] = ctl
    out['teeth_verdict'] = verdict(t_ok, min(ctl.values()) < 2)
    # M6 lock: 1400 N forward over 4 bolts (2 per side), shank bearing (hot PETG 8.33)
    Fb = 1400.0 / 4
    grip = dict(chair=L['pan_top'] - L['channel_h'] - L['cb_depth'], runner_head=L['rail_h'] + B.K['nut_top'], runner_open=B.K['nut_top'])
    bare = {k: round(BEAR / (Fb / (6 * g)), 2) for k, g in grip.items()}
    mu = 0.25; Ffric = mu * S8.Ff * 2                              # front down-force at the hard stop x mu, both runners (ESTIMATE)
    Fb2 = max(0.0, 1400.0 - Ffric) / 4
    fric = {k: round(BEAR / (Fb2 / (6 * g)), 2) for k, g in grip.items()}
    uplift_bolt = round(math.pi * 20 * 6 * SHEAR / (V / 2), 2)      # nut + Ø20 washer shear-out in 6 mm PETG
    ctl_m6 = round(BEAR / (Fb / (6 * 3.0)), 2)                       # control: 3 mm grip
    out['M6_lock'] = dict(grip_mm=grip, bare=bare, with_friction_mu025=fric, friction_N=round(Ffric), uplift_washer_shear=uplift_bolt,
                          control_3mm_grip=ctl_m6, verdict=verdict(min(bare.values()) >= 2, ctl_m6 < 2),
                          note='bare = no friction credit (gate rule). Chair grip 8.6 mm and the open-rail runner hole (+25 front bolt) are short.')
    # overhang per tilt: small car (S) o at position 0 and +25, chin depth sized for o + 25
    rows = []
    for th, o0 in ((0, 32.7), (15, 55.5), (30, 65.2)):
        for p in (0, 25):
            o = o0 + p
            h = max(KT.chin_depth(o0 + 25), -S8.zb(th, -90 + o0))
            c = S8.chin(th, o, h=h); t = S8.tip(th, o)
            rows.append(dict(theta=th, pos=p, o=round(o, 1), chin_h=round(h, 1), chin=round(c['m'], 2), punch=round(t['punch'], 2), plate=round(t['plate'], 2)))
    ctl = S8.tip(0, 66, y_rear=-90 + 66 + 100)['punch']
    ov_ok = all(min(r['chin'], r['punch'], r['plate']) >= 2 for r in rows)
    out['overhang_S'] = dict(rows=rows, control=dict(name='rear anchor at L 100 (round 8 control)', value=round(ctl, 2), red=ctl < 2),
                             verdict=verdict(ov_ok, ctl < 2), note='Jeep / Dune Racer: o < 0 at every tilt and position (chair fully on the seat)')
    RES['strength'] = out; save()
    print(json.dumps(out, indent=0)[:3000])


def chair_front(M):
    return max(float(tf(P.MESHES['chair_' + n], M).vertices[:, 1].max()) for n in ('base', 'left_arm_rest', 'right_arm_rest'))


def ahead():
    rows = []
    for key in ('M', 'S'):
        for th in (0, 15, 30):
            info, items = scene11(key, th, 0, hardware=False, spools=False, back=False)
            M0 = info['M0']
            r = max(float(m.vertices[:, 1].max()) for n, m, k, g in items if g == 'runner')
            for p in (0, 25):
                f = chair_front(M0 @ B.T(0, -p, 0))
                rows.append(dict(car=key, theta=th, pos=p, chair_front=round(f, 1), runner_front=round(r, 1), behind=round(f - r, 1), ok=f - r >= 0))
    # control: the uncut runner (old nose -88) at 30 deg
    info, _ = scene11('M', 30, 0, hardware=False, spools=False, back=False)
    r0, _ = runner11(30, 0, None, None, 1, cut=False); r0 = tf(r0, info['M0'])
    cf = chair_front(info['M0']); red = float(r0.vertices[:, 1].max()) - cf > 0
    RES['ahead'] = dict(rows=rows, control=dict(name='old -88 nose (no cut), Jeep 30 deg', ahead_mm=round(float(r0.vertices[:, 1].max()) - cf, 1), red=red),
                        verdict=verdict(all(r['ok'] for r in rows), red))
    save(); print(RES['ahead']['verdict'], [(r['car'], r['theta'], r['pos'], r['behind']) for r in rows], RES['ahead']['control'])


def _secs(m, zs):
    from shapely.ops import unary_union
    out = []
    for sec in m.section_multiplane(plane_origin=(0, 0, 0), plane_normal=(0, 0, 1), heights=list(zs)):
        if sec is None: out.append(None); continue
        try:
            pg = unary_union([q.buffer(0) for q in sec.polygons_full])
            out.append(pg if not pg.is_empty else None)
        except Exception:
            out.append(None)
    return out


def vol(a, b, dz=0.5):
    """overlap volume from horizontal sections every dz (shapely area of the intersection x dz).
    Manifold intersection gave NEGATIVE volumes on these meshes, voxel fill() filled the open channel and ray contains ran
    out of memory: those were dropped as blind instruments."""
    lo = max(a.bounds[0, 2], b.bounds[0, 2]); hi = min(a.bounds[1, 2], b.bounds[1, 2])
    if hi <= lo: return 0.0
    if np.any(a.bounds[1, :2] < b.bounds[0, :2]) or np.any(a.bounds[0, :2] > b.bounds[1, :2]): return 0.0
    zs = np.arange(lo + dz / 2, hi, dz)
    A, Bs = _secs(a, zs), _secs(b, zs)
    v = 0.0
    for pa, pb in zip(A, Bs):
        if pa is None or pb is None: continue
        v += pa.intersection(pb).area * dz
    return float(v)


def clash():
    out = []
    ch = chair11()
    for th in (0, 15, 30):
        for p in (0, 25):
            info, items = scene11('M', th, p, hardware=False)
            M0, Mc = info['M0'], info['Mc']; Rm = M0[:3, :3]
            base = tf(ch['plain'], Mc)
            hits = []
            seat = P.MESHES['seat_M']; car = P.MESHES['car_M_body']
            for n, m, k, g in items:
                mm = m.copy()
                if g == 'runner': mm.apply_translation(Rm @ np.array([0, 0, -0.3]))         # designed contact relief
                if g == 'spool': mm.apply_translation((0, 0, -0.6))
                if n == 'foot': mm.apply_translation((0, 0.3, 0))
                if g in ('runner', 'key'):
                    v = vol(mm, base)
                    if v > 1.0: hits.append((n, 'chair', round(v, 1)))
            out.append(dict(theta=th, pos=p, hits=hits)); print('clash', th, p, hits, flush=True)
    info, items = scene11('M', 0, 0, hardware=False, spools=False, back=False)
    rn = [m for n, m, k, g in items if n == 'runnerR'][0].copy(); rn.apply_translation((0, 0, 2.0))
    cv = vol(rn, tf(ch['plain'], info['Mc']))
    # control 2: a tooth at position +12.5 (between positions) must hit the rail? no - teeth slide; use the drop-gap control:
    RES['clash'] = dict(cases=out, control=dict(name='runner raised 2 mm into the chair', mm3=round(cv, 1), red=cv > 1.0),
                        verdict=verdict(all(not c['hits'] for c in out), cv > 1.0), note='runner and key vs the chair base (channel + teeth). Car body and seat shells are open surfaces: the section method cannot measure them (not checked)')
    save(); print('clash', RES['clash']['verdict'], cv)


def drop():
    """Jeep 0/30: chair at the drop position (+50) lowered from +80 to 0 and slid back to 0: chair base + key vs runners/stack/car"""
    rows = []
    ch = chair11()
    for th in (0, 30):
        info, items = scene11('M', th, 0, hardware=False, spools=False)
        M0 = info['M0']; car = P.MESHES['car_M_body']
        fixed = [m for n, m, k, g in items if g in ('runner', 'spine')]
        rest = [P.MESHES['chair_' + n] for n in ('mid_back', 'left_arm_rest', 'right_arm_rest')]
        worst = 0.0; where = []
        path = [(L['drop'], h) for h in (80, 40, 10, 0)] + [(s, 0) for s in (37.5, 25, 12.5, 0)]
        for p, h in path:
            Mc = B.T(0, 0, h) @ M0 @ B.T(0, -p, 0)
            parts = [tf(ch['plain'], Mc)] + [tf(m, Mc) for m in rest]
            for cm in parts:
                for fm in fixed:
                    v = vol(cm, fm)
                    if v > 1.0: worst = max(worst, v); where.append((p, h, round(v, 1)))
        # room behind at the drop: chair rear (base + mid_back) to the stack front / seat back, car y
        Mc = M0 @ B.T(0, -L['drop'], 0)
        rear = min(float(tf(m, Mc).vertices[:, 1].min()) for m in [ch['plain']] + rest)
        stack_front = max(float(m.vertices[:, 1].max()) for m in fixed if m.bounds[0, 1] < 60)
        rows.append(dict(theta=th, hits=where, chair_rear_at_drop=round(rear, 1), seat_back_y=0.0))
        print('drop', th, where[:5], 'rear y', round(rear, 1), flush=True)
    # control: drop at -25 (behind position 0): must hit the stack / seat back
    info, items = scene11('M', 0, 0, hardware=False, spools=False)
    fixed = [m for n, m, k, g in items if g in ('spine',)]
    Mc = info['M0'] @ B.T(0, 25, 0)
    cv = max(vol(tf(m, Mc), f) for m in [chair11()['plain'], P.MESHES['chair_mid_back']] for f in fixed)
    RES['drop'] = dict(rows=rows, control=dict(name='chair 25 mm behind position 0', mm3=round(cv, 1), red=cv > 1.0),
                       verdict=verdict(all(not r['hits'] for r in rows), cv > 1.0),
                       note='chair base (with teeth) + arm rests + mid back vs runners (rails) and the back stack along the path. Car body / seat shells not checked (open surfaces)')
    save(); print('drop', RES['drop']['verdict'], cv)


def trap():
    SK = os.path.expanduser('docs/agents/skills/gobabygo-design-cycle/scripts')
    d = os.path.join(HERE, 'trap11'); os.makedirs(d, exist_ok=True)
    m = chair11()['plain'].copy(); m.apply_scale(0.001); m.export(os.path.join(d, 'base.stl'))
    out = {}
    for ya in L['access']:
        cmd = [sys.executable, f'{SK}/probe.py', 'trap', d, '--fixed', 'base', f'--box=10,{ya - 12},-4:60,{ya + 12},34', '--step', '0.5',
               '--into', '0,0,-1', '--ctl-at', f'{XR - 22},{ya},26', '--concept', f'access Ø13 at y {ya} (chair off the car)']
        t = time.time(); r = subprocess.run(cmd, capture_output=True, text=True)
        open(os.path.join(d, f'trap_{int(ya)}.log'), 'w').write(' '.join(cmd) + '\n' + r.stdout + r.stderr)
        out[f'access y {ya}'] = dict(rc=r.returncode, verdict={0: 'PASS', 1: 'FAIL', 2: 'UNDETERMINED'}.get(r.returncode, 'ERROR'), s=round(time.time() - t, 1),
                                     tail=[l for l in r.stdout.splitlines() if l.strip()][-5:])
        print(ya, out[f'access y {ya}'], flush=True)
    RES['trap'] = out; save()


if __name__ == '__main__':
    for n in (sys.argv[1:] or ['layout', 'strength', 'ahead', 'clash', 'drop', 'trap']):
        t = time.time(); globals()[n](); print(n, round(time.time() - t, 1), 's', flush=True)
