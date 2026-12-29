"""base das criaturas novas: cristais de gelo, esqueleto proprio com pose por codigo, corpo em corrente (cobra, rabo, pescoco) e mortes"""
from c4 import *
EFE={}; _ef=corpo3.efeitos
def ef6(s,g,arm,i):
    if s.n not in EFE: return _ef(s,g,arm,i)
    if not hasattr(s,"sol"): s.sol=[]; s.ini=None
    if s.ini is None:
        r=EFE[s.n](s,g,arm,i)
        if r is not None: s.sol+=r; s.ini=1
    if i>=7: apaga(s.sol)
    if i>=8: [setattr(o,"hide_render",True) for o in vivos(g) if o.name.startswith(("luz_g","olho_am","brasa"))]
corpo3.efeitos=ef6
def some(g): [setattr(o,"hide_render",True) for o in vivos(g)]
from morte import U as U_,vivos,desmonta,membro,f_osso,f_golem,Solto,arranca,hum,K
def morre(n,*L,efeito=None):
    """12 quadros: (acao, quadro, {ajustes})"""
    if efeito: EFE[n]=efeito
    r=hum(*L); [k.setdefault("t",.1*i) for i,k in enumerate(r)]; assert len(r)==12,(n,len(r)); return r
def cristais(s,L,mat,osso):
    """prismas de gelo de 6 lados com ponta: (base,direcao,comprimento,raio)"""
    for p,d,l,r in L:
        p,d=A_(*p),nn(d); u=nn(np.cross(d,(.3,.9,.2))); w=np.cross(d,u); a0=random.uniform(0,1); R=[[p+(u*math.cos(a)+w*math.sin(a))*r*rr+d*l*t for a in(a0+i*math.pi/3 for i in range(6))] for t,rr in((-.08,.80),(.62,1.),(1.,.05))]; P=[];F=[];T=[]
        for k in(0,1):
            for i in range(6): b=len(P); P+=[R[k][i],R[k][(i+1)%6],R[k+1][(i+1)%6],R[k+1][i]]; F.append((b,b+1,b+2,b+3)); f=(.0,.16,-.10,.08,-.16,.10)[i]; T+=[.34+f+.22*k]*2+[.60+f+.22*k]*2
        s.peca(mat,np.array(P),F,T,osso,False)
def moita(s,p,d,n,l,r,mat,osso,abre=.55,sd=1):
    rg=np.random.default_rng(sd); d=nn(d); cristais(s,[(A_(*p)+rg.uniform(-1,1,3)*r*1.1*(i>0),d+rg.uniform(-abre,abre,3)*(i>0),l*(1 if i==0 else rg.uniform(.45,.8)),r*(1 if i==0 else rg.uniform(.6,.85))) for i in range(n)],mat,osso)
def neve(s,v,cond,osso,mat="neve",e=.022,lim=.45,sd=3):
    """camada de neve deitada em cima do volume"""
    g=np.stack(np.gradient(v.f,v.h),-1); nz=g[...,2]/np.maximum(np.linalg.norm(g,axis=-1),1e-6); x,y,z=v.ax[0][:,None,None],v.ax[1][None,:,None],v.ax[2][None,None,:]; on=.10*np.sin(x*23+sd)*np.sin(y*19+sd*2)
    s.vol(mat,casca(v,e*np.clip((nz-lim+on)*4,-1,1),np.maximum(cond(x,y,z),(lim-.12-nz-on)*.08)),osso,lambda P,N:.10*N[:,2]+.05*ruido(P,(20,20,20),1),.6)
# ------------------------------------------------ esqueleto proprio
def esq(n,ossos,ppu,H):
    bpy.ops.wm.read_factory_settings(use_empty=True); a=bpy.data.armatures.new("arm"); arm=bpy.data.objects.new("arm",a); bpy.context.scene.collection.objects.link(arm); bpy.context.view_layer.objects.active=arm; bpy.ops.object.mode_set(mode="EDIT"); random.seed(3)
    for nm,pai,p in ossos: b=a.edit_bones.new(nm); b.head=V(p); b.tail=V(p)+V((0,0,.1)); b.parent=a.edit_bones[pai] if pai else None
    bpy.ops.object.mode_set(mode="OBJECT"); a.pose_position="REST"; bpy.context.view_layer.update(); g=SimpleNamespace(n=n,arm=arm,ppu=ppu,H=H,k=1,dz=0,mw=Matrix(),J={nm:V(p) for nm,_,p in ossos}); return g,Bicho(g)
def tela(p=0,w=400): return (w+2*p,312+2*p,(.29*312+p)/(312+2*p))
def catmull(pts,n=16):
    p=np.array(pts,float); e=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); R=[]
    for i in range(len(p)-1):
        for t in np.linspace(0,1,n,endpoint=False): a,b,c,d=e[i:i+4]; R.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(R+[p[-1]])
def corrente(g,nomes,pts):
    """encaixa a fila de ossos (esticada no eixo y, cabeca em -y) na curva pts, da cabeca para o rabo"""
    J=[g.J[n] for n in nomes]; dist=np.array([0]+list(np.cumsum([(J[i+1]-J[i]).length for i in range(len(J)-1)]))); C=catmull(pts); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))])
    if getattr(g,"estica",0): dist=dist*(L[-1]/dist[-1])
    if L[-1]<dist[-1]+.1 and not getattr(g,"estica",0): d=nn(C[-1]-C[-3]); C=np.vstack([C,C[-1]+d*(dist[-1]+.2-L[-1])]); L=np.append(L,dist[-1]+.2)
    at=lambda x:A_(*[np.interp(x,L,C[:,i]) for i in range(3)]); up=A_(0,0,1.); M=[]
    for x in dist[::-1]:
        t=nn(at(max(0,x-.06))-at(x+.06)); up=nn(up-t*(up@t)); M.append((at(x),t,up))
    for nm,(p,t,u) in zip(nomes,M[::-1]): r=np.cross(t,u); R=Matrix((( -r[0],-t[0],u[0]),(-r[1],-t[1],u[1]),(-r[2],-t[2],u[2]))); R=Matrix(((r[0],-t[0],u[0]),(r[1],-t[1],u[1]),(r[2],-t[2],u[2]))); g.arm.pose.bones[nm].matrix=Matrix.Translation(V(p))@(R@g.arm.data.bones[nm].matrix_local.to_3x3()).to_4x4(); bpy.context.view_layer.update()
def pesos_fila(g,nomes):
    Y=np.array([g.J[n].y for n in nomes])
    def W(P): t=np.interp(P[:,1],Y,np.arange(len(Y))); i=np.minimum(t.astype(int),len(Y)-2); f=t-i; R={n:np.zeros(len(P)) for n in nomes}; [np.add.at(R[n],np.nonzero(i==j)[0],(1-f)[i==j]) for j,n in enumerate(nomes)]; [np.add.at(R[nomes[j+1]],np.nonzero(i==j)[0],f[i==j]) for j in range(len(nomes)-1)]; return R
    return W
def roda2(g,s,T):
    """quadros: dict(p={osso:(rx,ry,rz[,dx,dy,dz])}, c=[(nomes,pts)], av, al, pi, ro, ya, no=apoiar no chao)"""
    arm=g.arm
    def f(T_,out,quais,dirs):
        W,H,ch=g.H; arm.data.pose_position="POSE"; G,mz=prepara4(arm,g.ppu,W,H,chao=ch)
        for i,t in enumerate(T_):
            if quais!="tudo" and str(i) not in quais.split(","): continue
            so_fx(t.get("fx",()))
            for b in arm.pose.bones: b.matrix_basis.identity()
            for n,e in t.get("p",{}).items():
                B=arm.data.bones[n].matrix_local.to_3x3(); Bi=B.inverted(); e=tuple(e)+(0,)*(6-len(e)); arm.pose.bones[n].matrix_basis=Matrix.Translation(Bi@V(e[3:6]))@(Bi@(Matrix.Rotation(math.radians(e[2]),3,"Z")@Matrix.Rotation(math.radians(e[1]),3,"Y")@Matrix.Rotation(math.radians(e[0]),3,"X"))@B).to_4x4()
            bpy.context.view_layer.update(); [corrente(g,n,p) for n,p in t.get("c",())]; pi,ro,ya,al=[t.get(x,0) for x in("pi","ro","ya","al")]
            if i>=24: G.scale=(1,1,1); ef6(g,G,arm,i-24)
            so_fx(t.get("fx",()))
            if t.get("no") and vivos(G): al=assenta(G,pi,ro,al)+t.get("sal",0)
            for d in dirs:
                r=math.radians(45*d); av=t.get("av",0); G.location=(av*math.sin(r),-av*math.cos(r),al); G.scale=(t.get("esc",1),)*3
                if t.get("pv"): R_=Matrix.Rotation(math.radians(45*d+ya),3,"Z")@Matrix.Rotation(math.radians(ro),3,"Y")@Matrix.Rotation(math.radians(pi),3,"X"); o_=V((0,0,t["pv"]))-R_@V((0,0,t["pv"])); G.location+=V((o_.x,o_.y,0 if t.get("no") else o_.z))
                if getattr(g,"sol",None):
                    G.rotation_euler=(math.radians(pi),math.radians(ro),math.radians(45*d+ya)); bpy.context.view_layer.update(); inv=G.matrix_world.inverted()@Matrix.Rotation(r,4,"Z")
                    for z in g.sol: z.poe(t.get("t",.1*(i-24))); z.o.matrix_parent_inverse=inv
                fotografa4(G,mz,out,f"q{i:02}",[d],0,pi,ya,ro)
    g.roda_tudo=f; return g,T
def segs(*L): return pesos_seg([(b,A_(*a),A_(*c),r) for b,a,c,r in L],forca=8)
def no_osso(s,osso):
    """o que a oficina prende no osso Head (olho, dente) passa para outro osso"""
    s.pecas=[(*o[:4],osso,o[5]) if isinstance(o[4],str) and o[4]=="Head" else o for o in s.pecas]
def so_fx(L):
    """pecas presas em ossos fx* (sopro, magia) so aparecem nos quadros que as pedem"""
    for o in bpy.data.objects:
        if o.type=="MESH" and o.vertex_groups and o.vertex_groups[0].name.startswith("fx"): o.hide_render=o.vertex_groups[0].name not in L
# ------------------------------------------------ fogo: tres conjuntos de labaredas que se revezam a cada quadro
for _k in range(3): PAL[f"aura{_k}"]=("a05c10 dc9818 fcd040 fff08c ffffe8",A_LUZ); PAL[f"vene{_k}"]=("1c5c14 38981c 78d02c c0f860 f4ffc8",A_LUZ); PAL[f"magi{_k}"]=("481878 8030c0 c060f0 f0b0ff fff0ff",A_LUZ); PAL[f"fogo{_k}"]=("a81c0c e04810 fc8c1c ffc840 fff4b0",A_LUZ); PAL[f"alma{_k}"]=("184878 1c88b0 38ccd0 98f8e0 f4fff4",A_LUZ)
def chamas(s,L,osso,n=5,mat="fogo",sd=1,abre=.35,onda=.12):
    """L: (base,direcao,comprimento,raio). Cada item vira n linguas em cada um dos 3 conjuntos"""
    for k in range(3):
        rg=np.random.default_rng(sd*10+k); P=[];F=[];T=[]
        for p,d,l,r in L:
            d=nn(d); u=nn(np.cross(d,(.31,.9,.22))); w=np.cross(d,u)
            for i in range(n):
                a=2*math.pi*(i+rg.uniform(0,1))/n; q=(i>0)*r*.75; b0=A_(*p)+(u*math.cos(a)+w*math.sin(a))*q; dd=nn(d+(u*math.cos(a)+w*math.sin(a))*abre*(i>0)); c=l*(rg.uniform(.85,1.15) if i==0 else rg.uniform(.45,.85)); rr=r*(.85 if i==0 else rg.uniform(.45,.65)); f=rg.uniform(0,6.3); b=len(P); N_=7
                for j in range(N_):
                    t=j/(N_-1); ct=b0+dd*c*t+(u*math.sin(f+t*5)+w*math.cos(f+t*4))*onda*c*t; R=rr*(1-t)**.75*(.55+1.6*t*(1-t)+.45*(t<.4))+.002
                    for m in range(5): g=2*math.pi*m/5; P.append(ct+(u*math.cos(g)+w*math.sin(g))*R); T.append(1.0-.92*t+.06*math.cos(g))
                F+=[(b+j*5+m,b+j*5+(m+1)%5,b+(j+1)*5+(m+1)%5,b+(j+1)*5+m) for j in range(N_-1) for m in range(5)]
        s.peca(f"{mat}{k}",np.array(P),F,T,osso)
_f4=fotografa4; QFX={}      # QFX: quadro -> ossos fx* visiveis (criaturas de corpo humano)
def fotografa4(g,m,out,nome,dirs,*a,**k):
    i=int(nome[1:3])
    if QFX: so_fx(QFX.get(i,()))
    for o in bpy.data.objects:
        if o.type=="MESH" and o.name[:4] in("fogo","alma","aura","magi","vene") and o.name[4:5].isdigit() and not o.name.startswith("fogo_") and "poe" not in o: o.hide_render=int(o.name[4])!=i%3 or i>=28 or o.vertex_groups[0].name.startswith("fx") and o.vertex_groups[0].name not in getattr(so_fx,"L",())
    return _f4(g,m,out,nome,dirs,*a,**k)
corpo3.fotografa=fotografa4
_sf=so_fx
def so_fx(L): so_fx.L=L; _sf(L)
def pedra(s,c,t,osso,rot=(0,0,0),mat="rocha",lascas=3,h=.0095,sd=1,luz=()):
    """bloco de pedra lascada, com rachaduras acesas"""
    rg=np.random.default_rng(sd); c=A_(*c); R=max(t)*1.25+.05; v=Vol(c-R-.03,c+R+.03,h,False); v.caixa(c,t,.01,rot,.03)
    for _ in range(lascas): k=rg.choice([-1,1],3); v.caixa(c+k*A_(*t)*rg.uniform(.92,1.12,3),[max(.025,q_*rg.uniform(.16,.34)) for q_ in t],.008,rg.uniform(-40,40,3),.005,True)
    f0=v.f.copy(); [v.linha([c+A_(*p)*A_(*t) for p in L_],[.017]*len(L_),.004,True) for L_ in luz]; s.vol(mat,v,osso,lambda P,N:.10*ruido(P,(9,9,9),1)+.09*ruido(P,(30,30,30),2)-.18*(ruido(P,(20,20,20),6)>.58))
    for L_ in luz: w=v.copia(np.full_like(v.f,.25)); w.linha([c+A_(*p)*A_(*t) for p in L_],[.019]*len(L_),.004); w.f=np.maximum(w.f,f0+.008).astype(np.float32); s.vol("brasa",w,osso,lambda P,N:.1+.15*ruido(P,(30,30,30),1),0,False)
def rachas(f=7,lim=.055,sd=4):
    """mascara de rachaduras de lava espalhadas na superficie"""
    return lambda c:np.abs(ruido(c,(f,f,f),sd)-.0)<lim
# ------------------------------------------------ asa de couro
def asa_couro(s,RW,PW,T,mats,pai1="asa1",pai2="asa2",dobra=(.6,.4),esc=1.,lados=(1,-1),marca=None):
    """RW raiz, PW punho, T pontas dos dedos (a ultima perto do corpo); mats=(braco,membrana)"""
    for sg in lados:
        L_="l" if sg>0 else "r"; m=A_(sg,1,1); a1,a2=pai1+L_,pai2+L_; R=[*T,RW]; k0,k1=dobra; CW=(RW+PW)*.5+A_(0,.02,.03)*esc
        def Wa(P,a1=a1,a2=a2): k=np.clip((np.abs(P[:,0])-k0)/k1,0,1); return {a1:1-k,a2:k}
        s.tubo([RW*m,CW*m,PW*m],[.085*esc,.060*esc,.050*esc],mats[0],Wa); [s.tubo([PW*m,(PW*.5+t*.5+A_(0,0,.05*esc))*m,t*m],[.042*esc,.028*esc,.006],mats[0],Wa,lambda P,N:.1) for t in T[:-1]]; P=[];F=[];Tm=[]; nu_,nv=9,8
        for lado in(1,-1):
            for a,b in zip(R[:-1],R[1:]):
                b0=len(P)
                for i in range(nu_+1):
                    for j in range(nv+1): u,vv=i/nu_,j/nv; q_=PW+(a*(1-vv)+b*vv-PW)*u*(1-.20*math.sin(math.pi*vv)*u); q_=q_+A_(0,.0,(-.06*math.sin(math.pi*vv)*u+.006*lado)*esc); P.append(q_*m); Tm.append(.34+.34*u+.14*(abs(vv-.5)<.12)-.12*(min(vv,1-vv)<.06)+.05*math.sin(u*22))
                for i in range(nu_):
                    for j in range(nv): k=b0+i*(nv+1)+j; f=(k,k+1,k+nv+2,k+nv+1); F.append(f if lado*sg>0 else f[::-1])
        s.peca(mats[1],np.array(P),F,Tm,Wa)
def bate(a,b,v1=0,v2=0): return {"asa1l":(0,-a,v1),"asa1r":(0,a,-v1),"asa2l":(0,-b,v2),"asa2r":(0,b,-v2)}
# ------------------------------------------------ fera de quatro patas
def fera(n,ppu,H,hz=.95,yf=-.42,yt=.52,xf=.17,xt=.17,pes=(0,-.62,1.12),cab=(0,-.92,1.32),rab=((0,.72,1.0),(0,.95,.92),(0,1.15,.80),(0,1.32,.66)),extra=(),mand=None):
    """esqueleto: corpo > (anca, pesco > cab > mand), patas fl fr tl tr com 3 ossos, rabo rb1..4"""
    O=[("corpo",None,(0,yf*.3,hz)),("anca","corpo",(0,yt*.35,hz)),("pesco","corpo",pes),("cab","pesco",cab),("mand","cab",mand or tuple(A_(*cab)+A_(0,-.02,-.05)))]
    for sg,L in((1,"l"),(-1,"r")): O+=[("f"+L+"1","corpo",(sg*xf,yf,hz*.93)),("f"+L+"2","f"+L+"1",(sg*xf,yf+.07,hz*.52)),("f"+L+"3","f"+L+"2",(sg*xf,yf-.01,hz*.20)),("t"+L+"1","anca",(sg*xt,yt,hz*.95)),("t"+L+"2","t"+L+"1",(sg*xt,yt-.10,hz*.55)),("t"+L+"3","t"+L+"2",(sg*xt,yt+.12,hz*.30))]
    O+=[(f"rb{i+1}","anca" if i==0 else f"rb{i}",tuple(map(float,p))) for i,p in enumerate(rab)]+list(extra); g,s=esq(n,O,ppu,H); g.dz=0; g.hz=hz; return g,s
def pernas(s,mat,rf=(.13,.075,.055),rt=(.17,.085,.055),pe=None,pinta=None,div=(),pel=None):
    """volumes das quatro pernas; pe(s,osso,ponta,sg,frente) faz a pata"""
    J=s.g.J; hz=s.g.hz
    for n,r in(("fl",rf),("fr",rf),("tl",rt),("tr",rt)):
        a,b,c=[A_(*J[n+k]) for k in "123"]; F_=n[0]=="f"; p=c+A_(0,-.03 if F_ else -.10,0); p[2]=.05; w=Vol((a[0]-.34,min(a[1],b[1],p[1])-.32,-.02),(a[0]+.34,max(a[1],b[1],c[1])+.30,a[2]+.30),.010,False); w.elip(a+A_(0,.0,-.02),(r[0]*.95,r[0]*1.35,r[0]*1.7),.02); w.cap(V(a),V(b),r[0],r[1],.05); w.cap(V(b),V(c),r[1],r[2],.03); w.cap(V(c),V(p),r[2],r[2]*.95,.03); W=segs((n+"1",a,b,r[0]),(n+"2",b,c,r[1]),(n+"3",c,p,r[2])); s.vol(mat,w,W,pinta,div=div)
        if pel: pel(w,W,n)
        pe(s,n+"3",p,1 if n[1]=="l" else -1,F_)
def pata_garra(mat,garra,r=.075,l=.055):
    def f(s,o,p,sg,F_):
        v=Vol(p-A_(.2,.28,.07),p+A_(.2,.2,.14),.007,False); v.elip(p+A_(0,-.05,.0),(r,r*1.35,.05),.02); [v.elip(p+A_(k*r*.62,-.05-r*1.05,-.012),(r*.36,r*.5,.036),.012) for k in(-1,0,1)]; s.vol(mat,v,o); [s.tubo([p+A_(k*r*.62,-.05-r*1.4,.0),p+A_(k*r*.66,-.05-r*1.4-l*.7,-.005),p+A_(k*r*.68,-.05-r*1.4-l,-.040)],[.018,.014,.003],garra,o) for k in(-1,0,1)]
    return f
def casco_(mat="escuro",r=.070):
    def f(s,o,p,sg,F_): v=Vol(p-A_(.2,.25,.07),p+A_(.2,.2,.14),.007,False); v.cap(V(p+A_(0,.0,.06)),V(p+A_(0,-.03,-.02)),r*.85,r*1.1,.01); v.caixa(p+A_(0,0,-.10),(.3,.3,.052),.004,sub=True); s.vol(mat,v,o,lambda P,N:.2+.12*N[:,2])
    return f
def pp(f,fs,A=30,J=60):
    r={}
    for n,o in fs.items(): a,b=passo(f+o,A,1); F_=n[0]=="f"; j=b*J; r[n+"1"]=(a-j*.5,0,0); r[n+"2"]=((j if F_ else j*.9),0,0); r[n+"3"]=((j*.5 if F_ else -j*.4)-a*.35,0,0)
    return r
def passo(f,A=24,J=46,ap=.6):
    f%=1; return (-A+2*A*f/ap,0) if f<ap else (A-2*A*(f-ap)/(1-ap),J*math.sin(math.pi*(f-ap)/(1-ap)))
def galope(n=8,A=38,J=70,sobe=.06,pit=5,**k):
    """corrida de 8 quadros: as de tras empurram juntas, as da frente recebem"""
    R=[]
    for i in range(n): f=i/n; c=math.sin(2*math.pi*f); R.append(dict(p=pp(f,dict(tl=0,tr=.10,fl=.50,fr=.62),A,J)|{"anca":(9*c,0,0),"pesco":(-6*c,0,0),"cab":(4*c,0,0)}|{f"rb{j}":(-6+7*math.sin(2*math.pi*f-j*.6),0,0) for j in(1,2,3,4)}|k.get("p",{}),no=1,sal=sobe*max(0,math.sin(2*math.pi*(f+.1))),pi=pit*math.sin(2*math.pi*(f+.25)),**{a:b for a,b in k.items() if a!="p"}))
    return R
def respira(p={},amp=3,**k): return [dict(p={"pesco":(amp*math.sin(i*math.pi/3),0,0),"cab":(-amp*.6*math.sin(i*math.pi/3-.6),0,0)}|{f"rb{j}":(4*math.sin(i*math.pi/3-j*.5),0,9*math.sin(i*math.pi/3-j*.7)) for j in(1,2,3,4)}|p,no=1,**k) for i in range(6)]
def deitada(k,sg=1): return {n+j:(e*k,0,0) for n,a in(("fl",-1),("fr",1),("tl",1),("tr",-1)) for j,e in(("1",16*a-14),("2",(34 if n[0]=="f" else 26)),("3",-10))}
def tomba(q0,q1,ro=86,**f):
    """morte de fera: 12 quadros; q0,q1 = dois primeiros gestos (dicts de ossos)"""
    jo={"fl1":(-46,0,0),"fl2":(96,0,0),"fr1":(-40,0,0),"fr2":(92,0,0)}; L=[(q0,0,-5),(q1,3,-8),(q1,-4,-4)]+[({a:tuple(c*k for c in b) for a,b in jo.items()}|{"pesco":(12*k,0,6)},4*k,12*k) for k in(.6,1)]+[(deitada(.4)|{"pesco":(6,0,0)},ro*.35,5),(deitada(.8),ro*.72,2),(deitada(1.2)|{"pesco":(-8,0,0)},ro*1.02,0),(deitada(1.0),ro*.95,0),(deitada(1.0)|{"cab":(6,0,0)},ro,0),(deitada(1.0)|{"cab":(8,0,0)},ro,0),(deitada(1.0)|{"cab":(8,0,0)},ro,0)]
    return [dict(p=p,ro=r,pi=pi,no=1,t=max(0,.1*(i-7))) for i,(p,r,pi) in enumerate(L)]
def jato(s,o,l,r,osso,n=16,sd=1,mat="fogo"):
    """sopro de fogo: linguas que saem da boca (direcao -y) e abrem em leque"""
    rg=np.random.default_rng(sd); L=[]
    for i in range(n): u=(i/n)**.8*.62; a,q=rg.uniform(0,6.28),rg.uniform(0,1)**.5; dx,dz=math.cos(a)*q,math.sin(a)*q*.8; L.append((A_(*o)+A_(dx*r*u,-l*u,dz*r*u),(dx*r/l*1.6,-1,dz*r/l*1.6+.05),l*rg.uniform(.30,.48),.045+r*.34*u))
    chamas(s,L,osso,2,mat,sd,.3,.10)
# ------------------------------------------------ insetos
def inseto(n,ppu,H,hz,patas_,extra=()):
    """patas_: (nome,(quadril x,y),(joelho x,y,z),(pe x,y)) so do lado esquerdo; o direito e espelho"""
    O=[("corpo",None,(0,0,hz))]
    for nm,q_,j,p in patas_:
        for sg,l in((1,"l"),(-1,"r")): O+=[(nm+l+"1","corpo",(sg*q_[0],q_[1],hz)),(nm+l+"2",nm+l+"1",(sg*j[0],j[1],j[2]))]
    g,s=esq(n,O+list(extra),ppu,H); g.dz=0; g.patas=patas_; return g,s
def pernas_ins(s,mat,r=(.055,.045,.030),pinta=None,junta=None,esp=None):
    for nm,q_,j,p in s.g.patas:
        for sg,l in((1,"l"),(-1,"r")):
            a,b,c=A_(*s.g.J[nm+l+"1"]),A_(*s.g.J[nm+l+"2"]),A_(sg*p[0],p[1],.0); m=(b+c)/2+A_(sg*.03,0,.06); W=segs((nm+l+"1",a,b,r[0]),(nm+l+"2",b,c,r[2])); s.tubo([a,(a+b)/2+A_(0,0,.04),b],[r[0],r[0]*.9,r[1]],mat,W,pinta); s.tubo([b,m,c],[r[1],r[2],.008],mat,W,pinta); s.bola(b,r[1]*1.25,junta or mat,W,h=.007)
            if esp: [s.espinho(b+(m-b)*u,(sg*.7,0,.7),.06,.014,esp,nm+l+"2") for u in(.3,.7)]
def anda_ins(f,fs,A=22,L=24):
    r={}
    for nm,o in fs.items():
        for sg,l,e in((1,"l",0),(-1,"r",.5)): u=2*math.pi*(f+o+e); up=max(0,math.sin(u)); r[nm+l+"1"]=(0,-sg*L*up,sg*A*math.cos(u)); r[nm+l+"2"]=(0,sg*L*.7*up,0)
    return r
def dobra_ins(k,nomes,a=60,b=70): return {nm+l+j:(0,sg*(-a if j=="1" else b)*k,0) for nm in nomes for sg,l in((1,"l"),(-1,"r")) for j in "12"}
