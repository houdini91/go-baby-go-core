import sys; sys.argv=['l15/release_sweep.py','stl','3.36']; __file__='l15/release_sweep.py'
src=open('l15/release_sweep.py').read().split('POSES = [')[0]
exec(src)
for phi in (-1.5,-3.0,-5.0,-9.0):
    o=(pose(CT,phi,0)^W)
    m=o.to_mesh(); v=m.vert_properties[:,:3]
    print(phi, 'vol',round(o.volume(),3),'d',v[:,0].min().round(2),v[:,0].max().round(2),'t',v[:,1].min().round(2),v[:,1].max().round(2),'z',v[:,2].min().round(2),v[:,2].max().round(2))
    for lo,hi in ((0,8),(8,14),(14,30)):
        s=(v[:,0]>=lo)&(v[:,0]<hi)
        if s.any(): print('   d',lo,hi,'z',v[s,2].min().round(2),v[s,2].max().round(2),'t',v[s,1].min().round(2),v[s,1].max().round(2))
c=L('GBG-SP-CT-r5c catch.stl'); s=c.section(plane_origin=[0,5,0],plane_normal=[0,1,0]); p=s.vertices; print('catch at t5: d',p[:,0].min(),p[:,0].max(),'z',p[:,2].min(),p[:,2].max())
pl=p[p[:,2]<207.2]; print('bottom pts d range', pl[:,0].min(), pl[:,0].max())
