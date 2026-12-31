"""mapa Natural grande, 3840x2160, uma fase por vez. blender -b --python campo.py -- saida fase raca:estado,..."""
import sys,os; AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI); ARG=sys.argv[sys.argv.index("--")+1:]
import kit; kit.W,kit.H=3840,2160
from kit import *; bpy.ops.wm.read_factory_settings(use_empty=True); LISO=((1,1,1),0); FASE=ARG[1]
exec(open(os.path.join(AQUI,"natural.py"),encoding="utf8").read().split("\nPED=")[1].split("# ----")[0].join(("PED=","")))   # mesmas cores do mapa pequeno
exec(open(os.path.join(AQUI,"comum.py"),encoding="utf8").read()); PLAT=.75; LR=1.12; LA=1.25; FLORES=CAPIM=LOTACAO=1; MARGEM="terra"; MUNDO,NF=FASE.split("_") if "_" in FASE else ("natural",FASE); NF=int(NF)+10*("natural","gelo","magma","deserto","sombria").index(MUNDO); mm=lambda *p:[mundo(*q) for q in p]
from campo_fases import FASES,MARCOS
if MUNDO!="natural": exec(open(os.path.join(AQUI,"mundos.py"),encoding="utf8").read())
F=FASES[FASE]; CX,CY=mundo(*F["castelo"]); OY=CY-6.25; TEM="rio" in F
if NF>1: rng=np.random.default_rng(100+NF); kit.rng=rng                              # cada fase com o seu sorteio; a 1 e a aprovada
ROTAS=[curva(mm(*r),2.6) for r in F["rotas"]]; ROTA=np.concatenate(ROTAS); RIO=curva(mm(*F["rio"]),2.4) if TEM else A([900.,900.],[900.,901.],[900.,902.],[900.,903.],[900.,904.]); PONTES=[(A(*mundo(x,y)),e) for x,y,e in F.get("pontes",())]; LP=LA+.70
LAGO,RL=(A(*mundo(*F["lago"][:2])),F["lago"][2]) if "lago" in F else (A(900.,900.),0.); PASSO=(np.atleast_1d(F["passo"])-W/2)/ESC if "passo" in F else None; DS=(NF-1)*2.3
def linha(s):                                                                      # pe do penhasco; com "passo", ele abre e a estrada desce pelo vao
    q=-36.6-1.1*np.sin(s*.42+1.9+DS)-.5*np.sin(s*1.13+.7+DS)-1.5*np.sin(s*.15+.4+DS)-np.maximum(0,-24-s)*.4-np.maximum(0,s-26)*.22; return q if PASSO is None else q-24*np.max([sm(np.abs(s-p-.35*np.sin(q*2)),5.4,3.7) for p in PASSO],0)
def cliff(x,y): return linha(x+y)-(x-y)
def agua(P): P=np.atleast_2d(P); d,k=dist(P,RIO); return np.minimum(d,np.maximum(0,np.linalg.norm(P-LAGO,axis=1)-RL+LA)),k
def plato(x,y): q=np.maximum(np.abs(x-CX)-3.1,np.abs(y-CY)-3.1); return q+.22*ruido(np.stack([x,y,0*x],-1),.8,4,2)
def altura(x,y,dr=None,da=None):
    p=np.stack([x,y],-1); dr=dist(p,ROTA)[0] if dr is None else dr; da=agua(p)[0] if da is None else da; z=.16*ruido(np.stack([x,y,0*x],-1),.35,1)*sm(dr,LR,LR+1.5)
    z=np.maximum(z,PLAT*sm(-plato(x,y),-.10,.12)); ram=np.clip((y-OY-1.55)/(3.0-1.55),0,1)*PLAT; z=np.where((np.abs(x-CX)<1.25)&(y<OY+3.3)&(y>OY+1.),np.maximum(ram,0),z)
    z=np.where(cliff(x,y)>0,2.9+.2*z,z); b=da+.10*ruido(np.stack([x,y,0*x],-1),1.6,2); return z-sm(-b,-LA-.28,-LA+.10)*np.where(cliff(x,y)>0,.35,1)
# ---------------- chao
G=.066; us=np.arange(-40.6,40.6,G); vs=np.arange(-47,46.5,G); U,Vv=np.meshgrid(us,vs,indexing="ij"); X=((U+Vv)/2).ravel(); Y=((U-Vv)/2).ravel(); P2=np.stack([X,Y],-1); dr,kr=dist(P2,ROTA); da,ka=agua(P2); Zc=altura(X,Y,dr,da); P3=np.stack([X,Y,Zc],-1); PR=P3+[(NF-1)*13.7,(NF-1)*5.3,0]
n1=ruido(PR*[1,1,0],.55,11); n2=ruido(PR*[1,1,0],1.7,12); n3=ruido(PR*[1,1,0],4.5,13); n0=ruido(PR*[1,1,0],.16,15); bd=dr+.13*n2+.10*n3
tg=.49+.11*np.tanh(n1*3)+.06*np.tanh(n2*3)+.05*np.tanh(n0*3); tg-=.14*sm(-dr,-LR-.75,-LR-.15); tg-=.10*sm(-plato(X,Y),-1.0,0.)*(Zc<.4); tt=.60+.12*n1+.10*n2-.20*sm(bd,LR-.40,LR+.05)
if MUNDO!="natural": tg=chao_tom(tg,PR,U.ravel(),Vv.ravel())
nu,nv=U.shape; i,j=np.meshgrid(np.arange(nu-1),np.arange(nv-1),indexing="ij"); q=(i*nv+j).ravel(); Q=np.stack([q,q+nv,q+nv+1,q+1],-1); m=lambda a:a[Q].mean(1)
baixo=m(cliff(X,Y))<0; tp=np.where(m(Zc)<-.45,2,np.where((m(bd)<LR)&baixo,1,np.where((Zc[Q].max(1)-Zc[Q].min(1))>.11,3,0))); CH=novo()
for k,mat,t in((0,"grama",tg),(1,"terra",tt),(2,MARGEM,.35+.1*n2 if MARGEM=="terra" else .62+.2*n2),(3,"penhasco",.45+.2*n3)):
    f=Q[tp==k]
    if len(f): u,iv=np.unique(f,return_inverse=True); add(mat,P3[u],[iv.reshape(-1,4)],t[u],CH,None,True)
# agua: riscos correndo, funda no meio, espuma na margem e no pe da cachoeira
LG=lambda q,e,s,d,f:(1-f)*ruido(q-A(d*f,0,0),e,s)+f*ruido(q-A(d*(f-1),0,0),e,s)
f=Q[((da<LA+.35)&(cliff(X,Y)<.0))[Q].all(1)]
if len(f):
    u,iv=np.unique(f,return_inverse=True); ao=ka[u]*.12; lat=da[u]; qa=np.stack([ao*.55,lat*3.0,0*ao],-1); q0=np.full(len(u),99.)
    if TEM:
        r0=RIO[ka[u].min()+4]
        if NF>1: k=np.nonzero(cliff(RIO[:,0],RIO[:,1])<.15)[0][0]; t=RIO[k+3]-RIO[k]; r0=RIO[k]+t/np.linalg.norm(t)*.8
        q0=np.hypot(X[u]-r0[0],Y[u]-r0[1])
    else: an=np.arctan2(Y[u]-LAGO[1],X[u]-LAGO[0]); ao=an*3; qa=np.stack([(X[u]+Y[u])*.32,(X[u]-Y[u])*.9,0*ao],-1)       # lago: ondas largas na horizontal
    esp=sm(lat+.12*ruido(np.stack([ao*2,lat,0*ao],-1),1.4,23),LA-.30,LA-.14)*(ruido(np.stack([ao*1.3,0*ao,0*ao],-1),1.,24)>-.35)
    AG=lambda f:np.where(q0<1.3+.3*ruido(qa,2,25+int(f*4)),.97,np.maximum(.40+(.30*LG(qa,1.,21,.9,f)+.12*LG(qa,2.6,22,.9,f))*(1+1.2*f*(1-f))-.10*(lat<.6),.95*esp))
    add("agua",np.stack([X[u],Y[u],0*ao-.42],-1),[iv.reshape(-1,4)],AG(0.),novo(),None,True)
del X,Y,P2,P3,PR,Zc,U,Vv,us,vs,dr,kr,da,ka,n0,n1,n2,n3,bd,tg,tt,Q,i,j,q,baixo,tp,f,u,iv
ALT=lambda x,y:altura(np.atleast_1d(np.asarray(x,float)),np.atleast_1d(np.asarray(y,float)))
drio=lambda x,y:agua([x,y])[0][0]; drota=lambda x,y:dist(A([x,y]),ROTA)[0][0]
livre=lambda x,y,fr=1.6,fa=1.75,pl=.3:drota(x,y)>fr and drio(x,y)>fa and plato(A(x),A(y))[0]>pl
def na_ponte(p,l): return any(abs(p[i]-c[i])<LP+l and abs(p[1-i]-c[1-i])<1.4 for c,e in PONTES for i in((1,) if e=="y" else (0,)))
estrada(ROTAS,lambda p,f:na_ponte(p,-.1) or (p[1]>OY+f and abs(p[0]-CX)<1.5) or cliff(*p)>-.2)
def ponte(c,e):
    """arco de pedra ao longo de y; com e="x" tudo e espelhado na diagonal"""
    arco=lambda y:.34*(1-(y/LP)**2); S=np.array([[0,1,0],[1,0,0],[0,0,1]])
    def B(mat,q,tam,tom,b=.03,R=None,treme=0.): q,tam=A(*q),A(*tam); blocos(mat,(S@q if e=="x" else q)+A(*c,0),S@tam if e=="x" else tam,tom,0.,b,R=S@R@S if R is not None and e=="x" else R,treme=treme)
    for y in np.arange(-LP,LP+.01,.29):
        xs=np.linspace(-1.12,1.12,6)
        for a_,b_ in zip(xs,xs[1:]): B("laje",((a_+b_)/2+rng.uniform(-.02,.02),y,arco(y)-.02),((b_-a_)*.94,.27,.20),.60+rng.uniform(-.10,.10),treme=.008)
    for sx in(-1,1):
        x=sx*1.24; r=LA+.10
        for y in np.arange(-LP,LP+.01,.36): B("muro",(x,y,arco(y)+.16),(.26,.35,.42),.52+rng.uniform(-.12,.12),.035,treme=.010); B("meiofio",(x,y,arco(y)+.42),(.36,.37,.13),.60+rng.uniform(-.08,.08),treme=.008)
        for a_ in np.linspace(.12,math.pi-.12,13): k=a_-math.pi/2; B("muro",(x+sx*.03,-math.cos(a_)*r,-.62+math.sin(a_)*.76),(.30,.32,.26),.50+rng.uniform(-.14,.14),R=np.array([[1,0,0],[0,math.cos(k),math.sin(k)],[0,-math.sin(k),math.cos(k)]]))
        B("escuro",(x-sx*.06,0,-.30),(.1,r*1.95,.6),.4)
        for sy in(-1,1): q=A(x,sy*(LP+.12)); q=q[::-1] if e=="x" else q; pilar(c[0]+q[0],c[1]+q[1],0,.52,.98,True)
for k,r in MARCOS.items():                                                       # nenhuma construcao em cima da estrada ou da agua
    if k in F: x,y=mundo(*F[k]); assert drota(x,y)>LR+r and drio(x,y)>LA+r,(k,drota(x,y),drio(x,y))
[ponte(c,e) for c,e in PONTES]; TR=np.array(tela(*np.concatenate([ROTA]+[LAGO+np.stack([np.cos(q),np.sin(q)],-1)*r for r in(RL,RL*.6,.1) for q in[np.linspace(0,6.28,40)] if RL]).T)).T; KX,KY=F["castelo"]
def tapa(x,y,z=0,l=62,a=205):
    """isto aqui esconderia estrada, castelo ou o caminho do patio?"""
    X_,Y_=tela(x,y,z); r=(np.abs(TR[:,0]-X_)<l+62)&(TR[:,1]<Y_+40)&(TR[:,1]>Y_-a-34); return r.any() or (KX-450<X_<KX+450 and KY-590<Y_<KY+410) or (abs(X_-KX)<200 and KY<Y_<KY+540) or any(abs(X_-a)<l+110 and b-60<Y_<b+a_+60 for (a,b),a_ in((F[k],a) for k in MARCOS if k in F))
print("chao pronto",flush=True); RS=rng.bit_generator.state; AC=[min(KX-340,W-990),max(KY-950,0)]; AC+=[AC[0]+990,AC[1]+1160]   # o quadro do castelo nunca sai do mapa
exec(open(os.path.join(AQUI,"campo_enfeites.py"),encoding="utf8").read())
[L.pop(c) for c in list(L) if c[0]=="fxfogo"]; BASEF=list(FOGOS); import json
def zr(R):
    z=ALT(R[:,0],R[:,1])
    for c,e in PONTES: i=int(e=="y"); dp=np.abs(R[:,i]-c[i]); z=np.where((np.abs(R[:,1-i]-c[1-i])<.5)&(dp<LP),.34*(1-(dp/LP)**2)+.08,z)
    return np.c_[R,z+.05]
vs=np.linspace(-42,42,43); vl=linha(vs); np.savez(ARG[0]+"_rota.npz",**(dict(rio=np.c_[RIO,0*RIO[:,0]-.42],ponte=[(*(c+q*(A(0,1) if e=="y" else A(1,0))),0) for c,e in PONTES for q in(-2.5,2.5)]) if TEM else {}),**(dict(lago=[(LAGO[0]+RL*math.cos(a),LAGO[1]+RL*math.sin(a),-.42) for a in np.linspace(0,2*math.pi,33)[:-1]]) if "lago" in F else {}),penhasco=np.c_[(vs+vl)/2,(vs-vl)/2,0*vs],fundo=-vl.max(),**{k:zr(r) for k,r in zip("ABCDEF",ROTAS)})
print("comprimento",[round(len(r)*.12,1) for r in ROTAS],flush=True)
def some(): [bpy.data.meshes.remove(o.data) for o in [o for o in bpy.data.objects if o.type=="MESH"]]
if ARG[2]=="moinho":                                                              # o pedaco do mapa em volta dele sem as pas, e as pas sozinhas em 12 quadros (um quarto de volta)
    X_,Y_=map(round,tela(*MOINHO["pe"])); ar=[X_-190,Y_-370,X_+190,Y_+90]; monta(ar); limpa(); foto(f"{ARG[0]}_moinho",3,ar); some(); q=MOINHO["c"]-A(0,.16,0); json.dump(dict(area=ar,pe=[X_,Y_],eixo=[float(v) for v in tela(*q)]),open(ARG[0]+"_moinho_onde.json","w"))
    for i in range(12 if len(ARG)>3 else 0): L.clear(); pas(.42+i*math.pi/24); monta(ar); limpa(); foto(f"{ARG[0]}_pas{i}",3,ar); some()
    print("moinho pronto",flush=True); sys.exit()
SO_AGUA=ARG[2]=="agua"
for i,(x0,y0) in enumerate(() if SO_AGUA else ((0,0),(1920,0),(0,1080),(1920,1080))): ar=[max(x0-32,0),max(y0-32,0),min(x0+1952,W),min(y0+1112,H)]; monta(ar); limpa(); foto(f"{ARG[0]}_p{i}",3,ar); some()
if SO_AGUA or len(ARG)>3 and "agua" in F:                                                                   # "jogo": a agua em 8 quadros, em dois pedacos (acima e abaixo da ponte)
    ar=F["agua"]; monta([min(a[0] for a in ar),0,max(a[2] for a in ar),H]); ob={o.name:o.data for o in bpy.data.objects if o.type=="MESH"}; ag,qd=ob["agua"],ob.get("queda"); assert len(ag.vertices)==len(AG(0.)),"agua cortada"
    for fr in range(8):
        f=fr/8; ag.attributes["tom"].data.foreach_set("value",AG(f).astype(np.float32)); ag.update()
        if qd: qd.attributes["tom"].data.foreach_set("value",QD(f).astype(np.float32)); qd.update()
        for n,a in zip("AB",ar): limpa(); foto(f"{ARG[0]}_agua{n}{fr}",2,a)
    some()
if SO_AGUA: sys.exit()
monta(AC); FC={}
for q in ARG[2].split(","): r,e_=q.split(":"); e_=int(e_); ob=faz(r,e_); limpa(); foto(f"{ARG[0]}_{r}{e_}",3,AC); [bpy.data.meshes.remove(o.data) for o in ob]; FC[f"{r}_{e_}"]=([] if e_==2 else list(FOGOS))+([(CX+.7,CY-1.1,PLAT+3.35),(CX+2.3,CY-2.0,PLAT+1.9)] if e_==1 else [(CX+.2,CY-.9,PLAT+1.0),(CX+1.9,CY-1.5,PLAT+.5),(CX-1.6,CY-2.1,PLAT+.35)] if e_==2 else [])
json.dump(dict(base=BASEF,castelo=FC,centro=[CX,CY,PLAT],ac=AC[:2]),open(ARG[0]+"_fogos.json","w"))
