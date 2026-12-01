import json
from opt import spring, design
rows = []
for od in (5.0, 6.0):
    for G, mat in ((79000, 'carbon/music'), (69000, 'SS304')):
        for L0 in (45.0, 50.0):
            for n in range(6, 25, 2):
                sp = spring(0.30, od, n, L0, G); o = design(sp)
                r = o.get('r')
                row = dict(od=od, mat=mat, L0=L0, n=n, k=round(sp['k'], 4), solid=sp['solid'], ok=o['ok'], LB=o.get('LB'), BI=o.get('BI'), why=o.get('why'))
                if r: row.update(p115=round(float(r[1.15]['press']), 2), rl085=round(float(r[0.85]['relatch']), 2), ret085=round(float(r[0.85]['ret']), 2), p100=round(float(r[1.0]['press']), 2))
                rows.append(row); print(row, flush=True)
json.dump(rows, open('sweep.json', 'w'), indent=0)
