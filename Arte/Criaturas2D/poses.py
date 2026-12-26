"""Mesmos principios do goblin aprovado (antecipa, acelera, segura o impacto), com um jeito para cada criatura."""
import math
S=math.sin; TAU=2*math.pi
suave=lambda t:t*t*(3-2*t); sai=lambda t:1-(1-t)**3; entra=lambda t:t**3
BASE=dict(hx=-10,hy=-275,inc=0,cab=0,cx=0,cy=0,np=(-215,-62),na=0,fp=(140,-62),fa=0,nh=(-188,-305),fh=(225,-365),fc=0,fase=0,forca=10,puxa=0,qd=(-62,42),x=0,y=0,saia=0,ln=1,lf=1,asa=0)
def mis(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b)) if isinstance(a,tuple) else a+(b-a)*t
def segue(ch,t):
    for (t0,a,_),(t1,b,c) in zip(ch,ch[1:]):
        if t<=t1: u=c((t-t0)/(t1-t0)); return {k:mis(a[k],b[k],u) for k in a}
    return dict(ch[-1][1])
# nome: altura em px, ataque, pulo, corrida(inclinacao, sobe-desce, passo, joelho), tempo do passo
C=dict(orc=(104,"corte",.45,(14,20,290,115),.08),ogro=(122,"esmaga",.3,(7,13,250,85),.1),minotauro=(128,"esmaga",.7,(20,22,310,120),.08),golem=(120,"soco",.15,(4,9,220,70),.115),
 espantalho=(106,"estocada",.8,(12,30,270,140),.078),amazona=(96,"estocada",1,(16,24,300,135),.07),pirata=(98,"corte",.5,(13,20,290,120),.076),chefe=(112,"corte",.8,(16,24,300,130),.076),
 esqueleto=(94,"corte",.6,(10,26,270,135),.076),zumbi=(94,"garra",.5,(9,10,200,55),.11),tigre=(104,"estocada",1.2,(20,28,310,140),.07),rato=(84,"estocada",1.1,(19,28,300,145),.062),
 harpia=(98,"voo",1,(22,0,0,0),.08),fada=(86,"voo",.7,(14,0,0,0),.085))
MAO=dict(golem=((-15,20),(85,0)))                            # maos mais afastadas do corpo
def parado(n,t):
    f=t*TAU; b=S(f); p=BASE|dict(hy=-268+7*b,inc=2+1.6*b,cy=4*S(f-.7),cab=1.2*S(f-.9),nh=(-190+3*S(f-1),-298+10*S(f-.8)),fh=(225,-358+11*S(f-.8)),fc=4*S(f-1.2),fase=f,forca=16,saia=1.2*S(f-1))
    if n=="zumbi": p|=dict(inc=8+3*b,cab=5*S(f-.6),nh=(-120+10*b,-300),fh=(215,-330+16*S(f-1)))
    if C[n][1]=="voo": p|=dict(voa(t,2),y=-62+9*S(f),inc=3+1.5*b)
    return p
def voa(t,batidas): f=t*TAU; return dict(hy=-300,np=(-165,-120+6*S(f)),na=48,fp=(45,-95+8*S(f-.8)),fa=30,qd=(-48,34),asa=6+24*S(batidas*f),forca=16,fase=f)
def correr(n,t):
    inc,bob,L,lev=C[n][3]; f=t*TAU; s=math.cos(f+.4); base=parado(n,t)
    if C[n][1]=="voo": return base|voa(t,1)|dict(inc=inc,y=-70+10*S(f),np=(-255,-165),na=72,fp=(-120,-120),fa=58,nh=(-215,-330+8*S(f)),fh=(235,-400+8*S(f)),fc=8,puxa=-30,hx=10)
    def pe(f):
        u=(f/TAU)%1; h=L/2
        if u<.42: return (h-L*u/.42,-62.),(-22*(1-u/.08) if u<.08 else 0)+max(0,u-.26)*330*min(1,lev/120)
        v=(u-.42)/.58; return (-h+L*suave(v),-62-lev*S(math.pi*v)**.85),52*(1-v)**1.1*min(1,lev/110)-22*v*min(1,lev/110)
    (a,aa),(b,ba)=pe(f),pe(f+math.pi); k=min(1,L/300)*(.6 if C[n][1] in("esmaga","soco") else 1)
    p=BASE|dict(hx=0,hy=-274-bob*abs(S(f+.9)),inc=inc+2*S(2*f),cy=6*S(2*f-.6),cab=-inc*.15,np=a,na=aa,fp=b,fa=ba,qd=(-40,28),nh=(-90-120*k*s,-355-30*abs(s)*k),fh=(228+70*k*s,-378-25*s*k),fc=-10-14*s*k,fase=2*f,forca=15,puxa=-3*inc,saia=inc*.5+6*S(2*f))
    if C[n][1]=="estocada": p|=dict(fc=14-6*s)
    if n=="zumbi": p|=dict(nh=(95+18*s,-425+14*S(2*f)),fh=(290-14*s,-430+14*S(2*f+1)),cab=6*S(f),fc=0,ln=-1)
    return p
def atacar(n,t):
    tipo,pulo=C[n][1:3]; A=parado(n,0); F=A|dict(fase=A["fase"]+TAU); P=lambda **k:BASE|k; D=lambda d,**k:d|k
    if tipo=="voo":
        V=A|dict(asa=20); K=[(0,A,suave),(.2,D(V,hx=-40,inc=-10,fh=(95,-560),fc=-28,nh=(-235,-400),asa=36,y=-95),sai),(.42,D(V,hx=-45,inc=-14,fh=(80,-600),fc=-38,nh=(-245,-430),asa=40,y=-105,puxa=30),suave),(.52,D(V,hx=35,inc=20,fh=(345,-400),fc=26,nh=(-220,-300),asa=-26,y=-45,x=120,puxa=-50),entra),(.68,D(V,hx=30,inc=17,fh=(340,-395),fc=28,asa=10,y=-50,x=120),sai),(1,F,suave)]
    elif tipo=="estocada":
        E=P(hx=-55,hy=-238,inc=-7,cab=4,nh=(-235,-330),fh=(70,-372),fc=34,puxa=20,fase=1,forca=14); I=P(hx=60,hy=-222,inc=24,cab=-5,np=(-255,-62),na=18,fp=(215,-62),nh=(-190,-390),fh=(400,-352),fc=38,puxa=-60,fase=4,forca=20,saia=9,x=190)
        K=[(0,A,suave),(.2,E,sai),(.40,D(E,hx=-68,hy=-230,inc=-10,fh=(48,-368),fase=2),suave),(.46,D(E,hx=10,hy=-255,inc=12,fh=(230,-370),x=110,y=-55,np=(-200,-120),na=40,fp=(170,-120),fa=-14,fase=3),entra),(.52,I,entra),(.68,D(I,hx=52,fh=(388,-348),fase=5.4,puxa=-10),sai),(.84,P(hx=0,hy=-262,inc=4,fh=(235,-385),fc=18,x=70,y=-35,np=(-190,-90),fp=(130,-95),fa=-10,fase=6.2),suave),(1,F,suave)]
    elif tipo in("esmaga","soco"):
        d=tipo=="soco"; E=P(hx=-35,hy=-222,inc=12,cy=8,nh=(-205,-260),fh=(165,-260),fc=20,fase=1); T=P(hx=-25,hy=-288,inc=-15,cab=-4,np=(-225,-62),fp=(120,-85),fa=-14,nh=(-60,-640) if d else (-235,-420),fh=(120,-655),fc=-92,puxa=50,fase=2.4,saia=-6,x=40,lf=-1 if d else 1)
        I=P(hx=35,hy=-196,inc=31,cy=12,cab=8,np=(-235,-62),na=14,fp=(185,-62),nh=(215,-215) if d else (-150,-320),fh=(330,-205),fc=54,puxa=-60,fase=4,forca=20,saia=10,x=150,ln=1)
        K=[(0,A,suave),(.16,E,sai),(.36,T,sai),(.455,D(T,hy=-292,inc=-18,fc=-98,fase=2.9),suave),(.52,I,entra),(.72,D(I,hy=-202,fase=6,puxa=0,forca=10),sai),(1,F,suave)]
    elif tipo=="garra":
        E=P(hx=-40,hy=-240,inc=-4,nh=(-160,-430),fh=(130,-520),cab=-8,fase=1); T=P(hx=-20,hy=-280,inc=-12,cab=-10,nh=(20,-590),fh=(190,-610),np=(-220,-62),fp=(110,-90),fa=-14,ln=-1,lf=-1,x=30); I=P(hx=45,hy=-215,inc=30,cab=10,np=(-240,-62),na=16,fp=(190,-62),nh=(215,-265),fh=(320,-250),x=190,saia=8,ln=-1)
        K=[(0,A,suave),(.2,E,sai),(.44,T,suave),(.52,I,entra),(.72,D(I,hy=-208,nh=(170,-235),fh=(290,-215)),sai),(1,F,suave)]
    else:
        E=P(hx=-45,hy=-215,inc=13,cy=8,cab=5,nh=(-215,-250),fh=(150,-245),fc=22,puxa=-25,fase=1); T=P(hx=-5,hy=-290,inc=-13,cab=-5,np=(-180,-62-73*pulo),na=48*pulo,fp=(100,-62-58*pulo),fa=-18*pulo,qd=(-50,34),nh=(-225,-420),fh=(178,-628),fc=-104,puxa=75,fase=2.2,saia=-8,x=205,y=-150)
        I=P(hx=5,hy=-212,inc=28,cy=10,cab=7,np=(-240,-62),na=16,fp=(175,-62),nh=(-150,-330),fh=(320,-205),fc=58,puxa=-75,fase=4,forca=22,saia=10,x=300)
        K=[(0,A,suave),(.15,E,sai),(.25,D(E,hy=-208,fc=27),suave),(.34,D(T,inc=6,x=90,y=-90,fh=(215,-560),fc=-70),sai),(.44,T,sai),(.485,D(T,inc=12,x=262,y=-70,fh=(335,-420),fc=-8,puxa=20),entra),(.52,I,entra),(.68,D(I,hy=-207,fc=62,puxa=0,forca=12,fase=6),sai),(.82,P(hy=-275,inc=-3,fh=(215,-420),fc=-15,x=140,y=-40,np=(-200,-80),fp=(125,-85),fa=-8,puxa=30,fase=7),suave),(1,F,suave)]
    p=segue(K,t)
    if tipo!="voo": p["y"]*=pulo
    p["x"]*=pulo; return p
def morrer(n,t):
    if t>.725: return BASE|dict(caido=1,x=-50,y=-18*S(math.pi*(t-.725)/.08) if t<.805 else 0)
    A=parado(n,0); G=BASE|dict(hx=-45,hy=-262,inc=-17,cx=-10,cab=-9,np=(-235,-62),fp=(120,-85),fa=-22,nh=(-262,-450),fh=(225,-470),fc=-38,puxa=30,fase=1.5,forca=20,saia=-8,x=-55); J=BASE|dict(hx=-20,hy=-125,inc=16,cy=14,cab=11,np=(-205,-40),na=78,fp=(75,-62),qd=(-45,35),nh=(-125,-150),fh=(185,-170),fc=38,puxa=20,fase=5,x=-60)
    return segue([(0,A,suave),(.10,G,sai),(.26,G|dict(x=-75,inc=-13,fase=3),suave),(.46,J,entra),(.62,J|dict(inc=20,cab=15,hy=-118,fase=6.5),suave),(.725,J|dict(inc=48,cab=13,hx=20,hy=-110,nh=(120,-70),fh=(300,-100),fc=26,fase=7.2,puxa=-60,x=-50),entra)],t)
def pose(n,acao,t):
    p=dict(dict(parado=parado,correr=correr,atacar=atacar,morrer=morrer)[acao](n,t)); a,b=MAO.get(n,((0,0),(0,0))); p["nh"]=(p["nh"][0]+a[0],p["nh"][1]+a[1]); p["fh"]=(p["fh"][0]+b[0],p["fh"][1]+b[1]); return p
