#!/usr/bin/env python3
"""Planar quasi-static force model for latches, buttons and bolts: press, return, insertion and re-latch.

Generalises cad/l26/twopart.py (lane 26, which reproduced l25/design2.py) to any set of translating rigid bodies in one plane.
  - Each Body translates along a unit velocity v (the 'forward' motion, e.g. pressing); reverse=True flips every v (return).
  - guide(p, n): a one-sided contact with the fixed part (normal n = the direction the contact pushes the body), N >= 0,
    with Coulomb friction mu N opposing the body's sliding along the contact.
  - link(A, B, p, n, mu): A pushes B along n (compressive), friction opposes the relative sliding.
  - spring(body, p, F): a known force (spring, weight). actuator(body, p, dir): the unknown force P >= 0 (thumb, lip).
  - solve(mode='min'): the smallest P that moves the mechanism (press / insertion);
    solve(mode='max'): the largest P the mechanism can push against while it moves (return, re-latch). None = JAM (no solution).
  The LP picks the MOST favourable contact set, i.e. a BEST case for a given contact layout (as lane 26 did): put every contact
  that could carry load in the model, and run the thumb at the centre and +-5 mm.
Coordinates are any right-handed in-plane pair (a, b); moments M = a Fb - b Fa. Units N and mm. Rotating parts (rockers, cams)
are NOT modelled: use a hand lever model (see cad/l21/link_press.py, cad/l23/cam.py) and mark the result ESTIMATE.

Validation (always run): every solve is repeated at mu = 0 and compared with the virtual-work prediction
  P (dir . v) + sum(F_spring . v) = 0, so the zero-friction answer must equal it (rule VALID-MU0).
Negative control (always run): the same solves with every guide normal tilted 10 deg (the guides now do work); the validation
  must then FAIL. If it does not, the validator is blind and the report is UNDETERMINED.

usage: python forces.py <spec.py>         the spec defines run(api); see examples/r5c_twopart.py
"""
import os, sys, math, importlib.util
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gbg.common import Report


def _u(v):
    v = np.asarray(v, float); n = np.linalg.norm(v); return v / n if n > 0 else v


class Body:
    def __init__(self, name, v):
        self.name, self.v, self.guides = name, _u(v), []

    def guide(self, p, n):
        self.guides.append((np.asarray(p, float), _u(n))); return self


class Mech:
    def __init__(self, *bodies):
        self.bodies = list(bodies); self.links = []; self.springs = []; self.act = None

    def link(self, A, B, p, n, mu=0.0):
        self.links.append((A, B, np.asarray(p, float), _u(n), mu)); return self

    def spring(self, body, p, F):
        self.springs.append((body, np.asarray(p, float), np.asarray(F, float))); return self

    def actuator(self, body, p, d, report_axis=None):
        self.act = (body, np.asarray(p, float), _u(d), None if report_axis is None else _u(report_axis)); return self


def _col(p, F):
    return np.array([F[0], F[1], p[0] * F[1] - p[1] * F[0]])


def _fric(n, vrel, mu):
    vt = vrel - (vrel @ n) * n
    return np.zeros(2) if np.linalg.norm(vt) < 1e-9 or mu == 0 else -mu * vt / np.linalg.norm(vt)


TILT = 0.0      # set by the negative control: every guide normal is rotated by TILT radians


def _rot(n, a):
    c, s = math.cos(a), math.sin(a); return np.array([c * n[0] - s * n[1], s * n[0] + c * n[1]])


def solve(M, mu, mode='min', reverse=False):
    B = M.bodies; idx = {id(b): i for i, b in enumerate(B)}; nb = len(B); sg = -1.0 if reverse else 1.0
    cols, rhs = [], np.zeros(3 * nb)
    ab, ap, ad, axr = M.act
    c = np.zeros(3 * nb); c[3 * idx[id(ab)]:3 * idx[id(ab)] + 3] = _col(ap, ad); cols.append(c)
    for b in B:
        i = idx[id(b)]
        for p, n in b.guides:
            n = _rot(n, TILT) if TILT else n
            F = n + _fric(n, sg * b.v, mu); c = np.zeros(3 * nb); c[3 * i:3 * i + 3] = _col(p, F); cols.append(c)
    for A, Bb, p, n, lmu in M.links:
        vrel = sg * (Bb.v - A.v); F = n + _fric(n, vrel, lmu); c = np.zeros(3 * nb)
        c[3 * idx[id(Bb)]:3 * idx[id(Bb)] + 3] += _col(p, F); c[3 * idx[id(A)]:3 * idx[id(A)] + 3] -= _col(p, F); cols.append(c)
    for b, p, F in M.springs:
        rhs[3 * idx[id(b)]:3 * idx[id(b)] + 3] -= _col(p, F)
    A = np.array(cols).T; obj = np.zeros(A.shape[1]); obj[0] = 1.0 if mode == 'min' else -1.0
    r = linprog(obj, A_eq=A, b_eq=rhs, bounds=[(0, None)] * A.shape[1], method='highs')
    if r.status != 0:
        return None
    P = r.x[0]
    return P * abs(ad @ axr) if axr is not None else P


def virtual_work(M):
    """mu = 0 prediction: P (d . v_act) = - sum F . v over the springs (guides and links do no work if they are consistent)."""
    ab, ap, ad, axr = M.act
    dv = ad @ ab.v
    if abs(dv) < 1e-9:
        return None
    P = -sum(F @ b.v for b, p, F in M.springs) / dv
    return P * abs(ad @ axr) if axr is not None else P


class Spring:
    """Helical compression spring. k = G d^4 / (8 D^3 n); solid = (n + 2) d (closed ends); Wahl-corrected shear stress."""

    def __init__(self, sid, wire, od, n_active, free, G=79000.0, source=''):
        self.sid, self.d, self.D, self.n, self.free, self.G, self.source = sid, wire, od - wire, n_active, free, G, source
        self.k = G * wire ** 4 / (8 * self.D ** 3 * n_active); self.solid = (n_active + 2) * wire

    def F(self, L):
        return self.k * (self.free - L)

    def tau(self, F):
        C = self.D / self.d; Kw = (4 * C - 1) / (4 * C - 4) + 0.615 / C; return Kw * 8 * F * self.D / (math.pi * self.d ** 3)


class API:
    """What a spec's run(api) gets: the model classes, a recording solve, and check() into the report."""
    Body, Mech, Spring = Body, Mech, Spring

    def __init__(self, rep):
        self.rep, self.solves, self.springs = rep, [], {}

    def solve(self, builder, mu, mode='min', reverse=False):
        """builder() -> Mech (a fresh one: the validation and the control rebuild it)."""
        self.solves.append((builder, mode, reverse)); return solve(builder(), mu, mode, reverse)

    def use_spring(self, s):
        self.springs[s.sid] = s; return s

    def check(self, rule, value, note=''):
        return self.rep.add(rule, value, note)

    @staticmethod
    def fmt(v):
        return '   JAM' if v is None else f'{v:6.2f}'


def validate(api):
    global TILT
    err = 0.0; n = 0
    for b, mode, rev in api.solves:
        pred = virtual_work(b())
        if pred is None:
            continue
        got = solve(b(), 0.0, mode, rev)
        err = max(err, abs((got if got is not None else 1e9) - pred)); n += 1
    TILT = math.radians(10.0); cerr = 0.0
    for b, mode, rev in api.solves:
        pred = virtual_work(b())
        if pred is None:
            continue
        got = solve(b(), 0.0, mode, rev)
        cerr = max(cerr, abs((got if got is not None else 1e9) - pred))
    TILT = 0.0
    return err, cerr, n


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    spec = sys.argv[1]; sp = importlib.util.spec_from_file_location('spec', spec); mod = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    rep = Report('forces', getattr(mod, 'CONCEPT', os.path.basename(spec)))
    api = API(rep)
    mod.run(api)
    if api.springs:
        rep.add('SPRING-ONE', len(api.springs), ', '.join(f'{s.sid} (k {s.k:.4f} N/mm, solid {s.solid:.2f}; {s.source})' for s in api.springs.values()))
    err, cerr, n = validate(api)
    rep.add('VALID-MU0', round(err, 6), f'{n} solves re-run at mu 0 vs virtual work')
    rep.control('guides tilted 10 deg (they do work): the mu-0 validation must fail', 'FAIL' if cerr > 0.01 else 'PASS', f'max error {cerr:.3f} N')
    rep.finish()
