"""mostra.py colunas zoom itens... -> v.png   (item: arquivo, ou nome:q,q:d,d -> novos/px_nome)"""
import sys,os
from PIL import Image
z=int(sys.argv[2]); A=[]
for a in sys.argv[3:]:
    if a.endswith(".png"): A.append(a)
    else: n,q,d=a.split(":"); A+=[f"novos/px_{n}/q{int(i):02}_d{j}.png" for i in q.split(",") for j in d.split(",")]
F=[Image.open(f).convert("RGBA") for f in A]; n=min(len(F),int(sys.argv[1])); out=[]
for i in range(0,len(F),n): l=F[i:i+n]; b=[p.getbbox() or (0,0,1,1) for p in l]; bx=(min(q[0] for q in b)-3,min(q[1] for q in b)-3,max(q[2] for q in b)+3,max(q[3] for q in b)+3); out.append([p.crop(bx) for p in l])
W=max(sum(p.width for p in l) for l in out); H=sum(l[0].height for l in out); I=Image.new("RGB",(W*z,H*z),(88,122,74)); y=0
for l in out:
    x=0
    for p in l: q=p.resize((p.width*z,p.height*z),0); I.paste(q,(x*z,y*z),q); x+=p.width
    y+=l[0].height
I.save(os.environ.get("V","v.png")); print(I.size)
