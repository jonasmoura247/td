"""os 3 visuais do Pirata lado a lado: gira parado, anda, ataca e morre"""
import subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H=1920,1080; F="C:/Users/Jonas/Desktop/Projetos/Jogos/TD/td-visual-novo/TD/Assets/Resources/Hud/Fonte/Jersey10.ttf"; f1,f2,f3=(ImageFont.truetype(F,t) for t in(58,84,46))
C=[("pirata","Sem itens","Lança e bandana"),("pir_ef","Itens 1","Espada do Capitão + Elmo de Ferro"),("pir_mo","Itens 2","Machado de Lenha + Máscara de Osso")]
q_=lambda n,q,d:Image.open(f"novos/{'j6' if n=='pirata' else 'px'}_{n}/q{q:02}_d{d}.png").convert("RGBA")
def t(d,x,y,s,f): d.text((x,y),s,font=f,fill="white",stroke_width=5,stroke_fill=(24,30,24),anchor="mm")
r=np.random.default_rng(1).normal(0,1,(H//4,W//4,1)); bg=Image.fromarray(np.clip(np.array([86,118,74])+np.where(abs(r)>1.9,r*6,0),0,255).astype("uint8")).resize((W,H),0).convert("RGBA"); d=ImageDraw.Draw(bg)
B=[q_(n,0,1).getbbox() for n,_,_ in C]; X=[320,930,1540]; Y=800; z=6; print(B,z)
for x,(n,a,b) in zip(X,C): d.ellipse((x-150,Y-30,x+150,Y+34),fill=(62,86,54)); t(d,x,Y+110,a,f1); t(d,x,Y+165,b,f3)
def quadro(q,dr,tit):
    o=bg.copy(); t(ImageDraw.Draw(o),960,80,tit,f2)
    for x,(n,_,_),b in zip(X,C,B):
        g=q_(n,q,dr); g=g.resize((g.width*z,g.height*z),0); px,py=int(x-(b[0]+b[2])/2*z),Y-b[3]*z; o.alpha_composite(g.crop((max(0,-px),max(0,-py),g.width,g.height)),(max(0,px),max(0,py)))
    return o.convert("RGB")
S=[(q,dr,"Parado") for dr in(1,2,3,4,5,6,7,0) for q in range(0,6,2)]+[(6+k%8,dr,"Andando") for dr in(1,3,5,7) for k in range(12)]+[(q,dr,"Atacando") for dr in(1,7,3) for q in[*range(14,24)]*2]+[(min(q,35),1,"Morrendo") for q in range(24,45)]
p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","10","-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","17","-r","30","pirata_itens.mp4"],stdin=subprocess.PIPE)
for s in S: p.stdin.write(quadro(*s).tobytes())
p.stdin.close(); p.wait(); I=Image.new("RGB",(1920,1080*2)); I.paste(quadro(2,1,"Pirata com os 4 itens"),(0,0)); I.paste(quadro(19,1,"Atacando"),(0,1080)); I.save("pirata_itens.png")
