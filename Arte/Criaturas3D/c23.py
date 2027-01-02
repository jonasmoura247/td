"""itens dos chefes do Gelo: g Cacador do Norte (couro, arco) e w Nevasca (tecido, magia). Arco, aljava e w sao so icone ate existir quem use"""
import c22; from c22 import *
from c22 import _ico_arma
PAL.update({"lobo":("14181e 2a323c 4c5864 76848e a8b6bc dce6e8",A_PELO),"lobo_c":("3c4650 68767e 98a8ae c8d4d6 e4ecea f4faf6",A_PELO),"couro_n":("20100c 42241a 6c4028 98643c c49060",(.46,.95,.18,16,.2)),"foca":("0c141c 1c2c3a 34506 4c".replace("34506 4c","34505f")+" 587888 88a8b4 c4dce0",(.44,.95,.30,24,.28)),
 "gelo_i":("143c6c 2468a4 489cd0 88d0ec c8f0fc f6feff",(.44,.95,.40,26,.34)),"gelo_b":("78d4f4 c0f4ff ffffff",A_LUZ),"azul_n":("0a1230 182654 2c4888 4c78b8 84acdc c0daf4",A_PANO),"neve_p":("46587c 7890b0 a8c0d8 d8e8f4 ffffff",A_PANO),"marfim_i":("4c3420 8c6c44 c8a878 ecd8ac fff8e4",(.44,.95,.20,16,.22))})
PE_=lambda P,N:.18*ruido(P,(42,42,16),8)
def peluda(s,mat,m,e,W=None): x,y,z=s.b.xyz(); s.pele_m(mat,m,e+.016*ruido(np.stack(np.broadcast_arrays(x,y,z),-1).reshape(-1,3),(26,26,15),5).reshape(s.b.f.shape),W,PE_)
# ================================================================ CACADOR DO NORTE
def cn2_elmo(s,C,W,pele=True):
    """capuz feito da cabeca do lobo: focinho em cima da testa, orelhas em pe e pelo caindo nos lados"""
    X_,Y_,Z_=C.xyz(); k=C.K; on=.010*np.sin(Z_*64+X_*30)+.008*np.sin(Y_*70+Z_*40)
    s.vol("lobo",C.v.copia(mx(C.v.f-(.040+on)*k,-(.062+Y_+.9*np.clip(.045-Z_,-.3,.0)+.10*np.clip(np.abs(X_)-.08,0,1))*k).astype(np.float32)),"Head",PE_)
    s.tubo([C.p(0,-.04,.190),C.p(0,-.140,.178),C.p(0,-.235,.140)],[.112,.088,.046],"lobo","Head",PE_,h=.007); s.tubo([C.p(0,-.150,.140),C.p(0,-.240,.118)],[.062,.040],"lobo_c","Head",PE_,h=.006); s.bola(C.p(0,-.282,.150),(.028,.020,.022),"obs","Head",h=.004)
    for sg in(-1,1):
        s.bola(C.p(sg*.060,-.160,.210),(.022,.018,.013),"gelo_b","Head",LUZ_,(0,sg*24,0),.0035); s.bola(C.p(sg*.064,-.140,.230),(.038,.030,.014),"lobo","Head",PE_,(0,sg*24,0),.005)
        s.tubo([C.p(sg*.085,.0,.215),C.p(sg*.115,.005,.290),C.p(sg*.120,-.005,.355)],[.058,.042,.006],"lobo","Head",PE_,h=.006); s.tubo([C.p(sg*.088,-.040,.235),C.p(sg*.112,-.034,.285),C.p(sg*.117,-.022,.325)],[.030,.022,.004],"lobo_c","Head",h=.005)
        for d in(.035,.065): s.espinho(C.p(sg*d,-.222+d*.8,.100),(0,-.1,-1),.040,.011,"marfim_i","Head")
        mechas(s,[([C.p(sg*.165,-.02+.05*j,.03),C.p(sg*(.185+.01*j),-.03+.05*j,-.09),C.p(sg*.165,-.035+.05*j,-.20-.03*(j%2))],[.040,.036,.006]) for j in range(4)],"lobo",W)
    # a pele do lobo cai pelas costas e cobre o cabelo do Pirata (mesmas linhas de mechas, mais grossas e compridas)
    HB=[]
    for i in range(15): a=i/14*2-1; x0=math.sin(a*1.75)*.124; y0=.02+math.cos(a*1.75)*.150; l=.50+.10*math.cos(i*2.3); HB.append(([C.p(x0*1.06,y0+.012,.055),C.p(x0*1.42,y0+.090,-.10),C.p(x0*1.72+.02*math.sin(i*3),y0+.172,-.10-l*.45),C.p(x0*1.78+.04*math.sin(i*2),y0+.212+.03*math.cos(i*5),-.12-l),C.p(x0*1.70+.04*math.sin(i*2),y0+.214+.03*math.cos(i*5),-.20-l)],[.044,.056,.050,.034,.006]))
    if pele: mechas(s,HB,"lobo",W)      # no icone so o capuz
def cn2_arm(s):
    """casaco de couro forrado: gola, barra e punhos de pelo, fecho de dente"""
    x,y,z=s.b.xyz(); Z=z-s.g.dz; tunica(s,"couro_n",.80,.62,.030,1.34); s.bracad(.600,.800,"couro_n","couro_d",e=.036); peluda(s,"lobo_c",np.abs(x-s.X(.800))-.034,.060,lado_osso("lowerarm"))
    peluda(s,"lobo_c",mx(np.abs(x+.0)*0+np.abs(x-.0)-.040-.03*np.clip(Z-1.1,0,1),.84-Z,Z-1.30,y),.050)
    peluda(s,"lobo",mx(1.235-Z+.05*np.cos(np.arctan2(y,x)*3)*.5,Z-1.45,x-s.X(.37)),.066,lambda P:MANTO(P,s))
    for zz in(.94,1.03,1.12):
        W="spine_02" if zz<1.08 else "spine_03"; a,b=s.frente(-.060,zz+s.g.dz,.060),s.frente(.060,zz+s.g.dz,.060); s.tubo([a,(a+b)/2+A_(0,-.012,0),b],[.016,.021,.005],"marfim_i",W,h=.005)
    s.saiote("couro_n",.828,lambda f:.30,13,.06,.045,.036,barra=("lobo_c",.24)); s.cinto(.850,"couro_d",.048,"marfim_i","marfim_i",.050,1.2)
def cn2_calca(s):
    """couro de foca: liso, brilhante e pintado"""
    perna_pano(s,"foca",.14,.018,.014,pinta=lambda P,N:.05*ruido(P,(20,20,20),2),div=V_(("couro_n",lambda c:np.abs(c[:,2]-s.Zp(.50))<.016),("obs",lambda c:ruido(c,(24,24,24),9)>.66)))
def cn2_bota(s):
    s.botas(.27,"couro_n","lobo_c",True,.032,.004,.052); x,y,z=s.b.xyz(); [s.pele_m("couro_d",mx(np.abs(z-s.Zp(zz))-.014,.02-x),.042,lado_osso("calf"),lambda P,N:.1) for zz in(.145,.205)]; s.pele_m("foca",mx(z-.055,.02-x),.040,s.PF,lambda P,N:.1*N[:,2])
    for sg,L_ in((1,"_l"),(-1,"_r")): [s.espinho((sg*s.g.J["foot_l"].x+k*.040,-.250,.020),(0,-1,-.1),.075,.024,"gelo_i","ball"+L_) for k in(-1,0,1)]
def cn2_arma(s):
    """arco de duas presas de mamute, amarradas no meio, com ponta de gelo"""
    H,o=s.H(); M=lambda P,N:.10*np.sin(P[:,1]*60)+.08*ruido(P,(30,12,30),3)
    for sg in(-1,1):
        p=[H+A_(a,sg*b,0) for a,b in((.0,.04),(-.055,.20),(-.075,.38),(-.015,.55),(.085,.66))]; s.tubo(p,[.054,.060,.052,.038,.016],"marfim_i",o,M,h=.006); [s.tubo([H+A_(a-.004,sg*(b-.022),0),H+A_(a+.004,sg*(b+.022),0)],[r,r],"ferrugem",o,h=.005) for a,b,r in((-.050,.17,.066),(-.064,.44,.055))]; s.espinho(p[-1]-A_(.02,sg*.02,0),(.75,sg,0),.14,.036,"gelo_i",o)
    s.tubo([H+A_(.0,-.10,0),H+A_(-.012,0,0),H+A_(.0,.10,0)],[.062,.066,.062],"couro_n",o,lambda P,N:.22*np.sin(P[:,1]*190),h=.005); s.tubo([H+A_(.085,-.655,0),H+A_(.090,0,0),H+A_(.085,.655,0)],[.010]*3,"neve_p",o,h=.0045)
def cn2_esc(s):
    """aljava de couro e pelo com flechas de ponta de gelo"""
    v,c,X,Z,Y,r,pon=na_esc(s,.24,0.); O="escudo"; u=nn(A_(.45,0,1)); w=A_(u[2],0,-u[0]); q_=lambda a,b,y=0:c+u*a+w*b+A_(0,y,0)
    for b,y,a in((-.055,.02,.36),(.0,.045,.40),(.055,.02,.35),(-.03,-.035,.33),(.03,-.035,.37)):
        s.tubo([q_(.10,b*1.1,y),q_(a-.06,b*1.7,y)],[.011,.011],"couro_d",O,h=.0045); s.tubo([q_(a-.09,b*1.7,y),q_(a-.03,b*1.75,y),q_(a+.06,b*1.85,y)],[.018,.040,.003],"gelo_i",O,lambda P,N:.2*N[:,0],h=.005)
    s.tubo([q_(-.25,0),q_(-.05,0),q_(.15,0)],[.086,.106,.122],"couro_n",O,COURO,h=.007); [s.tubo([q_(a-.016,0),q_(a+.016,0)],[R_,R_],"couro_d",O,h=.006) for a,R_ in((-.20,.100),(-.02,.118))]; s.tubo([q_(.115,0),q_(.190,0)],[.140,.140],"lobo_c",O,PE_,h=.007); s.bola(q_(-.11,0,-.108),(.036,.016,.036),"marfim_i",O,h=.005); s.bola(q_(-.11,0,-.124),(.020,.012,.020),"gelo_b",O,LUZ_,h=.004)
# ================================================================ NEVASCA (tecido, magia): so icone
def ne_elmo(s,C,W):
    """coroa de geada: aro de gelo com pontas altas na frente"""
    X_,Y_,Z_=C.xyz(); k=C.K; r=np.sqrt(X_**2+(Y_-.012)**2); s.vol("prata_i",C.v.copia((np.maximum(np.abs(r-.190)-.016,np.abs(Z_-.100)-.026)*k).astype(np.float32)),"Head",GA)
    for i in range(12):
        a=i*math.pi/6; h_=(.20,.11)[i%2]*(1+.35*math.cos(a)); b=C.p(math.sin(a)*.190,.012-math.cos(a)*.190,.110); s.tubo([b,b+A_(math.sin(a)*.03,-math.cos(a)*.03,h_*.5)*k,b+A_(math.sin(a)*.05,-math.cos(a)*.05,h_)*k],[.030,.026,.003],"gelo_i","Head",lambda P,N:.26*N[:,0],h=.005)
    s.bola(C.p(0,-.198,.100),(.032,.018,.036),"gelo_b","Head",LUZ_,h=.004)
def ne_arm(s):
    manto_(s,"neve_p","azul_n",frente="azul_n"); x,y,z=s.b.xyz(); Z=z-s.g.dz; peluda(s,"lobo_c",mx(1.225-Z+.05*np.cos(np.arctan2(y,x)*3)*.5,Z-1.45,x-s.X(.38)),.070,lambda P:MANTO(P,s)); s.cinto(.835,"azul_n",.044,"prata_i","prata_i",.046,1.1)
    c=s.frente(0,1.17+s.g.dz,.080); s.bola(c,(.046,.022,.046),"prata_i","spine_03",h=.005); s.bola(c+A_(0,-.02,0),(.028,.014,.028),"gelo_b","spine_03",LUZ_,h=.004)
def ne_calca(s):
    """saia de pano azul com placas de cristal penduradas"""
    s.saiote("azul_n",.830,lambda f:.46+.02*np.cos(f*6),19,.03,.050,.030,barra=("neve_p",.10)); s.cinto(.850,"prata_i",.040,"gelo_b","prata_i",.046,1.2)
    for i in range(14):
        a=i*360/14+13; q_,d=s.na_pele(a,.825+s.g.dz,.060); L_=(.34,.24)[i%2]; fr=A_(d[0],d[1],0)*.07; s.tubo([q_,q_+fr*.6+A_(0,0,-L_*.45),q_+fr+A_(0,0,-L_)],[.026,.040,.003],"gelo_i","pelvis",lambda P,N:.26*N[:,0],h=.006)
def ne_bota(s): sandalia(s,"gelo_i","neve_p","azul_n",brilho="gelo_b")
def _floco(s,c,m,R_=.085,O="escudo",pl=None):
    """floco de neve de seis bracos no plano da capa"""
    pl=pl or (lambda a,b:A_(a,0,b))
    for i in range(6):
        a=i*math.pi/3+math.pi/6; d=lambda t,g=0.:c+pl(math.cos(a)*t-math.sin(a)*g,math.sin(a)*t+math.cos(a)*g); s.tubo([c,d(R_)],[.0125,.009],m,O,LUZ_,h=.0045); [s.tubo([d(R_*.50),d(R_*.82,sg*R_*.34)],[.010,.007],m,O,LUZ_,h=.0045) for sg in(-1,1)]
def ne_esc(s):
    livro(s,"azul_n","prata_i",lambda s_,c,m:_floco(s_,c,m,.100),"gelo_b"); v,c,X,Z,Y,r,pon=na_esc(s,.24,0.)
    for a,b,da,db,l in((.155,-.20,.5,-.5,.10),(.10,-.205,.1,-1,.09),(.165,-.12,1,-.1,.08),(-.155,.20,-.4,.6,.09),(-.10,.205,0,1,.07)): s.espinho(c+A_(a-da*.02,-.02,b-db*.02),(da,-.25,db),l,.032,"gelo_i","escudo")
def ne_arma(s):
    """cajado com garra de dragao de gelo segurando um cristal"""
    H,o=s.H(); s.cabo([(.006,-.52,0),(-.008,-.2,0),(.006,.2,0),(0,.62,0)],[.036,.033,.032,.030],"azul_n"); [s.bola(H+A_(0,y,0),(.050,.026,.050),"prata_i",o,h=.005) for y in(-.50,-.14,.22)]; s.espinho(H+A_(0,.60,0),(0,1,0),.10,.026,"gelo_i",o); c=H+A_(0,-.74,0)
    k_=1.35; Q=lambda a,b,d=0.:c+A_(a,b,d)*k_
    s.tubo([Q(0,.14),Q(0,0),Q(0,-.19)],[.040,.098,.005],"gelo_i",o,lambda P,N:.12+.35*N[:,0],h=.007); [s.tubo([Q(k*.0,.19),Q(k*.110,.13),Q(k*.140,.01),Q(k*.085,-.09)],[.042,.042,.034,.005],"prata_i",o,lambda P,N:.2*N[:,0],h=.006) for k in(-1,1)]; [s.espinho(Q(k*.125,.05),(k,-.45,0),.12,.030,"gelo_i",o) for k in(-1,1)]; s.tubo([Q(0,.19),Q(0,.12,.110),Q(0,-.01,.125),Q(0,-.07,.065)],[.040,.036,.028,.005],"prata_i",o,h=.006); s.bola(Q(0,.19),(.058,.050,.058),"prata_i",o,h=.006)
SETS.update(g=(cn2_elmo,cn2_arm,cn2_calca,cn2_bota,cn2_arma,cn2_esc),w=(ne_elmo,ne_arm,ne_calca,ne_bota,ne_arma,ne_esc))
for _c in("ggggcc","ggggnn","ggggvn")+tuple("n"*i+"g"+"n"*(5-i) for i in range(4)): globals()["mer_"+_c]=veste2(_c)
PPU=dict(g=(74,40,60,64,51,70),w=(100,39,58,69,43,110))
for _l,_p in PPU.items():
    for _i in range(6): globals()[f"pec_{_l}{_i}"]=_ico_arma(SETS[_l][4],_p[4]) if _i==4 else pec(_l,_i,_p[_i])
    globals()[f"pec_{_l}3"]=par_reto(globals()[f"pec_{_l}3"])
import functools; SETS["q"]=(functools.partial(cn2_elmo,pele=False),)+SETS["g"][1:]; pec_g0=pec("q",0,74)
