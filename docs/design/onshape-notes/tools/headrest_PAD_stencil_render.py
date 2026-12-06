import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_PAD_stencil as S, headrest_PAD_foam as Q, headrest_PAD_render as PR, headrest_E4_geom as G, headrest_F_flow as F
from manifold3d import Manifold as M, CrossSection as CS
from zrender import ZScene as Scene
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "PAD_buy", "img"); T = G.tris
st = S.stencil()
polys, _ = Q.template_polys(); i0 = int(np.argmax([abs(CS([p.tolist()]).area()) for p in polys]))
sheet = CS.square([300, 160]).translate([-150, -80]).extrude(10).translate([0, 0, -10])
blank = M.cube([280, 150, 10]).translate([-140, -72, -10])
s = Scene(); s.add(T(st), "#f2b632"); s.render(os.path.join(OUT, "stencil_3d.png"), az=-70, el=55, size=(5.2, 3.6), dpi=115, focus=((0, 0, 0), 150), title="template part: 2.4 mm print, 237 x 108 mm")
s = Scene(); s.add(T(blank), "#2b2f36"); s.add(T(st.translate([0, 0, 0.05])), "#f2b632")
s.render(os.path.join(OUT, "stencil_on_sheet.png"), az=-80, el=60, size=(5.2, 3.8), dpi=115, focus=((0, 0, 0), 170), title="on the EVA sheet: trace, punch, mark")
s = Scene(); s.add(T(Q.pad("V")), "#4a90d9"); s.add(T(Q.hooks()), "#f2b632")
s.render(os.path.join(OUT, "inside_dots.png"), az=-90, el=20, size=(5.0, 4.2), dpi=115, focus=((0, 60, 5), 140), title="inside the shell: 8 round pockets with the hook dots")
s = Scene(); s.add(T(Q.pad("V")), "#4a90d9"); s.add(T(Q.hooks()), "#f2b632"); s.add(T(Q.foam().translate([0, -45, 0])), "#2b2f36")
s.render(os.path.join(OUT, "dots_exploded.png"), az=-125, el=18, size=(5.0, 4.4), dpi=115, focus=((0, 40, 5), 170), title="foam lifted off the dots")
s = Scene(); s.add(T(Q.pad("V")), "#4a90d9"); s.add(T(F.mast()), "#4a90d9")
s.render(os.path.join(OUT, "back_clean.png"), az=90, el=12, size=(4.6, 4.0), dpi=115, focus=((0, 95, 0), 125), title="back of the shell: no slits")
v = Q.pad("V"); f = Q.foam()
import headrest_P2_pad as P
print("dots∩shell %.1f  foam∩shell %.1f  gap 5y %.1f 2y %.1f  shell %.0f cm3" % ((Q.hooks() ^ v).volume(), (f ^ v).volume(), P.gaps(f, "big").min(), P.gaps(f, "small").min(), v.volume() / 1000))
PR.template(); print("ok")
