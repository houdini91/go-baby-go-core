import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_PAD_foam as Q, headrest_F_flow as F, headrest_E4_geom as G, headrest_P1_pad as P1
from manifold3d import Manifold as M
from zrender import ZScene as Scene
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "PAD_buy", "img"); os.makedirs(OUT, exist_ok=True)
T = G.tris
OPTS = dict(eva=("#2b2f36", 10.0), mat=("#7d8792", 10.0), xpe=("#e9ecef", 10.0), lycra=("#2a3d66", 11.0), tpu=("#2a9d8f", 10.0))
pad = Q.pad("V"); mast = F.mast()
for k, (col, th) in OPTS.items():
    f = Q.foam(th)
    for nm, az, el, foc, ttl in (("fit", -125, 14, ((0, 60, 0), 150), "end result"), ("head", -150, 8, ((0, 40, 0), 190), "with a 5-year-old head")):
        s = Scene(); s.add(T(pad), "#4a90d9"); s.add(T(mast), "#4a90d9"); s.add(T(f), col)
        if nm == "head": s.add(T(P1.head("big")), "#e8c4a8", 0.35)
        s.render(os.path.join(OUT, f"{k}_{nm}.png"), az=az, el=el, size=(4.4, 4.0), dpi=110, focus=foc, title=ttl)
    print("ok", k, flush=True)
# gyroid sketch for the TPU option
x = np.linspace(0, 4 * np.pi, 400); X, Z = np.meshgrid(x, x)
for nm, y in (("tpu_gyroid", 0.6),):
    g = np.sin(X) * np.cos(y) + np.sin(y) * np.cos(Z) + np.sin(Z) * np.cos(X)
    fig, ax = plt.subplots(figsize=(3.6, 2.2), dpi=120)
    ax.contourf(X, Z, np.abs(g) < 0.25, levels=[0.5, 1.5], colors=["#2a9d8f"]); ax.axhspan(4 * np.pi - 0.5, 4 * np.pi, color="#2a9d8f")
    ax.set_xticks([]); ax.set_yticks([]); ax.set_title("TPU cushion cut open: thin gyroid walls + solid skin (top = head side)", fontsize=7)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, nm + ".png")); plt.close(fig)
print("done")
