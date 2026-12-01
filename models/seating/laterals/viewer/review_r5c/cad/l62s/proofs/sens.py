import opt
from opt import spring, design
# 1) n window with sorting to +-5 % (and +-7.5 %) around the computed rate, current geometry (BI <= 14.3, LB <= 19.4)
for band in (0.05, 0.075):
    for od, G, L0 in ((5.0, 69000, 45.0), (5.0, 69000, 50.0), (5.0, 79000, 45.0), (5.0, 79000, 50.0)):
        ok = []
        for n10 in range(80, 181, 5):
            n = n10 / 10; o = design(spring(0.30, od, n, L0, G), 1 - band, 1 + band)
            if o['ok']: ok.append((n, round(spring(0.30, od, n, L0, G)['k'], 4), o['LB'], round(float(o['r'][1 + band]['press']), 2), round(float(o['r'][1 - band]['relatch']), 2)))
        print(f'band +-{band*100:.1f}% OD{od} G{G//1000}k L0 {L0}: n ok {[x[0] for x in ok]}'); [print('   ', x) for x in ok]
# 2) what button room would make +-15 % pass (BI_MAX raised)
for bim in (15.3, 16.3, 17.3, 18.3, 19.3):
    opt.BI_MAX = bim
    for lab, sp in (('Lee', None), ('OD5 SS n12 L0 50', spring(0.30, 5.0, 12, 50.0, 69000))):
        if sp is None:
            sp = spring(0.30, 5.54, 10.14, 44.45, 79000); sp['G'] = 79000 * 0.061 / sp['k']; sp['solid'] = 4.01; sp['sid'] = 'Lee'
        o = design(sp)
        print('BI_MAX', bim, lab, o['ok'], o.get('LB'), o.get('BI'), o.get('r') and round(float(o['r'][1.15]['press']), 2), o.get('why'))
