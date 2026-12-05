import trimesh, numpy as np, json, html, subprocess
D='<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/'
parts=['base','left_arm_rest','right_arm_rest','mid_back','top_back','left_wing','right_wing']
M=trimesh.util.concatenate([trimesh.load(D+p+'.stl') for p in parts]); M.apply_scale(1000)
P=np.array([110.0,0.0])
def R(th):
    t=np.radians(th); c,s=np.cos(t),np.sin(t)
    # rotate about x-axis through (y110,z0): y'=P+dy c+dz s ; z'=-dy s+dz c
    A=np.eye(4); A[1,1]=c;A[1,2]=s;A[2,1]=-s;A[2,2]=c
    T=np.eye(4);T[1,3]=110; Ti=np.eye(4);Ti[1,3]=-110
    return T@A@Ti
def rot2(pts,th):
    t=np.radians(th); d=np.asarray(pts,float)-P
    return P+np.c_[d[:,0]*np.cos(t)+d[:,1]*np.sin(t), -d[:,0]*np.sin(t)+d[:,1]*np.cos(t)]
H0=12  # 0 deg wedge plate thickness
def wedge(th):  # wedge polygon in y,z (car frame), chair underside rotated + bottom flat at z=-H0
    a=rot2([[-80,0],[105,0]],th)
    return [[a[0][0],-H0],[a[1][0]+0,-H0],[a[1][0],a[1][1]],[a[0][0],a[0][1]]]
for th in [0,30]:
    m=M.copy(); m.apply_transform(R(th)); m.export(f'chair_t{th}.stl')
# section_svg specs
SK='docs/agents/skills/gobabygo-design-cycle/scripts/section_svg.py'
PY='models/seating/laterals/viewer/.venv/bin/python'
plate=[[-95,-32],[150,-32],[150,-12],[-95,-12]]
def bridge(th):
    p=rot2([[136,280],[136,312],[148,312],[148,280]],th); return p.tolist()
specs={
 'side_0deg':{'plane':{'axis':'x','value':45},'view':['y','z'],'scale':1.6,'pad':20,'window':[-130,330,-60,420],
   'parts':[{'stl':'chair_t0.stl','units':'mm','cls':'wing'},{'poly':plate,'cls':'concept'},{'poly':wedge(0),'cls':'concept'},
            {'poly':bridge(0),'cls':'concept'},{'poly':[[150,-32],[160,-32],[160,330],[150,330]],'cls':'red'}],
   'labels':[{'at':[0,-22],'text':'car plate (concept, stays in car)','dx':-60,'dy':60},{'at':[40,-6],'text':'0° wedge 12 mm (concept)','dx':40,'dy':40},
             {'at':[142,296],'text':'back bridge on z296 M5 pair (concept)','dx':30,'dy':-30},{'at':[155,150],'text':'car rear wall (ESTIMATE)','dx':20,'dy':20},
             {'at':[45,10],'text':'M6 bike-chair bolt (existing hole)','dx':-150,'dy':-120}],
   'title':'x = 45 cut through the M6 holes, 0°. Front is LEFT. Real chair (l62); dashed = concept.'},
 'side_30deg':{'plane':{'axis':'x','value':45},'view':['y','z'],'scale':1.6,'pad':20,'window':[-130,380,-60,420],
   'parts':[{'stl':'chair_t30.stl','units':'mm','cls':'wing'},{'poly':plate,'cls':'concept'},{'poly':wedge(30),'cls':'concept'},
            {'poly':bridge(30),'cls':'concept'},{'poly':[[150,-32],[160,-32],[160,330],[150,330]],'cls':'red'},
            {'poly':rot2([[148,288],[148,304]],30).tolist()+[[150,240],[150,226]],'cls':'concept'}],
   'labels':[{'at':[-40,60],'text':'30° wedge: front 100 mm up (measured on the rotated mesh)','dx':-60,'dy':-160},
             {'at':[200,265],'text':'back stay: 4 holes 0/10/20/30, ball-lock pin (concept)','dx':-40,'dy':-90},
             {'at':[110,0],'text':'virtual pivot = chair rear-bottom edge','dx':40,'dy':50}],
   'title':'Same cut, 30° pose. The back opens 127 mm from the wall at z 260; the stay fills it.'},
 'top_z1':{'plane':{'axis':'z','value':1},'view':['x','y'],'scale':1.4,'pad':20,'window':[-230,230,-120,170],
   'parts':[{'stl':'chair_t0.stl','units':'mm','cls':'wing'},
            {'poly':[[-88,-80],[88,-80],[88,105],[-88,105]],'cls':'concept'},
            {'poly':[[-220,-60],[220,-60],[220,-40],[-220,-40]],'cls':'concept'},{'poly':[[-220,70],[220,70],[220,90],[-220,90]],'cls':'concept'}],
   'labels':[{'at':[0,10],'text':'wedge under the base only, x ±88 (recessed 77 under each arm rest = shadow gap)','dx':-200,'dy':-110},
             {'at':[200,-50],'text':'20 mm PVC rails, cut to the car (mode B: to the walls)','dx':-60,'dy':120}],
   'title':'z = 1 plan cut. Chair footprint 330 × 200 (real). Concept wedge 176 × 185 fits the 256 bed.'},
}
for k,s in specs.items():
    json.dump(s,open(k+'.json','w')); print(subprocess.run([PY,SK,k+'.json',f'../{k}.svg'],capture_output=True,text=True).stdout)
# silhouettes for sketches.html: sections at x=0 and x=150, rotated
sil={}
for x in [0,150]:
    s=M.section(plane_origin=[x,0,0],plane_normal=[1,0,0])
    sil[x]=[e[:,[1,2]] for e in s.discrete]
top=M.section(plane_origin=[0,0,1],plane_normal=[0,0,1])
topl=[e[:,[0,1]] for e in top.discrete]
json.dump({'sil':{k:[l.tolist() for l in v] for k,v in sil.items()},'top':[l.tolist() for l in topl]},open('sil.json','w'))
