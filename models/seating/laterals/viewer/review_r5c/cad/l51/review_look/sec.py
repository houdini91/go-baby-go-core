import sys,pickle,numpy as np,trimesh, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0,'/home/mikey/.claude/skills/gobabygo-design-cycle/scripts')
from gbg.common import frame,in_frame
tag=sys.argv[1]; M=pickle.load(open(f'M{tag}.pkl','rb')); F=frame('r5c_S')
P={k:in_frame(M[k],F) for k in ['wingL','carL','btnL']}
cols={'wingL':'tab:blue','carL':'0.3','btnL':'k'}
cuts=[('d',3,(1,2),(-30,-5),(300,345)),('d',3,(1,2),(-30,-5),(195,215)),('z',245,(0,1),(10,28),(-30,-10)),('z',320,(0,1),(-12,25),(-30,-8))]
fig,axs=plt.subplots(1,4,figsize=(20,6))
for ax,(a,v,ij,xl,yl) in zip(axs,cuts):
    n=[1,0,0] if a=='d' else [0,0,1]; o=[v,0,0] if a=='d' else [0,0,v]
    for k,m in P.items():
        s=m.section(plane_origin=o,plane_normal=n)
        if s is None: continue
        for e in s.discrete: ax.plot(e[:,ij[0]],e[:,ij[1]],color=cols[k],lw=1)
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect('equal'); ax.grid(alpha=.3)
    ax.set_title(f"{tag} section {a}'={v}" if a=='d' else f'{tag} section z={v}')
    ax.set_xlabel("t'" if a=='d' else "d'"); ax.set_ylabel('z' if a=='d' else "t'")
plt.tight_layout(); plt.savefig(f'sections_{tag}.png',dpi=80)
