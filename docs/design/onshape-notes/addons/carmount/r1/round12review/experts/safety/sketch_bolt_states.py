# Plain sketch (ESTIMATE, round-11 numbers from d11.py L: pan_top 20, cb_depth 5, channel_h 6.4 = rail top, rail_h 6, nut_top 6 below deck)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
fig, axs = plt.subplots(1, 3, figsize=(12, 5.2), sharey=True)
states = [('LOCKED\nscrewed, head flush', 0.0, True), ('FORGOT TO TIGHTEN\nunscrewed but left in:\nshank still crosses the joint 12 mm', 8.0, True), ('PARKED (to slide off)\nlifted ~20 mm, head proud\n= visible lump under cushion', 20.0, False)]
for ax, (t, lift, held) in zip(axs, states):
    ax.add_patch(Rectangle((-15, 6.4), 30, 13.6, fc='#e8e4dc', ec='k'))              # chair pan
    ax.add_patch(Rectangle((-10.5, 15), 21, 5, fc='white', ec='k'))                 # Ø21 counterbore
    ax.add_patch(Rectangle((-9, -16), 18, 22.4, fc='#f0a040', ec='k'))                # runner + rail head
    ax.add_patch(Rectangle((-5, -10.6), 10, 5, fc='#999', ec='k'))                  # nut
    z0 = 15 + lift
    ax.add_patch(Rectangle((-10, z0), 20, 1.6, fc='#666'))                           # washer
    ax.add_patch(Rectangle((-5.25, z0 + 1.6), 10.5, 3.3, fc='#555'))                 # head
    ax.add_patch(Rectangle((-3, z0 - 28.4), 6, 28.4, fc='#777'))                     # shank (30 long)
    ax.axhline(6.4, color='r', lw=1, ls='--'); ax.text(10, 7, 'joint (slide plane)', color='r', fontsize=8)
    ax.set_title(t, fontsize=9, color='green' if held else 'firebrick')
    ax.text(-14, -20, 'forward slide BLOCKED' if held else 'forward slide FREE', color='green' if held else 'firebrick', fontsize=9)
    ax.set_xlim(-16, 22); ax.set_ylim(-22, 42); ax.set_aspect('equal'); ax.axis('off')
fig.suptitle('Captive M6 lock bolt: three states (side section, mm; ESTIMATE from round-11 layout)', fontsize=11)
fig.text(0.01, 0.01, 'grey = M6x30 ISO 7380 + Ø20 washer; beige = chair pan; orange = runner rail head; dark grey = captive nut', fontsize=8)
plt.tight_layout(); plt.savefig('bolt_states.png', dpi=110)
