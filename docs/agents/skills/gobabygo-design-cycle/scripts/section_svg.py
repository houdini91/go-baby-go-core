#!/usr/bin/env python3
"""Trace a sketch from a REAL CAD section: cut the STLs with a plane and draw the loops as a clean, labelled SVG.

Generalises the latch_rethink explainer tooling (page/work/ext.py `sec` + build.py `Fig`): the owner reads sketches traced from
real cuts far better than diagrams drawn from memory, and a traced sketch can't quietly disagree with the CAD.
Concept parts that don't exist in CAD yet are drawn from a concept mesh (an STL you made with trimesh/manifold3d) or as
polygons in the spec, and are drawn DASHED with the label "concept" so nobody mistakes them for built geometry.

spec JSON:
{ "dir": "<stl dir>", "frame": "r5c_S", "plane": {"axis": "z", "value": 244}, "view": ["t", "d"],      # horizontal, vertical
  "scale": 6, "pad": 30, "window": [x0, x1, y0, y1] (optional, else the bounds + pad),
  "parts": [ {"stem": "left_wing", "cls": "wing"}, {"stem": "GBG-SP-BT-r5c button@L", "cls": "kit", "move": [0, 0, 0]},
             {"stl": "/abs/concept_bolt.stl", "units": "mm", "cls": "concept"},
             {"poly": [[x, y], ...], "cls": "concept"} ],
  "labels": [ {"at": [x, y], "text": "wing", "dx": 30, "dy": -20} ],
  "dims":   [ {"a": [x, y], "b": [x, y], "text": "5.5 mm"} ],
  "sides": "child-left" | "child-right" | null,  "title": "..." }
Classes: wing, kit, pad, concept, moving, red (problem), child (skin). Colours are CSS variables, so the SVG follows the page's
light / dark theme when inlined by build_page.py.
usage: python section_svg.py <spec.json> <out.svg>
"""
import os, sys, json, html
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gbg.common import part, load_stl, frame, in_frame, FRAME_AXES

STYLE = """<style>
.wing{fill:var(--wing,#cfc8b8);stroke:var(--wingst,#7d7565);stroke-width:1.2}
.kit{fill:var(--kit,#b9b2e0);stroke:var(--kitst,#5b4fa0);stroke-width:1.2}
.pad{fill:var(--pad,#8fa0b8);stroke:var(--padst,#3d4b63);stroke-width:1.2}
.moving{fill:var(--catch,#7cc495);stroke:var(--catchst,#2e7d4a);stroke-width:1.2}
.concept{fill:var(--catch,#7cc495);fill-opacity:.55;stroke:var(--catchst,#2e7d4a);stroke-width:1.6;stroke-dasharray:5 3}
.red{fill:var(--redbg,rgba(208,49,45,.15));stroke:var(--red,#d0312d);stroke-width:1.6}
.child{fill:var(--skin,#f2c9a8);stroke:var(--skinst,#a8735a);stroke-width:1.2}
.lead{stroke:var(--ink,#222);stroke-width:1}.dot{fill:var(--ink,#222)}
.lbl{fill:var(--ink,#222);font:14px system-ui,sans-serif}.dimtxt{fill:var(--ink,#222);font:600 13px system-ui,sans-serif}
.dim{stroke:var(--ink,#222);stroke-width:1}.side{font:600 12px system-ui;letter-spacing:.06em}
.sidec{fill:var(--child,#e07b39)}.sidep{fill:var(--parent,#2b7fbf)}
</style>"""


def rdp(p, eps):
    if len(p) < 3: return p
    a, b = p[0], p[-1]; ab = b - a; n = np.hypot(*ab)
    d = np.abs(ab[0] * (p - a)[:, 1] - ab[1] * (p - a)[:, 0]) / n if n > 1e-9 else np.hypot(*(p - a).T)
    i = int(np.argmax(d))
    if d[i] > eps: return np.vstack([rdp(p[:i + 1], eps)[:-1], rdp(p[i:], eps)])
    return np.array([a, b])


def loops(m, axis, value, view):
    n = np.zeros(3); n[axis] = 1; o = np.zeros(3); o[axis] = value
    s = m.section(plane_origin=o, plane_normal=n)
    if s is None: return []
    return [rdp(e[:, view], 0.15) for e in s.discrete if len(e) > 2]


def main(spec, out):
    J = json.load(open(spec)); F = frame(J.get('frame', 'world')); names = FRAME_AXES.get(J.get('frame', 'world'), ('x', 'y', 'z'))
    axis = names.index(J['plane']['axis']); val = float(J['plane']['value']); view = [names.index(v) for v in J['view']]
    shapes = []
    for p in J['parts']:
        if 'poly' in p:
            shapes.append((p['cls'], [np.array(p['poly'], float)])); continue
        m = load_stl(p['stl'], p.get('units', 'm')) if 'stl' in p else part(J['dir'], p['stem'])[1]
        m = in_frame(m, F) if not p.get('in_frame') else m
        if p.get('move'): m.apply_translation(p['move'])
        L = loops(m, axis, val, view)
        if not L: print(f"warning: {p.get('stem', p.get('stl'))} does not cross the plane")
        shapes.append((p['cls'], L))
    allp = np.vstack([l for _, L in shapes for l in L]) if any(L for _, L in shapes) else np.zeros((1, 2))
    x0, x1, y0, y1 = J.get('window') or [allp[:, 0].min() - 3, allp[:, 0].max() + 3, allp[:, 1].min() - 3, allp[:, 1].max() + 3]
    s = float(J.get('scale', 6)); pad = float(J.get('pad', 30))
    W, H = (x1 - x0) * s + 2 * pad, (y1 - y0) * s + 2 * pad
    X = lambda x: (x - x0) * s + pad; Y = lambda y: (y1 - y) * s + pad
    it = [STYLE, f'<clipPath id="c"><rect x="{pad}" y="{pad}" width="{(x1 - x0) * s:.1f}" height="{(y1 - y0) * s:.1f}"/></clipPath>']
    for cls, L in shapes:
        d = ' '.join('M' + ' L'.join(f'{X(q[0]):.1f},{Y(q[1]):.1f}' for q in l) + 'Z' for l in L if len(l) > 1)
        if d: it.append(f'<path class="{cls}" clip-path="url(#c)" fill-rule="evenodd" d="{d}"/>')
    for lb in J.get('labels', []):
        ax_, ay = X(lb['at'][0]), Y(lb['at'][1]); bx, by = ax_ + lb.get('dx', 30), ay + lb.get('dy', -20)
        it.append(f'<line class="lead" x1="{ax_:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}"/><circle class="dot" cx="{ax_:.1f}" cy="{ay:.1f}" r="3"/>')
        it.append(f'<text class="lbl" x="{bx + 4:.1f}" y="{by + (-6 if lb.get("dy", -20) < 0 else 16):.1f}">{html.escape(lb["text"])}</text>')
    for dm in J.get('dims', []):
        a1, b1 = (X(dm['a'][0]), Y(dm['a'][1])), (X(dm['b'][0]), Y(dm['b'][1]))
        it.append(f'<line class="dim" x1="{a1[0]:.1f}" y1="{a1[1]:.1f}" x2="{b1[0]:.1f}" y2="{b1[1]:.1f}" marker-start="url(#ah)" marker-end="url(#ah)"/>')
        it.append(f'<text class="dimtxt" text-anchor="middle" x="{(a1[0] + b1[0]) / 2:.1f}" y="{(a1[1] + b1[1]) / 2 - 6:.1f}">{html.escape(dm["text"])}</text>')
    sd = J.get('sides')
    if sd:
        l, r = ('CHILD SIDE', 'PARENT SIDE') if sd == 'child-left' else ('PARENT SIDE', 'CHILD SIDE')
        lc, rc = ('sidec', 'sidep') if sd == 'child-left' else ('sidep', 'sidec')
        it.append(f'<text class="side {lc}" x="8" y="18">&#8592; {l}</text><text class="side {rc}" text-anchor="end" x="{W - 8:.0f}" y="18">{r} &#8594;</text>')
    if J.get('title'):
        it.append(f'<text class="lbl" x="{pad:.0f}" y="{H - 8:.0f}">{html.escape(J["title"])}</text>')
    # widen the canvas so label text is never clipped (approx. 7.5 px per character at 14 px)
    for lb in J.get('labels', []):
        W = max(W, X(lb['at'][0]) + lb.get('dx', 30) + 8 + 7.5 * len(lb['text']))
    defs = '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="dot"/></marker></defs>'
    open(out, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" style="max-width:{W:.0f}px;width:100%" role="img">{defs}' + ''.join(it) + '</svg>')
    print(f'wrote {out}: {len(shapes)} parts, window {x0:.1f}..{x1:.1f} x {y0:.1f}..{y1:.1f}')


if __name__ == '__main__':
    if len(sys.argv) < 3: print(__doc__); sys.exit(2)
    main(sys.argv[1], sys.argv[2])
