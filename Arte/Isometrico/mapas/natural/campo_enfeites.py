"""penhasco, cachoeira, margens, fazenda com moinho, ruina, mata, pedras, capim e flores do mapa Natural grande"""
s=-43.
while s<43:
    d=linha(s); x,y=(s+d)/2,(s-d)/2; longe=drio(x,y)
    if longe>LA+.33:
        for q in range(3): r=rng.uniform(.62,.95); hz=(2.15,1.2,.6)[q]*rng.uniform(.9,1.1); rocha((x+.42*q*.7+rng.uniform(-.25,.25),y-.42*q*.7+rng.uniform(-.25,.25),hz*.55),(r,r,hz*1.05),"penhasco",.62)
    elif longe>LA-.12: rocha((x+.2,y-.2,1.3),(.7,.7,1.9),"penhasco",.5)
    s+=.72/max(1,min(5,abs(linha(s+.05)-linha(s-.05))*10/1.42)) if PASSO is not None else .72
if TEM:
    k=np.nonzero(cliff(RIO[:,0],RIO[:,1])<.15)[0][0]; p=RIO[k]; t=RIO[k+3]-RIO[k]; t/=np.linalg.norm(t); n_=A(-t[1],t[0]); m=54; j=40; UU,VV=np.meshgrid(np.linspace(-1.,1.,m),np.linspace(0,1,j),indexing="ij"); av=.10+.55*np.sqrt(VV); zz=2.45-2.95*VV**1.4; qq=np.stack([VV.ravel()*.55,UU.ravel()*6,0*UU.ravel()],-1)
    QD=lambda f:np.clip(.42+.5*LG(qq,1.3,41,.8,f)*(1+1.2*f*(1-f))+.35*VV.ravel()**5+.25*(VV.ravel()<.06),.05,1); i_,j_=[q.ravel() for q in np.meshgrid(np.arange(m-1),np.arange(j-1),indexing="ij")]
    add("queda",np.stack([p[0]+t[0]*av+n_[0]*UU*(LA-.04),p[1]+t[1]*av+n_[1]*UU*(LA-.04),zz],-1).reshape(-1,3),[np.stack([i_*j+j_,(i_+1)*j+j_,(i_+1)*j+j_+1,i_*j+j_+1],-1)],QD(0.),novo(),None,True)
    for i in range(0,len(RIO),3):
        q=RIO[i]; T_=RIO[min(i+2,len(RIO)-1)]-RIO[max(i-2,0)]; T_/=np.linalg.norm(T_)
        for sd in(-1,1):
            x,y=q+A(-T_[1],T_[0])*sd*(LA+.10+rng.uniform(-.1,.14))
            if rng.random()<.62 and cliff(x,y)<-.6 and drota(x,y)>1.55: r=rng.uniform(.13,.34); rocha((x,y,-.22+r*.35),(r*1.15,r,r*.95),"rocha",.45)
    for k in np.linspace(.18,.92,7): q=RIO[int(k*len(RIO))]+rng.uniform(-.6,.6,2); r=rng.uniform(.26,.42); drota(*q)>2.2 and rocha((*q,-.4),(r,r,r*.9),"rocha",.35)
if "lago" in F:                                                                  # pedras na beira, taboas, nenufares e trapiche com barco
    for a in np.arange(0,2*math.pi,.26/RL*1.6):
        q=LAGO+A(math.cos(a),math.sin(a))*(RL+.12+rng.uniform(-.12,.14)); g_=ruido(A([a*3,0,0]),1.,71)[0]
        if g_<.12: r=rng.uniform(.13,.34); rocha((*q,-.22+r*.35),(r*1.15,r,r*.95),"rocha",.45)
        elif g_>.25 and MUNDO!="magma": n=12; folhas("capim",np.c_[rng.normal(q[0],.16,n),rng.normal(q[1],.16,n),np.full(n,-.3)],np.c_[rng.normal(0,.13,(n,2)),np.ones(n)],rng.uniform(.6,1.0,n),.04,.5+rng.uniform(-.1,.1,n),novo(),np.tile([-.2,-.4,.9],(n,1)))
    for _ in range(34 if MUNDO!="magma" else 0):
        a,d=rng.uniform(0,6.28),RL*rng.uniform(.55,.90); q=LAGO+A(math.cos(a),math.sin(a))*d
        if abs(a-4.0)<.75: continue
        r=rng.uniform(.13,.24); torno("capim",(*q,-.41),(*q,-.38),[(0,r),(1,r*.96)],.55+rng.uniform(-.1,.1),12,suave=False); rng.random()<.3 and torno("flor",(*q,-.38),(*q,-.26),[(0,.04),(.5,.09),(1,.02)],.7,7)
    u=A(math.cos(4.0),math.sin(4.0)); w=A(-u[1],u[0]); R=np.stack([[*u,0],[*w,0],[0,0,1]],-1); c0=LAGO+u*(RL+.5)
    for k in range(15 if MUNDO!="magma" else 0): q=c0-u*k*.2; blocos("madeira",[*q,.02],(.18,1.0,.07),.55+rng.uniform(-.1,.1),R=R,b=.015)
    for k in(2,8,14) if MUNDO!="magma" else ():
        for sd in(-1,1): q=c0-u*k*.2+w*sd*.47; torno("madeira",(*q,-.9),(*q,.32),[(0,.07),(1,.06)],.45,7,suave=False)
    if MUNDO!="magma": b=c0-u*2.0+w*1.25; V,F_=bola(18,10); V=V[:]*[1.0,.42,.38]; f=F_[(V[F_][:,:,2].mean(1)<.05)]; add("madeira",V@R.T+[*b,-.18],[f],.5+.25*V[:,2],novo()); torno("escuro",(*b,-.20),(*b,-.19),[(0,.40),(1,.40)],.7,14); [blocos("madeira",[*(b+u*z),-.10],(.14,.72,.05),.66,R=R,b=.012) for z in(-.35,.3)]
# plato do castelo e escada
for a_ in np.arange(-3.1,3.11,.5):
    for x,y in((CX+a_,CY-3.3),(CX+3.3,CY+a_)):
        if abs(x-CX)<1.35 and y<CY: continue
        r=rng.uniform(.30,.46); rocha((x+rng.uniform(-.1,.1),y+rng.uniform(-.1,.1),.22),(r,r,rng.uniform(.42,.6)),"rocha",.55)
for sx in(-1,1):
    for q in OY+np.arange(1.1,3.0,.36): blocos("meiofio",[CX+sx*1.18,q,ALT(CX,q)[0]+.12],(.28,.35,.34),.56+rng.uniform(-.1,.1),0,.045,treme=.01)
    pilar(CX+sx*1.22,OY+.95,0,.44,.85,True)
for yq in np.arange(1.45,3.25,.26): blocos("laje",[CX,OY+yq,min(PLAT,(yq-1.55+.13)/1.45*PLAT+.02) if yq>1.5 else .02],(2.1,.255,.16),.60+rng.uniform(-.06,.06),0,.03)
# ---------------- marcos
def duas_aguas(x,y,z,lx,ly,h,beira=.22):
    """telhado de palha de duas aguas; cumeeira ao longo de x"""
    inc=math.atan2(h,ly/2); c=math.hypot(h,ly/2)+beira
    for sy in(-1,1):
        R=np.array([[1,0,0],[0,math.cos(inc),sy*math.sin(inc)],[0,-sy*math.sin(inc),math.cos(inc)]]); n=7
        for k in range(n):
            u=(k+.5)/n*c; w=np.arange(-lx/2-beira,lx/2+beira,.24); C=np.c_[x+w,np.full(len(w),y+sy*u*math.cos(inc)),np.full(len(w),z+h-u*math.sin(inc)+.05)]; blocos("trigo",C,(.23,c/n*1.35,.13),.50+.05*(k%2)+rng.uniform(-.12,.12,len(w)),R=R,b=.03)
    torno("madeira",(x-lx/2-beira-.05,y,z+h+.10),(x+lx/2+beira+.05,y,z+h+.10),[(0,.09),(1,.09)],.55,7,suave=False)
def casa(X_,Y_,e=1.):
    x,y=pos(X_,Y_); z=ALT(x,y)[0]; lx,ly,h=2.5*e,1.9*e,1.15*e
    parede((x-lx/2,y-ly/2),(x+lx/2,y-ly/2),z-.1,z+h,.24,.25,"muro"); parede((x+lx/2,y-ly/2),(x+lx/2,y+ly/2),z-.1,z+h,.24,.25,"muro"); blocos("muroesc",[x,y,z+h/2],(lx-.1,ly-.1,h),.4)
    for k in range(9): u=(k+.5)/9; w=(1-abs(2*u-1))*1.0*e; blocos("madeira",[x+lx/2-.02,y+(u-.5)*ly,z+h+w/2],(.14,ly/9*.95,w+.04),.52+rng.uniform(-.1,.1),0,.02)
    for sx in(-1,1): blocos("madeira",[x+sx*lx/2,y-ly/2-.03,z+h/2],(.16,.16,h+.1),.5,0,.02)
    blocos("madeira",[x+lx/2,y+ly/2,z+h/2],(.16,.16,h+.1),.5,0,.02); [blocos("madeira",[x-.55*e+k*.145,y-ly/2-.16,z+.42*e],(.135,.08,.86*e),.42+rng.uniform(-.08,.08),0,.015) for k in(-1.5,-.5,.5,1.5)]
    janela(x+.55*e,y-ly/2-.10,z+.62*e,-math.pi/2,.34,.5); janela(x+lx/2+.10,y,z+.62*e,0,.34,.5); duas_aguas(x,y,z+h,lx,ly,1.05*e)
    pilar(x-.65*e,y+.30,z+h+.45*e,.36*e,1.1*e); OCUP.append((x,y,2.0*e))
MOINHO={}
def moinho(X_,Y_,e=1.):
    x,y=pos(X_,Y_); z=ALT(x,y)[0]; h=2.9*e; nf=11
    for i in range(nf):
        t=(i+.5)/nf; r=(1.12-.40*t)*e; n=round(2*math.pi*r/.40); a=2*np.pi*(np.arange(n)+.5*(i%2))/n; blocos("muro" if i>1 else "muroesc",np.c_[x+r*np.cos(a),y+r*np.sin(a),np.full(n,z+t*h)],(.26,2*math.pi*r/n*.96,h/nf*.97),.54+rng.uniform(-.12,.12,n),a,.035)
    torno("escuro",(x,y,z),(x,y,z+h),[(0,1.02*e),(1,.62*e)],.3,16); TROCA.update(telha="madeira",ouro="madeira"); telhado(x,y,z+h,.98*e,1.15*e,tl=.22,fl=.21); TROCA.clear()
    janela(x+.10,y-.92*e,z+1.75*e,-math.pi/2,.30,.46); [blocos("madeira",[x+k*.14,y-1.13*e,z+.45*e],(.13,.10,.92*e),.42+rng.uniform(-.08,.08),0,.015) for k in(-1.5,-.5,.5,1.5)]
    c=A(x,y-1.02*e,z+h+.12*e); torno("tronco",(x,y,c[2]),(c[0],c[1]-.18,c[2]),[(0,.12*e),(1,.12*e)],.5,8); torno("ferro",(c[0],c[1]-.12,c[2]),(c[0],c[1]-.26,c[2]),[(0,.17*e),(1,.12*e)],.6,10)
    MOINHO.update(c=c,e=e,pe=(x,y,z),panos=rng.uniform(-.08,.08,20)); OCUP.append((x,y,1.9*e))   # as pas giram no jogo: folha propria (campo.py ... moinho)
def pas(giro):
    c,e,panos=MOINHO["c"],MOINHO["e"],iter(MOINHO["panos"])
    for k in range(4):
        a=k*math.pi/2+giro; u=A(math.cos(a),0,math.sin(a)); w=A(-math.sin(a),0,math.cos(a)); R=np.stack([u,A(0,1,0),w],-1); q=c-A(0,.16,0); blocos("madeira",[q+u*1.05*e],(2.0*e,.08,.09),.50,R=R,b=.015)
        for v in np.arange(.50,2.05,.22): blocos("madeira",[q+(u*v+w*.24)*e],(.05,.05,.50*e),.44,R=R,b=.01)
        for v in np.arange(.55,2.0,.30): blocos("florb",[q+(u*(v+.02)+w*.27)*e+A(0,.03,0)],(.29*e,.03,.40*e),.50+next(panos),R=R,b=.01)
def fardo(X_,Y_): x,y=pos(X_,Y_); z=ALT(x,y)[0]; torno("trigo",(x-.25,y,z+.28),(x+.25,y,z+.28),[(0,.27),(.05,.30),(.95,.30),(1,.27)],.6,14,suave=False); OCUP.append((x,y,.4))
def lavoura(X_,Y_,ax=2.6,ay=1.85):
    fx,fy=pos(X_,Y_)
    for i in np.arange(-ax+.3,ax-.2,.34):
        for j_ in np.arange(-ay+.3,ay-.2,.24): x,y=fx+i+rng.uniform(-.06,.06),fy+j_+rng.uniform(-.05,.05); n=5; folhas("trigo",np.c_[x+rng.normal(0,.05,n),y+rng.normal(0,.05,n),np.full(n,ALT(x,y)[0])],np.c_[rng.normal(0,.16,(n,2)),np.ones(n)],rng.uniform(.42,.60,n),.05,.58+.10*math.sin(i*5.6)+rng.uniform(-.1,.1,n),novo(),np.tile([-.3,-.5,.8],(n,1)))
    cerca((fx-ax,fy-ay),(fx+ax,fy-ay)); cerca((fx+ax,fy-ay),(fx+ax,fy+ay)); cerca((fx-ax,fy+ay),(fx-ax,fy-ay)); OCUP.append((fx-1,fy,2.1)); OCUP.append((fx+1,fy,2.1))
def ruina(X_,Y_,e=1.):
    x,y=pos(X_,Y_); z=ALT(x,y)[0]; l=1.05*e; TROCA.update(escuro="muroesc")
    for p0,p1,hs in(((-l,-l),(l,-l),(1.5,1.1,.5,.25,.6,.9)),((l,-l),(l,l),(.9,.5,.3,.7,1.1,1.5)),((-l,l),(l,l),(1.7,1.9,1.4,1.2,1.5,1.6)),((-l,-l),(-l,l),(1.5,1.2,1.5,1.8,1.6,1.7))):
        for i,h in enumerate(hs): a_,b_=A(*p0)+(A(*p1)-A(*p0))*i/6,A(*p0)+(A(*p1)-A(*p0))*(i+1)/6; parede((x+a_[0],y+a_[1]),(x+b_[0],y+b_[1]),z-.05,z+h*e,.34,.25,"muro")
    TROCA.clear()
    for _ in range(9): a=rng.uniform(0,6.28); d=rng.uniform(1.3,1.8)*e; blocos("muro",[x+d*math.cos(a),y+d*math.sin(a),z+.08],rng.uniform(.18,.34,3),.5+rng.uniform(-.1,.1),a,.04)
    for a in(.3,2.2,3.9,5.1): moita(x+1.45*e*math.cos(a),y+1.45*e*math.sin(a),.7,"folha")
    OCUP.append((x,y,1.9*e))
def circulo(X_,Y_,e=1.):
    x,y=pos(X_,Y_); rocha((x,y,.25),(.8*e,.55*e,.42*e),"rocha",.8)
    for k in range(9): a=k*.698+.2; px,py=x+2.3*e*math.cos(a),y+2.3*e*math.sin(a); h=rng.uniform(.9,1.5)*e; rocha((px,py,ALT(px,py)[0]+h*.42),(.30*e,.26*e,h*.75),"rocha",.6,None,9)
    OCUP.append((x,y,2.9*e))
if "lavoura" in F: X0,Y0=F["lavoura"]; lavoura(X0,Y0); [fardo(X0+a,Y0+b) for a,b in((-20,150),(25,172),(-62,176))]
if "casa" in F: casa(*F["casa"])
def toras(X_,Y_):
    """lenha empilhada, toco e machado"""
    x,y=pos(X_,Y_); z=ALT(x,y)[0]
    for h,n in((0,5),(1,4),(2,3)):
        for i in range(n): w=(i-(n-1)/2)*.27; torno("tronco",(x-.6,y+w,z+.14+h*.23),(x+.6,y+w,z+.14+h*.23),[(0,.135),(1,.135)],.5+rng.uniform(-.1,.1),9,None,False); torno("trigo",(x+.60,y+w,z+.14+h*.23),(x+.615,y+w,z+.14+h*.23),[(0,.11),(1,.11)],.55,9,None,False)
    torno("tronco",(x-.2,y-1.1,z),(x-.2,y-1.1,z+.36),[(0,.28),(1,.24)],.5,10,None,False); torno("trigo",(x-.2,y-1.1,z+.36),(x-.2,y-1.1,z+.375),[(0,.21),(1,.21)],.6,10,None,False); torno("madeira",(x-.2,y-1.1,z+.42),(x+.25,y-1.25,z+.86),[(0,.035),(1,.035)],.6,6); blocos("ferro",[x-.19,y-1.1,z+.46],(.20,.05,.16),.65,.4,.02); OCUP.append((x,y,1.1))
if "toras" in F: toras(*F["toras"])
if "vigia" in F: vigia(*F["vigia"])
if "moinho" in F: moinho(*F["moinho"],1.15)
if "ruina" in F: ruina(*F["ruina"])
if "circulo" in F: circulo(*F["circulo"],.8)
if MUNDO!="natural": [f(*F[k]) for k,f in NOVOS.items() if k in F]
# ---------------- mata: penhasco, bordas e bosques; o miolo fica aberto para as torres
CORES=("folha",)*7+("folha2",)*4+("folha3",) if NF<4 else ("folha",)*5+("folha2",)*5+("folha3",)*2 if NF<7 else ("folha",)*3+("folha2",)*5+("folha3",)*4; na=0   # o outono chega com as fases
for _ in range(9000):
    X_,Y_=rng.uniform(-60,3900),rng.uniform(-120,2230); x,y=pos(X_,Y_); c=cliff(x,y); borda=min(X_/260,(3840-X_)/260,(2160-Y_)/110,*[((X_-a)/b)**2+((Y_-c_)/d)**2 for a,c_,b,d in F.get("bosques",())],9 if "bosques" in F or ruido(A([x+NF*31.,y,0]),.10,62)[0]<.27 or drota(x,y)<5.2 else 0)
    if c>.7: x,y=mundo(X_,Y_,2.9); ok=cliff(x,y)>.7 and drio(x,y)>1.95
    else: ok=c<-1.4 and borda<rng.uniform(0,.8) and livre(x,y,2.1,2.1,1.2)
    if ok and (LOTACAO==1 or rng.random()<LOTACAO) and cabe(x,y,.62) and not tapa(x,y,2.9 if c>.7 else 0,75,235): na+=1; pinheiro(x,y,rng.uniform(1.,1.25)) if ruido(A([x,y,0]),.35,61)[0]+rng.uniform(-.35,.35)>.05 else arvore(x,y,rng.uniform(1.,1.25),CORES[int(rng.integers(12))])
for _ in range(700):                                                             # algumas soltas no campo
    X_,Y_=rng.uniform(0,3840),rng.uniform(250,2160); x,y=pos(X_,Y_)
    if cliff(x,y)<-1.6 and livre(x,y,2.4 if NF==1 else 3.6,2.2,1.2) and cabe(x,y,4.2) and not tapa(x,y,0,75,225): na+=1; arvore(x,y,rng.uniform(.95,1.15),CORES[int(rng.integers(12))])
print("arvores",na,flush=True)
# postes com lanterna: dos dois lados alternados, a cada trecho da estrada
for R_ in ROTAS:
    for k,i in enumerate(range(45,len(R_)-60,62)):
        T_=R_[i+3]-R_[i-3]; T_/=np.linalg.norm(T_); x,y=R_[i]+A(-T_[1],T_[0])*(1 if k%2 else -1)*1.48
        if drota(x,y)>1.3 and drio(x,y)>1.6 and all(np.hypot(*(c-[x,y]))>2.8 for c,e in PONTES) and cabe(x,y,.2 if NF==1 else 2.2): lampiao(*tela(x,y),1 if k%2 else -1)
nr=0
for _ in range(3000):
    x,y=pos(rng.uniform(0,3840),rng.uniform(220,2150)); r=rng.uniform(.34,.62)
    if nr<26 and cliff(x,y)<-1.4 and livre(x,y,1.6,1.8,.7) and cabe(x,y,r+1.1) : nr+=1; rocha((x,y,r*.35),(r,r*.9,r),"rocha",.6); rocha((x+r*.9,y-r*.3,r*.15),(r*.5,r*.5,r*.5),"rocha",.6); OCUP.append((x,y,r))
nm=0
for _ in range(16000):
    x,y=pos(rng.uniform(0,3840),rng.uniform(150,2160))
    if nm<150 and cliff(x,y)<-1. and ruido(A([x,y,0]),.5,51)[0]>.10 and livre(x,y,1.5,1.7,.6) and cabe(x,y,.35): nm+=1; moita(x,y,rng.uniform(.7,1.05),"folha" if rng.random()<.7 else "folha2")
C=[];D=[];Tt=[];O=[];Lg=[]
for _ in range(int(34000*CAPIM)):
    x,y=pos(rng.uniform(-10,3850),rng.uniform(150,2170)); dr_=drota(x,y)
    if cliff(x,y)>-.3 or dr_<1.2 or drio(x,y)<LA+.10 or plato(A(x),A(y))[0]<.25: continue
    g_=ruido(A([x,y,0]),.7,52)[0]; bei=dr_<1.5
    if not(g_>.22 or (bei and rng.random()<.8) or rng.random()<.05): continue
    n=int(rng.integers(3,7)); z=ALT(x,y)[0]; h=rng.uniform(.16,.34)*(1.15 if bei else 1); C.append(np.c_[x+rng.normal(0,.05,n),y+rng.normal(0,.05,n),np.full(n,z-.02)]); D.append(np.c_[rng.normal(0,.42,(n,2)),np.ones(n)]); Tt.append(.52+.10*g_+rng.uniform(-.08,.12,n)); O.append(np.full(n,novo())); Lg.append(np.full(n,h))
C,D,Tt,O,Lg=map(np.concatenate,(C,D,Tt,O,Lg)); folhas("capim",C,D,Lg,.032,Tt,O,np.tile([-.2,-.4,.9],(len(C),1)))
VB,FB=bola(6,4)
for _ in range(int(10000*FLORES)):
    x,y=pos(rng.uniform(0,3840),rng.uniform(150,2160))
    if ruido(A([x,y,0]),.6,53)[0]<.34 or cliff(x,y)>-.5 or not livre(x,y,1.35,1.55,.3): continue
    z=ALT(x,y)[0]; h=rng.uniform(.14,.26); add("florb" if ruido(A([x,y,0]),.3,54)[0]>0 else "flor",VB*[.055,.055,.04]+A(x,y,z+h),[FB],.55+.2*VB[:,2],novo()); add("capim",[[x-.012,y,z],[x+.012,y,z],[x,y,z+h]],[np.array([[0,1,2]])],.45)
