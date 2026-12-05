import sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.argv=['x']; exec(open('fit_r2.py').read().split('out = {')[0])
outline = np.array([[-90,0],[110,0],[110+0.0875*391,391],[90+0.0875*391,391],[90+0.0875*40,40],[-90,20],[-90,0]])
fig, axs = plt.subplots(1, 2, figsize=(12, 5))
for ax, mode in zip(axs, ('A', 'B')):
    cid, name, modes = next(c for c in cars() if c[0] == 'pw_jeep_wrangler_12v'); car = modes[mode]
    ax.plot([car.wall_y(car.floor), car.wall_y(car.rim)], [car.floor, car.rim], 'k', lw=3)
    ax.plot([car.wall_y(car.rim), car.wall_y(car.rim)+150], [car.rim, car.rim], 'k', lw=3)
    ax.plot([car.wall_y(car.zu)-6, car.front], [car.zu, car.zu], color='0.5', lw=6, alpha=.4)   # deck (concept)
    for th, col in ((0, 'C0'), (30, 'C3')):
        R, t = place_rimrest(th, car)
        if (R @ RB + t)[1] < car.zu: R, t = place(th, car, car.zu)
        p = (R @ outline.T).T + t; ax.plot(p[:,0], p[:,1], col, ls='--', label=f'{th}° R2-A')
        h = R @ HIP + t; ax.plot(*h, 'o', color=col)
    ax.plot([car.wall_y(car.rim)-6, car.wall_y(car.rim)+8], [car.rim+6, car.rim+6], 'g', lw=4, label='rim jaw (concept)')
    ax.set_title(f'Jeep Wrangler (ESTIMATE), mode {mode}: rim {car.rim-car.zu:.0f} above the chair underside')
    ax.set_aspect('equal'); ax.invert_xaxis(); ax.legend(loc='upper left', fontsize=8); ax.set_xlabel('y mm (front = left)')
plt.tight_layout(); plt.savefig('../sketch_rimrest.svg')
