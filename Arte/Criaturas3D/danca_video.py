import subprocess,sys,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H=1920,1080; F="C:/Users/Jonas/Desktop/Projetos/Jogos/TD/td-visual-novo/TD/Assets/Resources/Hud/Fonte/Jersey10.ttf"; f1,f2=ImageFont.truetype(F,40),ImageFont.truetype(F,72)
C=[("hum_g","Guerreiro"),("hum_a","Arqueiro"),("hum_f","Feiticeiro humano"),("gob_g","Goblin"),("gob_l","Goblin lanceiro"),("gob_bm","Goblin feiticeiro"),("pir_ef","Pirata"),("elfo_a","Elfo assassino"),("elfo_c","Elfo mago"),("anao_g","Anão guerreiro"),("anao_b","Anão bucaneiro"),("anao_f","Anão mago"),("hum_mc","Mineiro"),("hum_w","Lenhador"),("elfo_xc","Mineiro elfo")]
def t(d,x,y,s,f): d.text((x,y),s,font=f,fill="white",stroke_width=4,stroke_fill=(24,30,24),anchor="mm")
r=np.random.default_rng(1).normal(0,1,(H//4,W//4,1)); bg=Image.fromarray(np.clip(np.array([86,118,74])+np.where(abs(r)>1.9,r*6,0),0,255).astype("uint8")).resize((W,H),0).convert("RGBA"); d=ImageDraw.Draw(bg); t(d,960,36,"Comemoração da vitória",f2)
P=[]
for i,(n,nm) in enumerate(C):
    x,y=int(1920*(i%5+.5)/5),372+(i//5)*325; Q=[Image.open(f"novos/px_{n}_z/q{q:02}_d0.png").convert("RGBA") for q in range(12)]; import json; w,h,c=json.load(open(f"novos/t_{n}_z/tela.json")); z=2; pe=Q[0].height-h*c*4/6; pe=max(q.getbbox()[3] for q in Q) if not 0<pe<Q[0].height else pe
    d.ellipse((x-70,y-14,x+70,y+18),fill=(62,86,54)); t(d,x,y+38,nm,f1); P.append(([q.resize((int(q.width*z),int(q.height*z)),0) for q in Q],int(x-Q[0].width*z/2),int(y-max(q.getbbox()[3] for q in Q)*z)))
p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","10","-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","17","-r","30","dancas.mp4"],stdin=subprocess.PIPE)
for k in range(12*10):
    o=bg.copy()
    for Q,x,y in P: g=Q[k%12]; o.alpha_composite(g.crop((max(0,-x),max(0,-y),g.width,g.height)),(max(0,x),max(0,y)))
    p.stdin.write(o.convert("RGB").tobytes())
    if k==2: o.convert("RGB").save("dancas.png")
p.stdin.close(); p.wait()
