"""Deserto, Magma e Floresta Sombria: cores, plantas e construcoes que trocam as do Natural. campo.py executa isto depois das pecas comuns; MUNDO diz qual."""
def cores(**k):
    for n,v in k.items(): v=v if isinstance(v,tuple) else (v,); PAL[n]=(v[0],*(v[1:] if len(v)>1 else PAL.get(n,PAL["rocha"])[1:]))
def osso(p,q,r0,r1,t=.6): torno("marfim2",p,q,[(0,r0),(1,r1)],t,7,None,False)
def ossada(X_,Y_,e=1.):
    """costelas e caveira de um bicho enorme"""
    x,y=pos(X_,Y_); z=ALT(x,y)[0]; pts=[A(x-1.9*e+i*.42*e,y+.12*math.sin(i*.8),z+.12) for i in range(10)]
    for a,b in zip(pts,pts[1:]): osso(a,b,.13*e,.12*e)
    for i,p in enumerate(pts[2:8]):
        h=(1.15-.10*abs(i-2))*e
        for sy in(-1,1):
            q=[p+A(.05,sy*w*e,u*h) for w,u in((0,0),(.55,.18),(.82,.55),(.62,.92),(.22,1.05 if (i+sy)%3 else .95))]; [osso(a,b,.085*e*(1-.13*k),.085*e*(.87-.13*k),.5+.05*k) for k,(a,b) in enumerate(zip(q,q[1:]))]
    c=pts[-1]+A(.55*e,0,.30*e); V,F_=bola(20,12); add("marfim2",V*[.62*e,.44*e,.40*e]+c,[F_],.6+.2*V[:,2],novo(),None,True); blocos("marfim2",[c+A(.50*e,0,-.12*e)],(.55*e,.40*e,.26*e),.58,0,.06)
    [torno("escuro",c+A(.20*e,sy*.30*e,.10*e),c+A(.24*e,sy*.41*e,.11*e),[(0,.15*e),(1,.15*e)],.2,9) for sy in(-1,1)]; [osso(c+A(-.1*e,sy*.36*e,.2*e),c+A(-.35*e,sy*.95*e,.62*e),.11*e,.02) for sy in(-1,1)]; OCUP.append((x,y,1.9*e))
def seca(x,y,e=1.,mat="tronco",folha=None):
    """arvore sem folha, galhos tortos"""
    z=ALT(x,y)[0]; o=novo()
    def galho(p,d,l,r,k):
        d=d/np.linalg.norm(d); q=p+d*l; torno(mat,p,q,[(0,r),(1,r*.62)],.5,7,o)
        if k: [galho(p+d*l*u,d+A(math.cos(a),math.sin(a),.22)*.9,l*.66,r*.60,k-1) for u,a in zip((1.,.90,.58),rng.uniform(0,2.1)+np.arange(3)*2.1)]
        elif folha: copa(tuple(q),(.34*e,.34*e,.24*e),folha,24,.20,.55)
    for a in rng.uniform(0,1.2)+np.arange(5)*1.256: torno(mat,(x+.05*math.cos(a),y+.05*math.sin(a),z+.22*e),(x+.55*e*math.cos(a),y+.55*e*math.sin(a),z-.05),[(0,.12*e),(1,.02)],.42,6,o)
    torno(mat,(x,y,z-.05),(x,y,z+.3*e),[(0,.28*e),(1,.18*e)],.42,8,o); galho(A(x,y,z+.1*e),A(rng.uniform(-.25,.25),rng.uniform(-.25,.25),1.),1.15*e,.17*e,3); OCUP.append((x,y,.6*e))
def cristais(x,y,e=1.,n=6,mat="cristal"):
    z=ALT(x,y)[0]; o=novo()
    for k in range(n):
        a=k*2.4+rng.random(); d=(0 if k==0 else rng.uniform(.22,.42))*e; h=(1.5 if k==0 else rng.uniform(.55,1.05))*e; r=h*rng.uniform(.15,.19); inc=(.06 if k==0 else .38)*h; p=(x+d*math.cos(a),y+d*math.sin(a),z-.08); t=rng.uniform(.42,.66); torno(mat,p,(p[0]+inc*math.cos(a),p[1]+inc*math.sin(a),z+h),[(0,r*.80),(.10,r),(.68,r*.92),(1,.012)],(t-.14,t+.22),6,None,False,rng.random())
    OCUP.append((x,y,.55*e))
marfim="4e4044 74625a 9a866e c0ac88 dccaa2 f2e6c8"; NOVOS={}
if MUNDO=="deserto":
    cores(grama="8c4f34 b06c40 cc8c50 e2ac66 f0c684 f9dda2 fff0c6",terra="6a3a34 8a5240 a86c4c c48a5c d6a672 e6c08c f2d8a8",laje="5c3a3a 7e5644 a2785a c29a74 d8b890 ead2ac f8eaca",meiofio="543438 785040 9c7254 bc946e d4b48c e8d0aa f8e8c8",rocha="4a2430 6e3a38 945444 b87456 d4966c e8b888 f6d8aa",penhasco="44202e 6a3034 92483a b46444 cc8454 e0a66e f2caa0",
      musgo="c08048 d49a58 e6b46c f2cc88 fae2a8 fff2ca",capim="5a5a2a 7c7a34 a09a44 c2b85a dcd47c f0eaa4",folha="143c2c 1f5a34 34783c 549648 82b454 b4d06a e0e890",folha2="1c4434 2c6440 48824c 6ca05a 98bc6c c6d68a eaeeb0",tronco="3a2028 5c3430 80503c a4704e c29468 dcb88c",muro="5a3a3c 80584a a67c60 c8a07c dec09a eed8b6 faeed2",muroesc="482c34 6a443e 8e644e b08866 c8a884 dcc4a2",
      agua="0c4460 146884 1c8ca0 38b0b4 6cd0c4 a8e6d4 e4faf0",trigo="6e4030 96603c bc864c d8aa64 ecca88 faeab4",escuro="1c1020 2c1a2c 44283a",marfim2=(marfim,PED,LISO),cacto=("163a34 1f5640 30744a 4c9456 74b264 a8d080",(.55,.95,.05,8,.14),((1,1,9),.10)),lona=("4a1c30 7c2c38 ac4440 d06a4c ec9a68 fcc890",(.5,.95,0,1,.14),((2,2,8),.08)))
    def cacto(x,y,e=1.):
        z=ALT(x,y)[0]; o=novo(); h=rng.uniform(1.3,1.9)*e; r=.22*e
        def tubo(p,q,r): torno("cacto",p,q,[(0,r*.86),(.12,r),(.88,r),(.97,r*.7),(1,r*.2)],(.44,.62),10,o,False)
        tubo((x,y,z-.05),(x,y,z+h),r)
        for sd in(-1,1):
            if rng.random()<.8: a=.785+(0 if sd>0 else math.pi)+rng.uniform(-.4,.4); c=A(math.cos(a),math.sin(a),0); b=A(x,y,z+h*rng.uniform(.32,.52)); tubo(b,b+c*.55*e+A(0,0,.06),r*.62); tubo(b+c*.52*e,b+c*.55*e+A(0,0,h*rng.uniform(.34,.5)),r*.66)
        if rng.random()<.45: torno("flor",(x,y,z+h-.02),(x,y,z+h+.12*e),[(0,.06*e),(.6,.12*e),(1,.03)],.7,7)
        OCUP.append((x,y,.4*e))
    def palmeira(x,y,e=1.,*_):
        z=ALT(x,y)[0]; o=novo(); a=rng.uniform(0,6.28); c=A(math.cos(a),math.sin(a),0)*.55*e; P=[A(x,y,z-.05)+c*t*t+A(0,0,2.5*e*t) for t in np.linspace(0,1,9)]
        for i,(p,q) in enumerate(zip(P,P[1:])): torno("tronco",p,q+(q-p)*.1,[(0,(.20-.010*i)*e),(.85,(.165-.010*i)*e),(1,(.19-.010*i)*e)],.45+.1*(i%2),8,o,False)
        t_=P[-1]; mt="folha" if rng.random()<.6 else "folha2"
        for k in range(9):
            b=k*.698+rng.uniform(-.2,.2); d=A(math.cos(b),math.sin(b),0); u=np.linspace(.06,1,15); comp=1.45*e*rng.uniform(.85,1.1); C=t_+d*(u*comp)[:,None]+A(0,0,1)*((.55*u-1.15*u*u)*comp*.75)[:,None]; w=A(-d[1],d[0],0); m=novo()
            for sd in(-1,1): folhas(mt,C,np.tile(d*.75+w*sd*.8+A(0,0,-.22),(15,1)),(.52*e*np.sin(np.pi*(u*.82+.14))),.075*e,.56+.14*u-.05*(sd>0)+rng.uniform(-.05,.05),m,np.tile(d*.35+A(0,0,.9),(15,1)))
        for k in range(3): b=k*2.1; V,F_=bola(9,6); add("tronco",V*.11*e+t_+A(.14*math.cos(b)*e,.14*math.sin(b)*e,-.12*e),[F_],.5+.2*V[:,2],novo())
        OCUP.append((x,y,.6*e))
    pinheiro=lambda x,y,e,z=None: cacto(x,y,e*.95) if z is None else rocha((x,y,2.9),(.5*e,.5*e,.8*e),"penhasco",.5)
    arvore=lambda x,y,e,mat="folha",z=None: palmeira(x,y,e) if rng.random()<.62 or drio(x,y)<4.5 else seca(x,y,e*.85) if rng.random()<.45 else (rocha((x,y,.5*e),(.62*e,.55*e,.95*e),"penhasco",.5),rocha((x+.55*e,y-.35*e,.2),(.4*e,.4*e,.5*e),"rocha",.5),OCUP.append((x,y,.9*e)))
    def moita(x,y,e,mat=None):
        z=ALT(x,y)[0]; n=26; a=rng.uniform(0,6.28,n); folhas("capim",np.c_[x+.08*np.cos(a),y+.08*np.sin(a),np.full(n,z)],np.c_[np.cos(a)*.7,np.sin(a)*.7,rng.uniform(.5,1.4,n)],rng.uniform(.3,.55,n)*e,.035,.5+rng.uniform(-.15,.15,n),novo(),np.tile([-.2,-.4,.9],(n,1))); OCUP.append((x,y,.35*e))
    def obelisco(X_,Y_,e=1.):
        x,y=pos(X_,Y_); z=ALT(x,y)[0]; blocos("muro",[x,y,z+.12],(1.5*e,1.5*e,.34),.46,0,.05); blocos("muro",[x,y,z+.38],(1.1*e,1.1*e,.26),.56,0,.05)
        for i in range(9): l=(.72-.034*i)*e; blocos("muro",[x,y,z+.5+(i+.5)*.36*e],(l,l,.35*e),.54+rng.uniform(-.08,.08),0,.03)
        torno("ouro",(x,y,z+.5+3.24*e),(x,y,z+.5+3.85*e),[(0,.30*e),(1,.01)],.66,4,None,False,.785); OCUP.append((x,y,1.1*e))
    def tenda(X_,Y_,e=1.):
        """acampamento de caravana: duas tendas, tapete, vasos e fogueira apagada"""
        x,y=pos(X_,Y_)
        for dx,dy,s in((0,0,1.),(1.75,-1.1,.72)):
            q=A(x+dx*e,y+dy*e); z=ALT(*q)[0]; r=1.15*e*s; n=12
            for k in range(n): a0,a1=k*2*math.pi/n,(k+1)*2*math.pi/n; m="lona" if k%2 else "trigo"; p=[(q[0]+rr*math.cos(a),q[1]+rr*math.sin(a),z+h*e*s) for rr,h in((r,-.02),(r*1.0,.62),(r*.52,1.05),(.05,1.65)) for a in(a0,a1)]; add(m,p,[np.array([[0,1,3,2],[2,3,5,4],[4,5,7,6]])],[.42,.42,.52,.52,.62,.62,.7,.7])
            a=-math.pi/2-.4; c=A(math.cos(a),math.sin(a)); blocos("escuro",[*(q+c*r*.985),z+.30*e*s],(.06,.42*e*s,.60*e*s),.2,a,.02); torno("madeira",(*q,z+1.5*e*s),(*q,z+1.95*e*s),[(0,.04),(1,.03)],.6,6)
        z=ALT(x,y)[0]; [torno("tronco",(x+a*e,y+b*e,z),(x+a*e,y+b*e,z+.46*e),[(0,.10*e),(.4,.19*e),(.8,.09*e),(1,.12*e)],.5,10) for a,b in((-1.25,-.7),(-1.45,-.25),(-1.0,-1.1))]; OCUP.append((x+.5*e,y-.4*e,2.0*e))
    def piramide_(X_,Y_,e=1.):
        x,y=pos(X_,Y_); z=ALT(x,y)[0]; n=9
        for i in range(n):
            l=(4.3-.46*i)*e; m=max(2,round(l/.52)); u=(np.arange(m)+.5)/m*l-l/2; h=.30*e
            for sx,sy in((0,-1),(1,0)): C=np.c_[x+u if sx==0 else np.full(m,x+l/2-.2),y+u if sy==0 else np.full(m,y-l/2+.2),np.full(m,z+(i+.5)*h)]; blocos("muro",C,(l/m*.97,.42,h*.97) if sx==0 else (.42,l/m*.97,h*.97),.55+rng.uniform(-.10,.10,m),0,.035)
            blocos("muroesc",[x-.1,y+.1,z+(i+.45)*h],(l-.5,l-.5,h),.5)
        torno("ouro",(x,y,z+n*.30*e),(x,y,z+n*.30*e+.42*e),[(0,.36*e),(1,.01)],.66,4,None,False,.785); blocos("escuro",[x,y-2.16*e,z+.42*e],(.62*e,.12,.84*e),.2); [blocos("meiofio",[x+s*.42*e,y-2.2*e,z+.45*e],(.2*e,.26,.95*e),.6,0,.03) for s in(-1,1)]; blocos("meiofio",[x,y-2.2*e,z+1.0*e],(1.15*e,.28,.22*e),.66,0,.03); OCUP.append((x,y,3.0*e))
    def adobe(X_,Y_,e=1.):
        x,y=pos(X_,Y_); z=ALT(x,y)[0]
        for dx,dy,lx,ly,h in((0,0,2.1,1.7,1.35),(-.35,.15,1.2,1.1,2.25)):
            a,b=x+dx*e,y+dy*e; blocos("laje",[a,b,z+h*e/2],(lx*e,ly*e,h*e),.56,0,.07); parede((a-lx*e/2,b-ly*e/2),(a+lx*e/2,b-ly*e/2),z+h*e-.05,z+h*e+.16,.16,.2,"meiofio"); parede((a+lx*e/2,b-ly*e/2),(a+lx*e/2,b+ly*e/2),z+h*e-.05,z+h*e+.16,.16,.2,"meiofio")
            for k in np.linspace(-.38,.38,4): torno("madeira",(a+k*lx*e,b-ly*e/2+.05,z+h*e-.22),(a+k*lx*e,b-ly*e/2-.24,z+h*e-.22),[(0,.05),(1,.05)],.5,6,None,False)
        blocos("escuro",[x+.35*e,y-.87*e,z+.42*e],(.42*e,.08,.84*e),.2); janela(x+1.07*e,y,z+.75*e,0,.3,.42); janela(x-.45*e,y-.90*e,z+.8*e,-math.pi/2,.26,.36); [blocos("lona",[x+.35*e,y-(1.0+.16*k)*e,z+(1.0-.05*k)*e],(.85*e,.17*e,.04),.62-.14*(k%2)) for k in range(4)]; OCUP.append((x,y,1.7*e))
    NOVOS=dict(obelisco=obelisco,tenda=tenda,piramide=piramide_,ossada=ossada,adobe=adobe); FLORES=.12; CAPIM=.35; LOTACAO=.55; MARGEM="terra"
    def chao_tom(tg,P,U,V):                                                      # dunas: cristas compridas que o vento fez
        a=ruido(np.stack([U*.10,V*.55,0*U],-1),1.,14,2); b=np.sin(V*3.4+U*.25+3.2*ruido(np.stack([U*.25,V*.25,0*U],-1),1.,15,2)); return tg+.13*np.tanh(a*3)+.055*b*(a>-.1)
elif MUNDO=="magma":
    LAVA=(0,1.15,0,1,0)
    cores(grama="1c1626 2a2032 3a2c3e 4e3c4a 665058 82686a a08884",terra="3a2430 54343c 704a4a 8e645a ac8270 c8a28a dec2a6",laje="221c34 342c46 4a4058 645a6c 827884 a29a9e c4bebc",meiofio="201a32 322a44 483e56 62586c 807684 a49ca0 ccc4c0",rocha="18122a 281e38 3c2e48 56445a 745e6e 967e86 baa4a2",penhasco="1a1028 301c34 4a2c40 684250 885e62 aa807c ccaa9c",musgo="3a2c3e 54404c 70585c 8c7472 aa928a c6b2a4",
      capim="3a1c28 5c2828 8c3a28 bc5a2c e08a3c f8c060",folha="2a1424 4a1c28 78282a a8402c d4683a f09a54 fcd080",folha2="1c1626 30243a 483a4c 645464 847484 a69aa2",folha3="501420 842020 b83c24 e0662c f69a44 ffce70",pinho="14101e 201a2c 30263a 463a4a 60525e 7e7078",tronco="0e0a16 1c1420 2e2230 443442 5e4c58 7e6c74",
      agua=("4a0e1a 841a1c c0361c ea641c ff942c ffc848 fff4a8",LAVA,LISO),queda=("a02a1c d8501c f8842a ffb840 ffe078 fffbd0",LAVA,LISO),flor=("d84a20 ff9834 ffe07c",(0,1,0,1,0),LISO),florb=("a82c1c f06a24 ffc050",(0,1,0,1,0),LISO),trigo="1c1428 34203a 543048 7c4854 a4685e cc9470",marfim2=(marfim,PED,LISO),
      cristal=("701420 b02c20 e4582a ff9440 ffcc70 fff4c0",(.34,1,.30,22,.30),((3,3,1.2),.10)),brasa=("2a1424 4c1a22 802420 c04420 f07c2c ffb84c",(0,1.05,0,1,0),((2.5,2.5,2.5),.20)))
    pinheiro=lambda x,y,e,z=None: seca(x,y,e*1.05) if z is None else rocha((x,y,2.9),(.45*e,.45*e,.95*e),"penhasco",0)
    arvore=lambda x,y,e,mat="folha",z=None: seca(x,y,e,"tronco","folha3" if rng.random()<.22 else None) if rng.random()<.66 else espigao(x,y,e)
    def espigao(x,y,e=1.):
        """colunas de basalto"""
        z=ALT(x,y)[0]
        for k in range(7): a=k*2.4; d=.24*math.sqrt(k)*e; h=(1.55-.17*k)*e*rng.uniform(.8,1.15); q=(x+d*math.cos(a),y+d*math.sin(a)); torno("rocha",(*q,z-.1),(*q,z+h),[(0,.20*e),(.97,.19*e),(1,.15*e)],(.40,.62),6,None,False,.5)
        OCUP.append((x,y,.8*e))
    def moita(x,y,e,mat=None):
        if rng.random()<.3: cristais(x,y,.42*e,4)
        else: r=rng.uniform(.2,.34)*e; z=ALT(x,y)[0]; rocha((x,y,z+r*.3),(r*1.2,r,r),"rocha",0); rocha((x+r,y-r*.6,z+.05),(r*.6,r*.6,r*.6),"rocha",0); OCUP.append((x,y,.4*e))
    def vulcao(X_,Y_,e=1.45):
        """cone com cratera acesa e lava escorrendo"""
        x,y=pos(X_,Y_); z=ALT(x,y)[0]; m=72; j=30; a=np.linspace(0,2*np.pi,m,endpoint=False); t=np.linspace(0,1,j); AA,TT=np.meshgrid(a,t,indexing="ij"); sul=1+.13*ruido(np.stack([np.cos(AA)*2.2,np.sin(AA)*2.2,TT*1.2],-1),1.3,31)+.05*np.sin(AA*11+3*TT); R=(2.75-1.95*TT**.72)*sul*e; Zz=2.35*TT**1.12*e; P=np.stack([x+R*np.cos(AA),y+R*np.sin(AA),z+Zz-.05],-1).reshape(-1,3)
        i_,k_=[q.ravel() for q in np.meshgrid(np.arange(m),np.arange(j-1),indexing="ij")]; Fq=np.stack([i_*j+k_,((i_+1)%m)*j+k_,((i_+1)%m)*j+k_+1,i_*j+k_+1],-1); an=(AA+.22*np.sin(TT*7)).ravel(); esc=np.min([np.abs((an-c+np.pi)%(2*np.pi)-np.pi)/(w*(1.15-.6*TT.ravel())) for c,w in((-.55,.20),(-1.35,.15),(-2.2,.10))],0); lv=(esc<1)&(TT.ravel()>.10); fl=lv[Fq].all(1); o=novo(); add("penhasco",P,[Fq[~fl]],(.42+.30*(sul.ravel()-1)*3+.10*TT.ravel()),o); u,iv=np.unique(Fq[fl],return_inverse=True); add("brasa",P[u]+[0,0,.03],[iv.reshape(-1,4)],(1.05-.55*esc[u]),novo())
        torno("brasa",(x,y,z+2.05*e),(x,y,z+2.12*e),[(0,.80*e),(1,.80*e)],1.05,24,None,True); [rocha((x+.82*e*math.cos(b),y+.82*e*math.sin(b),z+2.30*e),(.24*e,.24*e,.20*e),"penhasco",0) for b in np.arange(0,6.28,.42)]; [rocha((x+2.75*e*math.cos(b),y+2.75*e*math.sin(b),z+.15),(.38*e,.34*e,.34*e),"rocha",0) for b in np.arange(0,6.28,.37)]; OCUP.append((x,y,3.1*e))
    def forja(X_,Y_,e=1.):
        """fornalha antiga dos anoes, com bigorna"""
        x,y=pos(X_,Y_); z=ALT(x,y)[0]; blocos("muroesc",[x,y,z+.10],(3.*e,2.4*e,.26),.5,0,.05); cilindro(x-.35*e,y+.2*e,z+.2,z+1.7*e,.85*e); torno("escuro",(x-.35*e,y+.2*e,z+1.68*e),(x-.35*e,y+.2*e,z+1.70*e),[(0,.7*e),(1,.7*e)],.2,16); cilindro(x-.35*e,y+.2*e,z+1.6*e,z+2.9*e,.42*e); torno("brasa",(x-.35*e,y+.2*e,z+2.86*e),(x-.35*e,y+.2*e,z+2.94*e),[(0,.32*e),(1,.32*e)],1.,14)
        c=A(x-.35*e,y-.67*e,z+.62*e); blocos("brasa",[c],(.62*e,.14,.56*e),.95,0,.02); [blocos("meiofio",[c+A(s*.42*e,-.03,0)],(.2*e,.24,.72*e),.6,0,.03) for s in(-1,1)]; blocos("meiofio",[c+A(0,-.03,.42*e)],(1.1*e,.26,.2*e),.66,0,.03); q=A(x+1.0*e,y-.55*e,z+.22); torno("tronco",q,q+A(0,0,.36*e),[(0,.24*e),(1,.22*e)],.6,10,None,False); blocos("ferro",[q+A(0,0,.46*e)],(.30*e,.18*e,.20*e),.5,0,.03); blocos("ferro",[q+A(0,0,.60*e)],(.66*e,.24*e,.13*e),.66,0,.03); OCUP.append((x,y,1.9*e))
    NOVOS=dict(vulcao=vulcao,forja=forja,ossada=ossada); FLORES=.35; CAPIM=.22; LOTACAO=.75; MARGEM="brasa"
    def chao_tom(tg,P,U,V): a=ruido(np.stack([U,V,0*U],-1),.9,14,3); return tg-.02-.30*(np.abs(a)<.030)
else:                                                                            # sombria
    cores(grama="0a1424 0e1e2a 142c32 1c3e3a 285244 3c6a50 5a8660",terra="1a1628 2a2234 3e3240 56464c 6e5c5a 88746a a48e7e",laje="16162c 24243c 36384e 4c5064 686e7c 868e96 a8b0b0",meiofio="1a1a30 2c2c44 42445a 5c6070 7c828a a0a6a6 c6cac2",rocha="14142a 222440 363a54 50566c 6e7684 8e989c b4beb8",penhasco="12122a 201e3a 34304c 4e4a60 6c6a78 8e8e94 b2b6b2",musgo="0a1a28 102a34 1a3e3e 285246 3a6650 527a5c",
      capim="0a1a28 102c32 1a423c 2a5a48 427654 689468",folha="0a1228 101e34 183040 24464c 365e56 527a66 789a7e",folha2="120e28 20183a 32244c 483460 624a76 82688e a88eaa",folha3="1e1032 341846 50245a 70346c 924e7e b47294 d4a0ae",pinho="080e20 0c1a30 12283c 1a3a48 284e52 3e685e 5e8670",tronco="100c1c 1e172c 30263c 473a4e 625364 82747e",
      agua="0a1c2c 10343c 1a5048 2c6c50 4a8a58 7aa866 b4c886",flor=("2a6ab0 58b8e8 c0f4ff",(0,1,0,1,0),LISO),florb=("7a3ab0 b878e8 ecccff",(0,1,0,1,0),LISO),trigo="1c1628 302638 4a3c48 685658 887468 aa967e",marfim2=(marfim,PED,LISO),cristal=("2c1c68 4c34a0 7858d0 a688ec d4bcfc f6ecff",(.34,1,.30,22,.30),((3,3,1.2),.10)),cogub=("1c5a90 2c8cc0 58c0e4 a0ecf8 e8ffff",(0,1,0,1,0),LISO),cogup=("5a4a70 8c7c9c bcb0c4 e8e0ec",(.4,.9,0,1,.1),LISO))
    def cogumelo(x,y,e=1.):
        z=ALT(x,y)[0]
        for k in range(3): a=k*2.1+rng.random(); d=(0 if k==0 else .42)*e; s=(1 if k==0 else rng.uniform(.4,.65))*e; q=A(x+d*math.cos(a),y+d*math.sin(a),z); torno("cogup",q,q+A(.05*s,0,.95*s),[(0,.13*s),(.5,.09*s),(1,.11*s)],.55,8); torno("cogub",q+A(.05*s,0,.82*s),q+A(.05*s,0,1.35*s),[(0,.52*s),(.12,.56*s),(.45,.42*s),(.8,.20*s),(1,.02)],(.35,.95),14)
        OCUP.append((x,y,.55*e))
    _arv=arvore; pinheiro_=pinheiro; pinheiro=lambda x,y,e,z=None: pinheiro_(x,y,e*1.12,z); arvore=lambda x,y,e,mat="folha",z=None: seca(x,y,e*1.05) if z is None and rng.random()<.45 else _arv(x,y,e,mat,z)
    _moi=moita
    def moita(x,y,e,mat="folha"): cogumelo(x,y,.55*e) if rng.random()<.30 else _moi(x,y,e,mat)
    def cemiterio(X_,Y_,e=1.3):
        x,y=pos(X_,Y_); z=ALT(x,y)[0]
        for i in range(-2,3):
            for k in(-1,0,1):
                if rng.random()<.12: continue
                a,b=x+i*.85*e+rng.uniform(-.08,.08),y+k*1.15*e+rng.uniform(-.1,.1); h=rng.uniform(.5,.75)*e; w=.36*e; R=rotz(np.array(rng.uniform(-.15,.15)))@np.array([[1,0,0],[0,1,rng.uniform(-.2,.2)],[0,0,1]])
                if rng.random()<.3: blocos("muro",[a,b,z+h*.6],(.13*e,.13*e,h*1.3),.55,R=R,b=.03); blocos("muro",[a,b,z+h*.85],(.46*e,.13*e,.13*e),.6,R=R,b=.03)
                else: blocos("muro",[a,b,z+h/2],(w,.14*e,h),.54+rng.uniform(-.1,.1),R=R,b=.05); torno("muro",(a,b-.07*e,z+h),(a,b+.07*e,z+h),[(0,w/2),(1,w/2)],.58,12,None,False)
                blocos("terra",[a,b-.42*e,z+.05],(.40*e,.62*e,.14),.5,0,.06)
        l,m=2.45*e,1.95*e; TROCA.update(madeira="ferro"); cerca((x-l,y-m),(x-.5,y-m)); cerca((x+.5,y-m),(x+l,y-m)); cerca((x+l,y-m),(x+l,y+m)); cerca((x-l,y+m),(x+l,y+m)); cerca((x-l,y+m),(x-l,y-m)); TROCA.clear(); [pilar(x+s*.55,y-m,z,.3,.95,True) for s in(-1,1)]; OCUP.append((x-1.,y,2.2*e)); OCUP.append((x+1.,y,2.2*e))
    def cogumelos(X_,Y_,e=1.):
        x,y=pos(X_,Y_); [cogumelo(x+1.25*e*math.cos(a),y+1.25*e*math.sin(a),rng.uniform(.7,1.05)*e) for a in np.arange(0,6.2,.9)]; cogumelo(x,y,1.75*e); OCUP.append((x,y,1.8*e))
    NOVOS=dict(cemiterio=cemiterio,cogumelos=cogumelos,ossada=ossada); FLORES=1.3; CAPIM=.9; LOTACAO=1.; MARGEM="terra"
    def chao_tom(tg,P,U,V): return tg
