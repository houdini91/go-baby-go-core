#!/usr/bin/env python3
"""Packaging / fit search in a section plane, against the REAL room cut from the STLs, with a control and a 20-min time-box.

Generalises cad/l22/rocker_fit.py (lane 22). The engine does the parts every fit search repeats:
  - section(mesh, plane): the largest polygon of a real STL cut (shapely), in the frame's in-plane axes;
  - a layout search driver over a concept's candidates, with a per-pose violation score (mm) and the time-box
    (GBG_TIMEBOX_MIN, default 20 min, rule TIMEBOX);
  - the CONTROL run: the same search with an unlimited room. It must find fits; if it finds zero, the concept's own model is
    broken (not the room), the result is UNDETERMINED, and the search stops at once (lane 23 ran 92 min for 0 fits).
The concept module supplies the mechanism:
    CONCEPT = 'name'
    def setup(fit, args) -> ctx            # load sections (fit.section / fit.load), the room polygon: ctx['room']
    def candidates(ctx) -> iterable        # layouts to try (keep it finite and small enough for the time-box)
    def score(ctx, cand, room) -> (violation_mm, worst_dict, info_dict)   # 0 violation = collision-free over every pose
Verdicts (rule FIT >= 1 collision-free layout): PASS if real fits exist and the control finds fits; FAIL if real = 0 and the
control finds fits (the room is the problem: the concept is dead before CAD); UNDETERMINED if the control finds 0 or the
time-box ran out before the candidates did.
Needs shapely (the core viewer venv has it; the l10venv does not).

usage: python fit2d.py <concept.py> <stl dir> [concept args...]
"""
import os, sys, time, importlib.util
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gbg.common import part, frame, in_frame, Report, TimeBox


class Fit:
    def __init__(self, stl_dir, frame_name='r5c_S'):
        self.dir, self.F = stl_dir, frame(frame_name)

    def load(self, spec):
        return in_frame(part(self.dir, spec)[1], self.F)

    def section(self, spec, axis=2, value=0.0, plot=(1, 0)):
        """largest polygon of the cut of `spec` at frame axis `axis` = value; returned in the in-plane axes `plot`
        (default (1, 0): the lanes plotted (t', d') for a z cut)."""
        from shapely.geometry import Polygon
        m = self.load(spec) if isinstance(spec, str) else spec
        n = [0, 0, 0]; n[axis] = 1; o = [0, 0, 0]; o[axis] = value
        s = m.section(n, o)
        if s is None:
            raise SystemExit(f'COULD NOT LOOK: no section of {spec} at axis {axis} = {value}')
        polys = [Polygon(e[:, list(plot)]) for e in s.discrete if len(e) > 3]
        return max(polys, key=lambda p: p.area)


def search(mod, ctx, room, tb, label):
    res = []; n = 0; timed_out = False
    for cand in mod.candidates(ctx):
        o = mod.score(ctx, cand, room)
        if o: res.append(o)
        n += 1
        if tb.expired():
            timed_out = True; break
    res.sort(key=lambda x: x[0])
    nfit = sum(1 for x in res if x[0] < 1e-6)
    best = res[0] if res else (None, {}, {})
    print(f'[{label}] {n} layouts, collision-free {nfit}; best violation {best[0] if best[0] is None else round(best[0], 2)} mm: {best[2]} worst {best[1]}'
          + (' TIMEBOX' if timed_out else ''), flush=True)
    return nfit, timed_out, best


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    sp = importlib.util.spec_from_file_location('concept', sys.argv[1]); mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
    fit = Fit(sys.argv[2], getattr(mod, 'FRAME', 'r5c_S'))
    ctx = mod.setup(fit, sys.argv[3:])
    from shapely.geometry import box
    tb = TimeBox()
    rep = Report('fit2d', getattr(mod, 'CONCEPT', ''))
    # control FIRST (unlimited room): if the concept model can't fit anywhere, stop before the real search
    big = box(-1e3, -1e3, 1e3, 1e3)
    cfit, ct, _ = search(mod, ctx, big, tb, 'control: unlimited room')
    if cfit == 0:
        rep.control('unlimited room finds fits', 'NO FITS' + (' (TIMEBOX)' if ct else ''), 'the concept model fits nowhere: fix the model, not the room', expect='FITS')
        rep.add('FIT', 0, 'not searched: the control found 0 fits', verdict='UNDETERMINED')
        rep.finish()
    rep.control('unlimited room finds fits (then the room is what decides)', 'FITS', f'{cfit} fits', expect='FITS')
    rfit, rt, best = search(mod, ctx, ctx['room'], tb, 'real room')
    rep.add('FIT', rfit, f"best violation {best[0] if best[0] is None else round(best[0], 2)} mm, worst {best[1]}", verdict=('UNDETERMINED' if (rt and rfit == 0) else None))
    rep.add('TIMEBOX', round(tb.used(), 2), 'minutes used (control + real)')
    rep.finish()
