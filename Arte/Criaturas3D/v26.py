import sys,subprocess,re
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import numpy as np
import video as V
from video import tx,G,MAPA,PAR,COR,ATQ,MOR,FPS,W,H
N=[("anao_g","Anão guerreiro"),("anao_gf","Anã guerreira"),("anao_m","Anão mineiro"),("anao_mf","Anã mineira"),("hum_g","Humano guerreiro"),("hum_gf","Humana guerreira"),("hum_m","Humano mineiro"),("hum_mf","Humana mineira"),("hum_a","Humano arqueiro"),("hum_af","Humana arqueira"),("hum_f","Humano mago"),("hum_ff","Humana maga"),("elfo_c","Elfo mago"),("elfo_cf","Elfa maga"),("elfo_a","Elfo assassino"),("elfo_af","Elfa assassina"),("elfo_m","Elfo mineiro"),("elfo_mf","Elfa mineira"),("gob_g","Goblin guerreiro"),("gob_gf","Goblin guerreira"),("gob_l","Goblin lanceiro"),("gob_lf","Goblin lanceira"),("gob_bm","Goblin feiticeiro"),("gob_b","Goblin feiticeira"),("gob_m","Goblin mineiro"),("gob_mf","Goblin mineira")]
CH={"harpia":.24,"fada":.24}
CH.update({m[0]:float(m[1]) for m in re.findall(r'bicho_base\("(\w+)".*?\(\d{3},\d{3},([\d.]+)\)',open("c4.py",encoding="utf8").read())})
def chao(n,h,p):
    k=.4 if p=="pj" else 1; b=(344 if n in("harpia","fada") else 312)*k; return h-(CH.get(n,.29)*b+max(0,(h-b)/2 if h-b>5 else 0))
@lru_cache(600)
def spr(n,q,d,z,p):
    s=Image.open(f"{p}/q{q:02}_d{d}.png" if n=="orc" else f"novos/{p}_{n}/q{q:02}_d{d}.png").convert("RGBA"); w,h=s.size
    a=np.asarray(s)[...,3]>0; b=s.crop(s.getbbox()) if a.any() else s; c=s.getbbox() or (0,0,w,h)
    return b.resize((b.width*z,b.height*z),0),c[0]-w/2,c[1]-chao(n,h,p),(c[2]-c[0])
def poe(I,n,q,d,x,y,z,p="px",cor=(58,84,54)):
    s,ox,oy,w=spr(n,q,d,z,p); k=.4 if p=="pj" else 1; r=(30 if n not in("aranha","formiga","lobo","golem","ogro","minotauro") else 46)*k*z
    if not(n=="fada" and q>28): V.ImageDraw.Draw(I).ellipse((x-r,y-r*.42,x+r,y+r*.42),fill=cor)
    I.paste(s,(int(x+ox*z),int(y+oy*z)),s)
def grade(f,p="px",z=1):
    def c(I,t):
        for i,(n,nome) in enumerate(N):
            l=0 if i<8 else 1 if i<18 else 2; j=i-(0,8,18)[l]; m=(8,10,8)[l]; x=W/2+(j-(m-1)/2)*(234 if m==8 else 188); y=390+l*305; q,d=f(t); poe(I,n,q,d,x,y,z,p); tx(I,x,y+24,nome,22,"mt")
    return c
@lru_cache(None)
def lanca(z):
    import os; d=os.getcwd(); os.chdir("../tresd"); sys.path.insert(0,"."); from pixel import pixel; p=Image.fromarray(pixel("w_lanca/q00_d1.png")); os.chdir(d); p=p.crop(p.getbbox()); return p.resize((p.width*z,p.height*z),0)
def voa(I,t,x,y,z):   # a lanca que sai da mao depois do golpe
    h=t-sum(V.DUR[:6])
    if 0<=h<.45: r=(40+430*h)*z; p=lanca(z); I.paste(p,(int(x+.707*r-p.width/2),int(y+.707*r*.53-(110-60*h)*z-p.height/2)),p)
# por criatura: gira/anda a esquerda, golpe frente e costas, morte
def solo(n,nome):
    def c(I,t):
        poe(I,n,COR(t),int(t/.35)%8,330,850,3); tx(I,330,930,"Correndo",34,"mt")
        poe(I,n,ATQ(t%1.5),1,960,850,3); n=="harpia" and voa(I,t%1.5,960,850,3); tx(I,960,930,"Ataque",34,"mt")
        xm=1740 if n in("anao_g","anao_m","gob_lf","gob_mf") else 1560; poe(I,n,MOR(t%1.75),1,xm,850,3); tx(I,xm,930,"Morte",34,"mt")
    return c
def mapa(I,t):
    I.paste(MAPA,(0,0)); v=260; L=[]
    for i,(n,_) in enumerate(N):
        u=t*v-i*90+150
        if u<0: continue
        # estrada: desce, contorna o centro, segue para a direita
        if u<337: d,x,y=0,960,-20+u
        elif u<337+300: k=u-337; d,x,y=1,960+.8*k,317+.7*k
        else: d,x,y=2,1200+(u-637),527
        L.append((y,x,i,n,d))
    for y,x,i,n,d in sorted(L): poe(I,n,COR(t+i*.11),d,x,y,2,"pj",(44,40,26))
NOVOS=("hum_a","hum_af","hum_g","gob_gf","gob_bm")
CENAS=[(5,grade(lambda t:(PAR(t),int(t/.6)%8)),"Aliados e goblins","Modelos 3D em pixel art, girando")]+[(6,solo(*n),n[1],"") for n in N if n[0] in NOVOS]+[(14,mapa,"No Mapa_1","Tamanho de jogo")]
def quadro(t):
    for s,f,a,b in CENAS:
        if t<s: break
        t-=s
    I=G.copy(); f(I,t); tx(I,40,24,a,60); b and tx(I,40,104,b,36); return I
TOT=int(sum(c[0] for c in CENAS)*FPS)-1
def parte(a):
    n,i0,i1=a; ff=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","21","-preset","fast","-threads","2","-pix_fmt","yuv420p",f"p26_{n}.mp4"],stdin=subprocess.PIPE); [ff.stdin.write(quadro(i/FPS).tobytes()) for i in range(i0,i1)]; ff.stdin.close(); ff.wait()
if __name__=="__main__":
    if len(sys.argv)>1:
        T=[float(x) for x in sys.argv[1:]]; I=Image.new("RGB",(1920,540*-(-len(T)//2)))
        for i,t in enumerate(T): I.paste(quadro(t).resize((960,540)),(i%2*960,i//2*540))
        I.save("v26.png")
    else:
        n=5; e=np.linspace(0,TOT,n+1).astype(int)
        with ProcessPoolExecutor(n) as x: list(x.map(parte,[(i,e[i],e[i+1]) for i in range(n)]))
        open("p26.txt","w").write("".join(f"file 'p26_{i}.mp4'\n" for i in range(n))); subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-i","p26.txt","-c","copy","-movflags","+faststart","../aliados_3d_v2.mp4"],check=True)
