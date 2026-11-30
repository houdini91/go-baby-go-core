import sys, pickle, os, numpy as np
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-design-cycle/scripts'))
from gbg.common import part, frame, in_frame
D=os.environ.get('GBG_STL_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../stl'))
specs={'wingL':'left_wing','wingR':'right_wing','base':'base','mid':'mid_back','top':'top_back','armL':'left_arm_rest','armR':'right_arm_rest'}
for s,st in [('L','L'),('R','R')]:
    specs.update({f'car{s}':f'GBG-SP-AR-{s}-L-LO-r5c carrier' if s=='L' else 'GBG-SP-AR-R-L-LO-r5c carrier',
     f'btn{s}':f'GBG-SP-BT-r5c button@{st}', f'bolt{s}':f'GBG-SP-BL-r5c bolt@{st}', f'tell{s}':f'GBG-SP-TS-r5c tell strip (orange)@{st}',
     f'pad{s}':f'GBG-SP-PD-r5c pad shell@{st}', f'ring{s}':f'GBG-SP-RG-r5c clip ring@{st}', f'depth{s}':f'GBG-SP-DP-D1-T0-r5c depth piece@{st}',
     f'foam{s}':f'GBG-SP-FM-20-r5c foam 20 mm (reference, not printed)@{st}', f'cov{s}':f'GBG-SP-CV-r5c neoprene cover 3 mm (reference, not printed)@{st}',
     f'pinA{s}':f'GBG-SP-HW-M5x20K static pin M5x20 DIN 7991 z 222 (reference, stock)@{st}',f'pinB{s}':f'GBG-SP-HW-M5x20K static pin M5x20 DIN 7991 z 266 (reference, stock)@{st}',
     f'nutA{s}':f'GBG-SP-HW-M5N nut M5 z 222 (reference, stock)@{st}',f'nutB{s}':f'GBG-SP-HW-M5N nut M5 z 266 (reference, stock)@{st}'})
M={}
for k,s in specs.items():
    try:
        p,m=part(D,s); M[k]=m; print(k, os.path.basename(p), len(m.faces), np.round(m.bounds,1).tolist(), m.is_watertight)
    except SystemExit as e: print('MISS',k,e)
pickle.dump(M,open('M.pkl','wb'))
