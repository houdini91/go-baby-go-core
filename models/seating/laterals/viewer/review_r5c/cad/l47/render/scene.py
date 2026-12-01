import sys, pickle, os, numpy as np
import os; sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-design-cycle/scripts'))
from gbg.common import frame
from rlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
M = pickle.load(open(os.path.join(HERE, 'M.pkl'), 'rb'))
F = frame('r5c_S'); Fi = np.linalg.inv(F)


def S2W(p):
    return (Fi[:3, :3] @ np.asarray(p, float)) + Fi[:3, 3]


def Sdir(v):
    v = Fi[:3, :3] @ np.asarray(v, float); return v / np.linalg.norm(v)


def mirror(m):
    u = m.copy(); u.apply_transform(np.diag([-1.0, 1, 1, 1])); u.invert(); return u


CHAIR_PARTS = ['base', 'mid', 'top', 'armL', 'armR']


def before_parts(side='L', chair=False, pad=True, kit=True, other=False):
    P = [(M['wing' + side], WING)]
    if kit:
        P += [(M['car' + side], KIT), (M['btn' + side], BTN), (M['tell' + side], ORANGE), (M['bolt' + side], STEEL)]
        if pad:
            P += [(M['pad' + side], KIT), (M['ring' + side], KIT), (M['depth' + side], KIT), (M['cov' + side], FOAM)]
    P += [(M[k + side], STEEL) for k in ['pinA', 'pinB', 'nutA', 'nutB']]
    if chair:
        P += [(M[k], WING) for k in CHAIR_PARTS]
    return P
