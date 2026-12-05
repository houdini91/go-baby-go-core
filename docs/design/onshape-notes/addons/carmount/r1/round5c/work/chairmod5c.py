#!/usr/bin/env python3
"""carmount round 5c (D-cm-021): page-8 car-ready base + the FRONT LOCK slot. APPROXIMATE CONCEPT, chair frame mm
(Z up, -Y front, rear plane y = 110 + 0.0875 z; local (x, d, z), d = depth forward from the rear face, see round5 chairmod).
Rail and sockets: unchanged from round 5 (round5/work/chairmod.py).
FRONT LOCK (new, base only): one M5 countersunk screw from the child side, through the rail floor, into a nut in the key.
  - slot through the rail floor: 5.5 wide, x 0, head centres s 62..122 (the flat 20 mm wall starts at s ~54; below it is the
    seat-pan fillet), d 7..17;
  - channel on the child face for a printed slider washer: 12 wide, s 52..132, 3 deep (d 17..20+);
  - slider washer 11.4 x 20 x 3 with a countersink for the M5 flat head -> head flush with the child face, under the cushion.
KEY (no lip, D-cm-021): 62 long T key (rail fit 0.3/side), nut pocket M5 (8.1 AF x 4.2 deep) entered from the key's FRONT face
  52 mm up (captive between key and rail floor), 3 x 4.5 countersunk self-tappers at +8/+22/+36 (x 0), wedge behind per angle."""
import os, sys
import numpy as np
import manifold3d as mf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../round5/work'))
import chairmod as CM

SLOT = dict(w=5.5, s0=62.0, s1=122.0, d0=7.0, d1=17.0, ch_w=12.0, ch_s0=52.0, ch_s1=132.0, ch_d0=17.0, ch_d1=23.0)
KEY = dict(L=62.0, nut=52.0, screws=(8.0, 22.0, 36.0), nut_af=8.1, nut_h=4.2, k1_min=72.0, k1_max=132.0)
AX_REAR = np.array([0, 1.0, -0.0875]) / np.linalg.norm([0, 1.0, -0.0875])     # chair frame: from the child face toward the back


def loc(p):
    x, d, z = p; return np.array([x, 110 + 0.0875 * z - d, z])


def _lbox(x0, x1, d0, d1, z0, z1):
    return mf.Manifold.cube((x1 - x0, d1 - d0, z1 - z0)).translate((x0, d0, z0)).transform(CM.SHEAR)


def _lslot(w, s0, s1, d0, d1, g=0.0):
    r = w / 2 + g
    c = mf.Manifold.cylinder(d1 - d0 + 2 * g, r, r, 24)       # along local z -> rotate to local d
    R = np.array([[1, 0, 0, 0], [0, 0, 1, d0 - g], [0, 1, 0, 0]], float)   # (x, y, z) -> (x, z + d0, y)
    a = c.transform(R).translate((0, 0, s0)); b = c.transform(R).translate((0, 0, s1))
    return mf.Manifold.hull(a + b).transform(CM.SHEAR)


def slot_tool(g=0.0):
    S = SLOT
    return _lslot(S['w'], S['s0'], S['s1'], S['d0'] - 0.5, S['d1'] + 0.5, g) + \
        _lbox(-S['ch_w'] / 2 - g, S['ch_w'] / 2 + g, S['ch_d0'] - g, S['ch_d1'], S['ch_s0'] - g, S['ch_s1'] + g)


def modify(base):
    tb = CM.rail_tool() + CM.sock_tool() + slot_tool(); gb = CM.rail_tool(1.0) + CM.sock_tool(1.0) + slot_tool(1.0)
    return dict(base_cr=base - gb, base_hl=(base ^ gb) - tb, removed_base=base ^ tb)


def hexp(af, h):
    r = af / np.sqrt(3)
    pts = [(r * np.cos(np.pi / 3 * i), r * np.sin(np.pi / 3 * i)) for i in range(6)]
    return mf.Manifold.extrude(mf.CrossSection([np.array(pts)]), h)


def key_tools(k0):
    """cuts in the key (chair frame): nut pocket from the front face, the lock screw's blind hole, 3 countersunk screw holes"""
    K = KEY; sn = k0 + K['nut']
    nut = hexp(K['nut_af'], K['nut_h'] + 1).rotate((0, 0, 30))          # z 0..5.2
    # local d: pocket from the front face d 6.7 back to d 2.5 ; map extrude z -> local d decreasing
    Mloc = np.array([[1, 0, 0, 0], [0, 0, -1, 6.7 + 1.0], [0, 1, 0, sn]], float)   # (x,y,z)->(x, d = 7.7 - z, s = sn + y)
    pocket = nut.transform(Mloc)
    hole = mf.Manifold.cylinder(7.0, 2.75, 2.75, 20).transform(np.array([[1, 0, 0, 0], [0, 0, -1, 6.0], [0, 1, 0, sn]], float))  # d 6 .. -1
    out = pocket + hole
    for dz in K['screws']:
        s = k0 + dz
        sh = mf.Manifold.cylinder(80, 2.0, 2.0, 16).transform(np.array([[1, 0, 0, 0], [0, 0, -1, 7.0], [0, 1, 0, s]], float))
        cs = mf.Manifold.cylinder(2.6, 4.6, 2.0, 20).transform(np.array([[1, 0, 0, 0], [0, 0, -1, 7.0], [0, 1, 0, s]], float))
        out = out + sh + cs
    return out.transform(CM.SHEAR)


def slider():
    """printed slider washer (chair frame at s 0; move up with translate along the rear plane)"""
    S = SLOT
    b = _lbox(-5.7, 5.7, 17.0, 20.0, -10.0, 10.0)
    cs = mf.Manifold.cylinder(3.0, 2.75, 5.2, 24).transform(np.array([[1, 0, 0, 0], [0, 0, 1, 17.0], [0, 1, 0, 0]], float)).transform(CM.SHEAR)
    return b - cs
