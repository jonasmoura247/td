"""pecas renderizadas -> folhas do Unity: ChaoNatural.png, MapaNatural.png/.json (faixas por profundidade + agua) e Castelos.png/.json. recorte.py f/n pasta"""
import sys,json,numpy as np
from PIL import Image
B,OUT=sys.argv[1:3]; W,H=1920,1080; E=48.083; im=lambda n:np.asarray(Image.open(f"{B}_{n}.png").convert("RGBA")).copy(); z_=lambda n:np.load(f"{B}_{n}_z.npy"); T=[t[0] for t in json.load(open(f"{B}_base.json"))]
ux=lambda X:round((X-W/2)/32,4); uy=lambda Y:round((H/2-Y)/32,4)
tela=lambda x,y,z:(W/2+(x+y)*E,H/2+(x-y)*E/2-z*58.89)
def caixa(m): r,c=np.nonzero(m); return c.min(),r.min(),c.max()+1,r.max()+1
def folha(nome,pecas,extra,larg=4096):
    """prateleiras; pecas=[(nome,rgba,pivoX,pivoY)]"""
    pecas=sorted(pecas,key=lambda p:-p[1].shape[0]); x=y=h=0; P=[]
    for n,a,px,py in pecas:
        if x+a.shape[1]+2>larg: x=0; y+=h+2; h=0
        P.append((n,a,px,py,x,y)); x+=a.shape[1]+2; h=max(h,a.shape[0])
    F=np.zeros((y+h,max(p[4]+p[1].shape[1] for p in P),4),"uint8")
    for n,a,px,py,x,y in P: F[y:y+a.shape[0],x:x+a.shape[1]]=a
    assert F.shape[0]<=4096,F.shape; Image.fromarray(F).save(f"{OUT}/{nome}.png"); json.dump(dict(pixelsPorUnidade=32,sprites=[dict(nome=n,x=x,y=y,w=a.shape[1],h=a.shape[0],pivoX=round(float(px),2),pivoY=round(float(py),2)) for n,a,px,py,x,y in P],**extra),open(f"{OUT}/{nome}.json","w")); print(nome,F.shape,len(P))
base=im("base"); zb=z_("base"); M=np.load(f"{B}_base_m.npy"); Image.fromarray(base).save(f"{OUT}/ChaoNatural.png")
# ---- faixas: cada pixel alto fica na profundidade do pe dele
yy,xx=np.mgrid[0:H,0:W]; u=(yy+.5-H/2)/(E/2); alt=(70-(zb+30)-.6124*u)/2.0; w=u+58.89/(E/2)*alt; s=(xx+.5-W/2)/E; pe=H/2+w*E/2
chato=np.isin(M,[T.index(n) for n in("grama","terra","laje","agua","queda","capim","flor","florb") if n in T]); alto=(alt>.20)&~chato&~((w<-15.5+.0*s)&(alt>.0))
R=np.load(f"{B}_rota.npz")["R"]; pecas=[]; pos=[]; PASSO=12
for k in range(int(pe[alto].min()//PASSO),int(pe[alto].max()//PASSO)+1):
    m=alto&(pe//PASSO==k)
    if not m.any(): continue
    c=np.nonzero(m.any(0))[0]; cortes=np.split(c,np.nonzero(np.diff(c)>10)[0]+1); Y=(k+.5)*PASSO
    for g in cortes:
        q=m.copy(); q[:,:g[0]]=False; q[:,g[-1]+1:]=False
        if q.sum()<12: continue
        x0,y0,x1,y1=caixa(q); a=np.where(q[y0:y1,x0:x1,None],base[y0:y1,x0:x1],0).astype("uint8"); n=f"f{len(pecas):04}"; pecas.append((n,a,(x1-x0)/2,Y-y0)); pos.append(dict(nome=n,x=ux((x0+x1)/2),y=uy(Y)))
# ---- agua
AG=[T.index("agua"),T.index("queda")]; ms=[np.isin(np.load(f"{B}_agua{i}_m.npy"),AG) for i in range(8)]; x0,y0,x1,y1=caixa(np.any(ms,0))
for i in range(8): a=im(f"agua{i}")[y0:y1,x0:x1]; a[~ms[i][y0:y1,x0:x1]]=0; pecas.append((f"agua_{i}",a,0,0))
FG=json.load(open(f"{B}_fogos.json")); st=np.r_[0,np.cumsum(np.linalg.norm(np.diff(R[:,:2],axis=0),axis=1))]
k=np.nonzero((R[:,0]>7)&(R[:,1]>2.45)&(np.arange(len(R))>len(R)//2))[0][0]; q=np.interp(np.r_[np.arange(0,st[k],1.3),st[k]],st,np.arange(len(st))); RT=[tela(*[np.interp(i,np.arange(len(R)),R[:,j]) for j in range(3)]) for i in q]
def curva(P,r,passo=.8):
    P=[np.array(p,float) for p in P]; Q=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]): u=(a-b)/np.linalg.norm(a-b); v=(c-b)/np.linalg.norm(c-b); Q+=[(1-t)**2*(b+u*r)+2*t*(1-t)*b+t*t*(b+v*r) for t in np.linspace(0,1,5)]
    return Q+[P[-1]]
RIO=[tela(x,y,-.42) for x,y in curva([(-6.2,13.2),(-4.6,10.6),(.2,7.2),(2.2,2.6),(6.2,-1.4),(9.8,-4.2),(12.4,-5.2),(19,-10.5)],1.6)]
def fogo(p): X,Y=tela(*p); return dict(nome="",x=ux(X),y=uy(Y),pe=uy(tela(p[0],p[1],0)[1]))
folha("MapaNatural",pecas,dict(posicoes=pos+[dict(nome="agua",x=ux(1000+x0),y=uy(y0))],rota=[dict(nome="",x=ux(X),y=uy(Y)) for X,Y in RT],rio=[dict(nome="",x=ux(X),y=uy(Y)) for X,Y in RIO],fogos=[fogo(p) for p in FG["base"]]))
# ---- castelos: o que ficou na frente do mapa vazio e castelo; o que so mudou de cor no chao e sombra
CX,CY=tela(*FG["centro"]); ax,ay=1290,0; b=base[0:760,1290:1920]; zz=zb[0:760,1290:1920]; P=[]
for r in("goblin","humano","elfo","anao"):
    for e in range(3):
        n=f"{r}{e}"; a=im(n); d=z_(n)<zz-.04; mud=(np.abs(a.astype(int)-b).sum(-1)>0)&~d; viz=sum(np.pad(mud,1)[1+i:761+i,1+j:631+j].astype(int) for i in(-1,0,1) for j in(-1,0,1)); mud&=viz>=5
        for t,m in(("castelo",d),("sombra",mud)): x0,y0,x1,y1=caixa(m); P.append((f"{t}_{r}_{e}",np.where(m[y0:y1,x0:x1,None],a[y0:y1,x0:x1],0).astype("uint8"),CX-ax-x0,CY-ay-y0))
for i in range(8): P.append((f"fogo_{i}",im(f"fogo{i}"),24,48))
fc=[]
for n,l in FG["castelo"].items():
    zc=z_(n.replace("_",""))
    for p in l:
        X,Y=tela(*p)
        if 40-(.6124*(p[0]-p[1])+.5*p[2])>zc[int(Y)-4,int(X)-ax]+.6 and p[2]>4: print("chama tapada",n); continue
        fc.append(dict(nome=n,x=round((X-CX)/32,4),y=round((CY-Y)/32,4)))
folha("Castelos",P,dict(posicoes=[dict(nome="castelo",x=ux(CX),y=uy(CY))],fogos=fc))
print("faixas",len(pos),"rota",len(RT),"castelo",ux(CX),uy(CY),"fim",ux(RT[-1][0]),uy(RT[-1][1]))
