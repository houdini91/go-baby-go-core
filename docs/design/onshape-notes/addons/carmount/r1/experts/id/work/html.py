import json, numpy as np, trimesh
S=json.load(open('sil.json')); P=np.array([110.,0.])
D='<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/'
M=trimesh.util.concatenate([trimesh.load(D+p+'.stl') for p in ['base','left_arm_rest','right_arm_rest','mid_back','top_back','left_wing','right_wing']]); M.apply_scale(1000)
t300=[]
OFF=0
def rot2(pts,th):
    t=np.radians(th); d=np.asarray(pts,float)-P
    return P+np.c_[d[:,0]*np.cos(t)+d[:,1]*np.sin(t)-OFF, -d[:,0]*np.sin(t)+d[:,1]*np.cos(t)]
def offset(th,wallz):
    global OFF; OFF=0
    zz=np.linspace(0,391,800); r=rot2(np.c_[110+0.0875*zz,zz],th); r=r[r[:,1]<=wallz]
    return max(0.0,(r[:,0].max()-150) if len(r) else 0.0)
OFFS={}
CARS={'S':dict(floor=80,wall=220,cock=400,seat=190,W=320,CW=390),'M':dict(floor=100,wall=265,cock=480,seat=280,W=365,CW=450),'L':dict(floor=120,wall=310,cock=560,seat=356,W=410,CW=520)}
sc=0.55
def side(car,mode,th):
    global OFF
    c=CARS[car]; zl=-32
    o0=offset(th,zl+c['wall']+(55 if mode=='A' else 0)); OFF=o0; OFFS[(car,mode,th)]=round(o0)
    X=lambda y:(y+(c['cock']-110)+40)*sc   # front wall at y=110-cock
    Y=lambda z:(470-z)*sc
    W=(c['cock']+150)*sc+40; Hh=(470+c['floor']+40)*sc
    pth=lambda pts,cls:'<path class="%s" d="M%s Z"/>'%(cls,' L'.join(f'{X(p[0]):.1f},{Y(p[1]):.1f}' for p in pts))
    o=[]
    yb=110-c['cock']; fz=zl-c['floor']
    # car body (ESTIMATE): floor, front wall, ledge, rear wall
    o.append(pth([[yb-20,fz-12],[160+25,fz-12],[160+25,zl+c['wall']],[160,zl+c['wall']],[160,zl],[yb+120,zl],[yb+120,fz],[yb,fz],[yb,zl+200],[yb-20,zl+200]],'car'))
    rear=160; 
    if mode=='A':
        o.append(pth([[160-c['seat']-10,zl-55],[160,zl-55],[160,zl],[160-c['seat']-10,zl]],'seatc'))
        o.append(pth([[150,zl-55],[160,zl-55],[160+0.17*c['wall'],zl+c['wall']-55],[150+0.17*c['wall'],zl+c['wall']-55]],'seatc'))
        shift=-55
    else: shift=0
    # stack (raise everything by shift in mode A? in A plate sits ON seat top which we put at zl; seat cushion drawn below ledge line: simplification)
    o.append(pth([[-95-OFF,-32],[150,-32],[150,-12],[-95-OFF,-12]],'kit'))
    a=rot2([[-80,0],[105,0]],th); o.append(pth([[a[0][0],-12],[a[1][0],-12],[a[1][0],a[1][1]],[a[0][0],a[0][1]]],'kit'))
    for x in ['150','0']:
        for l in S['sil'][x]:
            o.append(pth(rot2(l,th),'chair' if x=='0' else 'chair2'))
    b=rot2([[142,296]],th)[0]
    if th>0:
        wz=min(b[1]-20, zl+c['wall']-15)
        o.append(f'<line class="stay" x1="{X(b[0]):.1f}" y1="{Y(b[1]):.1f}" x2="{X(160):.1f}" y2="{Y(wz):.1f}"/>')
    else:
        o.append(f'<line class="stay" x1="{X(b[0]):.1f}" y1="{Y(b[1]):.1f}" x2="{X(160):.1f}" y2="{Y(min(b[1],zl+c["wall"]-15)):.1f}"/>')
    o.append(f'<circle class="pin" cx="{X(b[0]):.1f}" cy="{Y(b[1]):.1f}" r="3"/>')
    o.append(f'<text x="4" y="14" font-size="12">set forward {o0:.0f} mm</text>')
    lab=f'{car} car, seat {"IN (mode A)" if mode=="A" else "OUT (mode B)"}, {th}°'
    return f'<figure><svg viewBox="0 0 {W:.0f} {Hh:.0f}" width="{W:.0f}">'+''.join(o)+f'</svg><figcaption>{lab}</figcaption></figure>'
def topv(car,mode):
    c=CARS[car]; sc2=0.55; X=lambda x:(x+c['CW']/2+20)*sc2; Y=lambda y:(y+c['cock']-110+30)*sc2
    W=(c['CW']+40)*sc2; Hh=(c['cock']+100)*sc2
    pth=lambda pts,cls:'<path class="%s" d="M%s Z"/>'%(cls,' L'.join(f'{X(p[0]):.1f},{Y(p[1]):.1f}' for p in pts))
    o=[pth([[-c['CW']/2,110-c['cock']],[c['CW']/2,110-c['cock']],[c['CW']/2,170],[-c['CW']/2,170]],'car')]
    if mode=='A': o.append(pth([[-c['W']/2,160-c['seat']],[c['W']/2,160-c['seat']],[c['W']/2,160],[-c['W']/2,160]],'seatc'))
    rw=c['CW']/2 if mode=='B' else c['W']/2-10
    for y0 in [-60,70]: o.append(pth([[-rw,y0],[rw,y0],[rw,y0+20],[-rw,y0+20]],'kit'))
    o.append(pth([[-88,-80],[88,-80],[88,105],[-88,105]],'kit'))
    for l in S['top']+t300: o.append(pth(l,'chair'))
    if mode=='B':
        for s in [-1,1]: o.append(pth([[s*rw,y] for y in [-75,105]]+[[s*(rw-8),105],[s*(rw-8),-75]],'shoe'))
    return f'<figure><svg viewBox="0 0 {W:.0f} {Hh:.0f}" width="{W:.0f}">'+''.join(o)+f'</svg><figcaption>{car} top, seat {"in" if mode=="A" else "out"}: cockpit {c["CW"]} W (EST), chair 330</figcaption></figure>'
css='''body{font:14px system-ui;margin:20px;color:#222;background:#fff}@media(prefers-color-scheme:dark){body{background:#1b1b1b;color:#ddd}}
svg{background:transparent}figure{display:inline-block;margin:6px;vertical-align:top}figcaption{font-size:12px}
.car{fill:#d8d8d8;stroke:#777}.seatc{fill:#b9c6d6;stroke:#556}.chair{fill:#cfc8b8;stroke:#7d7565;stroke-width:1}.chair2{fill:none;stroke:#7d7565;stroke-width:.8;stroke-dasharray:2 2}
.kit{fill:#7cc495;fill-opacity:.6;stroke:#2e7d4a;stroke-width:1.2;stroke-dasharray:5 3}.shoe{fill:#2e7d4a}.stay{stroke:#2e7d4a;stroke-width:4;stroke-dasharray:6 3}.pin{fill:#d0312d}
h2{margin-top:28px}.note{max-width:900px}'''
h=[f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>carmount r1 ID sketches</title><style>{css}</style></head><body>',
'<h1>Car mount + tilt r1, ID sketches: concept A "wedge + back stay"</h1>',
'<p class="note"><b>Real:</b> the chair (l62 meshes; solid = x 0 cut, dotted = x 150 arm-rest cut), rotated about its rear-bottom edge. <b>Concept (dashed green):</b> car plate, wedge, back stay. <b>ESTIMATE:</b> every car outline (grey). The car photo estimates had not arrived; S/M/L use the PROBLEM.md ranges: seat W 320/365/410, seat depth 190/280/356, back 220/265/310, cockpit length 400/480/560 and floor drop 80/100/120 are my guesses. Front is LEFT. Mode A is drawn with the car seat as a blue block under the plate (simplified: the stack sits 55 mm higher in reality).</p>']
h.append('<h2>Side, 0°: S / M / L, seat in and seat out</h2>')
for car in 'SML':
    for mode in 'AB': h.append(side(car,mode,0))
h.append('<p class=note><b>Found while drawing:</b> rotating about the rear-bottom edge pushes the back INTO the car wall below the wall top (127 mm at z 260 at 30°). So each wedge must also set the chair FORWARD by the amount printed top-left of each sketch. The 0° plate also gets longer at the front to carry it.</p><h2>The 4 tilt poses (M car, seat out). Front edge rises 0 / 35 / 68 / 100 mm; CG rises 0 / 25 / 43 / 53 mm and moves back 0 / 37 / 78 / 122 mm (computed, 5y P95 CG)</h2>')
for th in [0,10,20,30]: h.append(side('M','B',th))
h.append('<h2>30° in S and L, seat in and out</h2>')
for car in 'SL':
    for mode in 'AB': h.append(side(car,mode,30))
h.append('<h2>Top views</h2>')
for car in 'SML':
    for mode in 'AB': h.append(topv(car,mode))
h.append('<h2>Traced sections (section_svg.py)</h2>')
for k in ['side_0deg','side_30deg','top_z1']: h.append('<figure>'+open(f'../{k}.svg').read()+f'<figcaption>{k}</figcaption></figure>')
h.append('</body></html>')
open('../sketches.html','w').write('\n'.join(h)); print('ok',OFFS)
