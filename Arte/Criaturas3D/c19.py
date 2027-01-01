"""CHEFES DO DESERTO: o corpo sai da criatura da mesma especie, com proporcao, cores, roupa, arma, golpe e morte proprios"""
import c1,c8
from c16 import *
from c8 import roda2,pesos_fila,catmull,bate,tiras,bandagem,dama,moca,cabeleira,anda_ins,dobra_ins,pedra,segs,passo,cristais,hum
PAL.update({"ouro_v":("3a1c10 7c4814 b87c1c e4b434 fce470 fffcd0",(.40,.95,.42,26,.30)),"mortalha":("081c24 103c48 1c686c 409c90 90d8bc",A_PANO),"sangue":("6c0410 b81420 f03838 ffa090",A_LUZ),"clarao":("f0a820 ffe068 fffbd0 ffffff",A_LUZ),"vinho":("2c0614 5c0c24 982038 d05048 f4a080",A_PANO),"seca":("2c1408 5c2c10 98501c d08834 f0c870",A_PELO),
 "cobra":("10240c 28501c 50842c 90b848 d8ec88",(.46,.95,.24,20,.26)),"pedra_a":("2c2018 5c4834 8c7454 bca07c e4d0a8 fcf4d4",(.44,.95,.14,14,.2)),"petri":("28282c 48484c 707070 9c9a94 c8c4b8 ecead8",(.44,.95,.14,14,.2)),"runa":("40c8a0 a8ffd8 ffffff",A_LUZ),"gelo_g":("1c60b0 50b0f0 b0ecff ffffff",A_LUZ),"espinho_o":("54300c a86c14 f0bc38 fff0a0",(.4,.95,.4,26,.3)),"negro":("08060c 16101c 281e30 42324c",A_PANO),"osso_v":("4a3428 947450 d0b080 f4e4bc",(.40,.90,.25,20,.12))})
for k in range(3): PAL[f"sand{k}"]=("8c6430 c09050 e4bc78 f8e0a8",PAL["areia"][1])
def com(M,nome,extra):
    """a especie nasce com ossos a mais (nome,pai,ponto); devolve como desfazer"""
    e0=getattr(M,nome); setattr(M,nome,(lambda n,O,*a:e0(n,O+extra,*a)) if nome=="esq" else (lambda n,p,H,hz,PT,ex=():e0(n,p,H,hz,PT,list(ex)+extra))); return lambda:setattr(M,nome,e0)
def feito(nome,extra,*a,**k):
    volta=com(c8,nome,extra)
    try: return chefe(*a,**k)
    finally: volta()
def mais(g,dw=0,dh=0,db=0): w,h,c=g.H; g.H=(w+dw,h+dh+db,(c*h+db)/(h+dh+db))
def anel(r,n,l,e,z=.03,c=(0,0)): return [((c[0]+cs(t)*r,c[1]+sn(t)*r,z),(cs(t)*.5,sn(t)*.5,1),l,e) for t in np.linspace(0,2*math.pi,n+1)[:-1]]
def quebra(g,arm,grupo,fis):
    """apaga o fogo e desmonta o corpo em pecas soltas"""
    [setattr(o,"hide_render",True) for o in vivos(g) if o.name[:4] in("fogo","alma","aura","magi","vene") and o.name[4:5].isdigit()]; R=desmonta(g,arm,grupo,fis); some(g); return R
def fita(s,P,l,mat,osso):
    """faixa de pano chata que segue os pontos P"""
    C=catmull(P,5); n=len(C); V_=[];F=[];T=[]
    for lado in(0,1):
        b=len(V_)
        for i in range(n):
            d=nn(C[min(n-1,i+1)]-C[max(0,i-1)]); u=nn(np.cross(d,(0,0,1))); u=nn(u*cs(i*.16)+np.cross(u,d)*sn(i*.16)); w=l*(1-.75*max(0,i/(n-1)-.75)*4*.9)
            for j in(-1,0,1): V_.append(C[i]+u*w*j+np.cross(u,d)*(.012*lado)); T.append(.60+.22*(i//3%2)-.14*abs(j))
        for i in range(n-1):
            for j in(0,1): q_=(b+i*3+j,b+i*3+j+1,b+i*3+j+4,b+i*3+j+3); F.append(q_ if lado else q_[::-1])
    s.peca(mat,np.array(V_),F,T,osso)
def gola_real(s,a="ouro_f",b="lapis",z0=1.20,z1=1.45,e=.040,x1=.33):
    """colar largo egipcio em aneis"""
    x,y,z=s.b.xyz(); Z=z-s.g.dz; R_=np.hypot(x*.9,Z-1.46); m=np.maximum(np.maximum(z0-Z,Z-z1),x-s.X(x1)); s.pele_m(a,m,e,lambda P:MANTO(P,s)); s.pele_m(b,np.maximum(np.abs((R_*17)%1-.5)*.058-.014,m+.012),e+.008,lambda P:MANTO(P,s))
I_="Idle_Loop"; SA="Sword_Attack"
# ================================================================ 1 ESQUELETO REI: remonta se os ossos nao forem destruidos
def esqueleto_rei():
    def veste(s,g,C):
        dz=g.dz; J=g.J; coroa(s,C,.080,.150,.168,11,.19,"ouro",.015,"rubro"); s.bola(C.p(0,-.165,.090),(.036,.022,.044),"luz_m","Head")
        chamas(s,[(C.p(sg*.058,-.135,.010),(sg*.3,-.1,1),.24,.045) for sg in(-1,1)],"Head",2,"alma",3); chamas(s,[((0,-.01,1.08+dz),(0,0,1),.36,.095)],"spine_03",5,"alma",2)       # alma presa nas costelas
        gola_real(s,"ouro","lapis",1.27,1.45,.060); s.ombreira("ouro","lapis",(-1,1),(.140,.150,.115),(0,0,0,0,0),"osso",None,(.0,0,.02))
        for sg in(-1,1): cranio(s,A_(sg*s.X(.345),-.10,s.az+.10),.075,s.OM); [s.tubo([A_(sg*(s.X(.30)+.07*i),.06,s.az+.10-.02*i),A_(sg*(s.X(.33)+.11*i),.10,s.az+.27-.05*i),A_(sg*(s.X(.30)+.14*i),.04,s.az+.42-.09*i)],[.036,.028,.004],"osso_v",s.OM) for i in(0,1,2)]
        s.capa("mortalha","ouro",1.36+dz,1.06,.24,.54,.20,.42); s.saiote("mortalha",.815,lambda f:.46,1,.35,.032,.050,arco=(15,15),NA=30,barra=("ouro",.08)); s.cinto(.835,"ouro",.046,"lapis",None,.046,1.4); s.bracad(.66,.82,"ouro","lapis",None,0,.030)
        x,y,z=s.b.xyz(); s.pele_m("ouro",np.maximum(np.maximum(z-s.Zp(.40),s.Zp(.14)-z),np.maximum(.02-x,y-.05)),.030,lado_osso("calf"),gasto)
        s.cabo([(0,-.16,0),(0,.22,0)],[.024,.024],"rubro"); H,o=s.H(); s.bola(H+A_(0,.25,0),.044,"ouro",o); s.bola(H+A_(0,-.17,0),(.085,.040,.046),"ouro",o); s.lamina([(-.040,-.18),(-.044,-.50),(.030,-.62),(.155,-.74),(.190,-.94),(.110,-1.14),(-.070,-1.27),(.000,-1.08),(.045,-.94),(.020,-.80),(-.090,-.70),(-.115,-.52),(-.050,-.44)],(1,2,3,4,5,6),"aco",esp=.030); s.lamina([(-.016,-.20),(-.014,-.54),(.070,-.72),(.100,-.90),(.060,-.90),(.010,-.72),(-.040,-.56),(-.030,-.20)],(),"runa",esp=.036)      # khopesh com runa acesa
        e,h=A_(*J["lowerarm_l"]),A_(*J["hand_l"]); c=(e+h)/2+A_(.02,-.19,0); O="escudo"; v=Vol(c-A_(.46,.18,.46),c+A_(.46,.12,.46),.010,False); X=v.ax[0][:,None,None]-c[0]; Y=v.ax[1][None,:,None]-c[1]; Zq=v.ax[2][None,None,:]-c[2]; rr=np.sqrt(X*X+Zq*Zq)+0*Y; cur=Y-.42*rr*rr; ang=np.arctan2(X,Zq)+0*Y
        s.vol("lapis",v.copia(np.maximum(rr-.340,np.abs(cur)-.022)),O,lambda P,N:.14*np.sin(np.hypot(P[:,0]-c[0],P[:,2]-c[2])*70)); s.vol("ouro",v.copia(np.maximum(np.abs(rr-.340)-.032,np.abs(cur)-.038)),O,gasto); s.vol("ouro",v.copia(np.maximum(np.maximum(rr-.30,.10-rr),np.maximum(np.abs(((ang/(math.pi/5))%1)-.5)*(rr*.63)-.020,np.abs(cur)-.034))),O); cranio(s,c+A_(0,-.005,0),.095,O); [s.espinho(c+A_(cs(t)*.35,.05,sn(t)*.35),(cs(t),0,sn(t)),.10,.028,"ouro",O) for t in np.arange(10)*.628]
        rg=np.random.default_rng(4)                                        # redemoinho de ossos do golpe
        for k,(r0,z0) in enumerate(((.80,.55),(1.0,.95))):
            for i in range(9): t=i*.698+k*.3; p=A_(cs(t)*r0,sn(t)*r0,z0+.28*sn(i*2.1)); d=nn((-sn(t),cs(t),rg.uniform(-.5,.5)))*.13; s.tubo([p-d,p-d*.6,p+d*.6,p+d],[.040,.022,.022,.040],"osso",f"fx{k+1}"); chamas(s,[(p,-d,.42,.060)],f"fx{k+1}",1,"alma",10+i)
    g=chefe(c1.esqueleto,veste,{"olho":"luz_m","farrapo2":"mortalha","farrapo":"mortalha","osso":"3c2c28 745c48 ac9470 dcc89c f8ecc8"},dict(tw=.92,br=.80,pn=.78),lambda m,o,c:o in("arma","escudo") or o=="Head" and m in("ferrugem","couro","aco") or m in("couro","ferrugem"),CAPA(1.34,.16)+[("fx1","root",(0,0,.05)),("fx2","root",(0,0,.05))],1.26,90)
    QFX.update({17:("fx1",),18:("fx2",),19:("fx1","fx2"),20:("fx1",)}); E=dict(esc_g=0)
    AT=[q(SA,2,pi=-4),q(SA,4,pi=-8,ya=-40,av=-.04),q(SA,6.5,pi=-8,ya=-70,av=-.04,vento=6),q(SA,9.8,ya=40,av=.04,vento=20),q(SA,10.6,ya=160,av=.10,vento=24),q(SA,10.6,ya=280,av=.18,vento=24),q(SA,10.6,ya=372,av=.28,pi=8,vento=20),q(SA,12.5,ya=376,av=.28,pi=9,vento=10),q(SA,18,ya=362,av=.16,pi=4,vento=4),q(SA,28,ya=360)]
    return g,PAR("Idle_Loop",60,mira=-40,vento=3)+AND(bal=1.3,vento=8)+AT+morre("esqueleto",("Hit_Chest",4,dict(pi=-6)),("Hit_Head",5,dict(rola=7)),("Hit_Chest",7,dict(pi=-10,rola=-5)),*[("Hit_Chest",7,dict(pi=-6,t=.1*i+.02)) for i in range(9)],efeito=lambda s,g,arm,i:quebra(g,arm,lambda b:"capa" if b.startswith("capa") else membro(b),lambda n,c:dict(v=(.1,-.25,.9),w=(2,0,.6),quica=.3,atraso=.10) if n=="Head" else dict(v=(0,.2,0),w=(1.2,0,0),quica=0,achata=.25) if n=="capa" else dict(v=(-.3,-.1,0),w=(0,0,.5),quica=.1,achata=.22) if n=="arma" else dict(v=(U_(-.35,.35),U_(-.35,.35),U_(0,.5)),w=(U_(-4,4),U_(-4,4),U_(-3,3)),quica=.3,atraso=U_(0,.12)))+fagulhas(g,[material("osso"),material("luz_m"),material("ouro")],40,0,(.1,1.3),.35,1.0,.060,1.1,1,.4,fino=.5) if i>=3 else None)
# ================================================================ 2 ESCARAVELHO DOURADO: so leva dano por tras
def escaravelho_dourado():
    def veste(s,g,C):
        v=Vol((-.66,-1.10,.04),(.66,-.50,.98),.0105); X,Y,Z=v.xyz(); rr=np.sqrt((X/.46)**2+((Z-.46)/.40)**2)+0*Y; cur=Y+.86-.55*X*X-.35*(Z-.46)**2; pl=np.maximum((rr-1)*.40,.11-Z)          # escudo no lugar da cara
        s.vol("carap",v.copia(np.maximum(pl,np.abs(cur)-.030)),"cab",gasto,div=[("lapis",lambda c:(np.abs(np.sin(np.arctan2(np.abs(c[:,0]),c[:,2]-.10)*9))<.30)&(np.hypot(c[:,0]/.46,(c[:,2]-.46)/.40)>.52)&(np.hypot(c[:,0]/.46,(c[:,2]-.46)/.40)<.88))]); s.vol("ouro_v",v.copia(np.maximum(np.maximum(pl,-(pl+.050)),np.abs(cur)-.048)),"cab")
        [s.espinho((cs(t)*.45,-.84+.06*abs(cs(t)),.46+sn(t)*.39),(cs(t),-.25,sn(t)),.17,.040,"ouro_v","cab") for t in np.linspace(-.25,3.39,11)]
        for sg in(-1,1): s.bola((sg*.155,-.885,.52),(.075,.040,.050),"lapis","cab",rot=(0,-16*sg,0)); s.bola((sg*.155,-.915,.52),(.050,.030,.032),"brasa","cab",rot=(0,-16*sg,0))
        for sg in(-1,1): s.tubo([(sg*.10,-.70,.74),(sg*.30,-.74,.92),(sg*.34,-.78,1.16),(sg*.19,-.80,1.38)],[.066,.060,.044,.006],"carap2","cab",lambda P,N:.16*np.sin(P[:,2]*80))
        c=A_(0,-.78,1.08); s.bola(c,(.170,.045,.170),"luz_s","cab",lambda P,N:.1+.3*N[:,2],h=.009); aro(s,c,.180,.180,.030,"ouro_v","cab",26); [s.espinho(c+A_(cs(t)*.19,0,sn(t)*.19),(cs(t),0,sn(t)),.10,.026,"ouro_v","cab") for t in(.9,1.57,2.24)]      # disco do sol entre os chifres
        for sg,o in((1,"ell"),(-1,"elr")):
            [s.espinho((sg*(.18+.12*(i%2)),-.02+.14*i,.80-.045*abs(i-1.5)-.05*(i%2)),(sg*.5,.35,1),.17,.044,"ouro_v",o) for i in range(4)]; s.tubo([(sg*.10,-.10,.80),(sg*.20,.14,.80),(sg*.22,.40,.71),(sg*.12,.62,.55)],[.020,.022,.020,.008],"lapis",o)
        s.bola((0,.66,.40),(.24,.15,.20),"carne_v","corpo",lambda P,N:.20*np.sin(P[:,0]*60+P[:,2]*40),h=.010,sombra=True); [s.bola((x_,.80-.5*x_*x_,z_),(r,r*.6,r),"sangue","corpo",lambda P,N:.1+.3*N[:,2],h=.007) for x_,z_,r in((0,.42,.090),(.13,.36,.050),(-.13,.37,.055),(.06,.28,.045),(-.07,.53,.040))]       # ponto fraco nas costas
        chamas(s,anel(.62,12,.44,.10,.02,(0,-.95)),"fx1",2,"aura",5); chamas(s,anel(.95,18,.70,.12,.02,(0,-.95)),"fx2",2,"aura",6); [pedra(s,(cs(t)*.55,-.95+sn(t)*.50,.10),(.08,.07,.07),"fx1",(20*i,30*i,0),"areia",2,.012,i) for i,t in enumerate(np.arange(7)*.9)]
    PAL["carne_v"]=("3c0818 7c1c30 b84450 e88878",(.46,.95,.1,12,.2))
    g=feito("inseto",[("fx1",None,(0,0,.02)),("fx2",None,(0,0,.02))],c8.escaravelho,veste,{"carap":"381404 6c3408 a8680c d89c20 f4cc48 fff0a0","carap2":"080c24 101c4c 1c3478 3054a8 6c98e0","ouro_f":"ouro_v"},{},lambda m,o,c:o=="cab" and m in("carap","olho_am"),(),1.26,70); s=S_["s"]; mais(g,20,40); FS=dict(a=0,b=.5,c=0); F=lambda p,fx=(),**k:dict(p=p,no=1,fx=fx,**k); EL=lambda a:{"ell":(-a*.5,-a*.5,a*.8),"elr":(-a*.5,a*.5,-a*.8)}; cb=lambda a:{"cab":(a,0,0)}
    ID=[F(cb(4*sn(i*math.pi/3))|EL(2+2*sn(i*math.pi/3))) for i in range(6)]; AN=[F(anda_ins(i/8,FS)|cb(5*sn(i*math.pi/2)),ro=2.5*sn(i*math.pi/4)) for i in range(8)]; fr=lambda k:{"a"+l+j:(0,sg*(-46 if j=="1" else 40)*k,0) for sg,l in((1,"l"),(-1,"r")) for j in "12"}
    AT=[F(cb(8),av=-.04,pi=3),F(cb(-4)|fr(.4)|EL(10),av=-.06,pi=-12),F(cb(-10)|fr(.8)|EL(30),av=-.06,pi=-26),F(cb(-14)|fr(1)|EL(54),av=-.04,pi=-38),F(cb(-14)|fr(1.1)|EL(60),av=.02,pi=-40),F(cb(6)|fr(.5)|EL(30),av=.18,pi=-12),F(cb(18)|EL(4),("fx1",),av=.30,pi=9),F(cb(16),("fx2",),av=.30,pi=8),F(cb(8),("fx1",),av=.20,pi=3),F({},av=.06)]
    MO=[F(cb(-10)|EL(14),pi=-5),F(cb(8)|EL(30),pi=4,ro=7),F(cb(-16)|EL(50),pi=-7,ro=-8),F(cb(10)|EL(70)|dobra_ins(.3,"abc",34,0)),F(cb(18)|EL(84)|dobra_ins(.7,"abc",34,0),pi=6),F(cb(24)|EL(90)|dobra_ins(1,"abc",34,0),pi=9)]+[F(cb(26)|dobra_ins(1.1,"abc",34,0),pi=9) for _ in range(6)]
    EFE["escaravelho"]=lambda s,g,arm,i:quebra(g,arm,lambda b:b if b in("ell","elr","cab") else "resto",lambda n,c:dict(v=(0,-.6,.5),w=(-3,0,.4),quica=.2) if n=="cab" else dict(v=(U_(.5,1.0)*(1 if n=="ell" else -1),.3,2.0),w=(3,U_(-6,6),4),quica=.35) if n!="resto" else dict(v=(0,0,0),w=(0,0,0)))+fagulhas(g,[material("ouro_v"),material("carap"),material("luz_s")],44,0,(.2,.8),.5,1.7,.060,2.0,1,.3,fino=.4) if i>=6 else None
    [m.update(t=max(0,.1*(i-6))+.02) for i,m in enumerate(MO)]; return roda2(g,s,ID+AN+AT+MO)
# ================================================================ 3 ABUTRE REI: anda no chao e levanta voo com pouca vida
def abutre_rei():
    def veste(s,g,C):
        coroa(s,C,.066,.070,.082,9,.17,"ouro",.005,"luz_m","cab"); s.tubo([C.p(0,-.090,.075),C.p(0,-.165,.072),C.p(0,-.205,.040)],[.030,.026,.010],"ouro","cab")
        for m,n,l,w,y0,z0,r in(("lapis",18,.40,.056,-.20,1.06,.15),("ouro",16,.28,.052,-.24,1.09,.13)): folhas(s,[((cs(a)*r,y0,z0+sn(a)*r),(cs(a)*.9,-.35,sn(a)*.9-.15),(0,-1,.2),l,w,.15,None) for a in np.linspace(0,6.283,n+1)[:-1]],m,"corpo",9,5,lambda t,a:.34+.40*t-.16*(abs(a)<.2))        # gola de penas de ouro e lapis
        c=A_(0,-.40,.90); aro(s,c+A_(0,0,.055),.045,.060,.017,"ouro","corpo",18); s.tubo([c,c+A_(0,0,-.16)],[.018,.022],"ouro","corpo"); s.tubo([c+A_(-.085,0,-.02),c+A_(.085,0,-.02)],[.020,.020],"ouro","corpo"); s.bola(c+A_(0,-.02,-.02),.028,"sangue","corpo")
        for sg,l in((1,"l"),(-1,"r")):
            s.bola((sg*.26,-.07,1.17),(.150,.090,.085),"ouro","asa1"+l,gasto,(0,-sg*16,0),sombra=True); [s.espinho((sg*(.18+.09*i),-.10,1.22+.02*i),(sg*.3,-.3,1),.17-.03*i,.030,"ouro","asa1"+l) for i in range(3)]; aro(s,(sg*.56,-.085,1.225),.075,.075,.024,"ouro","asa1"+l,18,"x"); s.tubo([(sg*.72,-.14,1.27),(sg*.76,-.24,1.36),(sg*.72,-.34,1.38)],[.040,.032,.004],"bico","asa2"+l)
            o="pe"+l; s.tubo([(sg*.10,.055,.60),(sg*.10,.045,.52)],[.040,.034],"ouro",o)
        rg=np.random.default_rng(5)                                       # rajada de penas-navalha
        for k in(1,2,3):
            for i in range(9): x=rg.uniform(-.75,.75); p=(x*.8,-.55-.42*k+rg.uniform(-.2,.2),rg.uniform(.30,1.05)); folhas(s,[(p,(x*.3,-1,-.12),(rg.uniform(-.5,.5),0,1),.34,.052,.0,None)],"pena_e",f"fx{k}",9,5,lambda t,a:.5+.4*t)
    ex=[(f"fx{k}",None,(0,0,.5)) for k in(1,2,3)]
    g=feito("esq",ex,c8.abutre,veste,{"pena_a":"0c0a14 1c1828 322a42 4e4462 746888 a89cb8","pena_e":"400810 801418 c43824 f47c44","gola":"8c8478 c4bcb0 ece8e0 ffffff ffffff","bico":"4c2c08 9c6414 dca430 fce484 fffcd8","p_abu":"380c18 74202c b04448 dc8070 f8c4a0"},{},None,(),1.24,80); s=S_["s"]; mais(g,60,40)
    F=lambda p,fx=(),**k:dict(p=p,fx=fx,no=1,pv=.7,**k); pe=lambda a,b:{"pel":(a,0,0),"per":(b,0,0)}; cb=lambda a,b=0,m=0,z=0:{"pesco":(a,0,z),"cab":(b,0,0),"mand":(m,0,0)}; dob=lambda u,d=0:bate(14+d,-18+d*.6,26*u,70*u)
    ID=[F(dob(1,5*sn(i*math.pi/3))|pe(0,0)|cb(7*sn(i*math.pi/3),-6*sn(i*math.pi/3),4*max(0,sn(i*1.05+1)),10*sn(i*math.pi/3))) for i in range(6)]; AN=[F(dob(.45,22+22*sn(i*math.pi/2))|pe(30*sn(i*math.pi/4),-30*sn(i*math.pi/4))|cb(10*sn(i*math.pi/2),-8*sn(i*math.pi/2)),pi=8,ro=6*sn(i*math.pi/4),sal=.05*abs(sn(i*math.pi/4))) for i in range(8)]
    AT=[F(dob(.6,20)|cb(-8,0,8),pi=-4),F(bate(50,30,0,6)|cb(-16,-6,18)|pe(-8,8),pi=-12),F(bate(68,46,-4,0)|cb(-22,-10,30)|pe(-10,10),pi=-18,av=-.04),F(bate(20,14,-26,-16)|cb(8,4,34)|pe(10,-10),("fx1",),pi=6,av=.04),F(bate(-4,-12,-34,-26)|cb(12,8,30)|pe(10,-10),("fx2",),pi=10,av=.06),F(bate(60,40,-4,0)|cb(-14,-6,30)|pe(-8,8),("fx3",),pi=-10,av=.02),F(bate(8,2,-32,-24)|cb(12,8,36)|pe(10,-10),("fx1","fx2"),pi=9,av=.10),F(bate(-8,-16,-30,-22)|cb(14,8,28)|pe(10,-10),("fx2","fx3"),pi=10,av=.10),F(bate(20,6,10,20)|cb(4,0,10),("fx3",),pi=2,av=.06),F(dob(.8))]
    MO=[F(bate(40,26)|cb(-24,-10,30),pi=-14),F(bate(60,40)|cb(-30,-10,38),pi=-22,ro=6),F(bate(24,50,10,10)|cb(-10,0,30,20)|pe(20,-20),pi=-6,ro=-10,ya=30),F(bate(50,20,0,20)|cb(6,6,24,-20)|pe(-20,20),pi=6,ro=10,ya=70),F(dob(.6,10)|cb(20,10,16)|pe(-40,-30),pi=12,ya=90),F(dob(.9,0)|cb(34,16,10)|pe(-64,-60),pi=12,ya=100),F(bate(-10,-10,10,40)|cb(44,20,8,10)|pe(-80,-76),pi=8,ya=104)]+[F(bate(a,b,10,46)|cb(c_,20,6,18)|pe(-84,-80),pi=6,ya=106) for a,b,c_ in((-16,-14,52),(-14,-10,56),(-16,-12,56),(-16,-12,56),(-16,-12,56))]
    EFE["abutre"]=lambda s,g,arm,i:fagulhas(g,[material("pena_a"),material("pena_e"),material("lapis"),material("ouro")],44,0,(.4,1.5),.6,1.2,.090,1.5,.24,1.5,fino=.08) if i>=2 else None
    [m.update(t=max(0,.1*(i-2))) for i,m in enumerate(MO)]; return roda2(g,s,ID+AN+AT+MO)
# ================================================================ 4 ESCORPIAO IMPERADOR: veneno que passa de tropa em tropa
YT={"L":-27,"R":27}; PT_=A_(0,.56,.42); DT={"L":A_(.13,-.02,0),"R":A_(-.13,-.02,0)}
def rt(P,l): a=math.radians(YT[l]); P=np.asarray(P,float)-PT_; return np.stack([P[...,0]*cs(a)-P[...,1]*sn(a),P[...,0]*sn(a)+P[...,1]*cs(a),P[...,2]],-1)+PT_+DT[l]
def et(e,l): Z_=Matrix.Rotation(math.radians(YT[l]),3,"Z"); M=Z_@Matrix.Rotation(math.radians(e[2]),3,"Z")@Matrix.Rotation(math.radians(e[1]),3,"Y")@Matrix.Rotation(math.radians(e[0]),3,"X")@Z_.inverted(); return tuple(math.degrees(v) for v in M.to_euler("XYZ"))
def escorpiao_imperador():
    tl=[(0,.56,.42),(0,.80,.56),(0,.98,.82),(0,1.00,1.12),(0,.84,1.38),(0,.58,1.50),(0,.34,1.46)]; ex=[(f"t{i}{l}","corpo" if i==0 else f"t{i-1}{l}",tuple(rt(p,l))) for l in "LR" for i,p in enumerate(tl)]+[(f"fx{k}",None,(0,-1,.05)) for k in(1,2,3)]
    def veste(s,g,C):
        cau=[p for p in s.pecas if isinstance(p[4],str) and p[4] in[f"t{i}" for i in range(7)]]; s.pecas=[p for p in s.pecas if not(isinstance(p[4],str) and p[4] in[f"t{i}" for i in range(7)])]
        s.pecas+=[(m,rt(P,l).astype(np.float32),F,t,o+l,sv) for m,P,F,t,o,sv in cau for l in "LR"]                    # duas caudas
        for l in "LR":
            s.bola(rt((0,.27,1.42),l),(.150,.165,.150),"vene1","t6"+l,lambda P,N:.1+.3*N[:,2],h=.010); [aro(s,rt(p,l),.125,.125,.026,"ouro","t%d%s"%(i,l),18,e) for i,p,e in((1,(0,.80,.56),"y"),(3,(0,1.0,1.12),"z"),(5,(0,.58,1.50),"x" if 0 else "y"))]
        for i,(y,r,z) in enumerate(((-.16,.30,.50),(.08,.31,.52),(.32,.30,.51),(.54,.24,.48))):        # placas do manto
            v=Vol((-.46,y-.22,.20),(.46,y+.22,.72),.011); v.elip((0,y,.36),(r+.03,.17,z-.36+.035),.01); w=v.copia(np.maximum(np.maximum(v.f,-(v.f+.030)),.34-v.xyz()[2])); s.vol("negro_e",w,"corpo",gasto,div=[("ouro",lambda c,y=y:c[:,1]>y+.085)]); s.espinho((0,y,z+.02),(0,.5,1),.18,.044,"ouro","corpo"); [s.bola((sg*.17,y-.02,z-.02),(.040,.050,.026),"vene1","corpo",lambda P,N:.2,h=.007) for sg in(-1,1)]
        a=np.linspace(-1.15,1.15,13); pt=lambda t:A_(sn(t)*.24,-.50-.10*cs(t),.50+.02*cs(t)); s.tubo([pt(t) for t in a],[.030]*13,"ouro","corpo"); [s.espinho(pt(t),(sn(t)*.5,-.30,1),.30-.10*abs(t),.036,"ouro","corpo") for t in a[::2]]; s.bola(pt(0)+A_(0,-.02,.03),(.040,.026,.050),"sangue","corpo")
        for sg,l in((1,"l"),(-1,"r")):
            b_,c=A_(*g.J["g2"+l]),A_(*g.J["g3"+l]); [aro(s,b_*(1-u)+c*u,.105,.105,.022,"ouro","g2"+l,18) for u in(.30,.70)]; s.bola(c+A_(0,-.12,.075),(.130,.17,.065),"negro_e","g3"+l,gasto,sombra=True); [s.espinho(c+A_(sg*(.02+.05*i),-.04-.08*i,.11),(sg*.6,.3,1),.15,.034,"ouro","g3"+l) for i in range(3)]
        for k,x in((1,.28),(2,-.28)): chamas(s,anel(.22,8,.55,.09,.02,(x,-1.15))+[((x,-1.15,.02),(0,0,1),.75,.14)],f"fx{k}",2,"vene",7+k)
        chamas(s,anel(.70,16,.34,.10,.02,(0,-1.15)),"fx3",2,"vene",12)
    PAL["negro_e"]=("08060e 16101e 2a1e38 443458 6c5888 a08cbc",(.40,.95,.42,28,.32))
    g=feito("inseto",ex,c8.escorpiao,veste,{"p_esc":"100818 26103c 441c60 682c88 984cb0 d48cdc","ventre_e":"3c1c3c 70406c a870a0 e0acd0","ferrao":"0c2410 1c5824 48a030 a8ec58"},{},None,(),1.18,80); s=S_["s"]; mais(g,60,20); FS=dict(a=0,b=.25,c=.5,d=.75); F=lambda p,fx=(),**k:dict(p=p,no=1,fx=fx,**k); si=lambda f:sn(2*math.pi*f)
    def cau(l,a,b=0,lz=0): return {"t0"+l:et((a,0,lz),l)}|{f"t{i}{l}":et((b,0,lz*.5),l) for i in range(1,7)}
    def gar(ab,al=0,f=0): return {"gdl":(0,0,-ab),"gdr":(0,0,ab),"g1l":(0,-al,f),"g1r":(0,al,-f)}
    D=lambda a,b:cau("L",*a)|cau("R",*b)
    ID=[F(D((4*si(i/6),2*si(i/6-.1),4*si(i/6+.2)),(4*si(i/6+.5),2*si(i/6+.4),4*si(i/6+.7)))|gar(8+10*max(0,si(i/3)),6+3*si(i/6),4*si(i/6))) for i in range(6)]; AN=[F(anda_ins(i/8,FS,20,22)|D((5+4*si(i/4),2*si(i/8),5*si(i/8)),(5-4*si(i/4),-2*si(i/8),5*si(i/8)))|gar(10,8+4*si(i/8),6*si(i/8))) for i in range(8)]
    lon,mei,bat=(-22,-8),(14,-4),(58,-9); AT=[F(D((-10,-4),(-4,0))|gar(20,14,12)),F(D(lon,(-12,-4))|gar(32,18,20),av=-.06,pi=-4),F(D(mei,lon)|gar(34,18,24),av=.02),F(D(bat,lon)|gar(34,16,30),("fx1",),av=.14,pi=5),F(D((40,-7),(-24,-9))|gar(30,16,26),("fx1",),av=.12,pi=3),F(D(lon,mei)|gar(34,18,28),("fx1",),av=.12),F(D(lon,bat)|gar(36,16,34),("fx2",),av=.22,pi=7),F(D(bat,bat)|gar(28,14,30),("fx2","fx3"),av=.24,pi=8),F(D((24,-3),(24,-3))|gar(16,8,12),("fx3",),av=.12,pi=3),F(D((2,1),(2,1))|gar(8,6,0))]
    es=lambda k:dobra_ins(k/1.4,"abcd",32,0); MO=[F(D((-16,-6,6),(-14,-5,-6))|gar(36,22,10),pi=-6),F(D((-6,-3,-20),(-8,-3,20))|gar(38,24,14),pi=-9),F(D((14,5,20),(12,4,-20))|gar(30,10,4),ro=6),F(D((30,12,10),(34,14,-10))|gar(24,4,-6)|es(.5),pi=5),F(D((10,-4,-30),(6,-5,30))|gar(28,2,-10)|es(.8)),F(D((-4,-18,-40),(-4,-18,40))|gar(24,-6,-14)|es(1.1)),F(D((-18,-25,-32),(-18,-25,32))|gar(18,-10,-16)|es(1.4))]+[F(D((-22,-26,-30),(-22,-26,30))|gar(14,-10,-16)|es(1.4)) for _ in range(5)]
    EFE["escorpiao"]=lambda s,g,arm,i:fagulhas(g,[material("vene1"),material("p_esc"),material("ferrao")],50,.05,(.2,1.3),.9,1.6,.065,1.6,.8,.4,fino=.6) if i>=3 else None
    [m.update(t=max(0,.1*(i-3))) for i,m in enumerate(MO)]; return roda2(g,s,ID+AN+AT+MO)
# ================================================================ 5 MUMIA SACERDOTISA: proibe cura em volta
def mumia_sacerdotisa():
    g=ossatura("mumia_sacerdotisa","fem",ombro=.030,quadril=.022,perna=.96,ossos=CAB(.15,1.60,.16)+CAPA(1.30,.15)+[(f"fx{k}","root",(0,0,.05)) for k in(1,2,3)]); g.ppu=104; g.H=(560,500,.24); s=Bicho(g); dama(s,tw=.80,br=.72,seio=.5); dz=g.dz; x,y,z=s.b.xyz(); Z=z-dz; J=g.J; bd=bandagem(60)
    s.vol("atad",s.b.copia(s.b.f+0),s.PB,lambda P,N:np.where(np.abs(P[:,0])>s.X(.26),.24*(np.abs(((P[:,0]*9+.10*np.sin(P[:,2]*20))%1)-.5)*2-.62),bd(P,N)),div=[("atad_e",lambda c:ruido(c,(5,5,5),8)>.46)]); s.pele_m("atad",np.maximum(np.abs(((x-Z)*5)%1-.5)*.08-.022,x-s.X(.27)),.018)
    gola_real(s,z0=1.24,z1=1.44,e=.030,x1=.29); s.pele_m("ouro_f",np.maximum(np.maximum(1.05-Z,Z-1.19-.05*np.exp(-((x-.10)/.04)**2)),x-s.X(.262)),.026,None,lambda P,N:.12*np.sin(P[:,2]*110+np.abs(P[:,0])*40)); s.bola(s.frente(0,1.20+dz,.034),(.042,.022,.050),"luz_m","spine_03"); s.bracad(.64,.84,"ouro_f","lapis",None,0,.018); s.pele_m("ouro_f",np.maximum(s.X(.40)-x,x-s.X(.45)),.022,lado_osso("upperarm"))
    s.capa("lapis","ouro_f",1.33+dz,1.16,.17,.50,.16,.16); s.saiote("linho",.850,lambda f:.84+.02*np.cos(f*7),15,.05,.130,.026,barra=("ouro_f",.06)); s.saiote("lapis",.862,lambda f:.80*(1-abs(f)*.10),1,.02,.120,.060,arco=(15,15),NA=30,barra=("ouro_f",.05)); s.cinto(.872,"ouro_f",.040,"lapis",None,.040,1.3)
    for sg,L_ in((1,"_l"),(-1,"_r")): h=A_(*J["hand"+L_]); e=A_(*J["lowerarm"+L_]); tiras(s,[(h*.8+e*.2,(sg*.1,.4,-1),.56,"lowerarm"+L_),(h*.35+e*.65,(0,.5,-1),.48,"lowerarm"+L_)],"atad")
    C=moca(s,1.38,1.565,0,"atad"); s.vol("atad_e",C.v.copia(np.maximum(C.v.f-.010*C.K,np.maximum(np.maximum(C.xyz()[2]+.030,-.150-C.xyz()[2]),C.xyz()[1]+.02)*C.K)),"Head",lambda P,N:.24*(np.abs(((C.l(P)[:,2]*24+.3*np.sin(C.l(P)[:,0]*12))%1)-.5)*2-.62)); s.olho(C,.055,-.140,.008,(.031,.014,.018),"luz_m","branco",rot=10); cabeleira(s,C,"cab_n",franja=9); W=WCAB(s,0,0)       # boca enfaixada, olhos acesos
    mechas(s,[([C.p(sn(a)*.12,.03+cs(a)*.12,.09),C.p(sn(a)*.18,.05+cs(a)*.17,-.06),C.p(sn(a)*.19,.07+cs(a)*.17,-.26),C.p(sn(a)*.175,.08+cs(a)*.15,-.46)],[.038,.048,.046,.026]) for a in np.linspace(-1.9,1.9,15)],"cab_n",W); [s.bola(C.p(sn(a)*.185,.08+cs(a)*.155,-.42),(.030,.030,.030),"ouro_f",W) for a in np.linspace(-1.9,1.9,15)[::2]]
    s.tubo([C.p(sn(a)*.152,.015-cs(a)*.166,.082) for a in np.linspace(0,6.283,26)],[.024]*26,"ouro_f","Head",sub=3); c=C.p(0,-.02,.335); s.bola(c,(.125,.045,.125),"sangue","Head",lambda P,N:.1+.3*N[:,2],h=.007); aro(s,c,.130,.130,.020,"ouro_f","Head",24)
    for sg in(-1,1): s.tubo([C.p(sg*.050,-.02,.150),C.p(sg*.165,-.02,.220),C.p(sg*.205,-.02,.350),C.p(sg*.140,-.02,.500)],[.040,.038,.030,.004],"ouro_f","Head")
    s.cabo([(0,-.86,0),(0,-.2,0),(0,.66,0)],[.022,.021,.021],"ouro_f"); H,o=s.H(); s.tubo([H+A_(-.20,-.94,0),H+A_(0,-.92,0),H+A_(.20,-.94,0)],[.034,.028,.034],"ouro_f",o); k0=H+A_(0,-1.13,0); s.tubo([H+A_(sn(t)*.115*(1-.25*(cs(t)>0)),-1.13+cs(t)*.17,0) for t in np.linspace(0,6.283,26)],[.032]*26,"ouro_f",o,sub=3); s.bola(k0,(.060,.085,.045),"magi1",o,lambda P,N:.1+.3*N[:,2],h=.007); [s.bola(H+A_(0,yy,0),(.032,.018,.032),"lapis",o,h=.005) for yy in(-.70,-.45,.60)]
    chamas(s,[((J["hand_l"].x+.08,J["hand_l"].y-.05,J["hand_l"].z+.02),(0,0,1),.34,.080)],"hand_l",4,"magi",2)
    h=A_(.24,-.34,1.10+dz)                                            # ataduras que se atiram no alvo
    for k,(l,n) in enumerate(((.80,4),(1.45,6))):
        for i in range(n): f=i*1.9; x0=i/(n-1)-.5; fita(s,[h+A_(x0*.10,-l*u,-.55*u*u+.10*sn(u*7+f))+A_(x0*1.1*u+.08*sn(u*9+f),0,.05*cs(u*8+f)) for u in np.linspace(0,1,8)],.052,"atad",f"fx{k+1}")
    chamas(s,anel(.50,14,.38,.075,.02,(0,-1.25)),"fx2",2,"magi",8); chamas(s,anel(.85,18,.30,.08),"fx3",2,"magi",9)
    s.fecha(); g.fio=((0,-1.3,0),(0,-.9,0)); QFX.update({16:("fx3",),17:("fx3",),19:("fx1",),20:("fx2",),21:("fx2",),22:("fx3",)}); E_,S_I,X="Spell_Simple_Enter","Spell_Simple_Idle_Loop","Spell_Simple_Shoot"; v=lambda n,f,**k:q(n,f,**({"mira":-86}|k))
    EFE["mumia_sacerdotisa"]=lambda s,g,arm,i:quebra(g,arm,lambda b:membro(b) if membro(b) in("Head","arma") else None,lambda n,c:dict(v=(.05,-.3,.3),w=(2.4,0,.6),quica=.25)|(dict(achata=.55) if n=="Head" else {}))+fagulhas(g,[material("atad"),material("areia"),material("atad_e"),material("magi1"),material("linho")],170,0,(.05,1.7),.34,1.0,.072,1.0,.8,.6,fino=.35) if i>=6 else None
    return g,[v(I_,i*10,fase=i/6,bal=.8,vento=3) for i in range(6)]+AND(bal=1.2,mira=-82,vento=7)+[v(E_,4,pi=-3),v(E_,10,pi=-8,al=.03,vento=5),v(S_I,4,pi=-11,al=.08,vento=9),v(S_I,12,pi=-11,al=.10,vento=11),v(X,0,pi=-9,al=.06,vento=5),v(X,2.5,pi=4,av=.04,vento=12),v(X,4,pi=9,av=.10,vento=17),v(X,8,pi=8,av=.10,vento=12),v(X,14,pi=3,av=.05,vento=5),v(X,22)]+morre("mumia_sacerdotisa",("Hit_Chest",4,dict(pi=-7,vento=5)),("Hit_Head",5,dict(rola=7)),("Hit_Chest",7,dict(pi=-12,vento=10)),(I_,0,dict(pi=-14,al=.05,vento=15)),(I_,8,dict(pi=-16,al=.10,vento=20,ya=60)),(I_,14,dict(pi=-10,al=.12,vento=23,ya=170)),*[(I_,14,dict(al=.10,ya=0)) for _ in range(6)],efeito=EFE["mumia_sacerdotisa"])
# ================================================================ 6 NAGA RAINHA: petrifica quem olha para ela
def naga_rainha():
    def veste(s,g,C):
        dz=g.dz; J=g.J; rg=np.random.default_rng(7); W=WCAB(s,0,0)
        for i,a in enumerate(list(np.linspace(-2.2,2.2,13))+list(np.linspace(-1.7,1.7,5))):       # cabelo de cobras
            f=i*1.7; alto=i>=13; b=C.p(sn(a)*.10,.02+(-.06 if alto else cs(a)*.07),.110+(.03 if alto else 0)); d=A_(sn(a)*(.9 if not alto else .55),(.30 if alto else .10+.35*cs(a)),(.75 if not alto else 1.1)); l=(.34 if alto else .40)*rg.uniform(.85,1.15); n=lambda t:b+d*l*t+A_(.055*sn(t*6+f),.04*cs(t*5+f),-.34*(t*t) if not alto else -.03*t); P=[n(t) for t in np.linspace(0,1,6)]; P.append(P[-1]+A_(sn(a)*.06,-.07,.02)); s.tubo(P,[.036,.040,.038,.034,.028,.022,.026],"cobra","Head",lambda P_,N:.20*np.sin(P_[:,2]*120+P_[:,0]*70)); h=P[-1]; s.bola(h+A_(sn(a)*.02,-.03,0),(.034,.050,.028),"cobra","Head"); [s.bola(h+A_(sn(a)*.02+sg*.022,-.055,.016),.011,"brasa","Head") for sg in(-1,1)]; s.tubo([h+A_(sn(a)*.02,-.075,-.005),h+A_(sn(a)*.03,-.125,-.02)],[.008,.003],"sangue","Head")
        nv=lambda t,a:.26+.50*t-.22*(abs(a)<.14); folhas(s,[((sn(a)*.10,.10,1.34+dz+.05*cs(a)),(sn(a)*1.0,.18,cs(a)+.12),(0,-1,.1),.66-.15*abs(a),.115,.06,None) for a in np.linspace(-1.5,1.5,11)],"vent_n","spine_03",11,5,nv); folhas(s,[((sn(a)*.10,.085,1.34+dz+.05*cs(a)),(sn(a)*1.0,.16,cs(a)+.12),(0,-1,.1),.44-.08*abs(a),.085,.06,None) for a in np.linspace(-1.5,1.5,11)],"esc_n","spine_03",11,5,nv)      # capelo de naja
        aro_=[C.p(sn(a)*.140,.0-cs(a)*.155,.100) for a in np.linspace(-1.7,1.7,15)]; s.tubo(aro_,[.022]*15,"ouro_f","Head",sub=3); [s.espinho(C.p(sn(a)*.140,-cs(a)*.160,.105),(sn(a)*.3,-cs(a)*.4,1),.20 if i==2 else .12,.026,"ouro_f","Head") for i,a in enumerate(np.linspace(-.9,.9,5))]; s.bola(C.p(0,-.170,.105),(.026,.018,.032),"sangue","Head")
        s.ombreira("ouro_f","lapis",(-1,1),(.105,.115,.080),(0,1.5,1.3,0,0),"ouro_f",None,(-.01,0,0),tamE=.10); s.saiote("lapis",.885,lambda f:.30,9,.10,.05,.046,barra=("ouro_f",.12)); R=A_(*J["rabo3"])
        s.cabo([(0,-.80,0),(0,-.1,0),(0,.70,0)],[.020,.021,.020],"ouro_f"); H,o=s.H(); s.tubo([H+A_(cs(t*9)*.045,-.10-.66*t,sn(t*9)*.045) for t in np.linspace(0,1,16)],[.016]*16,"cobra",o); s.bola(H+A_(0,-.82,0),(.050,.050,.050),"brasa",o); s.espinho(H+A_(0,-.84,0),(0,-1,0),.40,.036,"aco",o); [s.tubo([H+A_(0,-.82,0),H+A_(sg*.13,-.84,0),H+A_(sg*.155,-.98,0),H+A_(sg*.115,-1.16,0)],[.026,.028,.024,.004],"aco",o) for sg in(-1,1)]       # tridente
        oh=C.p(0,-.16,.01)
        for k,l in((2,.95),(3,1.70)): [s.espinho(oh+A_(a*.10,-.02,0),(a*.62,-1,b*.24-.30),l*(1-.15*abs(a)),.050,"clarao",f"fx{k}") for a in np.linspace(-1,1,7) for b in(-1,1)]; [s.bola(C.p(sg*.055,-.150,.006),(.055,.030,.045),"clarao","fx%d"%k,lambda P,N:.5) for sg in(-1,1)]
        for i in range(11): a=rg.uniform(-.55,.55); y=rg.uniform(-1.65,-.95); cristais(s,[((a,y,.0),(a*.5,-.1,1),rg.uniform(.22,.55),rg.uniform(.05,.085))],"petri","fx4")       # pedra que sobe do chao
    g=chefe(c8.naga,veste,{"esc_n":"04202c 0c4454 187080 34a0a0 78d4c0 d4fce4","p_nag":"4c2018 8c4c30 c0804c e0ac70 f4d4a0 fff4d8","vent_n":"6c4c1c b08c3c e4c870 fcf0b8","iris_o":"brasa"},dict(tw=.84,br=.80),lambda m,o,c:m=="cab_n" or o in("arma","fx1") or m in("ouro_f","lapis") and o=="Head",[(f"fx{k}","Head" if k<4 else "root",(0,-.3,1.5) if k<4 else (0,0,.05)) for k in(2,3,4)],1.26,90); QFX.clear(); QFX.update({18:("fx2",),19:("fx3",),20:("fx3","fx4"),21:("fx2","fx4"),22:("fx4",)})
    vv=lambda n,f,sp=0,hd=0,**k:q(n,f,osso={"spine_01":(sp*.4,0,0),"spine_02":(sp*.6,0,0),"Head":(hd,0,0)},**({"mira":-84}|k)); I="Idle_Loop"
    def pedra_(s,g,arm,i):
        if i<2: return None
        for o in vivos(g): o.data.materials[0]=material("petri")
        if i<5: return None
        return quebra(g,arm,lambda b:b if b in("rabo2","rabo3","rabo4","arma") else membro(b) if membro(b) in("Head","spine","upperarm_l","upperarm_r","lowerarm_l","lowerarm_r") else "base",lambda n,c:dict(v=(0,0,0),w=(0,0,0)) if n in("base","rabo2","rabo3","rabo4") else dict(v=(U_(-.6,.6),U_(-.9,.2),U_(.1,.9)),w=(U_(-4,4),U_(-4,4),U_(-3,3)),quica=.25))+fagulhas(g,[material("petri")],70,0,(.2,1.7),.4,1.3,.070,1.2,1,.4,fino=.6)
    return g,[vv(I,i*10,3*sn(i*math.pi/3),fase=i/6,bal=.5) for i in range(6)]+[vv(I,i*7,8+4*sn(i*math.pi/4),fase=i/8,bal=1.7,rola=3*sn(i*math.pi/4)) for i in range(8)]+[vv(I,f,a,b,av=c,fase=.1*i,bal=.6) for i,(f,a,b,c) in enumerate(((0,-6,0,0),(3,-14,8,-.04),(6,-22,14,-.07),(8,-26,16,-.08),(8,-10,2,-.02),(8,10,-10,.06),(8,16,-14,.10),(8,16,-14,.10),(4,8,-6,.05),(0,0,0,0)))]+morre("naga",("Hit_Chest",4,dict(solta=0,mira=-80)),("Hit_Head",5,dict(rola=5,mira=-80)),("Hit_Chest",6,dict(pi=-8,mira=-84)),*[("Hit_Chest",6,dict(pi=-9,mira=-84)) for _ in range(2)],*[("Hit_Chest",6,dict(pi=-9,mira=-84,t=.11*i+.02)) for i in range(7)],efeito=pedra_)
# ================================================================ 7 CORPO-SECO ANCIAO: liga sua vida a de uma tropa
def corposeco_anciao():
    def veste(s,g,C):
        dz=g.dz; J=g.J; rg=np.random.default_rng(3); CS=lambda P,N:.14*np.sin(P[:,2]*80+P[:,0]*30)
        for sg in(-1,1):
            P=[C.p(sg*.075,-.0,.130),C.p(sg*.19,.05,.25),C.p(sg*.30,.03,.40),C.p(sg*.27,-.05,.62)]; s.tubo(P,[.050,.044,.034,.005],"p_sec","Head",CS); [s.tubo([P[i]*(1-u)+P[i+1]*u,P[i]*(1-u)+P[i+1]*u+A_(sg*a,b,c)*.6,P[i]*(1-u)+P[i+1]*u+A_(sg*a*1.1,b*1.2,c*1.3)],[.030,.020,.004],"p_sec","Head") for i,u,a,b,c in((0,.8,-.03,-.16,.18),(1,.5,.20,-.05,.04),(1,.9,-.08,.08,.22),(2,.4,.18,.02,.14))]
        mechas(s,[([C.p(a*.075,-.115+.03*abs(a),-.130+.04*a*a),C.p(a*.110,-.160,-.270),C.p(a*.070,-.140,-.460-.05*(1-abs(a)))],[.034,.040,.004]) for a in np.linspace(-1,1,8)],"cab_s","Head",.04)
        for k in range(4): folhas(s,[(A_(sn(a)*(s.X(.28)+.02*k),.05+(.13+.02*k)*(-cs(a)),1.40-.10*k+dz),(sn(a)*.8,-cs(a)*.55,-.85),(sn(a),-cs(a),.5),.28*rg.uniform(.9,1.2),.072,.10,None) for a in np.arange(16)*.3927+k*.2 if abs(((a+math.pi)%(2*math.pi))-math.pi)>.75],"seca",lambda P:MANTO(P,s),9,5,lambda t,a:.26+.44*t-.16*(abs(a)<.2))       # manto de folhas secas aberto no peito
        c=s.frente(0,1.17+dz,.02); s.bola(c,(.100,.055,.120),"escuro","spine_03"); s.bola(c+A_(0,-.040,0),(.072,.048,.088),"sangue","spine_03",lambda P,N:.1+.3*N[:,2],h=.006); [s.tubo([c+A_(cs(t)*.16,.03,sn(t)*.19),c+A_(cs(t+.3)*.10,-.060,sn(t+.3)*.12),c+A_(cs(t+.6)*.035,-.095,sn(t+.6)*.05)],[.026,.020,.006],"p_sec","spine_03",CS) for t in np.arange(7)*.9]       # coracao preso em raizes
        [s.tubo([c+A_(cs(t)*.10,-.02,sn(t)*.12),c+A_(cs(t)*.20,.0,sn(t)*.24),c+A_(cs(t+.25)*.30,.05,sn(t+.25)*.34)],[.016,.014,.004],"sangue","spine_03",h=.006) for t in(.5,2.6,3.7,5.7)]
        s.ombreira("p_sec","cab_s",(-1,1),(.130,.140,.105),(0,0,0,0,0),"ferrao",None,(.0,0,.02),pinta=lambda P,N:CS(P,N)+gasto(P,N)); [s.tubo([A_(sg*(s.X(.30)+.07*i),.05,s.az+.09),A_(sg*(s.X(.34)+.11*i),.09,s.az+.28-.03*i),A_(sg*(s.X(.30)+.17*i),.05,s.az+.46-.08*i)],[.040,.030,.004],"p_sec",s.OM,CS) for sg in(-1,1) for i in range(3)]
        [s.tubo([A_(sg*a,.02,.02)+A_(sg*.0,0,.0)]+[A_(sg*(a+.10*k*b),-.02-.06*k*(1-b),.05-.02*k) for k in(1,2)],[.040,.028,.004],"p_sec","foot"+("_l" if sg>0 else "_r")) for sg in(-1,1) for a,b in((J["foot_l"].x,1),(J["foot_l"].x,.2))]; s.saiote("seca",.815,lambda f:.40+.05*np.cos(f*9),9,.50,.050,.040)
        o=A_(0,-.16,1.17+dz)                                             # fio de vida que vem da tropa ate o coracao
        for k in(1,2,3):
            L=[A_(0,-1.55,.75)*(1-u)+o*u+A_(.16*sn(u*7+k*2.1),0,.12*cs(u*6+k*2.1))*math.sin(math.pi*u) for u in np.linspace(0,1,12)]; s.tubo(L,[.014,.026,.030,.030,.030,.030,.030,.030,.030,.030,.026,.020],"sangue",f"fx{k}",lambda P,N:.1+.3*N[:,2],h=.009); [s.bola(L[j],.062,"clarao_v",f"fx{k}",lambda P,N:.3,h=.010) for j in range(k-1,12,3)]
        chamas(s,[((cs(t)*.20,-1.55+sn(t)*.20,.55),(cs(t)*.4,sn(t)*.4,1),.50,.090) for t in np.arange(7)*.9],"fx3",2,"rubr",5)
    PAL["clarao_v"]=("f03838 ffa090 fff0e0 ffffff",A_LUZ)
    for k in range(3): PAL[f"rubr{k}"]=("840810 cc1c14 f85428 ffa890",A_LUZ)
    g=chefe(c8.corposeco,veste,{"p_sec":"14100e 302620 54443a 80705c b0a080 e0d4b0","cab_s":"182410 30481c 587030 90a050","atad_e":"seca"},dict(tw=1.04,br=.84,pn=.84,cint=.72,mao=1.45),lambda m,o,c:m=="dente",[(f"fx{k}","root",(0,0,.05)) for k in(1,2,3)],1.26,90); M="Spell_Simple_Shoot"; E_="Spell_Simple_Enter"; QFX.update({17:("fx1",),18:("fx2",),19:("fx3",),20:("fx1","fx3"),21:("fx2",),22:("fx3",)}); v=lambda n,f,**k:q(n,f,**({"mira":0}|k))
    cai=lambda s,g,arm,i:quebra(g,arm,lambda b:membro(b) if membro(b) in("Head","upperarm_l","upperarm_r","lowerarm_l","lowerarm_r") else "tronco",lambda n,c:dict(v=(0,0,0),w=(0,0,0)) if n=="tronco" else dict(v=(U_(-.5,.5),U_(-.7,.1),U_(0,.6)),w=(U_(-3,3),U_(-3,3),U_(-3,3)),quica=.2))+fagulhas(g,[material("seca"),material("p_sec"),material("seca"),material("sangue")],90,0,(.2,1.8),.5,1.1,.080,1.0,.45,1.0,fino=.12) if i>=7 else None
    return g,PAR("Zombie_Idle_Loop",50,pi=5)+AND(pi=9,bal=1.2)+[v(E_,4,pi=3),v(E_,10,pi=-5),v(M,3,pi=3,av=.04),v(M,5,pi=7,av=.10),v(M,7,pi=6,av=.10),v(M,8,pi=0,av=.06),v(M,9,pi=-8,av=.0,al=.02),v(M,9,pi=-12,av=-.02,al=.04,esc=1.04),v(M,15,pi=-5,esc=1.03),v(M,24)]+morre("corposeco",("Hit_Chest",4,dict(pi=-8)),("Hit_Head",5,dict(rola=8)),("Hit_Chest",6,dict(pi=-14)),("Crouch_Fwd_Loop",0,dict(pi=-10)),("Crouch_Fwd_Loop",0,dict(pi=-4)),("Crouch_Fwd_Loop",0,dict(pi=6)),("Crouch_Fwd_Loop",0,dict(pi=10)),*[("Crouch_Fwd_Loop",0,dict(pi=10,t=.1*i+.02)) for i in range(5)],efeito=cai)
# ================================================================ 8 GENIO MAIOR: sorteia um poder a cada vez
def genio_maior():
    def veste(s,g,C):
        dz=g.dz; J=g.J; O="asa_l"; z0=1.12+dz; R=.84
        L=[A_(cs(t)*R,sn(t)*R,z0) for t in np.arange(4)*math.pi/2+.4]                     # quatro poderes em orbita: fogo, gelo, raio e veneno
        s.bola(L[0],.085,"laranja",O,lambda P,N:.1+.3*N[:,2],h=.009); chamas(s,[(L[0],(0,0,1),.40,.10)],O,5,"fogo",3); cristais(s,[(L[1],d,.17,.050) for d in((0,0,1),(0,0,-1),(1,0,.2),(-1,0,-.2),(0,1,.2),(0,-1,.1),(.7,.7,.7),(-.7,-.7,.7))],"gelo_g",O); s.bola(L[2],.070,"clarao",O,lambda P,N:.4,h=.008); [s.tubo([L[2],L[2]+d*.10+A_(.03,0,.03),L[2]+d*.15-A_(.03,0,.02),L[2]+d*.27],[.026,.022,.018,.004],"clarao",O) for d in(nn(x_) for x_ in((0,0,1),(.8,0,.5),(-.8,0,.5),(.6,.3,-.8),(-.6,-.3,-.8)))]; s.bola(L[3],.085,"vene1",O,lambda P,N:.1+.3*N[:,2],h=.009); chamas(s,[(L[3],(0,0,1),.36,.10)],O,5,"vene",4)
        v=C.p(0,-.02,.235); s.tubo([C.p(sn(a)*.165,.015-cs(a)*.172,.175) for a in np.linspace(0,6.283,26)],[.026]*26,"ouro_f","Head",sub=3); [s.espinho(C.p(sn(a)*.165,.015-cs(a)*.172,.185),(sn(a)*.4,-cs(a)*.4,1),.24 if i%2==0 else .14,.032,"ouro_f","Head") for i,a in enumerate(np.linspace(0,6.283,11)[:-1])]; folhas(s,[(C.p(a*.05,-.12,.22),(a*.9,.25,1),(0,-1,.2),.56-.10*abs(a),.070,.18,None) for a in(-1,-.5,0,.5,1)],"lapis","Head")
        for sg in(-1,1): s.tubo([C.p(sg*.110,-.03,.105),C.p(sg*.215,-.05,.130),C.p(sg*.290,-.10,.220),C.p(sg*.270,-.13,.360)],[.048,.044,.032,.005],"negro_g","Head",lambda P,N:.16*np.sin(P[:,2]*80))
        s.ombreira("ouro_f","lapis",(-1,1),(.185,.190,.140),(1.5,1.9,1.6,0,0),"ouro_f",None,(.01,0,.01),tamE=.10,pinta=gasto); gola_real(s,z0=1.24,z1=1.46,e=.058,x1=.30); c=s.frente(0,1.20+dz,.075); s.bola(c,(.066,.030,.076),"ouro_f","spine_03"); s.bola(c+A_(0,-.026,0),(.042,.022,.052),"sangue","spine_03")
        s.saiote("linho",.885,lambda f:.34+.05*np.cos(f*5),11,.20,.06,.070,barra=("ouro_f",.12)); [aro(s,(0,.055+.02*i,z),r,r,.024,"ouro_f","rabo%d"%n,22,"z") for i,(z,r,n) in enumerate(((.55+dz*.5,.150,2),(.40,.095,3)))]
        p=A_(0,-1.15,.95); cores=("laranja","gelo_g","clarao","vene1")                         # os quatro poderes estouram juntos
        for k,(n,l) in enumerate(((12,.50),(20,.95))): rg=np.random.default_rng(k); [s.espinho(p+d*.08,d,l*rg.uniform(.6,1.1),.055+.02*k,cores[i%4],f"fx{k+3}") for i in range(n) for d in[nn(rg.normal(0,1,3)*A_(1,.7,1))]]; s.bola(p,.15+.09*k,"clarao",f"fx{k+3}",lambda P,N:.4,h=.012)
    PAL.update({"laranja":("e04810 fc8c1c ffc840 fff4b0",A_LUZ),"negro_g":("10080c 2c1820 503038 886058",(.4,.95,.3,20,.2))})
    g=chefe(c8.genio,veste,{"p_gen":"0a2830 125058 1c847c 44b898 98e4b8 e8fff0","fumo":"10383c 1c6468 3c9c98 80d0c0 c8f8e4","linho":"vinho","lapis":"4c0c1c 901c2c d0403c f48c60 fcd8a0"},dict(tw=1.24,td=1.20,br=1.26,mao=1.40),lambda m,o,c:False,[("asa_l","pelvis",(0,0,1.1)),("fx3","root",(0,0,.05)),("fx4","root",(0,0,.05))],1.22,110)
    QFX.clear(); QFX.update({16:("fx1","fx2"),17:("fx1","fx2"),18:("fx1","fx2"),19:("fx3",),20:("fx4",),21:("fx3",)}); vv=lambda n,f,gi,**k:q(n,f,**({"mira":0,"solta":1,"asa":0,"asaz":gi}|k)); X="Spell_Simple_Shoot"; E_="Spell_Simple_Enter"; IF="Idle_FoldArms_Loop"
    AT=[vv(E_,4,20,al=.16,pi=-3),vv(E_,8,70,al=.18,pi=-6),vv(E_,12,160,al=.22,pi=-10),vv(X,0,280,al=.24,av=-.08,pi=-12),vv(X,1,420,al=.24,av=-.06,pi=-10),vv(X,2.5,520,al=.22,av=.05,pi=4),vv(X,4,590,al=.20,av=.12,pi=10),vv(X,8,640,al=.20,av=.12,pi=8),vv(X,14,690,al=.18,av=.06,pi=2),vv(X,20,720,al=.16)]
    ef=lambda s,g,arm,i:quebra(g,arm,lambda b:"lamp" if b=="lamp" else None,lambda n,c:dict(v=(0,-.1,.9),w=(3,0,4),quica=.4))+fagulhas(g,[material("fumo"),material("laranja"),material("gelo_g"),material("vene1"),material("ouro_f"),material("fumo")],90,0,(.2,1.8),.5,1.5,.075,1.7,.3,1.2,fino=.4) if i>=6 else None
    return g,[vv(IF,i*10,i*60,fase=i/6,al=.14+.05*sn(i*math.pi/3),bal=1.4) for i in range(6)]+[vv(IF,i*7,i*45,fase=i/8,al=.18+.06*sn(i*math.pi/4),bal=1.8,pi=14) for i in range(8)]+AT+morre("genio",*[("Hit_Chest" if i%2==0 else "Hit_Head",4+i%3,dict(al=.16,pi=-8,rola=(7,-7,9,-9,12,-12,0,0,0,0,0,0)[i],asa=0,asaz=60*i*i%360,esc=(1,1.03,1.07,1.12,1.17,1.22,1,1,1,1,1,1)[i],solta=1)) for i in range(12)],efeito=ef)
# ================================================================ 9 MAE-DO-OURO REAL: transforma tropa em ouro por um tempo
def maedoouro_real():
    def veste(s,g,C):
        dz=g.dz; J=g.J; o=A_(0,.20,1.62+dz); aro(s,o,.44,.44,.026,"ouro_f","spine_03",40); aro(s,o,.37,.37,.014,"luz_s","spine_03",36)          # sol atras da cabeca
        [s.espinho(o+A_(cs(t)*.44,0,sn(t)*.44),(cs(t),.04,sn(t)),.34 if i%2==0 else .19,.046 if i%2==0 else .034,"ouro_f","spine_03") for i,t in enumerate(np.linspace(-.5,3.64,15))]; [s.bola(o+A_(cs(t)*.44,-.02,sn(t)*.44),.036,"sangue","spine_03") for t in np.linspace(-.35,3.49,7)]
        s.capa("vinho","ouro_f",1.34+dz,1.20,.19,.60,.17,.08); gola_real(s,"ouro_f","vinho",1.24,1.45,.034,.30); s.bola(s.frente(0,1.20+dz,.050),(.044,.024,.056),"sangue","spine_03"); s.ombreira("ouro_f","ouro_f",(-1,1),(.100,.110,.080),(0,0,0,0,0),"ouro_f",None,(-.01,0,0)); [s.espinho(A_(sg*(s.X(.31)+.05*i),.05,s.az+.08-.02*i),(sg*(.5+.4*i),.2,1),.22-.04*i,.030,"ouro_f",s.OM) for sg in(-1,1) for i in range(3)]
        [s.espinho(C.p(sn(a)*.135,.02-cs(a)*.150,.12),(sn(a)*.40,-cs(a)*.20,1),.34-.10*abs(a),.036,"ouro_f","Head") for a in np.linspace(-1.5,1.5,7)]; s.bola(C.p(0,-.150,.150),(.030,.020,.040),"sangue","Head")
        s.saiote("vinho",.872,lambda f:.82*(1-abs(f)*.06),1,.03,.060,.050,arco=(18,18),NA=36,barra=("ouro_f",.07))
        c=(0,-1.20); rg=np.random.default_rng(5)
        def poca(r,ox,cy,oss,sd):                                             # poca de ouro derretido
            v=Vol((-r*1.25,cy-r*.9,-.03),(r*1.25,cy+r*.9,.12),.0105,False); X,Y,Z=v.xyz(); a=np.arctan2((Y-cy)*1.35,X); rr=np.sqrt(X**2+((Y-cy)*1.35)**2)*(1+.10*np.sin(a*5+sd)+.05*np.sin(a*9)); v.f=np.maximum(np.maximum(rr-r,Z-.030),-.004-Z).astype(np.float32); s.vol("p_mae",v,oss,lambda P,N:.20*ruido(P,(9,9,9),sd)-.05,0,False); [s.bola((rg.uniform(-.6,.6)*r,cy+rg.uniform(-.45,.45)*r,.03),(.055,.055,.040),"luz_s",oss,h=.009) for _ in range(5)]
        poca(.50,0,-1.20,"fx2",1); poca(.72,0,-1.20,"fx3",2)
        for k,l in((2,.60),(3,1.10)): cristais(s,[((cs(t)*.20*k,c[1]+sn(t)*.16*k,0),(cs(t)*.5,sn(t)*.4,1),l*rg.uniform(.55,1.),.070) for t in np.arange(4+3*k)*6.283/(4+3*k)],"ouro_f",f"fx{k}")
        for i in range(16): p=A_(rg.uniform(-.8,.8),-1.2+rg.uniform(-.5,.5),rg.uniform(.4,1.7)); s.bola(p,(.060,.016,.060),"luz_s" if i%3==0 else "ouro_f","fx3",None,tuple(rg.uniform(-80,80,3)),.007)      # chuva de moedas
        poca(.42,0,0,"fx4",3); poca(.74,0,0,"fx5",4); p=A_(.06,-.10,.07); aro(s,p,.15,.15,.030,"ouro_f","fx5",24,"z"); [s.espinho(p+A_(cs(t)*.15,sn(t)*.15,.01),(cs(t)*.5,sn(t)*.5,1),.17,.032,"ouro_f","fx5") for t in np.arange(8)*.785]      # no fim sobra a coroa na poca
    g=chefe(c8.maedoouro,veste,{"linho":"7c5c54 b89484 e4ccb0 fcf0dc ffffff","p_mae":"b87014 f0b040 fcdc78 fff4b0 fffff0"},dict(tw=.80,br=.72),lambda m,o,c:False,CAPA(1.32,.17)+[(f"fx{k}","root",(0,0,.05)) for k in(2,3,4,5)],1.26,100); QFX.clear(); QFX.update({q_:("fx1",) for q_ in(15,16,17,18)}|{19:("fx1","fx2"),20:("fx3",),21:("fx3",),22:("fx2",)}|{28:("fx4",),29:("fx4",),30:("fx5",)}|{q_:("fx5",) for q_ in range(31,36)})
    vv=lambda n,f,**k:q(n,f,**({"mira":0,"solta":1}|k)); X="Spell_Simple_Shoot"; E_="Spell_Simple_Enter"
    def ef(s,g,arm,i):
        """o corpo vira ouro e escorre para a poca"""
        if i<3: return None
        for o in vivos(g): o.data.materials[0]=material("p_mae")
        return quebra(g,arm,lambda b:"tudo",lambda n,c:dict(v=(0,0,-2.5),w=(0,0,0),quica=0,achata=.08,some=.5))+fagulhas(g,[material("ouro_f"),material("luz_s"),material("p_mae")],60,.42,(.1,.9),.35,1.3,.062,1.8,1,.4,fino=.35)
    return g,[vv(I_,i*10,fase=i/6,al=.16+.05*sn(i*math.pi/3),bal=1.2,vento=4) for i in range(6)]+[vv(I_,i*7,fase=i/8,al=.18+.06*sn(i*math.pi/4),bal=1.5,vento=12,pi=12) for i in range(8)]+[vv(E_,4,al=.18,pi=-3,vento=4),vv(E_,8,al=.24,pi=-8,vento=5),vv(E_,12,al=.30,pi=-12,vento=8),vv(E_,14,al=.34,pi=-13,vento=11),vv(X,1,al=.32,pi=-10,av=-.04,vento=4),vv(X,2.5,al=.26,pi=4,av=.04,vento=14),vv(X,4,al=.22,pi=10,av=.10,vento=18),vv(X,8,al=.20,pi=9,av=.10,vento=13),vv(X,14,al=.18,pi=3,av=.05,vento=6),vv(X,20,al=.16)]+morre("maedoouro",("Hit_Chest",4,dict(al=.16,pi=-7,solta=1)),("Hit_Head",5,dict(al=.12,rola=6,solta=1)),("Hit_Chest",6,dict(al=.05,pi=-10,solta=1)),(I_,0,dict(solta=1,t=0.02)),(I_,0,dict(solta=1,t=0.15)),(I_,0,dict(solta=1,t=0.28)),(I_,0,dict(solta=1,t=0.41)),*[(I_,0,dict(solta=1,t=.54+.1*i)) for i in range(5)],efeito=ef)
# ================================================================ 10 VERME COLOSSAL: engole a estrada e sai mais a frente
def verme_colossal():
    N_=14; nm=[f"s{i}" for i in range(N_)]; R0=lambda y:float(np.interp(y,[-.05,.2,.6,1.2,1.8,2.4],[.27,.30,.27,.30,.32,.33]))
    def veste(s,g,C):
        W=pesos_fila(g,nm); est=lambda P,N:.16*np.sin(np.linalg.norm(P,axis=1)*70)
        for k,a in enumerate((0,2.094,4.189)):                                     # presas grandes por fora da boca
            for b in(-.55,.55): t=a+b; c,u=A_(sn(t),0,cs(t)),A_(0,-1,0); s.tubo([c*.28+u*.02,c*.44+u*.10,c*.46+u*.32,c*.24+u*.56],[.070,.066,.046,.005],"osso_v",f"m{k}",est); aro(s,c*.43+u*.09,.072,.072,.020,"ouro",f"m{k}",16,"x")
        for i,y in enumerate((.42,.93,1.44)):                                       # aneis de pedra com friso de ouro
            v=Vol((-.50,y-.16,-.50),(.50,y+.16,.50),.0125); X,Y,Z=v.xyz(); r=np.sqrt(X**2+Z**2); q_=R0(y); s.vol("pedra_a",v.copia(np.maximum(np.maximum(np.abs(r-q_-.035)-.045,np.abs(Y-y)-.105),-Z-.10)),W,lambda P,N:gasto(P,N)-.20*(np.abs(np.sin(np.arctan2(P[:,0],P[:,2])*7))<.14)); s.vol("ouro",v.copia(np.maximum(np.maximum(np.abs(r-q_-.040)-.052,np.abs(Y-y)-.026),-Z-.08)),W)
            for a in(-1.0,0,1.0): c=A_(sn(a),0,cs(a)); cristais(s,[(c*(q_+.06)+A_(0,y,0),c+A_(0,.35,0),.36 if a==0 else .26,.085)],"pedra_a",W); s.bola(c*(q_+.095)+A_(0,y-.085,0),(.038,.030,.038),"luz_m",W)
        for x,y,h,r in((.66,.20,.62,.085),(-.60,.42,.40,.095)):                       # ruina que ele levanta junto com a areia
            s.tubo([(x,y,.02),(x*1.03,y+.02,h)],[r,r*.90],"pedra_a","monte",lambda P,N:.20*np.sin(np.arctan2(P[:,1]-y,P[:,0]-x)*8)); [s.bola((x*(1+.03*u),y+.02*u,.05+(h-.05)*u),(r*1.35,r*1.35,.040),"pedra_a","monte",gasto) for u in(0,1)]; aro(s,(x*1.02,y+.01,h*.62),r*1.06,r*1.06,.018,"ouro","monte",18,"z")
        for k,(r,l) in enumerate(((.50,.60),(.70,1.10))): chamas(s,anel(r,12+4*k,l,.13,.05),f"fx{k+1}",2,"sand",5+k); [pedra(s,(cs(t)*r*1.2,sn(t)*r*1.2,.3+.5*k*abs(sn(t*3))),(.09,.08,.07),f"fx{k+1}",(40*i,20*i,0),"areia",2,.013,i) for i,t in enumerate(np.arange(8)*.785)]
    g=feito("esq",[("fx1",None,(0,0,.02)),("fx2",None,(0,0,.02))],c8.verme,veste,{"p_ver":"240c10 501c1c 883c2c bc6c44 e4a470 fcdcac","ventre_e":"5c3020 a06840 d8a868 f8e0a8","goela":"2c0418 740c2c bc2c40 f07860"},{},lambda m,o,c:m=="ferrao",(),1.16,90); s=S_["s"]; mais(g,20,40); g.estica=1
    cv=lambda cab,mei,alt,f=0,bal=.05:[cab,mei,(bal*sn(f+.6),.0,alt),(bal*.6*sn(f+1.2),.10,alt*.62),(0,.06,.34),(0,.02,.05),(0,.02,-.02)]; pt=lambda a:{"m0":(-a,0,0),"m1":(a*.5,-a*.87,0),"m2":(a*.5,a*.87,0)}
    def F(c,ab,fx=(),**k): return dict(c=[(nm,c)],p=pt(ab),fx=fx,**k)
    P0=lambda f,ab=14:F(cv((.10*sn(f),-.90,.92+.04*sn(f)),(.06*sn(f+.3),-.48,1.24),1.18,f),ab); so=lambda h:[(0,-.10,h),(0,-.05,h*.72),(0,.0,h*.40),(0,.03,h*.14),(0,.05,-.03)]
    ID=[P0(i*math.pi/3,18+12*sn(i*math.pi/3)) for i in range(6)]; AN=[F(cv((.16*sn(i*math.pi/4),-1.06,.70+.14*sn(i*math.pi/2)),(.08*sn(i*math.pi/4+.4),-.62,1.10+.06*sn(i*math.pi/2)),1.08,i*math.pi/4,.08),12+10*sn(i*math.pi/2)) for i in range(8)]
    AT=[F(cv((0,-.46,1.60),(0,-.16,1.56),1.22),40),F(so(1.10),16,("fx1",)),F(so(.48),4,("fx1",)),F(so(.16),2,av=.14),F(so(.14),2,("fx1",),av=.48),F(so(1.30),60,("fx2",),av=.72),F([(0,-.16,1.96),(0,-.06,1.50),(0,.02,1.0),(0,.05,.45),(0,.05,-.03)],78,("fx2",),av=.78),F(cv((0,-.74,1.66),(0,-.36,1.60),1.20),10,("fx1",),av=.74),F(cv((0,-1.0,1.00),(0,-.56,1.28),1.16),6,av=.50),F(cv((0,-.92,.94),(0,-.50,1.24),1.18),14,av=.16)]
    MO=[F(cv((.20,-.40,1.60),(.10,-.10,1.52),1.20),70),F(cv((-.34,-.34,1.64),(-.16,-.06,1.54),1.20),76),F([(.10,-.12,1.90),(.05,-.05,1.46),(0,.02,.98),(0,.05,.45),(0,.05,-.03)],82),F([(-.08,-.12,1.50),(-.04,-.05,1.14),(0,.02,.78),(0,.05,.36),(0,.05,-.03)],70,("fx1",)),F(so(1.04),60,("fx1",)),F(so(.70),66,("fx2",)),F(so(.44),80,("fx1",)),F(so(.30),96)]+[F(so(.24),a) for a in(108,112,112,112)]
    EFE["verme"]=lambda s,g,arm,i:fagulhas(g,[material("areia"),material("pedra_a"),material("ouro")],70,0,(.1,1.0),.8,1.7,.080,2.0,1,.4,fino=.6) if i>=3 else None
    [m_.update(t=max(0,.1*(i-3))) for i,m_ in enumerate(MO)]; return roda2(g,s,ID+AN+AT+MO)
