import sys,pickle,numpy as np
tag=sys.argv[1]; M=pickle.load(open(f'M{tag}.pkl','rb')); W=M['wingL']
for p in M['pinsL']:
    v=p.vertices
    if np.ptp(v[:,0])<6: continue
    top=v[v[:,0]>v[:,0].max()-0.6]; c=top[:,1:].mean(0); hr=np.hypot(*(top[:,1:]-c).T).max()
    out=[]
    for a in np.radians(np.arange(0,360,45)):
        rs=np.arange(0,9,0.05); P=np.c_[np.full(len(rs),190.0),c[0]+rs*np.cos(a),c[1]+rs*np.sin(a)]
        loc,ri,_=W.ray.intersects_location(P,np.tile([-1.0,0,0],(len(P),1)),multiple_hits=False)
        x=np.full(len(P),np.nan); x[ri]=loc[:,0]
        # outer edge of the depression: last radius where x is >0.3 below the value at r=8.5..9
        ref=np.nanmedian(x[rs>8.3]); dep=ref-x
        k=np.where((dep>0.3)|np.isnan(x))[0]
        out.append(rs[k.max()] if len(k) else np.nan)
    out=np.array(out); cx=np.sum(out*np.cos(np.radians(np.arange(0,360,45))))/4; cz=np.sum(out*np.sin(np.radians(np.arange(0,360,45))))/4
    print(f'{tag} pin z{c[1]:.0f} y{c[0]:.0f}: head r {hr:.2f}; ring outer r at 0,45..315 deg: {np.round(out,1).tolist()}  -> ring centre offset {np.hypot(cx,cz):.2f} mm')
