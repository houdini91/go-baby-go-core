import math as m
d=m.radians
CH=[(-90,0),(110,0),(144.2,391),(124.2,391),(103,150),(-90,150)]
CARS={'SMALL':dict(W=320,h=220,dash=330),'MEDIUM':dict(W=365,h=265,dash=400),'LARGE':dict(W=410,h=310,dash=480)}
SEAT=50; RAIL=20; WB=15
def rot(p,t,piv=(110,0)):
    y,z=p[0]-piv[0],p[1]-piv[1]; c,s=m.cos(d(t)),m.sin(d(t))
    return (piv[0]+y*c+z*s, piv[1]-y*s+z*c)
def side(car,mode,t,w=330,hgt=300):
    C=CARS[car]; base=(SEAT if mode=='A' else 0)+RAIL+WB  # chair underside rest above seat base
    hrel=max(C['h']-base,0)
    shift=hrel*(m.tan(d(5+t))-m.tan(d(5)))+ (5 if t else 0)
    # car frame: Y forward-negative as chair; wall rear face at y=110 (+ rear plane at underside)
    def P(p): # chair->car: rotate about rear-bottom corner + rise of wedge (handled by rotation) then shift fwd and lift by base
        q=rot(p,t); return (q[0]-shift, q[1]+base)
    sc=0.55; ox=w*0.55; oz=hgt-25
    X=lambda y:ox-(y-0)*sc  # forward to the left? make forward = left: screen x = ox + y*sc (rear to right)
    X=lambda y:ox+y*sc*0.9-40
    Z=lambda z:oz-z*sc
    s=[]
    # car: floor, seat base, wall, dash
    wy=110+0.0875*0  # wall face
    s.append(f'<path d="M{X(110)} {Z(-60)} L{X(110)} {Z(C["h"])} L{X(160)} {Z(C["h"])} L{X(160)} {Z(-60)}" fill="#ccc" stroke="#555"/>')
    s.append(f'<line x1="{X(-C["dash"]+110)}" y1="{Z(0)}" x2="{X(110)}" y2="{Z(0)}" stroke="#555" stroke-width="2"/>')
    s.append(f'<line x1="{X(-C["dash"]+110)}" y1="{Z(0)}" x2="{X(-C["dash"]+110)}" y2="{Z(260)}" stroke="#999" stroke-dasharray="2 3"/>')
    s.append(f'<text x="{X(-C["dash"]+110)+2}" y="{Z(250)}" font-size="9" fill="#777">dash (ESTIMATE)</text>')
    if mode=='A':
        s.append(f'<rect x="{X(-200)}" y="{Z(SEAT)}" width="{(310)*sc*0.9}" height="{SEAT*sc}" fill="#e8d9b5" stroke="#a88"/>')
        s.append(f'<text x="{X(-195)}" y="{Z(SEAT/2)}" font-size="9">car seat (kept)</text>')
    # rails (2020) across X, at chair y positions of wedge notches
    b0=(SEAT if mode=='A' else 0)
    for ry in (-60,60):
        yy=rot((ry,0),t)[0]-shift
        s.append(f'<rect x="{X(yy)-10*sc*0.9}" y="{Z(b0+RAIL)}" width="{20*sc*0.9}" height="{RAIL*sc}" fill="#9ab" stroke="#246" stroke-dasharray="3 2"/>')
    # wedge (concept) : polygon between deck and chair underside
    a=P((-90,0)); b=P((110,0))
    wp=[(a[0],b0+RAIL),(b[0],b0+RAIL),(b[0],b[1]),(a[0],a[1])]
    s.append('<path d="'+' '.join(('M' if i==0 else 'L')+f'{X(p[0])} {Z(p[1])}' for i,p in enumerate(wp))+'Z" fill="#fde8c8" stroke="#c60" stroke-dasharray="4 3"/>')
    # chair
    s.append('<path d="'+' '.join(('M' if i==0 else 'L')+f'{X(P(p)[0])} {Z(P(p)[1])}' for i,p in enumerate(CH))+'Z" fill="#dfe9f5" stroke="#1a4d8f" stroke-width="1.5"/>')
    # back link from M5 row z296 rear plane to rim clamp
    r=P((110+0.0875*296,296)); rim=(110,C['h'])
    s.append(f'<line x1="{X(r[0])}" y1="{Z(r[1])}" x2="{X(rim[0])}" y2="{Z(rim[1])}" stroke="#c60" stroke-width="3" stroke-dasharray="5 3"/>')
    s.append(f'<rect x="{X(105)}" y="{Z(C["h"]+8)}" width="{60*sc*0.9}" height="{22*sc}" fill="none" stroke="#c60" stroke-dasharray="3 2"/>')
    s.append(f'<text x="4" y="12" font-size="11" font-weight="bold">{car} car, mode {mode}, tilt {t}&deg;</text>')
    s.append(f'<text x="4" y="25" font-size="9" fill="#555">wall {C["h"]} above seat base; chair fwd shift {shift:.0f} mm</text>')
    return f'<svg width="{w}" height="{hgt}" viewBox="0 0 {w} {hgt}" xmlns="http://www.w3.org/2000/svg" style="background:#fff;border:1px solid #ddd">'+''.join(s)+'</svg>'
def top(car,mode,w=330,hgt=260):
    C=CARS[car]; sc=0.5; cx=w/2; cy=hgt/2+10
    X=lambda x:cx+x*sc; Y=lambda y:cy+y*sc*0.9-30
    s=[f'<rect x="{X(-C["W"]/2)}" y="{Y(-200)}" width="{C["W"]*sc}" height="{310*sc*0.9}" fill="#f4f4f4" stroke="#555"/>',
       f'<text x="{X(-C["W"]/2)+2}" y="{Y(-200)+10}" font-size="9" fill="#555">seat bay {C["W"]} W ({"seat in" if mode=="A" else "ledge"})</text>']
    for ry in (-60,60):
        s.append(f'<rect x="{X(-C["W"]/2)}" y="{Y(ry)-10*sc*0.9}" width="{C["W"]*sc}" height="{20*sc*0.9}" fill="#9ab" stroke="#246" stroke-dasharray="3 2"/>')
        for sx in (-1,1):
            s.append(f'<rect x="{X(sx*C["W"]/2-(18 if sx>0 else 0))}" y="{Y(ry)-20*sc}" width="{18*sc}" height="{40*sc}" fill="#c60" opacity=".6"/>')
    fp=[(-164.8,-90),(164.8,-90),(152,60),(80,110),(-80,110),(-152,60)]
    s.append('<path d="'+' '.join(('M' if i==0 else 'L')+f'{X(x)} {Y(y)}' for i,(x,y) in enumerate(fp))+'Z" fill="#dfe9f5" fill-opacity=".6" stroke="#1a4d8f"/>')
    for x in (-45,45):
        s.append(f'<rect x="{X(x)-7*sc}" y="{Y(-95)}" width="{14*sc}" height="{210*sc*0.9}" fill="#fde8c8" stroke="#c60" stroke-dasharray="4 3"/>')
        for y in (-33.4,54.5): s.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="3" fill="#1a4d8f"/>')
    s.append(f'<rect x="{X(-50)}" y="{Y(112)}" width="{100*sc}" height="{14*sc}" fill="#c60" opacity=".6"/>')
    s.append(f'<text x="4" y="12" font-size="11" font-weight="bold">TOP: {car}, mode {mode}</text>')
    s.append(f'<text x="4" y="{hgt-6}" font-size="9" fill="#555">orange = end feet / rim clamp (concept); blue bars = 2020 rails</text>')
    return f'<svg width="{w}" height="{hgt}" viewBox="0 0 {w} {hgt}" xmlns="http://www.w3.org/2000/svg" style="background:#fff;border:1px solid #ddd">'+''.join(s)+'</svg>'
H=['<!DOCTYPE html><html><head><meta charset="utf-8"><title>carmount r1 mech sketches</title><style>body{font-family:sans-serif;margin:16px;color:#222}.row{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:14px}h2{font-size:15px;margin:18px 0 6px}p{font-size:13px;max-width:900px}</style></head><body>',
 '<h1 style="font-size:18px">Car mount r1, MECH concept A: rail deck + tilt wedge pairs + rim back link</h1>',
 '<p>Side views: car front is to the LEFT, the car rear wall (grey) to the right. Solid blue = the chair outline from the measured numbers in chair_facts.md (underside, back planes, arm-rest top z 150, top z 391); it is NOT a traced CAD section. Dashed orange/blue = concept parts (wedge pair, 2020 rails, rim clamp + back link). Car sizes are ESTIMATES from the PROBLEM.md envelope: wall height above seat base 220 / 265 / 310, seat width 320 / 365 / 410, seat-back-to-dash 330 / 400 / 480 (dash distance is a guess; no cockpit data published). Car seat thickness in mode A taken as 50 (ESTIMATE). Tilt is about the chair rear-bottom edge; the "forward shift" is how far the chair must sit forward so its back clears the rear wall.</p>']
for mode in ('A','B'):
    H.append(f'<h2>Mode {mode}: {"on the original car seat" if mode=="A" else "seat removed, rails on the ledge / side walls"} (0&deg; and 30&deg;)</h2><div class="row">')
    for car in CARS: H.append(side(car,mode,0))
    H.append('</div><div class="row">')
    for car in CARS: H.append(side(car,mode,30))
    H.append('</div><div class="row">')
    for car in CARS: H.append(top(car,mode))
    H.append('</div>')
H.append('<h2>The 4 tilt poses (MEDIUM car, mode B): one wedge pair per angle</h2><div class="row">')
for t in (0,10,20,30): H.append(side('MEDIUM','B',t,w=300,hgt=290))
H.append('</div><p>Every pose: the chair is bolted down through its own 4 x M6 bike-chair holes into the wedge pair, the wedge pair straddles the two 2020 rails (forward/back load goes plastic-on-rail), and the back link ties the chair M5 row at z 296 to a clamp on the rear-wall rim. Back braced at all 4 angles.</p></body></html>')
open('../sketches.html','w').write(''.join(H)); print('ok')
