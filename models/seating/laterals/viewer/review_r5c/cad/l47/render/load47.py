import sys, pickle, os, numpy as np
sys.path.insert(0, '/home/mikey/.claude/skills/gobabygo-design-cycle/scripts')
from gbg.common import part
D = '/home/mikey/gbg-wt/r5c-x/models/seating/laterals/viewer/review_r5c/cad/stl_l47'
specs = {'wingL': 'left_wing', 'wingR': 'right_wing', 'base': 'base', 'mid': 'mid_back', 'top': 'top_back', 'armL': 'left_arm_rest', 'armR': 'right_arm_rest'}
for s in ('L', 'R'):
    specs.update({f'car{s}': f'GBG-SP-AR-{s}-L-LO-r5c carrier', f'btn{s}': f'GBG-SP-BT-r5c button@{s}', f'bolt{s}': f'GBG-SP-BL-r5c bolt@{s}',
        f'tell{s}': f'GBG-SP-TS-r5c tell strip (orange)@{s}', f'pad{s}': f'GBG-SP-PD-r5c pad shell@{s}', f'ring{s}': f'GBG-SP-RG-r5c clip ring@{s}',
        f'depth{s}': f'GBG-SP-DP-D1-T0-r5c depth piece@{s}', f'cov{s}': f'GBG-SP-CV-r5c neoprene cover 3 mm (reference, not printed)@{s}',
        f'pinA{s}': f'GBG-SP-HW-M3x20K static pin M3x20 DIN 7991 z 222 (reference, stock)@{s}', f'pinB{s}': f'GBG-SP-HW-M3x20K static pin M3x20 DIN 7991 z 266 (reference, stock)@{s}',
        f'nutA{s}': f'GBG-SP-HW-M3N nut M3 z 222 (reference, stock)@{s}', f'nutB{s}': f'GBG-SP-HW-M3N nut M3 z 266 (reference, stock)@{s}'})
M = {}
for k, s in specs.items():
    try:
        p, m = part(D, s); M[k] = m; print(k, os.path.basename(p), len(m.faces), np.round(m.bounds, 1).tolist())
    except SystemExit as e: print('MISS', k, e)
pickle.dump(M, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'A47.pkl'), 'wb'))
