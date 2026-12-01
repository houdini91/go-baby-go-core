import numpy as np
P0=[131.3,80.7]; AXH=[0.79577626,0.60559074]; TH=[-0.6083053,0.79370313]; D_SHIFT=2.0
Z0=227.8; SHEAR=[0.8/32.9,2.7/32.9]; ZREF=244.25; LD=0.0565; LT=0.069; ZC=227.0
def Q(d,t,z):
    dd=d+D_SHIFT; return np.array([P0[0]+dd*AXH[0]+t*TH[0]+(ZREF-Z0)*SHEAR[0], P0[1]+dd*AXH[1]+t*TH[1]+(ZREF-Z0)*SHEAR[1], z])
def QS(d,t,z): return Q(d+LD*(z-ZC), t+LT*(z-ZC), z)
def brentq(f,a,b):
    for _ in range(80):
        m=(a+b)/2
        if f(a)*f(m)<=0: b=m
        else: a=m
    return (a+b)/2
for z in [205,210,218.5,255,291.5,300,304]:
    tc=brentq(lambda t: QS(19.5,t,z)[0]-161.4,-40,0)
    rear=-20.02+0.023*19.5+0.0005*z
    print(z,'crease t',round(tc,2),'rear',round(rear,2),'x at rear d19.5',round(QS(19.5,rear,z)[0],2))
# collar outer at d'19.5: corner r10 centre d14
import math
print('collar top at d19.5', 294.5+math.sqrt(100-5.5**2), 'bottom',215.5-math.sqrt(100-5.5**2))
