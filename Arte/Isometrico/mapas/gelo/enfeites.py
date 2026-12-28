"""penhasco nevado, cascata congelada, cristais, pinheiros, arvores secas, ruinas"""
def cristais(x,y,e=1.,n=6,z=None):
    z=ALT(x,y)[0] if z is None else z; o=novo()
    for k in range(n):
        a=k*2.4+rng.random(); d=(0 if k==0 else rng.uniform(.22,.42))*e; h=(1.5 if k==0 else rng.uniform(.55,1.05))*e; r=h*rng.uniform(.15,.19); inc=(.06 if k==0 else .38)*h; p=(x+d*math.cos(a),y+d*math.sin(a),z-.08); t=rng.uniform(.42,.66)
        torno("cristal",p,(p[0]+inc*math.cos(a),p[1]+inc*math.sin(a),z+h),[(0,r*.80),(.10,r),(.68,r*.92),(1,.012)],(t-.14,t+.22),6,None,False,rng.random())
    monte(x,y,.62*e,.10*e); OCUP.append((x,y,.55*e))
def monte(x,y,r,h):
    z=ALT(x,y)[0]; V,F_=bola(22,12); V=V[:]*[r,r,h]*(1+.14*ruido(V,1.6,int(rng.integers(99))))[:,None]; add("neve",V+A(x,y,z),[F_],.60+.10*V[:,2]/max(h,.01),novo(),None,True)
def pingente(x,y,z,h,r=.07,mat="cristal"): torno(mat,(x,y,z),(x+rng.uniform(-.02,.02),y+rng.uniform(-.02,.02),z-h),[(0,r),(.35,r*.62),(1,.006)],(.78,.42),6,None,False)
def seca(x,y,e=1.):
    """arvore sem folha, neve por cima dos galhos"""
    z=ALT(x,y)[0]; o=novo()
    def galho(p,d,l,r,k):
        d=d/np.linalg.norm(d); q=p+d*l; torno("tronco",p,q,[(0,r),(1,r*.62)],.5,7,o); torno("neve",p+A(0,0,r*.55),q+A(0,0,r*.40),[(0,r*.62),(1,r*.42)],.75,6,novo()) if d[2]<.80 else None
        if k: [galho(p+d*l*u,d+A(math.cos(a),math.sin(a),.28)*.85,l*.66,r*.60,k-1) for u,a in zip((1.,.92,.62),rng.uniform(0,2.1)+np.arange(3)*2.1)]
    torno("tronco",(x,y,z-.05),(x,y,z+.25*e),[(0,.26*e),(1,.16*e)],.42,8,o); galho(A(x,y,z+.1*e),A(rng.uniform(-.1,.1),rng.uniform(-.1,.1),1.),1.15*e,.14*e,3); monte(x,y,.45*e,.10*e); OCUP.append((x,y,.6*e))
def pinho(x,y,e): pinheiro(x,y,e); monte(x,y,.60*e,.10*e)
def moitan(x,y,e):
    z=ALT(x,y)[0]
    for k in range(4): a=k*1.57+rng.random(); r=rng.uniform(.24,.36)*e; copa((x+.28*e*math.cos(a),y+.28*e*math.sin(a),z+r*.55),(r,r,r*.8),"moitan",42,.18,.56)
    OCUP.append((x,y,.45*e))
# penhasco com neve e pingentes
s=-43.
while s<43:
    d=linha(s); x,y=(s+d)/2,(s-d)/2; longe=drio(x,y)
    if longe>2.0:
        for q in range(3):
            r=rng.uniform(.62,.95); hz=(1.65,1.05,.6)[q]*rng.uniform(.9,1.1); px,py=x+.42*q*.7+rng.uniform(-.25,.25),y-.42*q*.7+rng.uniform(-.25,.25); rocha((px,py,hz*.55),(r,r,hz*1.05),"penhasco",.62)
            if q<2:
                for _ in range(1+q): a=rng.uniform(-1.4,.1); pingente(px+r*.70*math.cos(a),py+r*.70*math.sin(a),hz*rng.uniform(.95,1.2),rng.uniform(.35,.85),rng.uniform(.05,.10))
    elif longe>1.5: rocha((x+.2,y-.2,1.3),(.7,.7,1.9),"penhasco",.5)
    s+=.72
# cascata congelada: colunas de gelo de cima ate o rio
k=np.nonzero(cliff(RIO[:,0],RIO[:,1])<.15)[0][0]; p=RIO[k]; t=RIO[k+3]-RIO[k]; t/=np.linalg.norm(t); n_=A(-t[1],t[0])
for q in range(3):
    for w in np.arange(-1.65,1.66,.20-.02*q):
        w+=rng.uniform(-.05,.05); r=rng.uniform(.13,.22); c=p+t*(.05+.20*q+rng.uniform(-.06,.06))+n_*w; zt=2.75-.62*q*rng.uniform(.6,1.3); baixo=NG-.05 if q==0 or rng.random()<.6 else rng.uniform(.5,1.2); b=rng.uniform(.38,.62)
        torno("queda",(*c,zt),(c[0]+t[0]*.10,c[1]+t[1]*.10,baixo),[(0,r*.8),(.12,r*1.15),(.6,r*.85),(1,r*1.25 if baixo<0 else .01)],(b+.22,b-.08),9)
for _ in range(16): c=p+t*rng.uniform(.75,1.35)+n_*rng.uniform(-1.6,1.6); r=rng.uniform(.14,.34); rocha((*c,NG),(r,r,r*.8),"queda",0,None,8)
# margem: blocos de gelo empurrados e pedras
for i in range(0,len(RIO),3):
    q=RIO[i]; T_=RIO[min(i+2,len(RIO)-1)]-RIO[max(i-2,0)]; T_/=np.linalg.norm(T_)
    for sd in(-1,1):
        x,y=q+A(-T_[1],T_[0])*sd*(LA+rng.uniform(.05,.40))
        if rng.random()<.50 and cliff(x,y)<-.8 and drio(x,y)>LA-.1 and drota(x,y)>1.45: r=rng.uniform(.13,.36); rocha((x,y,-.10+r*.35),(r*1.15,r,r*.95),"rocha" if rng.random()<.6 else "cristal",.62 if r>.2 else .4)
# plato do castelo
for a_ in np.arange(-3.1,3.11,.5):
    for x,y in((CX+a_,CY-3.3),(CX+3.3,CY+a_)):
        if abs(x-CX)<1.35 and y<CY: continue
        r=rng.uniform(.30,.46); rocha((x+rng.uniform(-.1,.1),y+rng.uniform(-.1,.1),.22),(r,r,rng.uniform(.42,.6)),"rocha",.62)
for sx in(-1,1):
    for q in OY+np.arange(1.1,3.0,.36): blocos("meiofio",[CX+sx*1.18,q,ALT(CX,q)[0]+.12],(.28,.35,.34),.56+rng.uniform(-.1,.1),0,.045,treme=.01)
    pilar(CX+sx*1.22,OY+.95,0,.44,.85,True)
for i,yq in enumerate(np.arange(1.45,3.25,.26)): blocos("laje",[CX,OY+yq,min(PLAT,(yq-1.55+.13)/(1.45)*PLAT+.02) if yq>1.5 else .02],(2.1,.255,.16),.60+rng.uniform(-.06,.06),0,.03)
# entrada e saida do gelo: pilares com fogo dos dois lados de cada travessia
for R_ in(RA,RB):
    b=np.array([beira(A(x),A(y),drio(x,y)) for x,y in R_])<LA+.12; g=np.nonzero(b[1:]!=b[:-1])[0]; print("travessia",g,flush=True)
    for k in (g[0],g[-1]):
        T_=R_[k+3]-R_[k-3]; T_/=np.linalg.norm(T_); n_=A(-T_[1],T_[0]); v=T_*(-1 if k==g[0] else 1)
        for sd in(-1,1):
            c=R_[k]+n_*sd*1.42-v*1.5
            while beira(A(c[0]),A(c[1]),drio(*c))<LA+.55: c=c+v*.1
            x,y=c
            if drota(x,y)>1.3: pilar(x,y,ALT(x,y)[0]-.05,.36,.62,True); OCUP.append((x,y,.5))
    for k in range(g[0]+4,g[-1]-2,9):                                              # estacas com bandeirinha mostram o caminho no gelo
        T_=R_[k+3]-R_[k-3]; T_/=np.linalg.norm(T_); n_=A(-T_[1],T_[0])
        for sd in(-1,1):
            x,y=R_[k]+n_*sd*1.18
            if beira(A(x),A(y),drio(x,y))>LA-.15: continue
            torno("madeira",(x,y,NG-.02),(x+rng.uniform(-.05,.05),y+rng.uniform(-.05,.05),NG+.82),[(0,.05),(1,.038)],.5,7,None,False); u=np.linspace(0,1,7); w=.05*np.sin(u*6+k); xx=x+.42*u*.7071; yy=y+.42*u*.7071-w; hh=.13*(1-u); V=np.concatenate([np.c_[xx,yy,NG+.68-.05*u+hh],np.c_[xx,yy,NG+.68-.05*u-hh]]); q=np.arange(6); add("pano",V,[np.stack([q,q+1,q+8,q+7],-1)],np.r_[.62+w*4,.52+w*4],None,None,True)
# torre de vigia abandonada, casebre e muro em ruina
def vigia(X_,Y_,e=1.):
    x,y=pos(X_,Y_); z=ALT(x,y)[0]; h=1.75*e; k=.62*e
    for sx in(-1,1):
        for sy in(-1,1): torno("madeira",(x+sx*k*1.25,y+sy*k*1.25,z-.1),(x+sx*k*.9,y+sy*k*.9,z+h+(.95 if (sx,sy)!=(1,-1) else .35)*e),[(0,.10*e),(1,.075*e)],.5,7,None,False)
    for hz,g in((.25,1.18),(.62,1.05)):
        for a,b in(((-1,-1),(1,-1)),((1,-1),(1,1)),((-1,1),(1,1)),((-1,-1),(-1,1))): torno("madeira",(x+a[0]*k*g,y+a[1]*k*g,z+h*(hz-.2)),(x+b[0]*k*(g-.08),y+b[1]*k*(g-.08),z+h*(hz+.16)),[(0,.05*e),(1,.05*e)],.46,6,None,False)
    for i in range(-4,5): 
        if i!=3: blocos("madeira",[x+i*.18*e,y,z+h],(.165*e,1.62*e,.08),.52+rng.uniform(-.12,.12),0,.015)
    for a_ in(-1,1):
        blocos("madeira",[x,y+a_*.80*e,z+h+.36*e],(1.62*e,.06,.10),.5+rng.uniform(-.1,.1),0,.015); blocos("madeira",[x+a_*.80*e,y,z+h+.36*e],(.06,1.62*e,.10),.5+rng.uniform(-.1,.1),0,.015)
        for u in np.linspace(-.7,.7,6): 
            if rng.random()<.8: blocos("madeira",[[x+u*e,y+a_*.80*e,z+h+.18*e],[x+a_*.80*e,y+u*e,z+h+.18*e]],(.10,.07,.40*e),.48+rng.uniform(-.1,.1),0,.012)
    zt=z+h+.92*e
    TROCA.update(telha="madeira",ouro="madeira"); telhado(x,y,zt,1.16*e,1.05*e,tl=.20,fl=.20); TROCA.clear()
    for a in np.arange(0,6.28,.33): pingente(x+1.12*e*math.cos(a),y+1.12*e*math.sin(a),zt,rng.uniform(.10,.30)*e,.035*e)
    monte(x,y,1.05*e,.14); OCUP.append((x,y,1.3*e))
def ruina(X_,Y_,e=1.):
    x,y=pos(X_,Y_); z=ALT(x,y)[0]; l=1.05*e
    for p0,p1,hs in(((-l,-l),(l,-l),(1.5,1.1,.5,.25,.6,.9)),((l,-l),(l,l),(.9,.5,.3,.7,1.1,1.5)),((-l,l),(l,l),(1.7,1.9,1.4,1.2,1.5,1.6)),((-l,-l),(-l,l),(1.5,1.2,1.5,1.8,1.6,1.7))):
        for i,h in enumerate(hs): a_,b_=A(*p0)+(A(*p1)-A(*p0))*i/6,A(*p0)+(A(*p1)-A(*p0))*(i+1)/6; parede((x+a_[0],y+a_[1]),(x+b_[0],y+b_[1]),z-.05,z+h*e,.34,.25,"muro")
    for _ in range(9): a=rng.uniform(0,6.28); d=rng.uniform(1.3,1.8)*e; blocos("muro",[x+d*math.cos(a),y+d*math.sin(a),z+.08],rng.uniform(.18,.34,3),.5+rng.uniform(-.1,.1),a,.04)
    OCUP.append((x,y,1.9*e))
def circulo(X_,Y_,e=1.):
    """pedras em pe em volta de um cristal grande"""
    x,y=pos(X_,Y_); cristais(x,y,2.0*e,11)
    for k in range(9):
        a=k*.698+.2; px,py=x+2.7*e*math.cos(a),y+2.7*e*math.sin(a); z=ALT(px,py)[0]; h=rng.uniform(1.0,1.7)*e; rocha((px,py,z+h*.42),(.30*e,.26*e,h*.75),"rocha",.5,None,9); monte(px,py,.48*e,.09)
    OCUP.append((x,y,3.3*e))
vigia(610,1130,1.); vigia(2070,1290,1.); vigia(3640,520,1.); ruina(2560,960,.95); ruina(1010,980,.85); ruina(640,400,.8); circulo(2960,1830,1.)
# cristais grandes e pequenos
for X_,Y_,e in((1800,380,1.),(1730,640,.7),(1180,520,.9),(80,1000,1.4),(780,1190,.7),(1010,1130,.8),(1880,1180,1.1),(1750,1000,.6),(2230,830,.7),(2700,760,1.),(2250,1440,.8),(1560,1650,1.2),(980,1830,1.3),(1580,1950,.9),(640,1960,1.4),(2560,1900,1.1),(2720,1590,.7),(3420,1880,1.3),(3700,1480,1.5),(3740,860,1.2),(2600,430,.8),(560,760,.8),(240,1330,.6),(2060,1980,1.3),(3130,1500,.6)):
    x,y=pos(X_,Y_)
    if livre(x,y,1.35+.3*e,2.1,.6) and cabe(x,y,.4*e): cristais(x,y,e,5+int(3*e))
    else: print("cristal fora",X_,Y_)
for X_,Y_,e in((700,560,1.),(330,960,.95),(1120,860,.8),(2180,620,.9),(1950,760,.8),(2700,1050,.9),(560,1480,1.),(1060,1620,.9),(1700,1760,1.),(2480,1560,.8),(3260,1620,1.),(3660,1180,1.),(2900,500,.9),(1900,1700,.9)):
    x,y=pos(X_,Y_)
    if livre(x,y,1.6,2.3,.6) and cabe(x,y,.4): seca(x,y,e)
    else: print("seca fora",X_,Y_)
BOSQUE=((330,1160,300,130),(1080,300,240,70),(1960,2010,420,110),(620,2010,420,110),(2220,280,330,60),(2060,1140,110,60),(1130,1010,90,50),(3300,420,300,70),(600,900,160,60))
# mata
for _ in range(9000):
    X_,Y_=rng.uniform(-60,3900),rng.uniform(-120,2230); x,y=pos(X_,Y_); c=cliff(x,y); borda=min(X_/300,(3840-X_)/300,(2160-Y_)/120,*[((X_-a)/b)**2+((Y_-c_)/d)**2 for a,c_,b,d in BOSQUE])
    if c>.7: x,y=mundo(X_,Y_,2.9); ok=cliff(x,y)>.7 and drio(x,y)>2.4
    else: ok=c<-1.4 and borda<rng.uniform(0,.75) and livre(x,y,2.1,2.5,1.2)
    if ok and cabe(x,y,.85) and not tapa(x,y,2.9 if c>.7 else 0,72,215): pinho(x,y,rng.uniform(.95,1.3))
for a_ in((300,640,1),(700,480,1),(1160,740,1),(1930,560,-1),(2320,480,1),(2330,850,1),(2060,1090,1),(2640,1190,1),(180,1560,1),(600,1560,1),(1010,1420,1),(1840,1400,1),(2120,1560,1),(2520,1500,1)):
    if livre(*pos(*a_[:2]),1.25,1.9,.2) and cabe(*pos(*a_[:2]),.2): lampiao(*a_)
    else: print("poste fora",a_)
# boneco de neve, lenha e trenó no pátio de baixo
x,y=pos(3380,1560); z=ALT(x,y)[0]
for h,r in((.26,.34),(.72,.25),(1.06,.18)): V,F_=bola(18,12); add("neve",V*r+A(x,y,z+h),[F_],.62+.1*V[:,2],novo(),None,True)
torno("pano",(x,y,z+.87),(x,y,z+.97),[(0,.21),(1,.19)],.6,12); torno("cogu",(x,y-.15,z+1.07),(x+.05,y-.42,z+1.05),[(0,.045),(1,.005)],.7,6); [torno("tronco",(x+sx*.2,y,z+.78),(x+sx*.62,y-.05,z+1.0),[(0,.03),(1,.02)],.4,5) for sx in(-1,1)]; [blocos("escuro",[x+.17+dx,y-.17+dx,z+1.12],(.05,.05,.05),.1) for dx in(-.05,.05)]; blocos("escuro",[x,y,z+1.24],(.42,.42,.05),.3,.4); torno("escuro",(x,y,z+1.24),(x,y,z+1.5),[(0,.15),(1,.15)],.6,12,suave=False); OCUP.append((x,y,.6))
x,y=pos(3520,1640); z=ALT(x,y)[0]
for h,n in((0,4),(1,3),(2,2)):
    for i in range(n): w=(i-(n-1)/2)*.27; torno("madeira",(x-.55,y+w,z+.14+h*.23),(x+.55,y+w,z+.14+h*.23),[(0,.135),(1,.135)],.5+rng.uniform(-.1,.1),9,None,False)
OCUP.append((x,y,.8))
for X_,Y_,r in((480,680,.5),(160,900,.6),(900,560,.4),(1260,440,.5),(1870,900,.5),(2280,1000,.36),(2760,900,.45),(700,1300,.6),(330,1580,.4),(760,1720,.5),(1520,1800,.5),(1980,1540,.42),(2450,1850,.5),(2700,1750,.6),(3080,1610,.42),(3620,1700,.6),(3700,1050,.5),(2640,600,.5)):
    x,y=pos(X_,Y_)
    if livre(x,y,1.5,2.1) and cabe(x,y,r*.6): rocha((x,y,r*.35),(r,r*.9,r),"rocha",.7); rocha((x+r*.9,y-r*.3,r*.15),(r*.5,r*.5,r*.5),"rocha",.7); OCUP.append((x,y,r))
nm=0
for _ in range(16000):
    X_,Y_=rng.uniform(0,3840),rng.uniform(150,2160); x,y=pos(X_,Y_)
    if nm<260 and cliff(x,y)<-1.2 and livre(x,y,1.5,2.2,.6) and cabe(x,y,.35): nm+=1; moitan(x,y,rng.uniform(.6,.95)) if nm%3==0 else monte(x,y,rng.uniform(.30,.75),rng.uniform(.10,.22)); OCUP.append((x,y,.5))
# capim seco furando a neve
C=[];D=[];Tt=[];O=[];Lg=[]
for _ in range(10400):
    X_,Y_=rng.uniform(-10,3850),rng.uniform(150,2170); x,y=pos(X_,Y_)
    if cliff(x,y)>-.5 or not livre(x,y,1.22,2.0,.25) or ruido(A([x,y,0]),.7,52)[0]<.24: continue
    n=int(rng.integers(3,6)); z=ALT(x,y)[0]; C.append(np.c_[x+rng.normal(0,.05,n),y+rng.normal(0,.05,n),np.full(n,z-.02)]); D.append(np.c_[rng.normal(0,.4,(n,2)),np.ones(n)]); Tt.append(.36+rng.uniform(-.1,.12,n)); O.append(np.full(n,novo())); Lg.append(np.full(n,rng.uniform(.14,.28)))
C,D,Tt,O,Lg=map(np.concatenate,(C,D,Tt,O,Lg)); folhas("moitan",C,D,Lg,.030,Tt,O,np.tile([-.2,-.4,.9],(len(C),1)))
