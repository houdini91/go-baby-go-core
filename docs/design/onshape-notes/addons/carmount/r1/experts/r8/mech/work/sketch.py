"""Schematic side view (NOT traced from CAD): chair frame mm, -y front shown LEFT. Concept parts dashed orange."""
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
o, t, Ds = 50, 14, 200            # overhang, strip height, seat depth (ESTIMATE)
ye = -90 + o                      # seat front edge
fig, ax = plt.subplots(figsize=(9, 5.2))
# car seat (tan): top at z=-t, back face at seat edge + Ds
ax.fill([ye, ye+Ds, ye+Ds, ye+Ds+25, ye+Ds+25, ye], [-t, -t, 160, 160, -t-110, -t-110], color='tan', alpha=.5, lw=0)
ax.text(ye+60, -t-60, 'car seat (or cut-down base)', fontsize=8)
# chair (blue): pan + back plane y = 110 + .0875 z
ax.fill([-90, 110, 110+.0875*200, 110+.0875*200-20, 90+.0875*40, -90], [0, 0, 200, 200, 20, 20], color='#6a8fd0', alpha=.55, lw=0)
ax.text(-80, 30, 'chair (pan)', fontsize=8)
# sled strip + chin (orange dashed)
xs = [-90, ye+Ds-2, ye+Ds-2, ye-2, ye-2, -90]; zs = [0, 0, -t, -t, -t-30, -t]
ax.plot(xs + [xs[0]], zs + [zs[0]], '--', color='darkorange', lw=2)
ax.text(-135, -62, f'chin: deepest at the seat edge\n(M grows 0 -> 1.19 kN x o)', fontsize=7, color='darkorange')
# bolts
for y in (-33.4, 54.5): ax.plot([y, y], [16, -t], color='k', lw=2)
for y in (ye+40, ye+40+130): ax.plot([y, y], [-t, -t-20], color='k', lw=2); ax.add_patch(plt.Rectangle((y-30, -t-24), 60, 6, color='grey'))
ax.annotate('chair M6 into sled\n(22 mm index, keyed)', (54.5, 8), (60, 60), fontsize=7, arrowprops=dict(arrowstyle='->'))
ax.annotate('sled spools: front +40,\nrear L >= 130 behind edge', (ye+170, -t-22), (ye+120, -95), fontsize=7, arrowprops=dict(arrowstyle='->'))
ax.annotate('pivot = seat edge', (ye, -t), (ye-30, -120), fontsize=7, arrowprops=dict(arrowstyle='->'))
# back stack
yb = 110 + .0875*70; ax.add_patch(plt.Rectangle((yb, 40), ye+Ds-yb, 90, fill=False, ls='--', ec='darkorange', lw=2))
for k, yy in enumerate((yb+6, yb+6+11, yb+6+33)): ax.plot([yy, yy], [40, 130], ':', color='darkorange')
ax.text(yb+2, 135, 'key | 11/22/44 layers | foot (90 tall,\n4 screws, pads x +-60)', fontsize=7, color='darkorange')
ax.arrow(-60, 150, -50, 0, width=2, color='r'); ax.text(-120, 158, '1.4 kN hard stop', color='r', fontsize=7)
ax.annotate('', (ye, -150), (-90, -150), arrowprops=dict(arrowstyle='<->')); ax.text(-90, -165, f'overhang o = {o}', fontsize=7)
ax.set_aspect('equal'); ax.set_xlim(-140, 300); ax.set_ylim(-175, 215); ax.set_xlabel('y mm (front = left)  SCHEMATIC, not traced')
ax.set_title('r8 mech A: keyed sled with chin + one-rail back stack (concept dashed)', fontsize=9)
fig.tight_layout(); fig.savefig('sketch_A.png', dpi=110)
