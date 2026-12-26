"""Lobo, formiga e aranha: mesmo recorte, com quantas patas precisar. Cada pata tem dois pedacos e o pe planta no chao."""
import math, numpy as np
from PIL import Image
import recorte as r
from bicho import Bicho,poe,ik,ang,rot,esc,ondula,R,CW,CH,OX,OY
from poses import segue,suave,sai,entra,TAU
S=math.sin
# pata: base, joelho, pe, fase, atras do corpo?   (coordenadas do desenho)
V=dict(
 lobo=(("lobo_1",dict(cab=[[(620,120),(700,200),(860,280)],[(780,90),(770,150)],[(600,250),(560,200)],[(700,330),(800,390)],[(560,230),(640,400)]],corpo=[[(340,360),(350,500),(390,560)],[(500,320),(600,420),(670,540)],[(470,400),(450,560)],[(400,600),(400,620)],[(590,600),(600,630)]],rabo=[[(70,560),(150,620),(200,590)]]),[((290,540),(235,740),(255,925),0,0),((490,560),(500,770),(555,955),.5,0),((640,620),(655,780),(690,915),0,1),((370,640),(395,750),(470,880),.5,1)],dict(cab=(590,380),rabo=(215,570),corpo=(440,520))),
       ("lobo_c1",dict(cab=[[(540,130),(560,200)],[(710,130),(690,200)],[(600,250),(700,330)],[(500,300),(520,320)],[(700,380),(700,440)]],corpo=[[(340,360),(350,500),(390,560)],[(520,330),(600,420),(630,500)],[(470,400),(450,560)],[(660,480),(640,560)],[(400,600),(410,620)]],rabo=[[(70,560),(150,620),(200,590)]]),[((290,540),(235,740),(255,925),0,0),((490,580),(490,770),(520,940),.5,0),((640,620),(650,760),(680,875),0,1),((370,640),(385,750),(440,865),.5,1)],dict(cab=(610,400),rabo=(215,570),corpo=(440,520)))),
 formiga=(("formiga_2",dict(cab=[[(660,320),(750,420),(840,540)],[(800,480),(860,480)],[(745,320),(760,200),(850,150),(930,180),(945,230)],[(840,215),(860,190)]],corpo=[[(200,460),(300,380),(400,400),(350,560)],[(470,430),(540,390),(600,380)],[(460,400),(465,380)],[(560,470),(580,480)],[(270,540),(400,580)]]),[((420,565),(325,470),(100,815),0,0),((520,545),(495,500),(635,895),.5,0),((560,560),(690,550),(885,805),0,0),((395,590),(390,640),(370,730),.5,1),((640,580),(645,680),(675,770),.0,1)],dict(cab=(620,420),corpo=(420,470))),
       ("formiga_c1",dict(cab=[[(690,370),(700,440)],[(710,300),(740,200),(790,180),(815,230)]],corpo=[[(230,480),(300,420),(400,400),(420,560)],[(540,360),(620,340),(560,440)],[(480,540),(470,580)]]),[((300,480),(270,560),(160,815),0,0),((610,500),(630,600),(670,765),.5,0),((640,480),(710,570),(835,790),0,0),((410,600),(410,680),(370,780),.5,1),((530,600),(545,660),(570,725),0,1)],dict(cab=(670,360),corpo=(420,470)))),
 aranha=(("aranha_2",dict(cab=[[(540,400),(620,380),(650,460),(740,460)],[(700,530),(760,650)],[(780,530),(830,600)],[(640,560),(645,700)],[(560,420),(560,460)]],corpo=[[(300,330),(420,280),(500,330)],[(400,430),(430,540)],[(300,470),(290,500)],[(540,540),(560,560)]]),[((330,480),(260,400),(35,775),0,0),((440,560),(345,450),(305,850),.5,0),((550,560),(485,480),(635,870),0,0),((720,420),(760,400),(905,790),.5,1),((640,360),(690,320),(745,390),.0,1),((250,520),(230,580),(145,705),.5,1),((360,570),(350,610),(345,680),0,1)],dict(cab=(560,460),corpo=(420,420))),
       ("aranha_c5",dict(cab=[[(560,300),(640,320),(700,340)]],corpo=[[(430,380),(520,330),(620,400)],[(480,480),(560,480)],[(500,570),(560,570)],[(510,630),(512,650)]]),[((410,470),(300,390),(105,770),0,0),((490,560),(415,490),(280,900),.5,0),((590,560),(645,490),(715,890),0,0),((670,430),(730,420),(910,755),.5,0)],dict(cab=(600,380),corpo=(520,460)))))
CH0=dict(lobo=925,formiga=815,aranha=800)
class Patas(Bicho):
    def __init__(s,nome,al,cores=36):
        s.nome=nome; s.K=870/al; s.PW,s.PH=int(CW/s.K)+8,int(CH/s.K)+12; s._c=None; s.v=[]
        for f,sem,patas,piv in V[nome]:
            a=r.abre(f+".png"); S={k:v for k,v in sem.items()}
            for i,(o,j,p,_,_) in enumerate(patas): S[f"p{i}"]=[[tuple(np.add(np.multiply(o,.45),np.multiply(j,.55))),j,tuple(np.add(np.multiply(j,.08),np.multiply(p,.92)))]] if nome!="lobo" else [[tuple(np.add(np.multiply(o,.5),np.multiply(j,.5))),j,p]]
            M,lum=r.rotula(a,S); n=[k for k in M]; frente=[f"p{i}" for i,q in enumerate(patas) if not q[4]]; tras=[f"p{i}" for i,q in enumerate(patas) if q[4]]; r.contorno(M,lum,frente+["cab"]+[k for k in n if k not in frente+tras+["cab"]]+tras)
            dono=r.solido(a)[2::4,2::4]; g=np.mgrid[0:r.N,0:r.N]*r.F+2.; P={}; w=34 if nome=="lobo" else 20
            P["corpo"]=r.imagem(a,M["corpo"],dono&~M["corpo"]&(r.disco(*piv["corpo"],250 if nome!="aranha" else 160 if len(s.v) else 190))&~np.any([M[k] for k in tras] or [np.zeros((r.N,r.N),bool)],0))
            P["cab"]=r.imagem(a,M["cab"],r.disco(*piv["cab"],50)&dono)
            if "rabo" in M: P["rabo"]=r.imagem(a,M["rabo"],r.disco(*piv["rabo"],40)&dono)
            for i,(o,j,p,_,_) in enumerate(patas):
                d=lambda A,B:(lambda t:np.hypot(g[1]-(A[0]+t*(B[0]-A[0])),g[0]-(A[1]+t*(B[1]-A[1]))))(np.clip(((g[1]-A[0])*(B[0]-A[0])+(g[0]-A[1])*(B[1]-A[1]))/max(1,(B[0]-A[0])**2+(B[1]-A[1])**2),0,1)); cima=d(o,j)<=d(j,p); m=M[f"p{i}"]
                P[f"p{i}a"]=r.imagem(a,m&cima,r.disco(*j,w)|r.risca([o,j],max(3,w*2//r.F-4))); P[f"p{i}b"]=r.imagem(a,m&~cima,r.disco(*j,w))
            s.v.append((a,P,patas,piv))
        s.d=[(a,dict(coxa_t=P["corpo"],canela_t=P["corpo"]),None) for a,P,_,_ in s.v]; s.paleta(cores)
    def monta(s,p,costas=False):
        _,P,patas,piv=s.v[costas]; T=Image.new("RGBA",(CW,CH)); c=piv["corpo"]; y0=CH0[s.nome]; h=(c[0]-500+p["hx"],c[1]-y0-62+p["hy"]); i=R(p["inc"]); q=lambda v:(h[0]+rot((v[0]-c[0],v[1]-c[1]),i)[0],h[1]+rot((v[0]-c[0],v[1]-c[1]),i)[1])
        def pata(k,extra=None):
            o,j,f,fase,_=patas[k]; dx,dy=p["pata"](k,fase if extra is None else fase+.5); ex=extra or (0,0); b=q((o[0]+ex[0]*.2,o[1]+ex[1]*.3)); e=(f[0]-500+dx+ex[0],f[1]-y0-62+dy+ex[1]); e=(e[0],e[1]+p.get("cai",0)*0)
            lado=1 if (j[0]-o[0])*(f[1]-o[1])-(j[1]-o[1])*(f[0]-o[0])>0 else -1; j2,e2=ik(b,e,math.dist(o,j),math.dist(j,f),lado); A,B=(P[f"p{k}{z}"] for z in "ab")
            if extra: A,B=esc(A,(.6,.62,.72)),esc(B,(.6,.62,.72))
            poe(T,B,j,j2,ang(j2,e2)-ang(j,f)); poe(T,A,o,b,ang(b,j2)-ang(o,j))
        if s.nome=="aranha" and costas:
            for k in range(4): s0=-1 if k<2 else 1; pata(k,(s0*70,-150) if k in(1,2) else (-s0*35,-125))
        for k,t in enumerate(patas):
            if t[4]: pata(k)
        if "rabo" in P: poe(T,P["rabo"],piv["rabo"],q(piv["rabo"]),i+R(p["rabo"]))
        cab=lambda:poe(T,P["cab"],piv["cab"],(q(piv["cab"])[0]+p["cx"],q(piv["cab"])[1]+p["cy"]),i*.5+R(p["cab"]))
        if costas: cab()
        poe(T,P["corpo"],c,h,i)
        if not costas and s.nome!="lobo": cab()
        for k,t in enumerate(patas):
            if not t[4]: pata(k)
        if not costas and s.nome=="lobo": cab()
        if p.get("vira"): T=T.transpose(Image.Transpose.FLIP_TOP_BOTTOM); b=T.getbbox(); U=Image.new("RGBA",(CW,CH)); U.paste(T,(0,OY+10-b[3])); T=U
        return T
B=dict(hx=0,hy=0,inc=0,cab=0,cx=0,cy=0,rabo=0,x=0,y=0,ab=0,enc=0,ar=0)      # ab=abre as patas, enc=encolhe, ar=patas soltas no pulo
JEITO=dict(lobo=dict(passo=150,lev=70,bob=16,tempo=.066,pulo=1.),formiga=dict(passo=95,lev=60,bob=6,tempo=.055,pulo=.5),aranha=dict(passo=105,lev=70,bob=9,tempo=.062,pulo=.8))
def fecha(p,n):
    def pata(k,fase):
        s=1 if k in((1,2) if n=="lobo" else (1,2,3,4)) else -1; return p["ab"]*s,-p["ar"]*(1 if n=="lobo" else .7+.3*(k%2))
    p.setdefault("pata",pata); return p
def pose(n,acao,t):
    J=JEITO[n]; f=t*TAU; A=B|dict(hy=3*S(f),cy=4*S(f-.8),cab=1.5*S(f-.9),rabo=7*S(f))
    if acao=="parado": return fecha(A,n)
    if acao=="correr":
        L=J["passo"]
        def pata(k,fase):
            u=(t+fase+(.08*k if n!="lobo" else .06*(k%2)))%1
            if u<.55: return L/2-L*u/.55,0
            v=(u-.55)/.45; return -L/2+L*suave(v),-J["lev"]*S(math.pi*v)
        return B|dict(hy=-J["bob"]*abs(S(f+.6)),inc=(3.2 if n=="lobo" else 1.5)*S(2*f+.5),cy=6*S(2*f-.5),cab=3*S(2*f-.8),rabo=-14+10*S(2*f),pata=pata)
    if acao=="atacar":
        E=B|dict(hx=-55,hy=48 if n=="lobo" else 34,inc=-7,cab=9,ab=10,rabo=14); P=B|dict(hx=35,hy=-35,inc=-15,cab=-13,x=180,y=-120,ar=75,ab=34,rabo=-24); I=B|dict(hx=70,hy=22,inc=13,cab=17,cx=26,cy=22,x=280,ab=26,rabo=18)
        p=segue([(0,A|dict(hy=0),suave),(.2,E,sai),(.36,E|dict(hx=-66,hy=(56 if n=="lobo" else 40)),suave),(.45,P,sai),(.52,I,entra),(.6,I|dict(cab=-6,cy=2),sai),(.7,I|dict(hx=55,cab=9),suave),(.84,B|dict(x=110,y=-50,ar=32,inc=-3),suave),(1,A|dict(hy=0),suave)],t); p["x"]*=J["pulo"]; p["y"]*=J["pulo"]; return fecha(p,n)
    G=B|dict(hx=-45,hy=-12,inc=-13,cab=-15,x=-55,ab=-12,rabo=22); C=B|dict(hx=-15,hy=125 if n=="lobo" else 95,inc=6,cab=17,cy=22,x=-60,ab=45,rabo=-28)
    if t>.725:
        q=-22*S(math.pi*(t-.725)/.08) if t<.805 else 0
        return B|dict(caido=1,x=-50,y=q) if n=="lobo" else fecha(B|dict(vira=1,ab=-(55 if n=="aranha" else 35),hy=55,x=-50,y=q),n)
    return fecha(segue([(0,A|dict(hy=0),suave),(.1,G,sai),(.26,G|dict(x=-72,inc=-9),suave),(.46,C,entra),(.62,C|dict(cab=23),suave),(.725,C|dict(hy=C["hy"]+8,cab=27),suave)],t),n)
