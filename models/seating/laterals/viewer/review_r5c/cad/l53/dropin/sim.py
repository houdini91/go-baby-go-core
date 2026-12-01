import sys, json; from load import *
src=sys.argv[1]; tag=sys.argv[2]
L=load(src)
def box(d0,d1,t0,t1,z0,z1): return m3.Manifold.cube([d1-d0,t1-t0,z1-z0]).translate([d0,t0,z0])
CROP=box(-6,32,-42,16,218,270)
C=man(L['car'])^CROP; B=man(L['btn']); BO=man(L['bolt'])
# EXCLUSION (designed to flex): the two snap arms + hooks = button material at t' -23.0..-17.5 with z < 234.0 or z > 254.0
ARM=box(-10,40,-23.0,-17.5,200,234.0)+box(-10,40,-23.0,-17.5,254.0,300)
BR=B-ARM; BA=B^ARM
print(tag,'button vol %.1f, excluded arm vol %.1f'%(B.volume(),BA.volume()))
def mv(M,dd=0,dt=0,th=0,piv=(7.0,-31.0),phi=0,pivz=244.0,psi=0):
    if th: M=M.translate([-piv[0],-piv[1],0]).rotate([0,0,th]).translate([piv[0],piv[1],0])
    if phi: M=M.translate([0,0,-pivz]).rotate([0,phi,0]).translate([0,0,pivz])   # about t' axis (d'-z plane)
    if psi: M=M.translate([0,0,-pivz]).rotate([psi,0,0]).translate([0,0,pivz])   # about d' axis (t'-z plane)
    return M.translate([dd,dt,0])
def pieces(I):
    out=[]
    if I.volume()<0.05: return out
    T=tmof(I)
    for c in T.split(only_watertight=False):
        if abs(c.volume)>0.05: out.append(dict(v=round(abs(c.volume),2),d=[round(c.bounds[0,0],1),round(c.bounds[1,0],1)],t=[round(c.bounds[0,1],1),round(c.bounds[1,1],1)],z=[round(c.bounds[0,2],1),round(c.bounds[1,2],1)]))
    return out
res={'straight':[]}
worst=(0,None)
for u in np.arange(20,-0.001,-0.25):
    Ir=mv(BR,u)^C; Ia=mv(BA,u)^C; Ib=mv(BO,u)^C
    r=dict(u=round(u,2),rigid=round(Ir.volume(),3),arms=round(Ia.volume(),3),bolt=round(Ib.volume(),3),pieces=pieces(Ir))
    res['straight'].append(r)
    if r['rigid']>worst[0]: worst=(r['rigid'],u)
    if r['rigid']>0.01 or r['arms']>0.01: print(' u %5.2f rigid %7.3f arms %6.3f bolt %6.3f'%(u,r['rigid'],r['arms'],r['bolt']),r['pieces'][:4])
print(tag,'STRAIGHT worst rigid overlap',worst)
res['worst']=worst
# tilted straight drops (+-10 deg about t', d' and z axes), pair (button+bolt) and button alone
for name,kw in [('phi',{}),('psi',{}),('th',{})]:
    for a in [-10,-5,-2.5,2.5,5,10]:
        w=0;wu=None
        for u in np.arange(16,-0.001,-0.25):
            v=(mv(BR,u,**{name:a})^C).volume()
            if v>w: w,wu=v,u
        res.setdefault('tilt',[]).append((name,a,round(w,2),wu)); print(' tilt %s %+5.1f worst rigid %.2f at u %s'%(name,a,w,wu))
json.dump(res,open('sim_%s.json'%tag,'w'),indent=1,default=float)
