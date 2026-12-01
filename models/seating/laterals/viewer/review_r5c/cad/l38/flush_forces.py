"""l38 flush skin: concept B forces with the thumb pushing NORMAL to the new skin (x-plane 161.4 in front of the crease t' TC,
R blend, the 37 deg facet behind it) at the skin point; the button's front guide shortened to the wall left under the skin.
env: EDGE=1 thumbs at the stadium ends (t' -26 / -16), XFRONT = front-guide top d' (skin at t' -27.25)."""
import os, sys, math, numpy as np
sys.path.insert(0, os.path.join(os.environ.get('GBG_RESEARCH', os.path.expanduser('~/research/onshape/gobabygo')), 'addons/sidepads/r5c-flush-oval/concepts/B'))
os.chdir(os.path.join(os.environ.get('GBG_RESEARCH', os.path.expanduser('~/research/onshape/gobabygo')), 'addons/sidepads/r5c-flush-oval/concepts/B'))
import oval_forces as ov
base = ov.base
TC = float(os.environ.get('TCREASE', -20.62)); R = float(os.environ.get('RBL', 8.0)); A = math.radians(37.4)
SB = R * math.tan(A / 2)
def skin(t):
    """(d' of the skin, inward normal (t', d')) at t'"""
    nf = np.array([0.0, -1.0]); nx = np.array([math.sin(A), -math.cos(A)])       # facet / x-plane inward normals
    if t >= TC + SB: return 19.5, nf
    if t <= TC - SB: return 19.5 - math.tan(A) * (TC - t), nx
    # blend: arc tangent to both; angle from the facet normal varies linearly with arc length ~ t'
    f = (TC + SB - t) / (2 * SB); a = f * A; c = np.array([TC + SB, 19.5 - R])    # centre under the facet tangent point
    n = np.array([math.sin(a), -math.cos(a)]); p = c - R * n * -1 * 0 + np.array([-R * math.sin(a), R * math.cos(a)])
    return p[1], n
XFRONT = float(os.environ.get('XFRONT', 19.5 - math.tan(A) * (TC + 27.25)))
base.REAL = [(ov.CAP0, d, +1.0) for d in np.linspace(13.06, min(17.5, XFRONT), 5)] + [(ov.GR, d, -1.0) for d in np.linspace(7.66, 18.0, 5)]
_act = base.np  # keep
from importlib import import_module
F = import_module('forces') if False else None
orig_run = base.run
def run(api):
    M0 = api.Mech.actuator
    def act(self, body, p, d, report_axis=None):
        if body.name == 'button' and abs(d[0]) < 1e-9 and d[1] < 0:
            ds, n = skin(p[0]); a = math.atan2(n[0], -n[1]); a = max(0.0, a - math.radians(float(os.environ.get('CONE', 0)))); n = np.array([math.sin(a), -math.cos(a)]); return M0(self, body, (p[0], ds), tuple(n), report_axis)
        return M0(self, body, p, d, report_axis)
    api.Mech.actuator = act
    print(f'skin: crease t\' {TC}, blend R {R} (+-{SB:.2f}), front guide d\' 13.06..{min(17.5, XFRONT):.2f}; thumbs {base.TB3}')
    for t in base.TB3: ds, n = skin(t); print(f'  thumb t\' {t:+.1f}: skin d\' {ds:.2f}, push dir (t\',d\') {n.round(3)}')
    orig_run(api)
run_ = run
base.run = run
