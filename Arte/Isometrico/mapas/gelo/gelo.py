"""mapa Gelo, 3840x2160 (quatro telas de 1080): uma estrada atravessa o rio congelado, a outra o lago, e se juntam antes do castelo. blender -b --python gelo.py -- saida [previa raca:estado,...]"""
import sys,os; AQUI=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"natural"); sys.path.insert(0,AQUI); ARG=sys.argv[sys.argv.index("--")+1:]
import kit; kit.W,kit.H=3840,2160
from kit import *; bpy.ops.wm.read_factory_settings(use_empty=True); LISO=((1,1,1),0)
PED=(.52,.95,.06,8,.22); VEG=(.62,.95,0,1,.06); GELO=(.34,1,.30,22,.30)
PAL.update(dict(
 neve=("46609a 6684b8 88a6d0 a8c4e2 c6dcf0 dfedf8 f6fbff",(.50,.95,0,1,0),((.9,.9,.9),.06)), pinho=("0c2438 143c54 22607a 4a8ca6 8ebcd0 cce4f0 f8fcff",VEG,LISO), moitan=("1a3048 2c5068 4c7c94 84b0c4 bcd8e6 e6f2f8 ffffff",VEG,LISO),
 terra=("2c3050 444c70 626c90 868fae a8b2ca c8d2e2 e4ecf4",(.50,.95,0,1,0),((2.2,2.2,2.2),.13)), laje=("1e2244 303860 465078 5e698e 7c88a6 a0aac2 ccd4e2",PED,((5,5,5),.10)), meiofio=("23264a 3a4068 565f88 7a84a6 a2acc4 c8d0de ecf0f6",PED,((5,5,5),.12)),
 rocha=("1c2146 2e3860 48567e 687a9c 90a2ba b8c8d8 e0eaf2",PED,((3,3,5),.14)), penhasco=("161c40 26325a 3a4c78 547096 7698b4 a4c2d4 d4e6ee",PED,((1.6,1.6,6),.16)), musgo=("7694c2 9cb8dc c0d6ec dcebf6 f2f8fc ffffff",(.5,.95,0,1,0),LISO),
 folha=("10302f 164537 226039 387f3c 5aa142 88c24e bfe06c",VEG,LISO), tronco=("1a1628 302a40 4c4458 6e6474 948a94 bcb4b8",(.50,.95,.04,8,.18),((9,9,1.6),.18)), madeira=("1c1428 34243a 54384a 785460 a07c7c c8aca4",(.48,.95,.08,10,.16),((8,8,3),.14)),
 gelo=("1c4c80 2c70a8 4496c6 6cbcdc 9cdcec ccf0f6 ffffff",(.10,1.05,.16,26,0),LISO), cristal=("1c4a8c 2a74b8 44a2d8 78ccec b4ecf8 ecfeff",GELO,((3,3,1.2),.10)), queda=("2c70a8 4c9ccc 7cc4e0 aee0ee dcf4f8 ffffff",(.30,1,.25,20,.25),((6,6,.8),.16)),
 muro=("2b2a48 454565 646684 878aa2 abaebb cfcfca f0ecdc",PED,((4,4,4),.11)), muroesc=("221f3a 37355a 51506f 6f7089 9294a4 b8b9bc",PED,((4,4,4),.11)), telha=("121a4a 1c2f74 2a4c9e 3c70c4 5a98de 8cc2ee c4e6f8",(.52,.95,.14,14,.20),((6,6,6),.10)),
 trigo=("4e2c26 7c4a2c ab7234 d29c44 ebc460 fae692",VEG,LISO), ouro=("3a1c1c 6e3e20 a86c2a d89e3c f4cc64 fff4b4",(.40,.95,.36,26,.30),LISO), azul=("141646 20307c 2e50ac 4678d0 78a8e8",(.48,.95,0,1,.12),((3,3,8),.10)), ferro=("16162a 2a2c44 464a64 6c7288 9ca4b0 d4dade",(.38,.95,.34,30,.30),LISO),
 escuro=("0e0a1c 1a1430 2c2442",(.2,.6,0,1,.1),LISO), fxjanela=("e87830 ffb648 ffe88c",(0,1,0,1,0),LISO), fxfogo=("f05a28 ffa038 ffe070 fffbd0",(0,1,0,1,0),LISO), cogu=("5c1428 a02434 d84c40 f49070",(.5,.9,.2,20,.2),LISO), pano=("3a1a34 74283c b0443c dc7450 f4ac7c",(.46,.95,0,1,.14),LISO)))
exec(open(os.path.join(AQUI,"comum.py"),encoding="utf8").read())
# ---------------- tracado: A por cima, B por baixo, J e a juncao
from campo_fases import FASES,MARCOS
FASE=int(ARG[3]) if len(ARG)>3 else 1; F1=FASE==1; F=FASES.get(f"gelo_{FASE}",dict(castelo=(3190,1150))); CX,CY=mundo(*F["castelo"]); OY=CY-6.25; PLAT=.75; J=mundo(2480,1215); PASSO=(np.atleast_1d(F["passo"])-W/2)/ESC if "passo" in F else None; DS=(FASE-1)*2.3
if not F1: rng=np.random.default_rng(1100+FASE); kit.rng=rng
RA=curva([mundo(-160,770),mundo(420,480),mundo(900,720),mundo(1480,560),mundo(2060,450),mundo(2420,700),mundo(1960,950),J,(CX,CY-7.8),(CX,CY-2.65)],2.6); RB=curva([mundo(-160,1500),mundo(420,1790),mundo(850,1350),mundo(1440,1180),mundo(1800,1500),mundo(2270,1720),J,mundo(2640,1285)],2.6)
ROTAS=[RA,RB] if F1 else [curva([mundo(*q) for q in r],2.6) for r in F["rotas"]]; ROTA=np.concatenate(ROTAS); RIO=curva([mundo(1560,-240),mundo(1640,100),mundo(1580,320),mundo(1430,620),mundo(1540,860),mundo(1410,1180),mundo(1370,1480),mundo(1240,1760),mundo(1340,2020),mundo(1280,2420)],2.4); LAGOS=[(A(*mundo(1420,1170)),6.1)] if F1 else [(A(*mundo(x,y)),r) for x,y,r in F["gelos"]]
if not F1: RIO=A(*[[900.,900.+i] for i in range(9)])
LR=1.12; LA=1.72; NG=-.13                                                     # meia largura da estrada e do rio, altura do gelo
def linha(s): q=-36.4-1.1*np.sin(s*.42+.6+DS)-.5*np.sin(s*1.13+DS)-1.6*np.sin(s*.13+2.2+DS)-np.maximum(0,-26-s)*.4-np.maximum(0,s-24)*.22; return q if PASSO is None else q-24*np.max([sm(np.abs(s-p-.35*np.sin(q*2)),5.4,3.7) for p in PASSO],0)   # pe do penhasco
def cliff(x,y): return linha(x+y)-(x-y)
def agua(P): P=np.atleast_2d(P); return np.min([dist(P,RIO)[0]]+[np.maximum(0,np.linalg.norm(P-c,axis=1)-r+LA) for c,r in LAGOS],0)
def plato(x,y): q=np.maximum(np.abs(x-CX)-3.1,np.abs(y-CY)-3.1); return q+.22*ruido(np.stack([x,y,0*x],-1),.8,4,2)
def beira(x,y,da): return da+.34*ruido(np.stack([x,y,0*x],-1),.8,2,2)
def altura(x,y,dr=None,da=None):
    p=np.stack([x,y],-1); dr=dist(p,ROTA)[0] if dr is None else dr; da=agua(p) if da is None else da; z=(.30*ruido(np.stack([x,y,0*x],-1),.35,1)+.05*ruido(np.stack([x,y,0*x],-1),1.6,6))*sm(dr,LR,LR+1.5)
    z=np.maximum(z,PLAT*sm(-plato(x,y),-.10,.12)); ram=np.clip((y-OY-1.55)/(3.0-1.55),0,1)*PLAT; z=np.where((np.abs(x-CX)<1.25)&(y<OY+3.3)&(y>OY+1.),np.maximum(ram,0),z)
    z=np.where(cliff(x,y)>0,2.9+.2*z,z); b=beira(x,y,da); z=z+.16*sm(-np.abs(b-LA-.30),-.34,0)*sm(dr,LR,LR+.5); return z-.55*sm(-b,-LA-.12,-LA+.12)*np.where(cliff(x,y)>0,.35,1)
# ---------------- chao
G=.066; us=np.arange(-40.6,40.6,G); vs=np.arange(-47,46.5,G); U,Vv=np.meshgrid(us,vs,indexing="ij"); X=((U+Vv)/2).ravel(); Y=((U-Vv)/2).ravel(); P2=np.stack([X,Y],-1); dr,kr=dist(P2,ROTA); da=agua(P2); Zc=altura(X,Y,dr,da); P3=np.stack([X,Y,Zc],-1); PR=P3+[(FASE-1)*13.7,(FASE-1)*5.3,0]
n1=ruido(PR*[1,1,0],.55,11); n2=ruido(PR*[1,1,0],1.7,12); n3=ruido(PR*[1,1,0],4.5,13); bd=dr+.13*n2+.10*n3
vento=ruido(np.stack([U.ravel()*.22+.5*n1,Vv.ravel()*1.5+1.2*n1,0*X],-1),1.,14,2); tg=.47+.13*np.tanh(n1*3)+.12*np.tanh(vento*4)*(np.abs(vento)>.10)-.10*sm(-plato(X,Y),-1.0,0.)*(Zc<.4)-.13*sm(-dr,-LR-.60,-LR-.1); tt=.52+.12*n1+.10*n2-.16*sm(bd,LR-.40,LR+.05)
nu,nv=U.shape; i,j=np.meshgrid(np.arange(nu-1),np.arange(nv-1),indexing="ij"); q=(i*nv+j).ravel(); QF=np.stack([q,q+nv,q+nv+1,q+1],-1); m=lambda a:a[QF].mean(1)
no_rio=m(beira(X,Y,da))<LA+.10; incl=(Zc[QF].max(1)-Zc[QF].min(1))>.10; tp=np.where(no_rio&(m(cliff(X,Y))<0),2,np.where((m(bd)<LR)&(m(cliff(X,Y))<0),1,np.where(incl&(m(cliff(X,Y))>-.8),3,0))); CH=novo()
for k,mat,t in((0,"neve",tg),(1,"terra",tt),(2,"terra",.35+.1*n2),(3,"penhasco",.45+.2*n3)):
    f=QF[tp==k]; u,iv=np.unique(f,return_inverse=True); add(mat,P3[u],[iv.reshape(-1,4)],t[u],CH,None,True)
# gelo do rio: placas com trincas claras; onde a estrada passa, fica riscado e mais claro
def celas(P,e,s):
    """distancia ate a borda da placa (voronoi) e um tom por placa"""
    g=np.random.default_rng(s); O_=g.random((64,64,2)); T_=g.random((64,64)); Q=P*e+40; c=np.floor(Q).astype(int); d1=np.full(len(P),9.); d2=d1.copy(); t=np.zeros(len(P))
    for a in(-1,0,1):
        for b in(-1,0,1):
            k=c+[a,b]; i_=k%64; d=np.linalg.norm(k+.12+.76*O_[i_[:,0],i_[:,1]]-Q,axis=1); n=d<d1; d2=np.where(n,d1,np.minimum(d2,d)); t=np.where(n,T_[i_[:,0],i_[:,1]],t); d1=np.where(n,d,d1)
    return (d2-d1)/e,t
f=((da<LA+.75)&(cliff(X,Y)<.0))[QF].all(1); u,iv=np.unique(QF[f],return_inverse=True); p=P2[u]+.10*np.stack([n2[u],n3[u]],-1); b1,t1=celas(p,.62,5); b2,t2=celas(p,1.9,6); lat=beira(X[u],Y[u],da[u]); est=sm(-dr[u],-LR-.05,-LR+.25)
veio=ruido(np.stack([X[u]*.8+Y[u]*.8,(X[u]-Y[u])*.35,0*X[u]],-1),1.2,21); tl=.30+.14*(t1-.5)+.16*np.tanh(veio*3)+.07*(t2-.5)+.12*sm(lat,LA-.9,LA-.2)
al=ROTA[kr[u]]-P2[u]; risco=ruido(np.stack([dr[u]*np.sign(al[:,1]+1e-9)*7,kr[u]*.03,0*dr[u]],-1),1.,23,2); tl=tl+est*(.24+.16*(risco>.12)); tl=np.where(b2<.028*(t1>.45),tl+.16,tl); tl=np.where((b1>.05)&(b1<.11),tl-.12,tl); tl=np.where(b1<.05,.90,tl); tl=np.where((lat>LA-.16+.10*n3[u]),.97,tl)
add("gelo",np.stack([X[u],Y[u],0*X[u]+NG],-1),[iv.reshape(-1,4)],np.clip(tl,.05,.99),novo(),None,True)
del X,Y,P2,P3,Zc,U,Vv,us,vs,dr,kr,da,n1,n2,n3,bd,vento,tg,tt,QF,i,j,q,no_rio,incl,tp,f,u,iv,p,b1,t1,b2,t2,lat,est,veio,tl,al,risco   # o chao ja virou peca: devolve a memoria
ALT=lambda x,y:altura(np.atleast_1d(np.asarray(x,float)),np.atleast_1d(np.asarray(y,float)))
drio=lambda x,y:agua(A([x,y]))[0]; drota=lambda x,y:dist(A([x,y]),ROTA)[0][0]
livre=lambda x,y,fr=1.6,fa=2.2,pl=.3:drota(x,y)>fr and drio(x,y)>fa and plato(A(x),A(y))[0]>pl
estrada(ROTAS,lambda p,f:(p[1]>OY+f and abs(p[0]-CX)<1.5) or cliff(*p)>-.2 or beira(A(p[0]),A(p[1]),drio(*p))<LA+.12)
TR=np.array(tela(ROTA[:,0],ROTA[:,1])).T
def tapa(x,y,z=0,l=62,a=205):
    """isto aqui esconderia estrada, castelo ou uma clareira de torre?"""
    X_,Y_=tela(x,y,z); r=(np.abs(TR[:,0]-X_)<l+62)&(TR[:,1]<Y_+40)&(TR[:,1]>Y_-a-34); return r.any() or ((2740<X_<3640 and 560<Y_<1560) or (2740<X_<3200 and 1640<Y_<2130) if F1 else F["castelo"][0]-450<X_<F["castelo"][0]+450 and F["castelo"][1]-590<Y_<F["castelo"][1]+410 or abs(X_-F["castelo"][0])<200 and F["castelo"][1]<Y_<F["castelo"][1]+540)
print("chao pronto",flush=True); RS=rng.bit_generator.state; MODO=ARG[1] if len(ARG)>1 else "base"; AC=[min(F["castelo"][0]-340,W-990),max(F["castelo"][1]-950,0)]; AC+=[AC[0]+990,AC[1]+1160]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"enfeites.py"),encoding="utf8").read())
[L.pop(c) for c in list(L) if c[0]=="fxfogo"]; BASEF=list(FOGOS); import json
def zr(R): z=ALT(R[:,0],R[:,1]); return np.c_[R,np.maximum(z,NG)+.05]
if F1: ate=np.argmin(np.linalg.norm(RB-J,axis=1)); jA=np.argmin(np.linalg.norm(RA-RB[ate],axis=1)); ROTAS[1]=np.r_[RB[:ate],RA[jA+1:]]
vs=np.linspace(-42,42,43); vl=linha(vs)
np.savez(ARG[0]+"_rota.npz",**{k:zr(r) for k,r in zip("ABCDEF",ROTAS)},**(dict(rio=np.c_[RIO,0*RIO[:,0]+NG]) if F1 else {}),**{"lago"+("" if i==0 else str(i+1)):[(c[0]+r*math.cos(a),c[1]+r*math.sin(a),NG) for a in np.linspace(0,2*math.pi,33)[:-1]] for i,(c,r) in enumerate(LAGOS)},penhasco=np.c_[(vs+vl)/2,(vs-vl)/2,0*vs],fundo=-vl.max()) 
def some(a): [bpy.data.meshes.remove(o.data) for o in [o for o in bpy.data.objects if o not in a and o.type=="MESH"]]
for i,(x0,y0) in enumerate(((0,0),(1920,0),(0,1080),(1920,1080))):               # 4 pedacos com 32 px de folga: cabe na memoria
    ar=[max(x0-32,0),max(y0-32,0),min(x0+1952,W),min(y0+1112,H)]; monta(ar); limpa(); foto(f"{ARG[0]}_p{i}",3,ar); some(())
if len(ARG)>2:                                                                   # castelos pedidos: raca:estado,...
    monta(AC); FC={}
    for q in ARG[2].split(","): r,e_=q.split(":"); e_=int(e_); ob=faz(r,e_); limpa(); foto(f"{ARG[0]}_{r}{e_}",3,AC); [bpy.data.meshes.remove(o.data) for o in ob]; FC[f"{r}_{e_}"]=[[] if e_==2 else list(FOGOS),[(CX+.7,CY-1.1,PLAT+3.35),(CX+2.3,CY-2.0,PLAT+1.9)] if e_==1 else [(CX+.2,CY-.9,PLAT+1.0),(CX+1.9,CY-1.5,PLAT+.5),(CX-1.6,CY-2.1,PLAT+.35)] if e_==2 else []]; FC[f"{r}_{e_}"]=sum(FC[f"{r}_{e_}"],[])
    json.dump(dict(base=BASEF,castelo=FC,centro=[CX,CY,PLAT],ac=AC[:2]),open(ARG[0]+"_fogos.json","w"))
