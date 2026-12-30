"""simbolos dos anoes e dos lenhadores (machado; o do elfo tem lamina de cristal) desenhados pixel a pixel: mago (cajado de runa), bucaneiro (bacamarte) e torre (canhao duplo). simbolos_anao.py pasta"""
import sys,os,math,numpy as np
from PIL import Image
HX=lambda l:[tuple(int(h[i:i+2],16) for i in(0,2,4)) for h in l.split()]
OURO,PEDRA,PAU,LUZ=HX("5a2a24 8a4434 b4644a d48a66 f0b48e"),HX("34323e 545362 7a7a88 a4a5ac cccbc6"),HX("3c1f1c 5e3024 82482e a4643e"),HX("a83810 e8641c ffa840 ffe09a fffbe8")
RUNA=("X....","XX...","X.XX.","X...X","XX...","X.XX.","X...X","X....","X....")   # runa em pe, do mesmo desenho do cajado 3D
def desenha(N,k):
    a=np.zeros((N,N,4),np.uint8); s=math.sqrt(.5)
    def p(x,y,c): a[y,x]=(*c,255)
    # u: ao longo do cajado (0 = pe, cresce para a ponta); v: largura
    for y in range(N):
        for x in range(N):
            X,Y=x-1.5,N-2.5-y; u=(X+Y)*s/k; v=(X-Y)*s/k
            if 1<=u<30 and abs(v)<1.6: p(x,y,PAU[3 if v<-.6 else 2 if v<.5 else 1])
            if 0<=u<4 and abs(v)<2.6 or 27<=u<30 and abs(v)<2.8 : p(x,y,OURO[4 if v<-1.5 else 3 if v<.3 else 2 if v<1.6 else 1])
            if 30<=u<50 and abs(v)<8.2: p(x,y,PEDRA[4 if v<-6.6 else 3 if v<-2 else 2 if v<5 else 1])
            if (29.4<=u<32.6 or 46.4<=u<50) and abs(v)<9.3: p(x,y,OURO[4 if v<-6 else 3 if v<0 else 2 if v<6 else 1])
            for c,L,r in((0,11.5,3.6),(-5.2,7,2.4),(5.2,7,2.4)):
                t=(u-49.6)/L
                if 0<=t<1 and abs(v-c)<r*(1-t): p(x,y,LUZ[4 if abs(v-c)<r*(1-t)*.3 and t<.5 else 3 if v<c else 2 if v<c+r*.5*(1-t) else 1])
    cx=round(1.5+39.5*k*s)-2; cy=round(N-2.5-39.5*k*s)-4
    for j,l in enumerate(RUNA):
        for i,c in enumerate(l):
            if c=="X": p(cx+i,cy+j,LUZ[3 if j<4 else 2])
    return Image.fromarray(a)
ACO,ESC=HX("2c2c3a 545a70 8890a8 c0c8d8 f0f4f8"),(26,16,22)
tom=lambda C,f:C[max(0,min(len(C)-1,int((1-f)/2*len(C))))]          # f de -1 (luz) a 1 (sombra)
def contorna(a):
    m=a[...,3]>0; q=np.pad(m,1); v=(q[:-2,1:-1]|q[2:,1:-1]|q[1:-1,:-2]|q[1:-1,2:])&~m; a[v]=(*ESC,255); return Image.fromarray(a)
def tela(N,cor):
    a=np.zeros((N,N,4),np.uint8)
    for y in range(1,N-1):
        for x in range(1,N-1):
            c=cor((x+.5)*47/N,(y+.5)*47/N)
            if c: a[y,x]=(*c,255)
    return contorna(a)
def bacamarte(x,y):
    s=math.sqrt(.5); u=(x+47-y)*s*1.08-5; v=(x-47+y)*s*1.08      # u: da coronha para a boca; v<0: lado de cima
    if ((u-55)/3.4)**2+(v/9.6)**2<1: return ESC if ((u-55.4)/2.1)**2+(v/6.6)**2<1 else tom(OURO,v/10)
    r=4.1+5.2*max(0,(u-42)/13)**1.7
    if 40<=u<55 and abs(v)<r: return tom(OURO,v/r)
    if 21<=u<40 and abs(v+.6)<3.9: return tom(OURO if 29<=u<31.5 or 37.5<=u else ACO,(v+.6)/3.9)
    if 17<=u<24 and -8.4<v<-3: return tom(ACO,(v+8)/6)                              # cao da arma
    if 21<=u<36 and 3<=v<6.6: return tom(PAU,(v-3)/3.6)
    if 15<=u<21 and abs(v)<4.6: return tom(OURO,v/4.6)
    c=1.2+(16-u)*.30; r=3.9+(16-u)*.17
    if 2<=u<16 and abs(v-c)<r: return tom(OURO if u<4.6 else PAU,(v-c)/r)
    if 1.9<math.hypot(u-20,v-7)<3.4 and v>5: return OURO[3]
def canhao(x,y):
    a=math.radians(-24); q=[]
    for k,(cx,cy) in enumerate(((21,29),(25,15))):
        X,Y=x-cx,y-cy; u=X*math.cos(a)+Y*math.sin(a); v=-X*math.sin(a)+Y*math.cos(a); q.append((u,v))
    for u,v in q:
        if ((u-17)/4)**2+(v/8)**2<1: return ESC if ((u-17.4)/2.5)**2+(v/5.2)**2<1 else tom(OURO,v/8)
        r=6.4+.10*(8-u) if u<13 else 7.6
        if -14<=u<17 and abs(v)<r: return tom(ACO if (-9<=u<-6 or 3<=u<6) else OURO,v/r)
        if math.hypot(u+14.5,v)<4.2 : return tom(OURO,v/4.2)
    if 9<=x<36 and 36<=y<41: return tom(PAU,(y-38.5)/2.5)
    for cx in(14,31):
        d=math.hypot(x-cx,y-39.5)
        if d<6.2: return OURO[3] if d<1.8 else tom(PAU,(y-39.5)/6) if d<4.3 else tom(ACO,(y-39.5)/6.2)
CRISTAL=HX("0e4a44 178a74 3cc8a0 9cf4d0 ecfff6")
def machado(lam,cabo,anel):
    def cor(x,y):
        s=math.sqrt(.5); u=(x+47-y)*s+6; v=(x-47+y)*s-4      # u: do pe do cabo para a cabeca; v<0: lado da lamina
        if 36<=u<66:
            w=-v; m=51+.02*w; h=3.8+(max(0,w-4)/12)**1.4*10
            if 3<w<18-((u-m)/13)**2*5 and abs(u-m)<h: g=w>14.2-((u-m)/13)**2*5; return lam[4] if g else tom(lam[:4],(m-u)/h*.9)
            if -7<w<=-3 and abs(u-51)<4.2: return tom(lam[:4],(51-u)/4.2)
            if abs(v)<=3 and abs(u-51)<5: return tom(anel,v/3)
        if 12<=u<61 and abs(v)<2.5: return tom(anel if u<16 or 40<=u<42.5 else cabo,v/2.5)
    return cor
if __name__=="__main__":
    for n in(41,46): [i.save(os.path.join(sys.argv[1],f"{m}_{n}.png")) for m,i in(("AnaoMago",desenha(n,n/47)),("AnaoBucaneiro",tela(n,bacamarte)),("torre_canhao",tela(n,canhao)),("Lenhador",tela(n,machado(ACO,PAU,OURO))),("ElfoLenhador",tela(n,machado(CRISTAL,PAU,OURO))))]
