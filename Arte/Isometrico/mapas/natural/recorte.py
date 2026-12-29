"""pecas renderizadas -> folhas do Unity: ChaoNatural.png, MapaNatural.png/.json (faixas por profundidade + agua) e Castelos.png/.json. recorte.py f/n pasta [Gelo]: com outro nome (Gelo, Natural1), as folhas saem com ele e o traçado vem do _rota.npz"""
import sys,os,re,json,numpy as np
from PIL import Image,ImageFilter; from campo_fases import FASES
B,OUT=sys.argv[1:3]; N=sys.argv[3] if len(sys.argv)>3 else "Natural"; NAT=N=="Natural"; FASE=re.sub(r"(\d+)$",r"_\1",N).lower().replace("natural_",""); W,H=Image.open(f"{B}_base.png").size; E=48.083; im=lambda n:np.asarray(Image.open(f"{B}_{n}.png").convert("RGBA")).copy(); z_=lambda n:np.load(f"{B}_{n}_z.npy"); T=[t[0] for t in json.load(open(f"{B}_base.json" if NAT else f"{B}_p0.json"))]
ux=lambda X:round((X-W/2)/32,4); uy=lambda Y:round((H/2-Y)/32,4)
tela=lambda x,y,z:(W/2+(x+y)*E,H/2+(x-y)*E/2-z*58.89)
def caixa(m): r,c=np.nonzero(m); return c.min(),r.min(),c.max()+1,r.max()+1
def salva(a,nome):
    """sem perda: com ate 256 cores vai com paleta, metade do tamanho"""
    c,i=np.unique(a.reshape(-1,a.shape[2]),axis=0,return_inverse=True); p=f"{OUT}/{nome}.png"
    if len(c)>256: Image.fromarray(a).save(p); return
    I=Image.fromarray(i.reshape(a.shape[:2]).astype("uint8"),"P"); I.putpalette(c[:,:3].astype("uint8").tobytes()); I.save(p,optimize=True,**(dict(transparency=bytes(c[:,3].tolist())) if a.shape[2]==4 else {}))
    assert (np.asarray(Image.open(p).convert("RGBA" if a.shape[2]==4 else "RGB"))==a).all()
def folha(nome,pecas,extra,larg=4096):
    """prateleiras; pecas=[(nome,rgba,pivoX,pivoY)]"""
    pecas=sorted(pecas,key=lambda p:-p[1].shape[0]); x=y=h=0; P=[]
    for n,a,px,py in pecas:
        if x+a.shape[1]+2>larg: x=0; y+=h+2; h=0
        P.append((n,a,px,py,x,y)); x+=a.shape[1]+2; h=max(h,a.shape[0])
    F=np.zeros((y+h,max(p[4]+p[1].shape[1] for p in P),4),"uint8")
    for n,a,px,py,x,y in P: F[y:y+a.shape[0],x:x+a.shape[1]]=a
    assert F.shape[0]<=4096,F.shape; salva(F,nome); json.dump(dict(pixelsPorUnidade=32,sprites=[dict(nome=n,x=x,y=y,w=a.shape[1],h=a.shape[0],pivoX=round(float(px),2),pivoY=round(float(py),2)) for n,a,px,py,x,y in P],**extra),open(f"{OUT}/{nome}.json","w")); print(nome,F.shape,len(P))
FUNDO=0 if NAT else float(np.load(f"{B}_rota.npz")["fundo"]); base=im("base"); zb=z_("base"); M=np.load(f"{B}_base_m.npy"); salva(base if NAT else base[...,:3],f"Chao{N}")
# ---- faixas: cada pixel alto fica na profundidade do pe dele
yy,xx=np.mgrid[0:H,0:W]; u=(yy+.5-H/2)/(E/2); alt=(70-(zb+30)-.6124*u)/2.0; w=u+58.89/(E/2)*alt; s=(xx+.5-W/2)/E; pe=H/2+w*E/2
chato=np.isin(M,[T.index(n) for n in("grama","terra","laje","agua","queda","capim","flor","florb","neve","gelo") if n in T]); alto=(alt>.20)&~chato&~((w<(-15.5 if NAT else -FUNDO)+.0*s)&(alt>.0))
pecas=[]; pos=[]; PASSO,VAO,LARG=(12,10,W) if N in("Natural","Gelo") else (26,3,64)      # a mata densa dos mapas grandes so cabe em 4096 com pedacos menores
for k in range(int(pe[alto].min()//PASSO),int(pe[alto].max()//PASSO)+1):
    m=alto&(pe//PASSO==k)
    if not m.any(): continue
    r0=np.nonzero(m.any(1))[0]; r0,r1=r0[0],r0[-1]+1; m=m[r0:r1]
    c=np.nonzero(m.any(0))[0]; cortes=np.split(c,np.nonzero(np.diff(c)>VAO)[0]+1); Y=(k+.5)*PASSO
    for g in [t for g in cortes for t in np.split(g,range(LARG,len(g),LARG))]:
        q=m.copy(); q[:,:g[0]]=False; q[:,g[-1]+1:]=False
        if q.sum()<12: continue
        x0,y0,x1,y1=caixa(q); y0+=r0; y1+=r0; a=np.where(q[y0-r0:y1-r0,x0:x1,None],base[y0:y1,x0:x1],0).astype("uint8"); n=f"f{len(pecas):04}"; pecas.append((n,a,(x1-x0)/2,Y-y0)); pos.append(dict(nome=n,x=ux((x0+x1)/2),y=uy(Y)))
# ---- traçado
FG=json.load(open(f"{B}_fogos.json")); RZ=np.load(f"{B}_rota.npz")
def pontos(R,fim):
    """um ponto a cada 1,3 ate perto da escada do castelo"""
    st=np.r_[0,np.cumsum(np.linalg.norm(np.diff(R[:,:2],axis=0),axis=1))]; k=np.nonzero(fim(R))[0][0]; q=np.interp(np.r_[np.arange(0,st[k],1.3),st[k]],st,np.arange(len(st))); return [tela(*[np.interp(i,np.arange(len(R)),R[:,j]) for j in range(3)]) for i in q]
def curva(P,r,passo=.8):
    P=[np.array(p,float) for p in P]; Q=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]): u=(a-b)/np.linalg.norm(a-b); v=(c-b)/np.linalg.norm(c-b); Q+=[(1-t)**2*(b+u*r)+2*t*(1-t)*b+t*t*(b+v*r) for t in np.linspace(0,1,5)]
    return Q+[P[-1]]
lista=lambda P: [dict(nome="",x=ux(X),y=uy(Y)) for X,Y in P]
if NAT:
    R=RZ["R"]; RT=pontos(R,lambda R:(R[:,0]>7)&(R[:,1]>2.45)&(np.arange(len(R))>len(R)//2)); RIO=[tela(x,y,-.42) for x,y in curva([(-6.2,13.2),(-4.6,10.6),(.2,7.2),(2.2,2.6),(6.2,-1.4),(9.8,-4.2),(12.4,-5.2),(19,-10.5)],1.6)]; TRAC=dict(rota=lista(RT),rio=lista(RIO))
    AG=[T.index("agua"),T.index("queda")]; ms=[np.isin(np.load(f"{B}_agua{i}_m.npy"),AG) for i in range(8)]; x0,y0,x1,y1=caixa(np.any(ms,0))
    for i in range(8): a=im(f"agua{i}")[y0:y1,x0:x1]; a[~ms[i][y0:y1,x0:x1]]=0; pecas.append((f"agua_{i}",a,0,0))
    pos.append(dict(nome="agua",x=ux(1000+x0),y=uy(y0)))
else:
    fim=lambda R:(np.abs(R[:,0]-FG["centro"][0])<.3)&(R[:,1]>FG["centro"][1]-3.8)&(R[:,1]<FG["centro"][1]); RT=pontos(RZ["A"],fim); TRAC=dict(rota=lista(RT)); ps=8 if "ponte" in RZ else 1
    for n in "BCDEF":
        if n in RZ: TRAC["rota"+n]=lista(pontos(RZ[n],fim))
    # de que lado cada estrada entra; na bifurcacao as duas saem do mesmo ponto e do mesmo lado
    ini=[tela(*RZ[n][0]) for n in "ABCDEF" if n in RZ]; esq=sorted({round(Y) for X,Y in ini if X<0}); topo=any(X>0 and Y<0 for X,Y in ini); nomes=["Esquerda"] if len(esq)<2 else ["Esquerda","Baixo"] if topo else ["Cima","Baixo"]
    TRAC["lados"]=["Direita" if X>W else "Baixo" if Y>H else "Cima" if X>0 else nomes[esq.index(round(Y))] for X,Y in ini]
    for n in("rio","lago","lago2","lago3","penhasco","ponte"):
        if n in RZ: TRAC[n]=lista(tela(*p) for p in RZ[n][::ps if n=="rio" else 1])
    AR=FASES.get(FASE,{}).get("agua",())
    if AR:                                                   # agua animada em folha propria: um retangulo por trecho
        AG=[T.index(n) for n in("agua","queda") if n in T]; ap=[]; ag=[]
        for l,(X0,Y0,*_) in zip("AB",AR):
            ms=[np.isin(np.load(f"{B}_agua{l}{i}_m.npy"),AG) for i in range(8)]; tudo=np.any(ms,0); q=[im(f"agua{l}{i}") for i in range(8)]
            for k,t in enumerate(range(0,len(tudo),320)):      # em fatias: o rio em diagonal deixava a folha quase vazia
                f=tudo.copy(); f[:t]=False; f[t+320:]=False
                if not f.any(): continue
                x0,y0,x1,y1=caixa(f); ag.append(dict(nome=f"agua{l}{k}",x=ux(X0+x0),y=uy(Y0+y0))); ap+=[(f"agua{l}{k}_{i}",np.where(ms[i][y0:y1,x0:x1,None],q[i][y0:y1,x0:x1],0).astype("uint8"),0,0) for i in range(8)]
        folha(f"Agua{N}",ap,dict(posicoes=ag))
def fogo(p): X,Y=tela(*p); return dict(nome="",x=ux(X),y=uy(Y),pe=uy(tela(p[0],p[1],0)[1]))
folha(f"Mapa{N}",pecas,dict(posicoes=pos,**TRAC,fogos=[fogo(p) for p in FG["base"]]))
# ---- castelos: o que ficou na frente do mapa vazio e castelo; o que so mudou de cor no chao e sombra
CX,CY=tela(*FG["centro"]); ax,ay,lx,ly=(1290,0,630,760) if NAT else (*FG.get("ac",(2850,200)),990,1160); b=base[ay:ay+ly,ax:ax+lx]; zz=zb[ay:ay+ly,ax:ax+lx]; P=[]
RACAS=("goblin","humano","elfo","anao")
if not os.path.exists(f"{B}_humano0.png"):                   # o castelo e o mesmo da fase 1: aqui so a sombra, com as cores que a do goblin tem neste chao
    a=im("goblin0"); sol=(z_("goblin0")>=zz-.04)&(np.abs(a.astype(int)-b).sum(-1)>0); cor=lambda v:(v[...,0].astype(int)<<16)+(v[...,1].astype(int)<<8)+v[...,2]; LUT={}
    d,s_=cor(b),cor(a)
    for c in np.unique(d[sol]): v,q=np.unique(s_[sol&(d==c)],return_counts=True); q.max()>40 and LUT.setdefault(c,v[q.argmax()])
    MOD="Gelo" if N.startswith("Gelo") else "Natural1"; F1=np.asarray(Image.open(f"{OUT}/Castelos{MOD}.png").convert("RGBA")); jf=json.load(open(f"{OUT}/Castelos{MOD}.json"))
    for q in jf["sprites"]:
        if not q["nome"].startswith("sombra"): continue
        x0,y0=round(CX-ax-q["pivoX"]),round(CY-ay-q["pivoY"]); m=F1[q["y"]:q["y"]+q["h"],q["x"]:q["x"]+q["w"],3]>0; m=np.asarray(Image.fromarray((m*255).astype("uint8")).filter(ImageFilter.BoxBlur(4)))>127
        assert x0>=0<=y0; t=d[y0:y0+q["h"],x0:x0+q["w"]]; m=m[:t.shape[0],:t.shape[1]]; o=np.zeros((*t.shape,4),"uint8")
        for c,v in LUT.items(): o[m&(t==c)]=(v>>16,v>>8&255,v&255,255)
        P.append((q["nome"],o,q["pivoX"],q["pivoY"]))
    folha("Sombras"+N,P,dict(posicoes=[dict(nome="castelo",x=ux(CX),y=uy(CY))])); RACAS=(); print("cores da sombra",len(LUT))
for r in RACAS:
    for e in range(3):
        n=f"{r}{e}"; a=im(n); d=z_(n)<zz-.04; mud=(np.abs(a.astype(int)-b).sum(-1)>0)&~d; viz=sum(np.pad(mud,1)[1+i:1+ly+i,1+j:1+lx+j].astype(int) for i in(-1,0,1) for j in(-1,0,1)); mud&=viz>=5
        denso=lambda m,r,v:m&(np.asarray(Image.fromarray((m*255).astype("uint8")).filter(ImageFilter.BoxBlur(r)))>v)
        if not NAT: d=denso(d,3,60); mud&=denso(mud,9,60)      # o chao e outra foto: sobram pontos soltos longe do castelo
        for t,m in(("castelo",d),("sombra",mud)): x0,y0,x1,y1=caixa(m); P.append((f"{t}_{r}_{e}",np.where(m[y0:y1,x0:x1,None],a[y0:y1,x0:x1],0).astype("uint8"),CX-ax-x0,CY-ay-y0))
for i in range(8 if NAT else 0): P.append((f"fogo_{i}",im(f"fogo{i}"),24,48))       # o fogo e o mesmo em todos os mundos
if not RACAS: sys.exit()
fc=[]
for n,l in FG["castelo"].items():
    zc=z_(n.replace("_",""))
    for p in l:
        X,Y=tela(*p)
        if 40-(.6124*(p[0]-p[1])+.5*p[2])>zc[int(Y)-ay-4,int(X)-ax]+.6 and p[2]>4: print("chama tapada",n); continue
        fc.append(dict(nome=n,x=round((X-CX)/32,4),y=round((CY-Y)/32,4)))
folha("Castelos"+("" if NAT else N),P,dict(posicoes=[dict(nome="castelo",x=ux(CX),y=uy(CY))],fogos=fc))
print("faixas",len(pos),"rota",len(RT),"castelo",ux(CX),uy(CY),"fim",ux(RT[-1][0]),uy(RT[-1][1]))
