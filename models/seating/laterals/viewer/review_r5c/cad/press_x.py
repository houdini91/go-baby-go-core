import math,sys
k=1.18; FREE=16.0
def press(mu, Lc, Lr, lift, a2=45.0, a1=45.0, g=1.0, ret=True):
    a=math.radians(a2); b=math.radians(a1)
    Fs=k*(FREE-Lc+lift); Fr=2*k*(FREE-Lr) if ret else 0.0
    # catch: N2 (cos a - mu sin a - mu(sin a + mu cos a)) = Fs + 2 mu Fr
    N2=(Fs+2*mu*Fr)/(math.cos(a)-mu*math.sin(a)-mu*(math.sin(a)+mu*math.cos(a)))
    Rt=N2*(math.sin(a)+mu*math.cos(a)); Rz=N2*(math.cos(a)-mu*math.sin(a))
    # rod: N1 [(cos b - mu sin b) - mu (sin b + mu cos b)] = Rt + mu Rz
    N1=(Rt+mu*Rz)/((math.cos(b)-mu*math.sin(b))-mu*(math.sin(b)+mu*math.cos(b)))
    Pt=N1*(math.cos(b)-mu*math.sin(b)); Pd=N1*(math.sin(b)+mu*math.cos(b))
    return Pd+g*mu*Pt, Fs, Fr
if __name__=='__main__':
    for lab,Lc,Lr in (('as built  Lc14.5 Lr12.5',14.5,12.5),('Lc 14.7',14.7,12.5)):
        for mu in (0.15,0.2,0.3):
            F,Fs,Fr=press(mu,Lc,Lr,3.08); F0=press(mu,Lc,Lr,0)[0]
            print(f"{lab} mu {mu}: start {F0:5.1f} N  full lift {F:5.1f} N  (catch spring {Fs:.2f} N, return {Fr:.2f} N)  g=2.46: {press(mu,Lc,Lr,3.08,g=2.46)[0]:.1f}  no-ret {press(mu,Lc,Lr,3.08,ret=False)[0]:.1f}")
