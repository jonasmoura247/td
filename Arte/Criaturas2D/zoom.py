import sys
from PIL import Image
from folha import cria,pose
# zoom.py saida nome:acao:t:costas ...
I=Image.new("RGB",(1920,960),(70,110,62))
for i,x in enumerate(sys.argv[2:]):
    n,a,t,c=x.split(":"); b=cria(n); q=Image.fromarray(b.quadro(pose(n,a,float(t)),c=="1")); q=q.crop((b.PW//2-80,b.PH-170,b.PW//2+80,b.PH-10)).resize((480,480),0); I.paste(q,(i%4*480,i//4*480),q)
I.save(sys.argv[1])
