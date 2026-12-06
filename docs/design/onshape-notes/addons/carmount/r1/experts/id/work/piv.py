import numpy as np
def rot(pt,th,P):
    t=np.radians(th); d=np.array(pt,float)-P
    return P+np.array([d[0]*np.cos(t)+d[1]*np.sin(t), -d[0]*np.sin(t)+d[1]*np.cos(t)])
CG=[-50,201]
for zp in [0,60,100,150,200,296]:
    P=np.array([110+0.0875*zp,zp])
    r=[]
    for th in [10,20,30]:
        fb=rot([-90,0],th,P); rb=rot([110,0],th,P); cg=rot(CG,th,P); b=rot([110+0.0875*296,296],th,P); wt=rot([110+.0875*260,260],th,P)
        r.append(f"{th}: frontB dz {fb[1]:+.0f} dy {fb[0]+90:+.0f} | rearB dz {rb[1]:+.0f} dy {rb[0]-110:+.0f} | CG dz {cg[1]-201:+.0f} dy {cg[0]+50:+.0f} | z296 dy {b[0]-(110+.0875*296):+.0f} dz {b[1]-296:+.0f} | z260 dy {wt[0]-(110+.0875*260):+.0f}")
    print('pivot z',zp); print('\n'.join(r))
