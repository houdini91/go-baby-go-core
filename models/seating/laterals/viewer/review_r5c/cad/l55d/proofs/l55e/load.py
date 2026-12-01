import numpy as np, trimesh, manifold3d as m3, os
P0=np.array([131.3,80.7]);AXH=np.array([0.79577626,0.60559074]);TH=np.array([-0.6083053,0.79370313])
D_SHIFT=2.0;Z0=227.8;SHEAR=np.array([0.8/32.9,2.7/32.9]);ZREF=244.25;LD=0.0565;LT=0.069;ZC=227.0
def toS(p):
    b=P0+D_SHIFT*AXH+(ZREF-Z0)*SHEAR
    rx=p[:,0]-b[0];ry=p[:,1]-b[1];det=AXH[0]*TH[1]-TH[0]*AXH[1]
    d=(rx*TH[1]-TH[0]*ry)/det;t=(AXH[0]*ry-rx*AXH[1])/det
    return np.c_[d-LD*(p[:,2]-ZC),t-LT*(p[:,2]-ZC),p[:,2]]
NAMES={'car':'GBG-SP-AR-L-L-LO-r5c carrier.stl','btn':'GBG-SP-BT-r5c button.stl','bolt':'GBG-SP-BL-r5c bolt.stl'}
def load(dirn):
    out={}
    for k,f in NAMES.items():
        m=trimesh.load(os.path.join(dirn,f),force='mesh'); v=m.vertices*1000.0
        if k=='btn' or k=='bolt':
            # pick the left one (+x)
            if v[:,0].mean()<0:
                f2=f.replace('.stl',' (1).stl'); m=trimesh.load(os.path.join(dirn,f2),force='mesh'); v=m.vertices*1000.0
        out[k]=trimesh.Trimesh(toS(v),m.faces,process=True)
        out[k+'_xmean']=v[:,0].mean()
    return out
def man(tm):
    tm=tm.copy(); 
    if tm.volume<0: tm.invert()
    return m3.Manifold(m3.Mesh(np.asarray(tm.vertices,np.float32),np.asarray(tm.faces,np.uint32)))
def tmof(M):
    me=M.to_mesh(); return trimesh.Trimesh(np.asarray(me.vert_properties)[:,:3],np.asarray(me.tri_verts),process=False)
