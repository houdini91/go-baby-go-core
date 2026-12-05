# item 9 proof: new channel floor (CH_SKIN 1.2) vs the MEASURED plug inner face (stl_l51, inner.py) and the pressed bolt underside
import numpy as np
XD0,XCLR,CHF,STROKE=2.5,0.35,3.7,8.9; B=[-2.0,8.8,12.9,27.85]
inner={-5:2.5,-4:2.5,-3:2.5,-2.5:2.5,-2:2.5,-1.5:2.79,-1:2.85,-0.5:2.90,0:2.96,1:3.07,2:3.18,3:3.29,4:3.40,5:3.51,6:3.62,7:3.73,8:3.84,8.5:3.90}
for sk in [1.0,1.2,1.25]:
  fl=lambda t: max(CHF, XD0+XCLR+0.11*(t+1)+sk)
  chT=lambda d:(d-sk-XD0-XCLR)/0.11-1
  bRise=chT(B[2]-STROKE-0.2)
  if sk==1.0: und=lambda t: B[2] if t<=bRise else B[2]+(t-bRise)/(B[1]-bRise)*(fl(B[1])+STROKE+0.2-B[2])
  else:
    f0=max(B[2],fl(B[0])+STROKE+0.2); und=lambda t: f0+(t-B[0])/(B[1]-B[0])*(fl(B[1])+STROKE+0.2-f0)
  sk_min=min(fl(t)-v for t,v in inner.items())
  gap=min(und(t)-STROKE-fl(t) for t in np.arange(B[0],B[1]+1e-9,0.1))
  print(f"CH_SKIN {sk}: skin min over measured inner face {sk_min:.2f}; pressed bolt underside - floor min {gap:.3f} (rule >= 0.2 - 1e-3); bRise {bRise:.2f}; front-bottom d' {und(B[0]):.2f}")
