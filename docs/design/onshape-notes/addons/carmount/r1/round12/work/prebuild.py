from d12 import *
import time
OUT = '<scratchpad>/prev/'
for th, o in ((0, 0), (15, 0), (30, 0), (0, 33), (15, 56), (30, 66)):
    t = time.time()
    for s_ in (1, -1): r = runner12_side(th, o, s_)
    f, b, meta = runner_sdf(th, o); w = meta['window']
    print(th, o, len(r.faces), r.is_watertight, round(r.volume), 'win', None if w is None else [tuple(round(v) for v in g.bounds) for g in ([w] if w.geom_type == 'Polygon' else w.geoms)], round(time.time() - t, 1), flush=True)
for th in (0, 15, 30):
    for n in ('layer11', 'layer25', 'layer44', 'foot'): stack_part(n, th)
print('stack ok', flush=True)
it = []
for i, (key, th) in enumerate((('M', 15), ('M', 30), ('S', 15), ('S', 30))):
    info, items = scene12(key, th, 0, hardware=False, spools=False, back=False)
    r = [m for n, m, k, g in items if n == 'runnerR'][0]; rc = tf(r, np.linalg.inv(info['M0'])); rc.apply_translation((0, 0, -i * 150)); it.append((rc, 'part'))
G.render(it, G.Cam((1, 0, 0), (45, 15, -230), 900, ortho=700), OUT + 'cut.png', 'cut runners M15 M30 S15 S30 (chair frame)', tag=False)
