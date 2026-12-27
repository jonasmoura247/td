from c3 import *
from types import SimpleNamespace; from morte import assenta
PAL.update({
 "p_lobo":("0e0e16 1c1c28 2e303e 454958 62687a 868c9c b0b6c2",A_PELO),"claro":("1e1e2a 3a3c4c 5c6072 84889a acb0bc d4d6de",A_PELO),"nariz_p":("08080c 1a1a22 3a3a46",(.4,.8,.3,20,.1)),
 "casca":("0c0f0c 191f10 2a3216 40491c 5a6428 7c8438 a8a858",(.48,.95,.16,14,.20)),"manchaa":("2c1c10 5a3818 8c5c20 bc8830 e4b850",(.48,.95,.12,14,.2)),"junta":("0e1010 1c2018 32341f 504e2c",(.44,.95,.2,16,.2)),"presa":("1a1214 483428 86684a c0a070 ecd8a4",(.40,.95,.3,24,.24)),"veneno":("58d020 c0ff70",A_LUZ),"olho_ar":("7c0814 d01820 ff5040 ffc8b0",(.10,1.0,.6,40,.2)),
 "quitina":("16080e 330c16 58121a 7e1c1c a43222 c8542e ec9058",(.48,.95,.30,22,.24)),"quit_e":("12080e 280e18 48161e 6e2826 96443a",(.46,.95,.22,18,.2)),"olho_f":("e04808 ffa818 fff0a0",(0,1,0,1,0))})
def bicho_base(n,glb,k,ppu,H,extra=()):
    arm,(o,)=abre(Q+glb); arm.scale=arm.scale*k; bpy.context.view_layer.update(); random.seed(3)
    if extra:
        bpy.context.view_layer.objects.active=arm; bpy.ops.object.mode_set(mode="EDIT"); inv=arm.matrix_world.inverted(); eb=arm.data.edit_bones
        for nm,pai,p in extra: b=eb.new(nm); b.head=inv@(V(p)*k); b.tail=inv@((V(p)+V((0,0,.1)))*k); b.parent=eb[pai]
        bpy.ops.object.mode_set(mode="OBJECT")
    o.hide_render=True; o.name="velho"; g=SimpleNamespace(n=n,arm=arm,o=o,ppu=ppu,H=H,k=k,mw=Matrix(),J={b.name:arm.matrix_world@b.head_local for b in arm.data.bones}); return g,Bicho(g)
class KV(Vol):
    """volume nas medidas originais do esqueleto (multiplica tudo por k)"""
    def __init__(s,k,lo,hi,h,sim=True): s.k=k; super().__init__([a*k for a in lo],[a*k for a in hi],h,sim)
    def e(s,c,r,kk=.10,rot=(0,0,0),sub=False): return s.elip([a*s.k for a in c],[a*s.k for a in r],kk*s.k,rot,sub)
    def c(s,a,b,ra,rb=None,kk=.10,sub=False): return s.cap([q*s.k for q in a],[q*s.k for q in b],ra*s.k,(ra if rb is None else rb)*s.k,kk*s.k,sub)
def roda(g,T,pose):
    """fotos dos bichos de esqueleto proprio; pose(k) ajusta ossos depois da acao"""
    def f(T_,out,quais,dirs):
        W,H,ch=g.H; G,mz=prepara4(g.arm,g.ppu,W,H,chao=ch); s=bpy.context.scene; k_=g.k
        for i,t in enumerate(T_):
            if quais!="tudo" and str(i) not in quais.split(","): continue
            acao(g.arm,t["a"]); f_=t["f"]; s.frame_set(int(f_),subframe=f_-int(f_)); pose(t,i); (apaga() if g.n=="lobo" and i>=31 else 0); bpy.context.view_layer.update(); al=t.get("al",0)*k_; pi,ro=t.get("pi",0),t.get("ro",0)
            if t.get("assenta"): al=assenta(G,pi,ro,al)
            for d in dirs: r=math.radians(45*d); av=t.get("av",0)*k_; G.location=(av*math.sin(r),-av*math.cos(r),al); fotografa4(G,mz,out,f"q{i:02}",[d],0,pi,t.get("ya",0),ro)
    g.roda_tudo=f; return g,T
def D_(a,f,av=0,al=0,pi=0,**k): return dict(a=a,f=f,av=av,al=al,pi=pi)|k
# ================================================================ LOBO
def lobo():
    k=.44; g,s=bicho_base("lobo","lobo/lobo.glb",k,84,(400,312,.32)); K3=lambda *p:tuple(q_*k for q_ in p); J={n:v/k for n,v in g.J.items()}
    seg=[]; ad=lambda b,a,c,r:seg.append((b,A_(*K3(*a)),A_(*K3(*c)),r*k)); ad("Back",(0,.85,1.75),(0,.35,1.70),.36); ad("Torso",(0,.15,1.68),(0,-.15,1.66),.36); ad("Torso2",(0,-.35,1.66),(0,-.75,1.66),.40); ad("Torso3",(0,-.95,1.72),(0,-1.08,1.76),.38); ad("Neck1",(0,-1.18,1.85),(0,-1.32,1.90),.33); ad("Neck2",(0,-1.42,1.95),(0,-1.52,1.99),.30); ad("Neck3",(0,-1.60,2.02),(0,-1.78,2.06),.28)
    for L in(".L",".R"):
        x=1 if L==".L" else -1; ad("FrontUpperLeg"+L,(x*.33,-.94,1.42),(x*.33,-.84,1.14),.17); ad("FrontLowerLeg"+L,(x*.33,-.84,1.08),(x*.33,-1.03,.30),.11); ad("IKFrontLeg"+L,(x*.33,-1.05,.20),(x*.33,-1.09,.13),.09); ad("FF"+L,(x*.33,-1.17,.08),(x*.33,-1.28,.06),.09)
        ad("BackLeg"+L,(x*.30,.56,1.62),(x*.32,.44,1.42),.24); ad("BackUpperLeg"+L,(x*.34,.40,1.28),(x*.34,1.16,.86),.15); ad("BackLowerLeg"+L,(x*.34,1.22,.78),(x*.34,1.04,.28),.09); ad("IKBackLeg"+L,(x*.34,1.02,.20),(x*.34,.98,.13),.09); ad("FFB"+L,(x*.34,.88,.08),(x*.34,.76,.06),.09)
    t_=[J[f"Tail{i}"] for i in range(1,9)]; [ad(f"Tail{i+1}",t_[i],t_[i+1],.12) for i in range(7)]; W=pesos_seg(seg,forca=12)
    v=KV(k,(-.80,-2.05,-.03),(.80,1.55,2.45),.0095); e,c=v.e,v.c; e((0,-.72,1.60),(.42,.60,.50)); e((0,-.02,1.64),(.35,.66,.38),.2); e((0,.56,1.68),(.36,.44,.38),.2); c((0,-.95,1.80),(0,-1.70,2.06),.40,.30,.18); e((0,-1.10,1.50),(.27,.34,.36),.15)
    e((.27,-.90,1.52),(.19,.30,.42),.10); c((.33,-.93,1.38),(.33,-.85,1.08),.185,.135,.08); c((.33,-.85,1.08),(.33,-1.02,.34),.130,.092,.05); c((.33,-1.02,.34),(.33,-1.08,.12),.092,.105,.05); e((.33,-1.18,.095),(.145,.215,.095),.05); e((.33,-.87,1.02),(.10,.11,.10),.05)
    e((.27,.50,1.42),(.20,.36,.46),.10,(18,0,0)); c((.32,.42,1.22),(.34,1.02,.95),.185,.110,.08); c((.34,1.02,.95),(.34,1.20,.80),.105,.085,.05); c((.34,1.20,.80),(.34,1.03,.26),.082,.084,.05); c((.34,1.03,.26),(.34,1.00,.12),.084,.095,.05); e((.34,.90,.092),(.140,.200,.092),.05)
    for y0,x0 in((-1.36,.33),(.72,.34)): [e((x0+a*.095,y0+.05*a*a*2,.075),(.046,.085,.060),.02) for a in(-1,-.33,.33,1)]
    PT=PELO_T((22,9,16),.17); barr=lambda c_:(c_[:,2]<K3(0,0,1.36+.0)[2]+.04*k*np.sin(c_[:,1]*60))&(c_[:,2]>1.0*k)&(np.abs(c_[:,0])<.26*k)|((c_[:,1]<-1.05*k)&(c_[:,2]<(1.62-.55*(c_[:,1]/k+1.05))*k)&(c_[:,2]>1.0*k)); s.vol("p_lobo",v,W,lambda P,N:PT(P,N)-.12*(P[:,2]<.35*k),div=[("claro",barr)])
    for y0,x0 in((-1.43,.33),(.64,.34)): [s.espinho(A_(sg*(x0+a*.095)*k,(y0+.10*a*a)*k,.060*k),(0,-1,-.45),.028,.011,"escuro",lambda P,nm=("FF" if y0<0 else "FFB")+(".L" if sg>0 else ".R"):{nm:np.ones(len(P))}) for a in(-1,-.33,.33,1) for sg in(-1,1)]
    # rabo peludo erguido
    s.tubo([A_(*(p*k)) for p in t_]+[A_(*((t_[7]+V((0,.22,.06)))*k))],[.10*k,.13*k,.19*k,.23*k,.24*k,.22*k,.18*k,.12*k,.03*k],"p_lobo",W,PT,k=.02); q_=KV(k,(-.4,.7,1.5),(.4,3.1,2.4),.010); [q_.c(t_[i],t_[i+1],r,r2) for i,(r,r2) in enumerate(((.13,.19),(.19,.23),(.23,.24),(.24,.22),(.22,.18),(.18,.12)),1)]
    s.pelagem(q_,lambda P,N:P[:,1]<2.05*k,.046,.13,.034,(0,1,-.05),"p_lobo",W,.35); s.pelagem(q_,lambda P,N:P[:,1]>=2.05*k,.040,.15,.034,(0,1,.05),"claro",W,.35)
    # pelagem: juba, peito, dorso, coxa, barriga
    F_=lambda P:(P[:,0]/k,P[:,1]/k,P[:,2]/k); sel=lambda y0,y1,z0,x1=9:(lambda P,N:(P[:,1]>y0*k)&(P[:,1]<y1*k)&(P[:,2]>z0*k)&(np.abs(P[:,0])<x1*k)); s.pelagem(v,lambda P,N:sel(-1.75,-.58,1.55)(P,N)&~barr(P),.044,.150,.036,lambda P,N:np.stack([N[:,0]*.3,np.ones(len(P)),np.full(len(P),-.35)],1),"p_lobo",W,.42)
    s.pelagem(v,lambda P,N:barr(P)&(P[:,1]<-.7*k),.042,.130,.034,(0,.25,-1),"claro",W,.35); s.pelagem(v,lambda P,N:(P[:,1]>.10*k)&(P[:,2]>1.30*k),.050,.105,.030,(0,1,-.45),"p_lobo",W,.25); s.pelagem(v,lambda P,N:(P[:,1]>.45*k)&(P[:,2]>.9*k)&(P[:,2]<1.3*k)&(N[:,1]>.0),.044,.10,.028,(0,.7,-.8),"p_lobo",W,.25); s.pelagem(v,lambda P,N:(P[:,1]<-.75*k)&(P[:,1]>-1.05*k)&(P[:,2]>.60*k)&(P[:,2]<1.25*k)&(N[:,1]>.25),.042,.085,.026,(0,.7,-.8),"p_lobo",W,.25); s.pelagem(v,lambda P,N:(N[:,2]<-.5)&(P[:,2]>1.1*k)&(P[:,1]>-.6*k),.050,.09,.028,(0,.5,-.8),"claro",W,.1)
    # cabeca: focinho longo rosnando
    g.dz=0; C=Cab(g,1.62,K3(0,-1.98,2.24),(-.30,-.42,-.28),(.30,.26,.42),.0058); E,L=C.E,C.L; E((0,.030,.030),(.138,.150,.112)); E((.088,-.010,-.040),(.066,.100,.070),.03); E((0,-.130,.010),(.070,.100,.054),.04); E((0,-.230,-.012),(.052,.100,.040),.03); E((0,-.305,-.004),(.036,.034,.032),.015); L([(.018,-.130,.072),(.098,-.085,.082)],[.024,.022],.018); E((.068,-.124,.038),(.032,.026,.016),.007,(0,-24,0),True); E((.020,-.330,-.004),(.009,.012,.008),.004,sub=True)
    E((0,-.140,-.092),(.044,.110,.024),.012,(10,0,0)); E((0,-.020,-.090),(.090,.080,.050),.03); [L([(.028+.010*i,-.255+.040*i,.030),(.050+.006*i,-.245+.040*i,.004)],[.004,.004],.006,True) for i in(0,1)]
    E((.088,.035,.170),(.046,.026,.120),.012,(6,14,0)); E((.090,.010,.165),(.026,.016,.090),.008,(6,14,0),True)
    s.vol("p_lobo",C.v,"Head",lambda P,N:PT(P,N)-.20*np.exp(-((np.abs(C.l(P)[:,0])-.068)/.04)**2-((C.l(P)[:,2]-.038)/.022)**2)*(C.l(P)[:,1]<-.08),div=[("nariz_p",lambda c_:C.l(c_)[:,1]<-.312),("claro",lambda c_:(lambda q:(q[:,2]<-.022+.02*np.sin(q[:,1]*60))&(q[:,1]<.06)|(np.abs(q[:,0])>.11)&(q[:,2]<.0)&(q[:,1]<.05))(C.l(c_)))]); s.vol("boca",C.v.copia(np.full_like(C.v.f,.25)).elip(C.p(0,-.150,-.060),[a*C.K for a in(.040,.120,.026)],.004),"Head",None,0,False)
    s.olho(C,.070,-.122,.036,(.024,.016,.013),rot=30,rb=.4); s.dentes(C,[((.036,-.282,-.040),(.038,-.288,-.066),(.036,-.280,-.092))],(.012,.010,.003)); s.dentes(C,[((.047,-.226+.042*i,-.042),(.048,-.227+.042*i,-.052),(.047,-.226+.042*i,-.062)) for i in range(3)],(.008,.007,.002)); s.dentes(C,[((.032,-.238,-.086),(.033,-.244,-.068),(.032,-.240,-.050))],(.010,.008,.003))
    s.pelagem(C.v,lambda P,N:(lambda q:(np.abs(q[:,0])>.085)&(q[:,2]<.06)&(q[:,2]>-.10)&(q[:,1]>-.09)&(q[:,1]<.06))(C.l(P)),.034,.125,.030,lambda P,N:np.stack([np.sign(P[:,0])*.55,np.full(len(P),.9),np.full(len(P),-.55)],1),"claro","Head",.30); s.pelagem(C.v,lambda P,N:(lambda q:(q[:,2]>.085)&(q[:,1]>-.05)&(np.abs(q[:,0])<.07))(C.l(P)),.034,.10,.026,(0,1,.15),"p_lobo","Head",.35)
    # sela de couro com correias e rebites, colar de presas
    x,y,z=v.xyz(); X,Y,Z=x/k,y/k,z/k; m=np.maximum(np.maximum(np.abs(Y+.10)-.36,1.42-Z+.10*np.cos(X*6)*0),-1.)*k; t=casca(v,(.055+.022*((np.abs(Y+.10)>.31)|(Z<1.48)|(np.abs(Y+.10)<.03)))*k*1.3,np.broadcast_to(m,v.f.shape)); s.vol("bota",t,W,lambda P,N:COURO(P,N)+.08); [s.vol("couro",casca(v,.050*k,np.broadcast_to(np.maximum(np.abs(Y-y0)-.055,Z-1.50)*k,v.f.shape)),W,COURO) for y0 in(-.32,.12)]
    s.b=v; pg=[]
    for sg in(-1,1):
        for y0 in(-.38,.18):
            for z0 in(1.52,1.68,1.84):
                q=s.raio((0,y0*k,z0*k),(1,0,0),.090*k,.9)[0]; pg.append((q*A_(sg,1,1),0))
    pregos(s,pg,.0125,W,"aco"); cc=[]
    for a in np.linspace(-1.35,1.35,19): d=nn((math.sin(a),-.62*math.cos(a),-.80*math.cos(a)+.10)); cc.append(s.raio(K3(0,-1.26,1.86),d,.020,.9)[0])
    s.tubo(cc,[.011]*19,"bota",W,sub=3); [s.espinho(cc[i],(math.sin(a)*.2,-.45,-1),.085 if i%2 else .060,.017,"osso",W) for i,a in enumerate(np.linspace(-1.35,1.35,19)) if 3<i<15]
    s.fecha(); AT=[D_("Attack",3,-.15),D_("Attack",6,-.40),D_("Attack",6.5,-.45),D_("Gallop",0,.55,.45),D_("Gallop",1.6,1.15,.50),D_("Gallop",3.0,1.55,.15),D_("Attack",11,1.70),D_("Attack",19,1.65),D_("Attack",23,1.0,.12),D_("Attack",29,.25)]
    return roda(g,[D_("Idle",i*80/6) for i in range(6)]+[D_("Gallop",i*13/8) for i in range(8)]+AT+[D_("Death",i,a) for i,a in((2,0),(4,0),(6,.05),(8,.1),(10,.1),(12,.1),(14,.1),(16,.1),(18,.1),(20,.1),(23,.1),(25,.1))],lambda t,i:None)
def pata_inseto(s,g,k,n,L,esp,mats,cerdas=9,raiz=None,garra=True):
    """uma pata em 3 gomos com juntas grossas, espinhos e garra"""
    J=g.J; pe=n.replace("Leg","Foot"); pe="FrontFoot2" if pe=="FrontFoot" and L=="R" else pe; a,b,c,d=[A_(*J[q_])/k for q_ in(f"{n}.{L}",f"{n}2.{L}",f"{n}3.{L}",f"{pe}.{L}")]; O=[f"{n}.{L}",f"{n}2.{L}",f"{n}3.{L}"]; m,ju=mats; T=lambda pts,rs,mt,o:s.tubo([p*k for p in pts],[r*k*esp for r in rs],mt,o,lambda P,N:.10*ruido(P,(22,22,22),2)+.08*ruido(P,(60,60,60),3)+.06*N[:,2],k=.008); lz=lambda p,q_,t:p+(q_-p)*t
    r=a if raiz is None else A_(*raiz); T([r,lz(r,a,.5),lz(a,b,.10)],[.15,.17,.13],ju,"Body"); T([lz(a,b,.02),lz(a,b,.35),lz(a,b,.70),lz(a,b,.97)],[.115,.165,.150,.095],m,O[0]); s.bola(b*k,.108*k*esp,ju,O[1],h=.006,sombra=True); T([lz(b,c,.04),lz(b,c,.35),lz(b,c,.75),lz(b,c,.97)],[.090,.125,.105,.070],m,O[1]); s.bola(c*k,.084*k*esp,ju,O[2],h=.006,sombra=True); T([lz(c,d,.04),lz(c,d,.35),lz(c,d,.80),lz(c,d,.97)],[.068,.082,.056,.044],m,O[2])
    f=(d-c)*A_(1,1,0); f=nn(f); u=np.cross(f,(0,0,1)); [s.espinho((d+A_(0,0,.05)+u*w*.05)*k,f+u*w*.5+A_(0,0,-.28),.17*k,.030*k*esp,ju,O[2]) for w in(-1,1)]
    rg=np.random.default_rng(len(n)+ord(L)); Tf=[]
    for (p,q_,o,rr) in((a,b,O[0],.14),(b,c,O[1],.11),(c,d,O[2],.07)):
        ax=nn(q_-p); up=nn(np.cross(np.cross(ax,(0,0,1)),ax)); sd_=np.cross(ax,up)
        for i in range(cerdas): t=.15+.72*(i+.5)/cerdas; an=rg.uniform(-1.4,1.4); n_=up*math.cos(an)+sd_*math.sin(an); Tf.append((o,(lz(p,q_,t)*k+n_*rr*k*esp*.8,V(n_*.8+ax*.7),V(n_),rg.uniform(.10,.17)*k,.022*k*esp)))
    for o in O: tufos(s,[x for q_,x in Tf if q_==o],ju,o,3)
# ================================================================ ARANHA
def aranha():
    k=.37; Z_="SpiderArmature|Spider_"; g,s=bicho_base("aranha","aranha/aranha.glb",k,84,(400,312,.38)); K3=lambda *p:tuple(q_*k for q_ in p); rg=np.random.default_rng(4)
    for L in "LR":
        x=1 if L=="L" else -1
        for n,ry in(("FrontLeg",-.42),("MidFrontLeg",-.18),("MidBackLeg",.08),("BackLeg",.30)): pata_inseto(s,g,k,n,L,1.18,("casca","junta"),10,(x*.34,ry,.80))
    v=KV(k,(-1.25,.35,-.02),(1.25,2.95,2.35),.0100); v.e((0,1.58,1.22),(.92,1.05,.86),.1); v.e((0,.72,.98),(.36,.32,.32),.15); v.e((0,2.55,.86),(.15,.22,.15),.10); x,y,z=v.xyz(); X,Y,Zz=x/k,y/k,z/k; v.f=(v.f+.0045*np.sin(np.arctan2(Zz-1.2,X)*22)*np.sin(Y*16)).astype(np.float32)   # placas em relevo
    def desenho(c): q=c/k; X_=np.abs(q[:,0]); topo=q[:,2]>1.3; return topo&((((X_-.30)/.15)**2+((q[:,1]-1.35)/.24)**2<1)|(((X_-.24)/.11)**2+((q[:,1]-1.90)/.17)**2<1)|((X_<.075)&(q[:,1]>1.0)&(q[:,1]<2.25)))
    placa=lambda P,N:.11*ruido(P,(12,12,12),1)+.10*ruido(P,(34,34,34),2)-.17*(np.abs(np.sin(np.arctan2(P[:,2]/k-1.2,P[:,0]/k)*11))<.13)-.15*(np.abs(np.sin(P[:,1]/k*7.5+.5*np.abs(P[:,0])/k))<.12); s.vol("casca",v,"Abdomen",placa,div=[("manchaa",desenho)])
    s.pelagem(v,lambda P,N:~desenho(P),.056,.085,.018,lambda P,N:np.stack([N[:,0]*.3,np.full(len(P),.7),np.full(len(P),-.1)],1),"casca","Abdomen",.65,.3,lados=3)
    c=KV(k,(-.80,-1.15,.25),(.80,.70,1.65),.0085); c.e((0,.05,.92),(.52,.52,.34),.1); c.e((0,-.42,.98),(.43,.44,.36),.15); c.e((.17,-.74,.76),(.15,.19,.20),.08); c.e((0,-.60,1.20),(.33,.22,.16),.12); [c.c((.08,.10,1.26),(.34+.06*i,.34-.24*i,1.14),.018,.022,.04,True) for i in range(3)]; s.vol("casca",c,"Head",placa)
    for sg in(-1,1):
        for X_,y_,z_,r in((.165,-.775,1.075,.135),(.385,-.640,1.10,.085),(.115,-.700,1.310,.072),(.300,-.560,1.315,.060)): p=K3(sg*X_,y_,z_); s.bola(p,r*k,"olho_ar","Head",lambda P,N:-.12+.25*N[:,2],h=.0045,sombra=True); s.bola((p[0]-.030*k,p[1]-r*k*.80,p[2]+r*k*.42),r*k*.27,"branco","Head",lambda P,N:.45+0*P[:,0],h=.003)
        s.tubo([K3(sg*.17,-.78,.78),K3(sg*.25,-1.02,.66),K3(sg*.23,-1.16,.42),K3(sg*.12,-1.18,.16)],[.150*k,.125*k,.085*k,.012*k],"presa","Head",lambda P,N:.10*np.sin(P[:,2]*140)+.25*np.clip((P[:,2]/k-.5),-.5,.4)); s.tubo([K3(sg*.13,-1.18,.24),K3(sg*.12,-1.185,.02),K3(sg*.12,-1.185,-.06)],[.016*k,.022*k,.040*k],"veneno","Head",h=.0045,sombra=False)
        s.tubo([K3(sg*.36,-.62,.76),K3(sg*.52,-.98,.84),K3(sg*.46,-1.28,.56),K3(sg*.40,-1.38,.36)],[.085*k,.085*k,.070*k,.050*k],"junta","Head")
    s.pelagem(c,lambda P,N:(N[:,2]>-.2)&(P[:,1]>-.62*k),.044,.075,.016,(0,.7,.1),"junta","Head",.6,.3,lados=3)
    s.b=v; s.fecha(); A_n=lambda a,*r,**kw:D_(Z_+a,*r,**kw); AT=[A_n("Attack",2,-.2,0,-8),A_n("Attack",4,-.4,0,-20),A_n("Attack",5,-.5,.05,-27),A_n("Attack",5,-.45,.05,-29),A_n("Jump",6,.4,.7,-14),A_n("Jump",9,1.1,.65,6),A_n("Attack",10,1.6,0,9),A_n("Attack",12,1.6,0,6),A_n("Attack",15,.9,.1),A_n("Attack",18,.2)]
    return roda(g,[A_n("Idle",i*100/6) for i in range(6)]+[A_n("Walk",i*20/8) for i in range(8)]+AT+[A_n("Death",i) for i in(2,4,6,8,10,12,14,16,18,20,23,25)],lambda t,i:None)
# ================================================================ FORMIGA
def formiga():
    k=.37; Z_="SpiderArmature|Spider_"; ex=[]
    for x,L in((1,"_l"),(-1,"_r")): ex+=[("mand"+L,"Head",(x*.20,-1.42,.98)),("ant"+L,"Head",(x*.16,-1.30,1.58))]
    g,s=bicho_base("formiga","aranha/aranha.glb",k,84,(400,312,.38),ex); K3=lambda *p:tuple(q_*k for q_ in p); PQ=lambda P,N:.09*ruido(P,(12,12,12),1)+.07*ruido(P,(34,34,34),2)-.16*(np.abs(ruido(P,(7,7,7),9))<.030)+.06*N[:,2]; arm=g.arm; PB=arm.pose.bones; sc=bpy.context.scene
    for L in "LR":
        x=1 if L=="L" else -1
        for n,ry in(("FrontLeg",-.40),("MidBackLeg",-.06),("BackLeg",.24)): pata_inseto(s,g,k,n,L,1.14,("quitina","quit_e"),6,(x*.20,ry,.98))
    v=KV(k,(-.62,-1.05,.45),(.62,.95,1.95),.0085); v.e((0,-.66,1.10),(.22,.18,.22),.05); v.e((0,-.36,1.16),(.33,.32,.33),.06); v.e((0,.02,1.12),(.30,.29,.32),.05); v.e((0,.34,1.04),(.25,.24,.25),.05); v.e((0,.62,1.02),(.14,.12,.19),.03); s.vol("quitina",v,"Body",PQ,div=[("quit_e",lambda c:c[:,2]<.93*k)])
    # placas de armadura com espinhos no dorso
    for y0,r,zc in((-.34,.36,1.17),(.06,.33,1.13)):
        w=KV(k,(-.55,y0-.45,.8),(.55,y0+.45,1.85),.0075); w.e((0,y0,zc),(r+.03,r,r+.03),.01); d0=w.f.copy(); xx,yy,zz_=w.xyz(); w.f=np.maximum(np.maximum(d0,-(d0+.05*k)),(zc+.03+.10*np.cos(xx/k*9)*0-zz_/k)*k).astype(np.float32); s.vol("couro",w,"Body",COURO); w2=w.copia(np.maximum(np.maximum(d0-.018*k,-(d0+.05*k)),np.abs(zz_/k-zc-.05)*k-.035*k)); s.vol("ferrugem",w2,"Body",lambda P,N:.08*ruido(P,(30,30,30),2))
        for X_ in(-.24,0,.24): s.espinho(K3(X_,y0,zc+math.sqrt(max(0,(r+.03)**2-X_**2))-.02),(X_*1.6,.35,1),.24*k,.055*k,"osso","Body")
    v=KV(k,(-.95,.45,.05),(.95,2.75,2.05),.0100); v.e((0,1.52,1.18),(.68,.86,.64),.1); v.e((0,.80,1.08),(.26,.22,.25),.10); v.e((0,2.34,.98),(.16,.20,.14),.10); X,Y,Zz=[a/k for a in v.xyz()]
    sul=lambda Y_,Z__:np.abs(((Y_+.18*(Z__-1.1))-.78)/.30%1-.0); v.f=(v.f+.030*k*np.clip(1-np.minimum(sul(Y,Zz),1-sul(Y,Zz))/.10,0,1)).astype(np.float32); s.vol("quitina",v,"Abdomen",lambda P,N:PQ(P,N)-.12*np.clip((1.05-P[:,2]/k)*1.2,0,1),div=[("quit_e",lambda c:(lambda t:np.minimum(t,1-t)<.085)(sul(c[:,1]/k,c[:,2]/k)))]); s.espinho(K3(0,2.48,.95),(0,1,-.35),.24*k,.06*k,"presa","Abdomen")
    C=KV(k,(-.80,-1.75,.65),(.80,-.60,1.95),.0075); C.e((0,-1.02,1.32),(.40,.40,.37),.08); C.e((0,-1.30,1.12),(.30,.24,.24),.10); C.e((.24,-1.05,1.12),(.20,.26,.22),.08); C.c((.07,-1.36,1.42),(.34,-1.24,1.60),.050,.055,.05); C.e((.24,-1.35,1.34),(.13,.10,.09),.03,(0,-22,0),True); C.c((0,-1.36,1.55),(0,-1.46,1.10),.018,.018,.04,True); s.vol("quitina",C,"Head",PQ)
    for x,L in((1,"_l"),(-1,"_r")):
        s.bola(K3(x*.245,-1.300,1.335),K3(.135,.085,.092),"olho_f","Head",lambda P,N:.02+.30*(P[:,2]/k-1.30)*6,(0,22*x,0),h=.0045); s.bola(K3(x*.225,-1.385,1.355),K3(.040,.02,.035),"branco","Head",lambda P,N:.4+0*P[:,0],h=.003); s.espinho(K3(x*.25,-1.02,1.62),(x*.5,.15,1),.24*k,.060*k,"osso","Head"); s.espinho(K3(x*.36,-.90,1.42),(x*1,.35,.5),.18*k,.050*k,"osso","Head")
        s.tubo([K3(*p) for p in((x*.20,-1.40,1.00),(x*.42,-1.64,.95),(x*.42,-1.92,.86),(x*.20,-2.12,.78),(x*.03,-2.18,.74))],[.115*k,.130*k,.105*k,.070*k,.012*k],"presa","mand"+L,lambda P,N:.10*np.sin(P[:,1]*90)); [s.espinho(K3(x*(.38-.05*i),-1.72-.13*i,.90-.03*i),(-x,-.15,0),.16*k,.045*k,"presa","mand"+L) for i in range(3)]
        a=A_(x*.16,-1.30,1.58); j_=a+A_(x*.36,-.22,.48); t=j_+A_(x*.18,-.74,-.16); s.tubo([a*k,(a+j_)/2*k,j_*k],[.062*k,.055*k,.056*k],"quit_e","ant"+L); s.tubo([j_*k,((j_+t)/2+A_(0,0,.09))*k,t*k],[.058*k,.062*k,.066*k],"quitina","ant"+L,lambda P,N:.14*np.sin(P[:,1]*170))
    s.pelagem(v,lambda P,N:N[:,2]>-.2,.075,.055,.011,(0,.8,.1),"quit_e","Abdomen",.6,.3,lados=3); s.b=v; s.fecha()
    def passo(f):
        sc.frame_set(int(f+10)%20,subframe=f-int(f)); K_={b.name:b.matrix_basis.copy() for b in PB if b.name.startswith("FrontLeg")}; sc.frame_set(int(f)%20,subframe=f-int(f)); [setattr(PB[n],"matrix_basis",m) for n,m in K_.items()]
    def gira(n,e): Q_=arm.data.bones[n].matrix_local.to_3x3(); PB[n].matrix_basis=(Q_.inverted()@(Matrix.Rotation(math.radians(e[2]),3,"Z")@Matrix.Rotation(math.radians(e[0]),3,"X"))@Q_).to_4x4()
    def pose(t,i):
        if t["a"].endswith("Walk"): passo(t["f"])
        bpy.context.view_layer.update(); [(gira("mand"+L,(0,0,x*t["md"])),gira("ant"+L,(7*math.sin(i*1.6+x),0,x*6*math.sin(i*1.1)))) for x,L in((1,"_l"),(-1,"_r"))]
    def F(a,f,av,al,pi,ya,md,**kw): pi,ro=pi if isinstance(pi,tuple) else (pi,0); return D_(Z_+a,f,av,al,pi,ya=ya,md=md,ro=ro,**kw)
    AT=[F(*a) for a in(("Attack",2,-.15,0,-6,0,20),("Attack",4,-.35,0,-15,0,38),("Attack",5,-.45,.04,-22,0,46),("Attack",5,-.45,.04,-24,0,50),("Attack",6,-.05,.06,-14,0,50),("Walk",12,.7,.03,2,0,44),("Idle",0,1.15,0,9,0,-8),("Idle",5,1.15,.02,6,15,-8),("Idle",9,1.1,.02,5,-14,-6),("Walk",4,.3,0,0,0,8))]
    MO=[F(*a) for a in(("Idle",0,-.05,0,-10,0,30),("Walk",3,-.1,.1,-16,0,40),("Walk",6,-.1,.75,(-14,50),0,46),("Walk",10,-.05,1.05,(-8,105),0,46),("Walk",14,0,.7,(0,150),0,40))]+[F("Walk",f,0,z,(0,r),0,m) for f,z,r,m in((2,0,190,46),(8,.22,172,10),(14,0,186,46),(4,0,176,12),(9,0,183,36),(12,0,180,20),(13,0,180,20))]
    for m in MO[2:]: m["assenta"]=1
    return roda(g,[F("Idle",i*100/6,0,0,0,0,5+5*math.sin(i*2.1)) for i in range(6)]+[F("Walk",i*20/8,0,0,0,0,8) for i in range(8)]+AT+MO,pose)
