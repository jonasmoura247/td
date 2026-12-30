"""Peças desenhadas para os ícones: cada uma é uma silhueta inflada, com luz de cima e da esquerda. pecas.PC = {nome: imagem grande}"""
import math,random,numpy as np
from PIL import Image,ImageDraw
R=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],float)
FERRO=R('2a2c3c 4a5068 78809a a8b2c4 dce4ee'); PAU=R('3a1f18 5e3422 86502e b07844 d4a468'); OURO=R('6e3410 a85c14 dc941c f8cc44 fff2a0'); PEDRA=R('32323e 50525e 767a84 a0a4a8 ccd0cc')
FOGO=R('8c1e14 d2441a f47e20 ffb83c ffec94'); VENENO=R('2c4a0c 4c7c10 7eb01a b4dc34 ecfa90'); OLEO=R('0c0812 1c1628 32284a 54467a 9c8cc8'); SANGUE=R('4c0a16 8a1420 c82430 ee5048 ffa088'); AGUA=R('16387c 2464b4 46a0e4 8cd4fa ecfcff')
GELO=R('24509c 3f86d0 74bcf0 b4e8fc ffffff'); FOLHA=R('163c1c 246426 429234 78c044 c0e878'); RAIO=R('b46410 f0a01c ffd23c fff088 ffffff'); VENTO=R('4a6a78 7498a4 a4c6cc d2e8ea ffffff'); COURO=R('3c2018 643420 8e5030 b87848 deaa74')
AZUL=R('16285c 22448c 3468bc 5c94e0 a8d0fc'); FUMO=R('3c3450 5c5276 8478a0 b0a4c8 dcd4ec'); NEGRO=R('121220 24263a 3c4058 646c88 a4b0c8'); OSSO=R('5c4630 947850 c8b080 eadcb0 fffbe6'); VERDE=R('1c4424 2c7030 48a03c 80cc50 c8f090'); ROXO=R('2c1450 50248c 7c40c0 ac78ec e0c4ff'); AMBAR=R('7c3408 b85c0c ec9418 ffc848 fff4b0')
N=200; L=np.array([-.55,-.68,.5]); L/=np.linalg.norm(L)
def borra(m,b):
    k=np.exp(-.5*(np.arange(-int(3*b),int(3*b)+1)/b)**2); k/=k.sum(); f=lambda v:np.convolve(v,k,'same')
    return np.apply_along_axis(f,0,np.apply_along_axis(f,1,m.astype(float)))
class P:
    def __init__(s): s.a=np.zeros((N,N,4),float)
    def mascara(s,f): m=Image.new('L',(N,N)); f(ImageDraw.Draw(m)); return m
    def vol(s,f,r,b=9,k=1.,al=0,sombra=0):
        m=s.mascara(f); M=np.array(m)>127; h=borra(M,b)*b*2.2*k; gy,gx=np.gradient(h); n=np.dstack([-gx,-gy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
        l=(n@L-L[2])*1.15+.5+al; q=np.clip((l*len(r)).astype(int),0,len(r)-1); s.a[M,:3]=r[q][M]; s.a[M,3]=255; return s
    def pol(s,p,r,b=9,k=1.,al=0): return s.vol(lambda d:d.polygon([(x*2,y*2) for x,y in p],fill=255),r,b,k,al)
    def ov(s,x,y,rx,ry,r,b=9,k=1.,al=0): return s.vol(lambda d:d.ellipse(((x-rx)*2,(y-ry)*2,(x+rx)*2,(y+ry)*2),fill=255),r,b,k,al)
    def lin(s,p,w,r,b=None,k=1.,al=0):
        def f(d):
            q=[(x*2,y*2) for x,y in p]; d.line(q,fill=255,width=round(w*2),joint='curve')
            for x,y in(q[0],q[-1]): d.ellipse((x-w,y-w,x+w,y+w),fill=255)
        return s.vol(f,r,b or max(2,w*.7),k,al)
    def fura(s,f): M=np.array(s.mascara(f))>127; s.a[M]=0; return s
    def cor(s,f,c): M=(np.array(s.mascara(f))>127)&(s.a[...,3]>0); s.a[M,:3]=c; return s
    def linha(s,p,w,c): return s.cor(lambda d:d.line([(x*2,y*2) for x,y in p],fill=255,width=round(w*2),joint='curve'),c)
    def img(s): i=Image.fromarray(s.a.astype(np.uint8)); return i.crop(i.getbbox())
def curva(f,a,b,n=40): return [f(a+(b-a)*i/n) for i in range(n+1)]
def arco(x,y,rx,ry,a,b): return curva(lambda t:(x+rx*math.cos(math.radians(t)),y+ry*math.sin(math.radians(t))),a,b)
def estrela(x,y,n,r1,r2,g=0,ry=1): return [(x+math.sin(math.pi*i/n+g)*(r1 if i%2==0 else r2),y-math.cos(math.pi*i/n+g)*(r1 if i%2==0 else r2)*ry) for i in range(2*n)]
def gotap(x,y,g): return [(x+g*math.sin(t)*(math.sin(t/2)**1.3),y-g*1.15*math.cos(t)+g*.1) for t in np.linspace(0,2*math.pi,40)]
def gota(r):
    p=P().pol(gotap(50,54,36),r,14); p.lin(arco(48,62,19,20,130,190),4,r[-1:]); return p.img()
def chama(r=FOGO):
    f=lambda e,dy:[(50+(x-50)*e,95+(y-95)*e+dy) for x,y in((50,97),(24,90),(12,68),(20,46),(28,58),(34,34),(50,4),(54,28),(66,40),(72,26),(86,54),(88,72),(76,90))]
    return P().pol(f(1,0),r[1:2],8).pol(f(.78,-1),r[2:3],8).pol(f(.56,-2),r[3:4],8).pol(f(.34,-3),r[4:],8).img()
def explosao(r=FOGO):
    p=P().pol(estrela(50,50,9,49,30,.1),r[:2],8).pol(estrela(50,50,9,40,24,.3),r[2:3],6).pol(estrela(50,50,8,29,18,.1),r[3:4],6).pol(estrela(50,50,7,18,11),r[4:],5); return p.img()
def impacto(): return P().pol(estrela(50,50,8,49,17,.15),RAIO[1:3],5).pol(estrela(50,50,8,34,12,.15),RAIO[3:4],5).ov(50,50,9,9,RAIO[4:],3).img()
def bala(r=NEGRO): p=P().ov(50,50,44,44,r,26,1.6); p.ov(34,32,9,6,r[-1:],4); return p.img()
def bomba():
    p=P().ov(46,60,38,37,NEGRO,24,1.6).ov(32,46,8,5,NEGRO[-1:],3); p.pol([(60,18),(80,32),(72,42),(53,28)],FERRO,4).lin([(70,25),(78,14),(88,16)],4,COURO); p.pol(estrela(90,16,6,13,5),RAIO[2:],3); return p.img()
def barril():
    c=lambda e:[(50-e(t)*1.,8+84*t) for t in np.linspace(0,1,20)]+[(50+e(t),8+84*t) for t in np.linspace(1,0,20)]
    p=P().pol(c(lambda t:26+11*math.sin(math.pi*t)),PAU,14,1.3)
    for x in(-.55,-.12,.32,.72): p.linha([(50+x*(26+11*math.sin(math.pi*t)),8+84*t) for t in np.linspace(.04,.96,16)],1.4,PAU[0])
    for y in(17,34,66,83):
        w=26+11*math.sin(math.pi*(y-8)/84); p.pol([(50-w-1,y-4),(50+w+1,y-4),(50+w+1,y+4),(50-w-1,y+4)],FERRO,4)
    return p.img()
def barril_furado():
    a=barril().resize((130,164)); f=Image.new('RGBA',(N,N)); f.paste(a,(30,0),a); p=P(); p.a=np.array(f).astype(float); p.ov(50,46,6,6,OLEO[:1],2).lin([(50,48),(51,74),(52,88)],8,OLEO,4).ov(50,90,44,9,OLEO,5).ov(36,88,11,2.4,OLEO[-1:],2); return p.img()
def poca(r):
    p=P().vol(lambda d:[d.ellipse([v*2 for v in q],fill=255) for q in((8,40,92,82),(2,52,44,86),(58,34,98,66),(34,60,82,92))],r,8,.9); p.ov(36,54,14,5,r[-1:],2); p.ov(66,70,8,3,r[3:4],2)
    for x,y,g in((58,38,8),(76,48,5),(24,64,6)): p.ov(x,y,g,g*.95,r[1:],4,1.4)
    return p.img()
def bota(r=COURO):
    p=P().pol([(30,6),(64,4),(66,46),(74,58),(94,68),(97,84),(28,84),(26,60)],r,14,1.2).pol([(24,82),(98,82),(98,93),(60,93),(56,88),(48,93),(24,93)],r[:2],4).pol([(26,4),(68,2),(68,17),(27,19)],OSSO,5)
    p.pol([(27,50),(68,46),(70,55),(27,60)],r[:3],4).pol([(44,47),(56,46),(57,58),(45,59)],OURO,3); return p.img()
def escudo(r=AZUL,b=OURO):
    f=lambda e:[(50+(x-50)*e,50+(y-50)*e) for x,y in[(8,12),(28,12),(50,4),(72,12),(92,12),(91,50),(76,78),(50,98),(24,78),(9,50)]]
    p=P().pol(f(1),b,6,1.2).pol(f(.8),r,16,1.1); p.pol([(46,22),(54,22),(54,40),(72,40),(72,48),(54,48),(54,76),(50,82),(46,76),(46,48),(28,48),(28,40),(46,40)],b,3); return p.img()
def muro():
    p=P().pol([(2,28),(2,14),(20,14),(20,26),(34,26),(34,14),(52,14),(52,26),(66,26),(66,14),(84,14),(84,26),(98,26),(98,94),(2,94)],PEDRA[:1],2)
    rnd=random.Random(2)
    for j,y in enumerate(range(28,92,17)):
        x=2-(j%2)*13
        while x<98: a,b=max(3,x+1),min(97,x+25); b-a>4 and p.pol([(a,y),(b,y),(b,y+15),(a,y+15)],PEDRA,4,1.1,rnd.uniform(-.12,.1)); x+=26
    for x in(3,35,67): p.pol([(x,15),(x+16,15),(x+16,27),(x,27)],PEDRA,4,1.1)
    return p.img()
def torre():
    p=P().pol([(26,34),(74,34),(80,96),(20,96)],PEDRA,14,1.1).pol([(16,8),(30,8),(30,18),(42,18),(42,8),(58,8),(58,18),(70,18),(70,8),(84,8),(82,36),(18,36)],PEDRA,6,1.2)
    for x,y,w in((30,46,14),(56,54,15),(28,66,12),(60,76,15),(32,84,14)): p.linha([(x,y),(x+w,y),(x+w,y+7)],1.6,PEDRA[1])
    p.ov(50,52,6,9,NEGRO[:1],2).pol([(40,96),(40,78),(44,71),(50,69),(56,71),(60,78),(60,96)],PAU,4); return p.img()
def coracao(r=SANGUE):
    q=curva(lambda t:(50+2.8*16*math.sin(t)**3,46-2.9*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))),0,2*math.pi,60); p=P().pol(q,r,16,1.4); p.ov(28,30,8,6,r[-1:],3); return p.img()
def mais(r=VERDE): return P().pol([(34,6),(66,6),(66,34),(94,34),(94,66),(66,66),(66,94),(34,94),(34,66),(6,66),(6,34),(34,34)],r,8,1.3).img()
def seta(r=VERDE): return P().pol([(50,4),(94,50),(68,50),(68,96),(32,96),(32,50),(6,50)],r,8,1.3).img()
def alvo(r=SANGUE):
    p=P().ov(50,50,40,40,r,5,1.2).fura(lambda d:d.ellipse((38,38,162,162),fill=255)).ov(50,50,18,18,r,5,1.2).fura(lambda d:d.ellipse((82,82,118,118),fill=255)).ov(50,50,4,4,r[-1:],2)
    for a in range(4): c,s=math.cos(a*math.pi/2),math.sin(a*math.pi/2); p.lin([(50+c*26,50+s*26),(50+c*46,50+s*46)],6,r,3)
    return p.img()
def flecha(pena=SANGUE,ponta=FERRO):
    p=P().lin([(50,20),(50,90)],5,PAU,3).pol([(50,0),(64,27),(50,20),(36,27)],ponta,4,1.3)
    for s in(-1,1): p.pol([(50+s*2,68),(50+s*15,78),(50+s*15,99),(50+s*2,90)],pena,4)
    return p.img()
def ponta(): return P().pol([(50,2),(82,58),(62,54),(62,68),(38,68),(38,54),(18,58)],FERRO,12,1.7).pol([(50,8),(50,60),(24,54)],FERRO[3:],5).pol([(41,66),(59,66),(57,98),(43,98)],PAU,5).pol([(38,68),(62,68),(62,78),(38,78)],COURO,3).img()
def raio(): return P().pol([(58,2),(18,56),(44,56),(32,98),(84,38),(56,38),(76,2)],RAIO[:4],6,1.3).pol([(58,10),(32,50),(50,50),(44,76),(68,44),(48,44),(66,10)],RAIO[4:],3).img()
def luz(r=OURO):
    p=P()
    for i in range(12): a=i*math.pi/6; g=49 if i%2==0 else 38; p.pol([(50+math.cos(a-.11)*17,50+math.sin(a-.11)*17),(50+math.cos(a)*g,50+math.sin(a)*g),(50+math.cos(a+.11)*17,50+math.sin(a+.11)*17)],r[2:4],3)
    return p.ov(50,50,20,20,r[3:],10,1.2).img()
def vento(r=VENTO):
    p=P()
    for y,x1,g,s in((36,66,15,-1),(56,78,16,1),(74,48,11,1)): p.lin([(6,y),(x1,y)]+arco(x1,y+s*g,g,g,-90*s,150*s if s>0 else -150),7,r,4,1.3)
    return p.img()
def linhas(r=VENTO):
    p=P()
    for y,a,b in((14,20,96),(38,2,80),(62,24,98),(84,8,70)): p.lin([(a,y),(b,y)],5,r[2:],3)
    return p.img()
def folha(r=FOLHA):
    p=P().pol([(8,92),(12,50),(34,20),(64,8),(94,6),(92,38),(78,66),(50,86)],r,14,1.4); p.linha([(8,94),(40,60),(88,12)],3,r[-1])
    for a,b in(((32,68),(34,38)),((48,51),(54,22)),((34,66),(64,68)),((50,49),(80,46))): p.linha([a,b],1.8,r[1])
    return p.lin([(4,97),(14,86)],5,PAU,3).img()
def raiz(r=PAU):
    p=P()
    for q,w in(([(50,96),(40,76),(52,58),(38,40),(46,22),(34,6)],15),([(66,96),(76,78),(66,62),(80,44),(74,28),(88,16)],12),([(32,96),(20,82),(28,66),(12,50),(18,34)],11),([(46,60),(60,48),(58,34),(68,24)],7)): p.lin(q,w,r,None,1.5)
    for x,y,e in((40,20,1),(80,46,1),(22,62,-1),(60,40,1)): p.pol([(x,y),(x+e*10,y-8),(x+e*18,y-2),(x+e*8,y+5)],FOLHA,3)
    return p.ov(50,95,48,6,R('2c1c14 4c3220 6c4a2c'),4).img()
def espinho():
    q=curva(lambda t:(50+34*math.sin(t*5.6),94-88*t),0,1,40); p=P()
    for i in range(3,40,5):
        x,y=q[i]; dx,dy=q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]; g=math.hypot(dx,dy); nx,ny=-dy/g,dx/g
        for s in(-1,1): p.pol([(x-dx/g*5,y-dy/g*5),(x+nx*s*19,y+ny*s*19),(x+dx/g*5,y+dy/g*5)],OSSO,3)
    return p.lin(q,10,FOLHA,6,1.4).img()
def floco(r=GELO):
    p=P()
    for i in range(6):
        a=i*math.pi/3; c,s=math.sin(a),-math.cos(a); f=lambda u,v:(50+c*u-s*v,50+s*u+c*v); p.lin([f(6,0),f(44,0)],7,r,4,1.2)
        for u in(24,36): p.lin([f(u,0),f(u+9,11)],5,r,3); p.lin([f(u,0),f(u+9,-11)],5,r,3)
    return p.pol(estrela(50,50,6,17,12),r[2:],5).img()
def adaga(l=FERRO,c=ROXO):
    p=P().pol([(50,1),(61,22),(59,62),(41,62),(39,22)],l,7,1.4).pol([(50,4),(50,62),(42,62),(40,22)],l[3:],3).pol([(26,60),(74,60),(78,68),(56,71),(44,71),(22,68)],OURO,4,1.3).lin([(50,72),(50,88)],10,c,5).ov(50,94,7,6,OURO,4); return p.img()
def olho(r=AMBAR):
    f=lambda e:curva(lambda t:(50+48*e*math.cos(t),50-30*e*math.sin(t)*abs(math.sin(t))**.35),0,2*math.pi,50)
    return P().pol(f(1),COURO,5,1.2).pol(f(.84),OSSO[3:],8).ov(50,50,22,23,r,10,1.3).ov(50,50,7,18,NEGRO[:1],2).ov(42,40,5,5,r[-1:],2).img()
def fumaca(r=FUMO):
    p=P()
    for x,y,g in((24,64,22),(74,66,22),(38,40,22),(64,42,23),(50,68,26),(52,24,15)): p.ov(x,y,g,g*.92,r,12,1.4)
    return p.img()
def capuz(r=ROXO,olhos=AGUA):
    p=P().pol([(50,2),(74,16),(88,48),(98,96),(2,96),(12,48),(26,16)],r,16,1.4).pol([(50,22),(70,38),(72,62),(58,80),(42,80),(28,62),(30,38)],NEGRO[:1],3)
    for s in(-1,1): p.pol([(50+s*5,58),(50+s*19,49),(50+s*18,57),(50+s*8,63)],olhos[3:],2)
    return p.pol([(38,82),(62,82),(56,92),(44,92)],OURO,4).img()
def estilhaco(r=FERRO):
    p=P(); rnd=random.Random(5)
    for i in range(9): a=i*.7; d=rnd.uniform(18,30); g=rnd.uniform(16,24); c,s=math.cos(a),math.sin(a); f=lambda u,v:(50+c*(d+u)-s*v,50+s*(d+u)+c*v); p.pol([f(-g*.6,0),f(0,-7),f(g*.9,-2),f(4,8)],r,4,1.6)
    return p.img()
def engrenagem(r=FERRO):
    q=[]
    for i in range(32): a=i*math.pi/16; g=47 if i%4<2 else 35; q.append((50+math.cos(a)*g,50+math.sin(a)*g))
    return P().pol(q,r,8,1.3).fura(lambda d:d.ellipse((68,68,132,132),fill=255)).img()
def volta(r=RAIO):
    p=P().lin(arco(50,50,38,38,-50,215),10,r,5,1.3); return p.pol([(60,2),(92,12),(68,38)],r,5,1.2).img()
def bigorna():
    return P().pol([(4,24),(30,18),(96,18),(96,36),(78,46),(64,52),(64,66),(82,78),(84,92),(22,92),(24,78),(42,66),(42,54),(24,46),(6,34)],FERRO,9,1.4).pol([(28,18),(96,18),(96,25),(26,25)],FERRO[3:],3).img()
def elmo():
    p=P().pol([(12,92),(10,50),(22,20),(50,6),(78,20),(90,50),(88,92),(64,92),(60,62),(40,62),(36,92)],FERRO,14,1.5).pol([(44,4),(56,4),(58,66),(50,76),(42,66)],OURO,4,1.2).pol([(8,44),(92,44),(92,55),(8,55)],OURO,4,1.2)
    for s in(-1,1): p.pol([(50+s*9,57),(50+s*31,57),(50+s*28,66),(50+s*12,66)],NEGRO[:1],2)
    for x in(16,32,68,84): p.ov(x,49,2.6,2.6,OURO[4:],1)
    return p.img()
def carrinho():
    p=P()
    for x,y,g in((26,34,14),(48,26,17),(72,33,15),(38,38,12),(60,38,13)): p.pol(estrela(x,y,5,g,g*.72,x),OURO,6,1.5)
    p.pol([(6,40),(94,40),(82,78),(18,78)],PAU,8,1.2).pol([(3,36),(97,36),(97,45),(3,45)],FERRO,4).linha([(10,57),(90,57)],1.6,PAU[0]); p.pol([(24,45),(32,45),(36,78),(28,78)],FERRO,3).pol([(68,45),(76,45),(72,78),(64,78)],FERRO,3)
    for x in(30,70): p.ov(x,84,13,13,FERRO,5,1.4).ov(x,84,4,4,OURO,2)
    return p.img()
def veio():
    p=P().pol([(6,70),(14,36),(38,10),(68,8),(90,32),(96,68),(78,92),(24,92)],PEDRA,18,1.3)
    for q in([(16,60),(34,48),(44,56),(62,34),(82,36)],[(30,84),(48,70),(66,74),(84,58)],[(36,22),(48,32)]): p.lin(q,8,OURO,4,1.5)
    return p.pol(estrela(62,34,4,15,4),OURO[4:],2).pol(estrela(38,72,4,10,3),OURO[4:],2).img()
def caneca():
    p=P().lin(arco(74,58,18,18,-80,80),9,FERRO,5,1.3).pol([(16,30),(74,30),(72,94),(18,94)],PAU,14,1.3)
    for x in(31,45,59): p.linha([(x,32),(x,92)],1.5,PAU[0])
    for y in(42,82): p.pol([(15,y),(75,y),(75,y+8),(15,y+8)],FERRO,4)
    for x,y,g in((22,26,13),(40,20,15),(60,24,14),(74,30,8),(20,38,6),(56,36,7)): p.ov(x,y,g,g*.85,OSSO[2:],6,1.4)
    return p.img()
def saco():
    p=P().pol([(38,26),(62,26),(84,52),(92,78),(80,95),(20,95),(8,78),(16,52)],COURO,18,1.3).pol([(30,6),(42,12),(50,4),(58,12),(72,6),(62,26),(38,26)],COURO,5,1.3).pol([(34,24),(66,24),(66,32),(34,32)],SANGUE,4); p.ov(50,64,17,17,OURO,6,1.3).ov(50,64,10,10,OURO[1:3],3); return p.img()
def armadilha():
    p=P().ov(50,66,47,22,FERRO,5,1.3).fura(lambda d:d.ellipse((26,106,174,160),fill=255)).ov(50,68,15,6,COURO,3)
    for i in range(7): x=14+i*12; y=66-21*math.sqrt(max(0,1-((x-50)/47)**2)); p.pol([(x-6,y+4),(x+(50-x)*.12,y-24),(x+6,y+4)],FERRO[1:],4,1.5)
    for i in range(6): x=20+i*12; y=66+20*math.sqrt(max(0,1-((x-50)/47)**2)); p.pol([(x-6,y+2),(x+(50-x)*.1,y-20),(x+6,y+2)],FERRO[1:],4,1.6)
    return p.ov(4,68,6,8,FERRO,4).ov(96,68,6,8,FERRO,4).img()
def mao(r=VERDE):
    p=P()
    for q,w in(([(34,56),(20,34),(22,14)],13),([(44,50),(40,22),(44,4)],13),([(56,50),(60,22),(66,6)],13),([(66,58),(78,36),(84,22)],12)): p.lin(q,w,r,6,1.5)
    p.ov(50,64,24,22,r,14,1.3).lin([(34,72),(16,66),(6,50)],13,r,6,1.5).pol([(36,78),(64,78),(68,98),(32,98)],COURO,8,1.3); return p.pol([(32,80),(68,80),(68,87),(32,87)],OURO,4).img()
def flecha_curva():
    p=P()
    for a in range(180,300,22): p.lin(arco(56,70,48,52,a,a+11),7,VENTO[2:],3)
    return p.pol([(98,52),(66,46),(76,34),(80,12)],GELO,5,1.4).img()
def ondas(r=AMBAR):
    p=P()
    for g in(24,48,74): p.lin(arco(4,50,g*1.2,g*.62,-50,50),7,r[2:],4)
    return p.img()
def tunel():
    p=P().pol([(2,92),(8,48),(28,16),(54,6),(80,18),(94,50),(98,92)],R('2c1c14 4c3220 6e4c30 947048 b89868'),14,1.4).pol([(22,92),(24,58),(38,36),(52,32),(66,38),(76,60),(78,92)],NEGRO[:1],3)
    for a in([(22,92),(24,52)],[(78,92),(76,52)],[(17,49),(83,49)]): p.lin(a,8,PAU,4,1.3)
    return p.img()
def bandeira(r=AZUL,simbolo=1):
    p=P().lin([(20,6),(20,98)],7,PAU,4,1.3).pol([(23,12),(94,18),(80,38),(94,60),(23,62)],r,12,1.4).ov(20,5,6,5,OURO,3); return (p.pol(estrela(49,38,5,15,7),OURO,4,1.2) if simbolo else p).img()
def nuvem(r=VENTO):
    p=P()
    for x,y,g in((22,58,18),(44,44,24),(68,46,22),(84,60,15),(50,62,22)): p.ov(x,y,g,g*.85,r,11,1.3)
    return p.img()
def cranio_chao():
    p=P().pol([(2,52),(50,26),(98,52),(50,80)],R('4c3420 7c5830 a88048 c8a468'),6,.8).pol([(2,52),(50,80),(50,96),(2,68)],R('3c2818 5c4026'),4).pol([(98,52),(50,80),(50,96),(98,68)],R('2c1c10 442c1a'),4)
    p.pol([(30,38),(46,48),(40,54),(56,60),(50,66),(66,72),(60,75),(42,66),(50,60),(34,54),(40,48),(26,41)],NEGRO[:1],1); return p.pol([(68,36),(60,46),(72,52),(66,60),(78,63),(76,66),(60,61),(66,53),(54,46),(63,34)],NEGRO[:1],1).img()
def estrada():
    p=P().pol([(2,56),(50,30),(98,56),(50,84)],PEDRA[:2],3)
    for a in range(4):
        for b in range(4): f=lambda u,v:(50+(u-v)*12,30.5+(u+v)*6.7); u,v=a+.08,b+.08; p.pol([f(u,v),f(u+.84,v),f(u+.84,v+.84),f(u,v+.84)],PEDRA[1:],3,1,(a*7+b*3)%5*.05-.1)
    return p.img()
def anel(r=VERDE): return P().ov(50,50,48,25,r[2:],4).fura(lambda d:d.ellipse((20,60,180,140),fill=255)).img()
def estrelap(r=OURO): return P().pol(estrela(50,54,5,49,21),r,9,1.5).img()
def tornado(r=VENTO):
    p=P()
    for i,(y,w,dx) in enumerate(((92,8,2),(80,13,-3),(67,20,3),(52,28,-2),(35,37,2),(16,46,0))): p.ov(50+dx,y,w,9.5+i*.6,r,6,1.7).cor(lambda d:d.arc(((50+dx-w*.7)*2,(y-5)*2,(50+dx+w*.6)*2,(y+4)*2),200,350,fill=255,width=4),r[0])
    return p.img()
def dinamite():
    p=P()
    for x in(30,68,49): p.pol([(x-11,34),(x+11,34),(x+11,96),(x-11,96)],SANGUE,8,1.5).ov(x,34,11,4,OSSO[2:4],2)
    p.pol([(16,56),(82,56),(82,68),(16,68)],COURO,4).lin([(49,33),(52,20)],4,COURO); return p.pol(estrela(53,15,7,17,7),RAIO[1:4],4).ov(53,15,5,5,RAIO[4:],2).img()
PC=dict(chama=chama(),explosao=explosao(),explosao_v=explosao(VENENO),impacto=impacto(),bala=bala(),bala_brasa=bala(FOGO),bomba=bomba(),barril=barril(),barril_furado=barril_furado(),poca_oleo=poca(OLEO),poca_veneno=poca(VENENO),bota=bota(),bota_s=bota(ROXO),
 escudo=escudo(),escudo_f=escudo(SANGUE,FERRO),muro=muro(),torre=torre(),coracao=coracao(),mais=mais(),seta=seta(),alvo=alvo(),alvo_r=alvo(ROXO),alvo_o=alvo(OURO),flecha=flecha(),flecha_e=flecha(FOLHA,GELO),ponta=ponta(),raio=raio(),luz=luz(),vento=vento(),linhas=linhas(),folha=folha(),raiz=raiz(),espinho=espinho(),floco=floco(),
 adaga=adaga(),olho=olho(),fumaca=fumaca(),capuz=capuz(),estilhaco=estilhaco(),engrenagem=engrenagem(),volta=volta(),bigorna=bigorna(),elmo=elmo(),carrinho=carrinho(),veio=veio(),caneca=caneca(),saco=saco(),armadilha=armadilha(),mao=mao(),flecha_curva=flecha_curva(),ondas=ondas(),tunel=tunel(),bandeira=bandeira(),nuvem=nuvem(),chao=cranio_chao(),estrada=estrada(),anel=anel(),estrela=estrelap(),
 tornado=tornado(),dinamite=dinamite(),**{'gota_'+n:gota(r) for n,r in(('veneno',VENENO),('oleo',OLEO),('sangue',SANGUE),('agua',AGUA),('seiva',AMBAR))})
if __name__=='__main__':
    import sys; T=Image.new('RGB',(1800,1100),(45,38,40)); d=ImageDraw.Draw(T)
    for i,(n,im) in enumerate(PC.items()): im=im.copy(); im.thumbnail((130,130)); T.paste(im,(i%12*150+5,i//12*170+5),im); d.text((i%12*150+5,i//12*170+140),n)
    T.save(sys.argv[1])
