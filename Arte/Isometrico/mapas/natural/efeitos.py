"""tiros, impactos e combinacoes no mesmo 3D pintado das torres. blender -b --python efeitos.py -- saida tiros|impactos|combos
celula impactos/combos: 270x210, pe no chao em (135,165); tiros: 72x72, centro em (36,36), 16 direcoes"""
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); ARG=sys.argv[sys.argv.index("--")+1:]; MODO=ARG[1]
import kit; kit.W,kit.H=2160,(432 if MODO=="tiros" else 1260)
src=lambda n:open(os.path.join(D,n),encoding="utf8").read()
nt=src("natural.py"); exec(nt[:nt.index("# ---------------- tracado")]); exec(src("castelo.py")); exec(src("racas.py")); UP=A(0,0,1); MIRA=0.; Q=0; TIRO=False
FX=(.26,1,0,1,.14)                                           # quase sem luz: a cor vem da temperatura (tom)
PAL.update(dict(fxveneno=("3cae34 86e04a d2fa84 f8ffd8",(0,1,0,1,0),LISO), liquido=("0c3428 145c30 2c8c34 5cbc40 98e45c d8fca0 fbfff0",(.46,.95,.42,26,.34),LISO),
 fxbola=("40384c 5c5064 7c6468 8c4038 c84420 f07020 fca030 ffd050 fff0a0 ffffff",FX,LISO), fxtox=("34424c 4c6458 5c7c50 5c9428 8cbc1c b8e028 dcf448 f4ff90 ffffff",FX,LISO),
 fxanel=("f07020 ffb040 ffe890 ffffff",(0,1,0,1,0),LISO), fxanelv=("6cb41c b4e430 ecff80 ffffff",(0,1,0,1,0),LISO), fxfaisca=("ff9030 ffd860 fffce0",(0,1,0,1,0),LISO), poeira=("6a5648 8c7660 b09a7c d0bc98 ece0c0",(.50,.95,0,1,.1),LISO), queimado=("4a3a3c 64504a 806858 a08468",(.2,.9,0,1,0),((5,5,5),.10))))
exec(src("armas.py")); DR=A(math.sqrt(.375),-math.sqrt(.375),.5); PE={}
VB,FB=bola(20,13)
def bolha(m,c,r,tom,s):                                      # nuvem redonda e irregular; mais quente embaixo e no miolo
    if r<.02: return
    V=VB*(1+.09*ruido(VB,1.5,s,2))[:,None]; add(m,V*r+A(*c),[FB],tom-.16*VB[:,2]+.04*ruido(VB,1.8,s+9,2),None,None,True)
def anelchao(m,c,r,w,tom):
    n=40; a=np.arange(n)*2*np.pi/n; z=np.zeros(n); g=lambda q,h:np.stack([np.cos(a)*q,np.sin(a)*q,z+h],-1)+c; V=np.concatenate([g(r-w,.02),g(r,.10),g(r+w,.02)]); i=np.arange(n); j=(i+1)%n; add(m,V,[np.concatenate([np.stack([i+k*n,j+k*n,j+(k+1)*n,i+(k+1)*n],-1) for k in(0,1)])],tom)
def caco(m,p,s,k,tom=.5): blocos(m,[p],(s,s*.7,s*.6),tom,k*1.7,.02)
def explosao(c,u,R,mats,anelm,semente,n=40,fagulhas=16,cacos=9):
    """flash -> bola de fogo -> fumaca que encolhe; u = 0..1"""
    g=np.random.default_rng(semente)
    if u<.06: esfera("fxfaisca",c+UP*.35*R,(.55+3.2*u)*R,1.3)
    if .02<u<.42: v=(u-.02)/.40; anelchao(anelm,c,R*(.35+1.25*(1-(1-v)**2.4)),.16*R*(1-v)**.8+.015,1.1-.8*v)
    for k in range(n):
        a=g.uniform(0,6.283); el=g.uniform(-.05,1.45); q=g.uniform(.45,1)**.6; s=g.uniform(.20,.36)*R; t0=g.uniform(0,.10); vida=g.uniform(.62,1.0); m=mats[0] if len(mats)==1 or el>.75 or k%3==0 else mats[1]; v=(u-t0)/vida
        if not 0<v<1: continue
        d=A(math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)); p=c+d*R*q*(1-math.exp(-5.5*v))*.95+UP*(.18*R+.75*R*v**1.5); r=s*(.45+.85*(1-math.exp(-9*v)))*(1 if v<.42 else max(0,1-((v-.42)/.58)**1.5)); bolha(m,p,r,1.16-1.22*v**.95*g.uniform(.85,1.15)-.10*q,k+semente)
    for k in range(fagulhas):                                 # fagulhas com rastro, caem
        a=g.uniform(0,6.283); w=g.uniform(1.6,3.4)*R; h=g.uniform(1.6,3.6)*R; v=u*1.35/g.uniform(.7,1)
        if v<1: f=A(math.cos(a),math.sin(a),0); P=lambda t:c+f*w*t*.75+UP*max(.03,.3*R+h*t-3.6*R*t*t); p,q=P(v),P(max(0,v-.09)); torno("fxfaisca" if len(mats)==1 or k%2 else "fxveneno",q,p+(p-q)*.05+UP*.002,[(0,.008),(.8,.05*R*(1-v)+.012),(1,.01)],1.2-.9*v,6)
    for k in range(cacos):
        a=g.uniform(0,6.283); w=g.uniform(.9,1.9)*R; h=g.uniform(1.5,3)*R; v=min(u*1.5,1.25); f=A(math.cos(a),math.sin(a),0); z=.25*R+h*v-3.2*R*v*v
        if z>.03 or u<.8: caco("rocha",c+f*w*min(v,.95)*.8+UP*max(.05,z),g.uniform(.09,.17),k+u*9,.45)
def marca(c,R,s,f=1.):                                       # queimado no chao
    n=36; a=np.arange(n)*2*np.pi/n; r=R*f*(1+.30*ruido(np.stack([np.cos(a),np.sin(a),0*a],-1),2.2,s)); V=np.concatenate([[A(0,0,.012)],np.stack([np.cos(a)*r*.55,np.sin(a)*r*.55,0*a+.012],-1),np.stack([np.cos(a)*r,np.sin(a)*r,0*a+.004],-1)])+c; i=np.arange(n); j=(i+1)%n; add("queimado",V,[np.stack([0*i,1+i,1+j],-1),np.stack([1+i,1+n+i,1+n+j,1+j],-1)],np.r_[[.1],np.full(n,.3),np.full(n,.85)])
def fogochao(c,R,q,n,s,alt=1.):                              # labaredas em laco de 6 quadros
    g=np.random.default_rng(s)
    for k in range(n):
        a=k*2.4+g.uniform(0,.5); r=R*math.sqrt((k+.4)/n); f=g.uniform(0,6.283); h=g.uniform(1.0,1.7)*alt*(1+.28*math.sin(q*math.pi/3+f)); p=c+A(math.cos(a),math.sin(a),0)*r; w=A(math.sin(q*math.pi/3+f),math.cos(q*math.pi/3+f),0)*.09
        torno("fxbola",p,p+UP*.50*h+w,[(0,.10*h),(.2,.15*h),(.6,.085*h),(1,.005)],(1.12,.42),8); 
        t=((q/6+f)%1); esfera("fxfaisca",p+UP*(.35+.65*t)*h+w,.035*(1-t)+.008,.9)
def golpe(c,u,s,mat):                                        # impacto fisico: estrela, poeira e lascas
    g=np.random.default_rng(s); m=c+UP*.55
    if u<.34:
        v=u/.34; esfera("fxfaisca",m,.20*(1-v)+.02,1.3)
        for k in range(9): a=k*.70+.2; D=A(math.cos(a)*.707,math.cos(a)*.707,0)+A(-.35,.35,.87)*math.sin(a); l=(.55+.35*(k%2))*(.5+.6*v); torno("fxfaisca",m+D*l*v*.7,m+D*l,[(0,.055*(1-v)+.008),(1,.004)],1.2-.5*v,6)
    for k in range(9):
        a=k*.7+g.uniform(0,.4); v=u/g.uniform(.7,1)
        if v<1: bolha("poeira",c+A(math.cos(a),math.sin(a),0)*(.15+.62*(1-math.exp(-4*v)))+UP*(.08+.22*v),.17*(.6+.8*min(1,v*4))*(1-v**1.8),.62,k+s)
    for k in range(8): a=g.uniform(0,6.283); w,h=g.uniform(.7,1.5),g.uniform(1.2,2.4); v=u*1.3; z=.5+h*v-3.4*v*v; (z>.03 and caco(mat,c+A(math.cos(a),math.sin(a),0)*w*v+UP*z,g.uniform(.07,.13),k+u*9,.6))
def bolhasv(c,q):                                            # inimigo envenenado: bolhas subindo
    for k in range(7): t=(q/6+k*.37)%1; a=k*4.1+k*k; esfera("liquido" if k%2 else "fxveneno",c+A(math.cos(a),math.sin(a),0)*(.30+.08*math.sin(t*6))+UP*(.25+1.05*t),(.035+.075*math.sin(t*3.1)),.7)
def celula(i,nome,LA,AL,cx,cy,folga=9):
    cols=2160//LA; X,Y=cx+i%cols*LA,cy+i//cols*AL; k=(i+3*(i//cols))%7; x,y=mundo(X,Y); PE[nome]=[X,Y]; return A(x,y,0)+DR*(folga*k-26)
i=0
if MODO=="tiros":
    for nome,n in(("dardo_goblin",1),("dardo_humano",1),("dardo_elfo",1),("fogo",4),("veneno",2)):
        for d in range(16):
            for q in range(n):
                c=celula(i,f"{nome}_d{d:02d}_q{q}",72,72,36,36); i+=1; f,u=eixos(d*math.pi/8); g=np.random.default_rng(q+1)
                if nome[0]=="d":
                    MIRA=d*math.pi/8; w=Arma.__new__(Arma); w.e,w.c,w.d,w.u,w.n=.62,c-f*.32,f,u,UP; w.R=np.stack([f,u,UP],-1); r=nome[6:]; dardo(w,0,0,dict(goblin="osso",humano="ferro",elfo="fxcristal")[r],dict(goblin="pano",humano="azul",elfo="folhat")[r],1.5)
                elif nome=="fogo":
                    for k in range(7): t=k/6; bolha("fxbola",c+f*(.16-.62*t)+(u*g.uniform(-1,1)+UP*g.uniform(-1,1))*.07*t,.20*(1-.80*t),1.02-.90*t,k+q*7)
                    for k in range(3): esfera("fxfaisca",c-f*g.uniform(.3,.72)+(u*g.uniform(-1,1)+UP*g.uniform(-1,1))*.13,.025,.6)
                else:
                    esfera("liquido",c+f*.10,(.17,.17,.17),.6)
                    for k in range(5): t=(k+1)/5; esfera("fxveneno" if k%2 else "liquido",c+f*(.05-.55*t)+(u*g.uniform(-1,1)+UP*g.uniform(-1,1))*.08,.11*(1-.75*t),.6)
    esfera("ferro",celula(i,"bala_d00_q0",72,72,36,36),.13,.5)
elif MODO=="impactos":
    L=[("fogo",k) for k in range(16)]+[("chama",k) for k in range(6)]+[("queima",k) for k in range(6)]+[("golpe",k) for k in range(8)]+[("tox",k) for k in range(6)]+[("marca",k) for k in range(4)]
    for nome,q in L:
        c=celula(i,f"{nome}_q{q:02d}",270,210,135,165); i+=1
        if nome=="fogo": explosao(c,(q+.3)/16,.80,("fxbola",),"fxanel",5)
        elif nome=="chama": fogochao(c,.55,q,9,3)
        elif nome=="queima": fogochao(c+UP*.25,.24,q,4,8,.72)
        elif nome=="golpe": golpe(c,(q+.4)/8,2,"madeira")
        elif nome=="tox": bolhasv(c,q)
        else: marca(c,.85,4,1-.28*q)
else:
    for q in range(20): c=celula(i,f"combo_q{q:02d}",432,315,216,250); i+=1; explosao(c,(q+.3)/20,1.35,("fxbola","fxtox"),"fxanelv",11,70,26,10)
json.dump(PE,open(ARG[0]+"_pe.json","w")); monta(); foto(ARG[0],3)
