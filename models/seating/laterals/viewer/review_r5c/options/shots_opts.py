# Scene list for the button-placement images (today / A / B), same 4 cameras for each. Run, then ./render.sh opts PORT
from scenes import *
def W(n, k): return save(k, load(n))
chair = [W('left_wing', 'chair_wing'), W('left_arm_rest', 'chair_arm'), W('mid_back', 'chair_mid'), W('top_back', 'chair_top'), W('base', 'chair_base')]
kit = [W('GBG-SP-PD-r5c pad shell', 'kit_pad'), W('GBG-SP-DP-D1-T0-r5c depth piece', 'kit_depth'), W('GBG-SP-RG-r5c clip ring', 'kit_ring')]
pins = [W('GBG-SP-HW-M5x20K static pin M5x20 DIN 7991 z 222 (reference, stock)', 'pin222'), W('GBG-SP-HW-M5x20K static pin M5x20 DIN 7991 z 266 (reference, stock)', 'pin266')]
cur = dict(car=W('GBG-SP-AR-L-L-LO-r5c carrier', 'cur_carrier'), btn=W('GBG-SP-BT-r5c button', 'cur_button'), tell=W('GBG-SP-TS-r5c tell sleeve (orange)', 'cur_tell'))
OPT = {'now': cur, 'A': dict(car='mesh/A_carrier.stl', btn=cur['btn'], tell=cur['tell']), 'B': dict(car='mesh/B_carrier.stl', btn='mesh/B_cap.stl', tell='mesh/B_tell.stl')}
def ms(o):
    L = [dict(f=f, c=COL['chair'], rough=.7) for f in chair] + [dict(f=f, c=COL['kit']) for f in kit] + [dict(f=f, c=COL['steel'], metal=.3, rough=.4) for f in pins]
    return L + [dict(f=o['car'], c=COL['kit'], crease=40), dict(f=o['btn'], c=COL['btn'], crease=40), dict(f=o['tell'], c=COL['tell'])]
def wcam(tgtS, dirW, dist, fov=20):
    T = QS(*tgtS); v = np.array(dirW, float); v /= np.linalg.norm(v); return dict(pos=(T + v * dist).tolist(), tgt=T.tolist(), fov=fov)
CAMS = {'parent': wcam((10, -22, 242), (1, -0.18, 0.12), 520),
        'front': cam((8, -24, 242), (0.12, -1, 0.12), 520),
        '34': cam((8, -24, 236), (0.75, -0.85, 0.55), 560),
        'close': cam((13, -26, 240), (0.95, -0.55, 0.32), 230, fov=20)}
shots = [dict(name=f'{k}_{c}', meshes=ms(o), cam=CAMS[c], w=1200, h=1000) for k, o in OPT.items() for c in CAMS]
write('shots_opt', shots)
