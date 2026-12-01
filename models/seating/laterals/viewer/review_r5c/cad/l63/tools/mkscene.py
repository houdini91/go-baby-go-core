# scene for carrier C: chair + kit as exported, the L-LO carriers replaced by C, the pad group (pins, depth piece, pad shell, ring, foam, cover) moved by C's arm-end dz
import sys,os,glob,trimesh
D,C,dz,out=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4]
PAD=('carbon pin','depth piece','pad shell','clip ring','foam','neoprene cover')
os.makedirs(out+'/carriers',exist_ok=True)
for f in glob.glob(D+'/*.stl'):
    b=os.path.basename(f)
    if 'L-LO-r5c carrier' in b: continue
    if any(p in b for p in PAD) and dz:
        m=trimesh.load(f); m.apply_translation([0,0,dz/1000]); m.export(out+'/'+b)
    else: os.symlink(f,out+'/'+b)
for s in 'LR':
    src=f'{D}/carriers/GBG-SP-AR-{s}-{C}-r5c carrier.stl'
    os.symlink(src,out+'/'+os.path.basename(src)); os.symlink(src,out+'/carriers/'+os.path.basename(src))
