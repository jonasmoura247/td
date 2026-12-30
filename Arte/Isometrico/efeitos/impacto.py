"""Sopro do dragão e o que sai do corpo quando o golpe pega, em pixel art. python impacto.py <pasta Resources/Efeitos>"""
import sys,json,math,random
import numpy as np
from PIL import Image
from elementos import Tela,GELO,SANGUE,VENENO,FOGO,R
# corpo -> (cores, forma do pedaço, deixa mancha no chão)
CORPOS=dict(sangue=(SANGUE,'gota',1),gosma=(R('2c4a10 4c7c14 86b81c c4e444'),'gota',1),osso=(R('5c4a3c 94806a cbb898 f4ecd4'),'lasca',0),pedra=(R('2c2a34 504e5c 7e7e8c b4b4bc'),'lasca',0),
    madeira=(R('2e1a10 5a3820 8c5e34 c89a5c'),'lasca',0),gelo=(GELO[1:],'lasca',0),brasa=(FOGO,'gota',0),sombra=(R('2a1c48 50348c 8a64d0 ccb0fc'),'gota',0))
def fio(t,x,y,a,c,l,r,z):
    d=(math.cos(a)*c,math.sin(a)*c); n=(-math.sin(a)*l,math.cos(a)*l); t.poli([(x-d[0],y-d[1]),(x+n[0],y+n[1]),(x+d[0],y+d[1]),(x-n[0],y-n[1])],r[1],z); t.linha([(x-d[0],y-d[1]),(x+n[0]*.4,y+n[1]*.4),(x+d[0],y+d[1])],r[-1],1,z+1)
def batida(rampa,forma,n,forte):
    """jorro para a direita (o jogo vira); forte = golpe grande ou morte"""
    W,H,cx,cy=(150,120,46,70) if forte else (92,76,26,44); Q=[]; k=1.7 if forte else 1.; N=26 if forte else 11
    for f in range(n):
        t=Tela(W,H,cx,cy); rng=random.Random(11 if forte else 7); p=(f+.6)/n
        if f<2: # o estalo do golpe
            for i in range(7): a=i*.897+.3; c=(15-f*6)*k*(1 if i%2 else .6); t.poli([(math.cos(a+.3)*3*k,math.sin(a+.3)*3*k),(math.cos(a)*c,math.sin(a)*c),(math.cos(a-.3)*3*k,math.sin(a-.3)*3*k)],(255,250,232),90)
            t.bola(0,0,(5-f*1.5)*k,[rampa[-1],(255,250,232)],91)
        for i in range(N):
            a=rng.gauss(-.45,.62); v=rng.uniform(16,46)*k; g=rng.uniform(1.6,3.8)*(1.25 if forte else 1)*(1-max(0,p-.45)*1.5); x=math.cos(a)*v*(1-(1-p)**1.8); y=math.sin(a)*v*(1-(1-p)**1.8)+44*k*p*p*.8
            if g<.7: continue
            if forma=='gota':
                vx,vy=math.cos(a)*v*(1-p)**.8,math.sin(a)*v*(1-p)**.8+62*k*p*.8; c=min(1,11*k/(math.hypot(vx,vy)+1e-6))*(.35+.65*(1-p)) # cauda para trás do voo
                for j in range(5,-1,-1): u=j/5; t.bola(x-vx*c*u*.8,y-vy*c*u*.8,max(.6,g*(.78-.62*u)),rampa[:-1] if j else rampa,40+i-u)
            else: fio(t,x,y,a+p*6*rng.choice((-1,1)),g*1.7,g*.8,rampa,40+i)
        if f<n-2: t.contorno(tuple(int(c*.6) for c in rampa[0]))
        Q.append((t.img(),t.c))
    return Q
def mancha(rampa,n=8):
    """cai, espalha, fica e seca: some encolhendo, sem transparência"""
    Q=[]
    for f in range(n):
        t=Tela(56,30,28,15); rng=random.Random(3); k=(.55,.9,1,1,1,.86,.62,.34)[f]
        for i in range(9): a=i*.7; d=rng.uniform(.0,1); x,y=math.cos(a)*15*d,math.sin(a)*6*d; rx=rng.uniform(4,9)*k; t.por(((t.X-x)/rx)**2+((t.Y-y)/(rx*.45))**2<1,rampa[0],0)
        for i in range(5): a=i*1.3+.4; x,y=math.cos(a)*22,math.sin(a)*9; r=rng.uniform(1.2,2.6)*k; t.por(((t.X-x)/r)**2+((t.Y-y)/(r*.6))**2<1,rampa[0],0)
        m=t.a[...,3]>0; i2=m&np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,2,1)&np.roll(m,-2,1); t.a[i2,:3]=rampa[1]
        if f<5: t.por((((t.X+6)/5*1.)**2+((t.Y+2.5)/1.2)**2<1)&i2,rampa[-1],1)
        Q.append((t.img(),t.c))
    return Q
def desenhos():
    D={}
    q=[]
    for f in range(10): # nuvem do sopro: nasce fina na boca, cresce e se desfaz
        t=Tela(56,56,28,28); rng=random.Random(5); p=f/9; r=3.2+11*p**.8; furo=max(0,p-.62)/.38
        for i in range(9): a=i*.7+p*1.4; d=r*.72*(i>0); s=r*rng.uniform(.42,.66)*(1-furo*rng.uniform(.5,1.05)); s>.9 and t.bola(math.cos(a)*d,math.sin(a)*d,s,GELO[2:] if i%3 else GELO[3:],i,1,.10,i)
        q.append((t.img(),t.c))
    D['sopro']=q; q=[]
    for f in range(4): t=Tela(30,14,15,7); c=(8,11,12,9)[f]; t.poli([(-c,0),(-c*.3,-3),(c,0),(-c*.3,3)],GELO[3],0); t.poli([(-c*.8,0),(-c*.3,-2),(c*.8,0)],GELO[5],1); t.contorno(GELO[0]); q.append((t.img(),t.c))
    D['lascagelo']=q
    for nome,(r,forma,chao) in CORPOS.items():
        D['bate_'+nome]=batida(r,forma,8,False); D['jorra_'+nome]=batida(r,forma,10,True)
        if chao: D['mancha_'+nome]=mancha(r)
    return D
def grava(D,pasta,nome,W=2048):
    x=y=1; h=0; L=[]
    for n,i,(px,py) in sorted(((f'{n}_q{k:02}',i,p) for n,q in D.items() for k,(i,p) in enumerate(q)),key=lambda t:-t[1].height):
        a=i.getbbox() or (0,0,1,1); c=i.crop(a)
        if x+c.width+1>W: x=1; y+=h+2; h=0
        L.append((c,dict(nome=n,x=x,y=y,w=c.width,h=c.height,pivoX=round(px-a[0],2),pivoY=round(py-a[1],2)))); h=max(h,c.height); x+=c.width+2
    F=Image.new('RGBA',(W,y+h+1))
    for c,s in L: F.paste(c,(s['x'],s['y']))
    assert set(np.unique(np.array(F)[...,3]))<={0,255}
    F.save(f'{pasta}/{nome}.png',optimize=True); json.dump(dict(pixelsPorUnidade=32,sprites=[s for _,s in L]),open(f'{pasta}/{nome}.json','w'),separators=(',',':')); print(F.size,len(L))
if __name__=='__main__': grava(desenhos(),sys.argv[1],'impacto')
