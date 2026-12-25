"""Cena de batalha 640x360 (x3 no video). cena.py foto t...  |  cena.py"""
import sys, math, random, subprocess, os, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont
import corpo as c
from anima import pose, DUR
from folha_anim import quadro
W,H,FPS,CHAO=640,360,60,306; S=math.sin; FO="../../Isometrico/hud/fonte/"
FONTE=next((FO+f for f in sorted(os.listdir(FO)) if f.lower().endswith((".ttf",".otf"))),"C:/Windows/Fonts/consolab.ttf") if os.path.isdir(FO) else "C:/Windows/Fonts/consolab.ttf"
def fundo():
    I=Image.open("k/f2.png").convert("RGB").crop((0,6,1344,762)).resize((W,H),Image.Resampling.BOX).quantize(110,method=Image.Quantize.MEDIANCUT,dither=0).convert("RGB"); return np.asarray(I).astype(float)
def alvo():
    b=c.abre("k/alvo.png"); s=c.solido(b); l=np.where(s.sum(1)>8)[0]; x=np.where(s.sum(0)>8)[0]; b,s=b[l[0]:l[-1]+1,x[0]:x[-1]+1],s[l[0]:l[-1]+1,x[0]:x[-1]+1]; k=b.shape[0]/138; o=np.zeros((138,int(b.shape[1]/k),4),"uint8")
    q=Image.fromarray(np.where(s[...,None],b,20).astype("uint8")).quantize(30,dither=0); pal=np.array(q.getpalette()[:90]).reshape(-1,3); ix=np.asarray(q)
    for j in range(o.shape[0]):
        for i in range(o.shape[1]):
            z=np.s_[int(j*k):int((j+1)*k),int(i*k):int((i+1)*k)]
            if s[z].mean()>=.5: o[j,i]=(*pal[np.bincount(ix[z][s[z]],minlength=30).argmax()],255)
    return o
F,AL=fundo(),alvo(); YY,XX=np.mgrid[0:H,0:W]; AX=478
BX=lambda a,b,r: np.clip(1-np.hypot(XX-a,(YY-b)*1.3)/r,0,1)
TOC=np.floor(BX(57,245,250)*6+((XX+YY)%2)*.5)/6; LUA=np.floor(BX(430,60,150)*5+((XX+YY)%2)*.5)/5
# roteiro: (acao, inicio, fim, x0, x1, lado)
Rt=[]; t=0
def add(n,d,x0,x1=None,l=1):
    global t; Rt.append((n,t,t+d,x0,x0 if x1 is None else x1,l)); t+=d
A,B=170,322
add("parado",.5,-90); add("correr",1.36,-90,A); add("parado",2.0,A); add("correr",.8,A,B); add("atacar",1.35,B); add("parado",.5,B); add("atacar",1.35,B); add("correr",.85,B,A,-1); add("parado",1.6,A); add("dano",.55,A); add("parado",.7,A); add("morrer",3.2,A); CORTE=t
SHOW=[("parado","PARADO"),("correr","CORRENDO"),("atacar","ATACANDO"),("dano","LEVANDO DANO"),("morrer","MORRENDO")]
for n,_ in SHOW: add("show_"+n,2.6 if n!="morrer" else 3.0,320)
FIM=t
IMPS=[a+.52*(b-a) for n,a,b,*_ in Rt if n=="atacar"]; DANOS=[a for n,a,*_ in Rt if n in("dano","morrer")]
def passo(T,n,a,b):                                         # animacao em 20 quadros/s; movimento em 60
    u=math.floor((T-a)*20+1e-6)/20
    if n in("parado","correr"): return pose(n,(u/DUR[n])%1)
    if n=="morrer": return pose(n,min(u/DUR[n],1))
    return pose(n,min(u/(b-a),1))
def cola(I,a,x,y,brilho=0):
    h,w=a.shape[:2]; x,y=int(round(x)),int(round(y)); x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    if x0>=x1 or y0>=y1: return
    s=a[y0-y:y1-y,x0-x:x1-x]; m=s[...,3]>0; v=s[...,:3].astype(float)
    if brilho: v=v+(255-v)*brilho
    I[y0:y1,x0:x1][m]=v[m]
def sombra(I,x,rx,f=.45,ry=7,y=CHAO+1):
    m=((XX-x)/max(rx,1))**2+((YY-y)/ry)**2<1; I[m]*=1-f; I[m]+=np.array([10,8,30])*f*.6
def rastro(I,x,y,r,a0,a1,w):
    for k,cor in ((1,(226,84,50)),(.7,(255,196,92)),(.38,(255,252,232))):
        g=np.radians(np.linspace(a0,a1,36)); u=np.linspace(0,1,36); e=[(x+r*math.cos(q),y+r*.92*math.sin(q)) for q in g]; d=[(x+(r-w*k*S(math.pi*v**1.5))*math.cos(q),y+(r-w*k*S(math.pi*v**1.5))*.92*math.sin(q)) for q,v in zip(g,u)]
        m=Image.new("1",(W,H)); ImageDraw.Draw(m).polygon(e+d[::-1],fill=1); I[np.array(m)]=cor
def texto(I,s,x,y,tam,cor,esc=(24,14,30)):
    m=Image.new("1",(W,H)); ImageDraw.Draw(m).text((x,y),s,font=ImageFont.truetype(FONTE,tam),fill=1,anchor="mm"); m=np.array(m); b=np.zeros_like(m)
    for dy in(-1,0,1):
        for dx in(-1,0,1): b|=np.roll(m,(dy,dx),(0,1))
    I[b]=esc; I[m]=cor
def quad(f):
    T=f/FPS; n,a,b,x0,x1,l=next((r for r in Rt if r[1]<=T<r[2]),Rt[-1]); show=n.startswith("show_")
    I=F*(1+np.array([.34,.17,.02])*(TOC*(.75+.25*round(S(T*9)+S(T*14.3))/2))[...,None]+np.array([.02,.08,.12])*(LUA*(.6+.4*S(T*.8)))[...,None])
    for i in range(16):                                     # vaga-lumes
        r=random.Random(i); x=(r.random()*W+T*r.uniform(-9,9)+9*S(T*r.uniform(.5,1.2)+i))%W; y=r.uniform(130,320)+8*S(T*r.uniform(.7,1.5)+i*2); br=S(T*r.uniform(1.5,3)+i)
        if br>0: I[int(y)%H,int(x)%W]=(226,255,150) if br>.5 else (120,190,110)
    tr=[0,0]
    if show:
        n=n[5:]; d=DUR[n]; k=(T-a)%(d+(0 if n in("parado","correr") else .35 if n!="morrer" else 1.2)); p=pose(n,(math.floor(k*20)/20/d)%1 if n in("parado","correr") else min(math.floor(k*20)/20/d,1)); X=320-(26 if n=="atacar" else 0); I=I*.62; fl=k if n=="atacar" else 9; imp=.52*d
    else:
        p=passo(T,n,a,b); u=(T-a)/(b-a); X=x0+(x1-x0)*u
        for ti in IMPS:
            if 0<=T-ti<.22: q=(1-(T-ti)/.22)*4; tr=[round(q*S(T*95)),round(q*S(T*77))]
        ati=min((T-ti for ti in IMPS if T>=ti),default=9); gira=9*math.exp(-ati*4.5)*S(ati*22) if ati<1.2 else 0
        sombra(I,AX,40); o=AL
        if gira:
            h_=o.shape[0]; o=np.zeros((h_,o.shape[1]+40,4),"uint8")
            for j in range(h_): s=int(round(20+gira*((h_-j)/h_)**1.5)); o[j,s:s+AL.shape[1]]=AL[j]
        cola(I,o,AX-o.shape[1]//2,CHAO+4-o.shape[0],.85 if ati<.07 else 0); fl,imp=(T-a,.52*(b-a)) if n=="atacar" else (9,0)
    q=quadro(p)
    if l<0: q=q[:,::-1]
    px,py=X+p.get("x",0)/c.K*l,CHAO+p.get("y",0)/c.K; sombra(I,px,(46 if not p.get("caido") else 62)*(1+p.get("y",0)/c.K/90))
    dor=min((T-z for z in DANOS if T>=z),default=9) if not show else 9
    if show and n in("dano","morrer"): dor=k
    cola(I,q,px-c.PW/2,py-(c.PH-20),.9 if dor<.06 else .45 if dor<.11 else 0)
    g=fl-imp
    if -.045<=g<.13: z=np.clip((g+.045)/.175,0,1); rastro(I,px+22,py-66,86,-100+110*z**1.4,-20+82*min(1,z*2.2),26*(1-z*.75))
    if not show:
        for i,ti in enumerate(IMPS):                        # faiscas, palha e numero
            e=T-ti
            if 0<=e<.09:
                for k in range(8):
                    r_=k*math.pi/4+.3; 
                    for s in range(5,26 if k%2 else 38): I[int(CHAO-70+s*S(r_)*.8)%H,int(AX-24+s*math.cos(r_))%W]=(255,250,220)
            if 0<=e<1:
                for k in range(22):
                    r=random.Random(k+i*99); x=AX-22+r.uniform(-40,110)*e; y=CHAO-70+r.uniform(-150,20)*e+240*e*e
                    if y<CHAO+4: I[int(y)%H,int(x)%W:int(x)%W+(2 if k%2 else 1)]=(236,196,110) if k%3 else (255,240,190)
            if 0<=e<.95 and (e<.75 or int(e*20)%2): texto(I,("27","34")[i],AX+4,CHAO-128-26*(1-(1-min(e/.4,1))**3),30 if e>.08 else 36,(255,240,150))
        for i,z in enumerate(DANOS):
            e=T-z
            if -.32<=e<0:                                   # dardo de magia que vem de fora
                x=W+10+(px+18-W-10)*(1+e/.32); y=CHAO-82
                for s in range(26): 
                    yy=int(y+S(s*.7+T*40)*(s*.13)); R_=max(0,5-s//5); I[yy-R_:yy+R_+1,int(np.clip(x+s*2,0,W-2)):int(np.clip(x+s*2,0,W-2))+2]=(235,255,255) if s<5 else (110,220,255) if s<14 else (60,110,220)
            if 0<=e<.95 and (e<.75 or int(e*20)%2): texto(I,("18","52")[i],px+6,CHAO-172-22*(1-(1-min(e/.4,1))**3),30 if e>.08 else 36,(255,120,96))
        for n_,a_,b_,X0,X1,l_ in Rt:                         # poeira do passo
            if n_=="correr":
                for k in range(int((b_-a_)/.31)):
                    e=T-a_-k*.31-.12
                    if 0<=e<.35:
                        x=X0+(X1-X0)*(k*.31+.12)/(b_-a_)-l_*14
                        for j in range(5): r=random.Random(j+k*7); xx=x-l_*e*r.uniform(10,50); yy=CHAO-e*r.uniform(5,32); z=int(3*(1-e/.35))+1; I[int(yy)-z//2:int(yy)+z//2+1,int(np.clip(xx,2,W-6)):int(np.clip(xx,2,W-6))+z]=(150,126,110)
    else: texto(I,dict(SHOW)[n],320,40,26,(255,236,190))
    if any(tr): I=np.roll(I,tr,(1,0))
    fade=min(1,T/.35,(FIM-T)/.4,abs(T-CORTE)/.2+.05); I=I*max(0,math.floor(fade*8)/8)
    return np.clip(I,0,255).astype("uint8")
def grande(f): return quad(f).repeat(3,0).repeat(3,1).tobytes()
if __name__=="__main__":
    if sys.argv[1:2]==["foto"]:
        ts=[float(v) for v in sys.argv[2:]]; O=Image.new("RGB",(3*W,-(-len(ts)//3)*H))
        with ProcessPoolExecutor(8) as ex:
            for i,q in enumerate(ex.map(quad,[int(v*FPS) for v in ts])): O.paste(Image.fromarray(q),(i%3*W,i//3*H))
        O.save("fotos.png"); print("fim",FIM,"corte",CORTE,"impactos",IMPS,"danos",DANOS)
    else:
        N=int(FIM*FPS); z=subprocess.Popen("ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 60 -i - -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -movflags +faststart goblin_A.mp4".split(),stdin=subprocess.PIPE)
        with ProcessPoolExecutor(9) as ex:
            for q in ex.map(grande,range(N),chunksize=12): z.stdin.write(q)
        z.stdin.close(); print("video",z.wait(),FIM)
