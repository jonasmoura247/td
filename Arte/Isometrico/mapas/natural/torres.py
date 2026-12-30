"""torres das 4 racas: 3 tipos (besta, fogo, veneno) x 4 estagios (basica + 3 melhorias), todas num render so. blender -b --python torres.py -- saida [corpo | arma estagio parte]
corpo = torres sem a arma; arma = so as armas: todas miram em 16 direcoes (cola.py encaixa no corpo)"""
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); ARG=sys.argv[sys.argv.index("--")+1:]
import kit; MODO=ARG[1] if len(ARG)>1 else ""; kit.W,kit.H=2160,(1260 if MODO=="arma" else 1360)   # torres: 12 colunas de 180 x 4 linhas de 330; armas: 9 x 6 de 240x210
src=lambda n:open(os.path.join(D,n),encoding="utf8").read()
nt=src("natural.py"); exec(nt[:nt.index("# ---------------- tracado")]); cm=src("comum.py"); exec(cm[cm.index("def tocha("):cm.index("def pilar(")]); exec(src("castelo.py")); exec(src("racas.py"))
PAL.update(dict(
 fxveneno=("3cae34 86e04a d2fa84 f8ffd8",(0,1,0,1,0),LISO), liquido=("0c3428 145c30 2c8c34 5cbc40 98e45c d8fca0 fbfff0",(.46,.95,.42,26,.34),LISO), rolha=("3c2226 74483a b07c50 e0b47c",(.48,.95,0,1,.1),((9,9,9),.1))))
RACA=("goblin","humano","elfo","anao"); TIPO=("besta","fogo","veneno"); MIRA=-.42; UP=A(0,0,1); Q=0; TIRO=False   # Q = quadro da animacao; TIRO = quadro do disparo
# ---------------- corpos: cada um devolve a altura do piso
def c_goblin(x,y,z,n):
    TROCA.update(ouro="osso",ferro="ferro"); h=1.55+.30*n; r=.74; torno("rocha",(x,y,z),(x,y,z+.2),[(0,r+.10),(1,r)],.4,16)
    for k in range(13): a=k*.483; rocha((x+(r+.16)*math.cos(a),y+(r+.16)*math.sin(a),z+.10),(.21,.21,.20+.05*(k%3)),musgo=.5)
    m=17
    for k in range(m): a=2*math.pi*k/m; f,_=eixos(a); tora(A(x,y,z)+f*(r+.04),A(x,y,z+h)+f*(r-.04),.145,0)
    torno("escuro",(x,y,z),(x,y,z+h),[(0,r-.08),(1,r-.1)],.3,16)
    for t in np.linspace(.32,h-.28,2+(n>1)): anel("corda",x,y,z+t,r+.13,.12)
    m=14
    for k in range(m):                                       # deque de tabuas mais largo que a torre
        w=(k+.5)/m*2-1; l=2*math.sqrt(max(.02,1-w*w))*(r+.30); f,u=eixos(MIRA); c=A(x,y,z+h+.05)+u*w*(r+.30); blocos("tora",[c],(l*rng.uniform(.95,1.06),2*(r+.30)/m-.012,.13),.52+rng.uniform(-.13,.13),MIRA,.025)
    for k in range(5+n): a=MIRA+.95+k*(2*math.pi-1.9)/(4+n); f,_=eixos(a); presa(A(x,y,z+h-.02)+f*(r+.16),a,.62+.08*n,.95)
    caveira(A(x,y,z+h*.46)+eixos(FR/2)[0]*(r+.10),FR/2,.40+.07*n,n>0)
    if n>=1: [escudo(A(x,y,z+h*.62)+eixos(a)[0]*(r+.10),a,.23) for a in(FR-.05,.05)]
    if n>=3: [tocha(*(A(x,y,z+h+.10)+eixos(a)[0]*(r+.18)),1.1) for a in(FR-.25,.25)]
    bandeira(x,y,z,h,r+.08,(FR/2-.62,FR/2+.62) if n<1 else (FR/2-.42,FR/2+.42),n); return z+h+.12
def bandeira(x,y,z,h,r,angs,n):
    for a in angs: f,_=eixos(a); estandarte(*(A(x,y,z+h-.16)+f*(r+.02)),a,.36,.74+.12*n)
def c_humano(x,y,z,n):
    h=1.55+.30*n; r=.77; cilindro(x,y,z,z+.42,r+.13,.21,"muroesc"); cilindro(x,y,z+.42,z+h,r); coroa(x,y,z+h,r+.02); bandeira(x,y,z,h,r,(FR/2-.62,FR/2+.62),n); janela(*(A(x,y,z+.95+.06*n)+eixos(FR/2)[0]*(r-.01)),FR/2,.22,.46)
    if n>=1: anel("ouro",x,y,z+.44,r+.03,.09); anel("ouro",x,y,z+h-.30,r+.03,.08)
    if n>=2:
        for a in(FR-.30,.30): f,_=eixos(a); p=A(x,y,0)+f*(r+.12); cilindro(p[0],p[1],z,z+h-.35,.24,.24); telhado(p[0],p[1],z+h-.36,.34,.62+.10*n)
    if n>=3: [torno("ouro",A(x,y,z+h+.50)+eixos(a)[0]*(r+.04),A(x,y,z+h+.92)+eixos(a)[0]*(r+.04),[(0,.07),(.3,.10),(1,.005)],.65,7) for a in np.arange(5)*2*math.pi/5+.2]
    return z+h+.12
def c_elfo(x,y,z,n):
    TROCA.update(muro="marfim",muroesc="marfim",meiofio="marfimc",telha="folhat",ferro="ouro"); h=1.70+.30*n; r=.60
    cilindro(x,y,z,z+.22,r+.27,.22,"marfim"); torno("marfimc",(x,y,z+.20),(x,y,z+.44),[(0,r+.29),(.3,r+.27),(.6,r+.12),(1,r+.03)],.50,22); cilindro(x,y,z+.38,z+h,r,.34); anel("ouro",x,y,z+.42,r+.03,.09); anel("ouro",x,y,z+h-.46,r+.03,.08)
    torno("marfimc",(x,y,z+h-.38),(x,y,z+h+.12),[(0,r),(.35,r+.08),(.75,r+.30),(1,r+.34)],.60,22); m=13
    for k in range(m):
        a=2*math.pi*k/m; f,u=eixos(a); p=A(x,y,z+h+.08)+f*(r+.27); s=.17; V=[p-u*s,p+u*s,p+u*s*1.15+UP*.18,p+UP*.46+f*.09,p-u*s*1.15+UP*.18,p+f*.08+UP*.17]; add("marfimc" if k%2 or n<1 else "folhat",V,[np.array([[0,1,5],[1,2,5],[2,3,5],[3,4,5],[4,0,5]])],[.5,.5,.6,.85,.6,.72])
        if n>=2: torno("ouro",p+f*.07+UP*.40,p+f*.10+UP*.62,[(0,.05),(.4,.055),(1,.005)],.65,6)
    janela(*(A(x,y,z+h-.92)+eixos(FR/2)[0]*(r-.01)),FR/2,.20,.56); bandeira(x,y,z,h-.30,r,(FR/2-.72,FR/2+.72),n); hera(*(A(x,y,z)+eixos(-1.9)[0]*(r+.1)),-1.9,.5,.9+.2*n,50)
    if n>=1: [cristal(*(A(x,y,z+.12)+eixos(a)[0]*(r+.34)),.8+.12*n) for a in(FR/2-.62,FR/2+.62)]
    if n>=3:
        for a in(FR-.45,.45): f,_=eixos(a); p=A(x,y,0)+f*(r+.24); cilindro(p[0],p[1],z,z+h*.55,.21,.24,"marfim"); telhado(p[0],p[1],z+h*.55,.26,.72,False,CEB,.18,.18)
    return z+h+.12
def c_anao(x,y,z,n):
    TROCA.update(muro="basalto",muroesc="basalto",meiofio="basaltoc",telha="bronze"); h=1.45+.30*n; l=1.32; torrean(x,y,z,l,h,0,luz=False); q=l/2; blocos("meiofio",[x+q,y-q,z+.27],(.36,.36,.54),.5,0,.05); blocos("laje",[x,y,z+h+.12],(.80,.80,.30),.6,0,.05)
    for a in(FR,0.): f,u=eixos(a); s=1 if a==0 else -1; runa(A(x,y,z+h-.52)+f*(q+.05)-u*s*.27,a,1.15+.08*n,int(a==0)); estandarte(*(A(x,y,z+h-.22)+f*(q+.06)+u*s*.25),a,.36,.66+.13*n)
    if n>=1:
        for a in(FR,0.): f,u=eixos(a); blocos("ouro",A(x,y,z+.50)+f*(q+.13)+np.outer(np.linspace(-.6,.6,5),u),(.08,.25,.12),.6,a,.03)
    if n>=2:
        for sx,sy in((-1,-1),(1,-1),(1,1)): m=round(h/.34); blocos("basalto",np.c_[np.full(m,x+sx*q),np.full(m,y+sy*q),z+(np.arange(m)+.5)*h/m],(.33,.33,h/m-.025),.52+rng.uniform(-.1,.1,m),0,.05); piramide(x+sx*q,y+sy*q,z+h+.02,.36,.50,3)
    if n>=3:
        for a in(FR,0.): f,u=eixos(a); [blocos("fxlava",[A(x,y,z+.26)+f*(q+.20)+u*s],(.04,.16,.16),.6,a,.01) for s in(-.35,.35)]
    return z+h+.27
exec(src("armas.py"))
CORPO=dict(goblin=c_goblin,humano=c_humano,elfo=c_elfo,anao=c_anao); DR=A(math.sqrt(.375),-math.sqrt(.375),.5); PE={}
def corpo(i,r,j,t,n,X,Y,c):
    x,y=mundo(X,Y); x,y,z=A(x,y,0)+DR*(14*((c+2*n)%4)-20)     # mesma posicao na tela, longe na profundidade: uma nao faz sombra na outra
    TROCA.clear(); TROCA["azul"]={"besta":"azul","fogo":"panoa","veneno":"panoe"}[t]; globals()["rng"]=np.random.default_rng(100*i+n); topo=CORPO[r](x,y,z,n); TROCA.clear(); return x,y,topo,topo-z
def quadros(t): return 2 if t=="besta" else 3               # o ultimo e o disparo; antes, o repouso
CELULAS=[(r,t,d,q) for r in RACA for t in TIPO for d in range(16) for q in range(quadros(t))]
if MODO=="arma":
    n,parte=int(ARG[2]),int(ARG[3])     # parte -1 = prova: 5 direcoes + disparo de cada arma
    ALT=json.load(open(ARG[4]))
    for c,(r,t,d,q) in enumerate(CELULAS[parte*54:parte*54+54] if parte>=0 else [(r,t,d,q if q<9 else quadros(t)-1) for r in RACA for t in TIPO for d,q in((14,0),(2,0),(6,0),(0,9))]):
        X,Y=120+c%9*240,165+c//9*210; k=(c+2*(c//9))%4; h=ALT[f"torre_{r}_{t}_{n}"][2]*58.89; x,y=mundo(X,Y); x,y,z=A(x,y,0)+DR*(14*k-20)
        MIRA=d*math.pi/8; Q=q; TIRO=q==quadros(t)-1; arma(r,t,x,y,z+(h-round(h))/58.89,n); PE[f"{r}_{t}_{n}_d{d:02d}_q{q}"]=[X,Y,k]
else:
    for n in range(4):
        for i,r in enumerate(RACA):
            for j,t in enumerate(TIPO):
                c=i*3+j; X,Y=90+c*180,285+n*330; x,y,topo,alt=corpo(i,r,j,t,n,X,Y,c); PE[f"torre_{r}_{t}_{n}"]=[X,Y,alt,(c+2*n)%4]
                if MODO!="corpo": arma(r,t,x,y,topo,n)
json.dump(PE,open(ARG[0]+"_pe.json","w")); monta(); foto(ARG[0],3)
