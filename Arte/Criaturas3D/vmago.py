"""video de aprovacao do mago e da maga dos anoes"""
import sys,json,math,subprocess,numpy as np
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageFont,ImageDraw
import video as V
from video import G,PAR,COR,ATQ,MOR,DUR,FPS,W,H
A=r"C:/Users/Jonas/Desktop/Projetos/Jogos/TD/td-visual-novo/TD/Assets/"; V.FT=lru_cache(None)(lambda t:ImageFont.truetype(A+"Resources/Hud/Fonte/Jersey10.ttf",t)); from video import tx
N=(("anao_f","Mago"),("anao_ff","Maga")); GOLPE=sum(DUR[:6]); VOO=.32
def num(v): v=np.asarray(Image.open(A+"Sprites/Isometrico/OrbeAzul.png").convert("RGBA")).copy(); return v
TROCA={(58,144,224):(232,100,28),(240,255,255):(255,248,224),(28,74,154):(160,48,16),(144,224,255):(255,192,96),(12,26,58):(58,20,12)}
def orbe():
    a=num(0); b=a.copy()
    for k,c in TROCA.items(): b[(a[...,:3]==k).all(-1)&(a[...,3]>0),:3]=c
    return Image.fromarray(b)
@lru_cache(900)
def spr(n,q,d,z,p):
    s=Image.open(f"novos/{p}_{n}/q{q:02}_d{d}.png").convert("RGBA"); w,h=s.size; k=dict(px=1,j6=2/3,pj=.4)[p]; b=s.getbbox(); base=312*k; gy=h-(.29*base+max(0,(h-base)/2 if h-base>5 else 0)); c=s.crop(b); return c.resize((c.width*z,c.height*z),0),b[0]-w/2,b[1]-gy
def poe(I,n,q,d,x,y,z=1,p="px",cor=(58,84,54)):
    s,ox,oy=spr(n,q,d,z,p); r=30*z*dict(px=1,j6=2/3,pj=.4)[p]; V.ImageDraw.Draw(I).ellipse((x-r,y-r*.42,x+r,y+r*.42),fill=cor); I.paste(s,(int(x+ox*z),int(y+oy*z)),s)
def gira(I,t):
    for i,(n,m) in enumerate(N): poe(I,n,PAR(t),int(t/.45)%8,W/2+(i*2-1)*400,880,4); tx(I,W/2+(i*2-1)*400,985,m,64,"mt")
def solo(i):
    n=i if isinstance(i,str) else N[i][0]
    def c(I,t): poe(I,n,COR(t),int(t/.5)%8,330,860,3); poe(I,n,ATQ(t%1.6),1,880,860,3); poe(I,n,MOR(t%2),1,1620,860,3); [tx(I,x,940,m,48,"mt") for x,m in((330,"Correndo"),(880,"Atacando"),(1620,"Morrendo"))]
    return c
def grupo(I,t):
    for k,(n,m) in enumerate((("anao_g","Guerreiro"),("anao_gf","Guerreira"),("anao_f","Mago"),("anao_ff","Maga"),("anao_m","Mineiro"),("anao_mf","Mineira"))): poe(I,n,PAR(t+k*.07),int(t/.6)%8,W/2+(k-2.5)*305,800,2); tx(I,W/2+(k-2.5)*305,860,m,48,"mt")
S_=lambda x,y:(960+x*32,540-y*32)
@lru_cache(None)
def fundo(): return Image.open("../unity/jogo/3_0000.jpg").convert("RGB")
ORB=orbe()
def mapa(I,t,mags=((0,"anao_f",-12.6,9.0,.0),(1,"anao_ff",-10.2,7.4,.35)),VOO=VOO,bala=False):
    I.paste(fundo(),(0,0)); T0=2.2; per=1.5; hits=sorted((T0+j*per+o+GOLPE+VOO,i) for i,_,_,_,o in mags for j in range(3)); fimv=hits[4][0]
    ox=-31+min(t,T0+.3)*3.6; oy=4+(ox+31)*.5; oy=min(oy,8.6); ox_,oy_=S_(ox,oy); L=[]
    andando=t<T0+.3; morto=t>=fimv; q=MOR(t-fimv) if morto else COR(t) if andando else PAR(t); L.append((oy_,"orc_",q,1 if 0 else 2,ox_,oy_))
    for i,n,x,y,o in mags:
        a=t-T0-o; atk=a>=0 and a<3*per and t<fimv; sx,sy=S_(x,y); L.append((sy,n,ATQ(a%per) if atk else PAR(t+i*.1),6,sx,sy))
    for y,n,q,d,x,yy in sorted(L):
        poe(I,"orc" if n=="orc_" else n,q,d,x,yy,1,"j6",(66,70,52))
    for i,n,x,y,o in mags:
        for j in range(3):
            u=(t-T0-o-j*per-GOLPE)/VOO; h=T0+j*per+o+GOLPE+VOO; sx,sy=S_(x,y)
            if h>fimv+.01: continue
            if 0<=u<1: xa,ya=sx-22,sy-62; xb,yb=ox_,oy_-45; ang=math.degrees(math.atan2(xb-xa,yb-ya)); o_=BALA if bala else ORB.rotate(ang,0,expand=True); I.paste(o_,(int(xa+(xb-xa)*u-o_.width/2),int(ya+(yb-ya)*u-o_.height/2)),o_)
            v=(t-h)/.9
            if 0<=v<1: tx(I,ox_+(i*2-1)*22,oy_-95-45*(1-(1-v)**2),"26",30,"mm")
    I.paste(I.crop((0,30,960,570)).resize((1920,1080),0),(0,0))
BALA=Image.new("RGBA",(10,10)); _d=ImageDraw.Draw(BALA); _d.ellipse((0,0,9,9),fill=(26,16,22,255)); _d.ellipse((2,2,6,6),fill=(136,144,168,255))
def tiros(I,t): mapa(I,t,((0,"anao_b",-12.6,9.0,.0),(1,"anao_bf",-10.2,7.4,.35)),.16,True)
def gira4(I,t):
    for k,(n,m) in enumerate((("anao_f","Mago"),("anao_ff","Maga"),("anao_b","Bucaneiro"),("anao_bf","Bucaneira"))): x=W/2+(k-1.5)*460; poe(I,n,COR(t),int(t/.6)%8,x,860,3); tx(I,x,940,m,56,"mt")
def dupla(I,t):
    for k,(n,m) in enumerate((("anao_g","Guerreiro"),("anao_gf","Guerreira"))): x=W/2+(k*2-1)*420; poe(I,n,ATQ(t%1.6),1,x,860,3); tx(I,x,940,m,56,"mt")
def grupo8(I,t):
    for k,(n,m) in enumerate((("anao_g","Guerreiro"),("anao_gf","Guerreira"),("anao_b","Bucaneiro"),("anao_bf","Bucaneira"),("anao_f","Mago"),("anao_ff","Maga"),("anao_m","Mineiro"),("anao_mf","Mineira"))): x=W/2+(k%4-1.5)*440; y=530+k//4*430; poe(I,n,PAR(t+k*.07),int(t/.6)%8,x,y,2); tx(I,x,y+34,m,44,"mt")
def simbolos(I,t):
    for k,(n,m) in enumerate((("AnaoMago","Mago"),("AnaoBucaneiro","Bucaneiro"),("torre_canhao","Canhão duplo"))): a=Image.open(f"../simb/{n}_46.png"); a=a.resize((368,368),0); x=int(W/2+(k-1)*560); I.paste(a,(x-184,340),a); tx(I,x,760,m,64,"mt")
NOVO=[(6,solo("anao_b"),"Bucaneiro","Bacamarte no lugar do arco"),(6,solo("anao_bf"),"Bucaneira","Bacamarte no lugar do arco"),(5,solo("anao_f"),"Mago","Mão e capa corrigidas"),(5,solo("anao_ff"),"Maga","Mão e capa corrigidas"),(4.8,gira4,"Todos os lados","Correndo"),(3.2,dupla,"Guerreiros","Sem escudo"),(4.8,grupo8,"Anões","Todos juntos"),(7.5,tiros,"",""),(3.5,simbolos,"Símbolos da HUD","")]
GUERRA=[(6,solo("anao_g"),"Guerreiro","Sem escudo"),(6,solo("anao_gf"),"Guerreira","Sem escudo"),(4.8,grupo,"Anões","Todos juntos")]
CENAS=NOVO if "novo" in sys.argv else GUERRA if "guerra" in sys.argv else [(7.2,gira,"Magos das runas","Raça dos anões"),(6,solo(0),"Mago","Bate o cajado no chão e a runa acende"),(6,solo(1),"Maga","Lança a magia com a mão"),(4.8,grupo,"Anões","Todos juntos"),(7.5,mapa,"","")]
def quadro(t):
    for s,f,a,b in CENAS:
        if t<s: break
        t-=s
    I=G.copy(); f(I,t); a and (tx(I,40,20,a,88),tx(I,40,112,b,48)); return I
TOT=int(sum(c[0] for c in CENAS)*FPS)-1
OUT="../anoes_novos.mp4" if "novo" in sys.argv else "../guerreiros_sem_escudo.mp4" if "guerra" in sys.argv else "../magos_anao.mp4"
def parte(a):
    n,i0,i1=a; ff=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","20","-preset","fast","-threads","2","-pix_fmt","yuv420p",f"pm_{n}.mp4"],stdin=subprocess.PIPE); [ff.stdin.write(quadro(i/FPS).tobytes()) for i in range(i0,i1)]; ff.stdin.close(); ff.wait()
if __name__=="__main__":
    T=[float(x) for x in sys.argv[1:] if x not in("guerra","novo")]
    if T:
        I=Image.new("RGB",(1920,540*-(-len(T)//2)))
        for i,t in enumerate(T): I.paste(quadro(t).resize((960,540)),(i%2*960,i//2*540))
        I.save("vmago.png")
    else:
        n=4; e=np.linspace(0,TOT,n+1).astype(int)
        with ProcessPoolExecutor(n) as x: list(x.map(parte,[(i,e[i],e[i+1]) for i in range(n)]))
        open("pm.txt","w").write("".join(f"file 'pm_{i}.mp4'\n" for i in range(n))); subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-i","pm.txt","-c","copy","-movflags","+faststart",OUT],check=True)
