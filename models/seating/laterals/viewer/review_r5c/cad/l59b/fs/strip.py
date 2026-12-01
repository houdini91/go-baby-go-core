import sys
src=open(sys.argv[1]).read(); out=[]
for line in src.split('\n'):
    res=''; i=0; ins=False
    while i<len(line):
        c=line[i]
        if ins:
            res+=c
            if c=='\\': res+=line[i+1]; i+=2; continue
            if c=='"': ins=False
        else:
            if c=='"': ins=True; res+=c
            elif line.startswith('//',i): break
            else: res+=c
        i+=1
    res=res.rstrip()
    if res.strip(): out.append(res)
open(sys.argv[2],'w').write('\n'.join(out)+'\n')
