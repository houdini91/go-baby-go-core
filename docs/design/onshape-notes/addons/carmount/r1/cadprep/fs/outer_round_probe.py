#!/usr/bin/env python3
"""lane B smoke (8 Dec): the outboard-edge round d13 applies on each runner (d13.outer_round_min: R_nose on chin runners ahead of
the seat edge, else R_gen, clamped by the local section thickness) next to the FS RUN_R_OUTER (cm_constants.fs). Usage: python
outer_round_probe.py"""
import sys, os, math, types
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', 'round13', 'work')))
try:
    import gl12  # noqa: F401
except Exception:
    sys.modules['gl12'] = types.ModuleType('gl12')
import d13
import fsequiv as F

lit, _ = F.fs_constants(os.path.join(HERE, 'cm_constants.fs'))
for i, car in enumerate(('S', 'M', 'L')):
    for j, th in enumerate((0, 15, 30)):
        o = d13.fwd0_for(car, th)[2]['o']
        r = d13.outer_round_min(th, o)
        line = '%s%-2d o %7.1f  d13 min round all %.2f' % (car, th, o, r)
        if o > 0:
            line += ' | rest %.2f chin %.2f' % (d13.outer_round_min(th, o, 'rest'), d13.outer_round_min(th, o, 'chin'))
        print(line + ' -> FS RUN_R_OUTER %s, chin R_PROF_CONVEX %s' % (lit.get('RUN_R_OUTER', [[None] * 3] * 3)[i][j], lit.get('R_PROF_CONVEX')))
