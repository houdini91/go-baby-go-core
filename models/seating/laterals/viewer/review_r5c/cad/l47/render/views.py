"""All before/after renders for D-sp-021. Run after build_after.py.  venv/bin/python views.py"""
from scene import *
import os, pickle, json
from PIL import Image
A = pickle.load(open(os.path.join(HERE, 'A.pkl'), 'rb'))
meta = json.load(open(os.path.join(HERE, 'after_meta.json')))
R = OUT
AFTER_SUB = 'concept mock-up (approximate)'
BEFORE_SUB = 'ps1d STL export (older than Onshape fs37d)'
mL = np.diag([-1.0, 1, 1, 1])


def mir(m):
    u = m.copy(); u.apply_transform(mL); u.invert(); return u


A['carR'] = mir(A['carL']); A['btnR'] = mir(A['btnL'])


def parts(after, side='L', kit=True, pad=True, chair=False, pull=0.0):
    P = []
    for s in (['L', 'R'] if side == 'both' else [side]):
        sub = before_parts(s, chair=False, pad=pad, kit=kit)
        Q = []
        for m, c in sub:
            if after and kit:
                if m is M['car' + s]: m = A['car' + s]
                elif m is M['btn' + s]: m = A['btn' + s]
                elif m is M['tell' + s] or m is M['bolt' + s]: continue    # internal / not modelled
            Q.append((m, c, m is not M['wing' + s] and not any(m is M[k + s] for k in ['pinA', 'pinB', 'nutA', 'nutB'])))
        if s == 'R' and pull:
            tR = Sdir([0, 1, 0]) * [-1, 1, 1]
            Q2 = []
            for m, c, mov in Q:
                if mov:
                    m = m.copy(); m.apply_translation(-tR * pull)
                Q2.append((m, c, mov))
            Q = Q2
        P += [(m, c) for m, c, _ in Q]
    if chair:
        P += [(M[k], WING) for k in CHAIR_PARTS] + ([(M['wingR'], WING)] if side == 'L' else [])
    return P


def V(name, tgt, dirn, hh, W, H, kit=True, chair=True, side='L', pull=0.0, pad=True, extra=''):
    out = {}
    for after in (False, True):
        lab = ('AFTER  ' if after else 'BEFORE  ') + name
        sub = (AFTER_SUB if after else BEFORE_SUB) + (('\n' + extra) if extra else '')
        img = render(parts(after, side=side, kit=kit, chair=chair, pull=pull, pad=pad), tgt, dirn, hh, W=W, H=H, label=lab, sub=sub)
        fn = os.path.join(R, f'{name.split()[0]}_{"after" if after else "before"}.png')
        img.save(fn); out[after] = img; print(fn)
    return out


par = -Sdir([1, 0, 0])
a = V('A parent view', S2W([26, -12, 248]), par, 64, 760, 1250)
b = V('B top close-up', S2W([26, -15, 302]), par, 17.7, 1224, 792)
c = V('C chair 3/4', [0, 70, 235], np.array([-0.45, 0.78, -0.45]), 175, 1200, 1000, side='both', pull=45.0,
      extra='left pad seated, right pad pulled out 45 mm')
cw = np.array(meta['btn_c_world'])
d = V('D button face-on', cw + [0, 2, 0], np.array([-1.0, 0, 0]), 26, 1200, 1000, chair=False)
e = V('E kit-off mouth', S2W([9, -14, 255]), Sdir([-0.55, 1, -0.35]), 70, 1200, 1000, kit=False,
      extra='kit removed: the wing is NOT changed by this concept, so before = after')
f = V('F front view along the push', S2W([8, -14, 258]), Sdir([0, 1, 0]), 72, 1000, 1200)


def comp(name, imgs, shot, title):
    o = Image.open(shot).convert('RGB')
    hh = imgs[False].height
    o = o.resize((int(o.width * hh / o.height), hh), Image.LANCZOS)
    from rlib import annotate
    annotate(o, 'OWNER  Onshape fs37d', 'your screenshot, 28 Nov')
    W = o.width + 2 * imgs[False].width + 48
    c = Image.new('RGB', (W, hh + 60), 'white'); x = 0
    for im in (o, imgs[False], imgs[True]):
        c.paste(im, (x, 60)); x += im.width + 24
    from PIL import ImageDraw
    ImageDraw.Draw(c).text((16, 14), title, fill=(20, 24, 28), font=font(28, True))
    fn = os.path.join(R, name); c.save(fn); print(fn)


SH = os.environ.get('GBG_SHOTS_DIR', os.path.expanduser('~/Pictures/Screenshots')) + '/'
comp('A_compare.png', a, SH + 'Screenshot from 2026-11-28 20-17-44.png', 'Parent view: Onshape now | ps1d export | concept mock-up (approximate)')
comp('B_compare.png', b, SH + 'Screenshot from 2026-11-28 20-20-54.png', 'Top close-up: Onshape now | ps1d export | concept mock-up (approximate)')
