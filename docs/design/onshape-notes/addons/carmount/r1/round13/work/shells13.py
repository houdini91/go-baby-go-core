#!/usr/bin/env python3
"""round 13 (lane A): regenerate the ESTIMATE car-shell STLs from the committed research/cars/estimates/estimates.json and check them.

build.py needs the photo pixel picks (<scratchpad>/est/measured_lines.json, laptop-only) to rebuild estimates.json; the shells
themselves only need estimates.json. So this script runs build.py's own mesh block (the text between '# ---- meshes' and
'# contact sheet', executed unchanged) with R = estimates.json and writes <out>/stl/*.stl (never commit them).

Check (per car, with and without seat): every box of the shell (floor, 2 side walls, rear wall, dash, seat / 4 ledges) has the
extents estimates.json implies, within 0.05 mm. Red control: the same check against estimates.json with the width +1 in must FAIL.
usage: shells13.py <out dir>   -> prints a RESULT json line; exit 0 PASS, 1 FAIL, 2 UNDETERMINED (control not red)"""
import copy, json, os, sys
import numpy as np, trimesh
HERE = os.path.dirname(os.path.abspath(__file__))
EST = os.path.abspath(os.path.join(HERE, '../../research/cars/estimates'))
I = 25.4; T = 0.4 * I


def build(R, out):
    src = open(os.path.join(EST, 'build.py')).read()
    blk = src[src.index('# ---- meshes'):src.index('# contact sheet')]
    os.makedirs(os.path.join(out, 'stl'), exist_ok=True)
    g = dict(R=R, OUT=out.rstrip('/') + '/', trimesh=trimesh, np=np)
    exec(blk, g)


def expected(r):
    """box list (x0, x1, y0, y1, z0, z1) implied by one estimates.json entry, same formulas as build.py"""
    W = r['width']['v'] * I; L = r['length_rear_wall_to_dash']['v'] * I; sh = r['seat_above_floor']['v'] * I
    sw = r['sidewall_above_seat']['v'] * I; rw = r['rear_wall_above_seat']['v'] * I
    D = min(14 * I, 0.55 * L)
    common = [(-W / 2 - T, W / 2 + T, -T, L, -T, 0), (-W / 2 - T, -W / 2, -T, L, 0, sh + sw), (W / 2, W / 2 + T, -T, L, 0, sh + sw),
              (-W / 2, W / 2, -T, 0, 0, sh + rw), (-W / 2, W / 2, L, L + T, 0, sh + sw)]
    ow = r['seat_removed']['opening_W']['v'] * I; ol = r['seat_removed']['opening_L']['v'] * I; lw = r['seat_removed']['ledge_width']['v'] * I
    seat = [(-W / 2, W / 2, 0, D, 0, sh)]
    ledge = [(-W / 2, W / 2, 0, lw, sh - T, sh), (-W / 2, W / 2, ol - lw, ol, sh - T, sh),
             (-W / 2, -W / 2 + lw + (W - ow) / 2, 0, ol, sh - T, sh), (W / 2 - lw - (W - ow) / 2, W / 2, 0, ol, sh - T, sh)]
    return {'with_seat': common + seat, 'without_seat': common + ledge}


def check(R, out, tol=0.05):
    rows = []; worst = 0.0
    for cid, r in R.items():
        for tag, boxes in expected(r).items():
            m = trimesh.load(os.path.join(out, 'stl', f'{cid}_{tag}.stl'))
            got = sorted([(c.bounds[0][0], c.bounds[1][0], c.bounds[0][1], c.bounds[1][1], c.bounds[0][2], c.bounds[1][2])
                          for c in m.split(only_watertight=False)])
            exp = sorted(boxes)
            if len(got) != len(exp):
                err = float('inf')
            else:
                err = max(min(max(abs(a - b) for a, b in zip(e, g)) for g in got) for e in exp)
            worst = max(worst, err)
            rows.append(dict(car=cid, shell=tag, boxes=len(got), max_err_mm=round(err, 4), ok=err <= tol))
    return rows, worst


if __name__ == '__main__':
    out = sys.argv[1]
    R = json.load(open(os.path.join(EST, 'estimates.json')))
    build(R, out)
    rows, worst = check(R, out)
    ok = all(r['ok'] for r in rows)
    Rc = copy.deepcopy(R)
    for r in Rc.values(): r['width']['v'] += 1.0
    crow, cworst = check(Rc, out)
    red = not all(r['ok'] for r in crow)
    v = 'UNDETERMINED' if not red else ('PASS' if ok else 'FAIL')
    key3 = {k: R[k] for k in ('costway_mercedes_amg_cla45_12v', 'pw_jeep_wrangler_12v', 'pw_dune_racer_12v')}
    dims = {k: dict(W_mm=round(r['width']['v'] * I, 1), L_mm=round(r['length_rear_wall_to_dash']['v'] * I, 1),
                    seat_mm=round(r['seat_above_floor']['v'] * I, 1), rear_wall_mm=round(r['rear_wall_above_seat']['v'] * I, 1)) for k, r in key3.items()}
    print('RESULT ' + json.dumps(dict(check='car shells vs estimates.json', verdict=v, n_files=len(rows), worst_err_mm=round(worst, 4),
                                      failing=[r for r in rows if not r['ok']],
                                      control=dict(name='estimates.json width +1 in', worst_err_mm=round(cworst, 2), red=red),
                                      dims_S_M_L=dims, note='measure.py not re-run: its inputs (product photos, <scratchpad>/est/) are laptop-only')))
    sys.exit({'PASS': 0, 'FAIL': 1}.get(v, 2))
