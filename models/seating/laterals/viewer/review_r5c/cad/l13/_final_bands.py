import sys; sys.argv=['x','/tmp/claude-1000/-home-mikey-mikey/361a8116-886a-46f6-82ed-6fdd40aedccb/scratchpad/stl_70b4']
__file__='l13/bands13.py'
exec(open('l13/_backsearch.py').read().split("SKIP[:] = []")[0].split("__file__='l13/bands13.py'")[1])
SKIP[:] = []
BANDS['back'] = (2.0, 6.0)
FACES = {('throat', -1): 2.396, ('throat', 1): 19.641, ('back', -1): 3.35, ('back', 1): 18.60}
U = C; tot = 0
for (nm, sd), cf in FACES.items():
    b = band(sd, nm, cf) - KP[sd]; bg = band(sd, nm, cf, BAND) - KP[sd]
    add = (b - C).volume(); tot += add
    print(f"{nm} {sd:+d}: face d' {cf}, adds {add:.1f} mm3, seated x wing {(b ^ W).volume():.4f}, grown {BAND} swept x wing {sweep(bg)}")
    U = U + b
print('carrier+bands swept x wing (as built, no growth):', sweep(U), 'added', round(tot, 1))
to_tm(U).export('l13/carrier_bands_0.15.stl')
