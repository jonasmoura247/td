"""torres dos elementos novos (raio, gelo, vento, oleo), porta da mina de cada raca e arvore caindo. blender -b --python recursos.py -- saida [prova]"""
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); _src=open(os.path.join(D,"torres.py"),encoding="utf8").read(); _argv=sys.argv; SAIDA=sys.argv[sys.argv.index("--")+1]
exec(_src[:_src.index('CELULAS=[')])
_c=open(os.path.join(D,"comum.py"),encoding="utf8").read(); exec(_c[_c.index("def arvore("):_c.index("def pinheiro(")]); OCUP=[]
_az=PAL["azul"]; pano=lambda c:(c,)+tuple(_az[1:])
PAL.update(dict(fxraio=("2c54e0 6cb4ff c8f0ff ffffff",(0,1,0,1,0),LISO), fxvento=("7cc8b8 b4ecd8 e4fff4 ffffff",(0,1,0,1,0),LISO), fxgelo=("2c6cc8 5cb0f0 a4e0ff e8fcff",(.35,.8,.3,20,.3),LISO),
 oleo=("08060c 181420 2c2638 4c4460 8c80a8 e8e0f4",(.40,.80,.75,30,.4),LISO), panor=pano("5c3408 a86c10 e4a820 fcdc5c"), panog=pano("1c4480 3478c0 6cb4e8 bce8fc"), panov=pano("1c5c50 349080 68c4a8 b8f0d8"), panok=pano("100c18 282038 443858 685a80")))
COR=dict(raio="panor",gelo="panog",vento="panov",oleo="panok")
def faisca(p,q,k,m="fxraio",r=.03):                          # zigue-zague entre dois pontos
    g=np.random.default_rng(k); X=[p+(q-p)*t+(g.normal(0,.09,3) if 0<t<1 else 0) for t in np.linspace(0,1,5)]; [torno(m,a,b,[(0,r),(1,r)],.8,5) for a,b in zip(X,X[1:])]
def canhaoraio(x,y,z,e,n):                                   # humano: forquilha de cobre com a esfera de raio no meio
    w=Arma(x,y,z,e,"madeira","ouro",.34,.78,.44); w.tubo("ferro",-.62,.62,[(0,.10),(.08,.24),(.8,.20),(1,.16)],.55,0,0,16)
    for k in range(5): w.tubo("bronze",-.46+.22*k,-.36+.22*k,[(0,.22),(.5,.33-.012*k),(1,.22)],.66,0,0,18)
    for l in(-1,1):
        X=[w.P(.55,l*.10),w.P(.78,l*.42),w.P(1.12,l*.48),w.P(1.46,l*.32)]; o=novo(); [torno("ouro",p,q,[(0,r*e),(1,(r-.015)*e)],.62,8,o) for p,q,r in zip(X,X[1:],(.085,.075,.06))]; w.bola("ouro",1.46,l*.32,0,.10,.75); [faisca(X[i],w.P(1.08,0,0),5*i+l+Q*7,r=.022) for i in(1,3)]
    esfera("fxraio",w.P(1.08,0,.02),(.27+.02*Q)*e,.40); esfera("fxraio",w.P(1.08,0,.02)+DR*.22*e,.17*e,.95); torno("bronze",w.P(-.30,0,.24),w.P(-.30,0,.66),[(0,.10*e),(.5,.13*e),(1,.06*e)],.6,10); w.bola("ouro",-.30,0,.76,.15,.7)
    if TIRO: w.clarao(1.10,0,0,.62,"fxraio")
    if n>=2: [w.bola("fxraio",-.30+.16*math.cos(a),.16*math.sin(a),.76+.1*math.sin(a*2),.045,.9) for a in(0,2.1,4.2)]
def canhaogelo(x,y,z,e,n):                                   # elfo: flor de marfim com um cristal de gelo na boca
    w=Arma(x,y,z,e,"marfimc","ouro",.17,.66,.40); w.tubo("marfim",-.66,1.0,[(0,.05),(.08,.24),(.25,.28),(.6,.17),(.85,.20),(1,.30)],(.5,.7),0,0,18); [w.tubo("ouro",a,a+.10,[(0,r),(.5,r+.04),(1,r)],.7,0,0,18) for a,r in((-.40,.25),(.10,.22),(.60,.20))]
    if TIRO: w.clarao(1.05,0,0,.62,"fxgelo")
    else: w.tubo("fxgelo",.80,1.75,[(0,.10),(.30,.21),(1,.005)],(.45,.8+.25*Q),0,0,6)
    for k in range(6): a=k*math.pi/3+.3; c,s=math.cos(a),math.sin(a); L=.42+.16*(k%2); torno("fxgelo",w.P(.92,.16*c,.16*s),w.P(.92+L,.52*c,.52*s),[(0,.07*e),(.35,.095*e),(1,.005)],(.4,.85),6)
    for k in range(3): torno("fxgelo",w.P(-.42+.30*k,0,.20),w.P(-.52+.30*k,0,.52+.10*(k==1)),[(0,.05*e),(.35,.075*e),(1,.005)],(.4,.85),6)
def canhaovento(x,y,z,e,n):                                  # elfo: corneta com helice de folhas e o ar girando na boca
    w=Arma(x,y,z,e,"marfimc","ouro",.17,.66,.40); w.tubo("marfim",-.70,1.05,[(0,.09),(.15,.13),(.5,.16),(.78,.26),(.93,.42),(1,.50)],(.5,.72),0,0,22); w.tubo("ouro",.99,1.08,[(0,.50),(.5,.535),(1,.50)],.72,0,0,22); w.tubo("escuro",1.07,1.085,[(0,.44),(1,.44)],.35,0,0,20); w.tubo("ouro",-.02,.08,[(0,.18),(.5,.22),(1,.18)],.7,0,0,18)
    for k in range(6):
        a=k*math.pi/3+Q*.35; c,s=math.cos(a),math.sin(a); c2,s2=math.cos(a+.55),math.sin(a+.55); b=-.42; V=[w.P(b,.10*c,.10*s),w.P(b+.10,.40*c,.40*s),w.P(b+.04,.66*c2,.66*s2),w.P(b-.10,.40*c2,.40*s2)]; add("folhat",V+[v+w.d*.03 for v in V],[np.array([[0,1,2,3],[7,6,5,4],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]])],.45+.12*(k%2))
    w.bola("ouro",-.50,0,0,.14,.7)
    if TIRO: [torno("fxvento",w.P(1.1,.34*math.cos(a),.34*math.sin(a)),w.P(1.95,.20*math.cos(a+.5),.20*math.sin(a+.5)),[(0,.05*e),(.5,.07*e),(1,.005)],.85,6) for a in np.arange(7)*2*math.pi/7]
    for j,(L,r0) in enumerate(((1.20,.40),(1.45,.30),(1.68,.19))):
        o=novo(); X=[w.P(L+.16*t,r0*math.cos(t*4.6+j*2.1+Q),r0*math.sin(t*4.6+j*2.1+Q)) for t in np.linspace(0,1,11)]; [torno("fxvento",p,q,[(0,.045*e*(1-abs(2*i/10-1))+.012),(1,.045*e*(1-abs(2*(i+1)/10-1))+.012)],.75,6,o) for i,(p,q) in enumerate(zip(X,X[1:]))]
def canhaooleo(x,y,z,e,n):                                   # anao: caldeirao de bronze com barril em cima, pingando oleo
    w=Arma(x,y,z,e,"basaltoc","ouro",.30,.62,.54); L=.98; cano(w,"bronze","ferro",L,.40,0,0,"oleo",(.22,.55,.90)); w.tubo("madeira",-.72,.06,[(0,.24),(.5,.31),(1,.24)],.5,0,.60,16); [w.tubo("ferro",a,a+.08,[(0,.28),(.5,.31),(1,.28)],.6,0,.60,16) for a in(-.62,-.12)]; w.tubo("oleo",.05,.08,[(0,.19),(1,.17)],.6,0,.60,14); torno("bronze",w.P(.02,0,.44),w.P(.22,0,.20),[(0,.08*e),(1,.08*e)],.55,8)
    if TIRO: [w.bola("oleo",L+.10+.55*k,.13*math.sin(k*9),.12*math.cos(k*7),.24-.15*k,.6) for k in np.linspace(0,1,7)]
    for b,q in((-.16,.30+.10*Q),(.06,.52-.12*Q),(.20,.22+.08*Q)): p=w.P(L,b,-.30); esfera("oleo",p-UP*q*.5*e,(.05*e,.05*e,q*.5*e),.6); esfera("oleo",p-UP*q*e,(.075*e,.075*e,.10*e),.7)
    w.bola("oleo",L-.02,0,-.06,.30,.5)
NOVAS=dict(raio=("humano",canhaoraio),gelo=("elfo",canhaogelo),vento=("elfo",canhaovento),oleo=("anao",canhaooleo))
def torrenova(t,n,x,y,z):
    r,f=NOVAS[t]; TROCA.clear(); TROCA["azul"]=COR[t]; globals()["rng"]=np.random.default_rng(100+n); topo=CORPO[r](x,y,z,n); TROCA.clear(); f(x,y,topo,.92+.02*n,n)
# ---------------- mina: porta escorada num monte de pedra, trilho e carrinho com minerio
def pepita(p,r,s): rocha(p,(r,r,r*.8),"ouro",0,None,7,s)
def carrinho(c,f,u,cheio=1,m="ferro"):
    R=np.stack([f,u,UP],-1); blocos("madeira",[c+UP*.34],(.62,.46,.34),.5,R=R,b=.04); [blocos(m,[c+UP*(.34+h)],(.66,.50,.06),.62,R=R,b=.02) for h in(-.14,.15)]
    for a in(-1,1):
        for l in(-1,1): q=c+f*a*.2+u*l*.24+UP*.11; torno(m,q-u*.03,q+u*.03,[(0,.11),(1,.11)],.5,12)
    if cheio: [pepita(c+f*a+u*b+UP*(.55+h),r,k) for k,(a,b,h,r) in enumerate(((-.16,-.08,0,.15),(.14,.08,.02,.16),(0,-.02,.10,.14),(.18,-.12,0,.11),(-.12,.13,.02,.12)))]
def mina(x,y,z,raca):
    f,u=eixos(FR/2); c=A(x,y,z); globals()["rng"]=np.random.default_rng(31); R=np.stack([f,u,UP],-1); pedra="basalto" if raca=="anao" else "rocha"
    for a,b,h,r in((-1.05,0,.95,1.05),(-.75,-.95,.60,.78),(-.75,.95,.60,.78),(-.45,-1.30,.28,.50),(-.45,1.32,.26,.50),(-1.5,-.7,.55,.85),(-1.5,.7,.55,.85),(-.55,0,1.72,.50),(-.62,-.52,1.52,.46),(-.62,.54,1.50,.46)): rocha(c+f*a+u*b+UP*h,(r,r,r*1.05),pedra,.55 if raca!="anao" else .2)
    for a,b,r in((.05,-1.02,.24),(.15,1.05,.22),(.32,-1.22,.15),(.05,1.42,.17)): rocha(c+f*a+u*b+UP*r*.4,(r,r,r*.8),pedra,.4)
    blocos("escuro",[c-f*.22+UP*.62],(.62,.98,1.30),.12,R=R,b=.02)                         # a boca
    [blocos("escuro",[c+f*(.10-.02*i)+UP*(.62)],(.02,.86-.20*i,1.18-.18*i),.30-.09*i,R=R,b=.005) for i in range(3)]
    if raca in("goblin","humano"):
        T=lambda p,q,r=.11:(tora(p,q,r,0) if raca=="goblin" else torno("madeira",p,q,[(0,r),(1,r)],.52,4,None,False,math.pi/4))
        for a in(.16,-.05): [T(c+f*a+u*l*.56,c+f*a+u*l*.50+UP*1.32,.12) for l in(-1,1)]; T(c+f*a-u*.80+UP*1.36,c+f*a+u*.80+UP*1.36,.13)
        [T(c+f*.18+u*l*.54+UP*.92,c+f*.18+u*l*.18+UP*1.30,.06) for l in(-1,1)]
        if raca=="goblin": caveira(c+f*.34+UP*1.44,FR/2,.42,True); [presa(c+f*.22+u*l*.74+UP*1.34,FR/2+l*.7,.7,.9) for l in(-1,1)]; [amarra(c+f*.16+u*(l*.53-.13)+UP*1.30,c+f*.16+u*(l*.53+.13)+UP*1.42,.05) for l in(-1,1)]
        else: [blocos("ferro",[c+f*.27+u*l*.53+UP*1.36],(.05,.22,.24),.6,R=R,b=.02) for l in(-1,1)]; blocos("madeira",[c+f*.30+UP*1.62],(.06,.70,.26),.62,R=R,b=.02); pepita(c+f*.36+UP*1.62,.10,3); estandarte(*(c+f*.26+u*.92+UP*1.40),FR/2,.30,.62)
    elif raca=="elfo":
        o=novo()
        for a,r in((.14,.13),(-.02,.10)):
            X=[c+f*a+u*s*q+UP*h for s,q,h in((-1,.62,0),(-1,.62,.70),(-1,.50,1.12),(-1,.24,1.42),(1,0,1.60),(1,.24,1.42),(1,.50,1.12),(1,.62,.70),(1,.62,0))]; [torno("marfim",p,q,[(0,r),(1,r)],.62,10,o) for p,q in zip(X,X[1:])]; [esfera("marfim",p,r,.62,o) for p in X[1:-1]]
        torno("ouro",c+f*.14+UP*1.60,c+f*.14+UP*1.98,[(0,.10),(.4,.13),(1,.01)],.7,8); [anel("ouro",*(c+f*.14+u*l*.62+UP*.10)[:2],z+.12,.15,.09) for l in(-1,1)]; [cristal(*(c+f*.30+u*l*.92),1.1) for l in(-1,1)]; hera(*(c+f*.22-u*.50+UP*.9),FR/2,.3,.8,34)
    else:
        for l in(-1,1): blocos("basaltoc",[c+f*.10+u*l*.64+UP*(.20+.36*i) for i in range(4)],(.34,.32,.34),(.5,.58,.5,.6),R=R,b=.05); blocos("fxlava",[c+f*.28+u*l*.64+UP*.74],(.03,.10,.34),.7,R=R,b=.01)
        blocos("basaltoc",[c+f*.10+UP*1.58],(.42,1.72,.34),.62,R=R,b=.06); blocos("ouro",[c+f*.32+UP*1.58],(.05,1.36,.10),.7,R=R,b=.02); [runa(c+f*.33+u*l*.64+UP*.50,FR/2,.01,0) for l in()]; piramide(x+f[0]*.0,y+f[1]*.0,z+1.72,.62,.46,3)
    m="ouro" if raca=="elfo" else "ferro"
    blocos("madeira" if raca!="elfo" else "marfimc",[c+f*(.30+.27*i)+UP*.03 for i in range(6)],(.13,.74,.06),.45,R=R,b=.02); [blocos(m,[c+f*.92+u*l*.22+UP*.09],(1.70,.05,.07),.62,R=R,b=.01) for l in(-1,1)]
    carrinho(c+f*1.28+UP*.06,f,u,1,m); [pepita(c+f*.45+u*b+UP*.06,r,k+9) for k,(b,r) in enumerate(((-.84,.13),(-.66,.09),(.86,.12)))]
    q=c+f*.34+u*.72+UP*1.08; blocos(m,[q+UP*.16],(.18,.18,.05),.6,0,.02); blocos("fxjanela",[q],(.13,.13,.20),.75,0,.02); blocos(m,[q-UP*.13],(.17,.17,.05),.5,0,.02)
# ---------------- arvore: a mesma do mapa, tombando para a direita da tela; sobra o toco e ficam as toras
_add=kit.add; GIRO=[None]
def add(mat,V,F,tom,oid=None,N=None,suave=False):
    if GIRO[0] is not None: M,b=GIRO[0]; V=(np.asarray(V,float).reshape(-1,3)-b)@M.T+b; N=None if N is None else np.asarray(N,float)@M.T
    _add(mat,V,F,tom,oid,N,suave)
kit.add=add
def toco(x,y,z,e=1.):
    torno("tronco",(x,y,z-.05),(x,y,z+.26*e),[(0,.30*e),(.3,.21*e),(1,.18*e)],.5,10); torno("trigo",(x,y,z+.26*e),(x,y,z+.275*e),[(0,.165*e),(1,.15*e)],.7,10)
    for k in range(5): a=k*1.256; torno("tronco",(x+.06*math.cos(a),y+.06*math.sin(a),z+.2*e),(x+.50*e*math.cos(a),y+.50*e*math.sin(a),z-.04),[(0,.10*e),(.6,.06*e),(1,.015)],.5,6)
def caindo(x,y,z,graus,e=1.):
    globals()["rng"]=kit.rng=np.random.default_rng(5); d=A(1,1,0)/2**.5; a=math.radians(graus); k=np.cross(UP,d); K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); toco(x,y,z,e) if graus else None
    GIRO[0]=(np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K,A(x,y,z+.24*e)+d*.12*(graus>0)); arvore(x,y,e,"folha",z); GIRO[0]=None
def lenha(x,y,z):
    d=A(1,0,0); v=A(0,1,0)
    for l,h in((-.28,.14),(.02,.14),(.32,.14),(-.13,.40),(.17,.40),(.02,.66)): p=A(x,y,z+h)+v*l; o=novo(); torno("tronco",p-d*.55,p+d*.55,[(0,.155),(1,.145)],.5,11,o); [torno("trigo",p+d*k,p+d*(k+.012),[(0,.12),(1,.115)],.74,11) for k in(-.56,.55)]; torno("madeira",p+d*.563,p+d*.57,[(0,.05),(1,.05)],.5,9)
def lugar(X,Y,k): x,y=mundo(X,Y); return A(x,y,0)+DR*(14*(k%4)-20)
def do_mundo(m):
    """cores e plantas do mundo m; devolve a arvore que se corta nele"""
    g=globals(); g.update(ALT=lambda x,y:(CHAO[0],),drio=lambda x,y:99.,pos=lambda X_,Y_:mundo(X_,Y_),MUNDO=m,Z0=0); exec(_c[_c.index("def pinheiro("):_c.index("def moita(")],g); g["moita"]=None
    if m=="gelo":
        q=open(os.path.join(D,"..","gelo","gelo.py"),encoding="utf8").read(); i=q.index("PAL.update("); n=0
        for f in range(i+10,len(q)):
            n+=(q[f]=="(")-(q[f]==")")
            if n==0: break
        l=q.index("PED=(") ; exec(q[l:q.index("\n",l)],g); exec(q[i:f+1],g); return lambda x,y,e:g["pinheiro"](x,y,e*.86,CHAO[0])
    if m=="natural": return lambda x,y,e:arvore(x,y,e,"folha",CHAO[0])
    exec(open(os.path.join(D,"mundos.py"),encoding="utf8").read(),g)
    return dict(magma=lambda x,y,e:g["seca"](x,y,e*1.1,"tronco","folha3"),deserto=lambda x,y,e:g["palmeira"](x,y,e),sombria=lambda x,y,e:g["_arv"](x,y,e,"folha3",CHAO[0]))[m]
CHAO=[0]; ANGULOS=(0,3,7,14,25,40,58,75,88,85)
if __name__=="__main__" and "torres" in _argv:               # recursos.py -- saida torres corpo | torres estagio parte corpo_pe.json: mesmas celulas do torres.py, para o cola.py
    PE={}; q=_argv[_argv.index("torres")+1:]
    if q[0]=="corpo":
        for n in range(4):
            for c,(t,(r,_)) in enumerate(NOVAS.items()):
                X,Y,k=90+c*180,285+n*330,(c+2*n)%4; x,y=mundo(X,Y); x,y,z=A(x,y,0)+DR*(14*k-20); TROCA.clear(); TROCA["azul"]=COR[t]; globals()["rng"]=np.random.default_rng(100+n); topo=CORPO[r](x,y,z,n); TROCA.clear(); PE[f"torre_{r}_{t}_{n}"]=[X,Y,topo-z,k]
    else:
        n,parte=int(q[0]),int(q[1]); ALT=json.load(open(q[2])); C=[(t,d,i) for t in NOVAS for d in range(16) for i in range(3)]
        for c,(t,d,i) in enumerate(C[parte*54:parte*54+54]):
            X,Y=120+c%9*240,165+c//9*210; k=(c+2*(c//9))%4; r,f=NOVAS[t]; h=ALT[f"torre_{r}_{t}_{n}"][2]*58.89; x,y=mundo(X,Y); x,y,z=A(x,y,0)+DR*(14*k-20)
            MIRA=d*math.pi/8; Q=i; TIRO=i==2; f(x,y,z+(h-round(h))/58.89,.92+.02*n,n); PE[f"{r}_{t}_{n}_d{d:02d}_q{i}"]=[X,Y,k]
    json.dump(PE,open(SAIDA+"_pe.json","w")); monta(); foto(SAIDA,3)
elif __name__=="__main__" and "pecas" in _argv:                # recursos.py -- saida pecas mundo: celulas de 340x300, pe em (120,235); a mina ocupa duas
    M=_argv[_argv.index("pecas")+1]; planta=do_mundo(M); PE={}
    def cel(i,j,nome,dx=120,k=0): X,Y=20+340*i+dx,300*j+235; x,y=mundo(X,Y); z=A(x,y,0)+DR*(14*k-20); PE[nome]=[X,Y]; return z
    for i,gr in enumerate(ANGULOS):
        x,y,z=cel(i%6,i//6,f"arvore_{i}",k=i%2); CHAO[0]=z; e=1.; globals()["rng"]=kit.rng=np.random.default_rng(5); d=A(1,1,0)/2**.5; a=math.radians(gr); k=np.cross(UP,d); K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]])
        if gr or M in("deserto","gelo"): toco(x,y,z,e)   # estas nao tem raiz propria
        GIRO[0]=(np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K,A(x,y,z+.24*e)+d*.12*(gr>0)); planta(x,y,e); GIRO[0]=None
    if M=="natural":                                         # simbolo do elfo extrator na barra: a pedra que ele carrega
        PAL["cristalv"]=("0c3c2c 14704c 28a868 5cd88c b0f4b8 ecffe4",(.34,1,.30,22,.30),LISO); q=cel(5,2,"pedra"); rocha(q+UP*.22,(.40,.36,.30),"rocha",.35,None,9,4)
        for k,(dx,dy,h,r) in enumerate(((0,0,.62,.12),(-.17,.05,.42,.09),(.16,-.08,.46,.095),(.05,.17,.34,.075),(-.08,-.18,.30,.07))): b=q+A(dx,dy,.36); torno("cristalv",b,b+A(dx*.9,dy*.9,h),[(0,r*.8),(.12,r),(.66,r*.9),(1,.01)],(.42,.80),6,None,False,k*.4)
    toco(*cel(4,1,"toco")); lenha(*cel(5,1,"lenha"))
    for i,r in enumerate(RACA): TROCA.clear(); TROCA.update(telha="bronze"); mina(*cel(1.5*i,3,"mina_"+r,170,i%2),r)
    json.dump(PE,open(SAIDA+"_pe.json","w")); monta(); foto(SAIDA,3)
elif __name__=="__main__":
    for i,t in enumerate(NOVAS): [torrenova(t,n,*lugar(130+i*500+j*240,330,i*2+j)) for j,n in enumerate((0,3))]
    for i,r in enumerate(RACA): TROCA.clear(); TROCA.update(telha="bronze"); mina(*lugar(280+i*530,720,i),r)
    TROCA.clear()
    for i,g in enumerate((0,6,20,45,72,87)): caindo(*lugar(130+i*300+(40 if i>3 else 0),1180,i),g)
    toco(*lugar(1960,1180,2)); lenha(*lugar(2075,1200,2))
    monta(); foto(SAIDA,3)
