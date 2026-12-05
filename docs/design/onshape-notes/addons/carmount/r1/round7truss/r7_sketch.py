#!/usr/bin/env python3
"""2D elevation sketch of one truss (Jeep Wrangler, 8 km/h build, d 175) from r7truss_checks geometry. ESTIMATE."""
import math, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
src = open('docs/design/onshape-notes/addons/carmount/r1/round7truss/r7truss_checks.py').read()
G = {}; exec(src[:src.index('# ---------------- controls')], G)
car = [c for c in G['CL'] if c['id'] == 'pw_jeep_wrangler_12v'][0]
r = G['analyse'](car, 8., 175., 8); nodes, mem = r['nodes'], r['mem']; sh, Wc, Wo = car['sh'], car['Wc'], car['Wo']
fig, ax = plt.subplots(figsize=(11, 5))
ax.plot([-Wc/2, Wc/2], [0, 0], color='#888', lw=2); ax.text(0, -12, 'cockpit floor (ESTIMATE)', ha='center', color='#666', fontsize=8)
for sg in (-1, 1):
    ax.fill([sg*Wo/2, sg*Wc/2, sg*Wc/2, sg*Wo/2], [sh-10, sh-10, sh, sh], color='#bbb')
    ax.plot([sg*Wc/2]*2, [0, sh+120], color='#888', lw=2)
ax.text(Wo/2+2, sh-24, 'seat ledge', fontsize=8, color='#555')
col = dict(top='#1f6fb2', bot='#1f6fb2', diag='#222', post='#d08a2a', shoe='#d08a2a')
xe = r['xe']; zt = r['ztc']
for sg in (-1, 1):   # printed end frame: post at x_e + ledge shoe tower (L-shape over the opening edge)
    xs = [sg*(xe-15), sg*(xe+15), sg*(xe+15), sg*(Wc/2-4), sg*(Wc/2-4), sg*(xe-15)]
    zs = [zt-175-14, zt-175-14, sh, sh, zt+14, zt+14]
    ax.fill(xs, zs, color='#d08a2a', alpha=0.55, zorder=1)
for i, j, EA, k in mem:
    if k == 'shoe': continue
    (x1, z1), (x2, z2) = nodes[i], nodes[j]
    ax.plot([x1, x2], [z1, z2], color=col[k], lw=6 if k in ('top', 'bot') else (2.2 if k == 'diag' else 4), solid_capstyle='round', zorder=2)
for x, z in nodes[:-2]: ax.plot(x, z, 's', ms=7, color='#3a3', zorder=3)
zc = r['ztc'] + 33; ax.plot([-165, 165], [zc, zc], '--', color='#a33'); ax.text(-160, zc+6, f'chair underside (+{r["lift"]} mm vs page 10)', color='#a33', fontsize=8)
ax.plot([-165, 165], [sh+72]*2, ':', color='#a33', lw=1); ax.text(170, sh+70, 'page 10', color='#a33', fontsize=7)
for x in (45, 115.6): ax.annotate('', (x, r['ztc']+12), (x, r['ztc']+45), arrowprops=dict(arrowstyle='->', color='#a33'))
ax.text(-Wc/2+5, 240, 'PVC 20 chords (blue) · PETG nodes (green) · carbon 8 diagonals (black) · printed end frame + ledge shoe (orange)', fontsize=8)
ax.set_title(f'Front truss, PW Jeep Wrangler (ESTIMATE cockpit): depth 175 c-c, panels {r["p"]} mm, Warren. Paper sketch, not CAD.', fontsize=9)
ax.set_aspect('equal'); ax.set_xlabel('x mm (car centreline 0)'); ax.set_ylabel('z mm above floor')
fig.tight_layout(); fig.savefig('docs/design/onshape-notes/addons/carmount/r1/round7truss/truss_jeep.png', dpi=110)
