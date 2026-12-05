#!/usr/bin/env python3
"""Hand strength margins for a concept: bearing, shear, bending, judged against the fuse rules.

Generalises the hand numbers the r5c experts and lane 26 used (latch_rethink/mech/proposal.md, cad/l26/final.py "50 N forced
press"). It is a PAPER check: one load path per item, simple sections, PETG allowables. It does not replace the CAD-phase
contact model (CAD skill scripts/strength/, the xi Winkler solver), which needs real STLs of the built concept.

spec JSON:
{ "concept": "...", "fuse_N": 348,
  "allowables": {"in_layer": 40, "cross_layer": 18, "bearing": 25, "bearing_local": 45, "shear": 22, "stall": 9},   # MPa
  "hot_factor": 0.3333,            # 60 C: PETG allowables / 3 (r5 strength.md); reported, never judged (accepted deviation)
  "items": [
    {"name": "...", "kind": "bearing|shear|bend|stress", "rule": "STR-LATCH|STR-WING|STR-STALL",
     "F": "300*128/56*1.26",       # N on the section (number or arithmetic string)
     "load_N": 300,                # the external load that produces F (pad load); capacity = load_N * allow / stress
     "A": 73, "W": "3*4.0*6.3**2/6", "M": 615, "b": 6, "h": 16,   # whichever the kind needs
     "allow": "bearing_local",      # key into allowables, or a number
     "first_gives_N": 348,          # STR-WING only: the load at which the first reprintable part gives
     "control": false,              # true = a known-bad variant: it MUST fail its rule (negative control)
     "source": "..."} ] }
Kinds: bearing sigma = F/A; shear tau = 1.5 F/A (rectangular); bend sigma = M/W (or 6M/(b h^2)); stress = given "sigma".
Rules: STR-LATCH value = capacity / fuse; STR-WING value = capacity / first_gives_N; STR-STALL value = allow / stress.
usage: python strength.py <spec.json>
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gbg.common import Report, judge


def num(x):
    if isinstance(x, (int, float)):
        return float(x)
    if not all(c in '0123456789.+-*/() e' for c in x):
        raise SystemExit(f'bad expression {x!r}')
    return float(eval(x, {'__builtins__': {}}))


def stress(it):
    k = it['kind']
    if k == 'bearing':
        return num(it['F']) / num(it['A'])
    if k == 'shear':
        return 1.5 * num(it['F']) / num(it['A'])
    if k == 'bend':
        W = num(it['W']) if 'W' in it else num(it['b']) * num(it['h']) ** 2 / 6
        M = num(it['M']) if 'M' in it else num(it['F']) * num(it['lever'])
        return M / W
    if k == 'stress':
        return num(it['sigma'])
    raise SystemExit(f'unknown kind {k}')


if __name__ == '__main__':
    J = json.load(open(sys.argv[1]))
    rep = Report('strength', J.get('concept', ''))
    AL = J.get('allowables', {}); fuse = float(J.get('fuse_N', 348)); hot = float(J.get('hot_factor', 1 / 3))
    print(f"{'item':44s} {'kind':8s} {'stress':>8s} {'allow':>6s} {'margin':>7s} {'capacity':>9s}  rule value")
    for it in J['items']:
        s = stress(it); a = AL[it['allow']] if isinstance(it['allow'], str) else float(it['allow']); m = a / s
        cap = num(it['load_N']) * m if 'load_N' in it else None
        r = it['rule']
        val = {'STR-LATCH': (cap / fuse) if cap else None, 'STR-WING': (cap / float(it.get('first_gives_N', fuse))) if cap else None,
               'STR-STALL': m}[r]
        note = f"{s:.2f} MPa vs {a:g}" + (f"; capacity {cap:.0f} N" if cap else '') + (f"; 60 C {val * hot:.2f}" if r != 'STR-STALL' and val else '') + \
               (f"; {it['source']}" if it.get('source') else '')
        print(f"{it['name'][:44]:44s} {it['kind']:8s} {s:8.2f} {a:6.1f} {m:7.2f} {('%.0f N' % cap) if cap else '-':>9s}  {r} {val:.2f}"
              + ('   [CONTROL]' if it.get('control') else ''))
        if it.get('control'):
            rep.control(it['name'] + f' ({r} {val:.2f})', judge(r, val), note)
        else:
            rep.add(r, round(val, 3), it['name'] + ': ' + note)
    rep.finish()
