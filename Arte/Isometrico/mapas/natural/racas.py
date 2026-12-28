"""castelos goblin (paliçada e couro), elfo (marfim, telhado em folha, arvore) e anao (basalto, bronze, forja) + estrago"""
PAL.update(dict(
 tora=("1d1018 38202a 5c3630 80503a a8744c cc9c68 ecc890",(.50,.95,.05,8,.18),((8,8,1.4),.17)), couro=("2a141e 4c2428 743a2e 9c5838 c07e4c dca870 f2d09c",(.48,.95,.05,8,.14),((4,4,4),.20)), osso=("3e2c3a 6e5658 a08a78 ccb898 ead9b4 fbf3d8",PED,((4,4,4),.09)), corda=("33202a 5e4036 8c6a48 bc9862 e2c68c",LISO and (.48,.95,0,1,.08),((9,9,9),.12)),
 marfim=("3a3a60 5c6288 8890aa b4bcc4 d8dcd4 f2f0e0 fffdf2",(.50,.95,.10,14,.22),((3,3,3),.07)), marfimc=("4a4668 7a7890 a8a8b0 d2d0c8 f0ebda fffcee",PED,((3,3,3),.06)), folhat=("0c2c40 12485a 1a6c70 2c9484 58bc98 98dcb0 d8f4cc",(.50,.95,.16,16,.20),((6,6,6),.10)), panoe=("0e3a30 1c6044 38905c 74c07c b8e4a4",(.48,.95,0,1,.12),((3,3,8),.10)), cereja=("54204a 8a3468 bc5488 e080a8 f6aec4 ffd8dc fff2ec",VEG,LISO), fxcristal=("38b8dc 7ce4ee d0fcf8",(0,1,0,1,0),LISO),
 basalto=("17142a 26243e 3a3a56 545570 74768c 9a9ca8 c4c4c6",PED,((4,4,4),.13)), basaltoc=("241e34 40384c 645a66 8c8080 b4a69a dccdb4",PED,((4,4,4),.11)), bronze=("2a1226 4a1e30 783234 a64a3a cc7446 e8a468 fadca0",(.46,.95,.28,20,.24),((5,5,5),.10)), panoa=("40101e 741c28 ac3428 dc6030 f49c54",(.48,.95,0,1,.12),((3,3,8),.10)), fxlava=("e84a18 ff8c20 ffd050 fff4b0",(0,1,0,1,0),LISO)))
def patamar(x,y,z,e=2.36):
    for s0,s1 in(((-e-.45,-e-.45),(-.95,-e-.45)),((.95,-e-.45),(e+.45,-e-.45)),((e+.45,-e-.45),(e+.45,e+.45))): parede((x+s0[0],y+s0[1]),(x+s1[0],y+s1[1]),z-.75,z+.10,.40,.28,"muroesc")
    g=np.arange(-e-.2,e+.5,.55); gx,gy=np.meshgrid(g,g); blocos("laje",np.c_[x+gx.ravel(),y+gy.ravel(),np.full(gx.size,z+.02)],(.53,.53,.16),.56+rng.uniform(-.1,.1,gx.size),0,.03,treme=.008)
FR=-math.pi/2                                                  # para onde olha a frente (portao)
eixos=lambda a:(A(math.cos(a),math.sin(a),0),A(-math.sin(a),math.cos(a),0))
# ================= GOBLIN
def tora(p,q,r=.12,ponta=.28,mat="tora",tom=None):
    p,q=A(*p),A(*q); l=np.linalg.norm(q-p); f=1-ponta/l if ponta else 1; torno(mat,p,q,[(0,r*1.05),(.5*f,r*.97),(f,r*.93),(1,.012 if ponta else r*.9)],rng.uniform(.40,.62) if tom is None else tom,8,suave=False,giro=rng.random())
def amarra(p,q,r=.055): torno("corda",p,q,[(0,r),(1,r)],.55,6)
def palicada(p0,p1,z,h,passo=.225,r=.125,vao=None):
    p0,p1=A(*p0),A(*p1); c=np.linalg.norm(p1-p0); d=(p1-p0)/c; nrm=A(d[1],-d[0]); n=round(c/passo)
    for i in range(n+1):
        s=c*i/n
        if vao and vao[0]<s<vao[1]: continue
        q=p0+d*s+nrm*rng.uniform(-.03,.03); inc=rng.normal(0,.03,2); hh=h*rng.uniform(.88,1.12); tora((*q,z-.05),(q[0]+inc[0],q[1]+inc[1],z+hh),r*rng.uniform(.88,1.12),.30)
    for hz in(.38,.74):
        for s0,s1 in(((0,vao[0]),(vao[1],c)) if vao else((0,c),)):
            a_=p0+d*s0+nrm*(r+.05); b_=p0+d*s1+nrm*(r+.05); tora((*a_,z+h*hz+rng.uniform(-.05,.05)),(*b_,z+h*hz+rng.uniform(-.05,.05)),.075,0,tom=.46)
            for s in np.arange(s0+.4,s1-.1,.9): q=p0+d*s+nrm*(r+.07); amarra((q[0]-d[0]*.05,q[1]-d[1]*.05,z+h*hz-.13),(q[0]+d[0]*.05,q[1]+d[1]*.05,z+h*hz+.13),.10)
def presa(p,a,e=1.,sobe=.62):
    """presa curva de osso"""
    f,_=eixos(a); P=[A(*p)+f*(.42*math.sin(t*1.7))*e+A(0,0,sobe*t*e) for t in np.linspace(0,1,7)]; o=novo()
    for i,(u,v) in enumerate(zip(P,P[1:])): torno("osso",u,v,[(0,.105*e*(1-i/6.4)),(1,.105*e*(1-(i+1)/6.2))],.55+.04*i,8,o)
def caveira(p,a,e=1.,chifre=True):
    p=A(*p); f,u=eixos(a); k=A(0,0,1); B=np.stack([f,u,k],-1); o=novo(); V,F=bola(18,12); W_=V*[.46,.44,.44]; W_[:,1]*=1-.16*(V[:,2]<-.2); add("osso",(W_@B.T)*e+p,[F],.55+.14*V[:,2],o,None,True); fr=p+f*.40*e
    blocos("osso",[p+(f*.20-k*.40)*e],(.40*e,.52*e,.26*e),.50,a,.06*e,oid=np.full(24,o))
    for s in(-1,1): add("escuro",(V*[.10,.125,.13]@B.T)*e+p+(f*.375+u*s*.19-k*.02)*e,[F],.3,novo(),None,True); add("fxjanela",(V*[.03,.045,.045]@B.T)*e+p+(f*.475+u*s*.19-k*.03)*e,[F],.3,novo(),None,True)
    add("escuro",[fr+(u*.05-k*.18+f*.05)*e,fr+(-u*.05-k*.18+f*.05)*e,fr+(-k*.07+f*.05)*e],[np.array([[0,1,2]])],.3)
    for s in np.linspace(-.20,.20,6): blocos("osso",[p+(f*.41+u*s-k*.44)*e],(.07*e,.066*e,.15*e),.75,a,.015)
    if chifre:
        for s in(-1,1):
            P=[p+(u*s*(.36+.52*math.sin(t*1.5))+k*(.22+.62*t*t+.10*t)+f*.05)*e for t in np.linspace(0,1,8)]; o2=novo()
            for i,(q,v) in enumerate(zip(P,P[1:])): torno("osso",q,v,[(0,.12*e*(1-i/7.4)),(1,.12*e*(1-(i+1)/7.2))],.42+.05*i,8,o2)
def escudo(p,a,r=.24):
    p=A(*p); f,u=eixos(a); torno("pano",p,p+f*.05,[(0,r),(1,r*.96)],.55,12,suave=False); torno("ferro",p+f*.03,p+f*.13,[(0,r*.34),(.6,r*.26),(1,.02)],.6,9)
    for t in range(12): e=u*math.cos(t*math.pi/6)+A(0,0,1)*math.sin(t*math.pi/6); blocos("tora",[p+f*.045+e*r*.97],(.07,.085,r*.55),.5,R=np.stack([f,np.cross(e,f),e][:1]+[e,np.cross(f,e)],-1),b=.015)
def telhadocouro(x,y,z,r,h,flag=False):
    telhado(x,y,z,r,h,False,lambda t:(1-t)**.92*.97+.03,.42,.34); C=[];D=[]; n=int(r*70); a=np.arange(n)*2*np.pi/n; C=np.c_[x+r*.95*np.cos(a),y+r*.95*np.sin(a),np.full(n,z+.05)]; folhas("trigo",C,np.c_[np.cos(a)*.55+rng.normal(0,.12,n),np.sin(a)*.55+rng.normal(0,.12,n),-np.ones(n)],.34,.05,.42+rng.uniform(-.12,.12,n),novo(),np.c_[np.cos(a),np.sin(a),0*a+.4])
    for k in range(3): t=k*2.1+rng.random(); tora((x,y,z+h-.30),(x+.26*math.cos(t),y+.26*math.sin(t),z+h+.42),.045,.10)
    amarra((x,y,z+h-.10),(x,y,z+h+.06),.11)
    if flag:
        tora((x,y,z+h-.1),(x,y,z+h+1.25),.045,.1); m=9; u=np.linspace(0,1,m); xx=x+.80*u*.7071; yy=y+.80*u*.7071; on=.06*np.sin(u*6); hh=.46*(1-.35*u)+.05*np.sin(u*23); V=np.concatenate([np.c_[xx+on,yy-on,z+h+1.16-.05*u],np.c_[xx+on,yy-on,z+h+1.16-.05*u-hh]]); k=np.arange(m-1); add("pano",V,[np.stack([k,k+1,k+1+m,k+m],-1)],np.r_[.62+.16*np.sin(u*6),.5+.16*np.sin(u*6)],None,None,True)
def torregoblin(x,y,z,r,h,teto,flag=False,cr=None):
    n=round(2*math.pi*r/.25)
    for k in range(9): a=k*.698+rng.random()*.3; g=rng.uniform(.16,.26); rocha((x+(r+.05)*math.cos(a),y+(r+.05)*math.sin(a),z+.10),(g,g,g),"rocha",.25)
    for k in range(n): a=2*math.pi*k/n; q=r-.11; tora((x+q*1.10*math.cos(a),y+q*1.10*math.sin(a),z),(x+q*math.cos(a),y+q*math.sin(a),z+h),.135,0)
    for t in np.arange(max(1,round(h/.5))): torno("escuro",(x,y,z+t*.5),(x,y,z+min(h,t*.5+.5)),[(0,r-.14),(1,r-.14)],.3,12)
    for hz in(.30,.72): torno("corda",(x,y,z+h*hz),(x,y,z+h*hz+.11),[(0,r+.05),(.5,r+.075),(1,r+.05)],.5,18)
    torno("tora",(x,y,z+h),(x,y,z+h+.12),[(0,r+.20),(1,r+.20)],.52,14,suave=False); m=round(2*math.pi*(r+.12)/.24)
    for k in range(m): a=2*math.pi*(k+.5)/m; c_,s_=math.cos(a),math.sin(a); tora((x+(r+.10)*c_,y+(r+.10)*s_,z+h+.05),(x+(r+.20)*c_,y+(r+.20)*s_,z+h+rng.uniform(.42,.58)),.08,.16)
    for k in range(6): a=k*1.047+.3; tora((x+(r-.16)*math.cos(a),y+(r-.16)*math.sin(a),z+h),(x+(r-.12)*math.cos(a),y+(r-.12)*math.sin(a),z+h+.95),.055,0)
    torno("escuro",(x,y,z+h+.1),(x,y,z+h+.92),[(0,r-.24),(1,r-.24)],.25,12); telhadocouro(x,y,z+h+.88,r+.34,teto,flag)
    if cr is not None: f,_=eixos(cr); caveira((x+(r+.06)*f[0],y+(r+.06)*f[1],z+h*.55),cr,.46,False)
def goblin(x,y,z):
    e=2.36; TROCA.update(telha="couro",muroesc="rocha",ouro="osso",azul="pano"); patamar(x,y,z)
    for a_,b_,v in(((-e,e),(e,e),None),((-e,-e),(-e,e),None),((e,-e),(e,e),None),((-e,-e),(e,-e),(e-.62,e+.62))): palicada((x+a_[0],y+a_[1]),(x+b_[0],y+b_[1]),z,1.75,vao=v)
    yg=y-e-.25                                               # portao: duas toras, travessa, caveira gigante
    for s in(-1,1): torregoblin(x+s*1.08,yg,z,.42,2.05,1.05); presa((x+s*.72,yg-.52,z+.05),FR+s*.9,1.15,.95)
    for h_ in(1.62,1.84): tora((x-.95,yg-.18,z+h_),(x+.95,yg-.18,z+h_),.12,0)
    for i in range(-3,4): tora((x+i*.17,yg-.05,z),(x+i*.17,yg-.05,z+1.5+rng.uniform(-.06,.06)),.088,.0,tom=.40)
    for h_ in(.45,1.05): blocos("ferro",[x,yg-.17,z+h_],(1.14,.05,.10),.5,0,.02)
    caveira((x,yg-.30,z+2.28),FR,1.02)
    for s in(-1,1): tocha(x+s*.62,yg-.62,z+1.22,1.); torno("ferro",(x+s*.62,yg-.3,z+1.1),(x+s*.62,yg-.62,z+1.25),[(0,.03),(1,.03)],.5,6)
    torregoblin(x-e,y-e,z,.60,2.35,1.5,cr=FR); torregoblin(x+e,y-e,z,.62,2.75,1.6,cr=FR*.5); torregoblin(x+e,y+e,z,.60,2.45,1.5,cr=0.); torregoblin(x-e,y+e,z,.58,2.6,1.4)
    for q in(-1.35,-.45,.45,1.35): escudo((x+e+.24,y+q,z+1.02),0.); presa((x+e+.16,y+q+.42,z+.02),0.,.9,.7)
    for q in(-1.72,1.72): escudo((x+q,y-e-.24,z+1.02),FR)
    kx,ky=x-.12,y+.30                                        # salao: base de pedra, toras e telhado de couro em dois andares
    cilindro(kx,ky,z,z+1.0,1.50,.30,"rocha"); n=38
    for k in range(n): a=2*math.pi*k/n; tora((kx+1.42*math.cos(a),ky+1.42*math.sin(a),z+.9),(kx+1.36*math.cos(a),ky+1.36*math.sin(a),z+2.75),.135,0)
    for t in range(4): torno("escuro",(kx,ky,z+.9+t*.46),(kx,ky,z+.9+t*.46+.46),[(0,1.30),(1,1.30)],.3,18)
    for hz in(1.5,2.4): torno("corda",(kx,ky,z+hz),(kx,ky,z+hz+.13),[(0,1.55),(.5,1.58),(1,1.55)],.5,26)
    for a in(FR,FR/2,0.): f,_=eixos(a); janela(kx+1.50*f[0],ky+1.50*f[1],z+1.98,a,.30,.52)
    telhadocouro(kx,ky,z+2.70,1.98,1.55); torregoblin(kx,ky,z+3.35,.66,1.15,1.65,True,cr=FR/2)
    for k in range(9): a=k*.698; presa((kx+1.62*math.cos(a),ky+1.62*math.sin(a),z+2.85),a,.8,.75)
    TROCA.clear()
# ================= ELFO
CEB=lambda t:(1+.42*np.sin(np.pi*np.minimum(t*1.75,1))**1.2)*(1-t)**.95+.02*(t<.99)     # bulbo pontudo
def torreelfo(x,y,z,r,h,teto,flag=False,jan=(FR,0.)):
    torno("marfimc",(x,y,z),(x,y,z+.42),[(0,r+.20),(.35,r+.17),(.55,r+.08),(1,r+.03)],.50,22); cilindro(x,y,z+.38,z+h,r,.34)
    for hz in(.45,h-.42): torno("ouro",(x,y,z+hz),(x,y,z+hz+.09),[(0,r+.02),(.5,r+.055),(1,r+.02)],.6,22)
    torno("marfimc",(x,y,z+h-.30),(x,y,z+h+.16),[(0,r),(.35,r+.05),(.75,r+.20),(1,r+.22)],.60,22); n=round(2*math.pi*(r+.16)/.30)
    for k in range(n): a=2*math.pi*k/n; f,u=eixos(a); p=A(x,y,z+h+.14)+f*(r+.15); s=.13; V=[p-u*s,p+u*s,p+u*s*1.15+A(0,0,.18),p+A(0,0,.42)+f*.05,p-u*s*1.15+A(0,0,.18),p+f*.07+A(0,0,.17)]; add("marfimc",V,[np.array([[0,1,5],[1,2,5],[2,3,5],[3,4,5],[4,0,5]])],[.5,.5,.6,.85,.6,.72])
    cilindro(x,y,z+h+.1,z+h+.62,r-.12,.26)
    for a in jan: f,_=eixos(a); janela(x+(r-.01)*f[0],y+(r-.01)*f[1],z+h-.88,a,.20,.62)
    telhado(x,y,z+h+.58,r*.98,teto,flag,CEB,.20,.20)
def cristal(x,y,z,e=1.):
    torno("ouro",(x,y,z),(x,y,z+.14*e),[(0,.05*e),(1,.12*e)],.6,8,suave=False); torno("fxcristal",(x,y,z+.12*e),(x,y,z+.62*e),[(0,.03*e),(.35,.115*e),(1,.005)],(.25,.95),6,suave=False)
def elfo(x,y,z):
    e=2.36; TROCA.update(muro="marfim",muroesc="marfim",meiofio="marfimc",telha="folhat",azul="panoe",ferro="ouro"); patamar(x,y,z); h=1.45
    kx,ky=x-.10,y+.45                                        # arvore antiga abracada pelo palacio
    tt=TROCA.copy(); TROCA.clear(); o=novo(); tx,ty=x-1.15,y+1.55; torno("tronco",(tx,ty,z),(tx+.1,ty-.05,z+4.4),[(0,.62),(.12,.44),(.5,.36),(1,.26)],(.42,.6),12,o)
    for k in range(7): a=k*.9+.4; torno("tronco",(tx,ty,z+3.3),(tx+1.15*math.cos(a),ty+1.15*math.sin(a),z+4.9),[(0,.17),(1,.06)],.5,7,o)
    copa((tx,ty,z+6.05),(1.0,1.0,.75),"cereja",190,.27,.62)
    for k in range(6): a=k*1.047+.2; copa((tx+.95*math.cos(a),ty+.95*math.sin(a),z+5.45+.12*(k%2)),(.82,.82,.60),"cereja",140,.26,.54)
    for k in range(8): a=k*.785+.5; copa((tx+1.45*math.cos(a),ty+1.45*math.sin(a),z+4.75+.14*(k%2)),(.66,.66,.46),"cereja",105,.25,.46)
    TROCA.update(tt)
    for a_,b_,v in(((-e,e),(e,e),()),((-e,-e),(-e,e),()),((e,-e),(e,e),()),((-e,-e),(e,-e),((e-.62,e+.62,z+1.35),))):
        p0,p1=A(x+a_[0],y+a_[1]),A(x+b_[0],y+b_[1]); parede(p0,p1,z,z+h,.44,.34,buracos=v); c=np.linalg.norm(p1-p0); d=(p1-p0)/c; an=math.atan2(d[1],d[0]); q=(p0+p1)/2; m=round(c/.6); s=(np.arange(m)+.5)*c/m; blocos("meiofio",np.c_[p0+np.outer(s,d),np.full(m,z+h+.05)],(c/m-.01,.60,.13),.62,an,.03); nrm=A(d[1],-d[0])
        for i in range(round(c/.42)+1):                      # folhas de pedra no lugar das ameias, ponta de ouro
            w=p0+d*c*i/round(c/.42); torno("meiofio",(*w,z+h+.08),(*w,z+h+.62),[(0,.09),(.35,.17),(1,.01)],(.5,.8),6,suave=False); torno("ouro",(*w,z+h+.52),(*w,z+h+.76),[(0,.05),(.4,.055),(1,.005)],.65,6)
        for i in range(1,int(c/.62)):                        # arcadas douradas em relevo
            w=p0+d*c*i/int(c/.62)
            if v and abs(i*c/int(c/.62)-e)<.95: continue
            for t in np.linspace(0,math.pi,9): blocos("ouro",[*(w+nrm*.235+d*.22*math.cos(t)),z+.72+.34*math.sin(t)],(.05,.05,.10),.58,an+math.pi/2,.012)
    yg=y-e-.28
    for s in(-1,1): torreelfo(x+s*1.0,yg,z,.40,2.45,1.35,jan=(FR,))
    parede((x-.62,yg+.02),(x+.62,yg+.02),z+1.65,z+2.25,.50,.30); blocos("escuro",[x,yg+.20,z+.8],(1.2,.1,1.7),.2)
    for t in np.linspace(0,math.pi,13): c_=A(x+math.cos(t)*.58,yg-.26,z+1.0+math.sin(t)**.8*.86); blocos("ouro" if abs(t-math.pi/2)<.2 else "meiofio",[c_],(.20,.20,.20),.68,b=.035)
    for s in(-1,1):
        for q in range(4): blocos("meiofio",[x+s*.58,yg-.26,z+.12+q*.24],(.22,.20,.22),.62,0,.03)
    for i in range(-3,4): blocos("madeira",[x+i*.150,yg-.06,z+.72+.18*(3-abs(i))/3],(.142,.09,1.30+.36*(3-abs(i))/3),.60+rng.uniform(-.06,.06),0,.02)
    for r_ in(.18,.34):
        for t in np.linspace(0,2*math.pi,15)[:-1]: blocos("ouro",[x+r_*math.cos(t),yg-.12,z+.85+r_*math.sin(t)],(.075,.04,.075),.65)
    cristal(x,yg-.28,z+2.05,.85)
    for s in(-1,1): cristal(x+s*.82,yg-.62,z+.55,1.1); pilar(x+s*.82,yg-.62,z-.1,.24,.62)
    torreelfo(x-e,y-e,z,.52,2.95,1.75,jan=(FR,-.8)); torreelfo(x+e,y-e,z,.52,2.95,1.75,jan=(-1.3,-.2)); torreelfo(x+e,y+e,z,.52,3.25,1.75,jan=(0.,-.8)); torreelfo(x-e,y+e,z,.50,2.7,1.5,jan=())
    for q in(-1.1,1.1): estandarte(x+e+.22,y+q,z+1.42,0.,.44,1.05)
    for q in(-1.70,1.70): estandarte(x+q,y-e-.22,z+1.42,FR,.42,1.05)
    torreelfo(kx+.35,ky-.15,z,1.02,3.35,2.35,True,jan=(FR,-.8,0.)); f,_=eixos(-.8)     # palacio e torrinhas presas nele
    for a,r_,h_ in((FR,1.22,2.55),(0.,1.22,2.75)): g_,_=eixos(a); torreelfo(kx+.35+g_[0]*r_,ky-.15+g_[1]*r_,z,.36,h_,1.15,jan=(a,))
    estandarte(kx+.35+1.03*f[0],ky-.15+1.03*f[1],z+2.1,-.8,.46,1.0)
    for a_,b_,w,l,h_ in((-e+.75,-e-.24,FR,.8,1.1),(e+.24,-e+.85,0,.8,1.2),(e+.24,e-.6,0,.9,1.3)): hera(x+a_,y+b_,z,w,l,h_,85)
    TROCA.clear()
# ================= ANAO
def runa(p,a,e=1.,k=0):
    f,u=eixos(a); p=A(*p); up=A(0,0,1)
    for x0,z0,l,h in(((0,0,.05,.44),(.09,.12,.17,.05),(.09,-.02,.17,.05)),((-.09,0,.05,.40),(.09,0,.05,.40),(0,.0,.20,.05)),((0,0,.05,.44),(-.09,.10,.17,.05),(.09,-.10,.17,.05)))[k%3]: blocos("fxlava",[p+(u*x0+up*z0)*e+f*.02],(.05,l*e,h*e),.62,a,.008)
def piramide(x,y,z,l,h,n=5,flag=False):
    """telhado em degraus de chapa de bronze"""
    for i in range(n):
        t=i/n; w=l*(1-t)+.10; dz=h/n
        for a in range(4):
            f,u=eixos(a*math.pi/2); m=max(1,round(w/.34)); s=(np.arange(m)+.5)*w/m-w/2; C=A(x,y,z+(i+.5)*dz)+f*(w/2-l/n/4)+np.outer(s,u); inc=.62; R0=np.stack([f*math.cos(inc)-A(0,0,1)*math.sin(inc),u,f*math.sin(inc)+A(0,0,1)*math.cos(inc)],-1); blocos("telha",C,(l/n*.95+.14,w/m-.015,.11),.52+rng.uniform(-.1,.1,m),R=R0,b=.025)
        blocos("escuro",[x,y,z+(i+.45)*dz],(w-.2,w-.2,dz),.3)
        for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)): blocos("ouro",[x+sx*(w/2-.02),y+sy*(w/2-.02),z+(i+.42)*dz],(.15,.15,.17),.6,.785,.03)
    blocos("ouro",[x,y,z+h+.08],(.26,.26,.22),.65,0,.05); blocos("ouro",[x,y,z+h+.27],(.15,.15,.20),.75,.785,.04)
    if flag:
        torno("ferro",(x,y,z+h+.3),(x,y,z+h+1.3),[(0,.035),(1,.025)],.6,6); m=9; u=np.linspace(0,1,m); xx=x+.72*u*.7071; yy=y+.72*u*.7071; on=.05*np.sin(u*6); V=np.concatenate([np.c_[xx+on,yy-on,z+h+1.26-.05*u],np.c_[xx+on,yy-on,z+h+.80-.05*u]]); k=np.arange(m-1); add("azul",V,[np.stack([k,k+1,k+1+m,k+m],-1)],np.r_[.62+.16*np.sin(u*6),.5+.16*np.sin(u*6)],None,None,True)
def torrean(x,y,z,l,h,teto,flag=False,faces=(FR,0.),luz=True):
    q=l/2
    for a in range(4):
        f,u=eixos(a*math.pi/2); c=A(x,y,0)+f*(q-.12); p0,p1=c-u*q,c+u*q; parede((p0+f*.10)[:2],(p1+f*.10)[:2],z,z+.55,.34,.28,"muroesc"); parede(p0[:2],p1[:2],z+.5,z+h,.28,.36); ameias((c-u*(q+.02)+f*.06)[:2],(c+u*(q+.02)+f*.06)[:2],z+h,.38,.30,.20)
        m=max(2,round(l/.3)); s=(np.arange(m)+.5)*l/m-q; blocos("ouro",c+f*.17+np.outer(s,u)+A(0,0,z+h-.14),(.05,l/m-.02,.13),.58+rng.uniform(-.05,.05,m),a*math.pi/2,.02)
    for sx,sy in((-1,-1),(1,-1),(1,1)):                      # cantoneiras
        nz=round(h/.42); blocos("meiofio",np.c_[np.full(nz,x+sx*(q-.05)),np.full(nz,y+sy*(q-.05)),z+(np.arange(nz)+.5)*h/nz],(.24,.24,h/nz-.03),.55+rng.uniform(-.08,.08,nz),0,.05)
    blocos("laje",[x,y,z+h],(l-.1,l-.1,.1),.35)
    if luz:
        for a in faces: f,u=eixos(a); janela(*(A(x,y)+f[:2]*(q+.03)),z+h-.82,a,.26,.46)
    if teto: blocos("muro",[x,y,z+h+.30],(l-.42,l-.42,.5),.45,0,.05); piramide(x,y,z+h+.50,l+.10,teto,max(3,round(teto/.27)),flag)
def anao(x,y,z):
    e=2.36; TROCA.update(muro="basalto",muroesc="basalto",meiofio="basaltoc",telha="bronze",azul="panoa"); patamar(x,y,z); h=1.75
    for a_,b_,v in(((-e,e),(e,e),()),((-e,-e),(-e,e),()),((e,-e),(e,e),()),((-e,-e),(e,-e),((e-.70,e+.70,z+1.45),))): parede((x+a_[0],y+a_[1]),(x+b_[0],y+b_[1]),z,z+h,.62,.36,buracos=v); ameias((x+a_[0],y+a_[1]),(x+b_[0],y+b_[1]),z+h,.66,.44,.22)
    yg=y-e-.30; parede((x-1.45,yg),(x+1.45,yg),z,z+2.55,.60,.36,buracos=((.82,2.08,z+1.55),)); ameias((x-1.45,yg),(x+1.45,yg),z+2.55,.70,.40,.2)
    for s in(-1,1):
        for q in range(7): blocos("ouro" if q%3==2 else "meiofio",[x+s*.72,yg-.33,z+.13+q*.25],(.26,.22,.235),.58,0,.04)
        blocos("meiofio",[x+s*1.22,yg-.36,z+.95],(.34,.30,1.9),.50,0,.06); runa((x+s*1.22,yg-.52,z+1.25),FR,1.15,s+1)
        tocha(x+s*1.22,yg-.52,z+1.92,1.); torno("ferro",(x+s*1.22,yg-.3,z+1.85),(x+s*1.22,yg-.52,z+1.95),[(0,.04),(1,.04)],.5,6)
    blocos("ouro",np.c_[x+np.linspace(-.6,.6,5),np.full(5,yg-.34),np.full(5,z+1.72)],(.29,.24,.26),.62,0,.04); blocos("escuro",[x,yg-.05,z+.8],(1.3,.1,1.6),.2)
    for s in(-1,1): blocos("ferro",[x+s*.31,yg-.14,z+.80],(.60,.10,1.56),.48,0,.03); blocos("ouro",[[x+s*.31,yg-.21,z+.3],[x+s*.31,yg-.21,z+1.3]],(.56,.05,.10),.6); blocos("ouro",[x+s*.10,yg-.22,z+.8],(.09,.07,.22),.7)
    f,u=eixos(FR); p=A(x,yg-.36,z+2.18)                       # martelo e bigorna no alto do portao
    blocos("basalto",[p],(.06,1.0,.74),.35,FR,.03); blocos("ouro",[p+f*.05+A(0,0,.17)],(.12,.72,.28),.70,FR,.05); blocos("ouro",[p+f*.05-A(0,0,.14)],(.10,.15,.40),.55,FR,.03)
    for sx,sy,l,h_,t,fc in((-e,-e,1.10,2.55,1.15,(FR,)),(e,-e,1.18,2.75,1.25,(FR,0.)),(e,e,1.10,2.55,1.15,(0.,)),(-e,e,1.05,2.6,1.1,())): torrean(x+sx,y+sy,z,l,h_,t,faces=fc)
    for q in(-1.05,0,1.05): runa((x+e+.32,y+q,z+.98),0.,1.1,int(q*2+4))
    for q in(-1.62,1.62): estandarte(x+q*1.02,y-e-.33,z+1.62,FR,.40,1.0) if abs(q)>1.7 else None
    kx,ky=x-.05,y+.40                                        # fortaleza em degraus com a forja acesa
    torrean(kx,ky,z,2.95,2.75,0,luz=False); torrean(kx,ky,z+2.7,2.0,1.35,1.75,True,luz=False)
    for a in(FR,0.):
        f,u=eixos(a); c=A(kx,ky,0)+f*1.50
        for s in(-.88,.88): janela(*(c+u*s)[:2],z+2.02,a,.30,.56)
        estandarte(*(c+u*0)[:2],z+2.58,a,.56,1.15); g_=A(kx,ky,0)+f*1.03
        for s in(-.5,0,.5): runa(g_+u*s+A(0,0,z+3.38),a,1.15,int(s*2+1))
    for sx,sy in((1.2,1.2),(-1.2,1.2)):                      # chamines da forja
        cx,cy=kx+sx,ky+sy; cilindro(cx,cy,z+2.6,z+4.6,.34,.30); torno("ouro",(cx,cy,z+4.5),(cx,cy,z+4.72),[(0,.34),(.5,.44),(1,.42)],.6,14,suave=False); torno("fxlava",(cx,cy,z+4.60),(cx,cy,z+4.75),[(0,.34),(1,.30)],.5,14); torno("ouro",(cx,cy,z+3.5),(cx,cy,z+3.62),[(0,.37),(1,.37)],.6,14,suave=False); chama(cx,cy,z+4.72,1.)
    TROCA.clear()
# ================= estrago: 1 = mordidas e telhas caidas; 2 = ruina
def estrago(est,x,y,z,raca):
    if not est: return
    g=np.random.default_rng(31+est); e=2.36; MORD=((e,-e,3.5,1.35),(.9,-.6,4.9,1.25),(e+.1,.7,1.7,.95),(-1.7,-e,1.9,.62)); caidos=[]; N0=OID[0]
    P0=[]                                                    # peças de todos os materiais, com caixa
    for ch,d in list(L.items()):
        V=np.concatenate(d["V"]).astype(float); t=np.concatenate(d["t"]).copy(); o=np.concatenate(d["o"]).astype(int); Nn=np.concatenate(d["N"]) if d["N"] else None; u,iv=np.unique(o,return_inverse=True); n=len(u); c=np.stack([np.bincount(iv,V[:,i],n) for i in range(3)],-1)/np.bincount(iv,minlength=n)[:,None]; mi=np.full((n,3),9e9); ma=-mi; np.minimum.at(mi,iv,V); np.maximum.at(ma,iv,V); q=c-A(x,y,z); rd=ruido(c,.9,61)*.35+ruido(c,2.6,62)*.22
        if est==1:
            fora=np.zeros(n,bool); fu=np.zeros(len(V))
            for a_,b_,h_,r_ in MORD: D=np.linalg.norm((q-A(a_,b_,h_))*[1,1,.8],axis=1); fora|=D<r_*(1+rd); dv=np.linalg.norm((V-A(x+a_,y+b_,z+h_))*[1,1,.7],axis=1); fu=np.maximum(fu,np.clip(1.5-dv/r_/1.35,0,1))
            if ch[0] in("telha","couro","folhat","bronze"): fora|=g.random(n)<.10
            if ch[0]=="fxjanela": fora|=g.random(n)<.35
            if ch[0]=="cereja": fora|=g.random(n)<.3
            fora&=~((ch[0]=="laje")&(q[:,2]<.3)); t-=.30*fu; corte=None
        else:
            Hc=lambda P:np.clip(.75+1.25*ruido(np.c_[P[:,0],P[:,1],0*P[:,0]],.75,63)+.9*(np.minimum(np.abs(P[:,0]-x-(-.1)),np.abs(P[:,1]-y-.4))<1.5)*(np.hypot(P[:,0]-x,P[:,1]-y-.4)<1.9)+.55*(np.abs(np.abs(P[:,0]-x)-e)<.7)*(np.abs(np.abs(P[:,1]-y)-e)<.7),.25,2.9)
            hc=Hc(c); alta=(ma[:,2]-mi[:,2])>.5; fora=np.where(alta,q[:,2]-(ma-mi)[:,2]*.35>hc,q[:,2]>hc+rd*.5)|(ch[0].startswith("fx"))|(ch[0]=="cereja"); t-=.10+.14*np.clip(ruido(V,.8,64),0,1); teto=z+Hc(V)+.22*ruido(V,6,65); V[:,2]=np.where(alta[iv],np.minimum(V[:,2],teto),V[:,2])
        peq=fora&((ma-mi).max(1)<.8)&(ch[0] not in("cereja","folha","trigo","fxjanela","escuro","fxlava","fxcristal"))&(q[:,2]>.4); cai=np.nonzero(peq)[0]; cai=cai[g.random(len(cai))<(.30 if est==1 else .24)]; vivo=~fora; vivo[cai]=True
        for k in cai:                                        # entulho: a propria pedra vai para o chao, girada
            ang=g.uniform(0,2*np.pi); f=np.linalg.norm(q[k,:2])+1e-6; dr_=q[k,:2]/f; nx_,ny_=(c[k,:2]+dr_*abs(g.normal(.35,.45))+g.normal(0,.30,2)); nx_=min(nx_,x+3.35) ; ny_=max(ny_,y-3.0) if abs(nx_-x)>.75 else max(ny_,y-e+.3); caidos.append((ch[0],k)); m=iv==k; W_=V[m]-c[k]; b=g.uniform(-.9,.9); W_=W_@np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]]); ca,sa=math.cos(ang),math.sin(ang); W_=np.c_[W_[:,0]*ca-W_[:,1]*sa,W_[:,0]*sa+W_[:,1]*ca,W_[:,2]]; ch_=z if max(abs(nx_-x),abs(ny_-y))<2.85 else .05; V[m]=W_+A(nx_,ny_,ch_+.16+abs(g.normal(0,.16 if est==1 else .26)))
        kv=vivo[iv]; mp=np.cumsum(kv)-1; Fs=[]; b0=0
        for Fg,Vg in zip(d["F"],[None]*len(d["F"])):
            for f_ in Fg:
                if len(f_): f_=f_[kv[f_].all(1)]; Fs.append(mp[f_]) if len(f_) else None
        if not kv.any(): del L[ch]; continue
        d.update(V=[V[kv].astype(np.float32)],F=[Fs],t=[t[kv].astype(np.float32)],o=[o[kv].astype(np.float32)],N=[Nn[kv]] if Nn is not None else [],n=int(kv.sum()))
    print("estrago",est,"entulho",len(caidos),flush=True)
RACAS=dict(goblin=goblin,humano=castelo,elfo=elfo,anao=anao)
