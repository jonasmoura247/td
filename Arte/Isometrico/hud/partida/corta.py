"""tira o fundo rosa e separa as pecas das 3 folhas"""
import numpy as np
from PIL import Image
import os; U=os.path.dirname(os.path.abspath(__file__))+'/fontes/'
def viz(m): o=m.copy(); o[1:]|=m[:-1]; o[:-1]|=m[1:]; o[:,1:]|=m[:,:-1]; o[:,:-1]|=m[:,1:]; return o
def limpa(f):
    a=np.array(Image.open(U+f).convert('RGB')).astype(int); mg=np.minimum(a[...,0],a[...,2])-a[...,1]; b=(mg>140)&(abs(a[...,0]-a[...,2])<80)
    for _ in range(3): b|=viz(b)&(mg>62)                      # borda contaminada
    p=viz(viz(viz(b)))&~b; ex=np.where(p,np.maximum(mg-8,0),0); a[...,0]-=ex; a[...,2]-=ex
    return Image.fromarray(np.dstack([a.clip(0,255),np.where(b,0,255)]).astype(np.uint8))
def reduz(i,w,h,lim=.45):
    """media por area, borda dura, sem pixel meio transparente"""
    a=np.array(i).astype(np.float32); al=a[...,3:]/255; q=[Image.fromarray(c).resize((w,h),Image.BOX if w<i.width else Image.NEAREST) for c in np.moveaxis(np.dstack([a[...,:3]*al,al]),2,0)]; q=np.dstack([np.array(c) for c in q])
    k=q[...,3]>lim; c=q[...,:3]/np.maximum(q[...,3:],1e-3); return Image.fromarray(np.dstack([c.clip(0,255),k*255]).astype(np.uint8))
def ap(i): return i.crop(i.getbbox())
CX=dict(longo=(185,48,1062,272),slot=(208,480,356,628),sel=(378,478,530,630),divisa=(552,280,608,630),brasao=(620,300,892,616),torre=(898,285,1052,622),botao=(194,648,614,784))
P={}; SOBRA={}                                               # SOBRA: quanto o enfeite passa da madeira/pedra
def borda(a):
    v=np.pad(a[...,3]==0,1,constant_values=True)
    for _ in range(4): v=viz(v)
    return v[1:-1,1:-1]
def tira(n,m): a=np.array(P[n]); a[m(a.astype(int)),3]=0; P[n]=ap(Image.fromarray(a))
for r,f,t in(('goblin','85913a23-image.jpg',(215,84)),('elfo','f697c1b2-image.jpg',(213,79)),('humano','66c5ad23-image.webp',(213,79)),('anao','88d919fc-image.jpg',(213,79))):
    M=limpa(f)
    for n,b in CX.items(): P[n+'_'+r]=ap(M.crop(b))
    c=M.crop(CX['longo']).getbbox(); SOBRA[r]=(t[0]-185-c[0],t[1]-48-c[1])
for n in('torre','longo','slot','divisa','botao'): tira(n+'_goblin',lambda a:(np.minimum(a[...,0],a[...,2])-a[...,1]>12)&(a[...,2]>a[...,0]*.8))      # rosa preso entre as madeiras
tira('sel_goblin',borda)
A='torre_besta torre_fogo torre_veneno GoblinLanceiro GoblinFeiticeiro GoblinGuerreiro GoblinMineiro tenda_goblin Pirata reliq_carvao reliq_olho reliq_bussola arm_couro arm_ferro arm_manto arm_forja arm_pedra arm_casco moeda ampulheta livro rapido pausa seta'.split()
B='HumanoArqueiro HumanoFeiticeiro HumanoGuerreiro HumanoMineiro ElfoAssassino ElfoMago ElfoMineiro AnaoGuerreiro AnaoMineiro Orc Lobo Rato Tigre Minotauro Esqueleto Aranha Formiga Zumbi Golem Harpia Ogro Amazona Espantalho Fada'.split()
for L,f in((A,'ac30caf6-image.webp'),(B,'4a40838c-image.webp')):
    F=limpa(f); w,h=F.width/6,F.height/4
    for k,n in enumerate(L): P[n]=ap(F.crop((round(k%6*w),round(k//6*h),round((k%6+1)*w),round((k//6+1)*h))))
X='tenda_humano tenda_elfo tenda_anao cadeado Goblin ChefeGoblin rapido_humano rapido_elfo rapido_anao pausa_humano pausa_elfo pausa_anao'.split(); G_=limpa('ce638019-image.jpg')
for k,n in enumerate(X): P[n]=ap(G_.crop((288*(k%4),288*(k//4),288*(k%4+1),288*(k//4+1))))
P['rapido_goblin']=P['rapido']; P['pausa_goblin']=P['pausa']
def simb(n,l): i=P[n]; e=l/max(i.size); return reduz(i,max(1,round(i.width*e)),max(1,round(i.height*e)),.22 if n in('HumanoArqueiro','torre_besta','Aranha','Rato') else .45)
