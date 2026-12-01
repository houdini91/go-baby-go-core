# lane 40: the flush skin's d' over the collar top / bottom (port of Q/QS/skinD from gbg_sidepad_r5c.fs)
import math
P0=[131.3,80.7]; AXH=[0.79577626,0.60559074]; TH=[-0.6083053,0.79370313]; D_SHIFT=2.0
Z0=227.8; SHEAR=[0.8/32.9,2.7/32.9]; ZREF=244.25; LD=0.0565; LT=0.069; ZC=227.0
SKIN_X=161.4; PATCH_D=19.5; SKIN_R=8.0
def Q(d,t,z):
    dd=d+D_SHIFT; return [P0[0]+dd*AXH[0]+t*TH[0]+(ZREF-Z0)*SHEAR[0], P0[1]+dd*AXH[1]+t*TH[1]+(ZREF-Z0)*SHEAR[1], z]
def QS(d,t,z): return Q(d+LD*(z-ZC), t+LT*(z-ZC), z)
def dx(t,z):
    x0=QS(0,t,z)[0]; xd=QS(1,t,z)[0]-x0; return (SKIN_X-x0)/xd
def skinD(t,z):
    x0=QS(0,t,z)[0]; xd=QS(1,t,z)[0]-x0; xt=QS(0,t+1,z)[0]-x0
    d=(SKIN_X-x0)/xd; m=-xt/xd; tc=t+(PATCH_D-d)/m; A=math.atan(m); sb=SKIN_R*math.tan(A/2)
    if t>=tc+sb: return PATCH_D
    if t<=tc+sb-SKIN_R*math.sin(A): return min(PATCH_D,d)
    u=t-(tc+sb); return PATCH_D-SKIN_R+math.sqrt(SKIN_R**2-u*u)
if __name__=='__main__':
    for z in (205,244,258,280,298,302,305):
        # crease t' (x plane meets PATCH_D)
        x0=QS(0,0,z)[0]; xd=QS(1,0,z)[0]-x0; xt=QS(0,1,z)[0]-x0; m=-xt/xd
        tcr=(PATCH_D-dx(0,z))/m
        print(f"z {z}: crease t' {tcr:.2f}  slope {m:.3f} ({math.degrees(math.atan(m)):.1f} deg)  skinD:",
              " ".join(f"{t}:{skinD(t,z):.2f}" for t in (-28,-26,-24,-22.2,-21,-20,-19.3,-18)))
