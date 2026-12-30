"""Frio, choque, óleo, sangue, água, tornados e o que nasce das combinações, em pixel art. python elementos.py <pasta Resources/Efeitos>"""
import sys,json
import numpy as np, math, random
from PIL import Image, ImageDraw
H=lambda s:tuple(int(s[i:i+2],16) for i in (0,2,4))
R=lambda s:[H(c) for c in s.split()]
GELO=R('1e3f86 2f69bd 4f9be0 8accf4 c9effd ffffff'); VENTO=R('56687c 7f95a8 a9bfca d0e0e4 f4fbfa'); FOGO=R('7a1f1c c23a1c f0701e ffab34 ffe58a fffbe0')
VENENO=R('3f5e10 648c12 8fb818 bcdc2c e6f774'); AGUA=R('1c4c9c 2f78cc 55a8ec a4dcfc ffffff'); OLEO=R('0e0a16 1c1628 30263e 54466a 9484b4'); SANGUE=R('5c0c18 981828 d42c34 ff6c5c'); RAIO=R('3b5bd8 6cc8ff d8f6ff ffffff'); VAPOR=R('8496ac acbccc d2dee6 f8fcfc')
LUZ=np.array([-.5,-.62,.6]); LUZ=LUZ/np.linalg.norm(LUZ)
class Tela:
    def __init__(s,w,h,cx,cy): s.a=np.zeros((h,w,4),np.uint8); s.z=np.full((h,w),-1e9); s.c=(cx,cy); s.Y,s.X=np.mgrid[0:h,0:w].astype(float); s.X+=.5-cx; s.Y+=.5-cy
    def por(s,m,cor,z=0):
        m=m&(z>=s.z); s.a[m,:3]=(cor[m] if isinstance(cor,np.ndarray) else cor); s.a[m,3]=255; s.z=np.where(m,z,s.z)
    def bola(s,x,y,r,rampa,z=None,ach=1.,ruido=0,sem=0):
        dx,dy=(s.X-x)/r,(s.Y-y)/(r*ach); d=dx*dx+dy*dy; m=d<1; nz=np.sqrt(np.clip(1-d,0,1))
        l=dx*LUZ[0]+dy*LUZ[1]+nz*LUZ[2]
        if ruido: l=l+ruido*np.sin(s.X*.55+sem)*np.cos(s.Y*.6+sem*2)
        k=np.clip(((l+.35)/1.3*len(rampa)).astype(int),0,len(rampa)-1); s.por(m,np.array(rampa,np.uint8)[k],(y if z is None else z)+nz*r*.5)
    def poli(s,pts,cor,z=0):
        im=Image.new('1',s.a.shape[1::-1]); ImageDraw.Draw(im).polygon([(x+s.c[0],y+s.c[1]) for x,y in pts],fill=1); s.por(np.array(im),cor,z)
    def linha(s,pts,cor,w=1,z=0):
        im=Image.new('1',s.a.shape[1::-1]); ImageDraw.Draw(im).line([(x+s.c[0],y+s.c[1]) for x,y in pts],fill=1,width=w); s.por(np.array(im),cor,z)
    def cristal(s,x,y,ang,comp,larg,z=None,r=GELO):
        z=y if z is None else z; d=np.array([math.sin(ang),-math.cos(ang)]); n=np.array([d[1],-d[0]])*-1; b=np.array([x,y],float); p=lambda u,v:tuple(b+d*comp*u+n*larg*v)
        s.poli([p(0,-.5),p(.68,-.5),p(1,-.05),p(.72,.12),p(0,.12)],r[4],z); s.poli([p(0,.12),p(.72,.12),p(1,-.05),p(.66,.5),p(0,.5)],r[2],z)
        s.poli([p(0,.3),p(.68,.3),p(.66,.5),p(0,.5)],r[1],z); s.linha([p(.05,-.28),p(.62,-.28)],r[5],1,z); s.linha([p(.68,-.5),p(1,-.05),p(.66,.5)],r[3],1,z)
    def gota(s,x,y,g,r,z=50):
        s.bola(x,y,g,r,z); s.poli([(x-g*.7,y-g*.4),(x,y-g*2.3),(x+g*.7,y-g*.4)],r[-2],z-1)
    def img(s): return Image.fromarray(s.a)
    def contorno(s,cor):
        o=s.a[...,3]>0; v=np.zeros_like(o); v[1:]|=o[:-1]; v[:-1]|=o[1:]; v[:,1:]|=o[:,:-1]; v[:,:-1]|=o[:,1:]; m=v&~o; s.a[m,:3]=cor; s.a[m,3]=255
def poca(t,rx,ry,r,f=0,y=0,sem=0):
    a=np.arctan2(t.Y-y,t.X*ry/rx); d=np.hypot(t.X/rx,(t.Y-y)/ry); b=1+.12*np.sin(a*3+sem)+.07*np.sin(a*7+sem*2)
    t.por(d<b,r[0],-60); t.por(d<b*.88,r[1],-59); g=np.hypot((t.X+rx*.25)/(rx*.45),(t.Y-y+ry*.3)/(ry*.35)); t.por((g<1)&(g>.55)&(d<b*.8),r[-1],-58)
    w=(f%1); t.por((np.abs(d-w*.85)<.07)&(d<b*.85),r[2],-58)
def raio(t,a,b,rng,amp=6,n=7,w=3,z=60):
    a,b=np.array(a,float),np.array(b,float); q=np.array([-(b-a)[1],(b-a)[0]]); q=q/(np.linalg.norm(q)+1e-6)
    p=[tuple(a+(b-a)*i/n+q*(0 if i in(0,n) else rng.uniform(-amp,amp))) for i in range(n+1)]
    t.linha(p,RAIO[0],w+2,z); t.linha(p,RAIO[1],w,z+1); t.linha(p,RAIO[3],max(1,w-2),z+2); return p
def tornado(f,n,rampa,resto,A=118):
    t=Tela(150,150,75,132); fase=2*math.pi*f/n; mei=lambda h:7+30*h**1.25; cen=lambda h:7*math.sin(h*4.2+fase)*h
    hs=np.linspace(0,1,A*3)[:,None]; th=np.linspace(-math.pi/2,math.pi/2,420)[None]; r=7+30*hs**1.25; c=7*np.sin(hs*4.2+fase)*hs
    for lado,z in((-1,-20),(1,20)): # anéis deitados: a frente desce, o fundo sobe
        ang=th if lado>0 else math.pi-th; v=np.sin(ang*2+fase*2+hs*19)+.45*np.sin(ang*3-fase*3+hs*31); v=v-.9*np.clip((hs-.86)/.14,0,1)*(1+np.sin(ang*3+fase*3))
        X=(c+np.sin(th)*r+t.c[0]).astype(int); Y=(-hs*A+lado*np.cos(th)*r*.24+t.c[1]).astype(int)
        luz=(np.cos(th+.7)*.55+.33+.28*v)*(1 if lado>0 else .45); k=np.clip((luz*len(rampa)).astype(int),0,len(rampa)-1)
        ok=(v>(-.35 if lado>0 else .1))&(X>=0)&(X<150)&(Y>=0)&(Y<150); X,Y,k=(np.broadcast_to(q,v.shape)[ok] for q in(X,Y,k)); t.a[Y,X,:3]=np.array(rampa,np.uint8)[k]; t.a[Y,X,3]=255; t.z[Y,X]=z
    t.contorno(tuple(int(c*.55) for c in rampa[0]))
    rng=random.Random(3)
    for i in range(16): # o que ele carrega, girando
        h=rng.uniform(.08,1); a=rng.uniform(0,6.28)+fase*(1 if i%2 else 2); r=mei(h)*rng.uniform(1.05,1.3); x,z=cen(h)+math.sin(a)*r,math.cos(a)*30; t.bola(x,-h*A+math.cos(a)*r*.22,rng.choice((1.6,2.2,3)),resto,z)
    for i in range(9):
        a=i*.7+fase; t.bola(math.sin(a)*(17+i%3*4),math.cos(a)*7-2,3.5+i%3*1.6,rampa[:4] if resto is not FOGO else FOGO[2:],math.cos(a)*30+25)
    return t.img(),t.c
def desenhos():
    D={}
    def pega(nome,n,w,h,c,fn):
        q=[]
        for f in range(n): t=Tela(w,h,*c); fn(t,f,n); q.append((t.img(),t.c))
        D[nome]=q
    def floco(t,x,y,g,z=60):
        for a in range(3): d=(math.cos(a*math.pi/3+.5236)*g,math.sin(a*math.pi/3+.5236)*g); t.linha([(x-d[0],y-d[1]),(x+d[0],y+d[1])],GELO[5],1,z)
        t.bola(x,y,1.3,GELO[4:],z+1)
    def frio(t,f,n):
        for i,(x,a,c) in enumerate(((-17,-.5,9),(-11,-.15,14),(13,.2,13),(18,.55,8),(3,.05,8))): t.cristal(x,4+(i%2)*2,a,c,6)
        for i in range(5): p=(f/n+i*.37)%1; floco(t,-22+i*11+3*math.sin(p*6.28+i),-64+p*60,3 if i%2 else 2.4)
    pega('frio',8,64,84,(32,74),frio)
    def gelado(t,f,n):
        rng=random.Random(5)
        for x,y,a,c,l in((-20,-3,-.35,34,13),(20,-3,.33,36,13),(-9,-4,-.12,56,16),(11,-4,.1,52,15),(0,3,0,40,17),(-15,5,-.25,24,12),(15,5,.28,22,12),(-26,3,-.7,16,8),(27,3,.7,15,8)): t.cristal(x,y,a,c,l)
        t.contorno((24,44,96)); p=[(-9,-40),(3,-20),(14,-34),(-14,-14)][f%4]
        for d in((0,0),(1,0),(2,0),(-1,0),(-2,0),(0,1),(0,2),(0,-1),(0,-2)): t.por((np.abs(t.X-p[0]-d[0])<.6)&(np.abs(t.Y-p[1]-d[1])<.6),(255,255,255),99)
    pega('gelado',4,84,84,(42,72),gelado)
    def choque(t,f,n):
        rng=random.Random(f*7+1)
        for i in range(3): a=rng.uniform(0,6.28); r=lambda:rng.uniform(17,25); raio(t,(math.cos(a)*r(),-32+math.sin(a)*28),(math.cos(a+1.5)*r(),-32+math.sin(a+1.5)*28),rng,5,5,3)
        for i in range(4): t.bola(rng.uniform(-24,24),rng.uniform(-62,2),1.6,RAIO[1:],70)
    pega('choque',6,72,84,(36,72),choque)
    def oleo(t,f,n):
        poca(t,28,11,OLEO,f/n,3,1)
        for i in range(4): p=(f/n+i*.6)%1; t.gota(-15+i*10,-34+p*34,2.6,OLEO[1:])
        for i in range(3): p=(f/n+i*.33)%1; t.bola(-13+i*13,2+i%2*3,1+2.6*p,OLEO[2:],10)
    pega('oleo',8,72,64,(36,46),oleo)
    def sangra(t,f,n):
        poca(t,14,5,SANGUE[:3]+[SANGUE[3]],0,4,2)
        for i in range(5): p=(f/n+i*.2)%1; s=-1 if i%2 else 1; t.gota(s*(5+13*p+i),-30-18*p+48*p*p*1.4,2.2 if i%2 else 1.7,SANGUE)
    pega('sangra',8,60,72,(30,58),sangra)
    def molhado(t,f,n):
        poca(t,22,8,AGUA,f/n,3,0)
        for i in range(6): p=(f/n+i*.43)%1; t.gota(-20+i*8,-54+p*54,2.3 if i%2 else 1.8,AGUA)
    pega('molhado',8,60,80,(30,66),molhado)
    for nome,r,c in(('tornado',VENTO,R('6a4c34 9a7650 c8a878')),('tornadofogo',FOGO[:5],FOGO),('tornadoveneno',VENENO,VENENO)): D[nome]=[tornado(f,12,r,c) for f in range(12)]
    def estilhaco(t,f,n):
        rng=random.Random(9); p=(f+1)/n; al=1-(1-p)**2.2
        if f<2: t.por(np.hypot(t.X/(26+f*22),(t.Y+20)/(24+f*14))<1,GELO[5],-5)
        d=np.hypot(t.X/(20+66*al),t.Y/(10+33*al)); t.por((d<1)&(d>1-.13*(1-p)),GELO[4],-40)
        for i in range(26):
            a=i*2.4+rng.random(); v=rng.uniform(.45,1); g=rng.uniform(14,27)*(1-p*.75); x,y=math.cos(a)*78*v*al,math.sin(a)*36*v*al-24*(1-p)-rng.uniform(16,42)*4*p*(1-p); t.cristal(x,y,a+p*5*rng.choice((-1,1)),g,g*.42,y)
    pega('estilhaco',10,190,130,(95,76),estilhaco)
    def vapor(t,f,n):
        rng=random.Random(4); p=f/n
        for i in range(15): q=min(1,max(0,p*1.35-i*.022)); r=(4+11*math.sin(min(1,q*1.5)*1.57))*(1-max(0,q-.55)*2.1); r>1 and t.bola(rng.uniform(-24,24)*(.5+q),-q*62+rng.uniform(-10,4),r*rng.uniform(.75,1.15),VAPOR,i,.9,.12,i)
    pega('vapor',12,110,110,(55,92),vapor)
    def atordoa(t,f,n): # estouro do raio
        rng=random.Random(f); p=f/n
        for i in range(7): a=i*.9+f*.3; r=12+34*p; raio(t,(math.cos(a)*r*.4,-24+math.sin(a)*r*.35),(math.cos(a)*r,-24+math.sin(a)*r*.8),rng,4,4,3)
        if f<2: t.bola(0,-24,15-f*5,RAIO[1:],80)
    pega('estalo',6,110,96,(55,72),atordoa)
    def faisca(t,f,n): raio(t,(0,0),(95,0),random.Random(f*5+2),7,9,3)
    pega('raio',4,98,28,(1,14),faisca)
    return D
if __name__=='__main__':
    x=y=1; h=0; L=[]; W=2048
    for n,i,(px,py) in sorted(((f'{n}_q{k:02}',i,p) for n,q in desenhos().items() for k,(i,p) in enumerate(q)),key=lambda t:-t[1].height):
        a=i.getbbox() or (0,0,1,1); c=i.crop(a) # só o que tem desenho
        if x+c.width+1>W: x=1; y+=h+2; h=0
        L.append((c,dict(nome=n,x=x,y=y,w=c.width,h=c.height,pivoX=round(px-a[0],2),pivoY=round(py-a[1],2)))); h=max(h,c.height); x+=c.width+2
    E=Image.open(sys.argv[1]+'/efeitos.png').convert('RGBA'); x=1; y+=h+2; h=0
    for s in json.load(open(sys.argv[1]+'/efeitos.json'))['sprites']: # ícones de habilidade que vêm da folha das torres
        if s['nome'] in('gas_q05','queima_q02'):
            c=E.crop((s['x'],s['y'],s['x']+s['w'],s['y']+s['h'])); c=c.crop(c.getbbox()); L.append((c,dict(nome='icone_'+s['nome'][:-4],x=x,y=y,w=c.width,h=c.height,pivoX=c.width/2,pivoY=c.height/2))); x+=c.width+2; h=max(h,c.height)
    F=Image.new('RGBA',(W,y+h+1))
    for c,s in L: F.paste(c,(s['x'],s['y']))
    assert set(np.unique(np.array(F)[...,3]))<={0,255}
    F.save(sys.argv[1]+'/elementos.png',optimize=True); json.dump(dict(pixelsPorUnidade=32,sprites=[s for _,s in L]),open(sys.argv[1]+'/elementos.json','w'),separators=(',',':')); print(F.size,len(L))
