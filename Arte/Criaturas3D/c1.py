from mol import *
PAL.update({
 "p_ogro":("121d1a 1e332a 2f4f3a 456c46 5f8a50 80a860 a9c67c",A_PELE),"peloe":("1a1010 2e1c16 4a2e1e 6b452a 8f623a b88650",A_PELO),"faixa":("2c1e1a 54402f 86694c b49468 dabd8c f0dcb0",A_PANO),"farrapo":("1e1410 3a2618 5c3e24 7e5a34 a27c4a",A_PANO),"pedra":("1c1e28 363a46 585c66 7c8084 a0a29e c4c2b6 e4e0d0",A_PEDRA),
 "p_hum":("2c1218 5a2a26 8e4a38 bc7050 dc9668 f0ba88 fcdcb0",(.46,.95,.12,14,.16)),"cab_b":("3a4058 6a7690 9ca8bc c8d2dc e8eef0 ffffff",(.42,.95,0,1,.16)),"bandana":("140c10 2a1a1a 44291f 63402c 855a3c",A_PANO),"casaco":("16080f 330e1a 561622 7a202a 9e3434 c25848",A_PANO),"calca":("16141a 2e2a2e 4c4542 6c6256 8e8268 b0a482",A_PANO),"bota_p":("0e0c12 1e1a20 342c30 4e4040 6c5850",(.44,.95,.20,16,.18)),"cilio":("120a10",A_LUZ),"iris":("2c4c78 5a90c0",A_LUZ),
 "vazio":("0a0610 180e16",A_LUZ),"rocha":("1a1a26 32323e 504e56 726e6e 948e84 b6ae9c d8d0b8",A_PEDRA),"rocha2":("1c1a24 3a3236 5e5048 846c56 a88c68 c8ac80 e4cc9c",A_PEDRA),"musgo":("16240e 2a4214 45661c 6a8e28 94b43c c0d85c",A_PELO),"luz":("1888e8 58d0ff d0fcff",A_LUZ),"brasa":("e85010 ffa020 fff0a0",A_LUZ)})
def mechas(s,L,mat,W,ton=0):
    """mechas grossas esculpidas: (pontos, raios)"""
    for i,(pts,rs) in enumerate(L):
        a=A_(*pts[0]); b=A_(*pts[-1]); c=float(np.linalg.norm(b-a))+1e-6; r=random.uniform(-.08,.08); s.tubo(pts,rs,mat,W,lambda P,N,a=a,c=c,r=r,i=i:ton+r-.12+.24*np.clip(np.linalg.norm(P-a,axis=1)/c,0,1)+.16*np.sin((P[:,0]*1.0+P[:,1]*.8)*150+i),h=.0065)
def WCAB(s,y,z,n=3):
    J=[s.g.J[f"cab{i+1}"].z for i in range(n)]
    def W(P): t=np.clip((J[0]-P[:,2])/max(1e-6,J[0]-J[-1]),0,1)*(n-1); i=np.minimum(t.astype(int),n-2); f=t-i; k=np.clip((J[0]+.10-P[:,2])/.10,0,1); R={"Head":1-k}; [R.__setitem__(f"cab{j+1}",k*((i==j)*(1-f)+(i==j-1)*f)) for j in range(n)]; return R
    return W
# ================================================================ OGRO
def ogro():
    g=ossatura("ogro",ombro=.150,quadril=.085,perna=.74); g.ppu=92; g.H=(400,312,.29); s=Bicho(g); s.corpo(tw=1.24,td=1.28,br=1.16,pn=1.24,musc=.75,barriga=.9,mao=1.22,pe=1.18,pes="pe",pesc=1.25); dz=g.dz; x,y,z=s.b.xyz()
    s.vol("p_ogro",s.b.copia(s.b.f+0),s.PB,lambda P,N:PELE(P,N,dz)-.16*(ruido(P,(20,20,20),21)>.55)); [s.bola((sg*(c[0]),c[1]-r*1.05,c[2]+r*.35),(r*.75,r*.55,r*.55),"osso",lado_osso("ball")) for c,r in s.dedos for sg in(-1,1)]
    C=Cab(g,1.24,(0,-.150,1.50)); E,L=C.E,C.L
    E((0,.025,.050),(.142,.160,.115)); E((0,-.045,-.090),(.166,.138,.104),.05); E((0,-.150,-.140),(.112,.056,.050),.035); E((.120,-.070,-.110),(.058,.080,.066),.03); L([(0,-.160,.052),(.060,-.158,.060),(.125,-.105,.078)],[.036,.038,.026],.016); E((.066,-.166,.018),(.042,.036,.022),.008,(0,-16,0),True); E((.096,-.118,-.022),(.050,.046,.034),.022)
    E((0,-.200,-.010),(.044,.036,.036),.02); E((.040,-.182,-.024),(.028,.028,.024),.01); E((.026,-.216,-.034),(.012,.012,.009),.004,sub=True); E((0,-.140,-.078),(.106,.066,.052),.03); L([(0,-.216,-.086),(.050,-.200,-.088),(.106,-.146,-.080)],[.013,.013,.009],.010,True); L([(0,-.200,-.118),(.055,-.188,-.118),(.100,-.148,-.112)],[.023,.022,.015],.014)
    L([(.045,-.182,.112),(0,-.188,.106)],[.004,.004],.012,True); L([(.150,.030,.030),(.200,.045,.058),(.250,.060,.092)],[.042,.036,.008],.018); L([(.172,.016,.036),(.205,.024,.060),(.228,.036,.078)],[.018,.016,.006],.010,True)
    def rosto(P,N): q=C.l(P); X=np.abs(q[:,0]); return .07*ruido(P,(16,16,16),3)+.05*ruido(P,(45,45,45),4)+.13*np.exp(-(X/.08)**2-((q[:,2]-.13)/.05)**2)*(q[:,1]<0)-.28*np.exp(-((X-.066)/.045)**2-((q[:,2]-.018)/.024)**2)*(q[:,1]<-.1)
    s.vol("p_ogro",C.v,"Head",rosto); s.olho(C,.066,-.158,.018,(.028,.018,.016)); s.dentes(C,[((.066,-.182,-.118),(.086,-.216,-.064),(.080,-.208,.004))],(.028,.024,.006)); s.dentes(C,[((.026,-.200,-.112),(.027,-.216,-.090),(.026,-.212,-.066)),((.048,-.192,-.060),(.049,-.208,-.082),(.048,-.204,-.098))],(.014,.013,.005))
    s.tubo([C.p(*p) for p in((.035,-.105,.120),(.052,-.150,.190),(.040,-.150,.262),(.004,-.118,.320))],[.052*1.24,.042*1.24,.026*1.24,.005],"osso","Head",lambda P,N:.16*np.sin(P[:,2]*190+P[:,1]*60)+.5*np.clip((P[:,2]-C.p(0,0,.19)[2])/.16,-.3,.5))
    # colete de pele aberto na frente
    xs=s.b.ax[0][:,None,None]; Zt=z-dz; ab=.120+.10*np.clip((1.16-Zt)/.3,0,1)+.020*np.sin(Zt*60); m=np.maximum(np.maximum(.86-Zt+.03*np.sin(x*40+y*25),Zt-1.41),np.maximum(x-s.X(.325),np.where(y<.02,ab-x,-1))); t=s.pele_m("peloe",m,.026+.006*np.sin(z*60+x*50),None,PELO_T())
    s.pelagem(t,lambda P,N:(N[:,2]>-.8),.050,.105,.030,lambda P,N:np.stack([P[:,0]*.8,N[:,1]*.1,-np.ones(len(P))],1),"peloe",s.PB,.30,.22)
    s.ombreira("couro","aco",(1,),(.178,.186,.158),(1.2,1.5,1.4,1.5,0),"osso",None,tamE=.085); s.faixas("braco",.655,.840,"faixa",.014,24); s.faixas("perna",.075,.27,"faixa",.014,30)
    s.saiote("farrapo",.800,lambda f:.215+.10*max(0,f)**4,13,.42,.055)
    # corda grossa com no
    for k,dzc in enumerate((.016,-.016)):
        pts=[s.na_pele(a,.815+dz+dzc,.034)[0] for a in range(0,360,12)]; pts=[p-A_(0,0,.030*max(0,math.cos(math.radians(a)))) for p,a in zip(pts,range(0,360,12))]; s.tubo(pts+[pts[0]],[.023]*31,"corda",CINT,lambda P,N:.26*np.sin(np.arctan2(P[:,0],-P[:,1])*46+P[:,2]*120),sub=4)
    c=pts[0]; [s.bola(c+A_(*d),r,"corda","pelvis",lambda P,N:.22*np.sin(P[:,0]*170+P[:,2]*130)) for d,r in(((-.030,-.022,.004),.034),((.032,-.022,.012),.036),((0,-.034,.0),.028))]; [s.tubo([c+A_(*p) for p in L_],[.018,.019,.022,.012],"corda","pelvis",lambda P,N:.24*np.sin(P[:,2]*170+P[:,0]*90)) for L_ in(((0,-.02,0),(-.030,-.050,-.05),(-.034,-.060,-.12),(-.036,-.060,-.17)),((.01,-.02,0),(.034,-.050,-.04),(.040,-.060,-.09),(.044,-.058,-.13)))]
    # marreta de pedra
    s.cabo([(0,-.66,0),(.006,-.2,0),(0,.26,0)],[.026,.025,.028]); H,o=s.H(); v=Vol(H+A_(-.28,-.80,-.20),H+A_(.28,-.38,.20),.0085,False); v.caixa(H+A_(0,-.59,0),(.215,.130,.130),.01,(0,0,2),.035); [v.caixa(H+A_(a,b,c),(.045,.040,.045),.01,(20,30,k*25),.01,True) for k,(a,b,c) in enumerate(((.20,-.70,.12),(-.21,-.49,.12),(-.20,-.70,-.12),(.21,-.47,-.11)))]; [v.linha([H+A_(*p) for p in L_],[.006]*len(L_),.006,True) for L_ in(((-.08,-.60,.135),(.0,-.63,.132),(.05,-.57,.135),(.13,-.60,.132)),((.216,-.60,.05),(.216,-.56,-.02),(.216,-.62,-.08)),((-.05,-.72,.05),(.02,-.722,-.02),(.07,-.72,.03)))]
    s.vol("pedra",v,o,lambda P,N:.10*ruido(P,(16,16,16),1)+.10*ruido(P,(45,45,45),2)-.16*(ruido(P,(30,30,30),6)>.55)); [s.tubo([H+A_(a,-.44,0),H+A_(a*.2,-.462,.14 if a else 0)],[.012,.012],"corda",o) for a in()]; s.bola(H+A_(0,-.735,0),(.036,.030,.036),"madeira",o,h=.006)
    O="OverhandThrow"; s.fecha(); material("terra"); g.fio=((0,-.74,0),(0,-.44,0))
    return g,PAR()+AND()+[q(O,2,av=-.05,roda=30),q(O,4.5,av=-.08,wa=20),q(O,6,av=-.08,wa=35,pi=-6),q(O,6.6,av=-.08,wa=40,pi=-9),q(O,8,av=.05,wa=20),q(O,9.6,av=.2,pi=4),q(O,12,av=.3,pi=7),q(O,15,av=.3,pi=5),q(O,22,av=.2),q(O,29,roda=60)]+MORTES[g.n]()
# ================================================================ PIRATA
def bandana(s,C,W):
    X_,Y_,Z_=C.xyz(); b_=C.v.copia(np.maximum(C.v.f-.018-.005*np.sin(Z_*70+Y_*40),(.066-.10*np.clip(Y_,-.2,.2)*.6-Z_)*C.K)); s.vol("bandana",b_,"Head",lambda P,N:.10*np.sin(P[:,2]*110+P[:,1]*60)+.05*ruido(P,(30,30,30),1)); s.bola(C.p(0,.180,.075),(.030,.028,.026),"bandana","Head"); [s.tubo([C.p(*p) for p in L_],[.018,.026,.012],"bandana",W,lambda P,N:.12*np.sin(P[:,0]*200)) for L_ in(((0,.18,.07),(.05,.25,.0),(.07,.27,-.10)),((0,.18,.07),(-.04,.26,-.02),(-.03,.29,-.14)))]
def glaive(s):
    s.cabo([(0,-.62,0),(.004,-.1,0),(0,.62,0)],[.020,.020,.020]); s.lamina([(-.035,-.60),(-.060,-.70),(-.040,-.86),(.010,-1.02),(.060,-1.13),(.075,-.98),(.060,-.84),(.045,-.74),(.110,-.80),(.085,-.70),(.040,-.62)],(4,5,6),"aco"); H,o=s.H(); [s.bola(H+A_(0,b,0),(.032,.026,.032),"ouro",o,h=.006) for b in(-.60,-.52,.60)]; s.espinho(H+A_(0,.60,0),(0,1,0),.14,.024,"aco",o)
def pirata(arma=None,cabeca=None,roupa=None):
    CB=[("cab1","Head",(0,.10,1.47)),("cab2","cab1",(0,.17,1.32)),("cab3","cab2",(0,.22,1.14))]; g=ossatura("pirata",ombro=.080,quadril=.040,perna=.90,ossos=[(a,b,(p[0],p[1],p[2]+.093)) for a,b,p in CB]+CAPA(.74+.093,.16)); g.ppu=80; g.H=(400,312,.29); s=Bicho(g); s.corpo(tw=.96,td=1.0,cint=.90,br=.92,pn=.98,musc=1,mao=1.02,pe=1.05); dz=g.dz; x,y,z=s.b.xyz()
    s.vol("p_hum",s.b.copia(s.b.f+0),s.PB,lambda P,N:PELE(P,N,dz))
    C=Cab(g,1.12,(0,-.095,1.530)); E,L=C.E,C.L; E((0,.020,.050),(.132,.155,.125)); E((0,-.045,-.070),(.112,.115,.095),.05); E((0,-.120,-.130),(.060,.045,.040),.03); L([(0,-.150,.034),(.055,-.142,.044),(.110,-.090,.050)],[.022,.024,.016],.014); E((.056,-.150,.012),(.036,.028,.020),.008,(0,-10,0),True); L([(0,-.158,.030),(0,-.196,-.022)],[.014,.021],.014); E((.018,-.176,-.030),(.016,.018,.013),.008); E((.082,-.100,-.022),(.036,.034,.026),.02); E((.135,.020,.0),(.018,.028,.036),.01)
    s.vol("p_hum",C.v,"Head",lambda P,N:.05*ruido(P,(20,20,20),3)-.20*np.exp(-((np.abs(C.l(P)[:,0])-.056)/.035)**2-((C.l(P)[:,2]-.012)/.02)**2)*(N[:,1]<0)); s.olho_h(C,.055,-.142,.010,.021,"iris","cilio",.75,"cab_b",-6)
    # bandana amarrada atras
    W=WCAB(s,0,0); (cabeca or bandana)(s,C,W)
    HB=[]                                                       # cabelo branco comprido
    for i in range(15):
        a=(i/14*2-1); r=.124; x0=math.sin(a*1.75)*r; y0=.02+math.cos(a*1.75)*.150; l=.50+.10*math.cos(i*2.3); HB.append(([C.p(x0,y0,.055),C.p(x0*1.35,y0+.050,-.10),C.p(x0*1.65+.02*math.sin(i*3),y0+.110,-.10-l*.45),C.p(x0*1.75+.04*math.sin(i*2),y0+.150+.03*math.cos(i*5),-.10-l)],[.036,.044,.034,.006]))
    mechas(s,HB,"cab_b",W)
    BA=[]                                                       # barba e bigode
    for i in range(11): a=i/10*2-1; BA.append(([C.p(a*.112,-.085-.075*(1-a*a),-.055-.030*(1-abs(a))),C.p(a*.100,-.110-.090*(1-a*a),-.140),C.p(a*.070,-.110-.085*(1-a*a),-.235-.03*(1-abs(a))),C.p(a*.020,-.105-.070*(1-a*a),-.300-.12*(1-abs(a)))],[.030,.036,.030,.006]))
    [BA.append(([C.p(sg*.008,-.186,-.048),C.p(sg*.050,-.182,-.062),C.p(sg*.092,-.150,-.105)],[.017,.020,.006])) for sg in(-1,1)]; mechas(s,BA,"cab_b","Head",.06); s.bola(C.p(0,-.195,-.335),(.024,.024,.020),"ouro","Head")
    if roupa: roupa(s)
    else:
        # calca larga, botas, cinto, bracadeiras
        m=np.maximum(z-.80-dz,s.Zp(.20)-z); s.pele_m("calca",m,.020+.020*np.exp(-((z-s.Zp(.34))/.10)**2)+.007*np.sin(z*46+x*34+y*12),None,lambda P,N:.10*np.sin(P[:,2]*46+np.abs(P[:,0])*34+P[:,1]*12)+.05*ruido(P,(30,30,30),2)); s.botas(.24,"bota_p",None,True,.026,.005); Z=np.abs(z-s.Zp(.235))-.030; s.pele_m("bota_p",np.maximum(Z,.02-x),.044,lado_osso("calf")); s.bracad(.640,.845,"bota_p","ouro",e=.020)
        # casaco vinho so da cintura para baixo, aberto na frente, com barra dourada
        s.saiote("casaco",.830,lambda f:.60,15,.05,.10,.030,arco=(322,-38),barra=("ouro",.055),NR=34,seg=.55); s.saiote("casaco",.812,lambda f:.30*(1-abs(f)*.55),3,.0,.02,.046,arco=(13,13),barra=("ouro",.10),NA=26)
        s.cinto(.850,"bota_p",.046,"ouro","ouro",.034,1.25)
    # glaive
    (arma or glaive)(s)
    A,B_,D="Sword_Regular_A","Sword_Regular_B","Sword_Regular_B_Rec"; s.fecha(); g.fio=((.06,-1.12,0),(.0,-.66,0))
    return g,PAR(vento=3)+JOG(vento=20)+[q(A,1.5),q(A,3.6,av=-.05),q(A,5.6,av=.08),q(A,6.6,av=.18),q(B_,2.5,av=.22),q(B_,4.4,av=.3),q(B_,5.9,av=.42),q(B_,7.5,av=.45),q(D,9,av=.3),q(D,21,av=.05)]+MORTES[g.n]()
# ================================================================ ESQUELETO
def esqueleto():
    g=ossatura("esqueleto",ombro=.050,quadril=.035,perna=.78); g.ppu=86; g.H=(400,312,.29); s=Bicho(g); s.corpo(tw=.74,td=.78,cint=.75,br=.62,pn=.62,musc=0,mao=1.0,pe=1.0); dz=g.dz; J=g.J; O=lambda P,N:.10*ruido(P,(24,24,24),1)+.08*ruido(P,(60,60,60),2)-.20*(ruido(P,(34,34,34),7)>.62)
    def osso(pts,rs,W,k=.012,mat="osso"): s.tubo(pts,rs,mat,W,O,k,.0065)
    zz=lambda v:v+dz
    for i in range(7): c=(0,.050-.02*math.sin(i*.5),zz(.81+.066*i)); s.bola(c,(.038,.040,.030),"osso","spine_01" if i<2 else "spine_02" if i<4 else "spine_03",O,h=.006,sombra=True)
    v=Vol((-.24,-.20,zz(.98)),(.24,.20,zz(1.36)),.0065)           # costelas abertas na frente + esterno
    for i in range(5):
        z0=zz(1.285-.058*i); w=(.135,.165,.175,.165,.135)[i]; v.linha([(0,.060,z0+.02),(w*.7,.085,z0+.015),(w,.010,z0-.005),(w*.75,-.105,z0-.030),(.022,-.135,z0-.026)],[.017,.017,.017,.016,.014],.008)
    v.cap((0,-.138,zz(1.27)),(0,-.128,zz(1.07)),.022,.014,.012); v.linha([(.02,-.10,zz(1.31)),(.12,-.06,zz(1.325)),(s.X(.29),.04,zz(1.300))],[.017,.018,.022],.01); v.elip((.105,.110,zz(1.20)),(.055,.016,.075),.01); s.vol("osso",v,"spine_03",O)
    v=Vol((-.20,-.16,zz(.64)),(.20,.16,zz(.90)),.0065); v.linha([(0,.050,zz(.80)),(.090,.030,zz(.830)),(.125,-.030,zz(.790)),(.085,-.060,zz(.720)),(.0,-.070,zz(.705))],[.030,.032,.028,.028,.022],.014); s.vol("osso",v,"pelvis",O); osso([(0,-.0,zz(1.33)),(0,-.04,zz(1.42))],[.030,.030],"neck_01")
    for sg,L_ in((1,"_l"),(-1,"_r")):
        u,e,h,t,c,f=[A_(*J[k+L_]) for k in("upperarm","lowerarm","hand","thigh","calf","foot")]; P2=lambda a,b,r,W,off=(0,0,0):osso([a+A_(*off),a+(b-a)*.16+A_(*off),a+(b-a)*.5+A_(*off),a+(b-a)*.84+A_(*off),b+A_(*off)],[r*1.55,r,r*.82,r,r*1.45],W)
        P2(u,e,.027,"upperarm"+L_); P2(e,h,.018,"lowerarm"+L_,(0,.018,0)); P2(e,h,.016,"lowerarm"+L_,(0,-.022,0)); P2(t,c,.032,"thigh"+L_); P2(c,f,.026,"calf"+L_); s.bola(c+A_(0,-.030,0),(.034,.022,.036),"osso","calf"+L_,O,h=.006)
        wx=h[0]; v=Vol((min(wx,wx+sg*.24)-.04,-.10,h[2]-.14),(max(wx,wx+sg*.24)+.04,.20,h[2]+.07),.0055,False); M_=lambda a,b,c_:(wx+sg*a,b,h[2]+c_); v.elip(M_(.045,.055,0),(.045,.065,.026),.01)
        for i,y_ in enumerate((-.012,.034,.080,.122)): v.linha([M_(.07,y_,.012),M_(.135,y_,.008),M_(.148,y_,-.048),M_(.098,y_,-.082)],[.017,.019,.017,.014],.004)
        v.linha([M_(.02,-.01,-.02),M_(.07,-.045,-.05),M_(.12,-.035,-.075)],[.018,.017,.014],.004); s.vol("osso",v,"hand"+L_,O)
        v=Vol((f[0]-.12,-.27,-.02),(f[0]+.12,.12,.13),.0055,False); v.elip((f[0],.035,.045),(.036,.055,.042),.01); [v.linha([(f[0],.0,.060),(f[0]+a*.030,-.09,.040),(f[0]+a*.044,-.175,.020),(f[0]+a*.048,-.215,.012)],[.022,.017,.018,.010],.006) for a in(-1,-.33,.33,1)]; s.vol("osso",v,"foot"+L_,O)
    C=Cab(g,1.42,(0,-.085,1.560)); E,L=C.E,C.L; E((0,.020,.055),(.146,.160,.128)); E((0,-.070,-.035),(.108,.090,.060),.04); E((.088,-.105,-.018),(.042,.040,.030),.02); L([(0,-.146,.044),(.060,-.144,.050),(.118,-.100,.046)],[.022,.024,.018],.014)
    E((.058,-.150,.004),(.040,.050,.036),.006,(0,-12,0),True); E((.012,-.168,-.046),(.012,.030,.022),.004,(0,16,0),True); E((0,-.085,-.126),(.100,.090,.046),.010); E((0,-.060,-.085),(.092,.090,.050),.02); L([(0,-.160,-.092),(.045,-.150,-.090),(.092,-.105,-.080)],[.009,.009,.008],.006,True)
    for a in(-.060,-.036,-.012,.012,.036,.060): L([(abs(a),-.165+abs(a)*.4,-.070),(abs(a),-.162+abs(a)*.4,-.118)],[.0045,.0045],.004,True) if a>0 else None
    s.vol("osso",C.v,"Head",O); [s.bola(C.p(sg*.058,-.118,.004),(.036*C.K,.016,.034*C.K),"vazio","Head") for sg in(-1,1)]; s.olho(C,.056,-.136,.002,(.017,.012,.016),rb=.45)
    X_,Y_,Z_=C.xyz(); e=.012+.008*(np.abs(Z_-.082)<.016); h=C.v.copia(np.maximum(C.v.f-e*C.K,(.066-Z_)*C.K)); s.vol("ferrugem",h,"Head",lambda P,N:.10*ruido(P,(16,16,16),5)-.24*(ruido(P,(26,26,26),6)>.35),div=[("couro",lambda c:(ruido(c,(15,15,15),8)>.30)&(C.l(c)[:,2]>.10))])
    for a in(0,90): v=C.v.copia(np.maximum(C.v.f-.021*C.K,np.maximum((.07-Z_)*C.K,(np.abs(X_ if a==0 else Y_-.02)-.013)*C.K))); s.vol("ferrugem",v,"Head",lambda P,N:.10+.1*ruido(P,(30,30,30),2))
    pregos(s,[(C.p(math.sin(a)*.160,.02-math.cos(a)*.174,.082),0) for a in np.linspace(0,2*math.pi,13)[:-1]],.012,"Head","ferrugem"); s.espinho(C.p(0,.02,.190),(0,0,1),.12,.032,"ferrugem","Head")
    s.saiote("farrapo2" if "farrapo2" in PAL else "farrapo",.800,lambda f:.17+.14*max(0,f)**4,11,.45,.030,.020); s.cinto(.830,"couro",.036,"aco",None,.030,1.0)
    ce=s.ombreira("couro","ferrugem",(-1,),(.110,.125,.105),(1,1.3,1.2,1.2,0),"osso",None,tamE=.075,desc=(-.03,0,-.01)); s.ombreira("couro","ferrugem",(1,),(.100,.115,.095),(0,0,0,0,0),"osso",None,desc=(-.03,0,-.01)); x,y,z=s.b.xyz(); s.pele_m("couro",np.maximum(np.maximum(z-s.Zp(.30),s.Zp(.14)-z),np.maximum(.02-x,y-.03)),.022,lado_osso("calf"))
    # espada larga gasta e escudo redondo no braco esquerdo
    s.cabo([(0,-.10,0),(0,.13,0)],[.020,.021],"couro"); H,o=s.H(); v=Vol(H+A_(-.13,-.16,-.05),H+A_(.13,-.06,.05),.006,False); v.caixa(H+A_(0,-.11,0),(.100,.022,.026),.004); s.vol("ferrugem",v,o); s.bola(H+A_(0,.15,0),.030,"ferrugem",o); s.lamina([(-.050,-.12),(-.055,-.34),(-.040,-.37),(-.058,-.41),(-.062,-.62),(-.030,-.72),(.045,-.80),(.052,-.55),(.046,-.52),(.052,-.47),(.046,-.12)],range(0,10),"aco",esp=.018)
    e,h=A_(*J["lowerarm_l"]),A_(*J["hand_l"]); c=(e+h)/2+A_(.03,-.115,0); R_=.265; v=Vol(c-A_(.31,.12,.31),c+A_(.31,.12,.31),.008,False); X=v.ax[0][:,None,None]-c[0]; Y=v.ax[1][None,:,None]-c[1]; Z=v.ax[2][None,None,:]-c[2]; r=np.sqrt(X*X+Z*Z); cur=Y-.45*r*r
    d=np.maximum(r-R_,np.abs(cur)-.016); tab=np.abs(((X/.082)%1)-.5); s.vol("madeira",v.copia(d+.008*(tab>.44)),"escudo",lambda P,N:.12*ruido(P,(12,12,40),1)+.14*ruido(P,(60,60,10),2)+.10*np.sin(np.floor((P[:,0]-c[0])/.082)*2.7)); s.vol("ferrugem",v.copia(np.maximum(np.abs(r-R_+.012)-.024,np.abs(cur)-.028)),"escudo",lambda P,N:.10*ruido(P,(30,30,30),3)); s.vol("ferrugem",v.copia(np.sqrt(X*X+Z*Z+((Y+.02)*1.4)**2)-.070),"escudo"); pregos(s,[(c+A_(math.cos(a)*(R_-.012),-.005,math.sin(a)*(R_-.012)),0) for a in np.linspace(0,2*math.pi,11)[:-1]],.013,"escudo","aco")
    S="Sword_Heavy_Combo"; s.fecha(); g.fio=((.04,-.79,0),(0,-.2,0))
    return g,PAR()+JOG()+[q(S,4),q(S,9,av=.05),q(S,14,av=.12),q(S,18,av=.18),q(S,24,av=.2),q(S,39,av=.28),q(S,43,av=.35),q(S,48,av=.35),q(S,92,av=.2),q(S,100)]+MORTES[g.n]()
# ================================================================ GOLEM
def golem():
    g=ossatura("golem",ombro=.200,quadril=.110,perna=.66); g.ppu=92; g.H=(400,312,.29); s=Bicho(g); J=g.J; dz=g.dz; zz=lambda v:v+dz; sd=[0]
    PT=lambda P,N:.10*ruido(P,(9,9,9),1)+.09*ruido(P,(30,30,30),2)-.18*(ruido(P,(20,20,20),6)>.58)
    def bloco(c,t,osso,rot=(0,0,0),mat="rocha",arr=.030,lascas=3,luz=(),musgo=0,h=.0095,runa=None):
        """pedra lascada, com rachadura acesa e musgo por cima"""
        sd[0]+=1; rg=np.random.default_rng(sd[0]); c=A_(*c); R=max(t)*1.25+.05; v=Vol(c-A_(*t)-R*.35-.02,c+A_(*t)+R*.35+.02,h,False); v.caixa(c,t,.01,rot,arr)
        for _ in range(lascas): k=rg.choice([-1,1],3); p=c+k*A_(*t)*rg.uniform(.92,1.12,3); v.caixa(p,[max(.025,q_*rg.uniform(.16,.34)) for q_ in t],.008,rg.uniform(-40,40,3),.005,True)
        f0=v.f.copy()
        for L_ in luz: v.linha([c+A_(*p)*A_(*t) for p in L_],[.017]*len(L_),.004,True)
        s.vol("rocha2" if sd[0]%4==2 and mat=="rocha" else mat,v,osso,PT)
        for L_ in luz: w=v.copia(np.full_like(v.f,.25)); w.linha([c+A_(*p)*A_(*t) for p in L_],[.018]*len(L_),.004); w.f=np.maximum(w.f,f0+.011).astype(np.float32); s.vol("luz",w,osso,lambda P,N:.35+.15*ruido(P,(30,30,30),1),0,False)
        if runa:
            for L_ in runa: w=v.copia(np.full_like(v.f,.25)); w.linha([c+A_(*p)*A_(*t) for p in L_],[.013]*len(L_),.003); w.f=np.maximum(w.f,f0-.002).astype(np.float32); s.vol("vazio",w,osso,lambda P,N:.3+0*P[:,0],0,False)
        if musgo:
            q_=v.copia(f0); P,F=q_.malha(); N=q_.normal(P); o_=osso; m=lambda P,N:(N[:,2]>.35)&(ruido(P,(8,8,8),sd[0])>.45-musgo); s.pelagem(q_,m,.034,.045,.026,(0,0,.25),"musgo",o_,.9,.6)
        return v
    bloco((0,.02,zz(.79)),(.195,.145,.100),"pelvis",(0,0,4)); bloco((0,.01,zz(.955)),(.235,.170,.105),"spine_01",(0,3,-5),luz=[((-.9,-1,.5),(-.3,-1.02,.1),(.1,-1,.7),(.8,-1,.2))]); bloco((0,.01,zz(1.165)),(.330,.225,.150),"spine_03",(0,0,0),arr=.045,lascas=4,luz=[((-.12,-1,.35),(-.45,-1,.75),(-.8,-1,.5)),((.12,-1,.3),(.4,-1,.65),(.55,-1,.2),(.95,-1,.35)),((0,-1,-.35),(.06,-1,-.95)),((-.6,1,.8),(-.2,1,.1),(.3,1,.3),(.5,1,-.7))]); bloco((0,.04,zz(1.31)),(.250,.185,.060),"spine_03",(6,0,0),musgo=.25)
    c=A_(0,-.225,zz(1.165)); v=Vol(c-.12,c+.12,.006,False); v.caixa(c,(.048,.030,.075),.004,(0,0,0),.006); v.caixa(c,(.075,.022,.040),.004,(0,45,0),.004); s.vol("luz",v,"spine_03",lambda P,N:.45-2.2*np.linalg.norm(P-c,axis=1),0)
    for sg,L_ in((1,"_l"),(-1,"_r")):
        S3=lambda a,b,c_:(sg*a,b,c_); u,e,h,t,k,f=[J[n_+L_] for n_ in("upperarm","lowerarm","hand","thigh","calf","foot")]; ux,ex,hx=abs(u.x),abs(e.x),abs(h.x); z0=zz(1.255)
        bloco(S3(ux+.045,.05,z0+.045),(.165,.190,.150),"upperarm"+L_,(0,sg*14,0),arr=.05,lascas=4,musgo=.35,runa=[((sg*.1,-1,.55),(sg*.1,-1,-.5)),((sg*.1,-1,.5),(sg*.45,-1,.1),(sg*.1,-1,0)),((-sg*.35,-1,.3),(-sg*.35,-1,-.6))]); bloco(S3((ux+ex)/2+.075,.07,z0),(.080,.105,.105),"upperarm"+L_,(8,0,0),lascas=2,luz=[((-.6,-1,.6),(.2,-1,-.1),(.7,-1,.5))])
        bloco(S3(ex+.085,.07,z0),(.120,.150,.150),"lowerarm"+L_,(0,0,sg*4),arr=.04,luz=[((-sg*.8,-1,-.4),(0,-1,.2),(sg*.5,-1,-.3),(sg*.9,-1,.4)),((-.6,.4,1),(0,-.1,1),(.6,.3,1))]); bloco(S3(hx-.015,.07,z0),(.075,.165,.165),"lowerarm"+L_,(4,0,0),lascas=2,mat="rocha2")
        w=Vol((min(sg*hx,sg*(hx+.42))-.03,-.22,z0-.24),(max(sg*hx,sg*(hx+.42))+.03,.36,z0+.22),.0095,False); w.caixa(S3(hx+.140,.07,z0+.03),(.095,.180,.125),.01,(0,0,0),.03); [w.caixa(S3(hx+.245,-.080+.100*i,z0+.030),(.066,.046,.070),.006,(0,sg*8,0),.02) for i in range(4)]; [w.caixa(S3(hx+.232,-.080+.100*i,z0-.100),(.062,.045,.066),.006,(0,-sg*10,0),.02) for i in range(4)]; w.caixa(S3(hx+.140,-.145,z0-.070),(.090,.048,.050),.008,(0,sg*20,sg*-18),.018); s.vol("rocha",w,"hand"+L_,PT)
        tx=abs(t.x); bloco(S3(tx,.0,s.g.perna*.72),(.105,.115,.110),"thigh"+L_,(0,sg*5,0),mat="rocha"); bloco(S3(tx+.005,-.01,s.g.perna*.475),(.120,.125,.075),"calf"+L_,(0,0,sg*6),mat="rocha2",luz=[((-.7,-1,.1),(0,-1,-.4),(.7,-1,.3))]); bloco(S3(tx+.005,.02,s.g.perna*.27),(.110,.120,.085),"calf"+L_,(0,0,-sg*4)); bloco(S3(tx+.010,-.035,.060),(.130,.180,.062),"foot"+L_,(0,0,sg*3),arr=.025,musgo=.1)
    C=Cab(g,1.0,(0,-.115,1.500),(-.30,-.30,-.24),(.30,.30,.36),.0070); v=C.v; QQ=C.Q; QQ((0,.02,.045),(.165,.160,.140),.01); QQ((0,-.120,-.085),(.140,.085,.070),.008); QQ((0,.02,.200),(.060,.150,.045),.008); QQ((.158,.02,.02),(.030,.080,.085),.006)
    QQ((0,-.150,.100),(.172,.040,.034),.006); QQ((0,-.165,.030),(.026,.040,.045),.006); QQ((.080,-.165,.028),(.052,.040,.030),.004,(0,0,0),True); QQ((0,-.215,-.052),(.120,.020,.007),.003,(0,0,0),True); [QQ((a,-.215,-.080),(.005,.020,.028),.002,(0,0,0),True) for a in(.032,.085)]; C.L([(.03,-.195,.105),(.03,-.195,.118),(.07,-.195,.118),(.07,-.195,.098),(.115,-.195,.098),(.115,-.195,.115)],[.006]*6,.003,True)
    s.vol("rocha",v,"Head",PT); [(s.bola(C.p(sg*.080,-.150,.028),(.036,.026,.025),"brasa","Head",lambda P,N:.05+0*P[:,0]),s.bola(C.p(sg*.080,-.172,.030),(.017,.010,.013),"brasa","Head",lambda P,N:.48+0*P[:,0])) for sg in(-1,1)]; s.pelagem(C.v,lambda P,N:(N[:,2]>.3)&(ruido(P,(9,9,9),4)>.25),.034,.045,.026,(0,0,.25),"musgo","Head",.9,.6)
    X_="Punch_Cross"; s.fecha(); g.fio=((-.1,-.1,0),(-.1,.1,0)); fx("fx") if 0 else None; material("rocha"); material("rocha2")
    return g,PAR("Idle_Loop",60)+AND()+[q(X_,0,av=-.03),q(X_,2,av=-.10,pi=-4),q(X_,3,av=-.16,pi=-8),q(X_,3.4,av=-.18,pi=-10),q(X_,4.2,av=-.05,pi=-4),q(X_,5.2,av=.15,pi=2),q(X_,8,av=.42,pi=9),q(X_,11,av=.42,pi=8),q(X_,17,av=.2,pi=2),q(X_,23)]+MORTES[g.n]()
