"""CHEFES DO MAGMA: o corpo sai da criatura da mesma especie, com proporcao, cores, roupa, arma, golpe e morte proprios"""
import c7
from c16 import *
from c7 import bate,asa_couro,jato,rachas,pedra,pesos_fila,galope,respira,tomba,roda2,segs,passo
PAL.update({"espir":("1880a0 38ccd0 98f8e0 f4fff4",A_LUZ),"laranja":("e04810 fc8c1c ffc840 fff4b0",A_LUZ),"p_osg":("0c1612 1a2c20 2e4a2e 4c6e38 749048 a4b86c",A_PELE),"tinta":("4c0808 8c1410 c82c18 f06038",A_PELE),"sangue":("6c0410 b81420 f03838 ffa090",A_LUZ),"clarao":("f0a820 ffe068 fffbd0 ffffff",A_LUZ),"obsid":("08080e 14141e 26242f 3e3a4a 625c70 9890a4",(.40,.95,.40,30,.34)),"osso_v":("4a3428 947450 d0b080 f4e4bc",(.40,.90,.25,20,.12)),"negro":("08060c 16101c 281e30 42324c",A_PANO)})
AT_="Sword_Attack"; Bicho.unhas=[]      # mao fechada nao tem unha
def com(nome,extra):
    """a especie nasce com ossos a mais (nome,pai,ponto); devolve como desfazer"""
    e0=getattr(c7,nome); setattr(c7,nome,(lambda n,O,*a:e0(n,O+extra,*a)) if nome=="esq" else (lambda *a,**k:e0(*a,**(k|{"extra":list(k.get("extra",()))+extra})))); return lambda:setattr(c7,nome,e0)
def feito(nome,extra,*a,**k):
    volta=com(nome,extra)
    try: return chefe(*a,**k)
    finally: volta()
def mais(g,dw=0,dh=0,db=0): w,h,c=g.H; g.H=(w+dw,h+dh+db,(c*h+db)/(h+dh+db))
def anel(r,n,l,e,z=.03,c=(0,0)): return [((c[0]+cs(t)*r,c[1]+sn(t)*r,z),(cs(t)*.5,sn(t)*.5,1),l,e) for t in np.linspace(0,2*math.pi,n+1)[:-1]]
# ================================================================ 1 DIABRETE-MOR: cria copias falsas de si
def diabrete_mor():
    def veste(s,g,C):
        dz=g.dz; J=g.J; est=lambda P,N:.18*np.sin(P[:,2]*85+P[:,0]*40)
        for sg in(-1,1):
            s.tubo([C.p(sg*.085,.0,.115),C.p(sg*.190,.06,.200),C.p(sg*.330,.06,.190),C.p(sg*.390,-.03,.090),C.p(sg*.330,-.13,.030),C.p(sg*.262,-.16,.085)],[.074,.072,.060,.046,.030,.006],"chif","Head",est); s.tubo([C.p(sg*.045,-.04,.145),C.p(sg*.070,-.06,.250),C.p(sg*.045,-.12,.370)],[.040,.030,.005],"chif","Head",est)
            for u in(.16,.27): q_=C.p(sg*u,.06,.195); aro(s,q_,.075*C.K,.075*C.K,.016,"ouro","Head",16,"x")
        mechas(s,[([C.p(a*.035,-.150,-.140),C.p(a*.055,-.200,-.230),C.p(a*.020,-.185,-.350+.05*abs(a))],[.030,.032,.004]) for a in(-1,0,1)],"crina","Head"); [s.bola(C.p(0,-.190,-.255),(.034,.034,.020),"ouro","Head")]
        s.ombreira("obsid","ouro",(-1,1),(.125,.135,.105),(1.3,1.5,1.2,0,0),"obsid",None,tamE=.085); s.correia(True,"rubro",.034,"ouro"); c=s.frente(0,1.10+dz,.045); s.bola(c,(.052,.024,.052),"ouro","spine_02"); s.bola(c+A_(0,-.020,0),(.030,.016,.030),"brasa","spine_02")
        s.saiote("rubro",.812,lambda f:.40,2,.12,.035,.045,arco=(17,17),NA=30,barra=("ouro",.06))
        s.cabo([(0,-1.06,0),(.006,-.1,0),(0,.54,0)],[.021,.022,.020],"obsid"); H,o=s.H(); s.bola(H+A_(0,.56,0),.036,"brasa",o); H=H+A_(0,-.34,0); s.bola(H+A_(0,-.70,0),(.044,.050,.044),"ouro",o); s.espinho(H+A_(0,-.72,0),(0,-1,0),.42,.040,"ferro_n",o)
        for sg in(-1,1): s.tubo([H+A_(0,-.72,0),H+A_(sg*.12,-.74,0),H+A_(sg*.165,-.86,0),H+A_(sg*.125,-1.06,0)],[.028,.030,.026,.004],"ferro_n",o); s.espinho(H+A_(sg*.155,-.80,0),(sg*1,-.1,0),.08,.020,"ferro_n",o)
        chamas(s,[(A_(J["hand_l"].x+.09,J["hand_l"].y-.05,J["hand_l"].z+.03),(0,0,1),.36,.085)],"hand_l",5,"magi",2)
        chamas(s,anel(.55,12,.42,.08),"fx1",2,"magi",7); chamas(s,anel(.80,16,.70,.10),"fx2",2,"magi",8)
    g=chefe(c7.diabrete,veste,{"p_dia":"1c0618 480c28 841830 bc3038 e8605c fca890","memb_v":"140820 2c1044 502070 8038a0 b870d0","fogo0":"magi0","fogo1":"magi1","fogo2":"magi2"},dict(tw=.86,br=.76,pn=.80,mos="punho"),lambda m,o,c:m=="chif" and o=="Head" or m[:4]=="fogo" and o!="Head",[("fx1","root",(0,0,.05)),("fx2","root",(0,0,.05))],1.26,86)
    QFX.update({17:("fx1",),18:("fx2",),19:("fx2",),20:("fx1",)}); W=lambda L,n:[k|dict(asa=14+34*cs(2*math.pi*i/n*2),asb=20*cs(2*math.pi*i/n*2-.8)) for i,k in enumerate(L)]; I=lambda f,**k:q("Idle_Loop",f,mira=-86,**k)
    AT=[I(4,pi=-5,asa=30),I(8,pi=-10,al=.06,asa=54,asb=20),I(12,pi=-14,al=.22,asa=64,asb=34),I(16,pi=-10,al=.30,asa=20,asb=-10,ya=120),I(16,pi=0,al=.24,asa=-6,asb=-16,ya=240),q(AT_,7.3,al=.16,pi=-6,asa=40,ya=360),q(AT_,8.3,av=.05,al=.10,asa=60,asb=20,ya=360),q(AT_,9.8,av=.20,pi=8,asa=30,ya=360),q(AT_,12,av=.24,pi=10,asa=10,ya=360),q(AT_,26,av=.04,ya=360)]
    MO=morre("diabrete",("Hit_Chest",4,dict(pi=-6,asa=40)),("Hit_Head",6,dict(pi=6,asa=-10)),("Hit_Knockback",3,dict(al=.05,asa=50)),("Crouch_Fwd_Loop",0,dict(pi=6,asa=10)),("Crouch_Fwd_Loop",0,dict(pi=16,asa=-10,ya=40)),("Crouch_Fwd_Loop",0,dict(pi=20,asa=-20,ya=160,esc=.88)),("Crouch_Fwd_Loop",0,dict(pi=20,asa=-26,ya=320,esc=.66)),("Crouch_Fwd_Loop",0,dict(pi=20,asa=-30,ya=520,esc=.40)),*[("Crouch_Fwd_Loop",0,dict(esc=.001)) for _ in range(4)],efeito=lambda s,g,arm,i:fagulhas(g,[material("magi1"),material("memb_v"),material("escuro")],80,.12,(.1,1.5),.35,1.7,.070,1.7,.4,1.1,fino=.45) if i>=4 else None)
    return g,W(PAR("Idle_Loop",60,mira=-84),6)+W(AND(bal=1.4,mira=-82),8)+AT+MO
# ================================================================ 2 MORCEGO REI: suga vida voando
def morcego_rei():
    def veste(s,g,C):
        coroa(s,C,.092,.078,.076,9,.13,"ouro",-.005,"sangue","cab"); [s.tubo([C.p(sg*.030,-.128,-.040),C.p(sg*.032,-.142,-.095),C.p(sg*.028,-.130,-.150)],[.022,.018,.003],"marfim2","cab") for sg in(-1,1)]
        w=Vol((-.42,-.46,.70),(.42,.42,1.44),.0095); w.elip((0,.01,1.06),(.21,.20,.24)); s.pelagem(w,lambda P,N:(P[:,2]>1.02)&(P[:,2]<1.24),.036,.24,.042,lambda P,N:np.stack([N[:,0]*1.1,N[:,1]*.9,np.full(len(P),-.35)],1),"arminho","corpo",.7,.3)       # gola real
        c=A_(0,-.235,1.00); s.bola(c,(.080,.034,.090),"ouro","corpo"); s.bola(c+A_(0,-.030,0),(.050,.024,.060),"sangue","corpo",lambda P,N:.1+.3*N[:,2]); [s.espinho(c+A_(cs(t)*.07,0,sn(t)*.08),(cs(t),-.1,sn(t)),.06,.018,"ouro","corpo") for t in np.arange(8)*.785]
        for sg,l in((1,"l"),(-1,"r")):
            s.tubo([(sg*.80,-.02,1.38),(sg*.84,-.12,1.50),(sg*.78,-.24,1.54)],[.040,.034,.004],"marfim2","asa2"+l); aro(s,(sg*.62,.005,1.31),.070,.070,.024,"ouro","asa1"+l,16,"x"); aro(s,(sg*.38,.02,1.22),.078,.078,.024,"ouro","asa1"+l,16,"x")
            for x_,y_,z_ in((1.60,.10,1.24),(1.40,.18,.86),(1.01,.20,.67)): s.espinho((sg*x_,y_,z_),(sg*.5,.1,-.8),.16,.030,"marfim2","asa2"+l)
        rg=np.random.default_rng(3)                                       # sangue que vem do alvo ate a boca
        for k in range(3):
            for i in range(13): u=(i+k/3)/13; a=u*9+k; r=.03+.20*u; s.bola((cs(a)*r,-.36-1.05*u,1.12-.42*u+sn(a)*r*.7),(.030+.030*rg.random(),)*3,"sangue",f"fx{k+1}",lambda P,N:.1+.3*N[:,2],h=.007)
    ex=[(f"fx{k}","corpo",(0,-.3,1.)) for k in(1,2,3)]
    g=feito("esq",ex,c7.morcego,veste,{"p_mrc":"0a0610 1a1024 30203e 503660 7c5890 b08cc0","memb_v":"1c0408 4c0810 88141c c03028 ec7850","olho_am":"sangue"},{},lambda m,o,c:m[:4]=="fogo",(),1.22,70); s=S_["s"]; c=lambda f,d=0:cs(2*math.pi*(f-d)); F=lambda p,**k:dict(p=p,pv=1.0,**k); pe=lambda a:{"pel":(a,0,0),"per":(a,0,0)}
    ID=[F(bate(10+42*c(i/6),30*c(i/6,.14))|{"mand":(10,0,0)}|pe(10*c(i/6)),al=.42-.08*c(i/6,.1)) for i in range(6)]; AN=[F(bate(6+50*c(i/8),34*c(i/8,.14),-6,10)|{"mand":(8,0,0)}|pe(44),al=.44-.10*c(i/8,.1),pi=20,ro=6*sn(math.pi*i/4)) for i in range(8)]
    b=lambda a,d,m,cb=0,v=0:bate(a,d,v,v)|{"mand":(m,0,0),"cab":(cb,0,0)}
    AT=[F(b(50,30,10,-8),al=.52,pi=-14),F(b(62,44,30,-16),al=.62,pi=-24),F(b(10,10,46,-10,34)|pe(-40),al=.50,pi=16,av=.30),F(b(-6,-14,50,6,46)|pe(-60),al=.34,pi=26,av=.52),F(b(34,24,14,14,26)|pe(-60),al=.34,pi=12,av=.52,fx=("fx1",)),F(b(-4,-10,22,8,26)|pe(-60),al=.40,pi=12,av=.48,fx=("fx2",),esc=1.02),F(b(40,26,14,14,20)|pe(-60),al=.40,pi=10,av=.44,fx=("fx3",),esc=1.05),F(b(-2,-10,22,6,20)|pe(-50),al=.46,pi=6,av=.36,fx=("fx1",),esc=1.08),F(b(56,40,6,-20),al=.50,pi=-20,av=.20,esc=1.06),F(b(0,-10,8),al=.44,av=.06)]
    fe=lambda k:bate(-30*k,-60*k,60*k,50*k)
    MO=[F(b(50,40,40,-20),al=.46,pi=-24),F(b(64,50,44,-24),al=.56,pi=-34),F(fe(.4)|{"mand":(30,0,0)},al=.60,pi=-10,ya=60),F(fe(.8)|{"mand":(20,0,0),"cab":(20,0,0)},al=.52,pi=10,ya=200),F(fe(1)|{"cab":(30,0,0)},al=.36,pi=16,ya=380),F(fe(1)|{"cab":(30,0,0)},al=.18,pi=16,ya=560),F(fe(1)|{"cab":(34,0,0)},no=1,pi=20,ya=690)]+[F(bate(a,d,v,v)|{"cab":(cb,0,0),"mand":(20,0,0)},no=1,pi=p_,ya=720) for a,d,v,cb,p_ in((-10,-20,40,20,44),(10,6,20,0,70),(4,2,6,-14,84),(5,4,4,-16,86),(5,4,4,-16,86))]
    EFE["morcego"]=lambda s,g,arm,i:fagulhas(g,[material("sangue"),material("p_mrc"),material("memb_v")],44,.1,(.2,1.2),.5,1.4,.060,1.6,.6,.7,fino=.3) if i>=2 else None
    [m.update(t=max(0,.1*(i-5))) for i,m in enumerate(MO)]; return roda2(g,s,ID+AN+AT+MO)
# ================================================================ 3 ORC SENHOR DA GUERRA: furioso com pouca vida
def orc_senhor():
    for k in range(3): PAL[f"vene{k}"]=("840810 cc1c14 f85428 ffa850 ffe8a0",A_LUZ)
    g=ossatura("orc_senhor",ombro=.185,quadril=.085,perna=.78,ossos=CAPA(1.36,.22)+[("fx1","spine_02",(0,.05,1.1))]); g.ppu=100; g.H=(540,460,.24); s=Bicho(g); s.corpo(tw=1.34,td=1.32,cint=1.0,br=1.30,pn=1.22,musc=1,mao=1.32,pe=1.25); dz=g.dz; x,y,z=s.b.xyz(); Z=z-dz; J=g.J
    pint=lambda c:(np.abs(ruido(c,(5,5,5),8))<.05)&(c[:,2]>1.0+dz)&(np.abs(c[:,0])>.10); s.vol("p_osg",s.b.copia(s.b.f+0),s.PB,lambda P,N:PELE(P,N,dz),div=[("tinta",pint)])
    C=Cab(g,1.32,(0,-.190,1.520),(-.42,-.42,-.30),(.42,.36,.40)); E,L=C.E,C.L; E((0,.020,.060),(.146,.168,.122)); E((0,-.040,-.085),(.146,.134,.100),.05); E((0,-.142,-.142),(.098,.056,.050),.035); E((.108,-.070,-.118),(.054,.078,.064),.03); E((.098,-.112,-.012),(.046,.045,.032),.022); L([(.012,-.178,.036),(.060,-.168,.052),(.120,-.115,.082)],[.032,.036,.026],.016); E((.062,-.172,.012),(.044,.036,.024),.008,(0,-20,0),True)
    L([(0,-.172,.030),(0,-.206,-.012)],[.018,.024],.015); E((0,-.208,-.026),(.030,.026,.024),.012); E((.030,-.190,-.032),(.021,.024,.018),.008); E((.020,-.222,-.044),(.010,.012,.007),.004,sub=True); E((0,-.140,-.075),(.096,.066,.052),.03); L([(0,-.214,-.082),(.040,-.202,-.086),(.088,-.158,-.098)],[.012,.012,.008],.010,True); L([(0,-.196,-.112),(.045,-.186,-.112),(.085,-.150,-.112)],[.021,.020,.014],.014); L([(.140,.030,.030),(.205,.050,.070),(.285,.075,.135)],[.040,.034,.006],.018); L([(.165,.018,.040),(.215,.028,.075),(.258,.050,.112)],[.018,.016,.006],.010,True)
    s.vol("p_osg",C.v,"Head",lambda P,N:.07*ruido(P,(16,16,16),3)-.26*np.exp(-((np.abs(C.l(P)[:,0])-.062)/.045)**2-((C.l(P)[:,2]-.014)/.024)**2)*(C.l(P)[:,1]<-.1),div=[("tinta",lambda c:(lambda q_:(q_[:,1]<-.03)&(np.abs(q_[:,2]-.012)<.030)|(q_[:,1]<-.05)&(np.abs(np.abs(q_[:,0])-.062)<.016)&(q_[:,2]<.02)&(q_[:,2]>-.075))(C.l(c)))]); s.olho(C,.062,-.168,.013,(.031,.018,.018),"brasa","branco",rot=22)
    s.dentes(C,[((.056,-.186,-.118),(.086,-.236,-.060),(.076,-.232,.030))],(.034,.030,.006)); s.dentes(C,[((.022,-.196,-.104),(.023,-.216,-.086),(.022,-.216,-.060))],(.015,.014,.006)); [s.tubo([C.p(sg*.086-.0,-.234,-.050),C.p(sg*.084,-.238,-.030)],[.042,.040],"ouro","Head") for sg in(-1,1)]; aro(s,C.p(0,-.238,-.060),.036,.036,.010,"ouro","Head",14)
    mechas(s,[([C.p(a*.030,-.06+.05*i,.165+.012*i),C.p(a*.030,.02+.055*i,.270-.012*i),C.p(a*.026,.12+.05*i,.250-.05*i)],[.034,.042,.006]) for i in range(5) for a in(-1,0,1)],"crina","Head",.05); e=C.p(0,.20,.13); s.bola(e,(.060,.060,.050),"ouro","Head"); mechas(s,[([e,e+A_(a*.05,.13,-.05),e+A_(a*.07,.17,-.30),e+A_(a*.04,.13,-.52)],[.050,.052,.040,.005]) for a in(-1,0,1)],"crina","Head",.05)
    m=np.maximum(np.maximum(.93-Z,Z-1.33+.20*np.exp(-(x/.07)**2)*(y<0)),x-s.X(.255)); s.pele_m("ferro_n",m,.030,None,gasto); s.pele_m("ouro",np.maximum(m,np.minimum(Z-.955,np.minimum(1.30-.20*np.exp(-(x/.07)**2)*(y<0)-Z,.10))),.040); cranio(s,s.frente(0,1.12+dz,.085),.105,"spine_02"); [s.espinho(s.frente(sg*.17,1.12+dz,.03),(sg*.4,-1,.1),.10,.030,"ferro_n","spine_02") for sg in(-1,1)]
    s.capa("peloe",None,1.40+dz,.98,.28,.54,.22,.34); s.ombreira("ferro_n","ouro",(-1,1),(.195,.205,.170),(1.6,1.9,1.6,1.4,0),"ferro_n",None,pinta=gasto,tamE=.12)
    for sg in(-1,1): cranio(s,A_(sg*(s.X(.33)),-.17,s.az+.06),.070,s.OM); s.tubo([A_(sg*.17,.20,1.36+dz),A_(sg*.33,.30,1.56+dz),A_(sg*.42,.26,1.86+dz),A_(sg*.34,.14,2.12+dz)],[.066,.060,.042,.006],"osso_v","spine_03",lambda P,N:.16*np.sin(P[:,2]*60)); s.tubo([A_(sg*.32,.295,1.54+dz),A_(sg*.355,.297,1.60+dz)],[.074,.070],"ouro","spine_03")
    s.bracad(.635,.845,"ferro_n","ouro","pelo",0,.026); s.saiote("rubro",.800,lambda f:.24+.06*max(0,f)**4,13,.45,.055,.034); s.saiote("ferro_n",.812,lambda f:.33*(1-abs(f)*.3),1,.10,.045,.058,arco=(14,14),NA=30,barra=("ouro",.07)); s.cinto(.835,"couro",.052,"ouro","ouro",.050,1.6); s.botas(.28,"bota","pelo",True,.026); s.pele_m("ferro_n",np.maximum(np.maximum(z-s.Zp(.46),s.Zp(.20)-z),.02-x),.034,lado_osso("calf"),gasto)
    for sg,L_ in((1,"_l"),(-1,"_r")): q_,n=s.perna(s.Zp(.43),-math.pi/2,.030); s.espinho(q_*A_(sg,1,1),(0,-1,.4),.11,.044,"ferro_n","calf"+L_)
    s.cabo([(0,-.98,0),(.006,-.2,0),(0,.62,0)],[.027,.028,.026],"madeira"); H,o=s.H(); P1=[(.02,-.62),(.10,-.60),(.17,-.50),(.27,-.42),(.36,-.44),(.415,-.56),(.43,-.72),(.40,-.88),(.34,-1.00),(.25,-1.00),(.16,-.92),(.09,-.84),(.02,-.84)]; [s.lamina([(a*m_,b) for a,b in P1],range(3,9),"ferro_n",osso=o,esp=.030) for m_ in(1,-1)]; [s.lamina([(a*m_*.62+.03*m_,(b+.73)*.55-.73) for a,b in P1],(),"rubro",osso=o,esp=.036) for m_ in(1,-1)]; s.vol("ouro",Vol(H+A_(-.09,-.90,-.09),H+A_(.09,-.56,.09),.008,False).caixa(H+A_(0,-.73,0),(.050,.130,.048),.006),o); s.espinho(H+A_(0,-.96,0),(0,-1,0),.20,.036,"ferro_n",o); s.bola(H+A_(0,.64,0),.044,"ouro",o)
    chamas(s,[((cs(t)*.34,.08+sn(t)*.26,.75+.35*(i%3)),(cs(t)*.8,sn(t)*.8,1.),.62,.105) for i,t in enumerate(np.linspace(0,6.28,13)[:-1])],"fx1",3,"vene",5)       # aura da furia
    s.fecha(); g.fio=((-.35,-.95,0),(.35,-.95,0)); O="OverhandThrow"; QFX.update({q_:("fx1",) for q_ in(15,16,17,18,19,20,21)}); I="Idle_Loop"
    AT=[q(O,2,av=-.04,pi=4),q(I,0,pi=16,mira=-60),q(I,6,pi=-14,mira=-80,al=.02),q(I,10,pi=-18,mira=-86,al=.03),q(O,6,av=-.08,wa=30,pi=-8,vento=14),q(O,7.4,av=.02,wa=34,pi=-6,al=.16,vento=22),q(O,9.2,av=.24,pi=4,al=.10,vento=34),q(O,12,av=.42,pi=10,vento=30),q(O,16,av=.42,pi=8,vento=12),q(O,28,av=.06)]
    return g,PAR(vento=6)+AND(vento=12,bal=1.4)+AT+morre("orc_senhor",("Hit_Chest",4,dict(pi=-6)),("Hit_Head",6,dict(pi=4,rola=5)),("Walk_Loop",4,dict(rola=-7,pi=4)),("Walk_Loop",14,dict(rola=6,pi=8)),("Crouch_Fwd_Loop",0,dict(pi=2)),("Crouch_Fwd_Loop",0,dict(pi=-10)),("Crouch_Fwd_Loop",0,dict(pi=6)),("Crouch_Fwd_Loop",7,dict(pi=30)),("Swim_Fwd_Loop",5,dict(pi=12)),("Swim_Fwd_Loop",7,dict(pi=-5,al=.03)),("Swim_Fwd_Loop",8,{}),("Swim_Fwd_Loop",8,{}),efeito=lambda s,g,arm,i:fagulhas(g,[material("escuro"),material("terra"),material("ferro_n")],46,.80,(.02,.25),.75,1.5,.070,1.6,.5,.6,fino=.6) if i>=8 else None)
# ================================================================ 4 CERBERO: tres cabecas, tres alvos por ataque
YW={"L":46,"R":-46}; PV=A_(0,-.36,.90); DS={"L":A_(.10,.02,-.07),"R":A_(-.10,.02,-.07)}
def rz(P,l): a=math.radians(YW[l]); P=np.asarray(P,float)-PV; return np.stack([P[...,0]*cs(a)-P[...,1]*sn(a),P[...,0]*sn(a)+P[...,1]*cs(a),P[...,2]],-1)+PV+DS[l]
def eu(e,l): Z_=Matrix.Rotation(math.radians(YW[l]),3,"Z"); M=Z_@Matrix.Rotation(math.radians(e[2]),3,"Z")@Matrix.Rotation(math.radians(e[1]),3,"Y")@Matrix.Rotation(math.radians(e[0]),3,"X")@Z_.inverted(); return tuple(math.degrees(v) for v in M.to_euler("XYZ"))
def cerbero():
    pc,cb=(0,-.54,.92),(0,-.76,1.02); ma=tuple(A_(*cb)+A_(0,-.02,-.05)); ex=[(n+l,p+(l if p!="corpo" else ""),tuple(rz(j,l))) for l in "LR" for n,p,j in(("pesco","corpo",pc),("cab","pesco",cb),("mand","cab",ma))]
    def veste(s,g,C):
        PT=PELO_T((22,18,18),.12); novos=[]
        for m,P,F,t,o,sv in s.pecas:
            w=o(np.asarray(P)) if callable(o) else {o:np.ones(len(P))}; w={b:v for b,v in w.items() if np.max(v)>0}
            if set(w)<={"pesco","cab","mand"}: novos+=[(m,rz(P,l).astype(np.float32),F,t,(lambda P,w=w,l=l:{b+l:v for b,v in w.items()}),sv) for l in "LR"]
        s.pecas+=novos
        for l in "LR":
            a,b,c=[A_(*rz(p,l)) for p in((0,-.40,.90),(0,-.56,.97),(0,-.76,1.05))]; a=a*A_(.55,1,1); v=Vol(np.minimum(a,c)-.34,np.maximum(a,c)+.34,.0115,False); v.cap(V(a),V(b),.24,.21,.02); v.cap(V(b),V(c),.21,.185,.04); W=segs(("corpo",a,(a+b)/2,.24),("pesco"+l,b,c,.20)); s.vol("p_cao",v,W,PT); s.pelagem(v,lambda P,N:(N[:,2]<.9)&(P[:,2]>.70),.050,.15,.038,(0,.5,-.6),"p_cao",W,.40,.25)
        v=Vol((-.50,-.95,.32),(.50,.90,1.40),.0115); v.elip((0,-.34,.84),(.315,.38,.34),.01); v.elip((0,.10,.82),(.21,.34,.21),.12); v.elip((0,.44,.80),(.24,.28,.25),.10); X,Y,Z=v.xyz(); W=segs(("corpo",(0,-.36,.84),(0,.12,.82),.28),("anca",(0,.22,.82),(0,.58,.80),.22))
        for i,(y0,y1) in enumerate(((-.08,.18),(.14,.40),(.36,.64))): m=np.maximum(np.maximum(y0-Y,Y-y1),.80+.05*np.cos((Y-y0)*12)-Z); e=.040+.05*(Y-y0); s.vol("obsid",casca(v,e,m),W,gasto); s.vol("ouro",casca(v,e+.010,np.maximum(m,y1-.030-Y)),W); s.espinho((0,(y0+y1)/2,1.05),(0,.4,1),.26,.050,"obsid",W)
        for n in("fl","fr","tl","tr"): b,c=A_(*g.J[n+"2"]),A_(*g.J[n+"3"]); [aro(s,b*(1-u)+c*u,r,r,.024,"ferro_n",n+"2",16,"z") for u,r in((.45,.084),(.75,.078))]
        for l,p in(("L",rz((0,-.80,.80),"L")),("",A_(0,-.80,.80)),("R",rz((0,-.80,.80),"R"))): [aro(s,A_(*p)+A_(0,.0,-.075*i),.030,.048,.014,"ferro_n","pesco"+l,12,"y" if i%2 else "x") for i in range(3)]       # correntes partidas nas coleiras
    g=feito("fera",ex,c7.cao,veste,{"p_cao":"0a0810 181420 2c2430 483a44 6c5a60 9c8880","aco_n":"ouro"},{},None,(),1.22,70); s=S_["s"]; X=lambda p,**k:dict(p=p,no=1,**k)
    def tres(f,dif=None):
        p=dict(f["p"])
        for i,l in enumerate("LR"):
            for n in("pesco","cab","mand"): e=(dif or {}).get(n+l,p.get(n,(0,0,0))); p[n+l]=eu(tuple(e)[:3],l)
        return f|{"p":p}
    H_=lambda pe=0,ca=0,m=4:dict(pesco=(pe,0,0),cab=(ca,0,0),mand=(m,0,0)); lad=lambda l,h:{k+l:v for k,v in h.items()}; ag={"fl1":(-34,0,0),"fl2":(62,0,0),"fr1":(-28,0,0),"fr2":(56,0,0),"tl1":(-22,0,0),"tl2":(40,0,0),"tl3":(-24,0,0),"tr1":(-26,0,0),"tr2":(44,0,0),"tr3":(-24,0,0)}
    ro,mo,no_=H_(-24,-10,40),H_(20,10,4),H_(0,0,14); me=lambda k:{a:tuple(c_*k for c_ in b) for a,b in ag.items()}
    AT=[tres(X(me(.5)|H_(-10,-6,10)),lad("L",H_(-14,-6,16))|lad("R",H_(-6,0,8))),tres(X(me(.8)|H_(-14,-8,20)),lad("L",ro)|lad("R",H_(-14,-6,16))),tres(X(me(.3)|H_(-16,-8,26),av=.06,ya=-10,pv=.5),lad("L",H_(4,0,46))|lad("R",H_(-20,-8,30))),tres(X(me(.2)|H_(-20,-10,36),av=.10,ya=-14,pv=.5),lad("L",mo)|lad("R",ro)),tres(X(me(.2)|ro,av=.14,ya=8,pv=.5),lad("L",H_(10,4,6))|lad("R",H_(4,0,46))),tres(X(me(.3)|H_(-28,-12,44),av=.16,ya=14,pv=.5,pi=-6),lad("L",no_)|lad("R",mo)),tres(X(me(.1)|H_(4,0,48),av=.34,sal=.08,pi=2),lad("L",no_)|lad("R",H_(10,4,6))),tres(X(me(.4)|H_(22,12,4),av=.44,pi=8),lad("L",ro)|lad("R",ro)),tres(X(me(.3)|H_(12,6,6),av=.30,pi=3),lad("L",no_)|lad("R",no_)),tres(X(H_(0,0,8),av=.08))]
    ID=[tres(f,lad("L",H_(4*sn(i*math.pi/3+2),5*sn(i*math.pi/3+1),10+6*sn(i)))|lad("R",H_(4*sn(i*math.pi/3+4),-5*sn(i*math.pi/3+3),6))) for i,f in enumerate(respira({"mand":(10,0,0)}))]; AN=[tres(f,lad("L",H_(7*sn(i*math.pi/4+1.5),0,18))|lad("R",H_(7*sn(i*math.pi/4+3),0,8))) for i,f in enumerate(galope(8,40,76,.08,6,p={"mand":(14,0,0)}))]
    MO=[tres(f,lad("L",H_(*a))|lad("R",H_(*b))) for f,a,b in zip(tomba(H_(-24,0,34),H_(-34,0,40)),((-10,0,20),(10,8,10),(30,16,6),*[(34,20,16)]*9),((-20,0,30),(-30,-10,44),(-10,0,40),(20,10,20),*[(30,16,10)]*8))]
    EFE["cao"]=lambda s,g,arm,i:fagulhas(g,[material("brasa"),material("obsid"),material("escuro")],50,.90,(.05,.5),.5,1.7,.060,1.4,.5,.8,fino=.4) if i>=6 else None
    return roda2(g,s,ID+AN+AT+MO)
# ================================================================ 5 SALAMANDRA RAINHA: deixa pocas de lava
def salamandra_rainha():
    R0=lambda y:float(np.interp(y,[-.05,.2,.42,.62,.95,1.32,1.6,2.1,2.7],[.12,.14,.135,.185,.215,.175,.115,.070,.012]))
    def veste(s,g,C):
        coroa(s,C,.070,.066,.062,9,.12,"ouro",.045,"brasa","s0"); s.bola(C.p(0,-.030,.092),(.040,.034,.046),"sangue","s0")
        nv=lambda t,a:.30+.52*t-.20*(abs(a)<.16); [folhas(s,[(A_(sn(a)*.10,y,cs(a)*.10+.02),(sn(a)*1.0,ab,cs(a)*1.0),(0,-1,.2),l*(1-.10*abs(a)),.085,.06,None) for a in np.linspace(-1.75,1.75,n)],m,b,11,5,nv) for y,ab,l,m,b,n in((.30,.75,.40,"leque","s1",11),(.24,.45,.30,"leque2","s1",9))]       # leque da nuca
        for y,b in((.44,"s2"),(1.60,"s9"),(1.86,"s11"),(2.10,"s12")): aro(s,(0,y,0),R0(y)+.012,R0(y)*.92+.012,.022,"ouro",b)
        [s.espinho((sg*R0(y)*.45,y,R0(y)*.80),(sg*.5,.5,1),.17,.034,"obsid",f"s{int(y/.17)}") for y in np.arange(.66,1.6,.18) for sg in(-1,1)]
        for k,(rx,ry,cy) in enumerate(((.34,.26,-.98),(.60,.44,-1.06))):
            v=Vol((-rx-.12,cy-ry-.12,-.05),(rx+.12,cy+ry+.12,.12),.009,False); X,Y,Z=v.xyz(); a=np.arctan2(Y-cy,X); r=np.sqrt((X/rx)**2+((Y-cy)/ry)**2)*(1+.10*np.sin(a*3+1)+.06*np.sin(a*7)); v.f=np.maximum(np.maximum((r-1)*rx,Z-.014-.014*(np.abs(r-.93)<.10)),-.004-Z).astype(np.float32); pr=lambda c,rx=rx,ry=ry,cy=cy:np.sqrt((c[:,0]/rx)**2+((c[:,1]-cy)/ry)**2)*(1+.10*np.sin(np.arctan2(c[:,1]-cy,c[:,0])*3+1)+.06*np.sin(np.arctan2(c[:,1]-cy,c[:,0])*7))
            s.vol("carne_f",v,f"fx{k+3}",lambda P,N:.30*ruido(P,(9,9,9),2)+.10,0,False,div=[("obsid",lambda c:(pr(c)>.88)|(ruido(c,(7,7,7),4)>.50))]); rg=np.random.default_rng(k); [s.bola((rg.uniform(-.55,.55)*rx,cy+rg.uniform(-.55,.55)*ry,.03),(.05,.05,.045),"brasa",f"fx{k+3}",lambda P,N:.1+.3*N[:,2],h=.008) for _ in range(4+3*k)]; chamas(s,[((rg.uniform(-.7,.7)*rx,cy+rg.uniform(-.6,.6)*ry,.02),(0,0,1),.24,.050) for _ in range(4+4*k)],f"fx{k+3}",2,"fogo",4+k)
    PAL.update({"leque":("7c1008 c83410 f88020 fcd058",A_PELO),"leque2":("3c0828 7c1440 c03050 f07868",A_PELO)})
    g=feito("esq",[("fx3",None,(0,-1,.02)),("fx4",None,(0,-1,.02))],c7.salamandra,veste,{"p_sal":"0a0810 1a141e 2e2430 4a3a44 705a5c a08880","manch":"a02c08 e06410 fcac28 fff08c","barr_s":"4c0c18 902028 d44c30 f89858 fcd89c"},{},None,(),1.24,100); s=S_["s"]; N_=16; nm=[f"s{i}" for i in range(N_)]; PX=("fl","fr","tl","tr"); sen=sn
    def crv(f,amp=.13,hc=.24,av=0,h=.185): return [(.7*amp*sen(f),-.62-av,hc),(.5*amp*sen(f+.5),-.36-av*.6,hc-.01),(-.4*amp*sen(f),-.08,h),(-amp*sen(f+.4),.28,h),(-.4*amp*sen(f+1.2),.62,h),(amp*1.3*sen(f+2.0),1.0,h-.07),(amp*2.0*sen(f+2.9),1.42,.07),(amp*2.2*sen(f+3.7),1.85,.04)]
    def pt(f,A=32): r={}; [r.update({n+"1":(0,(-26*max(0,sen(2*math.pi*(f+o)))) if n[1]=="l" else 26*max(0,sen(2*math.pi*(f+o))),(A*cs(2*math.pi*(f+o)))*(1 if n[1]=="l" else -1))}) for n,o in(("fl",0),("tr",0),("fr",.5),("tl",.5))]; return r
    F=lambda c,p={},m=4,fx=(),**k:dict(c=[(nm,c)],p={"mand":(m,0,0)}|p,fx=fx,**k); ID=[F(crv(i*math.pi/3,.07,.30+.03*sen(i*math.pi/3))) for i in range(6)]; AN=[F(crv(-i*math.pi/4,.18,.28),pt(i/8)) for i in range(8)]
    AT=[F(crv(.4,.10,.36,.04),m=8),F(crv(.8,.16,.46,-.08),m=12),F(crv(.4,.10,.60,-.18),m=20),F(crv(0,.05,.66,-.20),m=30),F(crv(0,.03,.50,.0),m=42,fx=("fx1",)),F(crv(0,.03,.40,.06),m=44,fx=("fx1","fx3")),F(crv(.2,.05,.36,.04),m=40,fx=("fx1","fx4")),F(crv(.6,.10,.34,-.06),m=20,fx=("fx4",)),F(crv(1,.12,.34,-.10),m=10,fx=("fx4",)),F(crv(.5,.08,.30),m=6,fx=("fx3",))]
    MO=[F(crv(0,.06,.46,-.10),m=34),F(crv(1,.20,.56,-.14),m=42),F(crv(2.2,.26,.50,-.10),m=30),F(crv(3.6,.22,.36),m=20),F(crv(4.6,.24,.24),m=12),F(crv(5.2,.26,.17),m=8),F(crv(5.6,.28,.13,0,.15),m=6,fx=("fx3",)),F(crv(5.8,.29,.11,0,.13),m=8,fx=("fx4",)),*[F(crv(5.8,.29,.11,0,z_),m=8,fx=("fx4",),al=a) for z_,a in((.12,-.03),(.12,-.06),(.12,-.08),(.12,-.08))]]
    EFE["salamandra"]=lambda s,g,arm,i:fagulhas(g,[material("brasa"),material("obsid"),material("leque")],40,.55,(.02,.3),.7,1.5,.055,1.6,.6,.8,fino=.4) if i>=5 else None
    [m.update(t=max(0,.1*(i-5))) for i,m in enumerate(MO)]; return roda2(g,s,ID+AN+AT+MO)
# ================================================================ 6 SUMO CULTISTA: sacrifica aliados para se curar
def sumo_cultista():
    def veste(s,g,C):
        dz=g.dz; J=g.J; x,y,z=s.b.xyz(); Z=z-dz; est=lambda P,N:.18*np.sin(P[:,2]*90+P[:,0]*50)
        for sg in(-1,1): s.tubo([C.p(sg*.095,-.02,.120),C.p(sg*.215,.02,.210),C.p(sg*.330,.02,.330),C.p(sg*.330,-.02,.480),C.p(sg*.250,-.06,.570)],[.060,.056,.044,.028,.004],"osso_v","Head",est); aro(s,C.p(sg*.170,.005,.178),.058*C.K,.058*C.K,.016,"ouro","Head",16,"x")
        v=C.v.copia(np.full_like(C.v.f,.25)); [v.elip(C.p(0,.02+.01*i,.13+.055*i),[q_*C.K for q_ in(.085-.012*i,.095-.012*i,.075)],.03) for i in range(4)]; s.vol("negro",v,"Head",lambda P,N:.10*np.sin(P[:,2]*60)); s.espinho(C.p(0,.05,.34),(0,.1,1),.16,.034,"ouro","Head"); s.bola(C.p(0,-.085,.205),(.050,.028,.062),"ouro","Head"); s.bola(C.p(0,-.106,.205),(.030,.018,.040),"brasa","Head")       # mitra
        [s.espinho(C.p(sn(a)*.132,-.115+.05*abs(sn(a)),-.01+.15*cs(a)),(sn(a),-.35,cs(a)),.13 if i%2 else .09,.022,"ouro","Head") for i,a in enumerate(np.linspace(-2.3,2.3,11))]      # raios em volta da mascara
        gm=np.maximum(np.maximum(1.10-Z+.10*np.abs(np.sin(np.arctan2(y,s.b.ax[0][:,None,None])*4)),Z-1.45),x-s.X(.46)); s.pele_m("negro",gm,.074,lambda P:MANTO(P,s),lambda P,N:.10*np.sin(P[:,2]*46));
        s.ombreira("negro","ouro",(-1,1),(.165,.170,.100),(0,0,0,0,0),"ouro",None,(.01,0,.02)); [chamas(s,[(A_(sg*s.X(.33),.04,s.az+.12),(sg*.3,.3,1),.30,.075)],s.OM,5,"fogo",3+sg) for sg in(-1,1)]
        s.capa("rubro","ouro",1.38+dz,1.04,.26,.60,.22,.10); s.saiote("negro",.820,lambda f:.64,1,.05,.032,.064,arco=(12,12),NA=26,barra=("ouro",.05)); [s.bola(s.frente(0,.72-.13*i+dz,.10) if i<1 else s.frente(0,.72+dz,.10)+A_(0,-.012*i,-.13*i),(.030,.014,.040),"ouro","pelvis") for i in range(3)]
        cranio(s,s.frente(0,1.20+dz,.115),.075,"spine_03"); A=np.linspace(-1,1,11); [s.bola(s.frente(a*.17,1.36-.13*(1-a*a)+dz,.095),(.022,.018,.022),"osso_v","spine_03") for a in A]
        s.cabo([(0,-1.40,0),(.012,-.6,0),(-.010,.1,0),(0,.56,0)],[.022,.022,.023,.020],"obsid"); H,o=s.H(); c=H+A_(0,-1.54,0); s.tubo([c+A_(cs(a)*.17,sn(a)*.17,0) for a in np.linspace(-1.1,4.24,26)],[.024]*26,"ouro",o,sub=3); [s.espinho(c+A_(cs(a)*.18,sn(a)*.18,0),(cs(a),sn(a),0),.12,.024,"ouro",o) for a in np.linspace(-.9,4.04,9)]; s.bola(c,.085,"brasa",o,lambda P,N:.2+.2*N[:,2],h=.007); chamas(s,[(c,(0,-1,0),.44,.11)],o,7,"fogo",9)
        H2,o2=s.H(True); s.cabo([(0,-.10,0),(0,.14,0)],[.022,.022],"couro",True); s.bola(H2+A_(0,.16,0),.032,"ouro",o2); s.tubo([H2+A_(-.075,-.11,0),H2+A_(.075,-.11,0)],[.020,.020],"ouro",o2); s.lamina([(.030,-.12),(.036,-.24),(.010,-.34),(.040,-.46),(.0,-.62),(-.030,-.47),(-.044,-.34),(-.022,-.24),(-.030,-.12)],range(1,8),"ferro_n",True,.018)       # punhal ondulado
        chamas(s,anel(.26,8,.80,.12,.02,(0,-1.25)),"fx1",2,"fogo",11); chamas(s,anel(.34,10,1.35,.16,.02,(0,-1.25))+[((0,-1.25,.02),(0,0,1),1.7,.22)],"fx2",2,"fogo",12)      # pira do sacrificio
        rg=np.random.default_rng(5); [s.bola(A_(0,-1.25,1.15)*(1-u)+A_(0,-.20,1.15+dz)*u+A_(sn(u*9+k)*.16,0,cs(u*9+k)*.14+.45*sn(u*3.1)),(.050-.022*u,)*3,"espir",f"fx{3+k%2}",lambda P,N:.1+.3*N[:,2],h=.007) for k in(0,1,2,3) for u in np.linspace(.05,.95,7)]
    g=chefe(c7.cultista,veste,{"manto_v":"200408 480a10 7c1418 b02c24 d85c3c f49c68","mascara":"ouro"},dict(tw=.88,br=.82),lambda m,o,c:m=="chif" and o=="Head" or o=="arma",[(f"fx{k}","root",(0,0,.05)) for k in(1,2,3,4)],1.16,110)
    QFX.update({17:("fx1",),18:("fx2","fx3"),19:("fx2","fx4"),20:("fx2","fx3"),21:("fx1","fx4"),22:("fx1","fx3")}); I=lambda f,**k:q("Idle_Loop",f,mira=-86,**k); S="Spell_Simple_Idle_Loop"
    AT=[I(4,pi=3),I(10,pi=-6,al=.02),I(14,pi=-10,al=.05),q("Spell_Simple_Shoot",6,mira=-86,pi=5),I(20,pi=-10,al=.10,vento=14),I(26,pi=-13,al=.16,vento=20),I(32,pi=-13,al=.18,vento=24),I(38,pi=-10,al=.14,vento=18),I(44,pi=-5,al=.06,vento=10),I(50)]
    MO=morre("cultista",("Hit_Head",4,dict(pi=-6)),("Hit_Head",7,dict(pi=6,rola=6)),("Walk_Loop",4,dict(pi=-8,rola=-6)),("Crouch_Fwd_Loop",0,dict(pi=4)),("Crouch_Fwd_Loop",0,dict(pi=-14,al=.02)),("Crouch_Fwd_Loop",0,dict(pi=-20,al=.10,esc=.92)),("Crouch_Fwd_Loop",0,dict(pi=-24,al=.20,esc=.74)),("Crouch_Fwd_Loop",0,dict(pi=-24,al=.30,esc=.46)),*[("Crouch_Fwd_Loop",0,dict(esc=.001)) for _ in range(4)],efeito=lambda s,g,arm,i:fagulhas(g,[material("brasa"),material("negro"),material("espir"),material("manto_v")],90,.12,(.1,1.5),.40,1.5,.066,1.7,.3,1.2,fino=.45) if i>=4 else None)
    return g,PAR("Idle_Loop",60,mira=-86,vento=5)+AND(bal=1.1,mira=-84,vento=10)+AT+MO
# ================================================================ 7 MULA INFERNAL: corre em circulos queimando tudo
def mula_infernal():
    def veste(s,g,C):
        J=g.J; v=Vol((-.50,-1.05,.62),(.50,1.02,1.76),.012); v.elip((0,-.42,1.22),(.265,.36,.32),.01); v.elip((0,.08,1.20),(.255,.42,.28),.12); v.elip((0,.54,1.26),(.265,.32,.30),.10); X,Y,Z=v.xyz(); W=segs(("corpo",(0,-.45,1.2),(0,.12,1.2),.28),("anca",(0,.25,1.2),(0,.66,1.25),.26))
        for i,(y0,y1) in enumerate(((-.62,-.30),(-.34,-.06),(-.10,.18),(.14,.42),(.38,.72))): m=np.maximum(np.maximum(y0-Y,Y-y1),1.00+.07*np.cos((Y-y0)*11)-Z); e=.036+.05*(Y-y0); s.vol("obsid",casca(v,e,m),W,gasto); s.vol("ouro",casca(v,e+.010,np.maximum(m,np.minimum(y1-.030-Y,Z-1.05-.07*np.cos((Y-y0)*11)))),W)
        [s.espinho((sg*.13,y,1.46),(sg*.7,.2,.9),.26,.044,"obsid",W) for sg in(-1,1) for y in(-.42,-.18,.06,.30,.54)]
        c=A_(0,-.80,1.20); s.bola(c,(.13,.050,.15),"obsid","corpo",gasto); cranio(s,c+A_(0,-.075,.01),.085,"corpo"); [s.espinho(c+A_(cs(t)*.11,-.02,sn(t)*.13),(cs(t),-.5,sn(t)),.12,.026,"ouro","corpo") for t in np.arange(8)*.785]
        a=nn(A_(0,-.26,.38)); o=A_(0,-.86,1.77); u=nn(np.cross(a,(1,0,0)))
        for d,r,n in((-.10,.205,10),(-.27,.235,0)): b=o+a*d; s.tubo([b+(A_(1,0,0)*cs(t)+u*sn(t))*r for t in np.linspace(0,6.283,24)],[.032]*24,"ferro_n","cab" if d>-.2 else "pesco",gasto,sub=3); [s.espinho(b+(A_(1,0,0)*cs(t)+u*sn(t))*r,A_(1,0,0)*cs(t)+u*sn(t)+a*.5,.15,.028,"ferro_n","cab") for t in np.linspace(0,6.283,n+1)[:-1]]
        for sg in(-1,1): [aro(s,A_(sg*.23,-.74+.012*i,1.48-.072*i),.028,.044,.013,"ferro_n","pesco",12,"x" if i%2 else "y") for i in range(6)]      # redeas de corrente partidas
        for n in("fl","fr","tl","tr"): b,c_=A_(*J[n+"2"]),A_(*J[n+"3"]); s.tubo([b*.70+c_*.30,b*.12+c_*.88],[.098,.076],"obsid",n+"2",gasto); s.espinho(b*.7+c_*.3+A_(0,-.06,0),(0,-1,.5),.14,.034,"obsid",n+"2"); chamas(s,[(c_+A_(0,.04,-.16),(0,.8,.8),.40,.090)],n+"3",5,"fogo",11)
        chamas(s,[(o+A_(0,-.02,0),(0,.05,1),1.05,.20),(o+A_(.08,.04,0),(.5,.5,1),.62,.12),(o+A_(-.08,.04,0),(-.5,.5,1),.62,.12)],"cab",6,"fogo",12); chamas(s,[((0,-.60+.14*k,1.60-.03*k),(0,1,1),.42,.090) for k in range(8)],W,3,"fogo",13); chamas(s,[(J["rb2"],(0,1,-.3),.80,.13)],"rb2",6,"fogo",14,.2)
        chamas(s,anel(1.02,20,.62,.12,.02),"fx3",2,"fogo",15); chamas(s,anel(.98,22,1.0,.14,.02)+anel(1.30,18,.45,.10,.02),"fx4",2,"fogo",16)
    g=feito("fera",[("fx3",None,(0,0,.02)),("fx4",None,(0,0,.02))],c7.mula,veste,{"p_mul":"08080c 14141c 24222e 3a3642 565060 80788a","manto_v":"rubro","crina":"08080c 14141c 282430","aco":"obsid"},{},lambda m,o,c:m in("manto_v","couro") or m=="ouro" and o in("corpo","pesco"),(),1.12,60); s=S_["s"]; mais(g,60,70)
    X=lambda p,fx=(),**k:dict(p=p,fx=fx,no=1,**k); DB=lambda k:{"fl1":(-46*k,0,0),"fl2":(84*k,0,0),"fr1":(-62*k,0,0),"fr2":(70*k,0,0),"tl1":(14*k,0,0),"tr1":(8*k,0,0)}; G=lambda f:pp(f,dict(tl=0,tr=.10,fl=.50,fr=.62),40,86)
    AT=[X({"pesco":(-10,0,0)}|DB(.6),pi=-14),X({"pesco":(-16,0,0)}|DB(1.1),pi=-32)]+[X(G(.25*i)|{"pesco":(12,0,-16),"anca":(0,0,12)},(("fx3",) if i in(0,5) else ("fx4",)),ya=-60*(i+1),pv=.4,sal=.06*(i%2),pi=(4,-4)[i%2]) for i in range(6)]+[X({"pesco":(-14,0,0)}|DB(.5),("fx3",),pi=-12),X({"pesco":(4,0,0)})]
    MO=[X({"pesco":(-20,0,0)}|DB(.4),pi=-8),X({"pesco":(-26,0,0)}|DB(1.1),pi=-30),X({"pesco":(-10,0,14)}|DB(1.2),pi=-36,ro=8),X({"pesco":(10,0,0)}|DB(.5),pi=-8,ro=16)]+[X(deitada_(k)|{"pesco":(a,0,0)},ro=r) for k,a,r in((.4,8,40),(.8,2,72),(1.2,-10,94),(1.,-4,86),(1.,0,88),(1.,2,88),(1.,2,88),(1.,2,88))]
    EFE["mula"]=lambda s,g,arm,i:fagulhas(g,[material("brasa"),material("escuro"),material("obsid")],64,.80,(.02,.5),.9,1.8,.070,1.6,.4,.9,fino=.45) if i>=6 else None
    [m.update(t=max(0,.1*(i-6))) for i,m in enumerate(MO)]; return roda2(g,s,respira({f"fl{k}":(0,0,0) for k in(1,2)})+galope(8,42,90,.14,7)+AT+MO)
from novo import deitada as deitada_
# ================================================================ 8 ELEMENTAL AZUL: cada golpe de fogo o cura
def elemental_azul():
    def veste(s,g,C):
        dz=g.dz; J=g.J; lz=[((-.8,-1,.3),(-.1,-1,-.2),(.8,-1,.4))]; est=lambda P,N:gasto(P,N)
        for i,a in enumerate(np.linspace(-1.25,1.25,7)): c=C.p(sn(a)*.150,-.02-cs(a)*.10+.06,.120+.02*cs(a)); s.espinho(c,(sn(a)*.75,-.10,1),(.42-.12*abs(a))*1.0,.050,"obsid","Head")        # coroa de rocha
        for sg,L in((1,"_l"),(-1,"_r")):
            h=A_(*J["hand"+L]); e=A_(*J["lowerarm"+L]); u=A_(*J["upperarm"+L]); pedra(s,h+A_(sg*.11,-.02,-.01),(.165,.150,.150),"hand"+L,(0,sg*8,sg*6),"obsid",4,.0105,21+sg,luz=[((-.9,-1,.5),(-.2,-1,.0),(.3,-1,.3),(.9,-1,-.3)),((-.4,-1,-.9),(-.2,-1,.0)),((-.9,.2,1),(0,-.2,1),(.9,.3,1))])       # punhos de rocha
            aro(s,e*.30+h*.70,.125,.125,.030,"ferro_n","lowerarm"+L,20,"x"); [s.espinho(u+A_(sg*(.02+.08*i),.03,.17-.03*i),(sg*(.3+.4*i),.15,1),.30-.05*i,.058,"obsid","upperarm"+L) for i in range(3)]; chamas(s,[(h+A_(sg*.12,.04,.12),(sg*.3,.4,1),.44,.12)],"hand"+L,4,"fogo",14)
        c=s.frente(0,1.16+dz,.10); s.bola(c,(.105,.060,.115),"ferro_n","spine_03",est); s.bola(c+A_(0,-.040,0),(.070,.040,.080),"clarao","spine_03",lambda P,N:.1+.3*N[:,2]); [s.espinho(c+A_(cs(t)*.09,-.01,sn(t)*.10),(cs(t),-.3,sn(t)),.11,.026,"ferro_n","spine_03") for t in np.arange(6)*1.047+.52]
        rg=np.random.default_rng(6)
        for k in(1,2):                                                       # fogo laranja sugado para o peito
            L=[]
            for i in range(14): t=i*2.4+k; r=(1.25,.75)[k-1]*rg.uniform(.75,1.1); p=c+A_(cs(t)*r,-.10+sn(t*1.7)*.35,sn(t)*r*.75); L.append((p,p-c,.44,.080))
            chamas(s,L,f"fx{k}",2,"aura",30+k); [s.bola(p_,(.085,.085,.085),"laranja",f"fx{k}",lambda P,N:.1+.3*N[:,2],h=.009) for p_,*_ in L]
        chamas(s,[(c+A_(0,-.05,0),(cs(t),-.5,sn(t)),.75,.13) for t in np.linspace(0,6.28,11)[:-1]],"fx3",2,"fogo",33)
    for k in range(3): PAL[f"aura{k}"]=PAL[f"fogo{k}"]; PAL[f"azul{k}"]=("0c1c84 1c50d8 3c98fc a0e0ff f8ffff",A_LUZ)
    g=chefe(c7.elemental,veste,{"fogo0":"azul0","fogo1":"azul1","fogo2":"azul2","carne_f":"0c1c84 1c4ccc 3c90fc 98dcff f4ffff","brasa":"2c70f0 7cc8ff e8fcff","obs":"obsid"},dict(tw=1.16,br=1.22),None,[(f"fx{k}","spine_03",(0,-.2,1.2)) for k in(1,2,3)],1.20,76)
    QFX.update({15:("fx1",),16:("fx1",),17:("fx2",),18:("fx3",),21:("fx3",)}); vv=lambda n,f,**k:q(n,f,**({"mira":0,"solta":1}|k)); X="Punch_Cross"; T_=lambda **k:vv("A_TPose",0,**k)
    AT=[vv("Spell_Simple_Enter",5,al=.14),T_(al=.20,pi=-8),T_(al=.26,pi=-13),vv("Spell_Simple_Enter",14,al=.20,pi=6),vv("Spell_Simple_Enter",10,al=.30,pi=-10),vv(X,2,al=.24,pi=-8,av=-.04),vv(X,5,al=.16,av=.20,pi=4),vv(X,8,al=.10,av=.46,pi=10),vv(X,12,al=.12,av=.42,pi=8),vv("Idle_Loop",5,al=.16,av=.06)]
    MO=morre("elemental",("Hit_Chest",4,dict(al=.16)),("Hit_Chest",6,dict(al=.26,pi=-14)),("A_TPose",0,dict(al=.34,pi=-10,esc=1.05)),("A_TPose",0,dict(al=.30,pi=0,esc=.94)),("Hit_Head",6,dict(al=.18,pi=10)),*[("Hit_Head",7,dict(al=.04,pi=14)) for _ in range(7)],efeito=lambda s,g,arm,i:(lambda R:(some(g),R)[1])(desmonta(g,arm,membro,f_osso)+fagulhas(g,[material("fogo1"),material("obsid"),material("brasa")],70,.45,(.3,1.6),.45,1.9,.070,1.9,.8,.5,fino=.5)) if i>=5 else None)
    return g,[vv("Idle_Loop",i*10,fase=i/6,al=.16+.05*sn(i*math.pi/3),bal=1.8) for i in range(6)]+[vv("Idle_Loop",i*7,fase=i/8,al=.18+.06*sn(i*math.pi/4),bal=2.2,pi=14) for i in range(8)]+AT+MO
# ================================================================ 9 TARTARUGA VULCAO: chuva de pedras ao sair do casco
def tartaruga_vulcao():
    def veste(s,g,C):
        for sg,y,r in((1,-.30,.13),(-1,-.22,.12),(1,.42,.12),(-1,.46,.13)):       # vulcoes menores em volta do grande
            b=A_(sg*.40,y,.86); d=nn((sg*.55,y*.5,1)); v=Vol(b-.34,b+.44,.011,False); v.cap(V(b-d*.06),V(b+d*.20),r*1.45,r*.78,.02); X,Y,Z=v.xyz(); v.elip(b+d*.27,(r*.62,)*3,.01,sub=True); s.vol("casco_t",v,"corpo",lambda P,N:.10*ruido(P,(9,9,9),1)+.10*ruido(P,(28,28,28),2)); s.bola(b+d*.19,(r*.62,r*.62,r*.40),"carne_f","corpo",lambda P,N:.3); chamas(s,[(b+d*.22,d,.30,.075)],"corpo",5,"fogo",int(20+y*10+sg)); s.tubo([b+d*.22+A_(sg*r*.5,-.02,0),b+A_(sg*r*1.45,-.03,-.02),b+A_(sg*r*1.9,-.03,-.20)],[.030,.034,.012],"carne_f","corpo",lambda P,N:.3)
        for i,a in enumerate(np.linspace(0,2*math.pi,15)[:-1]):
            if abs(sn(a)+1)<.12: continue
            s.espinho((cs(a)*.64,.02+sn(a)*.76,.56),(cs(a),sn(a),.30),.24 if i%2 else .32,.066,"obsid","corpo")
        for sg in(-1,1): s.tubo([(sg*.10,-1.19,.60),(sg*.19,-1.28,.58),(sg*.22,-1.38,.66),(sg*.17,-1.45,.80)],[.036,.040,.030,.005],"marfim2","cab"); s.tubo([(sg*.13,-.98,.80),(sg*.24,-.94,.92),(sg*.27,-1.02,1.08)],[.050,.040,.006],"obsid","cab"); s.tubo([(sg*.185,-1.27,.585),(sg*.205,-1.32,.605)],[.050,.046],"ouro","cab")
        s.espinho((0,-1.25,.76),(0,-.5,1),.24,.050,"obsid","cab"); [s.espinho((0,-.98+.13*k,.84-.055*k),(0,.4,1),.17,.042,"obsid","cab" if k==0 else "pesco") for k in range(3)]
        for n in("fl","fr","tl","tr"): c=A_(*g.J[n+"2"]); aro(s,c+A_(0,0,.02),.178,.178,.030,"ferro_n",n+"2",20,"z"); [s.espinho(c+A_(cs(t)*.18,sn(t)*.18,.02),(cs(t),sn(t),.2),.09,.026,"ferro_n",n+"2") for t in np.arange(6)*1.047]
        rg=np.random.default_rng(8)                                       # chuva de pedras com rabo de fogo e a queda no chao
        for k,(z0,z1,n) in enumerate(((1.7,2.5,8),(.7,1.9,10))):
            for i in range(n): p=A_(rg.uniform(-1.15,1.15),rg.uniform(-1.9,-.5),rg.uniform(z0,z1)); r=rg.uniform(.075,.12); pedra(s,p,(r,r,r),f"fx{k+4}",rg.uniform(-90,90,3),"casco_t",2,.012,i,luz=[((-.8,-1,.2),(.8,-1,-.2))]); chamas(s,[(p+A_(0,0,r*.5),(.15,.2,1),.46,r*.85)],f"fx{k+4}",2,"fogo",40+i)
        for i in range(6): p=A_(rg.uniform(-1.1,1.1),rg.uniform(-1.8,-.9),.06); r=rg.uniform(.08,.12); pedra(s,p,(r,r,r),"fx6",rg.uniform(-90,90,3),"casco_t",2,.012,i+9); chamas(s,anel(r*1.5,5,.30,.060,.02,p[:2]),"fx6",2,"fogo",60+i)
    g=feito("esq",[(f"fx{k}",None,(0,-1,.5)) for k in(4,5,6)],c7.tartaruga,veste,{"p_tar":"1c0c10 3c1c1c 643430 905444 b88060 dcb490","casco_t":"0a0a10 1a1820 302c36 4a4450 6c6470 988e98","mascara":"4c2018 803c28 b86c40 e4a468 fcd8a0"},{},lambda m,o,c:m=="casco_t" and o in("cab","pesco"),(),1.16,66); s=S_["s"]; mais(g,50,40); PX=("fl","fr","tl","tr"); FS=dict(tl=0,fl=.25,tr=.5,fr=.75)
    def Q(f=None,pe=0,m=3,p={},fx=(),**k):
        r={}
        if f is not None: [r.update({n+"1":(passo(f+o,24)[0]-passo(f+o,24,1)[1]*14,0,0),n+"2":(passo(f+o,24,1)[1]*34,0,0)}) for n,o in FS.items()]
        return dict(p=r|{"pesco":(pe,0,0),"mand":(m,0,0)}|p,fx=fx,no=1,**k)
    dob=lambda k:{n+j:(e*k,0,0,0,0,(.12*k if j=="1" else 0)) for n in PX for j,e in(("1",-34),("2",62))}; enc=lambda y:{"pesco":(0,0,0,0,y,-.02),"rb":(0,0,0,0,-y*.7,.03)}; sac=lambda i:3*(-1)**i
    ID=[Q(None,5*sn(i*math.pi/3),6,{"rb":(0,0,12*sn(i*math.pi/3)),"cab":(0,0,5*sn(i*math.pi/3))}) for i in range(6)]; AN=[Q(i/8,5*sn(i*math.pi/2),6,{"corpo":(0,3.5*sn(i*math.pi/4),0),"rb":(0,0,14*sn(i*math.pi/4))}) for i in range(8)]
    AT=[Q(p=dob(.5)|enc(.24)),Q(p=dob(1)|enc(.50)),Q(p=dob(1)|enc(.52),ro=sac(0)),Q(p=dob(1)|enc(.52),ro=sac(1),fx=("fx1",)),Q(p=dob(.8)|enc(.40),fx=("fx1","fx2"),pi=-3),Q(p=enc(-.06),m=36,pe=-20,fx=("fx3","fx4"),sal=.10,pi=-7),Q(p=enc(-.06),m=38,pe=-16,fx=("fx4",)),Q(p=enc(-.04),m=30,pe=-8,fx=("fx5",)),Q(m=16,fx=("fx5","fx6")),Q(m=6,fx=("fx6",))]
    pa=lambda a:{n+"1":(a*(1 if i%2 else -1),0,0) for i,n in enumerate(PX)}
    MO=[Q(pe=-22,m=34),Q(pe=-28,m=40,p=dob(.2),fx=("fx1",)),Q(pe=-6,m=24,p=dob(.5),fx=("fx2",)),Q(pe=6,m=16,p=dob(.8)),Q(pe=14,m=20,p=dob(1.0),ro=5),Q(pe=22,m=28,p=dob(1.05),ro=-5),Q(pe=26,m=20,p=dob(1.1)),*[Q(pe=28,m=14-i,p=dob(1.1)|{"cab":(6,0,12)}) for i in range(5)]]
    EFE["tartaruga"]=lambda s,g,arm,i:fagulhas(g,[material("escuro"),material("casco_t"),material("brasa")],56,.70,(.05,.9),.7,2.0,.080,1.9,.9,.5,fino=.6) if i>=5 else None
    [m_.update(t=max(0,.1*(i-5))) for i,m_ in enumerate(MO)]; return roda2(g,s,ID+AN+AT+MO)
# ================================================================ 10 BOITATA ANCESTRAL: cega as torres
def boitata_ancestral():
    R0=lambda y:float(np.interp(y,[-.05,.3,.8,1.5,2.4,3.2,3.9],[.135,.150,.190,.235,.200,.120,.014]))
    def veste(s,g,C):
        est=lambda P,N:.16*np.sin(P[:,2]*90+P[:,1]*40)
        for sg in(-1,1):
            P=[C.p(sg*.055,.05,.060),C.p(sg*.115,.13,.140),C.p(sg*.165,.17,.250),C.p(sg*.150,.13,.370)]; s.tubo(P,[.050,.044,.032,.005],"osso_v","s0",est); [s.tubo([A_(*P[i]),A_(*P[i])+A_(sg*a,b,c)*.55,A_(*P[i])+A_(sg*a,b,c)],[.032,.022,.004],"osso_v","s0",est) for i,a,b,c in((1,.16,-.12,.16),(2,.20,.02,.12))]      # galhada
            s.tubo([C.p(sg*.050,-.165,.0),C.p(sg*.120,-.230,.010),C.p(sg*.185,-.190,-.060),C.p(sg*.215,-.110,-.170)],[.018,.018,.014,.003],"ouro","s0"); s.bola(C.p(sg*.074,-.074,.042),(.070,.072,.056),"manch","s0",h=.006); s.bola(C.p(sg*.084,-.094,.047),(.058,.056,.044),"brasa","s0",h=.005); s.bola(C.p(sg*.094,-.118,.050),(.012,.024,.040),"pupila","s0",h=.004)
        s.bola(C.p(0,-.040,.066),(.062,.056,.056),"ouro","s0",h=.006); s.bola(C.p(0,-.062,.078),(.046,.044,.042),"sangue","s0",h=.005); s.bola(C.p(0,-.074,.086),(.013,.016,.026),"pupila","s0",h=.004)       # terceiro olho
        for y,b in((.30,"s2"),(1.05,"s6"),(1.80,"s11"),(2.70,"s16"),(3.15,"s19")): aro(s,(0,y,0),R0(y)+.016,R0(y)+.016,.030,"ouro",b,26); s.bola((0,y-.01,R0(y)+.03),(.050,.040,.040),"sangue",b)
        chamas(s,[((0,y,R0(y)*.85),(0,.7,1),.46,.085) for y in np.arange(.24,1.2,.16)],pesos_fila(g,[f"s{i}" for i in range(24)]),3,"aura",21)
        o=C.p(0,-.06,.05)
        for k,(n,l,e) in enumerate(((12,.75,.050),(18,1.55,.075))):                 # clarao que cega
            rg=np.random.default_rng(k)
            for i in range(n): t=2*math.pi*i/n+rg.uniform(-.1,.1); s.espinho(o+A_(cs(t)*.10,-.10,sn(t)*.10),(cs(t),-.45,sn(t)),l*rg.uniform(.6,1.1),e,"clarao",f"fx{k+3}")
            s.bola(o+A_(0,-.12,.0),(.13+.10*k,.06,.13+.10*k),"clarao",f"fx{k+3}",lambda P,N:.5,h=.010)
    g=feito("esq",[("fx3","s0",(0,-.3,0)),("fx4","s0",(0,-.3,0))],c7.boitata,veste,{"escb":"08081c 141838 24305c 3c5088 6484b8 a0c4e4","ventb":"8c5818 d09c38 f4d888 fffce0","manch":"06060c 101020 1c1c34"},{},lambda m,o,c:o in("fx1","fx2"),(),1.16,76); s=S_["s"]; mais(g,20,60); nm=[f"s{i}" for i in range(24)]; sen=sn
    def cb(f,z=1.15,y=-.62,amp=.46,ab=0.,la=0.): return [(la+.06*sen(f),y-.34,z-.10-ab),(la*.6,y-.12,z+.02),(-.05*sen(f),y+.10,z-.10),(-.03,y+.22,z*.50),(.05*sen(f),y+.40,.24)]+[(amp*sen(f+j*1.15)*min(1,.5+j*.2),y+.68+j*.22,.205-.02*max(0,j-4)) for j in range(9)]
    F=lambda c,m=6,fx=(),**k:dict(c=[(nm,c)],p=dict(mand=(m,0,0)),fx=fx,**k); ID=[F(cb(i*math.pi/3,1.18+.04*sen(i*math.pi/3)),6+3*sen(i)) for i in range(6)]; AN=[F(cb(-i*math.pi/4,1.0,amp=.56),8) for i in range(8)]
    AT=[F(cb(0,1.10,-.54),12),F(cb(.2,.94,-.40,ab=.06),6),F(cb(.3,.84,-.32,ab=.10),4),F(cb(.3,1.30,-.44,ab=-.10),20),F(cb(.3,1.52,-.56,ab=-.08),40,("fx3",)),F(cb(.3,1.56,-.58,ab=-.06),46,("fx4",)),F(cb(.4,1.56,-.58,ab=-.06,la=.05),46,("fx4",)),F(cb(.3,1.54,-.58,ab=-.06),42,("fx3",)),F(cb(.2,1.36,-.60),24),F(cb(.1,1.22,-.62),10)]
    def cai(i): u=min(1,i/7); h=(1-u)**.9; e=.30+.5*u; return [(-.10+.45*u,-.70+.10*u,.14+1.15*h),(-.06+.52*u,-.52-.06*u,.14+1.22*h),(.30*u,-.36-.40*u,.14+.98*h),(-.20*u,-.26-.46*u,.14+.52*h),(-.40*u,-.10-.20*u,.20)]+[(e*sen(.6+j*1.15)*min(1,.5+j*.2),.10+j*.20,.20-.02*max(0,j-4)) for j in range(9)]
    EFE["boitata"]=lambda s,g,arm,i:([] if i<8 else (lambda R:(some(g),R)[1])(desmonta(g,arm,lambda b:f"p{int(b[1:])//2}" if b[0]=="s" and b[1:].isdigit() else "p0",lambda n,c:dict(v=(U_(-.3,.3),U_(-.3,.3),U_(.1,.4)),w=(U_(-2,2),U_(-2,2),U_(-2,2)),quica=.1))))+fagulhas(g,[material("clarao"),material("brasa"),material("aura1")],60,0,(.1,.9),1.0,1.1,.060,1.0,.15,1.2,fino=.4) if i>=6 else None
    return roda2(g,s,ID+AN+AT+[F(cai(i),40-3*i,t=.1*max(0,i-6)+.02) for i in range(12)])
