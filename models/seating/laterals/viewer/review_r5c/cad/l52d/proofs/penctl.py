import sys; sys.argv = ['x', sys.argv[1]]
exec(open('pen.py').read().split('pairs = [')[0])
D2 = D
for lab, a, b, sh in [('btn x spring1 +0.3 x', 'GBG-SP-BT-r5c button', SPB, (0.3,0,0)), ('btn x spring1 -0.3 x', 'GBG-SP-BT-r5c button', SPB, (-0.3,0,0)), ('M3 pin z266 x wing +0.3 x', 'GBG-SP-HW-M3x20K static pin M3x20 DIN 7991 z 266', 'left_wing', (0.3,0,0)), ('M3 pin z266 x wing -0.3 x', 'GBG-SP-HW-M3x20K static pin M3x20 DIN 7991 z 266', 'left_wing', (-0.3,0,0))]:
    v, p, pm, c = pen(L(a), L(b), sh); print(f'CTL {lab:30s} vol {v:8.3f} pen {p:.3f}', flush=True)
