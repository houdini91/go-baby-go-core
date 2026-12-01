import sys
out=[]
for ln in open(sys.argv[1]):
    q=False; cut=None; i=0
    while i<len(ln)-1:
        c=ln[i]
        if c=='"': q=not q
        elif not q and ln[i:i+2]=='//': cut=i; break
        i+=1
    if cut is not None: ln=ln[:cut].rstrip()+'\n'
    if ln.strip()=='' : continue
    out.append(ln.rstrip()+'\n')
open(sys.argv[2],'w').write(''.join(out))
