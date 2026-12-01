"""lane 47 BEFORE / AFTER renders from REAL exports (no mock-up). BEFORE = the ps1d STLs (M.pkl, older than fs37d), AFTER = the lane 47
export (A47.pkl, built by load47.py). Same cameras as page/renders (A/B = the owner's 28 Nov screenshots) + G latch cut-away.
run: ../../../../.venv? -> python views47.py  (venv with pyrender/EGL: page/renders/src/venv)"""
import os, sys, pickle, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from scene import *
from PIL import Image, ImageDraw
A = pickle.load(open(os.path.join(HERE, 'A47.pkl'), 'rb'))
OUTD = os.path.join(os.path.dirname(HERE), 'shots'); os.makedirs(OUTD, exist_ok=True)
SUB = {False: 'BEFORE: ps1d export (older than Onshape fs37d)', True: 'AFTER: lane 47 build (fs47, scratch export)'}

def kit(src, s, pad=True, kit=True, chair=False):
    P = [(src['wing' + s], WING)]
    if kit:
        P += [(src['car' + s], KIT), (src['btn' + s], BTN), (src['tell' + s], ORANGE), (src['bolt' + s], STEEL)]
        if pad: P += [(src[k + s], KIT) for k in ('pad', 'ring', 'depth') if k + s in src] + ([(src['cov' + s], FOAM)] if 'cov' + s in src else [])
    P += [(src[k + s], STEEL) for k in ('pinA', 'pinB', 'nutA', 'nutB') if k + s in src]
    if chair: P += [(src[k], WING) for k in CHAIR_PARTS if k in src]
    return P

def parts(after, side='L', kitOn=True, pad=True, chair=False, pull=0.0, cut=None):
    src = A if after else M
    P = []
    for s in (['L', 'R'] if side == 'both' else [side]):
        Q = kit(src, s, pad=pad, kit=kitOn)
        if s == 'R' and pull:
            tR = Sdir([0, 1, 0]) * [-1, 1, 1]; Q2 = []
            for m, c in Q:
                if m is not src['wing' + s]: m = m.copy(); m.apply_translation(-tR * pull)
                Q2.append((m, c))
            Q = Q2
        P += Q
    if chair: P += [(src[k], WING) for k in CHAIR_PARTS if k in src] + ([(src['wingR'], WING)] if side == 'L' else [])
    if cut is not None:   # cut-away: keep the half on the -n side of the plane (o, n)
        o, n = cut; R = []
        for m, c in P:
            try: mm = m.slice_plane(o, -np.asarray(n), cap=True)
            except Exception: mm = m.slice_plane(o, -np.asarray(n))
            if mm is not None and len(mm.faces): R.append((mm, c))
        P = R
    return P

def V(name, tgt, dirn, hh, W, H, up=(0, 0, 1), **kw):
    out = {}
    for after in (False, True):
        img = render(parts(after, **kw), tgt, dirn, hh, W=W, H=H, up=up, label=('AFTER  ' if after else 'BEFORE  ') + name, sub=SUB[after])
        fn = os.path.join(OUTD, f'{name.split()[0]}_{"after" if after else "before"}.png'); img.save(fn); out[after] = img; print(fn)
    return out

def comp(name, imgs, shot, title):
    o = Image.open(shot).convert('RGB'); hh = imgs[False].height
    o = o.resize((int(o.width * hh / o.height), hh), Image.LANCZOS)
    from rlib import annotate
    annotate(o, 'OWNER  Onshape fs37d', 'your screenshot, 28 Nov')
    c = Image.new('RGB', (o.width + 2 * imgs[False].width + 48, hh + 60), 'white'); x = 0
    for im in (o, imgs[False], imgs[True]): c.paste(im, (x, 60)); x += im.width + 24
    ImageDraw.Draw(c).text((16, 14), title, fill=(20, 24, 28), font=font(28, True))
    fn = os.path.join(OUTD, name); c.save(fn); print(fn)

par = -Sdir([1, 0, 0])
import glob
REDO = os.environ.get('REDO')
a = V('A parent view', S2W([26, -12, 248]), par, 64, 760, 1250)
b = V('B top close-up', S2W([26, -15, 302]), par, 17.7, 1224, 792)
c = V('C chair 3/4', [0, 70, 235], np.array([-0.45, 0.78, -0.45]), 175, 1200, 1000, side='both', pull=45.0, chair=True)
d = V('D button close-up', S2W([18, -22, 244]), np.array([-1.0, 0, 0]), 26, 1200, 1000)
e = V('E kit-off mouth', S2W([9, -14, 255]), Sdir([-0.55, 1, -0.35]), 70, 1200, 1000, kitOn=False)
f = V('F front view along the push', S2W([8, -14, 258]), Sdir([0, 1, 0]), 72, 1000, 1200)
g = V('G latch cut-away z 244', S2W([8, -14, 244]), np.array([0, 0, -1.0]), 40, 1200, 1000, up=tuple(Sdir([0, 1, 0])), cut=(S2W([0, 0, 244.5]), np.array([0, 0, 1.0])))
SH = os.environ.get('GBG_SHOTS_DIR', os.path.expanduser('~/Pictures/Screenshots')) + '/'
comp('A_compare.png', a, SH + 'Screenshot from 2026-11-28 20-17-44.png', 'Parent view: Onshape fs37d (owner) | before (ps1d) | after (lane 47 build)')
comp('B_compare.png', b, SH + 'Screenshot from 2026-11-28 20-20-54.png', 'Top close-up: Onshape fs37d (owner) | before (ps1d) | after (lane 47 build)')
