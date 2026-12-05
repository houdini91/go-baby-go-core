import trimesh, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.patches import Rectangle
S='models/seating/'
def shade(ax,m,view,color):
    tri=m.vertices[m.faces]; n=m.face_normals
    light=np.array(view)/np.linalg.norm(view)
    lam=np.clip(n@light,0,1)*0.75+0.25
    keep=(n@light)>-0.05
    c=np.array(matplotlib.colors.to_rgb(color))
    pc=Poly3DCollection(tri[keep],facecolors=(c[None,:]*lam[keep,None]).clip(0,1),linewidths=0)
    ax.add_collection3d(pc)
def ortho(ax,m,elev,azim):
    b=m.bounds; c=b.mean(0); r=(b[1]-b[0]).max()/2
    ax.set_xlim(c[0]-r,c[0]+r);ax.set_ylim(c[1]-r,c[1]+r);ax.set_zlim(c[2]-r,c[2]+r)
    ax.set_box_aspect((1,1,1)); ax.view_init(elev,azim); ax.set_proj_type('ortho'); ax.axis('off')
# --- Q1: rear view of top_back, original vs with receiver
tb0=trimesh.load('docs/design/onshape-notes/chair_mesh/chair_top_back.stl')
tb1=trimesh.load(S+'headrest/stl/chair_top_back_with_headrest_receiver.stl')
holes=[(-37.5,373.4,'keep'),(0,373.6,'lost'),(37.5,373.4,'keep'),(-30,296,'keep'),(30,296,'keep')]
fig=plt.figure(figsize=(14,6.2))
for k,(m,title) in enumerate([(tb0,'Before: original top back (seen from BEHIND, car side)'),(tb1,'Now: top back with the headrest socket')]):
    ax=fig.add_subplot(1,2,k+1,projection='3d')
    shade(ax,m,(0.3,1,0.5),'#a98bd6'); ortho(ax,m,0,90)
    for x,z,s in holes:
        lost = s=='lost' and k==1
        ax.scatter([x],[165],[z],s=260,facecolors='none',edgecolors='red' if lost else '#1a7f37',linewidths=3)
        ax.text(x,165,z+(16 if (s=='lost' and k==1) else 9),('CENTRE: inside socket' if lost else 'M5'),color='red' if lost else '#1a7f37',fontsize=9,ha='center',weight='bold')
    if k==1:
        xs=[-28,28,28,-28,-28]; zs=[345,345,391,391,345]
        ax.plot(xs,[166]*5,zs,'--',color='black',lw=1.5); ax.text(0,166,340,'headrest socket (mast plug goes in here)',ha='center',fontsize=9)
    ax.set_title(title,fontsize=11)
plt.tight_layout(); plt.savefig('q1_centre_mount.png',dpi=110); plt.close()
# --- Q2: section through the rod plane (x = 16)
sec=tb1.section(plane_origin=[16,0,0],plane_normal=[1,0,0])
p2,_=sec.to_2D(); 
fig,axs=plt.subplots(1,2,figsize=(12,6.5))
for k,ax in enumerate(axs):
    for e in sec.discrete:
        ax.fill(e[:,1],e[:,2],color='#cbb8ee',ec='#5b3fa0',lw=1)
    ax.add_patch(Rectangle((128,345),26,47,fc='#9dcfed',ec='#1f5f8b',lw=1.2,alpha=0.85))
    ax.text(141,395,'mast plug',ha='center',fontsize=9,color='#1f5f8b')
    rod_bot=345 if k==0 else 330
    ax.add_patch(Rectangle((146.8-4,rod_bot),8,405-rod_bot,fc='#222',ec='#000'))
    ax.text(160,365,'Ø8 carbon rod',fontsize=9)
    if k==1:
        ax.add_patch(Rectangle((146.8-4.25,329.5),8.5,15.5,fill=False,ec='#1a7f37',lw=2.5))
        ax.add_patch(Rectangle((146.8-4.25,321.5),8.5,8,fill=False,ec='red',lw=2,ls='--'))
        ax.annotate('15 mm deeper: fits\ninside today\'s housing',xy=(151,338),xytext=(158,342),color='#1a7f37',fontsize=9,arrowprops=dict(arrowstyle='->',color='#1a7f37'))
        ax.annotate('23-25 mm: breaks out of\nthe back unless the housing\nbehind grows ~6 mm',xy=(150,325),xytext=(156,300),color='red',fontsize=9,arrowprops=dict(arrowstyle='->',color='red'))
    ax.axhline(345,color='grey',lw=0.6,ls=':'); ax.text(114,346,'socket floor z 345',fontsize=8,color='grey')
    ax.set_aspect('equal'); ax.set_xlim(108,182); ax.set_ylim(265,405)
    ax.set_xlabel('y mm (front ← → back, car wall side)'); ax.set_ylabel('z mm (height)')
    ax.set_title(['Today: rods stop at the socket floor','Stage 2: rods continue down into the chair'][k],fontsize=11)
plt.tight_layout(); plt.savefig('q2_rod_extension.png',dpi=110); plt.close()
# --- Q3: pommel
pm=trimesh.load(S+'pommel/stl/gbg_pommel_v07_S23A_todays_chair.stl')
fig=plt.figure(figsize=(6,5)); ax=fig.add_subplot(projection='3d'); shade(ax,pm,(1,-1,1.2),'#e8a35c'); ortho(ax,pm,25,-60)
ax.set_title('Pommel S23A (prints on its side)'); plt.tight_layout(); plt.savefig('q3_pommel.png',dpi=100); plt.close()
print('ok')
