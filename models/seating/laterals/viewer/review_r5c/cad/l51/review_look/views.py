import sys, os, pickle, numpy as np
sys.path.insert(0,'/home/mikey/research/onshape/gobabygo/addons/sidepads/r5c-clean/page/renders/src')
sys.path.insert(0,'/home/mikey/.claude/skills/gobabygo-design-cycle/scripts')
from rlib import render, WING, KIT, BTN, ORANGE, STEEL, FOAM
from gbg.common import frame
F=frame('r5c_S'); Fi=np.linalg.inv(F)
S2W=lambda p: Fi[:3,:3]@np.asarray(p,float)+Fi[:3,3]
def Sdir(v): v=Fi[:3,:3]@np.asarray(v,float); return v/np.linalg.norm(v)
tag=sys.argv[1]; M=pickle.load(open(f'M{tag}.pkl','rb'))
def parts(kit=True, chair=True):
    P=[(M['wingL'],WING)]+[(p,STEEL) for p in M['pinsL']]
    if kit: P+=[(M['carL'],KIT),(M['btnL'],BTN),(M['tellL'],ORANGE),(M['boltL'],STEEL),(M['padL'],KIT),(M['ringL'],KIT),(M['depthL'],KIT),(M['covL'],FOAM)]
    if chair: P+=[(M[k],WING) for k in ['base','mid','top','armL']]
    return P
par=-Sdir([1,0,0])
V=[('A_parent',S2W([26,-12,248]),par,64,760,1250,True),
   ('B_topclose',S2W([26,-15,302]),par,17.7,1224,792,True),
   ('D_button',S2W([20,-22,244]),np.array([-1.0,0,0]),26,1200,1000,True),
   ('E_kitoff',S2W([9,-14,255]),Sdir([-0.55,1,-0.35]),70,1200,1000,False),
   ('F_front',S2W([8,-14,258]),Sdir([0,1,0]),72,1000,1200,True),
   ('G_top',S2W([8,-20,300]),Sdir([0.15,0.3,-1]),40,1200,1000,True),
   ('H_child_q34',S2W([5,-20,255]),Sdir([1,0.8,-0.2]),70,1000,1200,True),
   ('I_low_q34',S2W([5,-22,215]),Sdir([0.3,1,0.8]),55,1200,1000,True)]
only=sys.argv[2:] 
for n,tg,d,hh,W,H,kit in V:
    if only and n not in only: continue
    up=(0,0,1) if abs(d[2])<0.9 else (0,1,0)
    img=render(parts(kit=kit),tg,d,hh,W=W,H=H,up=up,label=f'{n} {tag}')
    img.save(f'{n}_{tag}.png'); print(n)
