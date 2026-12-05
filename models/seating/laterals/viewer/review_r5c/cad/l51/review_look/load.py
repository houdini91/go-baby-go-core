import sys, pickle, os, numpy as np
sys.path.insert(0,'/home/mikey/.claude/skills/gobabygo-design-cycle/scripts')
from gbg.common import part
D=sys.argv[1]; out=sys.argv[2]
specs={'wingL':'left_wing','base':'base','mid':'mid_back','top':'top_back','armL':'left_arm_rest','armR':'right_arm_rest','wingR':'right_wing'}
s='L'
specs.update({'carL':'GBG-SP-AR-L-L-LO-r5c carrier','btnL':'GBG-SP-BT-r5c button@L','boltL':'GBG-SP-BL-r5c bolt@L','tellL':'GBG-SP-TS-r5c tell strip (orange)@L',
 'padL':'GBG-SP-PD-r5c pad shell@L','ringL':'GBG-SP-RG-r5c clip ring@L','depthL':'GBG-SP-DP-D1-T0-r5c depth piece@L',
 'covL':'GBG-SP-CV-r5c neoprene cover 3 mm (reference, not printed)@L'})
import glob
for k,v in list(specs.items()): pass
# pins: M3 or M5 naming
for nm in glob.glob(D+'/*static pin*z 222*')+glob.glob(D+'/*static pin*z 266*')+glob.glob(D+'/*nut*z 2*'):
    pass
M={}
for k,sp in specs.items():
    try:
        p,m=part(D,sp); M[k]=m; print(k, os.path.basename(p), len(m.faces), np.round(m.bounds,1).tolist())
    except SystemExit as e: print('MISS',k,e)
from gbg.common import load_stl
pins=[]
for nm in sorted(glob.glob(D+'/*static pin*')+glob.glob(D+'/*nut M*')):
    m=load_stl(nm)
    if m.bounds.mean(0)[0]>0: pins.append(m)
M['pinsL']=pins; print('pins',len(pins))
pickle.dump(M,open(out,'wb'))
