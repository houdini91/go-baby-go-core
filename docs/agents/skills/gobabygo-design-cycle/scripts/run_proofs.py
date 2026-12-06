#!/usr/bin/env python3
"""Gate 3 runner: run every concept proof of one concept in parallel, collect the verdicts, write PROOFS.md + PROOFS.json.

proofs.json:
{ "concept": "A: straight push + bolt", "checks": [
    {"name": "force model", "cmd": ["{PY}", "{SK}/forces.py", "concept/forces_A.py"]},
    {"name": "fit",         "cmd": ["{PYS}", "{SK}/fit2d.py", "concept/fit_A.py", "{STL}"]} ] }
Placeholders: {SK} this scripts dir, {PY} a python with trimesh + manifold3d, {PYS} one that also has shapely, {STL} the
export dir given with --stl. Relative paths resolve against proofs.json's folder (the cwd of each check).
The concept PASSES gate 3 only if every check PASSES with its controls red. UNDETERMINED (a blind control, a missing mesh,
a time-box) is NOT a pass: fix the instrument or narrow the question. A wall-clock cap per check (default 20 min) applies.
Required coverage (a missing kind is reported as MISSING and blocks the gate): fit, forces, strength, pinch, assembly, print,
plus probe when the concept leaves an opening kit-off. Tag each check with "kind".

usage: python run_proofs.py <proofs.json> [--stl DIR] [--out DIR] [--jobs 4] [--minutes 20]
"""
import os, sys, json, subprocess, argparse, time, shutil
from concurrent.futures import ThreadPoolExecutor

SK = os.path.dirname(os.path.abspath(__file__))
KINDS = ['fit', 'forces', 'strength', 'pinch', 'assembly', 'print']


def pick_py(need_shapely=False):
    cands = [os.environ.get('GBG_PY'), os.path.expanduser('models/seating/laterals/viewer/.venv/bin/python'),
             os.environ.get('GBG_VENV', '') + '/bin/python', shutil.which('python3')]
    mods = 'import trimesh, manifold3d, scipy, networkx' + (', shapely' if need_shapely else '')
    for c in cands:
        if c and os.path.exists(c) and subprocess.run([c, '-c', mods], capture_output=True).returncode == 0:
            return c
    return None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('proofs'); ap.add_argument('--stl', default=''); ap.add_argument('--out')
    ap.add_argument('--jobs', type=int, default=4); ap.add_argument('--minutes', type=float, default=20.0)
    a = ap.parse_args()
    J = json.load(open(a.proofs)); base = os.path.dirname(os.path.abspath(a.proofs)); out = a.out or base
    os.makedirs(out, exist_ok=True)
    PY, PYS = pick_py(), pick_py(True)
    sub = {'{SK}': SK, '{PY}': PY or 'python3', '{PYS}': PYS or 'python3', '{STL}': a.stl}

    def run(c):
        cmd = [x for x in c['cmd']]
        for k, v in sub.items(): cmd = [x.replace(k, v) for x in cmd]
        t0 = time.time(); log = os.path.join(out, 'proof_' + c['name'].replace(' ', '_').replace('/', '_') + '.log')
        try:
            p = subprocess.run(cmd, cwd=base, capture_output=True, text=True, timeout=60 * a.minutes)
            txt = p.stdout + p.stderr
        except subprocess.TimeoutExpired as e:
            txt = (e.stdout or b'').decode() if isinstance(e.stdout, bytes) else (e.stdout or '')
            txt += f'\nTIMEBOX: killed after {a.minutes:g} min'
        open(log, 'w').write(' '.join(cmd) + '\n' + txt)
        res = None
        for line in txt.splitlines()[::-1]:
            if line.startswith('RESULT '):
                res = json.loads(line[7:]); break
        if res is None:
            res = {'verdict': 'UNDETERMINED', 'reason': 'no RESULT line (crash or time-box): a crash is not a result', 'rows': []}
        res.update(name=c['name'], kind=c.get('kind', ''), log=log, seconds=round(time.time() - t0))
        return res

    with ThreadPoolExecutor(a.jobs) as ex:
        R = list(ex.map(run, J['checks']))
    have = {r['kind'] for r in R}
    missing = [k for k in KINDS if k not in have]
    vs = [r['verdict'] for r in R]
    v = 'UNDETERMINED' if ('UNDETERMINED' in vs or missing) else ('FAIL' if 'FAIL' in vs else 'PASS')
    if 'FAIL' in vs: v = 'FAIL'
    json.dump({'concept': J.get('concept', ''), 'verdict': v, 'missing': missing, 'checks': R}, open(os.path.join(out, 'PROOFS.json'), 'w'), indent=1, default=float)
    L = [f"# Concept proofs: {J.get('concept', '')}", '', f'**Gate 3 verdict: {v}**' + (f' (missing kinds: {", ".join(missing)})' if missing else ''), '',
         '| check | kind | verdict | rule | measured | limit | rule verdict | log |', '|---|---|---|---|---|---|---|---|']
    for r in R:
        rows = r.get('rows') or [{'rule': '-', 'value': r.get('reason', ''), 'limit': '', 'verdict': ''}]
        for i, x in enumerate(rows):
            L.append(f"| {r['name'] if i == 0 else ''} | {r['kind'] if i == 0 else ''} | {r['verdict'] if i == 0 else ''} | {x['rule']} | {x['value']} | {x['limit']} | {x['verdict']} | {os.path.basename(r['log']) if i == 0 else ''} |")
        for c in r.get('controls', []):
            L.append(f"| | | | control: {c['name']} | {c['verdict']} | must be {c['expect']} | {'ok' if c['ok'] else 'BLIND'} | |")
    open(os.path.join(out, 'PROOFS.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))
    sys.exit({'PASS': 0, 'FAIL': 1}.get(v, 2))


if __name__ == '__main__':
    main()
