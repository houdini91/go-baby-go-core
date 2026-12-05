import math as m
d=m.radians
print("== wall shift: forward move of chair so its back clears a vertical rear wall of height h (above chair underside)")
for h in (150,220,260,310):
    row=[]
    for t in (0,10,20,30):
        # rotate about rear-bottom corner: back rear plane at 5+t from vertical
        s=h*(m.tan(d(5+t))-m.tan(d(5)))
        row.append(round(s))
    print(" h",h,"pivot rear-bottom:",row)
print("== wedge front rise over 200 footprint (+15 base):",[round(15+200*m.tan(d(t))) for t in (0,10,20,30)])
print("== bolt pattern loads, forward 1400 N at CG height zc above deck; front edge fulcrum y-90, rear row y+54.5")
for t,hw in zip((0,10,20,30),(15,50,88,130)):
    # CG in chair frame (-50,201) ; at tilt the force is horizontal in car frame; moment about front-low edge of wedge
    yc,zc=-50,201
    # chair rotated back by t about rear-bottom (y110,z0)
    c,s=m.cos(d(t)),m.sin(d(t))
    Y=110+(yc-110)*c+zc*s; Z=-(yc-110)*s+zc*c + 15  # deck base 15
    M=1400*Z/1000
    lever=(110+(54.5-110)*c)-(110+(-90-110)*c)  # rear row to front edge, horizontal
    T=M/(lever/1000)
    print(f" t{t}: CG car frame y{Y:.0f} z{Z:.0f} above deck, M {M:.0f} Nm, rear bolts tension total {T:.0f} N, per bolt {T/2:.0f} N")
print("== M6 head on chair counterbore: annulus Ø20/6.3 =",round(m.pi/4*(20**2-6.3**2)),"mm2; punch perim pi*20*16=",round(m.pi*20*16))
print("== M6 hole bearing in chair pan 6x16 =",96,"mm2 x4 =",384, "-> 1400N:",round(1400/384,1),"MPa")
print("== wedge saddle notch on 2020: 4 faces 20x12 =",4*240,"mm2 ->",round(1400/960,2),"MPa")
print("== 2020 rail bending, 2 wedge loads 212 N at x+-45, span L:")
for L in (320,410,520):
    M=212*(L/2-45); print(f"  L{L}: M {M/1000:.1f} Nm  sigma Al(W 700) {M/700:.0f} MPa  PVC20x2(W {m.pi*(20**4-16**4)/(32*20):.0f}) {M/(m.pi*(20**4-16**4)/(32*20)):.0f} MPa")
print("== rocker B: CG-centred arc R=201 to underside: underside rear (y+160 from CG) drop at 30:")
for t in (10,20,30):
    c,s=m.cos(d(t)),m.sin(d(t)); y,z=160,-201
    print(f"  t{t}: rear underside dz {(-y*s+z*c)-z:.0f}, front(-140) dz {(140*s+z*c)-z:.0f}, seat fwd shift {201*s:.0f}")
print("== rocker B pin load: CG offset e*1400 / R230: e30:",round(1400*30/230),"e55:",round(1400*55/230),"N; bearing 6x12 ->",round(1400*55/230/72,1),"MPa")
print("== tip-back at 30 (A): loaded CG vs rear support y110:")
for t in (0,10,20,30):
    c,s=m.cos(d(t)),m.sin(d(t))
    for yc,zc,lab in ((-50,201,'P95'),(5,164,'2yP5'),(63.6,132.8,'empty')):
        Y=110+(yc-110)*c+zc*s
        print(f"  t{t} {lab}: CG y {Y:.0f} (rear deck edge y110 -> {'BEHIND' if Y>110 else 'ok'})")
