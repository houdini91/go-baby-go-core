#!/usr/bin/env python3
"""One PASS / FAIL / UNDETERMINED table from run_cm_checks.sh logs: <out>/RESULTS.md + <out>/results.json.
Rules: a log without EXIT= is a crashed / killed job = UNDETERMINED. A Traceback is a CRASH = UNDETERMINED, never a result.
A control that is not red makes a PASS UNDETERMINED (a FAIL stands: the instrument saw something).
kit_sharp (no RESULT line): main = reachable mm below R1.45 (sum of 'reach'), control = --rmin 3 must flag MORE edge length.
usage: cm_summary.py <out dir> [tag] [wall s]"""
import os, sys, re, json, glob
OUT = sys.argv[1]; TAG = sys.argv[2] if len(sys.argv) > 2 else ''; WALL = sys.argv[3] if len(sys.argv) > 3 else '?'
L = os.path.join(OUT, 'logs')
rows = []


def tail(t, k):
    m = re.findall(rf'^{k}=(-?\d+)', t, re.M); return int(m[-1]) if m else None


def ks(t):
    reach = sum(float(x) for x in re.findall(r'reach ([\d.]+) mm', t))
    tot = re.search(r'TOTAL flagged features: (\d+)', t)
    flagged = sum(float(x) for x in re.findall(r'features, ([\d.]+) mm', t))
    return reach, flagged, int(tot.group(1)) if tot else None


logs = {os.path.basename(p)[:-4]: open(p, errors='replace').read() for p in sorted(glob.glob(os.path.join(L, '*.log')))}
for name, t in logs.items():
    if name == 'canon' or name.endswith('_CTL'): continue
    ex, sec = tail(t, 'EXIT'), tail(t, 'SECONDS')
    r = dict(check=name, verdict='UNDETERMINED', measure='', control='', seconds=sec, log=f'logs/{name}.log')
    if ex is None: r['measure'] = 'no EXIT line: killed / still running'
    elif 'Traceback' in t: r['measure'] = 'CRASH: ' + (re.findall(r'^\w*Error.*$', t, re.M) or ['Traceback'])[-1][:160]
    elif name.startswith('edges_'):
        reach, flagged, nf = ks(t); c = logs.get(name + '_CTL', '')
        creach, cflag, _ = ks(c) if c else (None, None, None)
        red = c and tail(c, 'EXIT') == 0 and cflag is not None and cflag > flagged
        r['measure'] = f'reachable below R1.45: {reach:.1f} mm ({nf} flagged features, {flagged:.1f} mm)'
        r['control'] = f"--rmin 3 flags {cflag:.1f} mm vs {flagged:.1f}: {'RED' if red else 'NOT RED (blind)'}" if c else 'control log missing'
        r['verdict'] = 'FAIL' if reach > 0 else ('PASS' if red else 'UNDETERMINED')
    else:
        m = re.findall(r'^RESULT (\{.*\})\s*$', t, re.M)
        if not m: r['measure'] = f'no RESULT line (exit {ex})'
        else:
            j = json.loads(m[-1]); r['verdict'] = j.get('verdict', 'UNDETERMINED')
            rr = j.get('rows', [])
            bad = [x for x in rr if x.get('verdict') == 'FAIL']
            show = bad or rr
            def fmt(x):
                return f"{x.get('case', x.get('rule'))}: {x.get('value')} ({x.get('gate', x.get('limit'))})"
            r['measure'] = '; '.join(fmt(x) for x in show[:3]) + (f' (+{len(show) - 3} more)' if len(show) > 3 else '')
            cs = j.get('controls', [])
            r['control'] = '; '.join(f"{c['name']}: {'RED' if c.get('red', c.get('ok')) else 'NOT RED'}" for c in cs[:2]) + (f' (+{len(cs) - 2})' if len(cs) > 2 else '') if cs else 'none'
            if j.get('info', {}).get('could_not_look'): r['measure'] = 'could not look: ' + j['info']['could_not_look']
            if name.endswith('_REF'): r['verdict'] = 'REF (' + r['verdict'] + ')'; r['control'] += ' [reference row, not counted]'
    rows.append(r)

n = {v: sum(1 for r in rows if r['verdict'] == v) for v in ('PASS', 'FAIL', 'UNDETERMINED')}
NJ = sum(n.values())
canon = logs.get('canon', '')
md = [f'# Car mount checks: {TAG}', '', f'Source: `{re.findall(r"canon (\S+) ->", canon)[0] if "canon " in canon else "?"}`. Wall time {WALL} s. '
      f'**PASS {n["PASS"]} / FAIL {n["FAIL"]} / UNDETERMINED {n["UNDETERMINED"]}** of {NJ} judged jobs (+{len(rows) - NJ} reference rows).', '',
      '| check | verdict | measured (gate) | negative control | s | log |', '|---|---|---|---|---|---|']
for r in rows:
    md.append(f"| {r['check']} | **{r['verdict']}** | {r['measure'].replace('|', '/')} | {r['control'].replace('|', '/')} | {r['seconds']} | {r['log']} |")
md += ['', 'A PASS counts only with its control RED. UNDETERMINED = blind control, missing part, crash or timeout: never a pass.',
       'canon: ' + ' '.join(l for l in canon.splitlines() if 'tilts' in l or 'WARNING' in l or 'COULD NOT' in l)]
open(os.path.join(OUT, 'RESULTS.md'), 'w').write('\n'.join(md) + '\n')
json.dump(dict(tag=TAG, wall_s=WALL, counts=n, rows=rows), open(os.path.join(OUT, 'results.json'), 'w'), indent=1)
print('\n'.join(md))
