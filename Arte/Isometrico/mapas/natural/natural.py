"""mapa Natural: estrada em zigue-zague, rio com ponte, castelo no plato. blender -b --python natural.py -- saida [x0,y0,x1,y1]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); ARG=sys.argv[sys.argv.index("--")+1:]
from kit import *; bpy.ops.wm.read_factory_settings(use_empty=True); LISO=((1,1,1),0)
PED=(.52,.95,.06,8,.22); VEG=(.62,.95,0,1,.06)
PAL.update(dict(
 grama=("173a33 1f5038 2f6b3a 46873c 66a544 8dc04f b9d765",(.50,.95,0,1,0),((.9,.9,.9),.10)), capim=("173a33 24583a 37763c 549640 7cb748 a9d45c d6ec86",(.45,.95,0,1,0),LISO),
 terra=("3b2430 5a3638 7d4f3e a16d48 c08c58 d8ac72 ecca94",(.50,.95,0,1,0),((2.2,2.2,2.2),.13)), laje=("33304a 4d4a62 6d6a7c 8f8c94 afaca8 cdc8b8 e8e2cc",PED,((5,5,5),.10)), meiofio=("2e2c44 47455e 66647a 8a8896 b0aeb0 d2cec4 efe9d8",PED,((5,5,5),.12)),
 rocha=("231f3a 383454 54506e 757188 9a96a2 bdb9b6 dedaca",PED,((3,3,5),.14)), penhasco=("251d38 3f2f4a 604a58 836a68 a58a7a c6ab8e e2ccaa",PED,((1.6,1.6,6),.16)), musgo=("17382f 225038 356b38 52883c 78a946 a6ca5a cfe57e",VEG,((5,5,5),.16)),
 folha=("10302f 164537 226039 387f3c 5aa142 88c24e bfe06c",VEG,LISO), folha2=("1c3428 2b4d2c 446a30 658a36 8fab40 b9c954 dfe67e",VEG,LISO), folha3=("4a1c2c 7a2c30 a84630 cf6a34 e89442 f5bf62 fde59a",VEG,LISO), pinho=("0c2632 123a3c 1c5344 2f6f4a 4a8c50 74ab5c a5c97a",VEG,LISO),
 tronco=("22141f 3c2229 5a3632 7c5040 a07054 c4966e",(.50,.95,.04,8,.18),((9,9,1.6),.18)), madeira=("24141c 432427 653a2f 8b5638 b27a4c d6a66c",(.48,.95,.08,10,.16),((8,8,3),.14)),
 agua=("123a5e 18557e 2076a0 3098bc 52bcd0 8cdce0 d8f8f4",(.16,1,.10,20,0),LISO), queda=("2076a0 3a9cc0 66c0d6 9cdfe6 d4f5f4 ffffff",(.10,1,0,1,0),LISO),
 muro=("2b2a48 454565 646684 878aa2 abaebb cfcfca f0ecdc",PED,((4,4,4),.11)), muroesc=("221f3a 37355a 51506f 6f7089 9294a4 b8b9bc",PED,((4,4,4),.11)), telha=("121a4a 1c2f74 2a4c9e 3c70c4 5a98de 8cc2ee c4e6f8",(.52,.95,.14,14,.20),((6,6,6),.10)),
 ouro=("3a1c1c 6e3e20 a86c2a d89e3c f4cc64 fff4b4",(.40,.95,.36,26,.30),LISO), azul=("141646 20307c 2e50ac 4678d0 78a8e8",(.48,.95,0,1,.12),((3,3,8),.10)), ferro=("16162a 2a2c44 464a64 6c7288 9ca4b0 d4dade",(.38,.95,.34,30,.30),LISO),
 trigo=("4e2c26 7c4a2c ab7234 d29c44 ebc460 fae692",VEG,LISO), florb=("8c9cc8 dfe6f4 ffffff",(.3,.7,0,1,0),LISO), flor=("8a3058 d25a80 f7a0b0",(.3,.7,0,1,0),LISO), escuro=("0e0a1c 1a1430 2c2442",(.2,.6,0,1,.1),LISO),
 fxjanela=("e87830 ffb648 ffe88c",(0,1,0,1,0),LISO), fxfogo=("f05a28 ffa038 ffe070 fffbd0",(0,1,0,1,0),LISO), cogu=("5c1428 a02434 d84c40 f49070",(.5,.9,.2,20,.2),LISO), pano=("3a1a34 74283c b0443c dc7450 f4ac7c",(.46,.95,0,1,.14),LISO)))
# ---------------- tracado
def curva(P,r,passo=.12):
    """linha quebrada com os cantos arredondados"""
    P=[A(*p) for p in P]; Q=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        u=(a-b)/np.linalg.norm(a-b); v=(c-b)/np.linalg.norm(c-b); p0=b+u*r; p2=b+v*r; Q+=[(1-t)**2*p0+2*t*(1-t)*b+t*t*p2 for t in np.linspace(0,1,44)]
    Q.append(P[-1]); Q=np.array(Q); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]); t=np.arange(0,s[-1],passo); return np.stack([np.interp(t,s,Q[:,i]) for i in(0,1)],-1)
def dist(P,C):
    """distancia a linha e posicao ao longo dela"""
    P=np.atleast_2d(P); d=np.empty(len(P)); k=np.empty(len(P),int)
    for i in range(0,len(P),20000): q=((P[i:i+20000,None]-C[None])**2).sum(-1); k[i:i+20000]=q.argmin(1); d[i:i+20000]=np.sqrt(q.min(1))
    return d,k
CX,CY=7.45,6.25; ROTA=curva([(-19,1.9),(-13.1,1.9),(-1.0,1.9),(-1.0,-7.2),(7.45,-7.2),(7.45,3.2)],2.0)
ROTA=curva([mundo(-160,470),mundo(420,186),mundo(1010,478),mundo(560,700),mundo(980,905),(7.45,-1.),(7.45,3.6)],2.5); RIO=curva([(-6.2,13.2),(-4.6,10.6),(.2,7.2),(2.2,2.6),(6.2,-1.4),(9.8,-4.2),(12.4,-5.2),(19,-10.5)],1.6)
LR=1.12; LA=1.02                                              # meia largura da estrada e do rio
PONTE=A(7.45,-2.62)
def cliff(x,y): d=x-y; s=x+y; return -(d+17.2+1.1*np.sin(s*.42+.6)+.5*np.sin(s*1.13)+np.where(s<-2,(-2-s)*.34,0))   # >0 = la em cima
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
PLAT=.75
def plato(x,y): q=np.maximum(np.abs(x-CX)-3.1,np.abs(y-CY)-3.1); return q+.22*ruido(np.stack([x,y,0*x],-1),.8,4,2)
def altura(x,y,dr=None,da=None):
    p=np.stack([x,y],-1); dr=dist(p,ROTA)[0] if dr is None else dr; da=dist(p,RIO)[0] if da is None else da; z=.16*ruido(np.stack([x,y,0*x],-1),.35,1)*sm(dr,LR,LR+1.5)
    z=np.maximum(z,PLAT*sm(-plato(x,y),-.10,.12)); ram=np.clip((y-1.55)/(3.0-1.55),0,1)*PLAT; z=np.where((np.abs(x-CX)<1.25)&(y<3.3)&(y>1.),np.maximum(ram,0),z)
    z=np.where(cliff(x,y)>0,2.9+.2*z,z); bei=.10*ruido(np.stack([x,y,0*x],-1),1.6,2); z=z-(1.0+z*0)*sm(-(da+bei),-LA-.28,-LA+.10)*np.where(cliff(x,y)>0,.35,1); return z
# ---------------- chao
G=.045; us=np.arange(-20.6,20.6,G); vs=np.arange(-24.5,24.0,G)          # malha alinhada com a tela: u=x+y  v=x-y
U,Vv=np.meshgrid(us,vs,indexing="ij"); X=((U+Vv)/2).ravel(); Y=((U-Vv)/2).ravel(); P2=np.stack([X,Y],-1); dr,kr=dist(P2,ROTA); da,ka=dist(P2,RIO); Zc=altura(X,Y,dr,da); P3=np.stack([X,Y,Zc],-1); print("chao",len(X),flush=True)
n1=ruido(P3*[1,1,0],.55,11); n2=ruido(P3*[1,1,0],1.7,12); n3=ruido(P3*[1,1,0],4.5,13); bd=dr+.13*n2+.10*n3
tg=.49+.11*np.tanh(n1*3)+.06*np.tanh(n2*3); tg-= .14*sm(-dr,-LR-.75,-LR-.15); tg-=.10*sm(-plato(X,Y),-1.0,0.)*(Zc<.4); tt=.60+.12*n1+.10*n2-.20*sm(bd,LR-.40,LR+.05)
nu,nv=U.shape; i,j=np.meshgrid(np.arange(nu-1),np.arange(nv-1),indexing="ij"); q=(i*nv+j).ravel(); F=np.stack([q,q+nv,q+nv+1,q+1],-1); cF=F.mean(1); m=lambda a:a[F].mean(1)
incl=(Zc[F].max(1)-Zc[F].min(1))>.075; estr=(m(bd)<LR)&(m(cliff(X,Y))<0); leito=m(Zc)<-.45; tp=np.where(leito,2,np.where(estr,1,np.where(incl,3,0)))
CH=novo()
for k,mat,t in((0,"grama",tg),(1,"terra",tt),(2,"terra",.35+.1*n2),(3,"penhasco",.45+.2*n3)):
    f=F[tp==k]; u,iv=np.unique(f,return_inverse=True); add(mat,P3[u],[iv.reshape(-1,4)],t[u],CH,None,True)
# agua: riscos correndo + espuma na margem
f=(da<LA+.35)&(cliff(X,Y)<.0); f=f[F].all(1); Fa=F[f]; u,iv=np.unique(Fa,return_inverse=True); ao=ka[u]*.12; lat=da[u]; q=np.stack([ao*.55,lat*3.4,0*ao],-1); LG=lambda q,e,s,d,f:(1-f)*ruido(q-A(d*f,0,0),e,s)+f*ruido(q-A(d*(f-1),0,0),e,s); ta=.4; esp=sm(lat+.12*ruido(np.stack([ao*2,lat,0*ao],-1),1.4,23),LA-.30,LA-.14)*(ruido(np.stack([ao*1.3,0*ao,0*ao],-1),1.,24)>-.35); q0=np.hypot(X[u]-RIO[ka[u].min()+4,0],Y[u]-RIO[ka[u].min()+4,1]); AG=lambda f,q=q,lat=lat,esp=esp,q0=q0:np.where(q0<1.1+.3*ruido(q,2,25+int(f*4)),.97,np.maximum(.40+(.30*LG(q,1.,21,.9,f)+.12*LG(q,2.6,22,.9,f))*(1+.5*f*(1-f)*4*.6)-.10*(lat<.5),.95*esp)); ta=AG(0.)
add("agua",np.stack([X[u],Y[u],0*ao-.42],-1),[iv.reshape(-1,4)],ta,novo(),None,True)
ALT=lambda x,y:altura(np.atleast_1d(np.asarray(x,float)),np.atleast_1d(np.asarray(y,float)))
livre=lambda x,y,fr=1.6,fa=1.5,pl=.3:(dist(A([x,y]),ROTA)[0][0]>fr) and (dist(A([x,y]),RIO)[0][0]>fa) and plato(A(x),A(y))[0]>pl
# ---------------- estrada: lajes irregulares e meio-fio
def poligono(mat,pts,z0,h,tom,b=.045,oid=None):
    pts=np.asarray(pts); c=pts.mean(0); n=len(pts); d=c-pts; l=np.linalg.norm(d,axis=1,keepdims=True); den=pts+d/np.maximum(l,1e-6)*np.minimum(b,l*.4); z=ALT(pts[:,0],pts[:,1])*0+z0
    V=np.concatenate([np.c_[pts,z-.05],np.c_[pts,z+h*.55],np.c_[den,z+h]]); k=np.arange(n); k1=(k+1)%n; add(mat,V,[np.concatenate([np.stack([k,k1,k1+n,k+n],-1),np.stack([k+n,k1+n,k1+2*n,k+2*n],-1)]),np.stack([0*k[1:-1]+2*n,2*n+k[1:-1],2*n+k[1:-1]+1],-1)],np.r_[np.full(2*n,tom-.12),np.full(n,tom)],oid)
def corta(pol,a,n):
    out=[]
    for p,q in zip(pol,pol[1:]+pol[:1]):
        s,t=(p-a)@n,(q-a)@n
        if s<=0: out.append(p)
        if s*t<0: out.append(p+(q-p)*(s/(s-t)))
    return out
na_ponte=lambda x,y:abs(y-PONTE[1])<1.62 and abs(x-PONTE[0])<1.4
T=np.gradient(ROTA,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); Nn=np.stack([-T[:,1],T[:,0]],-1)
st=np.arange(len(ROTA))*.12; S=[]
for a_ in np.arange(0,st[-1],.52):
    for l in np.arange(-.72,.8,.48): S.append((a_+rng.uniform(-.17,.17)+.26*(int(round(l/.48))%2),l+rng.uniform(-.13,.13)))
S=np.array(S); k=np.clip((S[:,0]/.12).astype(int),0,len(ROTA)-1); C=ROTA[k]+Nn[k]*S[:,1:2]
for i,c in enumerate(C):
    if na_ponte(*c) or c[1]>1.4 and c[0]>6 or cliff(*c)>-.2: continue
    fal=ruido(A([c[0],c[1],0]),.9,31)[0]
    if fal>.42+.0*abs(S[i,1]) or rng.random()<.04: continue
    pol=[c+A(*o) for o in((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]
    for j in np.nonzero(np.abs(C-c).max(1)<1.1)[0]:
        if j!=i and len(pol)>2: v=C[j]-c; l=np.linalg.norm(v); pol=corta(pol,c+v/2-v/max(l,1e-6)*.035,v/max(l,1e-6)) if l>.05 else pol
    if len(pol)>2:
        pp=np.array(pol); dd,kk=dist(pp,ROTA); f_=np.minimum(1,(LR-.13)/np.maximum(dd,1e-6))[:,None]; pol=ROTA[kk]+(pp-ROTA[kk])*f_
        poligono("laje",pol,ALT(*c)[0],.05,.56+rng.uniform(-.14,.14)+.06*fal)
for lado in(-1,1):
    s=.2
    while s<st[-1]-.3:
        c=rng.uniform(.30,.52); k=min(int((s+c/2)/.12),len(ROTA)-1); p=ROTA[k]+Nn[k]*lado*(LR-.02+rng.uniform(-.04,.04)); s+=c*.98
        if na_ponte(*p) or p[1]>1.5 and p[0]>6 or cliff(*p)>-.2: continue
        if dist(p,ROTA)[0][0]<LR-.20: continue
        blocos("meiofio",[p[0],p[1],ALT(*p)[0]+.07],(c*.96,.25,.25+rng.uniform(0,.07)),.55+rng.uniform(-.12,.12),math.atan2(T[k,1],T[k,0])+rng.uniform(-.08,.08),.05,treme=.012)
# ---------------- ponte de pedra em arco
def ponte():
    c=PONTE; L_=1.72; arco=lambda y:.30*(1-(y/L_)**2)
    for y in np.arange(-L_,L_+.01,.29):
        xs=np.linspace(-1.12,1.12,6)
        for a_,b_ in zip(xs,xs[1:]): blocos("laje",[c[0]+(a_+b_)/2+rng.uniform(-.02,.02),c[1]+y,arco(y)-.02],((b_-a_)*.94,.27,.20),.60+rng.uniform(-.10,.10),0,.03,treme=.008)
    for sx in(-1,1):
        x=c[0]+sx*1.24
        for y in np.arange(-L_,L_+.01,.36): blocos("muro",[x,c[1]+y,arco(y)+.16],(.26,.35,.42),.52+rng.uniform(-.12,.12),0,.035,treme=.010); blocos("meiofio",[x,c[1]+y,arco(y)+.42],(.36,.37,.13),.60+rng.uniform(-.08,.08),0,.03,treme=.008)
        for a_ in np.linspace(.12,math.pi-.12,11): blocos("muro",[x+sx*.03,c[1]-math.cos(a_)*1.12,-.62+math.sin(a_)*.74],(.30,.30,.26),.50+rng.uniform(-.14,.14),R=np.array([[1,0,0],[0,math.cos(a_-math.pi/2),math.sin(a_-math.pi/2)],[0,-math.sin(a_-math.pi/2),math.cos(a_-math.pi/2)]]),b=.03)
        blocos("escuro",[x-sx*.06,c[1],-.30],(.1,2.2,.6),.4)
        for sy in(-1,1): pilar(x,c[1]+sy*(L_+.12),0,.52,.98,True)
def tocha(x,y,z,e=1.):
    torno("ferro",(x,y,z),(x,y,z+.16*e),[(0,.05*e),(.5,.07*e),(1,.17*e)],.55,8,suave=False); chama(x,y,z+.14*e,e)
def chama(x,y,z,e=1.):
    o=novo(); torno("fxfogo",(x,y,z),(x-.03*e,y+.02*e,z+.44*e),[(0,.08*e),(.22,.13*e),(.6,.075*e),(1,.005)],(.62,.30),7,o); torno("fxfogo",(x+.09*e,y-.09*e,z),(x+.07*e,y-.07*e,z+.26*e),[(0,.05*e),(.3,.085*e),(1,.005)],(1.3,.95),7,o)
def pilar(x,y,z,l,h,fogo=False,mat="muro"):
    blocos(mat,[x,y,z+.07],(l*1.25,l*1.25,.26),.42,0,.04); n=max(1,round((h-.2)/.24))
    for i in range(n): blocos(mat,[x,y,z+.2+(i+.5)*(h-.2)/n],(l,l,(h-.2)/n*.95),.52+rng.uniform(-.1,.1),0,.035)
    blocos("meiofio",[x,y,z+h+.05],(l*1.28,l*1.28,.12),.66,0,.03)
    if fogo: tocha(x,y,z+h+.10,1.1)
TR=np.array(tela(ROTA[:,0],ROTA[:,1])).T
def tapa(x,y,z=0,l=62,a=205):
    """arvore aqui esconderia estrada, castelo, ponte ou lavoura?"""
    X_,Y_=tela(x,y,z); r=(np.abs(TR[:,0]-X_)<l+62)&(TR[:,1]<Y_+40)&(TR[:,1]>Y_-a-34); return r.any() or (230<X_<640 and 250<Y_<620) or (1300<X_<1910 and 60<Y_<900) or (1430<X_<1850 and 800<Y_<1200)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"castelo.py"),encoding="utf8").read()); exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"racas.py"),encoding="utf8").read())
FOGOS=[]; _chama=chama
def chama(x,y,z,e=1.): FOGOS.append((x,y,z)); _chama(x,y,z,e)
def limpa(luz=True):
    for o in [o for o in bpy.data.objects if o.type in("CAMERA","LIGHT")]: bpy.data.objects.remove(o)
def faz(r,est):
    """monta so o castelo; devolve os objetos e as chamas"""
    global rng; L.clear(); FOGOS.clear(); s=rng.bit_generator.state; rng.bit_generator.state=RS; RACAS[r](CX,CY,PLAT); rng.bit_generator.state=s; estrago(est,CX,CY,PLAT,r); [L.pop(c) for c in list(L) if c[0]=="fxfogo"]; a=set(bpy.data.objects); monta(); return [o for o in bpy.data.objects if o not in a]
ponte(); RS=rng.bit_generator.state
MODO=ARG[1] if len(ARG)>1 else "base"; AC=[1290,0,1920,760]
if MODO=="previa":                                          # so chao + castelos pedidos: raca:estado,...
    monta(); 
    for q in ARG[2].split(","): r,e_=q.split(":"); ob=faz(r,int(e_)); limpa(); foto(f"{ARG[0]}_{r}{e_}",3,AC); [bpy.data.meshes.remove(o.data) for o in ob]
    sys.exit()
antes=dict(L); L.clear(); nf=len(FOGOS); castelo(CX,CY,PLAT); L.clear(); L.update(antes); del FOGOS[nf:]       # gasta o mesmo sorteio da versao aprovada
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"mato.py"),encoding="utf8").read())
[L.pop(c) for c in list(L) if c[0]=="fxfogo"]; BASEF=list(FOGOS); monta(); import json
zp=ALT(ROTA[:,0],ROTA[:,1]); dp=np.abs(ROTA[:,1]-PONTE[1]); zp=np.where((ROTA[:,0]>6.8)&(dp<1.72),np.maximum(zp,.30*(1-(dp/1.72)**2)+.08),zp); np.savez(ARG[0]+"_rota.npz",R=np.c_[ROTA,zp+.05]); foto(ARG[0]+"_base",3)
ob={o.name:o.data for o in bpy.data.objects if o.type=="MESH"}; ag,qd=ob["agua"],ob["queda"]
for fr in range(8):
    f=fr/8; ag.attributes["tom"].data.foreach_set("value",AG(f).astype(np.float32)); qd.attributes["tom"].data.foreach_set("value",QD(f).astype(np.float32)); ag.update(); qd.update(); limpa(); foto(f"{ARG[0]}_agua{fr}",2,[1000,0,1460,1080])
FC={}
for r in RACAS:
    for e_ in range(3):
        o_=faz(r,e_); limpa(); foto(f"{ARG[0]}_{r}{e_}",3,AC); [bpy.data.meshes.remove(o.data) for o in o_]; FC[f"{r}_{e_}"]=[[] if e_==2 else list(FOGOS),[(CX+.7,CY-1.1,PLAT+3.35),(CX+2.3,CY-2.0,PLAT+1.9)] if e_==1 else [(CX+.2,CY-.9,PLAT+1.0),(CX+1.9,CY-1.5,PLAT+.5),(CX-1.6,CY-2.1,PLAT+.35)] if e_==2 else []]
        FC[f"{r}_{e_}"]=sum(FC[f"{r}_{e_}"],[])
json.dump(dict(base=BASEF,castelo=FC,centro=[CX,CY,PLAT]),open(ARG[0]+"_fogos.json","w"))
for o in [o for o in bpy.data.objects if o.type=="MESH"]: bpy.data.objects.remove(o)
L.clear(); _chama(0,0,0,1.1); monta(); fg=[o for o in bpy.data.objects if o.type=="MESH"][0].data; F0=np.empty(len(fg.vertices)*3,np.float32); fg.vertices.foreach_get("co",F0); F0=F0.reshape(-1,3); hh=F0[:,2]
for fr in range(8):
    f=fr/8; w=np.sin(hh*9-f*2*np.pi)*hh*.20; V=F0.copy(); V[:,0]+=w*.7; V[:,1]+=w*.7; V[:,2]=hh*(1+.16*np.sin(f*4*np.pi)); fg.vertices.foreach_set("co",V.ravel()); fg.update(); limpa(); foto(f"{ARG[0]}_fogo{fr}",3,[936,492,984,552])
