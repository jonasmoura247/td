"""Desenhos dos poderes no mapa: bomba caindo, boca do túnel e poça de gosma (a poça de óleo em verde)."""
import json,math,os
from PIL import Image
from icones import X,sc,luzp,R as P,D
from corta import reduz as red
GOSMA=P('4a8c18 78c024 b0e838 e4ff84')
E=D+'/../../../../TD/Assets/Resources/Efeitos/'; j=json.load(open(E+'tiros.json')); tiros=Image.open(E+'tiros.png').convert('RGBA')
def corta(n,w):
    i=Image.fromarray(sc.reduz(X[n].convert('RGBA'),w)); return i.crop(i.getbbox())
L=[]; b=corta('bomba',30)
for k in range(4): i=b.rotate(-90*k,expand=True); L.append((f'bomba_q{k:02}',i,i.width//2,i.height//2))
t=corta('tunel',84); L.append(('tunel_q00',t,t.width//2,t.height-8))
def alto(n,h,r=0):
    i=X[n].convert('RGBA'); i=i.crop(i.getbbox()); i=i.rotate(r,expand=True,resample=0); i=i.crop(i.getbbox()); i=red(i,max(1,round(i.width*h/i.height)),h,.3); i=i if isinstance(i,Image.Image) else Image.fromarray(i); return i.crop(i.getbbox())
i=alto('flecha',40,180); L.append(('flecha_q00',i,i.width//2,i.height-3))
i=alto('escudo',62); L.append(('muro_q00',i,i.width//2,i.height-6))
i=alto('mais',22); L.append(('cura_q00',i,i.width//2,i.height//2))
for n,d,h in(('raiz','raiz',58),('gota','gota_agua',20),('marca','alvo_r',30),('barril','barril',50),('obra','estrela',34)): i=alto(d,h); L.append((n+'_q00',i,i.width//2,i.height-(4 if h>40 else h//2)))
def racha(k,W=200,H=108):
    import random; from PIL import ImageDraw; r=random.Random(7); i=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(i); T=[]
    for b in range(7):
        a=b*math.tau/7+r.uniform(-.25,.25); x,y=W/2,H/2; p=[(x,y)]
        for s in range(6): a+=(-1)**(s+b)*r.uniform(.4,1.1); x+=math.cos(a)*17; y+=math.sin(a)*9; p.append((x,y))
        p=p[:3+2*k]; T.append(p)
        if k: q=p[2]; T.append([q,(q[0]+math.cos(a+1)*18,q[1]+math.sin(a+1)*9)])
    for cor,dy,g in (((214,176,120,255),2,1),((74,44,30,255),0,1),((30,16,16,255),0,0)):
        for p in T:
            for s in range(len(p)-1): w=max(1,(6 if g else 4)-s); d.line([(p[s][0],p[s][1]+dy),(p[s+1][0],p[s+1][1]+dy)],fill=cor,width=w)
    return i
for k in range(3): i=racha(k); L.append((f'racha_q{k:02}' if k<2 else 'rachada_q00',i,100,54))
b=corta('bala',26)
for k in range(4): i=b.rotate(-90*k,expand=True); L.append((f'balaca_q{k:02}',i,i.width//2,i.height//2))
for s in j['sprites']:
    if s['nome'].startswith('poca_q'): L.append((s['nome'].replace('poca','gosma'),luzp(tiros.crop((s['x'],s['y'],s['x']+s['w'],s['y']+s['h'])),GOSMA),s['pivoX'],s['pivoY']))
W=4*180; f=Image.new('RGBA',(W,400)); x=y=1; alto=0; R=[]
for n,i,px,py in L:
    if x+i.width+1>W: x,y,alto=1,y+alto+2,0
    f.paste(i,(x,y)); R.append(dict(nome=n,x=x,y=y,w=i.width,h=i.height,pivoX=px,pivoY=py)); x+=i.width+2; alto=max(alto,i.height)
f=f.crop((0,0,W,y+alto+1)); assert set(f.getchannel('A').tobytes())<={0,255}
f.save(E+'poderes.png'); json.dump(dict(pixelsPorUnidade=32,sprites=R),open(E+'poderes.json','w'),separators=(',',':')); print(len(R),f.size,t.size,b.size)
