import sys,glob
from PIL import Image
# somb.py saida alturaLinha nome...
L=[]
for n in sys.argv[3:]:
    I=[Image.open(f).convert("RGBA") for f in sorted(glob.glob(f"novos/px_{n}/q*_d1.png"))]; I=[i.crop(i.getbbox()) if i.getbbox() else i for i in I]; z=2; I=[i.resize((i.width*z,i.height*z),0) for i in I]
    o=Image.new("RGB",(sum(i.width+12 for i in I),max(i.height for i in I)+12),(96,84,84)); x=0
    for i in I: o.paste(i,(x,o.height-i.height-6),i); x+=i.width+12
    L.append(o)
W=max(o.width for o in L); o=Image.new("RGB",(W,sum(i.height for i in L)),(96,84,84)); y=0
for i in L: o.paste(i,(0,y)); y+=i.height
k=float(sys.argv[2]); o.resize((int(o.width*k),int(o.height*k))).save(sys.argv[1]); print(o.size)
