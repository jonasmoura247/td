"""CHEFES DO GELO: o corpo sai da criatura da mesma especie, com proporcao, cores, roupa, arma, golpe e morte proprios"""
import c3,c4,c6
from c6 import *
from c5 import mechas
PAL.update({"noite":("04060f 0a1024 141e40 22326a 3c5498 7090c8",A_PANO),"rubro":("20040c 480c18 7c1828 b03034 dc6450",A_PANO),"ferro":("0c1018 1c2430 34404e 566676 8498a8 c0d0dc",(.38,.95,.36,28,.32)),"mad_g":("1c1210 3c261a 64422a 8c6440 b48c60 d4b48c",A_PANO),"perola":("6c7ca0 a8b8d4 dce8f4 ffffff",(.4,.9,.3,24,.2)),"coral":("4c0c20 90203c d04850 f48470 ffc4a0",(.42,.95,.10,12,.2)),"pena_l":("0c2c5c 1c5c9c 3c98d0 84d0f0 d8f8ff",A_PELO),"remendo_l":("1c2c4c 34507c 5c80ac 90b0d0",A_PANO),"capuz":("10081c 24143c 3e2464 5e3c90 8c64bc c0a0e4",A_PANO),"azul_v":("10205c 2040a0 3c70d0 78a8ec b4d8fc",A_PANO),"vest":("0a0c30 181c58 2c3a90 4c68c4 88a8ec c8e0fc",A_PANO),"cranio":("3c3024 74624a b4a078 e0d2a8 fcf4d8",(.40,.92,.18,16,.2))})
def chefe(base,veste,cores={},corpo={},tira=None,ossos=(),maior=1.,folga=40):
    """chama o desenho da especie e, antes de fechar a malha, tira pecas e veste o chefe. tira(mat,osso,centro)->sai"""
    for a,b in cores.items(): PAL[a]=PAL[b] if b in PAL else (b,PAL[a][1])
    G=base.__globals__; oss,co,ci,cont=G.get("ossatura"),Bicho.corpo,Cab.__init__,{}
    def cab(s,*a,**k): ci(s,*a,**k); cont.setdefault("C",s)
    def fecha(s):
        if tira: s.pecas=[p for p in s.pecas if not tira(p[0],p[4] if isinstance(p[4],str) else "",np.asarray(p[1]).mean(0)-(cont["C"].H if "C" in cont else 0))]
        veste(s,s.g,cont.get("C")); super(Bicho,s).fecha()
    Bicho.fecha=fecha; Cab.__init__=cab; Bicho.corpo=lambda s,**k:co(s,**(k|corpo))
    if oss: G["ossatura"]=lambda n,*a,**k:oss(n,*a,**(k|{"ossos":list(k.get("ossos",()))+list(ossos)}))
    try: g,_=base()
    finally:
        del Bicho.fecha; Cab.__init__=ci; Bicho.corpo=co
        if oss: G["ossatura"]=oss
    g.ppu*=maior; w,h,c=g.H; p=folga; g.H=(w+2*p,h+2*p,(c*h+p)/(h+2*p)); return g
def coroa(s,C,z,rx,ry,n=9,h=.13,mat="ouro",y0=.02,joia="luz_g",osso="Head"):
    """aro com pontas e joias em volta da cabeca"""
    A=np.linspace(0,2*math.pi,n+1)[:-1]; P=lambda a,k=1.,dz_=0:C.p(math.sin(a)*rx*k,y0-math.cos(a)*ry*k,z+dz_); s.tubo([P(a) for a in np.linspace(0,2*math.pi,25)],[.022*C.K]*25,mat,osso,sub=3)
    [s.espinho(P(a,1,.01),(math.sin(a)*.25,-math.cos(a)*.25,1),h*C.K*(1.35 if i==0 else 1 if i%2==0 else .7),.026*C.K,mat,osso) for i,a in enumerate(A)]; [s.bola(P(a,1.10),.017*C.K,joia,osso,lambda P,N:.2,h=.004) for i,a in enumerate(A) if i%2==0]
def cranio(s,c,r,osso,rot=0):
    """caveirinha de trofeu"""
    c=A_(*c); v=Vol(c-r*1.6,c+r*1.6,max(.004,r/9),False); v.elip(c,(r*.85,r,r*.85),.001); v.elip(c+A_(0,-r*.45,-r*.72),(r*.52,r*.5,r*.42),r*.2); [v.elip(c+A_(sg*r*.36,-r*.88,-r*.10),(r*.27,r*.35,r*.28),.002,sub=True) for sg in(-1,1)]; v.elip(c+A_(0,-r*.98,-r*.48),(r*.11,r*.2,r*.15),.002,sub=True); s.vol("cranio",v,osso); [s.bola(c+A_(sg*r*.36,-r*.80,-r*.10),(r*.24,r*.20,r*.24),"escuro",osso,h=max(.004,r/12)) for sg in(-1,1)]
def vira(arm,n,e): B=arm.data.bones[n].matrix_local.to_3x3(); b=arm.pose.bones[n]; b.matrix_basis=(B.inverted()@(Matrix.Rotation(math.radians(e[2]),3,"Z")@Matrix.Rotation(math.radians(e[0]),3,"X"))@B).to_4x4()@b.matrix_basis
# ================================================================ 1 LOBO ALFA: uiva e todos correm
def lobo_alfa():
    k=.44
    def veste(s,g,C):
        W=next(p[4] for p in s.pecas if p[0]=="p_lobo" and callable(p[4]) and p[4].__name__=="f"); topo=lambda x,y,e=.0:s.raio((x*k,y*k,1.62*k),(0,0,1),e,.9)[0]
        cristais(s,[(topo(0,y),(0,.75,1),(.30-.10*abs(y+.9))*(1 if i%2 else .72),.040) for i,y in enumerate(np.arange(-1.25,.95,.17))],"gelo",W)          # crista de gelo no lombo
        cristais(s,[(s.raio((0,y*k,1.80*k),(math.sin(a),.0,math.cos(a)),.01,.9)[0],(math.sin(a)*1.2,.9,math.cos(a)*1.1),.26-.05*abs(a),.036) for y in(-1.30,-1.05) for a in(-1.7,-1.15,-.6,.6,1.15,1.7)],"gelo",W)   # juba de gelo
        [cristais(s,[(C.p(sg*.055,.05,.135),(sg*.35,.55,1),.22,.028),(C.p(sg*.112,-.0,-.02),(sg*1,.9,-.1),.17,.026)],"gelo","Head") for sg in(-1,1)]
        cc=[s.raio((0,-1.26*k,1.86*k),nn((math.sin(a),-.62*math.cos(a),-.80*math.cos(a)+.10)),.030,.9)[0] for a in np.linspace(-1.6,1.6,15)]; [s.bola(p,(.030,.030,.030) if i%2 else (.040,.022,.040),"ouro",W,h=.007) for i,p in enumerate(cc)]; c=cc[7]+A_(0,-.035,-.050); s.bola(c,(.066,.030,.066),"ouro",W); s.bola(c+A_(0,-.026,0),(.040,.020,.040),"luz_g",W)
        s.tubo([C.p(.040,-.150,.098),C.p(.074,-.140,.050),C.p(.092,-.100,-.006)],[.004,.010,.004],"rubro","Head",h=.004)      # cicatriz no olho
    g=chefe(c4.lobo,veste,{"p_lobo":"060a18 101a36 1c3060 305088 5480b8 8cb4e0 c8e4fc","claro":"4c6c98 84a8d0 b4d4ee d8ecfa f4fcff ffffff","olho":"luz_g","escuro":"gelo_e"},tira=lambda m,o,c:m in("bota","couro","aco","osso"),maior=1.22,folga=60)
    N_=[("Neck1",.30),("Neck2",.30),("Neck3",.20),("Head",.20)]
    def pose(t,i):
        if "up" in t: [vira(g.arm,n,(-t["up"]*w,0,0)) for n,w in N_]
    AT=[D_("Idle",0,0,up=-22),D_("Idle",4,-.10,up=8,pi=-4),D_("Idle",8,-.14,up=48,pi=-9),D_("Idle",12,-.14,up=74,pi=-12),D_("Idle",18,-.14,up=78,pi=-13),D_("Idle",24,-.12,up=70,pi=-11),D_("Attack",6.5,-.35),D_("Gallop",1.6,.75,.50),D_("Attack",11,1.25),D_("Attack",25,.45)]
    MO=[D_("Idle",0,up=30,pi=-6),D_("Idle",4,up=62,pi=-11,ro=4),D_("Idle",8,up=50,pi=-8,ro=-5),D_("Idle",8,up=5,pi=4,ro=5)]+[D_("Death",f,.05,up=u) for f,u in((6,-10),(9,14),(12,22),(15,10),(18,0),(21,-6),(25,0),(25,0))]
    return roda(g,[D_("Idle",i*80/6,up=5*math.sin(i*math.pi/3)) for i in range(6)]+[D_("Gallop",i*13/8) for i in range(8)]+AT+MO,pose)
# ================================================================ 2 DUENDE LADRAO-MOR: rouba ouro e foge
def ladrao_mor():
    def veste(s,g,C):
        dz=g.dz; X,Y,Z=C.xyz(); f=C.v.f; cara=np.maximum(np.maximum(np.abs(X)-.128,-Y-.0*Z-.02),0)*0
        s.vol("escuro",C.v.copia(np.maximum(f-.012*C.K,np.maximum(np.maximum(np.abs(Z-.016)-.036,Y-.03),-.158-Y)*C.K)),"Head")                                             # mascara de ladrao
        ab=np.minimum(-(Y+.045),.175-np.abs(X)*.4-Z+0*X); v=C.v.copia(np.full_like(f,.25)); v.elip(C.p(0,.030,.050),[a*C.K for a in(.172,.182,.158)],.001); v.elip(C.p(0,.03,-.10),[a*C.K for a in(.168,.150,.100)],.04); v.linha([C.p(0,.10,.16),C.p(0,.22,.15),C.p(.02,.29,.03)],[.07*C.K,.05*C.K,.012],.05); oco=np.maximum(np.maximum(-(Y+.055),np.abs(X)-.126),np.abs(Z-.010)-.128); v.f=np.maximum(v.f,-oco*C.K).astype(np.float32); s.vol("capuz",v,"Head",lambda P,N:.12*np.sin(P[:,2]*46+np.abs(P[:,0])*30))   # capuz
        [s.tubo([C.p(-.10,.02,.20),C.p(-.18,.12,.33),C.p(-.24,.24,.40),C.p(-.30,.38,.40)],[.014,.034,.030,.004],"pena_l","Head",lambda P,N:.16*np.sin(P[:,1]*130)),s.bola(C.p(-.10,.02,.20),.028,"ouro","Head")]
        s.capa("capuz","ouro",1.31+dz,.86,.20,.40,.15,.45); c=A_(.02,.42,1.10+dz); v=Vol(c-A_(.50,.42,.55),c+A_(.50,.42,.62),.011,False); v.elip(c,(.38,.31,.38),.01); v.elip(c+A_(.05,-.02,.36),(.15,.13,.13),.08); v.elip(c+A_(.05,-.02,.51),(.18,.15,.06),.04); x,y,z=v.xyz(); v.f=(v.f+.010*np.sin(np.arctan2(y-c[1],x-c[0])*11)).astype(np.float32); s.vol("saco2",v,"spine_03",lambda P,N:.12*np.sin(np.arctan2(P[:,1]-c[1],P[:,0]-c[0])*11)+.06*ruido(P,(20,20,20),1),div=[("remendo_l",lambda q_:(np.abs(q_[:,0]-c[0]+.17)<.075)&(np.abs(q_[:,2]-c[2]-.02)<.085)&(q_[:,1]>c[1]))])
        t=c+A_(.05,-.02,.42); s.tubo([t+A_(math.cos(a)*.125,math.sin(a)*.115,0) for a in np.linspace(0,6.28,12)],[.022]*12,"corda","spine_03",sub=3); s.tubo([t+A_(0,-.1,-.02),A_(.14,.02,1.36+dz),A_(.10,-.20,1.20+dz),A_(-.10,-.21,1.02+dz)],[.024]*4,"corda","spine_03")
        rg=np.random.default_rng(3); [s.bola(t+A_(math.cos(a)*r,math.sin(a)*r,.10+.05*(r<.06)),(.050,.050,.016),"ouro","spine_03",lambda P,N:.15*N[:,2],tuple(rg.uniform(0,80,3)),.006) for a,r in[(i*.9,.10) for i in range(7)]+[(i*2.1,.04) for i in range(3)]]
        q_=t+A_(-.03,0,.20); s.tubo([q_+A_(math.cos(a)*.075,math.sin(a)*.075,0) for a in np.linspace(0,6.28,16)],[.018]*16,"ouro","spine_03",sub=3); [s.espinho(q_+A_(math.cos(a)*.075,math.sin(a)*.075,0),(0,0,1),.085,.018,"ouro","spine_03") for a in np.arange(0,6.2,1.05)]; s.bola(t+A_(.10,-.04,.13),(.038,.038,.045),"gema_a","spine_03")
        s.cabo([(0,-.09,0),(0,.12,0)],[.020,.022],"couro"); s.lamina([(-.030,-.10),(-.060,-.24),(-.045,-.40),(.030,-.56),(.050,-.42),(.030,-.24),(.030,-.10)],range(7),"aco",esp=.018); H,o=s.H(); s.bola(H+A_(0,-.09,0),(.070,.020,.030),"ouro",o); s.bola(H+A_(0,.13,0),.030,"luz_g",o)
        he=A_(*g.he); s.bola(he+A_(0,-.03,-.10),(.095,.085,.105),"saco2","hand_l",sombra=True); s.bola(he+A_(0,-.03,.0),(.055,.05,.022),"corda","hand_l"); [s.bola(he+A_(*p),(.036,.036,.012),"ouro","hand_l",rot=r) for p,r in(((.02,-.05,.030),(30,20,0)),((-.03,-.02,.035),(60,0,30)))]
        [s.bola((sg*s.X(.90),.0,s.az),(.030,.052,.052),"ouro","hand"+L) for sg,L in((1,"_l"),(-1,"_r"))]
    g=chefe(c6.duende,veste,{"azul":"rubro"},dict(tw=.84,pe=1.12),lambda m,o,c:o in("arma","spine_03") or m=="gelo",CAPA(1.20,.16),1.25,60); A="Sword_Regular_A"; R_="Roll"
    AT=[q("Crouch_Fwd_Loop",0,av=-.05,pi=4),q("Crouch_Fwd_Loop",6,av=-.10,pi=6),q("Jump_Loop",0,av=.10,al=.22,pi=10,vento=30),q("Jump_Loop",6,av=.34,al=.36,pi=18,vento=40),q("Punch_Jab",6,av=.52,al=.06,pi=14,vento=30),q("Punch_Jab",9,av=.58,pi=16,vento=16),q("Crouch_Fwd_Loop",4,av=.50,pi=8,ya=70),q("Sprint_Loop",3,av=.36,ya=180,pi=8,vento=30),q("Sprint_Loop",9,av=.18,ya=180,pi=8,vento=36),q("Crouch_Fwd_Loop",0,av=.03,ya=300)]
    return g,PAR("Crouch_Idle_Loop",40,wa=-10)+SPR(wa=-20,vento=34)+AT+morre("duende",("Hit_Chest",4,dict(pi=6)),("Hit_Head",5,dict(rola=12)),("Hit_Head",7,dict(rola=-14)),("Walk_Loop",6,dict(rola=16,pi=-6)),("Walk_Loop",14,dict(rola=-18,pi=-10)),("Death01",18,dict()),("Death01",24,{}),*[("Death01",f,{}) for f in(30,38,46,57,57)],efeito=lambda s,g,arm,i:fagulhas(g,[material("ouro"),material("luz_g")],46,.42,(.7,1.4),.35,2.0,.060,3.0,1,.3,fino=.18,centro=(0,.3)) if i>=1 else None)
# ================================================================ 3 RAINHA HARPIA: mergulha e derruba a tropa do posto
def rainha_harpia():
    def veste(s,g,C):
        dz=g.dz; J=g.J; rg=np.random.default_rng(8); coroa(s,C,.120,.150,.160,11,.17,"ouro",.015); s.bola(C.p(0,-.165,.118),(.030,.022,.040),"luz_g","Head")
        folhas(s,[(C.p(math.sin(a)*.10,.10,.10),(math.sin(a)*.9,.55,math.cos(a)*1.0+.15),(0,-1,.2),.34-.05*abs(a),.050,.10,None) for a in np.linspace(-1.35,1.35,9)],"teal","Head")   # leque atras da coroa
        x,y,z=s.b.xyz(); Z=z-dz; s.pele_m("ouro",np.maximum(np.maximum(1.215-Z-.05*(y<0)*np.clip(1-np.abs(x)/.12,0,1),Z-1.335),np.abs(x)-s.X(.26)),.026,lambda P:MANTO(P,s)); s.bola(s.frente(0,1.20+dz,.030),(.036,.022,.046),"luz_g","spine_03")
        folhas(s,[(A_(sg*s.X(.30)+sg*.03*i,.06+.03*(i%3),s.az+.06),(sg*(.9-.15*i),.35,.75+.12*i),(0,-1,.4),.34-.025*i,.056,.08,None) for sg in(-1,1) for i in range(6)],"teal",s.OM)
        folhas(s,[(A_(sg*.03*i,.14,.80+dz),(sg*.16*i,.55,-1),(0,-1,-.5),.72-.05*i,.070,-.10,None) for i in range(5) for sg in(-1,1)],"teal_e","pelvis",11,5,lambda t,a:.36+.3*t-.16*(abs(a)<.2)+.24*(t>.86),(),True)      # cauda longa
        s.cabo([(0,-.72,0),(0,-.1,0),(0,.62,0)],[.018,.020,.018],"ouro"); H,o=s.H(); cristais(s,[(H+A_(0,-.70,0),(0,-1,0),.50,.056),(H+A_(.02,-.72,0),(.75,-1,0),.26,.036),(H+A_(-.02,-.72,0),(-.75,-1,0),.26,.036)],"gelo",o); s.bola(H+A_(0,-.71,0),(.050,.060,.050),"ouro",o); s.bola(H+A_(0,.63,0),(.036,.05,.036),"luz_g",o)
    g=chefe(c3.harpia,veste,{"teal":"3c3c78 6474b4 98b0e0 ccdcf8 f0f8ff ffffff","teal_e":"141440 28286c 4448a0 6c7ccc a0b4ec","p_har":"5c6494 8c98c4 b8c4e4 dce4f8 f8fcff","couro":"noite","osso":"ouro","escama":"p_due","iris_a":"luz_g"},dict(tw=.76,br=.70),lambda m,o,c:o=="arma" or m=="osso",(),1.20,84)
    pe={"calf_l":(20,0,0),"calf_r":(20,0,0),"foot_l":(-40,0,0),"foot_r":(-40,0,0),"thigh_l":(-50,0,0),"thigh_r":(-50,0,0)}; J="Jump_Loop"
    AT=[q(J,0,al=.56,asa=40,asb=20,mira=-20),q(J,5,al=.78,av=-.12,asa=-10,asb=-16,mira=-20,pi=-10),q(J,10,al=.98,av=-.20,asa=52,asb=30,mira=-20,pi=-14),q(J,12,al=.98,av=-.12,asa=60,asb=34,mira=-20,pi=6),q(J,14,al=.72,av=.16,asa=34,asb=-6,mira=-20,pi=26,vento=30,osso=pe),q(J,14,al=.36,av=.50,asa=26,asb=-10,mira=-20,pi=10,vento=40,osso=pe),q(J,14,al=.24,av=.66,asa=48,asb=26,mira=-20,pi=-14,vento=20,osso=pe),q(J,14,al=.46,av=.60,asa=-14,asb=-16,mira=-20,pi=-10,vento=6,osso=pe),q(J,8,al=.62,av=.34,asa=44,asb=24,mira=-20),q(J,2,al=.50,av=.08,asa=0,asb=-6,mira=-20)]
    H_="Hit_Knockback"
    return g,[q(J,i*10,roda=0,fase=i/6,al=.44+.05*math.sin(i*math.pi/3),asa=12+28*math.cos(i*math.pi/3),asb=20*math.cos(i*math.pi/3-.9),mira=-12) for i in range(6)]+c3.voa(pi=16,vento=24,mira=-12)+AT+morre("harpia",("Hit_Chest",3,dict(al=.50,asa=40)),("Hit_Chest",5,dict(al=.62,asa=60,asb=40,pi=-14)),("Hit_Head",6,dict(al=.70,asa=20,ya=60,pi=-10)),(J,4,dict(al=.62,asa=-10,ya=170,rola=20)),(J,8,dict(al=.46,asa=50,asb=40,ya=290,rola=-20)),(J,12,dict(al=.24,asa=62,asb=40,ya=400,pi=20)),("Crouch_Fwd_Loop",7,dict(ya=360,pi=10,asa=30,asb=-20)),("Crouch_Fwd_Loop",7,dict(ya=360,pi=22,asa=10,asb=-20)),("Crouch_Fwd_Loop",7,dict(ya=360,pi=44,asa=4,asb=-10)),("Swim_Fwd_Loop",6,dict(ya=360,asa=2,asb=-6)),("Swim_Fwd_Loop",8,dict(ya=360,asa=0,asb=-4)),("Swim_Fwd_Loop",8,dict(ya=360,asa=0,asb=-4)),efeito=lambda s,g,arm,i:fagulhas(g,[material("teal"),material("gelo")],40,.15,(.5,1.3),.4,1.3,.075,1.4,.25,1.2,fino=.15) if i>=1 else None)
# ================================================================ 4 SERPENTE ANCIA: deixa rastro de gelo
def serpente_ancia():
    nm=[f"s{i}" for i in range(19)]
    def veste(s,g,C):
        W=pesos_fila(g,nm); R0=lambda y:np.interp(y,[-.05,.25,.6,1.2,1.9,2.6,3.05],[.125,.115,.150,.190,.160,.085,.012])
        for sg in(-1,1):
            s.tubo([C.p(sg*.055,.06,.055),C.p(sg*.110,.17,.130),C.p(sg*.150,.31,.130),C.p(sg*.140,.42,.060),C.p(sg*.165,.47,-.030)],[.058,.056,.044,.028,.005],"marfim","cr",lambda P,N:.16*np.sin(P[:,1]*90+P[:,2]*60)); s.tubo([C.p(sg*.040,-.185,-.010),C.p(sg*.11,-.27,.02),C.p(sg*.16,-.25,-.10),C.p(sg*.18,-.18,-.24)],[.014,.012,.009,.003],"ouro","s0")   # chifres de carneiro e bigodes
            folhas(s,[(C.p(sg*.075,.055+.012*i,.02-.032*i),(sg*(1.1-.05*i),.55+.1*i,.55-.34*i),(0,-1,.1),.44-.03*i,.075,.10,None) for i in range(5)],"nadad","cr",9,5,lambda t,a:.30+.45*t+.2*(abs(a)<.2))    # leque
        mechas(s,[([C.p(a*.05,-.13+.03*abs(a),-.085),C.p(a*.075,-.12,-.17),C.p(a*.06,-.09,-.29-.06*(1-abs(a)))],[.013,.011,.003]) for a in np.linspace(-1,1,5)],"neve","mand",.03)
        for y in(.42,.50,1.55): r=float(R0(y)); s.tubo([(math.cos(a)*(r+.012),y,math.sin(a)*(r+.012)) for a in np.linspace(0,6.28,22)],[.026]*22,"ouro",W,lambda P,N:.10*np.sin(P[:,0]*60),sub=3); s.bola((0,y,r+.035),(.036,.030,.026),"luz_g",W)
        cristais(s,[((sg*float(R0(y))*.6,y,float(R0(y))*.75),(sg*.8,.5,1),.24-.05*abs(y-1.1),.042) for i,y in enumerate(np.arange(.70,2.1,.20)) for sg in(-1,1)],"gelo",W); cristais(s,[((0,2.98,0),(d,1,.35),.30,.040) for d in(-.6,0,.6)],"gelo","s18")
        s.tubo([C.p(.030,-.115,.066),C.p(.070,-.075,.050),C.p(.090,-.03,.0)],[.004,.011,.004],"rubro","s0",h=.004)
    g=chefe(c6.serpente,veste,{"escg":"06141c 0c2c38 14505c 247c84 4cb0a8 98e0cc","ventre":"5c6c70 90a49c c0d0b8 e4ecd0 fcfff0","nadad":"181c58 2c3c94 4c70cc 7cb0ec c4ecfc"},maior=1.28,folga=60)
    def chao(f,sobe,amp=.50,frente=0.): c=[(.02*math.sin(f),-.92-frente,.84+sobe),(0,-.72-frente*.8,.92+sobe),(-.02*math.sin(f),-.52-frente*.4,.74+sobe*.8),(0,-.46-frente*.1,.44+sobe*.4),(.06*math.sin(f),-.30,.19)]; return c+[(amp*math.sin(f+j*1.25)*min(1,.55+j*.2),-.05+j*.20,.165-.015*max(0,j-3)) for j in range(9)]
    F=lambda pts,md=6,**k:dict(c=[(nm,pts)],p=dict(mand=(md,0,0)),**k)
    def foice(k,sobe,fr):                                          # pescoco varre de um lado ao outro, rente ao chao
        c=chao(.2,sobe,.50,fr); return [(x+k*w,y+abs(k)*w*.45,z) for (x,y,z),w in zip(c,(1,.74,.42,.14))]+c[4:]
    AT=[F(chao(0,.08),10),F(foice(-.25,.24,-.12),16),F(foice(-.55,.34,-.22),28),F(foice(-.75,.30,-.18),38),F(foice(-.70,-.20,.20),44),F(foice(-.10,-.42,.52),46),F(foice(.55,-.36,.34),42),F(foice(.75,-.10,.05),26),F(foice(.35,.10,-.05),12),F(chao(.1,.04),6)]
    def cai(i): u=min(1,i/7); h=(1-u)**1.1; return [(math.sin(j*.75+.6)*(.12+.055*j)*u+(1-u)*a,(-math.cos(j*.75+.6)*(.12+.055*j)-.25)*u+(1-u)*b,.14+(c-.14)*h) for j,(a,b,c) in enumerate(chao(.4+.6*math.sin(i*2)*(i<5),.1))]
    EFE["serpente"]=lambda s,g,arm,i:fagulhas(g,[material("gelo"),material("neve")],46,.05,(.02,.25),.9,.9,.075,1.6,1,.3,fino=.6) if i>=6 else None
    s=S_["s"]; return roda2(g,s,[F(chao(i*math.pi/3,.04*math.sin(i*math.pi/3),.46),5+4*math.sin(i)) for i in range(6)]+[F(chao(-i*math.pi/4,-.04,.56),7) for i in range(8)]+AT+[F(cai(i),max(0,36-3*i),t=.1*max(0,i-6)+.03) for i in range(12)])
S_={}
_ini=Bicho.__init__
def _guarda(s,g): _ini(s,g); S_["s"]=s
Bicho.__init__=_guarda
# ================================================================ 5 DAMA DA NEVASCA: encurta o alcance das torres
def dama_nevasca():
    def veste(s,g,C):
        dz=g.dz; J=g.J; s.pecas=[("vest",*p[1:]) if p[0]=="veu" and (p[4] in("lowerarm_l","lowerarm_r") if isinstance(p[4],str) else np.asarray(p[1])[:,2].mean()<.72+dz) else ("azul_v",*p[1:]) if p[0]=="neve" and np.asarray(p[1])[:,2].mean()<.72+dz else p for p in s.pecas]
        cristais(s,[(C.p(math.sin(a)*.13,.03-math.cos(a)*.06,.13),(math.sin(a)*1.0,.05,math.cos(a)),.52-.13*abs(a) if i%2==0 else .28,.040 if i%2==0 else .026) for i,a in enumerate(np.linspace(-1.35,1.35,11))],"gelo","Head"); coroa(s,C,.105,.146,.150,9,.07,"ouro",.02)
        A=np.linspace(0,2*math.pi,13)[:-1]; o_=A_(0,.30,1.46+dz); s.tubo([o_+A_(math.sin(a)*.50,0,math.cos(a)*.50) for a in np.linspace(0,2*math.pi,37)],[.014]*37,"luz_g","spine_03",sub=3); cristais(s,[(o_+A_(math.sin(a)*.50,0,math.cos(a)*.50),(math.sin(a),.05,math.cos(a)),.30 if i%2==0 else .16,.040 if i%2==0 else .028) for i,a in enumerate(A) if abs(a-math.pi)>.6],"gelo","spine_03")   # aro de gelo nas costas
        s.capa("noite","gelo",1.32+dz,1.05,.18,.50,.14,.40)
        x,y,z=s.b.xyz(); Z=z-dz; s.pele_m("ouro",np.maximum(np.abs(Z-.915)-.022,np.abs(x)-s.X(.27)),.034); s.bola(s.frente(0,1.215+dz,.024),(.040,.022,.052),"luz_g","spine_03")
        [cristais(s,[((sg*s.X(.30),.05,s.az+.05),(sg*(.5+.4*i),.25*i,1.1-.3*i),.34-.05*i,.044) for i in range(4)],"gelo",s.OM) for sg in(-1,1)]
        s.cabo([(0,-1.06,0),(0,.42,0)],[.020,.022],"ouro"); H,o=s.H(); c=H+A_(0,-1.16,0); s.bola(c,.066,"luz_g",o); cristais(s,[(c+A_(math.sin(a)*.05,-math.cos(a)*.05,0),(math.sin(a),-math.cos(a),0),.26 if i%2==0 else .15,.034) for i,a in enumerate(np.linspace(-2.4,2.4,9))],"gelo",o)
    g=chefe(c6.espirito,veste,{"veu_e":"080824 141440 242c6c 40509c"},dict(tw=.80,seio=.45),lambda m,o,c:m=="gelo" and o=="Head",CAPA(1.30,.14),1.18,60)
    import pecas; z0=1.02+g.dz; vv=lambda n,f,h=0.,x=.52,y=.24,**k:q(n,f,md=(-x,-y,z0+h),cr=(.9,.5,-.5),**({"mira":-88}|k)); E_,I_,X="Spell_Simple_Enter","Spell_Simple_Idle_Loop","Spell_Simple_Shoot"; cima=lambda k:{"upperarm_l":(0,0,38*k),"upperarm_r":(0,0,-38*k)}
    AT=[vv(E_,4,.06,al=.18,pi=-3),vv(E_,9,.18,al=.22,pi=-6,vento=-8),vv(I_,0,.34,.40,al=.30,pi=-8,vento=-14,ya=0),vv(I_,8,.42,.34,al=.38,pi=-8,vento=30,ya=60),vv(I_,14,.44,.32,al=.44,pi=-8,vento=46,ya=150),vv(I_,20,.44,.32,al=.46,pi=-6,vento=54,ya=250),vv(I_,26,.38,.34,al=.42,pi=-4,vento=54,ya=330),vv(X,4,.10,.30,.50,mira=-40,al=.32,pi=8,av=.10,vento=44,ya=360),vv(X,10,.02,.30,.50,mira=-34,al=.24,pi=6,av=.10,vento=24,ya=360),vv(X,20,al=.18,mira=-76,ya=360,vento=10)]
    def quebra(s,g,arm,i):
        if i<5: return None
        R=desmonta(g,arm,membro,lambda n,c:dict(v=(U_(-.9,.9),U_(-.9,.9),U_(.4,1.8)),w=(U_(-7,7),U_(-7,7),U_(-5,5)),quica=.3)); some(g); return R+fagulhas(g,[material("gelo"),material("neve"),material("veu")],70,0,(.3,1.8),.4,1.8,.065,1.6,1,.2,fino=.6)
    return pecas.pronto(g,[vv(I_,i*5,fase=i/6,al=.14+.05*math.sin(i*math.pi/3),bal=1.6,vento=12) for i in range(6)]+[vv(I_,i*5,fase=i/8,al=.16+.05*math.sin(i*math.pi/4),bal=1.6,vento=34,pi=12) for i in range(8)]+AT+morre("espirito",("Hit_Chest",3,dict(al=.16)),("Hit_Chest",5,dict(al=.12,pi=-8)),("Hit_Head",4,dict(al=.06,rola=6)),("Spell_Simple_Idle_Loop",6,dict(pi=-6)),("Spell_Simple_Idle_Loop",6,dict(pi=-6)),*[("Spell_Simple_Idle_Loop",6,dict(pi=-6,t=.1*i+.02)) for i in range(7)],efeito=quebra))
# ================================================================ 6 MORSA ALMIRANTE: barreira que segura os tiros
def morsa_almirante():
    def veste(s,g,C):
        dz=g.dz; x,y,z=s.b.xyz(); Z=z-dz; J=g.J; X,Y,W_=C.xyz(); f=C.v.f; ab=.050+.10*np.clip(1.30-Z,0,1)
        s.pele_m("noite",np.maximum(np.maximum(np.maximum(.83-Z,Z-1.42),np.abs(x)-s.X(.62)),np.where(y<0,ab-np.abs(x),-1.)),.040+.006*np.sin(Z*40+np.abs(x)*30)); s.pele_m("ouro",np.maximum(np.maximum(np.maximum(.83-Z,Z-1.40),np.abs(np.abs(x)-ab-.012)-.016),y),.054); s.pele_m("ouro",np.abs(np.abs(x)-s.X(.60))-.022,.054,lado_osso("lowerarm"))   # casaca aberta com galoes
        [s.bola(s.frente(sg*(.10+.05*i*0+.012*i),1.26-.10*i+dz,.050),.021,"ouro","spine_02" if i>1 else "spine_03") for i in range(4) for sg in(-1,1)]
        s.saiote("noite",.800,lambda f_:.34-.26*max(0,f_)**.5,9,.10,.055,.034,barra=("ouro",.08)); s.correia(False,"rubro",.050,None,lado=-1)
        s.ombreira("ouro","ouro",(-1,1),(.165,.178,.090),(0,0,0,0,0),"aco",None,(0,0,.02)); mechas(s,[([A_(sg*(s.X(.322)+math.cos(a)*.155),.05+math.sin(a)*.165,1.300+dz),A_(sg*(s.X(.322)+math.cos(a)*.185),.05+math.sin(a)*.195,1.25+dz),A_(sg*(s.X(.322)+math.cos(a)*.180),.05+math.sin(a)*.190,1.19+dz)],[.018,.019,.008]) for sg in(-1,1) for a in np.arange(0,6.2,.38)],"ouro",s.OM)
        v=Vol(C.p(-.36,-.26,.0),C.p(.36,.26,.42),.0075,False); v.elip(C.p(0,.02,.120),[a*C.K for a in(.150,.165,.075)],.001); w=v.copia(np.full_like(v.f,.25)); w.elip(C.p(0,.02,.150),[a*C.K for a in(.315,.060,.150)],.001); xx,yy,zz=w.xyz(); w.f=np.maximum(w.f,(C.p(0,0,.100)[2]+.55*np.abs(xx-C.H[0])**1.5-zz)).astype(np.float32); v.f=np.minimum(v.f,w.f); s.vol("noite",v,"Head",lambda P,N:.08*ruido(P,(16,16,16),3)); a_=np.linspace(-1,1,17); s.tubo([C.p(math.sin(k*1.5)*.312,.02,.150+.148*math.cos(k*1.5)) for k in a_],[.030]*17,"ouro","Head",sub=3)      # bicorne
        s.bola(C.p(0,-.075,.200),(.058,.020,.058),"rubro","Head"); s.bola(C.p(0,-.092,.200),(.028,.016,.028),"ouro","Head"); folhas(s,[(C.p(.05,-.05,.23),(.35+.25*i,.2,1),(0,-1,0),.30-.05*i,.050,.25,None) for i in range(3)],"branca","Head")
        [s.tubo([C.p(sg*.054,-.212,-.150),C.p(sg*.058,-.232,-.205)],[.046,.044],"ouro","Head") for sg in(-1,1)]
        # escudo: laje de gelo com ancora
        e,h=A_(*J["lowerarm_l"]),A_(*J["hand_l"]); c=(e+h)/2+A_(.02,-.20,0); O="escudo"; v=Vol(c-A_(.52,.16,.62),c+A_(.52,.14,.62),.011,False); X=v.ax[0][:,None,None]-c[0]; Y=v.ax[1][None,:,None]-c[1]; Zz=v.ax[2][None,None,:]-c[2]; X=X+0*Zz; d=np.maximum(np.maximum(np.abs(X)-.36,np.abs(Zz)-.46),(np.abs(X)+np.abs(Zz)*.75-.54)); cur=Y-.30*(X*X+Zz*Zz)+.012*np.abs(((X*3.1+Zz*2.2)%1)-.5)+.012*np.abs(((X*2.3-Zz*3.4)%1)-.5); s.vol("gelo",v.copia(np.maximum(d,np.abs(cur)-.040)),O,lambda P,N:-.26+.16*(np.floor((P[:,0]*3.1+P[:,2]*2.2))%2)-.10*(np.floor((P[:,0]*2.3-P[:,2]*3.4))%2)); s.vol("ferro",v.copia(np.maximum(np.maximum(d-.030,-(d+.030)),np.abs(cur)-.056)),O)
        fr=lambda a,b:c+A_(a,.30*(a*a+b*b)-.060,b); s.tubo([fr(0,.27),fr(0,0),fr(0,-.27)],[.030]*3,"ouro",O); s.tubo([fr(-.13,.15),fr(.13,.15)],[.024]*2,"ouro",O); s.tubo([fr(-.21,-.10),fr(-.15,-.23),fr(0,-.29),fr(.15,-.23),fr(.21,-.10)],[.012,.030,.034,.030,.012],"ouro",O); s.tubo([fr(math.cos(a)*.05,.32+math.sin(a)*.05) for a in np.linspace(0,6.28,14)],[.016]*14,"ouro",O,sub=3); cristais(s,[(c+A_(a*.34,.03,.42-.12*abs(a)),(a*.5,0,1),.24-.08*abs(a),.045) for a in(-1,-.5,0,.5,1)],"gelo",O)
        # ancora de guerra
        s.cabo([(0,-.86,0),(0,-.1,0),(0,.46,0)],[.030,.026,.026],"ferro"); H,o=s.H(); s.tubo([H+A_(-.17,-.42,0),H+A_(.17,-.42,0)],[.028]*2,"madeira",o); s.tubo([H+A_(-.33,-.56,0),H+A_(-.25,-.78,0),H+A_(0,-.92,0),H+A_(.25,-.78,0),H+A_(.33,-.56,0)],[.020,.046,.056,.046,.020],"ferro",o); [s.lamina([(sg*.24,-.60),(sg*.33,-.42),(sg*.43,-.62)],range(3),"ferro",esp=.030) for sg in(-1,1)]; [s.tubo([H+A_(math.cos(a)*.045*(i%2),.52+.075*i+math.sin(a)*.052,math.cos(a)*.045*((i+1)%2)) for a in np.linspace(0,6.28,12)],[.014]*12,"ferro",o,sub=3) for i in range(4)]
    PAL["branca"]=("7c90b0 b4c8e0 e4f0fc ffffff",A_PELO)
    g=chefe(c6.morsa,veste,{"p_mor":"241c28 443848 6c5c68 98888c c4b4b0 e4d8d0 fcf4ec","azul":"noite"},dict(barriga=1.15,tw=1.26),lambda m,o,c:o in("arma","lowerarm_l") or m=="p_mam" or m in("aco","ouro") and o=="Head" or m=="marfim" and o=="Head" and c[2]>.05,(),1.18,60); T_="TreeChopping_Loop"; A="Sword_Attack"; e_=lambda k:{"upperarm_l":(0,0,20*k)}
    AT=[q("Shield_Dash",0,av=-.05,pi=-3,esc_g=0,esc_m=(-.50,-.72,-.16),esc_c=(.8,-.3,-.5)),q("Shield_Dash",4,av=.02,pi=4,esc_g=0,esc_m=(-.50,-.72,-.16),esc_c=(.8,-.3,-.5)),q("Shield_Dash",9,av=.14,pi=10,esc_g=0,esc_m=(-.50,-.72,-.16),esc_c=(.8,-.3,-.5)),q("Shield_Dash",12,av=.18,pi=8,esc_g=0,esc_m=(-.50,-.72,-.16),esc_c=(.8,-.3,-.5)),q(A,2,av=.10,pi=-4),q(A,6,av=.06,pi=-10),q(A,8.3,av=.12,pi=-6),q(A,10.4,av=.26,pi=10),q(A,12,av=.30,pi=14),q(A,24,av=.12)]
    return g,PAR()+AND(roda=40)+AT+morre("morsa",("Hit_Chest",4,dict(pi=-6)),("Hit_Head",6,dict(rola=8)),("Walk_Loop",4,dict(rola=-10,pi=-4)),("Walk_Loop",12,dict(rola=12,pi=-8)),("Crouch_Fwd_Loop",0,dict(pi=2)),("Crouch_Fwd_Loop",7,dict(pi=8)),("Crouch_Fwd_Loop",7,dict(pi=14)),("Crouch_Fwd_Loop",7,dict(pi=38,av=.12)),("Crouch_Fwd_Loop",7,dict(pi=66,av=.26)),("Swim_Fwd_Loop",6,dict(av=.42)),("Swim_Fwd_Loop",7,dict(av=.44)),("Swim_Fwd_Loop",7,dict(av=.44)),efeito=lambda s,g,arm,i:fagulhas(g,[material("neve"),material("ouro")],34,.82,(.02,.14),.7,1.6,.065,1.9,1,.2,.6,fino=.5,centro=(0,-.3)) if i>=1 else None)
# ================================================================ 8 IPUPIARA REI: puxa varias tropas de uma vez
def ipupiara_rei():
    def veste(s,g,C):
        dz=g.dz; x,y,z=s.b.xyz(); Z=z-dz; J=g.J; rg=np.random.default_rng(4); coroa(s,C,.085,.150,.150,9,.07,"ouro",.04)
        for a in np.linspace(-2.6,2.6,8): b=C.p(math.sin(a)*.15,.04-math.cos(a)*.14,.09); d=A_(math.sin(a)*.35,-math.cos(a)*.2,1); t=b+d*.26; s.tubo([b,b+d*.13+A_(rg.uniform(-.02,.02),0,0),t],[.030,.024,.008],"coral","Head"); [s.tubo([b+d*u,b+d*u+A_(math.cos(a)*w*.07,math.sin(a)*w*.07,.075)],[.018,.007],"coral","Head") for u,w in((.10,1),(.16,-1))]     # coroa de coral
        s.ombreira("perola","ouro",(-1,1),(.175,.185,.150),(0,0,0,0,0),"aco",None,pinta=lambda P,N:.22*np.sin(np.arctan2(P[:,1]-.05,np.abs(P[:,0])-s.X(.32))*9)); [s.espinho(A_(sg*(s.X(.33)+.10*u),.05,s.az+.14-.05*u),(sg*(.4+u),.1,1),.16-.03*i,.034,"coral",s.OM) for sg in(-1,1) for i,u in enumerate((0,.5,1))]
        for k,(r,n,z0) in enumerate(((.020,17,1.24),(.025,13,1.12))): [s.bola(s.frente(a*(.17-.02*k),z0-.07*(1-a*a)-.02*k+dz,.020),r if abs(a)>.1 else r*1.5,"perola" if abs(a)>.1 else "luz_g","spine_03") for a in np.linspace(-1,1,n)]
        s.capa("manto","ouro",1.31+dz,1.02,.20,.44,.19,.30); s.bracad(.62,.83,"ouro",None,None,0,.020); s.cinto(.84,"ouro",.040,"perola","luz_g",.036,1.3)
        s.cabo([(0,-.46,0),(0,-.1,0),(0,.62,0)],[.024,.024,.022],"ouro"); H,o=s.H(); H=H+A_(0,.32,0); s.tubo([H+A_(-.20,-1.02,0),H+A_(-.19,-.86,0),H+A_(0,-.78,0),H+A_(.19,-.86,0),H+A_(.20,-1.02,0)],[.020,.030,.036,.030,.020],"ouro",o); [s.lamina([(a-.022,-.96),(a-.055,-1.08),(a,-l),(a+.055,-1.08),(a+.022,-.96)],range(5),"ferro",esp=.022,H=H) for a,l in((-.20,1.24),(0,1.36),(.20,1.24))]; s.tubo([H+A_(0,-.78,0),H+A_(0,-1.02,0)],[.028,.022],"ouro",o); s.bola(H+A_(0,-.77,0),(.056,.060,.056),"luz_g",o); [s.tubo([H+A_(math.sin(i*1.3)*.03,-.62+.05*i,math.cos(i*1.3)*.03),H+A_(math.sin(i*1.3)*.07,-.56+.05*i,-.10),H+A_(math.sin(i*1.3)*.08,-.54+.05*i,-.24)],[.022,.022,.004],"alga",o) for i in range(4)]
    PAL["manto"]=("081c2c 10384c 1c6074 348c98 68bcb8 b0e8d8",A_PANO)
    g=chefe(c6.ipupiara,veste,{"p_ipu":"0a1438 142c64 205090 3080b8 5cb4d8 a8e4f0","barr_i":"6c6c50 a8a478 dcd4a0 fcf4d0","nadad":"coral"},dict(tw=1.18,br=1.18),lambda m,o,c:m=="nadad" and o=="Head" and abs(c[0])<.05 or m=="nadad" and o.startswith("spine"),CAPA(1.26,.19),1.20,64); L_=lambda f,m,a,**k:q(O_,f,mira=m,av=a,**k); B_="Sword_Regular_B"
    AT=[L_(2,-20,-.05),L_(4.5,-8,-.10,pi=-5),L_(6.4,0,-.16,pi=-10),L_(8.2,2,.06,pi=2,vento=10),L_(9.6,0,.30,pi=12,vento=26),L_(12,-6,.36,pi=14,vento=16),L_(9.6,-14,.10,pi=-4,vento=-10),q("Push_Loop",0,av=-.12,pi=-14,mira=-26,vento=-14),q("Push_Loop",8,av=-.10,pi=-8,mira=-30),q("Idle_Loop",0,av=-.02,mira=-60)]
    return g,PAR("Idle_Loop",60,mira=-104)+AND(bal=1.5,mira=-104,vento=8)+AT+morre("ipupiara",("Hit_Chest",4,dict(pi=6)),("Hit_Chest",6,dict(pi=12)),("Crouch_Fwd_Loop",0,dict(pi=4)),("Crouch_Fwd_Loop",7,dict(pi=6)),("Crouch_Fwd_Loop",7,dict(pi=-6)),("Crouch_Fwd_Loop",7,dict(pi=-24)),("Death01",30,{}),("Death01",36,dict(al=.05)),("Death01",40,{}),("Death01",46,dict(rola=6)),("Death01",57,{}),("Death01",57,{}),efeito=lambda s,g,arm,i:fagulhas(g,[material("perola"),material("luz_g"),material("coral")],40,.40,(.8,1.3),.3,1.5,.050,2.4,1,.3,fino=.8) if i>=1 else None)
# ================================================================ 9 CAPELOBO ANCIAO: mais forte a cada tropa que cai
def capelobo_anciao():
    def veste(s,g,C):
        dz=g.dz; J=g.J; m=np.maximum(C.v.f-.026*C.K,0); X,Y,Z=C.xyz(); f=C.v.f; X=np.abs(X); olho=.034-np.sqrt((X-.084)**2+(Z-.030)**2); s.vol("cranio",C.v.copia(np.maximum(np.maximum(f-.022*C.K,np.maximum(np.maximum(Y+.005,-Y-.330),-(Z+.045+.30*(Y+.1)*0+(-Y-.1).clip(0)*.42))*C.K),olho*C.K)),"Head",lambda P,N:.10*ruido(P,(18,18,18),3)-.2*(np.abs(ruido(P,(9,9,9),6))<.04))    # mascara de osso
        for sg in(-1,1):                                              # galhada quebrada
            P=[C.p(sg*.075,.02,.130),C.p(sg*.17,.09,.25),C.p(sg*.27,.06,.38),C.p(sg*.25,-.02,.56 if sg>0 else .43)]; s.tubo(P,[.042,.036,.028,.006 if sg>0 else .020],"cranio","Head",lambda P,N:.12*np.sin(P[:,2]*70)); [s.tubo([P[i]*(1-u)+P[i+1]*u,P[i]*(1-u)+P[i+1]*u+A_(sg*a,b,c)],[.026,.005],"cranio","Head") for i,u,a,b,c in((0,.8,.10,-.16,.10),(1,.7,.19,.02,.12),(2,.3,-.07,-.14,.12))]
        [s.bola(C.p(sg*.080,-.084,.030),(.046,.034,.046),"escuro","Head",h=.005) for sg in(-1,1)]; [s.bola(C.p(sg*.098,-.106,.030),(.022,.018,.022),"brasa","Head",lambda P,N:.3,h=.004) for sg in(-1,1)]
        mechas(s,[([C.p(a*.075,-.06-.03*(1-a*a),-.085),C.p(a*.10,-.10,-.21),C.p(a*.07,-.10,-.38-.10*(1-abs(a)))],[.036,.040,.004]) for a in np.linspace(-1,1,9)],"p_cap","Head",.05)          # barba de velho
        for k,(R_,z0,n) in enumerate(((.20,1.235,7),(.15,1.06,5))): [cranio(s,s.frente(a*R_,z0-.10*(1-a*a)+dz,.095),.074-.008*k,"spine_03") for a in np.linspace(-1,1,n)]   # colares de caveiras
        [cranio(s,(sg*s.X(.325),-.02,s.az+.15),.105,s.OM) for sg in(-1,1)]; [s.espinho(A_(sg*s.X(.30),.12+.09*i,s.az+.10-.05*i),(sg*.6,.6,1),.30-.05*i,.044,"cranio",s.OM) for sg in(-1,1) for i in range(3)]
        [s.espinho(s.raio((0,.02,z_+dz),(0,1,0),.02)[0],(0,1,.7),l,.044,"cranio",b) for z_,l,b in((1.30,.34,"spine_03"),(1.17,.32,"spine_03"),(1.04,.26,"spine_02"),(.92,.20,"spine_01"))]
        [cranio(s,s.na_pele(a,.80+dz,.075)[0],.052,"pelvis") for a in(-62,-22,22,62)]; s.saiote("rubro",.79,lambda f_:.40,2,.35,.03,.050,arco=(17,17),NA=36)
        [s.tubo([A_(sg*s.X(u),s.b is None or .0,s.az)+A_(0,math.cos(a)*.105,math.sin(a)*.105) for a in np.linspace(0,6.28,14)],[.020]*14,"cranio","lowerarm"+L) for sg,L in((1,"_l"),(-1,"_r")) for u in(.70,.78)]
    g=chefe(c6.capelobo,veste,{"p_cap":"1c2028 383c48 5c6070 8c909c bcc0c8 e8ecf0","foc_c":"1c1c28 3c3c50 646478 9094a4 c0c4cc","farrapo":"rubro","olho":"brasa"},dict(tw=1.24,br=1.26,mao=1.5),lambda m,o,c:m=="osso" and o=="pelvis",(),1.22,64); Z_="Zombie_Scratch"
    AT=[q(Z_,0,pi=0),q(Z_,6,av=-.06,pi=-6),q(Z_,12,av=-.10,pi=-10),q(Z_,16,av=.08,pi=4),q(Z_,20,av=.24,pi=12),q("Sword_Regular_B",2.5,av=.22,pi=-4),q("Sword_Regular_B",4.4,av=.34,pi=8),q("Sword_Regular_B",7.5,av=.48,pi=14),q("Idle_Loop",10,av=.34,pi=-12),q("Idle_Loop",30,av=.08,pi=-4)]
    return g,PAR("Idle_Loop",60,osso={})+ciclo("Zombie_Walk_Fwd_Loop",float(bpy.data.actions["Zombie_Walk_Fwd_Loop"].frame_range[1]),8,bal=1.4)+AT+morre("capelobo",("Hit_Chest",4,dict(pi=6)),("Hit_Chest",6,dict(pi=-12)),("Idle_Loop",5,dict(pi=-16)),("Idle_Loop",10,dict(pi=-20,rola=4)),("Hit_Head",6,dict(pi=-10,rola=-8)),("Crouch_Fwd_Loop",7,dict(pi=-4)),("Death01",26,dict(pi=-4)),("Death01",32,{}),("Death01",38,{}),("Death01",46,{}),("Death01",57,{}),("Death01",57,{}),efeito=lambda s,g,arm,i:fagulhas(g,[material("cranio"),material("brasa")],36,.55,(.3,1.2),.5,1.6,.060,1.8,1,.2,fino=.7) if i>=1 else None)
# ================================================================ 10 GENERAL CONGELADO: devolve parte do dano
def general_congelado():
    def veste(s,g,C):
        dz=g.dz; J=g.J; gasto=lambda P,N:.09*ruido(P,(16,16,16),5)-.14*(ruido(P,(28,28,28),6)>.5)
        for sg in(-1,1): s.tubo([C.p(sg*.115,.02,.100),C.p(sg*.230,.03,.130),C.p(sg*.300,-.02,.235),C.p(sg*.270,-.07,.390)],[.052,.050,.036,.006],"gelo_e","Head",lambda P,N:.18*np.sin(P[:,2]*110+P[:,0]*60)+.15); s.tubo([C.p(sg*.105,.02,.098),C.p(sg*.150,.022,.108)],[.066,.062],"ouro","Head")
        coroa(s,C,.095,.158,.176,9,.10,"ouro",.015); [s.bola(C.p(sg*.056,-.150,.004),(.026,.024,.013),"luz_g","Head",lambda P,N:0*P[:,0]-.1,(0,-14*sg,0),.004) for sg in(-1,1)]; mechas(s,[([C.p(a*.03,.05,.20),C.p(a*.05,.20,.26),C.p(a*.08,.33,.12),C.p(a*.10,.36,-.12)],[.030,.044,.040,.004]) for a in np.linspace(-1,1,5)],"rubro","Head")   # penacho
        for k,(R_,dz_) in enumerate((((.215,.215,.165),.03),((.165,.185,.120),.10))): s.ombreira("ferro","ouro",(-1,1),R_,(0,0,0,0,0),"aco",None,(.02,0,dz_),pinta=gasto)
        [moita(s,(sg*s.X(.36),.05,s.az+.24),(sg*.5,.1,1),5,.36,.050,"gelo",s.OM,.5,3+sg) for sg in(-1,1)]
        s.capa("rubro","ouro",1.36+dz,1.12,.24,.52,.19,.26); s.saiote("rubro",.80,lambda f_:.44,2,.12,.03,.052,barra=("ouro",.10),arco=(18,18),NA=36); c=s.frente(0,1.22+dz,.050); s.bola(c,(.070,.026,.085),"ouro","spine_03"); s.bola(c+A_(0,-.022,0),(.042,.020,.056),"luz_g","spine_03")
        # escudo espelhado
        e,h=A_(*J["lowerarm_l"]),A_(*J["hand_l"]); c=(e+h)/2+A_(.02,-.19,-.02); O="escudo"; v=Vol(c-A_(.42,.16,.66),c+A_(.42,.16,.56),.010,False); X=v.ax[0][:,None,None]-c[0]; Y=v.ax[1][None,:,None]-c[1]; Zz=v.ax[2][None,None,:]-c[2]; X=X+0*Zz; lg=np.where(Zz>-.10,.31,.31*np.sqrt(np.clip(1-((-.10-Zz)/.48)**2,0,1))); d=np.maximum(np.maximum(np.abs(X)-lg,Zz-.44+.35*np.abs(X)),-.58-Zz); cur=Y-.45*X*X-.05*Zz*Zz; s.vol("espelho",v.copia(np.maximum(d,np.abs(cur)-.022)),O,lambda P,N:.30*np.sin((P[:,0]-c[0])*9+(P[:,2]-c[2])*13)-.20); s.vol("ouro",v.copia(np.maximum(np.maximum(d-.022,-(d+.034)),np.abs(cur)-.040)),O,gasto); s.vol("ouro",v.copia(np.maximum(d,np.maximum(np.minimum(np.abs(X)-.016,np.abs(Zz-.06)-.018),np.abs(cur)-.036))),O); s.bola(c+A_(0,-.04,.06),(.075,.045,.075),"luz_g",O); cristais(s,[(c+A_(a*.29,.02,.40-.10*abs(a)),(a*.7,0,1),.20,.040) for a in(-1,0,1)],"gelo",O)
        # montante de gelo
        s.cabo([(0,-.12,0),(0,.34,0)],[.024,.024],"rubro"); H,o=s.H(); s.tubo([H+A_(-.26,-.20,0),H+A_(-.14,-.13,0),H+A_(.14,-.13,0),H+A_(.26,-.20,0)],[.016,.034,.034,.016],"ouro",o); s.bola(H+A_(0,-.14,0),(.052,.052,.052),"luz_g",o); s.bola(H+A_(0,.37,0),.042,"ouro",o); s.lamina([(-.085,-.16),(-.100,-.52),(-.125,-.60),(-.090,-.68),(-.085,-1.10),(0,-1.36),(.085,-1.10),(.090,-.68),(.125,-.60),(.100,-.52),(.085,-.16)],range(11),"gelo",esp=.032,ton=(.24,-.14)); s.lamina([(-.018,-.18),(-.018,-.95),(0,-1.05),(.018,-.95),(.018,-.18)],(),"luz_g",esp=.040)
    PAL["espelho"]=("1c3c74 3468a8 5c9cd0 9cd0ec e4f8ff",(.34,.90,.10,16,.15))
    g=chefe(c6.cavaleiro,veste,{"placa":"060a18 101a34 1e3058 34508c 4c70a8 7ca0cc c0dcf4","azul":"rubro","gelo_e":"0c1c44 163470 24589c 3c86c4 70b8e4"},dict(tw=1.12,td=1.14,br=1.10),lambda m,o,c:o=="arma" or m=="gelo" and o=="Head" or m=="luz_g" and o=="Head",(),1.22,70); S="Sword_Heavy_Combo"; D="Shield_Dash"
    def quebra(s,g,arm,i):
        if i<7: return None
        R=desmonta(g,arm,lambda b:membro(b) if membro(b) in("Head","arma","upperarm_l","upperarm_r","lowerarm_l","lowerarm_r") else "tronco",lambda n,c:dict(v=(0,0,0),w=(0,0,0)) if n=="tronco" else f_osso(n,c)); some(g); return R+fagulhas(g,[material("gelo"),material("neve"),material("espelho")],70,0,(.2,1.5),.4,1.7,.070,1.6,1,.2,fino=.6)
    return g,PAR(vento=6)+AND(vento=14)+[q(D,0,av=-.04,esc_g=0,esc_m=(-.50,-.72,-.16),esc_c=(.8,-.3,-.5)),q(D,4,av=.06,pi=4,vento=10,esc_g=0,esc_m=(-.50,-.72,-.16),esc_c=(.8,-.3,-.5)),q(D,9,av=.22,pi=10,vento=24,esc_g=0,esc_m=(-.50,-.72,-.16),esc_c=(.8,-.3,-.5)),q(D,12,av=.26,pi=8,vento=16,esc_g=0,esc_m=(-.50,-.72,-.16),esc_c=(.8,-.3,-.5)),q(S,24,av=.22),q(S,39,av=.30,vento=20),q(S,43,av=.38,vento=34),q(S,48,av=.38,vento=20),q(S,92,av=.18),q(S,100)]+morre("cavaleiro",("Hit_Chest",4,dict(pi=-6)),("Hit_Head",6,dict(rola=6)),("Crouch_Fwd_Loop",0,dict(pi=2)),("Crouch_Fwd_Loop",7,dict(pi=6)),("Crouch_Fwd_Loop",7,dict(pi=10)),("Crouch_Fwd_Loop",7,dict(pi=12)),("Crouch_Fwd_Loop",7,dict(pi=12)),*[("Crouch_Fwd_Loop",7,dict(pi=12,t=.1*i+.03)) for i in range(5)],efeito=quebra)
# ================================================================ 11 MAMUTE DE CERCO: ignora as tropas e vai na muralha
def mamute_cerco():
    def veste(s,g,C):
        J=g.J; gasto=lambda P,N:.10*ruido(P,(14,14,14),5)-.14*(ruido(P,(26,26,26),6)>.5); mad=lambda P,N:.12*ruido(P,(12,12,40),1)+.10*np.sin(P[:,2]*46)
        cx=lambda c,t,mt,o,pin=None,rot=(0,0,0):(lambda v:(v.caixa(c,t,.004,rot,.012),s.vol(mt,v,o,pin)))(Vol(A_(*c)-max(t)*1.1-.04,A_(*c)+max(t)*1.1+.04,.011,False))
        # torre de cerco
        cx((0,.16,2.10),(.50,.56,.045),"mad_g","corpo",mad)
        for sx in(-1,1):
            for sy in(-1,1): s.tubo([(sx*.46,.16+sy*.50,1.55),(sx*.44,.16+sy*.48,2.95)],[.050,.046],"mad_g","corpo",mad)
            for i in range(5): cx((sx*.455,-.24+.20*i,2.36),(.026,.088,.235),"mad_g","corpo",mad)
            cx((sx*.475,.16,2.44),(.024,.52,.034),"ferro","corpo",gasto); s.tubo([(sx*.46,-.34,1.62),(sx*.60,.16,1.36),(sx*.46,.66,1.62)],[.034]*3,"couro","corpo")
        for i in range(5): cx((-.36+.18*i,-.345,2.36),(.080,.026,.235),"mad_g","corpo",mad); cx((-.36+.18*i,.665,2.36),(.080,.026,.235),"mad_g","corpo",mad)
        for sy in(-.365,.685): cx((0,sy,2.44),(.48,.022,.034),"ferro","corpo",gasto)
        cx((0,.16,2.86),(.56,.62,.035),"mad_g","corpo",mad)
        [cx((x_,y_,2.96),(.075 if abs(y_-.16)>.5 else .03,.03 if abs(y_-.16)>.5 else .075,.085),"mad_g","corpo",mad) for x_,y_ in [(a,b) for a in(-.46,-.15,.15,.46) for b in(-.43,.75)]+[(a,b) for a in(-.53,.53) for b in(-.10,.16,.42)]]
        s.tubo([(0,.55,2.85),(0,.56,3.75)],[.032,.024],"mad_g","corpo"); s.bola((0,.56,3.78),.050,"ouro","corpo"); P=[];F=[];Tm=[]; nx,nz=14,8
        for lado in(0,1):
            b0=len(P)
            for i in range(nx+1):
                for j in range(nz+1): u,w=i/nx,j/nz; P.append((.05*math.sin(u*7)*u+.006*lado,.58+.72*u,3.68-.42*w-(.10*math.sin(u*5))*u+(.16*abs(w-.5)-.04)*(u>.98)*0)); Tm.append(.5+.22*math.cos(u*7)+.1*(w<.1))
            for i in range(nx):
                for j in range(nz): k=b0+i*(nz+1)+j; f=(k,k+1,k+nz+2,k+nz+1); F.append(f if lado else f[::-1])
        s.peca("rubro",np.array(P),F,Tm,"corpo")
        [s.bola((sg*.03,.94,3.42),(.03,.12,.12),"ouro","corpo") for sg in(-1,1)]
        # testeira, placas e ariete nas presas
        v=Vol((-.42,-1.62,1.10),(.42,-.60,2.45),.0115); v.elip((0,-1.02,1.68),(.41,.45,.47),.01); v.elip((0,-.98,2.00),(.32,.34,.29),.12); X,Y,Z=v.xyz(); X=np.abs(X); f=v.f; s.vol("ferro",v.copia(np.maximum(np.maximum(np.abs(f)-.022,Y+1.02),np.maximum(1.60+.0*X-Z,.115-np.hypot(X-.255,Z-1.72)))),"cab",gasto); s.vol("ouro",v.copia(np.maximum(np.maximum(np.abs(f)-.034,Y+1.02),np.maximum(1.60-Z,np.minimum(X-.030,np.abs(Z-1.95)-.026)))),"cab"); s.bola((0,-1.40,1.94),(.080,.05,.080),"luz_g","cab")
        [s.espinho((a*.20,-1.32+.10*abs(a),2.12-.05*abs(a)),(a*.4,-.7,1),.30-.06*abs(a),.052,"ferro","cab") for a in(-1,0,1)]
        for sg in(-1,1): s.tubo([(sg*.44,-1.80,.90),(sg*.42,-2.06,.96),(sg*.28,-2.20,1.18)],[.096,.084,.064],"ferro","cab",gasto); [s.espinho((sg*(.45+.03*i),-1.72-.16*i,.90+.02*i),(sg*1,-.3,-.2),.17,.036,"ferro","cab") for i in range(3)]
        for n in("fl","fr","tl","tr"): a,b=A_(*J[n+"2"]),A_(*J[n+"3"]); [s.tubo([b*(1-u)+a*u+A_(math.cos(t)*.205,math.sin(t)*.205,0) for t in np.linspace(0,6.28,20)],[.052]*20,"ferro",n+"2",gasto,sub=3) for u in(.25,.55)]
        for sg in(-1,1):
            for y0 in(-.36,.16,.68): c=A_(sg*.66,y0,1.20); s.bola(c,(.035,.215,.215),"mad_g","corpo",lambda P,N:.12*np.sin(P[:,1]*40),sombra=True); s.tubo([c+A_(0,math.cos(t)*.215,math.sin(t)*.215) for t in np.linspace(0,6.28,20)],[.026]*20,"ferro","corpo",sub=3); s.bola(c+A_(sg*.03,0,0),(.045,.065,.065),"ferro","corpo")     # escudos pendurados
    g=chefe(c6.mamute,veste,{"p_mam":"0c0c18 1c1c30 34344c 545470 7c7c94 acacbc","couro_m":"14141c 2c2c38 4c4c5c 747484 a4a4b0","azul":"rubro","olho_am":"brasa"},{},lambda m,o,c:m in("gelo","azul") or m in("ouro","luz_g") and o in("corpo","cab"),(),1.06,90); s=S_["s"]; g.H=(g.H[0]+60,g.H[1]+110,(g.H[2]*g.H[1])/(g.H[1]+110)); FS=dict(tl=0,fl=.25,tr=.5,fr=.75)
    tr_=lambda a,b=0,l=0:{f"t{i}":(a+b*i,0,l) for i in range(6)}; anda=lambda f,A,J_:pp(f,FS,A,J_)
    def Q(f=None,cab=0,tr=(-4,-2),pp_={},A=24,**k): return dict(p=(anda(f,A,46) if f is not None else {})|tr_(*tr)|{"cab":(cab,0,0)}|pp_,no=1,**k)
    ore=lambda a:{"orel":(0,0,a),"orer":(0,0,-a)}; jo=lambda k:{"fl1":(-50*k,0,0),"fl2":(112*k,0,0),"fr1":(-44*k,0,0),"fr2":(108*k,0,0)}; jt=lambda k:{"tl1":(46*k,0,0),"tl2":(-96*k,0,0),"tr1":(42*k,0,0),"tr2":(-92*k,0,0)}
    AT=[Q(None,14,(-10,-6),ore(20),av=-.10),Q(None,24,(-16,-8),ore(30),av=-.24,pi=4),Q(.1,28,(-20,-8),ore(34),av=-.30,pi=6),Q(.35,26,(-20,-8),ore(10),30,av=.05,pi=5),Q(.60,24,(-18,-8),ore(-6),34,av=.40,pi=4),Q(.85,18,(-14,-8),ore(-14),34,av=.70,pi=2),Q(None,-24,(-30,-6),ore(24),av=.82,pi=-6),Q(None,-30,(-36,-5),ore(30),av=.80,pi=-8),Q(None,-8,(-16,-4),ore(10),av=.50),Q(None,4,(-6,-2),av=.18)]
    MO=[Q(None,-18,(-30,-5),ore(30),pi=-4),Q(None,-24,(-38,-5),ore(34),pi=-6,ro=4),Q(None,-10,(-24,-5),ore(10),pi=-2,ro=-5),Q(None,8,(-10,-4),jo(.35),pi=5,ro=4),Q(None,14,(-8,-5),jo(.7),pi=10,ro=-3),Q(None,16,(-8,-8),jo(1),pi=16),Q(None,10,(-8,-8),jo(1)|jt(.4),pi=10),Q(None,6,(-6,-8),jo(1)|jt(.9),pi=3),Q(None,10,(-6,-6),jo(1.05)|jt(1.05),pi=0,ro=2),Q(None,16,(-4,-5),jo(1.05)|jt(1.05),ro=5),Q(None,20,(-4,-4),jo(1.05)|jt(1.05),ro=6),Q(None,20,(-4,-4),jo(1.05)|jt(1.05),ro=6)]
    [m.update(t=max(0,.24*(i-7)+.04)) for i,m in enumerate(MO)]
    def cai_torre(s,g,arm,i):
        if i<7: return None
        O=[o for o in vivos(g) if o.name.startswith(("mad_g","rubro"))]; V_=[o for o in vivos(g) if o not in O]; [setattr(o,"hide_render",True) for o in V_]; n=[0]; R=desmonta(g,arm,lambda b:"tr",lambda n,c:dict(v=(U_(-1.2,1.2),U_(.2,1.1),U_(.6,1.8)),w=(U_(-3,3),U_(-3,3),U_(-2,2)),quica=.25)); [setattr(o,"hide_render",False) for o in V_]; [setattr(o,"hide_render",True) for o in O]
        for r in R: r.v=V((U_(-1.3,1.3),U_(.1,1.2),U_(.5,1.8))); r.w=V((U_(-3,3),U_(-3,3),U_(-2,2)))
        return R+fagulhas(g,[material("neve"),material("mad_g")],50,0,(.05,.6),.9,1.8,.080,1.8,1,.2,.6,fino=.5)
    EFE["mamute"]=cai_torre
    return roda2(g,s,[Q(None,3*math.sin(i*math.pi/3),(-4+3*math.sin(i*math.pi/3),-2,2*math.sin(i*math.pi/3+1)),ore(10*math.sin(i*math.pi/3))) for i in range(6)]+[Q(i/8,4*math.sin(i*math.pi/2),(-5+5*math.sin(i*math.pi/4),-2,3*math.sin(i*math.pi/4)),ore(12*math.sin(i*math.pi/4))|{"corpo":(0,2.5*math.sin(i*math.pi/4),0)},28) for i in range(8)]+AT+MO)
