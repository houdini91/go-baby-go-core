import sys,glob,os
from PIL import Image
fs=sys.argv[2:]; out=sys.argv[1]
ims=[Image.open(f).resize((700,430)) for f in fs]
W=Image.new('RGB',(1400,430*((len(ims)+1)//2)),'white')
for i,im in enumerate(ims): W.paste(im,((i%2)*700,(i//2)*430))
W.save(out)
