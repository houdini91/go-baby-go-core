import importlib.util, os, numpy as np, json
HERE=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location('b8', os.path.join(HERE,'../../page8/work/build8.py')); B8=importlib.util.module_from_spec(spec); spec.loader.exec_module(B8)
P,B7,CM=B8.P,B8.B7,B8.CM
B8.load_chair8(); P.add('nut_m6',P.nut(),'screw')
C=B7.ctx_for('M',*P.CARS['M'])
insts,M,meta=B7.seat_in(C,30)
def man(n,m): return B7.xform(P.from_tm(P.MESHES[n]),np.array(m).reshape(4,4).T)
chair=[man(i['mesh'],i['m']) for i in insts if i['group']=='chair']
car=[man(i['mesh'],i['m']) for i in insts if i['group'] in ('car','seat')]
zs=C['z0']-2.0
res={}
for s in (-1,1):
    g0=B8._strip(M,zs,s); g1=B8.strip8(M,zs,s)
    res[s]=dict(page7_strip_vs_chair=round(sum((g0^c).volume() for c in chair),1), keyed_vs_chair=round(sum((g1^c).volume() for c in chair),1),
                page7_strip_vs_car=round(sum((g0^c).volume() for c in car),1), keyed_vs_car=round(sum((g1^c).volume() for c in car),1))
print(json.dumps(res)); json.dump(res,open('strip_origin.json','w'))
