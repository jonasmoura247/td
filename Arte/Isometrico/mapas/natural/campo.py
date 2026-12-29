"""mapa Natural grande, 3840x2160, uma fase por vez. blender -b --python campo.py -- saida fase raca:estado,..."""
import sys,os; AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI); ARG=sys.argv[sys.argv.index("--")+1:]
import kit; kit.W,kit.H=3840,2160
from kit import *; bpy.ops.wm.read_factory_settings(use_empty=True); LISO=((1,1,1),0); FASE=ARG[1]
exec(open(os.path.join(AQUI,"natural.py"),encoding="utf8").read().split("\nPED=")[1].split("# ----")[0].join(("PED=","")))   # mesmas cores do mapa pequeno
exec(open(os.path.join(AQUI,"comum.py"),encoding="utf8").read()); PLAT=.75; LR=1.12; LA=1.25; mm=lambda *p:[mundo(*q) for q in p]
CX,CY=mundo(3190,1150); OY=CY-6.25; PORTAO=(CX,CY-2.65)
# ---------------- o que muda de fase para fase (pixels do mapa): estradas ate o portao, rio, onde a ponte cruza (distancia ate o castelo), bosques (x,y,rx,ry)
F=dict([("1",dict(rotas=[mm((-160,930),(840,430),(2030,1025),(1200,1440),(1925,1782.5))+[PORTAO]],rio=mm((2500,-240),(2440,180),(2290,560),(2430,900),(2290,1322),(2565,1462.5),(2850,1605),(2960,1830),(2870,2060),(3000,2420)),ponte=13.,agua=((2190,0,2740,1500),(2540,1440,3080,2160)),
  bosques=((330,1480,330,260),(820,1960,420,130),(1500,2030,300,90),(2080,360,170,70),(2850,420,260,70),(300,500,240,50),(3700,1500,140,200),(1030,900,130,50),(2560,1960,170,90),(3420,2060,400,60)),
  lavoura=(3450,1680),casa=(3215,1830),moinho=(2720,900),ruina=(620,1150),circulo=(900,1590)))])[FASE]
ROTAS=[curva(r,2.6) for r in F["rotas"]]; ROTA=np.concatenate(ROTAS); RIO=curva(F["rio"],2.4); PONTE=A(CX,CY-F["ponte"]); LP=LA+.70
def linha(s): return -36.6-1.1*np.sin(s*.42+1.9)-.5*np.sin(s*1.13+.7)-1.5*np.sin(s*.15+.4)-np.maximum(0,-24-s)*.4-np.maximum(0,s-26)*.22   # pe do penhasco
def cliff(x,y): return linha(x+y)-(x-y)
def plato(x,y): q=np.maximum(np.abs(x-CX)-3.1,np.abs(y-CY)-3.1); return q+.22*ruido(np.stack([x,y,0*x],-1),.8,4,2)
def altura(x,y,dr=None,da=None):
    p=np.stack([x,y],-1); dr=dist(p,ROTA)[0] if dr is None else dr; da=dist(p,RIO)[0] if da is None else da; z=.16*ruido(np.stack([x,y,0*x],-1),.35,1)*sm(dr,LR,LR+1.5)
    z=np.maximum(z,PLAT*sm(-plato(x,y),-.10,.12)); ram=np.clip((y-OY-1.55)/(3.0-1.55),0,1)*PLAT; z=np.where((np.abs(x-CX)<1.25)&(y<OY+3.3)&(y>OY+1.),np.maximum(ram,0),z)
    z=np.where(cliff(x,y)>0,2.9+.2*z,z); b=da+.10*ruido(np.stack([x,y,0*x],-1),1.6,2); return z-sm(-b,-LA-.28,-LA+.10)*np.where(cliff(x,y)>0,.35,1)
# ---------------- chao
G=.066; us=np.arange(-40.6,40.6,G); vs=np.arange(-47,46.5,G); U,Vv=np.meshgrid(us,vs,indexing="ij"); X=((U+Vv)/2).ravel(); Y=((U-Vv)/2).ravel(); P2=np.stack([X,Y],-1); dr,kr=dist(P2,ROTA); da,ka=dist(P2,RIO); Zc=altura(X,Y,dr,da); P3=np.stack([X,Y,Zc],-1)
n1=ruido(P3*[1,1,0],.55,11); n2=ruido(P3*[1,1,0],1.7,12); n3=ruido(P3*[1,1,0],4.5,13); n0=ruido(P3*[1,1,0],.16,15); bd=dr+.13*n2+.10*n3
tg=.49+.11*np.tanh(n1*3)+.06*np.tanh(n2*3)+.05*np.tanh(n0*3); tg-=.14*sm(-dr,-LR-.75,-LR-.15); tg-=.10*sm(-plato(X,Y),-1.0,0.)*(Zc<.4); tt=.60+.12*n1+.10*n2-.20*sm(bd,LR-.40,LR+.05)
nu,nv=U.shape; i,j=np.meshgrid(np.arange(nu-1),np.arange(nv-1),indexing="ij"); q=(i*nv+j).ravel(); Q=np.stack([q,q+nv,q+nv+1,q+1],-1); m=lambda a:a[Q].mean(1)
baixo=m(cliff(X,Y))<0; tp=np.where(m(Zc)<-.45,2,np.where((m(bd)<LR)&baixo,1,np.where((Zc[Q].max(1)-Zc[Q].min(1))>.11,3,0))); CH=novo()
for k,mat,t in((0,"grama",tg),(1,"terra",tt),(2,"terra",.35+.1*n2),(3,"penhasco",.45+.2*n3)):
    f=Q[tp==k]; u,iv=np.unique(f,return_inverse=True); add(mat,P3[u],[iv.reshape(-1,4)],t[u],CH,None,True)
# agua: riscos correndo, funda no meio, espuma na margem e no pe da cachoeira
LG=lambda q,e,s,d,f:(1-f)*ruido(q-A(d*f,0,0),e,s)+f*ruido(q-A(d*(f-1),0,0),e,s)
f=Q[((da<LA+.35)&(cliff(X,Y)<.0))[Q].all(1)]; u,iv=np.unique(f,return_inverse=True); ao=ka[u]*.12; lat=da[u]; qa=np.stack([ao*.55,lat*3.0,0*ao],-1); esp=sm(lat+.12*ruido(np.stack([ao*2,lat,0*ao],-1),1.4,23),LA-.30,LA-.14)*(ruido(np.stack([ao*1.3,0*ao,0*ao],-1),1.,24)>-.35); r0=RIO[ka[u].min()+4]; q0=np.hypot(X[u]-r0[0],Y[u]-r0[1])
AG=lambda f:np.where(q0<1.3+.3*ruido(qa,2,25+int(f*4)),.97,np.maximum(.40+(.30*LG(qa,1.,21,.9,f)+.12*LG(qa,2.6,22,.9,f))*(1+1.2*f*(1-f))-.10*(lat<.6),.95*esp))
add("agua",np.stack([X[u],Y[u],0*ao-.42],-1),[iv.reshape(-1,4)],AG(0.),novo(),None,True)
del X,Y,P2,P3,Zc,U,Vv,us,vs,dr,kr,da,ka,n0,n1,n2,n3,bd,tg,tt,Q,i,j,q,baixo,tp,f,u,iv
ALT=lambda x,y:altura(np.atleast_1d(np.asarray(x,float)),np.atleast_1d(np.asarray(y,float)))
drio=lambda x,y:dist(A([x,y]),RIO)[0][0]; drota=lambda x,y:dist(A([x,y]),ROTA)[0][0]
livre=lambda x,y,fr=1.6,fa=1.75,pl=.3:drota(x,y)>fr and drio(x,y)>fa and plato(A(x),A(y))[0]>pl
estrada(ROTAS,lambda p,f:(abs(p[1]-PONTE[1])<LP-.1 and abs(p[0]-PONTE[0])<1.4) or (p[1]>OY+f and abs(p[0]-CX)<1.5) or cliff(*p)>-.2)
def ponte():
    c=PONTE; arco=lambda y:.34*(1-(y/LP)**2)
    for y in np.arange(-LP,LP+.01,.29):
        xs=np.linspace(-1.12,1.12,6)
        for a_,b_ in zip(xs,xs[1:]): blocos("laje",[c[0]+(a_+b_)/2+rng.uniform(-.02,.02),c[1]+y,arco(y)-.02],((b_-a_)*.94,.27,.20),.60+rng.uniform(-.10,.10),0,.03,treme=.008)
    for sx in(-1,1):
        x=c[0]+sx*1.24; r=LA+.10
        for y in np.arange(-LP,LP+.01,.36): blocos("muro",[x,c[1]+y,arco(y)+.16],(.26,.35,.42),.52+rng.uniform(-.12,.12),0,.035,treme=.010); blocos("meiofio",[x,c[1]+y,arco(y)+.42],(.36,.37,.13),.60+rng.uniform(-.08,.08),0,.03,treme=.008)
        for a_ in np.linspace(.12,math.pi-.12,13): k=a_-math.pi/2; blocos("muro",[x+sx*.03,c[1]-math.cos(a_)*r,-.62+math.sin(a_)*.76],(.30,.32,.26),.50+rng.uniform(-.14,.14),R=np.array([[1,0,0],[0,math.cos(k),math.sin(k)],[0,-math.sin(k),math.cos(k)]]),b=.03)
        blocos("escuro",[x-sx*.06,c[1],-.30],(.1,r*1.95,.6),.4); [pilar(x,c[1]+sy*(LP+.12),0,.52,.98,True) for sy in(-1,1)]
MARCOS=dict(lavoura=2.6,casa=1.7,moinho=1.4,ruina=1.7,circulo=2.2)      # raio de cada construcao
for k,r in MARCOS.items():                                                       # nenhuma construcao em cima da estrada ou do rio
    if k in F: x,y=mundo(*F[k]); assert drota(x,y)>LR+r and drio(x,y)>LA+r,(k,drota(x,y),drio(x,y))
ponte(); TR=np.array(tela(ROTA[:,0],ROTA[:,1])).T
def tapa(x,y,z=0,l=62,a=205):
    """isto aqui esconderia estrada, castelo ou o caminho do patio?"""
    X_,Y_=tela(x,y,z); r=(np.abs(TR[:,0]-X_)<l+62)&(TR[:,1]<Y_+40)&(TR[:,1]>Y_-a-34); return r.any() or (2740<X_<3640 and 560<Y_<1560) or any(abs(X_-a)<l+110 and b-60<Y_<b+a_+60 for (a,b),a_ in((F[k],a) for k in MARCOS if k in F))
print("chao pronto",flush=True); RS=rng.bit_generator.state; AC=[2850,200,3840,1360]
exec(open(os.path.join(AQUI,"campo_enfeites.py"),encoding="utf8").read())
[L.pop(c) for c in list(L) if c[0]=="fxfogo"]; BASEF=list(FOGOS); import json
def zr(R): dp=np.abs(R[:,1]-PONTE[1]); return np.c_[R,np.where((np.abs(R[:,0]-CX)<.5)&(dp<LP),.34*(1-(dp/LP)**2)+.08,ALT(R[:,0],R[:,1]))+.05]
vs=np.linspace(-42,42,43); vl=linha(vs); np.savez(ARG[0]+"_rota.npz",rio=np.c_[RIO,0*RIO[:,0]-.42],penhasco=np.c_[(vs+vl)/2,(vs-vl)/2,0*vs],fundo=-vl.max(),ponte=[(CX,PONTE[1]+q,0) for q in(-2.5,2.5)],**{k:zr(r) for k,r in zip("ABC",ROTAS)})
print("comprimento",[round(len(r)*.12,1) for r in ROTAS],flush=True)
def some(): [bpy.data.meshes.remove(o.data) for o in [o for o in bpy.data.objects if o.type=="MESH"]]
for i,(x0,y0) in enumerate(((0,0),(1920,0),(0,1080),(1920,1080))): ar=[max(x0-32,0),max(y0-32,0),min(x0+1952,W),min(y0+1112,H)]; monta(ar); limpa(); foto(f"{ARG[0]}_p{i}",3,ar); some()
if len(ARG)>3:                                                                   # "jogo": a agua em 8 quadros, em dois pedacos (acima e abaixo da ponte)
    ar=F["agua"]; monta([min(a[0] for a in ar),0,max(a[2] for a in ar),H]); ob={o.name:o.data for o in bpy.data.objects if o.type=="MESH"}; ag,qd=ob["agua"],ob["queda"]; assert len(ag.vertices)==len(AG(0.)),"agua cortada"
    for fr in range(8):
        f=fr/8; ag.attributes["tom"].data.foreach_set("value",AG(f).astype(np.float32)); qd.attributes["tom"].data.foreach_set("value",QD(f).astype(np.float32)); ag.update(); qd.update()
        for n,a in zip("AB",ar): limpa(); foto(f"{ARG[0]}_agua{n}{fr}",2,a)
    some()
monta(AC); FC={}
for q in ARG[2].split(","): r,e_=q.split(":"); e_=int(e_); ob=faz(r,e_); limpa(); foto(f"{ARG[0]}_{r}{e_}",3,AC); [bpy.data.meshes.remove(o.data) for o in ob]; FC[f"{r}_{e_}"]=([] if e_==2 else list(FOGOS))+([(CX+.7,CY-1.1,PLAT+3.35),(CX+2.3,CY-2.0,PLAT+1.9)] if e_==1 else [(CX+.2,CY-.9,PLAT+1.0),(CX+1.9,CY-1.5,PLAT+.5),(CX-1.6,CY-2.1,PLAT+.35)] if e_==2 else [])
json.dump(dict(base=BASEF,castelo=FC,centro=[CX,CY,PLAT]),open(ARG[0]+"_fogos.json","w"))
