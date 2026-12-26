"""Video das folhas exatamente como o jogo le: 6 criaturas por tela, na ordem parado, correr, atacar, correr de costas, cair."""
import json, subprocess, sys
from PIL import Image, ImageDraw
N="Orc Minotauro Golem Ogro Esqueleto Zumbi Tigre Rato Espantalho Amazona Pirata ChefeGoblin Lobo Aranha Formiga Harpia Fada Goblin".split()
R={"ChefeGoblin":"Chefe Goblin"}; FPS=30; W,H=1920,1080
ff=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","17","-pix_fmt","yuv420p","-movflags","+faststart","vitrine.mp4"],stdin=subprocess.PIPE)
def le(n):
    p="../goblin_ia/saida" if n=="Goblin" else "saida"; return json.load(open(f"{p}/{n}Isometrico.json")),Image.open(f"{p}/{n}Isometrico.png").convert("RGBA")
for g in range(0,len(N),6):
    D=[le(n) for n in N[g:g+6]]; cache={}
    for f in range(int(10*FPS)):
        t=f/FPS; I=Image.new("RGB",(W,H),(66,104,60)); d=ImageDraw.Draw(I)
        for i,(j,a) in enumerate(D):
            A=j["acoes"]; k,u,dr=(0,t,0) if t<1.4 else (1,t-1.4,0) if t<3.4 else (2,(t-3.4)%1.2,0) if t<5.8 else (1,t-5.8,2) if t<7.6 else (3,t-7.6,0)
            q=int(u/A[k]["tempo"]); q=q%A[k]["quantidade"] if k in(0,1) else min(q,A[k]["quantidade"]-1); s=j["sprites"][dr*j["quadrosPorDirecao"]+A[k]["inicio"]+q]; key=(i,s["nome"])
            if key not in cache: cache[key]=a.crop((s["x"],s["y"],s["x"]+s["w"],s["y"]+s["h"])).resize((s["w"]*3,s["h"]*3),0)
            m=cache[key]; cx,cy=i%3*640+300,i//3*540+470; d.ellipse((cx-90,cy-22,cx+90,cy+22),fill=(50,82,50)); I.paste(m,(int(cx-s["pivoX"]*3),int(cy-s["pivoY"]*3)),m); d.text((i%3*640+20,i//3*540+16),R.get(N[g+i],N[g+i]),fill="white",font_size=30)
        ff.stdin.write(I.tobytes())
ff.stdin.close(); ff.wait()
