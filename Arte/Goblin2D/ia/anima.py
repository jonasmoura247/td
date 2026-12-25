import math
from corpo import BASE
S=math.sin; TAU=2*math.pi; P=lambda **k:BASE|k
suave=lambda t:t*t*(3-2*t); sai=lambda t:1-(1-t)**3; entra=lambda t:t**3
def mis(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b)) if isinstance(a,tuple) else a if isinstance(a,str) else a+(b-a)*t
def segue(ch,t):
    for (t0,a,_),(t1,b,c) in zip(ch,ch[1:]):
        if t<=t1: u=c((t-t0)/(t1-t0)); return {k:mis(a[k],b[k],u) for k in a}
    return dict(ch[-1][1])
def parado(t):
    f=t*TAU; b=S(f); return P(hy=-268+7*b,inc=2+1.6*b,cy=4*S(f-.7),cab=1.2*S(f-.9),nh=(-188+3*S(f-1),-298+10*S(f-.8)),fh=(212,-355+11*S(f-.8)),fc=4*S(f-1.2),fase=f,forca=16,saia=1.2*S(f-1))
def correr(t):
    f=t*TAU; s=math.cos(f+.4)
    def pe(f):
        u=(f/TAU)%1
        if u<.42: return (150-300*u/.42,-62.),(-22*(1-u/.08) if u<.08 else 0)+max(0,u-.26)*330
        v=(u-.42)/.58; return (-150+300*suave(v),-62-135*S(math.pi*v)**.85),52*(1-v)**1.1-22*v
    (a,aa),(b,ba)=pe(f),pe(f+math.pi)
    return P(hx=0,hy=-272-26*abs(S(f+.9)),inc=17+2*S(2*f),cy=7*S(2*f-.6),cab=-3,np=a,na=aa,fp=b,fa=ba,qd=(-34,24),nh=(-60-135*s,-395-30*abs(s)),fh=(225+75*s,-385-25*s),fc=-18-16*s,fase=2*f,forca=15,puxa=-55,saia=9+7*S(2*f))
A0=parado(0)
ENC=P(hx=-45,hy=-205,inc=13,cy=8,cab=5,nh=(-215,-250),fh=(150,-235),fc=22,puxa=-25,fase=1)
TOP=P(hx=-5,hy=-290,inc=-13,cab=-5,np=(-165,-135),na=48,fp=(95,-120),fa=-18,qd=(-45,30),nh=(-225,-420),fh=(178,-628),fc=-104,cara="grito",puxa=75,fase=2.2,saia=-8,x=205,y=-150)
IMP=P(hx=5,hy=-208,inc=29,cy=10,cab=7,np=(-240,-62),na=16,fp=(175,-62),nh=(-150,-330),fh=(312,-196),fc=58,cara="grito",puxa=-75,fase=4,forca=22,saia=10,x=300)
ATACAR=[(0,A0,suave),(.15,ENC,sai),(.25,ENC|dict(hy=-198,fc=27),suave),(.34,TOP|dict(inc=6,x=90,y=-90,np=(-215,-85),fh=(215,-560),fc=-70),sai),(.44,TOP,sai),(.485,TOP|dict(inc=12,x=262,y=-70,fh=(335,-420),fc=-8,puxa=20),entra),(.52,IMP,entra),(.68,IMP|dict(hy=-203,fc=62,puxa=0,forca=12,cara="cab",fase=6),sai),
 (.80,P(hy=-285,inc=-3,np=(-190,-100),na=20,fp=(120,-110),fa=-15,fh=(215,-420),fc=-15,x=140,y=-75,puxa=40,fase=7),suave),(.90,ENC|dict(x=0,fase=8.2,puxa=25,hy=-225,hx=-20),entra),(1,A0|dict(fase=TAU+0.),suave)]
DOR=P(hx=-45,hy=-262,inc=-17,cx=-10,cab=-9,np=(-235,-62),fp=(120,-85),fa=-22,nh=(-262,-450),fh=(225,-470),fc=-38,cara="dor",puxa=30,fase=1.5,forca=20,saia=-8,x=-55)
DANO=[(0,A0,suave),(.16,DOR,sai),(.45,DOR|dict(inc=-12,x=-70,fase=3),suave),(.72,ENC|dict(x=-35,fase=4.5,fh=(200,-330),fc=6),suave),(1,A0|dict(fase=TAU+0.),suave)]
JOE=P(hx=-20,hy=-118,inc=16,cy=16,cab=13,np=(-205,-40),na=78,fp=(75,-62),fa=0,qd=(-45,35),nh=(-125,-130),fh=(175,-150),fc=38,cara="dor",puxa=20,fase=5,x=-60)
MORRER=[(0,A0,suave),(.10,DOR,sai),(.26,DOR|dict(x=-75,inc=-13,fase=3),suave),(.46,JOE,entra),(.62,JOE|dict(inc=20,cab=18,hy=-112,fase=6.5),suave),(.72,JOE|dict(inc=52,cab=16,hx=20,hy=-105,nh=(120,-60),fh=(300,-90),fc=26,fase=7.2,puxa=-60,x=-50),entra),(1,JOE|dict(caido=1),suave)]
DUR=dict(parado=1.2,correr=.62,atacar=1.35,dano=.55,morrer=1.7)
def pose(n,t):
    if n=="morrer" and t>.725: return BASE|dict(caido=1,x=-50,y=-18*S(math.pi*(t-.725)/.08) if t<.805 else 0)
    return dict(parado=parado,correr=correr,atacar=lambda t:segue(ATACAR,t),dano=lambda t:segue(DANO,t),morrer=lambda t:segue(MORRER,t))[n](t)
