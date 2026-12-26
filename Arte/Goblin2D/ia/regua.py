import sys
from PIL import Image, ImageDraw
def regua(f,box,z,s): 
    I=Image.open(f).convert("RGB").crop(box); I=I.resize((int(I.width*z),int(I.height*z))); d=ImageDraw.Draw(I)
    for v in range(0,1024,50):
        for h in (0,1):
            p=(v-box[h])*z
            if 0<=p<I.size[h]: d.line((p,0,p,I.height) if h==0 else (0,p,I.width,p),fill=(255,255,255) if v%100==0 else (120,255,255),width=1); d.text((p+2,2) if h==0 else (2,p+2),str(v),fill="yellow",font_size=16)
    I.save(s)
regua("a22.png",(60,40,960,980),1.7,"r_corpo.png")
regua("k/a2.png",(100,40,760,500),1.5,"r_grito.png")
