import sys; sys.argv=['x','/tmp/claude-1000/-home-mikey-mikey/361a8116-886a-46f6-82ed-6fdd40aedccb/scratchpad/stl_70b4']
__file__='l13/bands13.py'
src=open('l13/bands13.py').read().split('# sanity')[0]; exec(src)
# the plug's d'-prism cuts (cam grooves, tooth recesses, pockets) seen in a thin slab just inside the plug side, extruded across d'
def kprism(side):
    a = 4.0 if side < 0 else 17.2
    sl = mf.Manifold.cube((0.3, 19.0, 80.0)).translate((a, -10.0, 215.0)) - C
    # rotate d' -> z, project to the t'-z plane, extrude over d' -1..24
    R = sl.transform(np.array([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0]], float))   # (d,t,z) -> (t,z,d)
    cs = R.project(); ex = mf.Manifold.extrude(cs, 25.0).translate((0, 0, -1.0))
    return ex.transform(np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float))  # (t,z,d) -> (d,t,z)
KP = {s: kprism(s) for s in (-1, 1)}
print('kprism volumes', {s: round(KP[s].volume(), 1) for s in KP})
SKIP[:] = []
for tb in [(3.5, 7.5), (2.0, 6.0), (0.0, 4.0)]:
    BANDS['back'] = tb
    for side in (-1, 1):
        lo = 3.4 if side < 0 else 18.4
        best = None
        for k in range(0, 30):
            cf = (lo - 0.05 * k) if side < 0 else (lo + 0.05 * k)
            sw = sweep(band(side, 'back', cf, BAND) - KP[side])
            if sw[0] > 0.001: print(f"  {tb} side {side}: face {cf:.2f} -> sweep {sw[0]:.3f} at {sw[1]} STOP"); break
            best = cf
        print(f"back {tb} side {side}: max flat face d' {best}")
