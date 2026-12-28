"""penhasco, cachoeira, arvores, pedras, capim, flores, lavoura"""
# penhasco: colunas de rocha lascada ao longo da borda
s=-21.
while s<21.5:
    d=-17.2-1.1*math.sin(s*.42+.6)-.5*math.sin(s*1.13)-((-2-s)*.34 if s<-2 else 0); x,y=(s+d)/2,(s-d)/2; longe=dist(A([x,y]),RIO)[0][0]
    if longe>1.35:
        for q in range(3): r=rng.uniform(.62,.95); hz=(1.65,1.05,.6)[q]*rng.uniform(.9,1.1); rocha((x+.42*q*.7+rng.uniform(-.25,.25),y-.42*q*.7+rng.uniform(-.25,.25),hz*.55),(r,r,hz*1.05),"penhasco",.62)
    elif longe>.9: rocha((x+.2,y-.2,1.3),(.7,.7,1.9),"penhasco",.5)
    s+=.72
# cachoeira
k=np.nonzero(cliff(RIO[:,0],RIO[:,1])<.15)[0][0]; p=RIO[k]; t=RIO[k+3]-RIO[k]; t/=np.linalg.norm(t); n_=A(-t[1],t[0]); m=46; j=40; u=np.linspace(-1.,1.,m); v=np.linspace(0,1,j); UU,VV=np.meshgrid(u,v,indexing="ij"); av=.10+.55*np.sqrt(VV); zz=2.45-2.95*VV**1.4
V=np.stack([p[0]+t[0]*av+n_[0]*UU*.98,p[1]+t[1]*av+n_[1]*UU*.98,zz],-1).reshape(-1,3); qq=np.stack([VV.ravel()*.55,UU.ravel()*5,0*UU.ravel()],-1); QD=lambda f:np.clip(.42+.5*LG(qq,1.3,41,.8,f)*(1+1.2*f*(1-f))+.35*VV.ravel()**5+.25*(VV.ravel()<.06),.05,1); tq=QD(0.); i_,j_=[q.ravel() for q in np.meshgrid(np.arange(m-1),np.arange(j-1),indexing="ij")]; add("queda",V,[np.stack([i_*j+j_,(i_+1)*j+j_,(i_+1)*j+j_+1,i_*j+j_+1],-1)],np.clip(tq,.05,1),novo(),None,True)
# margens do rio
for i in range(0,len(RIO),3):
    q=RIO[i]; T_=RIO[min(i+2,len(RIO)-1)]-RIO[max(i-2,0)]; T_/=np.linalg.norm(T_)
    for sd in(-1,1):
        x,y=q+A(-T_[1],T_[0])*sd*(LA+.10+rng.uniform(-.1,.14))
        if rng.random()<.62 and cliff(x,y)<-.6 and dist(A([x,y]),ROTA)[0][0]>1.55: r=rng.uniform(.13,.34); rocha((x,y,-.22+r*.35),(r*1.15,r,r*.95),"rocha",.45)
for x,y,r in((1.35,5.3,.42),(4.9,.35,.36),(9.6,-4.3,.34)): rocha((x,y,-.4),(r,r,r*.9),"rocha",.35)
# plato do castelo: talude de pedra
for a_ in np.arange(-3.1,3.11,.5):
    for x,y in((CX+a_,CY-3.3),(CX+3.3,CY+a_)):
        if abs(x-CX)<1.35 and y<CY: continue
        r=rng.uniform(.30,.46); rocha((x+rng.uniform(-.1,.1),y+rng.uniform(-.1,.1),.22),(r,r,rng.uniform(.42,.6)),"rocha",.55)
for sx in(-1,1):
    for q in np.arange(1.1,3.0,.36): blocos("meiofio",[CX+sx*1.18,q,ALT(CX,q)[0]+.12],(.28,.35,.34),.56+rng.uniform(-.1,.1),0,.045,treme=.01)
    pilar(CX+sx*1.22,.95,0,.44,.85,True)
for i,yq in enumerate(np.arange(1.45,3.25,.26)): blocos("laje",[CX,yq,min(PLAT,(yq-1.55+.13)/(1.45)*PLAT+.02) if yq>1.5 else .02],(2.1,.255,.16),.60+rng.uniform(-.06,.06),0,.03)
# arvores
FIX=[(90,215,1.25,"folha"),(205,150,1.15,"pinho"),(60,120,1.2,"pinho"),(300,95,1.1,"folha2"),(20,320,1.1,"folha"),(640,135,1.15,"folha"),(745,160,1.2,"pinho"),(860,215,1.1,"folha"),(560,95,1.1,"pinho"),(1010,190,1.15,"folha3"),(1120,300,1.05,"folha"),
 (70,640,1.2,"folha"),(170,600,1.05,"pinho"),(60,800,1.3,"folha"),(190,770,1.15,"folha2"),(120,930,1.2,"pinho"),(270,880,1.2,"folha"),(60,1040,1.25,"folha"),(230,1030,1.1,"pinho"),(390,1000,1.2,"folha"),(520,1060,1.1,"folha3"),(330,740,1.05,"folha"),
 (1250,150,1.2,"pinho"),(1350,190,1.15,"folha"),(1880,330,1.2,"folha"),(1800,240,1.1,"pinho"),(1900,480,1.15,"pinho"),(1890,900,1.2,"folha"),(1800,1010,1.15,"folha"),(1900,1070,1.2,"pinho"),(1450,1060,1.1,"folha"),(780,1070,1.1,"folha"),(660,1040,1.05,"pinho"),(330,420,1.0,"folha3")]
for X_,Y_,e,mt in FIX:
    x,y=pos(X_,Y_)
    if not livre(x,y,1.9,1.7,.7) or tapa(x,y,0,62*e,185*e): print("fora",X_,Y_); continue
    pinheiro(x,y,e) if mt=="pinho" else arvore(x,y,e,mt)
for _ in range(900):                                     # mata do alto do penhasco e das bordas
    X_,Y_=rng.uniform(-60,1980),rng.uniform(-120,1130); x,y=pos(X_,Y_); c=cliff(x,y); borda=min(X_/420,(1920-X_)/420,(1080-Y_)/170)
    if c>.7: x,y=mundo(X_,Y_,2.9); ok=cliff(x,y)>.7 and dist(A([x,y]),RIO)[0][0]>1.7
    else: ok=c<-1.2 and borda<rng.uniform(0,.55) and livre(x,y,2.2,1.9,1.2)
    if ok and cabe(x,y,.62) and not tapa(x,y,2.9 if c>.7 else 0,75,235): (pinheiro if rng.random()<.45 else arvore)(x,y,rng.uniform(1.,1.25))
for _ in range(500):
    X_,Y_=rng.uniform(0,1920),rng.uniform(150,1100); x,y=pos(X_,Y_)
    if cliff(x,y)<-1.2 and livre(x,y,2.,1.8,1.) and cabe(x,y,1.3) and not tapa(x,y,0,70,215) and not 560<X_<1000: (pinheiro if rng.random()<.4 else arvore)(x,y,rng.uniform(.95,1.15))
# lavoura, cerca e fardos embaixo do castelo
fx,fy=pos(1640,935)
for i in range(-5,6):
    for j_ in range(-6,7):
        x,y=fx+i*.34+rng.uniform(-.06,.06),fy+j_*.24+rng.uniform(-.05,.05); n=5; folhas("trigo",np.c_[x+rng.normal(0,.05,n),y+rng.normal(0,.05,n),np.full(n,ALT(x,y)[0])],np.c_[rng.normal(0,.16,(n,2)),np.ones(n)],rng.uniform(.42,.60,n),.05,.58+.10*math.sin(i*1.9)+rng.uniform(-.1,.1,n),novo(),np.tile([-.3,-.5,.8],(n,1)))
ax,ay=2.05,1.85; cerca((fx-ax,fy-ay),(fx+ax,fy-ay)); cerca((fx+ax,fy-ay),(fx+ax,fy+ay)); cerca((fx-ax,fy+ay),(fx-ax,fy-ay)); OCUP.append((fx,fy,2.4))
for X_,Y_ in((1450,900),(1480,935)): x,y=pos(X_,Y_); z=ALT(x,y)[0]; torno("trigo",(x-.25,y,z+.28),(x+.25,y,z+.28),[(0,.27),(.05,.30),(.95,.30),(1,.27)],.6,14,suave=False); OCUP.append((x,y,.4))
# marcos da estrada: postes com lanterna e bandeirola em cada curva
for a_ in((300,320,1),(560,185,1),(905,520,1),(1120,520,-1),(455,735,1),(690,660,1),(900,940,1),(1110,900,-1)): 
    if livre(*pos(*a_[:2]),1.3,1.25,.2): lampiao(*a_)
    else: print("poste fora",a_)
# pedras, moitas, capim e flores
for X_,Y_,r in((470,470,.62),(700,585,.42),(250,520,.55),(760,860,.5),(1090,1010,.55),(1330,700,.40),(1010,640,.36),(380,560,.36)):
    x,y=pos(X_,Y_)
    if livre(x,y,1.5,1.35): 
        rocha((x,y,r*.35),(r,r*.9,r*1.0),"rocha",.6); rocha((x+r*.9,y-r*.3,r*.15),(r*.5,r*.5,r*.5),"rocha",.6); OCUP.append((x,y,r))
nm=0
for _ in range(4000):
    X_,Y_=rng.uniform(0,1920),rng.uniform(90,1080); x,y=pos(X_,Y_); g_=ruido(A([x,y,0]),.5,51)[0]
    if nm<46 and cliff(x,y)<-1. and livre(x,y,1.5,1.4,.6) and g_>.12 and cabe(x,y,.35) and not tapa(x,y,0,0,12): moita(x,y,rng.uniform(.7,1.05),"folha" if rng.random()<.7 else "folha2"); nm+=1
C=[];D=[];Tt=[];O=[];Lg=[]
for _ in range(9000):
    X_,Y_=rng.uniform(-10,1930),rng.uniform(80,1090); x,y=pos(X_,Y_); dr_=dist(A([x,y]),ROTA)[0][0]
    if cliff(x,y)>-.3 or dr_<1.2 or dist(A([x,y]),RIO)[0][0]<1.12 or plato(A(x),A(y))[0]<.25: continue
    g_=ruido(A([x,y,0]),.7,52)[0]; bei=dr_<1.5
    if not(g_>.22 or (bei and rng.random()<.8) or rng.random()<.05): continue
    n=int(rng.integers(3,7)); o=novo(); z=ALT(x,y)[0]; h=rng.uniform(.16,.34)*(1.15 if bei else 1)
    C.append(np.c_[x+rng.normal(0,.05,n),y+rng.normal(0,.05,n),np.full(n,z-.02)]); D.append(np.c_[rng.normal(0,.42,(n,2)),np.ones(n)]); Tt.append(.52+.10*g_+rng.uniform(-.08,.12,n)); O.append(np.full(n,o)); Lg.append(np.full(n,h))
C,D,Tt,O,Lg=map(np.concatenate,(C,D,Tt,O,Lg)); folhas("capim",C,D,Lg,.032,Tt,O,np.tile([-.2,-.4,.9],(len(C),1)))
for _ in range(2600):
    X_,Y_=rng.uniform(0,1920),rng.uniform(90,1080); x,y=pos(X_,Y_); g_=ruido(A([x,y,0]),.6,53)[0]
    if g_<.34 or cliff(x,y)>-.5 or not livre(x,y,1.35,1.3,.3): continue
    z=ALT(x,y)[0]; mt="florb" if ruido(A([x,y,0]),.3,54)[0]>0 else "flor"; V,F_=bola(6,4); h=rng.uniform(.14,.26); add(mt,V*[.055,.055,.04]+A(x,y,z+h),[F_],.55+.2*V[:,2],novo()); add("capim",[[x-.012,y,z],[x+.012,y,z],[x,y,z+h]],[np.array([[0,1,2]])],.45)
for X_,Y_ in((150,690),(365,800),(1040,250),(1850,560)):
    x,y=pos(X_,Y_)
    for k in range(3): q=A(x+rng.uniform(-.25,.25),y+rng.uniform(-.25,.25),ALT(x,y)[0]); h=rng.uniform(.12,.22); torno("florb",q,q+A(0,0,h),[(0,.04),(1,.03)],.4,6); torno("cogu",q+A(0,0,h-.02),q+A(0,0,h+.12),[(0,.13),(.5,.10),(1,.01)],.55,9)
