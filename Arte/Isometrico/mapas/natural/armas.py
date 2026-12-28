"""armas do topo das torres: balestras e canhoes que giram para o alvo. MIRA = azimute, Q = quadro, TIRO = disparo"""
def esfera(m,c,r,tom=.55,oid=None):
    V,F=bola(18,12); add(m,V*np.asarray(r)+A(*c),[F],tom+.16*V[:,2],oid,None,True)
def anel(m,x,y,z,r,h=.12,n=22,tom=.6): torno(m,(x,y,z),(x,y,z+h),[(0,r),(.5,r+.045),(1,r)],tom,n)
def chamaD(p,D,e,k=0):                                       # labareda saindo na direcao D
    e*=1+.13*math.sin(Q*2.3+k*2.1); w=A(math.sin(Q*2+k),math.cos(Q*2+k),0)*.05*e; torno("fxfogo",p,p+D*.44*e+w,[(0,.08*e),(.22,.13*e),(.6,.075*e),(1,.005)],(.62,.30),8); torno("fxfogo",p+UP*.02,p+D*.27*e+w,[(0,.05*e),(.3,.085*e),(1,.005)],(1.3,.95),7)
class Arma:
    """mesa giratoria + garfo; ponto (a,b,h) = a para a boca, b para o lado, h para cima"""
    def __init__(s,x,y,z,e,mad,met,inc,alt=.62,larg=.40):
        f,u=eixos(MIRA); s.e=e; s.d=f*math.cos(inc)+UP*math.sin(inc); s.n=UP*math.cos(inc)-f*math.sin(inc); s.u=u; s.c=A(x,y,z+alt*e); s.R=np.stack([s.d,u,s.n],-1)
        torno(mad,(x,y,z),(x,y,z+.17*e),[(0,.60*e),(.75,.60*e),(1,.53*e)],(.4,.6),20); anel(met,x,y,z+.03*e,.59*e,.07*e,20,.66)
        for k in range(8): g,_=eixos(MIRA+(k+.5)*math.pi/4); esfera(met,A(x,y,z+.165*e)+g*.45*e,.055*e,.75)
        for l in(-1,1):
            for t,q in((.42,.0),(.30,.55)): blocos(mad,[A(x,y,z+(.10+(alt-.02)*(.28+.5*q))*e)+u*l*larg*e],((t+.16)*e,.13*e,.60*alt*e),.5,MIRA,.05)
            torno(met,s.P(0,l*(larg-.10)),s.P(0,l*(larg+.11)),[(0,.14*e),(.8,.14*e),(1,.09*e)],.72,12)
    def P(s,a,b=0,h=0): return s.c+(s.d*a+s.u*b+s.n*h)*s.e
    def tubo(s,m,a0,a1,perfil,tom=.55,b=0,h=0,n=16): torno(m,s.P(a0,b,h),s.P(a1,b,h),[(t,r*s.e) for t,r in perfil],tom,n)
    def bloco(s,m,a,b,h,tam,tom=.55,q=.04): blocos(m,[s.P(a,b,h)],A(*tam)*s.e,tom,R=s.R,b=q*s.e)
    def bola(s,m,a,b,h,r,tom=.6): esfera(m,s.P(a,b,h),r*s.e,tom)
    def clarao(s,a,b=0,h=0,k=.65,m="fxfogo"):                  # estrela de fogo na boca do cano
        p=s.P(a,b,h); torno(m,p,p+s.d*.95*k*s.e,[(0,.14*k*s.e),(.28,.25*k*s.e),(.65,.12*k*s.e),(1,.005)],(1.1,.35),10); esfera(m,p+s.d*.12*k*s.e,.24*k*s.e,1.1)
        for i in range(6): a_=i*math.pi/3+.3; D=s.d*.42+(s.u*math.cos(a_)+s.n*math.sin(a_)); torno(m,p,p+D*.46*k*s.e,[(0,.10*k*s.e),(.4,.075*k*s.e),(1,.004)],(.9,.3),7)
def cano(w,corpo,cinta,L=1.25,r=.33,b=0,h=0,boca="escuro",cintas=(.18,.52,.88)):
    w.tubo(corpo,-.62,L,[(0,.10*r),(.03,.62*r),(.10,r),(.32,.98*r),(.70,.78*r),(.86,.82*r),(.90,1.10*r),(1,1.10*r)],(.45,.62),b,h,18); w.bola(cinta,-.70,b,h,.30*r,.7)
    for t in cintas: a=-.62+(L+.62)*t; k=1.06 if t<.4 else .92 if t<.8 else 1.16; w.tubo(cinta,a-.055,a+.055,[(0,k*r),(.5,(k+.08)*r),(1,k*r)],.68,b,h,18)
    w.tubo("escuro",L-.02,L+.012,[(0,.84*r),(1,.84*r)],.3,b,h,16)
    if boca!="escuro": w.tubo(boca,L-.01,L+.03,[(0,.66*r),(1,.55*r)],(.3,.9),b,h,14)
def dardo(w,b=0,h=.17,ponta="ferro",pena="pano",e=1.):
    w.tubo("madeira",-.50,1.12,[(0,.05*e),(1,.05*e)],.75,b,h,8); w.tubo(ponta,1.06,1.56,[(0,.05*e),(.16,.17*e),(.24,.17*e),(1,.005)],(.6,.95),b,h,6)
    for l in(-1,1): w.bloco(pena,-.36,b+l*.08*e,h+.03,(.30,.13*e,.03),.65,.01)
    w.bloco(pena,-.36,b,h+.10*e,(.30,.03,.13*e),.7,.01)
def balestra(x,y,z,e,raca,n):
    mad,met,arco,cor,pena,ponta={"goblin":("tora","ferro","osso","corda","pano","osso"),"humano":("madeira","ferro","ferro","corda","azul","ferro"),"elfo":("marfim","ouro","folhat","ouro","folhat","fxcristal")}[raca]
    w=Arma(x,y,z,e,mad if raca!="elfo" else "marfimc",met,.10); w.bloco(mad,.02,0,0,(1.95,.30,.24),.52); [w.bloco(met,.05,l*.12,.14,(1.75,.05,.07),.66,.01) for l in(-1,1)]; w.bloco(met,.74,0,0,(.30,.56,.38),.6); w.bloco(met,-.82,0,0,(.20,.36,.30),.55)
    for l in(-1,1):
        rec=.34 if raca=="elfo" else .10 if raca=="humano" else 0; T=np.linspace(0,1,9); o=novo(); X=[w.P(.80+.10*math.sin(3.1*t)-.62*t**1.7+rec*max(0,t-.70)*3,l*(.20+.88*t),.03+.10*t) for t in T]
        for i,(p,q) in enumerate(zip(X,X[1:])): torno(met if i in(0,4) else arco,p,q,[(0,.155*e*(1-.07*i)),(1,.155*e*(1-.07*(i+1)))],.52+.02*i,9,o)
        esfera(met,X[-1],.10*e,.72); torno(cor,X[-1],w.P(.36 if TIRO else -.52,0,.17),[(0,.028*e),(1,.028*e)],.85,6)
        if raca=="humano": w.bloco("ferro",.62,l*.36,.20,(.07,.34,.46),.62); w.bloco("ouro",.665,l*.36,.20,(.03,.14,.22),.7,.01)
        if raca=="goblin": torno("osso",w.P(.85,l*.22,.05),w.P(1.22,l*.34,.20),[(0,.09*e),(1,.005)],.65,7)
        esfera(met,w.P(-.72,l*.38,.0),.07*e,.7)
    torno(met,w.P(-.72,-.36),w.P(-.72,.36),[(0,.055*e),(1,.055*e)],.6,8); w.tubo(mad,-.84,-.60,[(0,.20),(1,.20)],.5,0,.02,14)
    if not TIRO: [dardo(w,b,.20,ponta,pena,1.15) for b in((0,) if n<2 else(-.11,.11))]
def canhaoduplo(x,y,z,e,n):                                  # anao, fisico: canos de bronze com bala de ferro
    w=Arma(x,y,z,e,"basaltoc","ouro",.14,.62,.56); B=(-.23,.23)
    for i,b in enumerate(B): cano(w,"bronze","ouro",1.15,.25,b,.02)
    w.bloco("ferro",-.05,0,.02,(.34,.86,.16),.55); w.bloco("ouro",-.05,0,.12,(.22,.26,.10),.7)
    if n>=2: cano(w,"bronze","ouro",1.05,.21,0,.40)
    if TIRO: [w.clarao(1.18,b,.02,.5) for b in B]
def canhaofogo(x,y,z,e,raca,n):
    if raca=="goblin":
        w=Arma(x,y,z,e,"tora","ferro",.20,.64,.46); cano(w,"ferro","corda",1.10,.36,0,0,"fxlava",(.20,.50)); L=1.10
        for k in range(8): a=k*math.pi/4+.2; b,h=.36*math.cos(a),.36*math.sin(a); torno("osso",w.P(1.00,b,h),w.P(1.38,b*1.30,h*1.30),[(0,.085*e),(1,.005)],.65,7)
        w.bloco("tora",-.40,0,.40,(.52,.34,.30),.5); w.tubo("fxlava",-.62,-.18,[(0,.07),(1,.07)],.6,0,.56,8)
    elif raca=="humano":
        w=Arma(x,y,z,e,"madeira","ouro",.17,.64,.44); L=1.30; cano(w,"ferro","ouro",L,.33,0,0,"fxlava")
        for l in(-1,1): torno("madeira",w.P(-.05,l*.44,-.18),w.P(-.05,l*.58,-.18),[(0,.34*e),(1,.34*e)],.5,16); torno("ouro",w.P(-.05,l*.56,-.18),w.P(-.05,l*.62,-.18),[(0,.12*e),(1,.09*e)],.7,10)
        w.bloco("ferro",.42,0,.02,(.10,.86,.60),.6) if n>=2 else None
    elif raca=="elfo":
        w=Arma(x,y,z,e,"marfimc","ouro",.17,.66,.40); L=1.25; w.tubo("marfim",-.66,1.10,[(0,.05),(.08,.24),(.25,.28),(.6,.17),(.85,.20),(1,.30)],(.5,.7),0,0,18); [w.tubo("ouro",a,a+.10,[(0,r),(.5,r+.04),(1,r)],.7,0,0,18) for a,r in((-.40,.25),(.10,.24),(.60,.20))]
        for k in range(5): a=k*2*math.pi/5+.94; c_,s_=math.cos(a),math.sin(a); o=novo(); X=[w.P(1.0+.5*t,(.27+.16*math.sin(t*3.1))*c_*(1-.35*t*t),(.27+.16*math.sin(t*3.1))*s_*(1-.35*t*t)) for t in(0,.35,.7,1)]; [torno("ouro",p,q,[(0,r0*e),(1,r1*e)],.62+.08*i,8,o) for i,(p,q,r0,r1) in enumerate(zip(X,X[1:],(.075,.075,.055),(.075,.055,.008)))]
        w.bola("fxlava",1.24,0,0,.20+.02*Q,.8); w.tubo("fxcristal",-.55,-.05,[(0,.01),(.5,.09),(1,.01)],.7,0,.30,6)
    else:
        w=Arma(x,y,z,e,"basaltoc","ouro",.42,.60,.54); L=.92; cano(w,"bronze","ouro",L,.46,0,0,"fxlava",(.22,.55,.90))
        for k in range(6): a=k*math.pi/3; w.tubo("fxlava",.02,.34,[(0,.03),(.5,.055),(1,.03)],.7,.40*math.cos(a),.40*math.sin(a),6)
    if TIRO: w.clarao(L+.05,0,0,.52)
    elif raca!="elfo": [chamaD(w.P(L-.02,q,0),w.d*.8+UP*.6,k*e,k) for q,k in((0,1.0),(.10,.65))]
def canhaoveneno(x,y,z,e,raca,n):
    B=(0,); V="fxveneno"
    if raca=="goblin":
        w=Arma(x,y,z,e,"tora","ferro",.40,.62,.50); L=.95; cano(w,"ferro","osso",L,.42,0,0,V,(.24,.60,.90)); w.tubo("tora",-.72,-.16,[(0,.20),(.5,.25),(1,.20)],.5,0,.56,14); [w.tubo("ferro",a,a+.06,[(0,.24),(1,.24)],.6,0,.56,14) for a in(-.62,-.32)]; w.tubo(V,-.17,-.14,[(0,.16),(1,.14)],.6,0,.56,12); G=[(L,-.10),(L,.18)]
    elif raca=="humano":
        w=Arma(x,y,z,e,"madeira","ouro",.17,.64,.44); L=1.28; cano(w,"ferro","ouro",L,.27,0,0,V,(.30,.62,.90)); w.bola("liquido",-.22,0,.44,.34,.55); torno("ouro",w.P(-.22,0,.16),w.P(-.22,0,.26),[(0,.22*e),(1,.18*e)],.7,14); torno("rolha",w.P(-.22,0,.74),w.P(-.22,0,.90),[(0,.11*e),(1,.14*e)],.6,10); torno("ouro",w.P(-.22,0,.68),w.P(-.22,0,.76),[(0,.15*e),(1,.15*e)],.7,12); [w.bola(V,-.10+.05*k,.14*(k-1),.40+.10*((k+Q)%3),.06,.7) for k in range(3)]; G=[(L,0)]
    elif raca=="elfo":
        w=Arma(x,y,z,e,"marfimc","ouro",.17,.66,.40); L=1.25; w.tubo("folhat",-.66,1.10,[(0,.05),(.08,.24),(.25,.28),(.6,.17),(.85,.20),(1,.30)],(.45,.7),0,0,18); [w.tubo("ouro",a,a+.10,[(0,r),(.5,r+.04),(1,r)],.7,0,0,18) for a,r in((-.40,.25),(.10,.24),(.60,.20))]
        for k in range(5): a=k*2*math.pi/5+.94; c_,s_=math.cos(a),math.sin(a); o=novo(); X=[w.P(1.0+.5*t,(.27+.16*math.sin(t*3.1))*c_*(1-.35*t*t),(.27+.16*math.sin(t*3.1))*s_*(1-.35*t*t)) for t in(0,.35,.7,1)]; [torno("ouro",p,q,[(0,r0*e),(1,r1*e)],.62+.08*i,8,o) for i,(p,q,r0,r1) in enumerate(zip(X,X[1:],(.075,.075,.055),(.075,.055,.008)))]
        w.bola("liquido",1.24,0,0,.22,.66); [w.bola("liquido",-.30+.28*k,0,.33,.12,.6) for k in range(3)]; G=[(L,0)]
    else:
        w=Arma(x,y,z,e,"basaltoc","ouro",.17,.62,.52); L=1.10; B=(-.20,.20); [cano(w,"bronze","ouro",L,.20,b,0,V,(.45,.88)) for b in B]; w.bola("bronze",-.42,0,.14,.40,.55); w.tubo("ouro",-.47,-.37,[(0,.40),(.5,.44),(1,.40)],.7,0,.14,18); [torno("liquido",w.P(-.10,l*.40,.10),w.P(-.10,l*.40,.52),[(0,.13*e),(.8,.13*e),(1,.07*e)],(.5,.75),12) for l in(-1,1)]; [torno("ouro",w.P(-.10,l*.40,.06),w.P(-.10,l*.40,.14),[(0,.16*e),(1,.16*e)],.7,12) for l in(-1,1)]; G=[(L,b) for b in B]
    for a,b in G:                                             # pinga da boca
        esfera("liquido",w.P(a-.02,b,-.20)-UP*(.04+.07*Q)*e,(.055*e,.055*e,.11*e),.7)
    if TIRO:
        g=np.random.default_rng(4)
        for b in B: w.bola(V,L+.12,b,0,.24 if len(B)==1 else .17,.75); [w.bola(V,L+.2+.6*t,b+g.uniform(-.2,.2),g.uniform(-.18,.22),.13-.08*t,.65) for t in np.linspace(0,1,8)]
def arma(raca,tipo,x,y,z,n):
    e=.92+.02*n
    if tipo=="besta": canhaoduplo(x,y,z,e,n) if raca=="anao" else balestra(x,y,z,e,raca,n)
    else: (canhaofogo if tipo=="fogo" else canhaoveneno)(x,y,z,e,raca,n)
