# Hand kinematics of a rigid backward tilt (ESTIMATE: rigid chair, pivot on a fixed base). Frame: chair_facts (mm, -Y front, Z up).
import math
pts={'seat front edge (y-90,z20)':(-90,20),'underside front (y-90,z0)':(-90,0),'underside rear (y110,z0)':(110,0),
     'back rear plane top z330 (y139)':(139,330),'lens top (y160,z391)':(160,391),
     'head top 2yP5 (y45,z482)':(45,482),'head top 5yP95 (y55,z663)':(55,663),'CG loaded 5yP95 (y-50,z201)':(-50,201),
     'knee 5yP95 (y-287,z~80)':(-287,80)}
piv={'REAR-bottom (110,0)':(110,0),'MID (10.55,0) M6 centre':(10.55,0),'FRONT-bottom (-90,0)':(-90,0)}
for pn,(py,pz) in piv.items():
  print('== pivot',pn)
  for d in (10,20,30):
    t=math.radians(d); out=[]
    for n,(y,z) in pts.items():
      ry,rz=y-py,z-pz; y2=py+ry*math.cos(t)+rz*math.sin(t); z2=pz-ry*math.sin(t)+rz*math.cos(t)
      out.append(f'{n}: dy {y2-y:+.0f} dz {z2-z:+.0f} -> ({y2:.0f},{z2:.0f})')
    print(f' {d} deg:'); [print('   ',o) for o in out]
