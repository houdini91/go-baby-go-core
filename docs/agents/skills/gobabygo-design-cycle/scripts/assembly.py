#!/usr/bin/env python3
"""Assembly feasibility: can each part get in? Sweep the moving part(s) along an insertion path and measure the overlap
with the fixed parts at every step (manifold3d booleans).

Generalises section 4 of cad/l29/latch_checks.py (lane 28-30: the pre-assembled button + bolt pair dropping into the carrier).
Overlap inside declared FLEX ZONES (snap arms and hooks that are meant to deflect) is reported apart and not judged.
Rule ASM-PATH: the worst overlap outside the flex zones, over the whole path, <= 0.01 mm3.
Negative control (always run): the first moving part offset by --ctl-offset (default 0,0,0.6 = lane 28's CTL: the button
+0.6 z). It must FAIL; if it does not, the clearances are too big for this instrument to see a mistake.

usage: python assembly.py <stl dir> --moving STEM[@L],STEM[@L] --fixed STEM[@L],... --dir a,b,c [--frame r5c_S]
       [--steps 25,20,...,0] [--flex "lo_x,lo_y,lo_z:hi_x,hi_y,hi_z;..."] [--ctl-offset 0,0,0.6]
  --dir: the insertion direction, frame coords; the part starts at +steps[0] x dir from its seated (exported) pose... i.e. it
         moves along -dir onto its seat. Each part is a separate insertion when the order matters: run once per stage.
"""
import os, sys, argparse
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gbg.common import part, frame, in_frame, man, box_man, Report, vec3


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('dir'); ap.add_argument('--moving', required=True); ap.add_argument('--fixed', required=True)
    ap.add_argument('--dir', dest='u', required=True); ap.add_argument('--frame', default='world')
    ap.add_argument('--steps', default='25,20,15,12,10,8,6,5,4,3,2,1.5,1,0.5,0.25,0'); ap.add_argument('--flex', default='')
    ap.add_argument('--ctl-offset', default='0,0,0.6'); ap.add_argument('--concept', default='')
    a = ap.parse_args()
    F = frame(a.frame); u = vec3(a.u); u /= np.linalg.norm(u); steps = [float(s) for s in a.steps.split(',')]
    MV = [man(in_frame(part(a.dir, s)[1], F)) for s in a.moving.split(',')]
    FX = [man(in_frame(part(a.dir, s)[1], F)) for s in a.fixed.split(',')]
    zone = None
    for z in filter(None, a.flex.split(';')):
        lo, hi = z.split(':'); b = box_man(vec3(lo), vec3(hi)); zone = b if zone is None else zone + b

    def sweep(offset=None, verbose=True):
        worst = 0.0
        if verbose: print('  step: overlap outside flex zones / inside flex zones (mm3)')
        for s in steps:
            rest = flex = 0.0
            for i, m in enumerate(MV):
                t = s * u + (offset if (offset is not None and i == 0) else 0)
                mm = m.translate(t.tolist())
                for f in FX:
                    I = mm ^ f; v = I.volume()
                    fz = (I ^ zone).volume() if zone is not None and v > 0 else 0.0
                    flex += fz; rest += v - fz
            worst = max(worst, rest)
            if verbose: print(f'   {s:6.2f}: {rest:8.3f} / {flex:8.3f}')
        return worst

    w = sweep()
    rep = Report('assembly', a.concept)
    rep.add('ASM-PATH', round(w, 3), f'{len(MV)} moving x {len(FX)} fixed along {np.round(u, 3)} from {steps[0]:g}')
    wc = sweep(vec3(a.ctl_offset), verbose=False)
    rep.control(f'first moving part offset {a.ctl_offset}', 'FAIL' if wc > 0.01 else 'PASS', f'worst {wc:.3f} mm3')
    rep.finish()


if __name__ == '__main__':
    main()
