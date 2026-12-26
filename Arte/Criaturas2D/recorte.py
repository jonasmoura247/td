"""Recorta uma criatura em pecas sozinho: cada peca cresce da sua semente e para no contorno preto."""
import math, numpy as np
from PIL import Image, ImageDraw
N=256; F=1024//N
VIZ=((0,1),(0,-1),(1,0),(-1,0))
def abre(f):
    a=np.asarray(Image.open(f).convert("RGB")).astype(int); n=str(f).split("/")[-1]
    if n.startswith(("aranha","formiga")) or n.endswith("_m.png") and n!="rato_m.png":   # a sombra desses comeca mais acima: vira fundo ja na leitura
        bg=np.median(a[:8].reshape(-1,3),0).astype(int); mg=np.minimum(a[...,0],a[...,2])-a[...,1]; m=(mg>45)&(a[...,0]>a[...,1]*2.2); m[:300 if n.endswith("_m.png") else 670]=False; a=a.copy(); a[m]=bg
    return a
_S={}
def solido(a):
    if id(a) not in _S: _S[id(a)]=(a,_solido(a))               # guarda 'a' junto para o id nao ser reaproveitado
    return _S[id(a)][1]
def _solido(a):
    """fundo = mesma cor (e sombra) da borda da imagem; rosa da propria criatura fica"""
    bg=np.median(np.concatenate([a[:8].reshape(-1,3),a[:,:8].reshape(-1,3),a[:,-8:].reshape(-1,3)]),0); u=lambda c:c-c.min(-1,keepdims=True)
    v=u(a).astype(float); g=u(bg); n=np.linalg.norm(v,axis=-1); cos=(v@g)/np.maximum(n*np.linalg.norm(g),1e-6)
    verde=bg[1]>bg[0]; mg=a[...,1]-np.maximum(a[...,0],a[...,2]) if verde else np.minimum(a[...,0],a[...,2])-a[...,1]; dist=np.abs(a-bg).sum(-1)
    cand=(mg>24)&(cos>.93)&((v.max(-1)/np.maximum(a.max(-1),1))>.5*g.max()/bg.max())
    cand[:850]=dist[:850]<75                                # acima do chao nao ha sombra: basta comparar com o fundo
    c=cand[2::F,2::F]; dc=dist[2::F,2::F]; bom=np.zeros((N,N),bool); falta=c.copy()
    while falta.any():                                      # manchas pequenas dessa cor sao da criatura, a menos que sejam fundo exato
        y,x=np.argwhere(falta)[0]; pilha=[(y,x)]; falta[y,x]=False; k=[]
        while pilha:
            y,x=pilha.pop(); k.append((y,x))
            for dy,dx in VIZ:
                p,q=y+dy,x+dx
                if 0<=p<N and 0<=q<N and falta[p,q]: falta[p,q]=False; pilha.append((p,q))
        i=tuple(np.array(k).T)
        if len(k)>45 or (len(k)>5 and dc[i].mean()<34): bom[i]=True
    G=lambda m: np.kron(m,np.ones((F,F),bool)); perto=bom.copy()
    for v2 in VIZ: perto|=desl(bom,v2,False)
    fora=cand&G(perto); borda=perto.copy()
    for _ in range(2):
        z=borda.copy()
        for v2 in VIZ: z|=desl(borda,v2,False)
        borda=z
    return ~fora if verde else ~(fora|(G(borda)&(mg>30)&(cos>.93)))             # tira o rosa misturado na borda
def risca(pts,w=2):
    m=Image.new("1",(N,N)); d=ImageDraw.Draw(m); q=[(x/F,y/F) for x,y in pts]
    if len(q)>1: d.line(q,fill=1,width=w)
    for x,y in q: d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=1)
    return np.array(m)
def area(pts): m=Image.new("1",(N,N)); ImageDraw.Draw(m).polygon([(x/F,y/F) for x,y in pts],fill=1); return np.array(m)
def disco(x,y,r): g=np.mgrid[0:N,0:N]*F+F/2; return (g[1]-x)**2+(g[0]-y)**2<=r*r
VIZ=((0,1),(0,-1),(1,0),(-1,0))
def desl(a,v,vazio):
    o=np.full_like(a,vazio); dy,dx=v; H,W=a.shape[:2]
    o[max(dy,0):H+min(dy,0),max(dx,0):W+min(dx,0)]=a[max(-dy,0):H+min(-dy,0),max(-dx,0):W+min(-dx,0)]; return o
def cresce(rot,ok,custo,cor=None):                          # rotulo mais barato; atravessar contorno ou mudar de cor e caro
    d=np.where(rot>=0,0.,1e9); r=rot.copy()
    for _ in range(900):
        mudou=False
        for v in VIZ:
            nd=desl(d,v,1e9)+custo+(0 if cor is None else np.abs(cor-desl(cor,v,0)).sum(-1)/14); m=ok&(nd<d-1e-6)
            if m.any(): d[m]=nd[m]; r[m]=desl(r,v,-1)[m]; mudou=True
        if not mudou: break
    return r
def rotula(a,sem,corta=()):
    """sem: nome -> lista de riscos. Devolve nome -> mascara NxN"""
    c=a[2::F,2::F]; ok=solido(a)[2::F,2::F]; lum=c@[.3,.59,.11]; nomes=list(sem); r=np.full((N,N),-1)
    for i,n in enumerate(nomes):
        for pts in sem[n]: r[risca(pts)&ok]=i
    k=1+(lum<38)*30.
    for pts in corta: k[risca(pts,2)]=400
    return {n:cresce(r,ok,k,c)==i for i,n in enumerate(nomes)},lum
def contorno(M,lum,ordem):                                  # o risco preto entre duas pecas fica com a da frente
    for _ in range(2):
        for n in ordem:
            v=np.zeros((N,N),bool)
            for q in VIZ: v|=desl(M[n],q,False)
            pega=v&(lum<38)&~M[n]
            for o in ordem[ordem.index(n)+1:]: x=pega&M[o]; M[n]|=x; M[o]&=~x
def imagem(a,m,extra=None,claro=.86):
    """peca em 1024px; 'extra' (NxN) e o pedaco escondido, preenchido com a cor mais proxima da propria peca"""
    g=lambda x: np.kron(x,np.ones((F,F),bool)); S=solido(a); M=g(m)&S; o=np.zeros((1024,1024,4),"uint8")
    if extra is not None and m.any():
        c=a[2::F,2::F]; lum=c@[.3,.59,.11]; s=m&(lum>=45); s=s if s.sum()>20 else m; md=np.median(c[s],0); ds=np.abs(c-md).sum(-1); s=s&(ds<=np.percentile(ds[s],70))   # sem brilho de borda
        r=np.full((N,N),-1); r[s]=np.arange(s.sum()); r=cresce(r,extra|m,np.ones((N,N))); e=g(extra)&~M; q=np.kron(np.where(r[...,None]>=0,c[s][np.maximum(r,0)],0),np.ones((F,F,1),int)); e&=g(r>=0); o[e,:3]=(q[e]*claro); o[e,3]=255
    bg=np.median(a[:8].reshape(-1,3),0); o[M,:3]=a[M]; o[M&(np.abs(a-bg).sum(-1)<75),:3]=(26,20,28); o[M,3]=255   # furinho de fundo vira contorno
    return Image.fromarray(o)
