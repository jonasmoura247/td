import os
"""pecas dos aliados: rostos, cabelos, roupas, armas de cada classe, arco com corda e braco que alcanca um ponto (IK)"""
from c4 import *
PAL.update({
 "placa":("13141e 262a38 3e4558 5a6478 7c8798 a4aeb8 dce2e4",(.52,.95,.30,20,.24)),
 "p_anao":("2e1414 5e2a22 944c36 c27450 e09a6c f2bf90 fddcb4",(.46,.95,.12,14,.16)),"p_elfo":("3a1c1a 74402e b0724e dca074 f2c698 fce2bc fff4da",(.44,.92,.08,12,.14)),"p_negro":("12080a 28140f 41241a 5e3826 7b4e35 9c6b4a c4966e",(.46,.95,.14,14,.18)),"cab_p":("08080c 15131a 25212a 3a343e 575060",A_PELO),"p_goba":("16240e 28401a 40622a 5e8638 80a848 a4c662 cae08c",(.46,.95,.12,14,.18)),
 "cab_r":("240c08 4c1c10 7e3216 b0501e d87a34 f4a858",A_PELO),"cab_l":("2e1a0c 5c3618 8c5a24 bc8438 e0ae58 f8d88c",A_PELO),"cab_a":("1e0f0a 40211 3 683a1e 90582c b88044 d8aa68".replace("40211 3","402113"),A_PELO),"cab_v":("0a1c16 12362a 1c5a3e 2e7e50 4ea468 84c888",A_PELO),"cab_n":("120a0a 2a1812 48291c 6a4028 8e5c3a b28256",A_PELO),
 "malha":("16181f 2c303a 474d58 687078 8e959a b8bcba",(.42,.95,.30,24,.2)),"tunica":("241c14 44382a 6a5a42 8e7e5c b2a27c d2c6a0",A_PANO),"marrom":("1a100c 34201 6 54341f 77502e 9a7044 bc9464".replace("34201 6","342016"),(.46,.95,.18,16,.2)),"azul":("0e1a30 1a3254 2c5480 467cac 70a8d0 a8d4ec",A_PANO),"azul_e":("0c1020 161f3a 233358 34507c 5078a4",A_PANO),"creme":("44321e 7c6240 ae9464 d4bf8c eedfb4 fcf6da",A_PANO),
 "verde_e":("0a120e 13231a 1e3827 2d5036 45704a 689464",A_PANO),"verde_c":("0c1c12 163620 22562f 388044 5ca45e 90c684",A_PANO),"preto":("08090c 12151a 1e242a 2e373c 465054",A_PANO),"calca_h":("16120e 2a241a 443a28 62543a 82724e",A_PANO),
 "gema":("0c5a34 18a058 48e088 b0ffd0",(.30,.95,.5,20,.3)),"gema_a":("103c9c 2078e0 58b8ff d0f0ff",(.30,.95,.5,20,.3)),"lamp":("e08818 ffd050 fff8c0",A_LUZ),"runa":("2890e0 88e0ff",A_LUZ),"pena_b":("5c5044 94887a c8c0b0 f0ece0",A_PELO),"luz_v":("28b060 80f0a0 e8ffe8",A_LUZ),"luz_a":("2070e0 60c0ff e8faff",A_LUZ),"iris_m":("5a3418 9a6434",A_LUZ),"arco_m":("1e0e08 42200f 6e3a1a 9c5c2a c88a48 ecbc78",(.42,.95,.25,18,.2)),"papel":("7a5c38 b89864 e4d0a0 fcf4d8",A_PANO),"grafite":("141216 2a272c 46424a 68646a 949092",A_PANO),"bloco":("1a1822 34323e 545362 7a7a88 a4a5ac cccbc6",(.52,.95,.06,8,.22)),"runa_l":("ff7a1c ffd070",A_LUZ),"luz_l":("e8641c ffb048 fff2c8",A_LUZ),"gema_l":("8c2c10 e0641c ffa840 fff0b8",(.30,.95,.5,20,.3)),"cab_b":("3a3440 6c6672 a09a9e cac5c2 e8e4dc fbf9f2",A_PELO)})
TOPO=lambda x,Z,z1:Z-z1-1.2*np.clip(x-.125,0,.2)
WR=lambda P:.09*np.sin(P[:,2]*44+np.abs(P[:,0])*52+3*ruido(P,(5,5,5),2))
Z_=lambda s:s.b.xyz()[2]-s.g.dz
# ------------------------------------------------ rostos
_cab=cabeleira
def rosto(s,K,z,pele,raca="humano",iris="iris_m",sob="cab_n",y=-.085,abre=.78):
    C=Cab(s.g,K,(0,y,z),(-.42,-.36,-.26),(.42,.29,.36)); E,L=C.E,C.L; an=raca=="anao"; el=raca=="elfo"; f=.92 if el else 1.10 if an else 1
    E((0,.018,.048),(.136,.155,.126)); E((0,-.045,-.070),(.112*f if an else .104*f,.112,.092),.05); E((0,-.122,-.130 if not el else -.138),(.050*f,.042,.036),.03); L([(0,-.146,.036),(.055,-.142,.044),(.110,-.090,.050)],[.014,.015,.012] if not an else [.022,.024,.016],.014); E((.056,-.150,.010),(.036,.020,.024),.010,(0,-8,0),True); E((.082,-.100,-.026),(.034,.032,.026) if an else (.026,.028,.022),.02)
    if an: L([(0,-.158,.028),(0,-.200,-.020)],[.016,.030],.014); E((.026,-.180,-.028),(.020,.020,.017),.008)
    else: L([(0,-.154,.026),(0,-.186 if not el else -.180,-.024)],[.010,.017 if not el else .013],.013); E((.014,-.170,-.030),(.012,.014,.010),.008)
    L([(.130,.012,-.005),(.195,.045,.040),(.255,.085,.105)],[.026,.026,.005],.012) if el else E((.138,.020,.0),(.018,.030,.038),.01)
    if el: L([(.148,.000,.006),(.196,.026,.044),(.226,.052,.076)],[.010,.012,.004],.008,True)
    s.vol(pele,C.v,"Head",lambda P,N:.05*ruido(P,(20,20,20),3)-(.14 if an else .06)*np.exp(-((np.abs(C.l(P)[:,0])-.056)/.035)**2-((C.l(P)[:,2]-.012)/.02)**2)*(N[:,1]<0)); s.olho_h(C,.055,-.142,.008,.0235 if an else .0275,iris,"cilio",abre,sob,-7)
    if not an: s.tubo([C.p(-.034,-.150,-.086),C.p(0,-.162,-.090),C.p(.034,-.150,-.084)],[.004*K,.006*K,.004*K],"boca","Head",h=.0035,sombra=False)
    return C
def cara_gob(s,K,z,olho="olho",bri="brilho",sorriso=True):
    C=Cab(s.g,K,(0,-.105,z),(-.44,-.36,-.26),(.44,.29,.36)); E,L=C.E,C.L; E((0,.020,.045),(.140,.150,.115)); E((0,-.050,-.060),(.126,.108,.080),.05); E((0,-.125,-.126),(.048,.048,.034),.035); L([(0,-.146,.040),(.055,-.150,.040),(.112,-.098,.074)],[.026,.028,.018],.014); E((.060,-.156,.008),(.040,.034,.025),.008,(0,-20,0),True); E((.090,-.112,-.028),(.036,.040,.028),.02)
    L([(0,-.150,.030),(0,-.208,-.012),(0,-.232,-.050)],[.022,.032,.020],.016); E((.024,-.192,-.028),(.020,.024,.017),.01); L([(0,-.174,-.094),(.055,-.162,-.086),(.108,-.106,-.050)],[.020,.018,.009],.006,True); L([(.130,.020,.010),(.215,.040,.045),(.330,.080,.115)],[.046,.052,.006],.018); L([(.155,.004,.018),(.220,.014,.048),(.295,.050,.095)],[.018,.028,.006],.010,True)
    s.vol("p_gob",C.v,"Head",lambda P,N:.07*ruido(P,(16,16,16),3)-.22*np.exp(-((np.abs(C.l(P)[:,0])-.060)/.045)**2-((C.l(P)[:,2]-.008)/.026)**2)*(N[:,1]<0)); s.olho(C,.060,-.140,.008,(.026,.018,.018),olho,bri,rot=18)
    s.vol("boca",C.v.copia(np.maximum(C.v.f+.012,np.abs(C.xyz()[2]+.078)*C.K-.038)),"Head",None,0,False)
    s.dentes(C,[((.052,-.160,-.108),(.056,-.170,-.080),(.054,-.166,-.050))],(.014,.013,.005))
    if sorriso: s.dentes(C,[((a,-.168+a*a*4,-.076+a*.2),(a,-.172+a*a*4,-.088+a*.2),(a,-.168+a*a*4,-.100+a*.2)) for a in(.012,.033)],(.0085,.008,.004))
    return C
# ------------------------------------------------ cabelo
def cabeleira(s,C,mat,n=22,franja=9,esp=.015,cor=None,lado=.0):
    """touca de fios que deixa a orelha de fora"""
    v=C.v; X_,Y_,Zc=C.xyz(); f0=v.f; o=np.minimum(np.abs(X_)-.120,np.minimum(.062-np.abs(Y_-.022),.052-np.abs(Zc-.012))); v.f=np.maximum(f0,(o+.0)*C.K+(esp+.01)*C.K*(o>0)).astype(np.float32); _cab(s,C,mat,n,franja,esp,cor,lado); v.f=f0
def cachos(s,C,mat,n=24,comp=1.,cai=.10,W="Head",tras=.0):
    """cabelo curto: mechas finas e pontudas, coladas na cabeca e penteadas para tras; cada volta cobre a raiz da outra"""
    T=[]; rg=np.random.default_rng(8); k=C.K
    for ln,(th,m,alt) in enumerate(((1.62,13,.0),(1.25,13,.006),(.85,11,.014),(.45,8,.020))):
        for i in range(m):
            a=-.62*math.pi+(i+.5*(ln%2))/(m-1)*2*math.pi*.62+math.pi/2 if ln<3 else i*.8; a+=rg.uniform(-.06,.06); d=A_(math.sin(th)*math.cos(a),math.sin(th)*math.sin(a),math.cos(th)); d2=A_(math.sin(min(2.3,th+.62))*math.cos(a),math.sin(min(2.3,th+.62))*math.sin(a)+.10,math.cos(min(2.3,th+.62))); R0=A_(.150,.165,.138); c=A_(0,.018,.046); l=.030*comp; w=rg.uniform(-.018,.018)
            if d2[1]<-.45 and d2[2]<.35: continue
            T.append(([C.p(*(c+d*R0*(1.0+alt))),C.p(*(c+nn(d+d2)*R0*(1.10+alt+.05*comp)+A_(w*.5,0,0))),C.p(*(c+d2*R0*(1.12+.10*comp)+A_(w,.012+l*.5,-l*.4)))],[.026*k,.031*k,.004]))
    mechas(s,T,mat,W)
def nuca(s,C,mat,comp=.20,n=9,W="Head"):
    """cabelo comprido atras da cabeca, cobrindo a nuca"""
    mechas(s,[([C.p(math.sin(a)*.135,.020+math.cos(a)*.150,.085),C.p(math.sin(a)*.150,.030+math.cos(a)*.160,-.030),C.p(math.sin(a)*.135,.030+math.cos(a)*.150,-.110),C.p(math.sin(a)*.110+.012*math.sin(i*2),.035+math.cos(a)*.140,-.110-comp*(1-.35*abs(a)/1.9))],[.034*C.K,.040*C.K,.032*C.K,.005]) for i,a in enumerate(np.linspace(-1.75,1.75,n))],mat,W)
def franja_lado(s,C,mat,sinal=1,z=.170):
    mechas(s,[([C.p(sinal*(.05-.02*i),-.060,z),C.p(sinal*(.03-.045*i),-.140,.140-.006*i),C.p(sinal*(-.02-.050*i+.0),-.152+.010*i,.080-.012*i)],[.028*C.K,.030*C.K,.006]) for i in range(-1,3)],mat,"Head")
def tranca(s,pts,mat,r,W="Head",fim="couro",n=None):
    """tranca: gomos cruzados ao longo da curva, amarra e ponta solta"""
    p=np.array([A_(*q_) for q_ in pts]); L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; n=n or max(4,int(L_[-1]/(r*1.15))); f=lambda t:A_(*[np.interp(t*L_[-1],L_,p[:,k]) for k in range(3)])
    for i in range(n): t=(i+.5)/n; q_=f(t); k=r*(1.05-.35*t); s.bola(q_+A_((.35 if i%2 else -.35)*k,0,0),(k*1.05,k*.95,k*1.0),mat,W,lambda P,N,q_=q_,i=i,k=k:.16*np.sin((P[:,0]*(1 if i%2 else -1)+P[:,2])*2.2/k*1.5)+.10*np.clip(N[:,2],-1,1),h=max(.004,k/5),sombra=True)
    e=f(1.); s.bola(e+A_(0,0,-r*.1),(r*.66,r*.66,r*.42),fim,W,lambda P,N:.1+0*P[:,0],h=.005); s.tubo([e,e+A_(0,0,-r*1.3),e+A_(0,.0,-r*2.8)],[r*.45,r*.70,.004],mat,W)
def barba(s,C,mat,comp=1.,tran=True,metal="aco"):
    BA=[]
    for i in range(13): a=i/12*2-1; c=(1-abs(a)**1.5); BA.append(([C.p(a*.120,-.075-.085*(1-a*a),-.045-.035*c),C.p(a*.118,-.110-.100*(1-a*a),-.125),C.p(a*.088,-.120-.095*(1-a*a),-.205-.05*c*comp),C.p(a*.045,-.115-.080*(1-a*a),-.250-.14*c*comp)],[.034*C.K,.042*C.K,.034*C.K,.006]))
    [BA.append(([C.p(sg*.006,-.196,-.050),C.p(sg*.055,-.192,-.066),C.p(sg*.105,-.150,-.115)],[.020*C.K,.024*C.K,.006])) for sg in(-1,1)]; mechas(s,BA,mat,"Head",.04)
    if tran: [tranca(s,[C.p(sg*.075,-.190,-.180),C.p(sg*.080,-.190,-.270),C.p(sg*.075,-.175,-.330)],mat,.024*C.K,"Head",metal,4) for sg in(-1,1)]; s.bola(C.p(0,-.205,-.330),(.026*C.K,.026*C.K,.018*C.K),metal,"Head"); s.tubo([C.p(0,-.20,-.33),C.p(0,-.195,-.38),C.p(0,-.185,-.43)],[.018,.028,.004],mat,"Head")
def tiara(s,C,mat="placa",z=.095,l=.016,e=.022):
    X_,Y_,Zc=C.xyz(); s.vol(mat,C.v.copia(np.maximum(C.v.f-e*C.K,(np.abs(Zc-z+.12*np.clip(Y_,-.2,.2)*-.3)-l)*C.K)),"Head",lambda P,N:.12+.06*ruido(P,(40,40,40),2),.5)
# ------------------------------------------------ roupa
def tunica(s,mat,z0=.80,manga=.56,e=.014,z1=1.345,W=None): x,y,z=s.b.xyz(); Z=z-s.g.dz; s.pele_m(mat,np.maximum(np.maximum(z0-Z,TOPO(x,Z,z1)),x-s.X(manga)),e+.005*np.sin(z*44+x*42+y*12),None,W or (lambda P,N:WR(P)+.06*ruido(P,(14,14,14),4)))
def calca(s,mat,fim=.20,e=.016): x,y,z=s.b.xyz(); s.pele_m(mat,np.maximum(z-s.g.dz-.82,s.Zp(.15)-z),np.where(z<s.Zp(fim+.05),.007,e+.012*np.exp(-((z-s.Zp(fim+.12))/.06)**2)+.005*np.sin(z*46+x*34)),None,lambda P,N:.10*np.sin(P[:,2]*46+np.abs(P[:,0])*34+P[:,1]*12)+.05*ruido(P,(30,30,30),2))
def colete(s,mat="couro",z0=.82,z1=1.33,ab=0,e=.024,lado=.27,reb="aco",costura=True):
    x,y,z=s.b.xyz(); Z=z-s.g.dz; m=np.maximum(np.maximum(z0-Z,Z-z1+.22*np.exp(-(x/.06)**2)*(y<0)*.35),x-s.X(lado)); m=np.maximum(m,np.where(y<.02,ab-x,-1)) if ab else m; s.pele_m(mat,m,e+.007*(np.abs(x-.10)<.010)*(y<0),None,lambda P,N:COURO(P,N)-.02)
    if costura and not ab: [s.tubo([s.frente(-.022,zz+s.g.dz-.012,e+.004),s.frente(.022,zz+s.g.dz+.012,e+.004)],[.0065,.0065],"faixa","spine_02" if zz<1.1 else "spine_03",h=.0045,sombra=False) for zz in np.arange(z0+.12,z1-.10,.055)]
    if reb: pregos(s,[s.na_pele(a,zz+s.g.dz,e+.006) for zz in(.95,1.08,1.20) for a in(-34,34)],.010,s.PB,reb)
MALHA=lambda P,N:.24*np.sin(P[:,2]*230+np.sign(np.sin(P[:,0]*230+P[:,1]*230))*1.4)*.8
def cota(s,manga=.52,z0=.70,z1=1.36,e=.013): x,y,z=s.b.xyz(); Z=z-s.g.dz; s.pele_m("malha",np.maximum(np.maximum(z0-Z,TOPO(x,Z,z1)),x-s.X(manga)),e,None,MALHA)
def peitoral(s,mat="placa",z0=.86,z1=1.32,e=.032,lado=.262):
    x,y,z=s.b.xyz(); Z=z-s.g.dz; s.pele_m(mat,np.maximum(np.maximum(z0-Z,Z-z1+.09*np.exp(-(x/.08)**2)*(y<0)),x-s.X(lado)),e+.010*np.exp(-(x/.018)**2)*(y<0)+.008*(np.abs(Z-1.03)<.010)+.007*(np.abs(Z-.94)<.008),None,lambda P,N:.05*ruido(P,(24,24,24),4)-.12*(ruido(P,(44,44,44),6)>.62)); pregos(s,[s.na_pele(a,1.24+s.g.dz,e+.010) for a in(-40,40,-140,140)]+[s.na_pele(a,.90+s.g.dz,e+.010) for a in(-55,-28,28,55)],.010,s.PB,"aco")
def ombro_aco(s,R_=(.140,.150,.125),mat="placa",friso="placa",lados=(-1,1),desc=(0,0,0)):
    for k,(f,d) in enumerate(((1.0,0),(.86,.050))): s.ombreira(mat,friso,lados,tuple(r*f for r in R_),(0,)*5,"aco",None,desc=(desc[0]+d*1.2,desc[1],desc[2]-d*1.1),sulco=k==0,pinta=lambda P,N:.06*ruido(P,(24,24,24),4)+.08*N[:,2]-.10*(ruido(P,(44,44,44),6)>.62))
def luvas(s,mat="couro",x0=.700,e=.012): x=s.b.xyz()[0]; s.pele_m(mat,s.X(x0)-x,e+.012*(x<s.X(x0+.030)),lambda P:s.PB(P))
def joelho(s,mat="placa"):
    for sg,L_ in((1,"_l"),(-1,"_r")): q_,n=s.perna(s.Zp(.445),-math.pi/2,.018); s.bola(q_*A_(sg,1,1),(.066,.032,.070),mat,"calf"+L_,lambda P,N:.06+.05*N[:,2],h=.0065,sombra=True)
def bolsa(s,ang,z=.79,t=(.060,.036,.056),mat="couro"):
    c,d=s.na_pele(ang,z+s.g.dz,.045); s.bola(c,(t[0]*.92,t[1]*1.25,t[2]),mat,"pelvis",COURO,(0,0,ang),h=.006,sombra=True); s.bola(c+d*.018+A_(0,0,t[2]*.45),(t[0]*.95,t[1]*1.05,t[2]*.55),"bota","pelvis",COURO,(0,0,ang),h=.006); s.bola(c+d*(t[1]*1.45),(.012,.010,.014),"aco","pelvis",h=.004)
def frasco(s,ang,cor,z=.77): c,d=s.na_pele(ang,z+s.g.dz,.050); s.bola(c,(.028,.028,.034),cor,"pelvis",h=.005); s.bola(c+A_(0,0,.040),(.012,.012,.016),"madeira","pelvis",h=.004)
def lanterna(s,c,osso,k=1.):
    c=A_(*c); s.bola(c,(.030*k,.030*k,.042*k),"lamp",osso,lambda P,N:.1-3*np.linalg.norm(P-c,axis=1),h=.005); [s.bola(c+A_(0,0,dz_*k),(.036*k,.036*k,.013*k),"ferrugem",osso,h=.005,sombra=True) for dz_ in(-.046,.046)]; [s.tubo([c+A_(a*k,b*k,-.045*k),c+A_(a*k,b*k,.045*k)],[.006*k]*2,"ferrugem",osso,h=.0045,sombra=False) for a,b in((-.032,-.008),(.032,-.008),(0,-.033),(0,.033))]; s.tubo([c+A_(-.022*k,0,.055*k),c+A_(0,0,.088*k),c+A_(.022*k,0,.055*k)],[.006*k]*3,"ferrugem",osso,h=.0045,sombra=False)
def rolo(s,ang,z=.74,r=.070):
    c,d=s.na_pele(ang,z+s.g.dz,.040); t=nn(np.cross(d,(0,0,1))); [s.tubo([c+d*(.012*k)+(t*math.cos(a)+A_(0,0,1)*math.sin(a)*1.25)*r*(1-.10*k) for a in np.linspace(0,2*math.pi,15)],[.011]*15,"corda","pelvis",lambda P,N:.24*np.sin(P[:,2]*190+P[:,1]*120),sub=2,h=.005) for k in(0,1)]
def manto(s,mat,barra=None,comp=.86,gola=.36,la0=.22,la1=.44,y0=.160,fecho="ouro",z=1.33,rasgo=.10):
    s.capa(mat,barra,z+s.g.dz,comp,la0,la1,y0,rasgo); x,y,zz=s.b.xyz(); Z=zz-s.g.dz; gm=np.maximum(np.maximum(1.225-Z+.05*np.cos(np.arctan2(y,s.b.ax[0][:,None,None])*5)*.5,Z-1.45),x-s.X(gola)); s.pele_m(mat,gm,.034+.010*np.sin(Z*62+x*22+y*26),lambda P:MANTO(P,s),lambda P,N:.12*np.sin(P[:,2]*62+np.abs(P[:,0])*22+P[:,1]*26))
    if fecho: c=s.frente(0,1.265+s.g.dz,.050); s.bola(c,(.032,.018,.032),fecho,"spine_03",lambda P,N:.1,h=.005); fecho=="ouro" and [s.espinho(c+A_(math.cos(a)*.028,-.004,math.sin(a)*.028),(math.cos(a),0,math.sin(a)),.024,.009,"ouro","spine_03") for a in np.linspace(0,6.28,9)[:-1]]
def capuz(s,C,mat,barra=None,e=.034):
    X_,Y_,Zc=C.xyz(); v=C.v.copia(np.full_like(C.v.f,.25)); v.elip(C.p(0,.018,.040),[q_*C.K for q_ in(.150,.160,.140)],.01); v.elip(C.p(0,-.020,-.080),[q_*C.K for q_ in(.128,.120,.095)],.05); [v.linha([C.p(*q_) for q_ in((0,.06,.10),(0,.150,.100),(0,.225,.040))],[r*C.K for r in(.120,.085,.020)],.05)]; v.elip(C.p(0,.030,-.120),[q_*C.K for q_ in(.130,.130,.080)],.05); ov=(np.sqrt((X_/.112)**2+((Zc+.012)/.128)**2)-1)*.11; m=np.where(Y_<.015,-ov,-.02)*C.K; f=v.f-(e-.012+.003*np.sin(Zc*50+Y_*30))*C.K; s.vol(mat,C.v.copia(np.maximum(np.maximum(f,m),-(C.v.f-.006*C.K))),"Head",lambda P,N:.05*np.sin(C.l(P)[:,2]*50+C.l(P)[:,1]*30)+.06*ruido(P,(26,26,26),1))
    if barra: s.vol(barra,C.v.copia(np.maximum(np.maximum(f-.010*C.K,(np.abs(ov-.014)-.014)*C.K),np.maximum((Y_-.015)*C.K,-(C.v.f-.004*C.K)))),"Head",lambda P,N:.05)
def elmo(s,C,mat="placa",nasal=True,face=True):
    X_,Y_,Zc=C.xyz(); f=C.v.f; k=C.K; cr=C.v.copia(np.full_like(f,.25)); cr.elip(C.p(0,.018,.048),[q_*k for q_ in(.140,.158,.130)],.01); P_=lambda P,N:-.13+.10*ruido(P,(18,18,18),5)-.14*(ruido(P,(34,34,34),6)>.5)
    s.vol(mat,cr.copia(np.maximum(cr.f-.022*k,(.056-Zc-.16*np.clip(Y_,-.05,.2))*k)),"Head",P_); s.vol(mat,cr.copia(np.maximum(cr.f-.034*k,(np.abs(Zc-.066+.16*np.clip(Y_,-.05,.2))-.017)*k)),"Head",lambda P,N:.14+P_(P,N)*.5); s.vol(mat,cr.copia(np.maximum(cr.f-.034*k,np.maximum((.06-Zc)*k,(np.abs(X_)-.015)*k))),"Head",lambda P,N:.14)
    if nasal: s.vol(mat,C.v.copia(np.maximum(f-.022*k,np.maximum((np.abs(X_)-.014)*k,np.maximum((-.032-Zc)*k,(Zc-.07)*k)))+np.where(Y_<0,0,1)),"Head",lambda P,N:.10)
    if face: s.vol(mat,C.v.copia(np.maximum(np.maximum(cr.f*0+f-.024*k,(.094-np.abs(X_))*k),np.maximum(np.maximum((-.120-Zc)*k,(Zc-.07)*k),np.maximum((Y_-.09)*k,(-.125-Y_)*k)))),"Head",P_)
    pregos(s,[(C.p(math.sin(a)*.176,.018-math.cos(a)*.194,.066-.16*np.clip(.018-math.cos(a)*.17,-.05,.2)),0) for a in np.linspace(.26,2*math.pi+.26,13)[:-1]],.011,"Head",mat)
def capacete(s,C):
    X_,Y_,Zc=C.xyz(); k=C.K; c=C.v.copia(np.full_like(C.v.f,.25)); c.elip(C.p(0,.018,.055),[q_*k for q_ in(.150,.168,.140)],.01); r=np.sqrt((X_/.95)**2+(Y_-.018)**2); f=np.maximum(c.f-.010*k,(.070-Zc)*k); aba=np.maximum((r-.218)*k,(np.abs(Zc-.074+.35*np.maximum(r-.15,0))-.011)*k); cri=np.maximum(c.f-.026*k,np.maximum((np.abs(X_)-.017)*k,(.07-Zc)*k)); P_=lambda P,N:-.15+.12*ruido(P,(16,16,16),5)-.18*(ruido(P,(30,30,30),6)>.4); s.vol("placa",c.copia(np.minimum(np.minimum(f,aba),cri)),"Head",P_)
    q_=C.p(0,-.172,.120); s.bola(q_,(.048*k,.026,.048*k),"ferrugem","Head",h=.005,sombra=True); s.bola(q_+A_(0,-.022,0),(.034*k,.014,.034*k),"lamp","Head",lambda P,N:.45-5*np.linalg.norm(P-q_-A_(0,-.02,0),axis=1),h=.0045); pregos(s,[(C.p(math.sin(a)*.158,.018-math.cos(a)*.178,.092),0) for a in np.linspace(.5,5.78,9)],.010,"Head","aco")
# ------------------------------------------------ armas
def picareta(s,k=1.,mat="aco",esq=False):
    s.cabo([(0,-.62*k,0),(.006,-.2*k,0),(-.004,.24*k,0)],[.021,.020,.022],"madeira",esq); H,o=s.H(esq); y0=-.56*k; s.tubo([H+A_(*p) for p in((-.34*k,y0+.115*k,0),(-.18*k,y0-.010*k,0),(0,y0-.040*k,0),(.18*k,y0-.010*k,0),(.34*k,y0+.115*k,0))],[.005,.027*k,.038*k,.027*k,.005],mat,o,lambda P,N:.10+.20*np.clip((np.abs(P[:,0]-H[0])-.16*k)/.12,-.3,1)-.14*(ruido(P,(40,40,40),4)>.5)); v=Vol(H+A_(-.07,y0-.10,-.07),H+A_(.07,y0+.07,.07),.006,False); v.caixa(H+A_(0,y0-.025,0),(.040,.050,.040),.004); s.vol("ferrugem",v,o); s.bola(H+A_(0,.24*k,0),.026,"ferrugem",o)
def machado(s,k=1.,mat="aco",esq=False,osso=None,H=None):
    H0,o=s.H(esq); H=H0 if H is None else A_(*H); o=osso or o; s.tubo([H+A_(0,-.60*k,0),H+A_(.006,-.2*k,0),H+A_(0,.24*k,0)],[.020*k,.019*k,.021*k],"madeira",o,lambda P,N:.14*ruido(P,(90,6,90),1)); s.lamina([(.015*k,-.565*k),(-.08*k,-.60*k),(-.165*k,-.665*k),(-.205*k,-.56*k),(-.200*k,-.44*k),(-.150*k,-.345*k),(-.08*k,-.44*k),(.015*k,-.465*k)],(2,3,4),mat,osso=o,H=H,esp=.020); s.bola(H+A_(.02*k,-.515*k,0),(.034*k,.060*k,.030*k),"ferrugem",o,h=.006)
def clava(s):
    s.cabo([(0,-.20,0),(0,.0,0),(0,.20,0)],[.022,.022,.022]); H,o=s.H(); s.tubo([H+A_(0,-.16,0),H+A_(0,-.34,0),H+A_(0,-.58,0),H+A_(0,-.66,0)],[.032,.052,.070,.060],"madeira",o,lambda P,N:.12*ruido(P,(60,8,60),1),h=.007); [s.vol("aco",(lambda v:(v.cap(H+A_(0,b-.018,0),H+A_(0,b+.018,0),r,r,.003),v)[1])(Vol(H+A_(-.12,b-.05,-.12),H+A_(.12,b+.05,.12),.006,False)),o) for b,r in((-.26,.054),(-.42,.070),(-.60,.080))]; [s.espinho(H+A_(math.cos(a)*.060,b,math.sin(a)*.060),(math.cos(a),0,math.sin(a)),.062,.018,"aco",o) for b in(-.34,-.51) for a in np.linspace(0,6.28,7)[:-1]+(b*9)]; s.bola(H+A_(0,.21,0),.030,"aco",o)
def escudo(s,tipo=0,R_=.27):
    e,h=A_(*s.g.J["lowerarm_l"]),A_(*s.g.J["hand_l"]); c=(e+h)/2+A_(.03,-.125,0); a_=1.22 if tipo else 1.; v=Vol(c-A_(.33,.13,.40),c+A_(.33,.13,.40),.008,False); X=v.ax[0][:,None,None]-c[0]; Y=v.ax[1][None,:,None]-c[1]; Z=(v.ax[2][None,None,:]-c[2])/a_; r=np.sqrt(X*X+Z*Z); cur=Y-.45*r*r; O="lowerarm_l"
    d=np.maximum(r-R_,np.abs(cur)-.016); tab=np.abs(((X/.082)%1)-.5); s.vol("madeira",v.copia(d+.008*(tab>.44)),O,lambda P,N:.12*ruido(P,(12,12,40),1)+.14*ruido(P,(60,60,10),2)); aro=lambda q_,l,es=.028:s.vol("placa",v.copia(np.maximum(q_-l,np.abs(cur)-es)),O,lambda P,N:.06+.10*ruido(P,(30,30,30),3)); aro(np.abs(r-R_+.012),.024); s.vol("placa",v.copia(np.sqrt(X*X+Z*Z+((Y+.02)*1.4)**2)-(.055 if tipo else .070)),O)
    if tipo: aro(np.abs(np.sqrt((X)**2+(Z+.02)**2)-.125),.010,.026); [aro(np.abs(np.sqrt((X-.085*math.cos(t))**2+(Z-.085*math.sin(t))**2)-.075),.010,.027) for t in(math.pi/2,math.pi*7/6,math.pi*11/6)]
    else: aro(np.maximum(np.minimum(np.abs(X),np.abs(Z)),r-R_),.016,.025)
    pregos(s,[(c+A_(math.cos(a)*(R_-.012),-.005,math.sin(a)*(R_-.012)*a_),0) for a in np.linspace(0,2*math.pi,13)[:-1]],.012,O,"aco")
def espada(s,k=1.,H=None,osso=None,cabo="couro"):
    H0,o=s.H(); H=H0 if H is None else A_(*H); o=osso or o; s.tubo([H+A_(0,-.10*k,0),H+A_(0,.13*k,0)],[.019,.020],cabo,o); v=Vol(H+A_(-.15,-.16,-.05),H+A_(.15,-.06,.05),.006,False); v.linha([H+A_(-.115*k,-.130*k,0),H+A_(0,-.105*k,0),H+A_(.115*k,-.130*k,0)],[.017,.022,.017],.006); s.vol("aco",v,o); s.bola(H+A_(0,.150*k,0),.029,"aco",o); s.lamina([(-.046*k,-.12*k),(-.046*k,-.66*k),(0,-.80*k),(.046*k,-.66*k),(.046*k,-.12*k)],(0,1,2,3),"aco",osso=o,H=H,esp=.018,pinta=lambda P,N:-.16*(np.abs(P[:,0]-H[0])<.009))
def adaga(s,esq=False,k=1.,punho="verde_c"):
    m=-1 if esq else 1; s.cabo([(0,-.09,0),(0,.11,0)],[.017,.019],punho,esq); H,o=s.H(esq); s.bola(H+A_(0,.125,0),.023,"aco",o); v=Vol(H+A_(-.10,-.14,-.05),H+A_(.10,-.06,.05),.006,False); v.caixa(H+A_(0,-.10,0),(.060,.016,.024),.004); s.vol("aco",v,o); s.lamina([(-.026*m*k,-.10),(-.034*m*k,-.26*k),(-.060*m*k,-.38*k),(-.105*m*k,-.50*k),(-.020*m*k,-.42*k),(.022*m*k,-.30*k),(.026*m*k,-.10)],(2,3,4,5),"aco",esq,.015)
def lanca(s,ponta="aco",enfeite=None):
    s.cabo([(0,-.62,0),(.006,-.1,0),(0,.52,0)],[.018,.018,.018]); H,o=s.H(); s.lamina([(-.030,-.62),(-.066,-.71),(-.040,-.84),(0,-.96),(.040,-.84),(.066,-.71),(.030,-.62)],(1,2,3,4),ponta); s.bola(H+A_(0,-.61,0),(.028,.046,.028),"couro",o,lambda P,N:.2*np.sin(P[:,1]*240),h=.006); s.bola(H+A_(0,.53,0),.024,"ferrugem",o)
    if enfeite: [s.tubo([H+A_(a*.2,-.57,-.02),H+A_(a,-.55,-.09),H+A_(a*1.6,-.50,-.17)],[.007,.024,.004],m,o,lambda P,N:.14*np.sin(P[:,2]*150)) for a,m in((-.03,enfeite),(.03,"pena_b"))]
def cajado(s,tipo):
    H,o=s.H(); G=lambda r,cor,c:(lambda v:s.vol(cor,v,o,lambda P,N:.18*np.sign(N[:,0])*.8+.12*N[:,2],.6))((lambda v:(setattr(v,"f",(lambda X,Y,Zz:(np.maximum(np.abs(X)*1.25+np.abs(Zz)*1.25,0)+np.abs(Y)*.62-r)*.7)(v.ax[0][:,None,None]-c[0],v.ax[1][None,:,None]-c[1],v.ax[2][None,None,:]-c[2]).astype(np.float32)),v)[1])(Vol(A_(*c)-r*1.9,A_(*c)+r*1.9,.006,False)))
    if tipo=="sol":
        s.cabo([(.0,-.50,0),(-.010,-.25,0),(.006,.1,0),(0,.62,0)],[.021,.018,.017,.015],"creme"); [s.tubo([H+A_(*p) for p in((0,-.44,0),(sg*.030,-.52,0),(-sg*.018,-.60,0),(sg*.04,-.66,0))],[.013]*4,"creme",o) for sg in(-1,1)]; c=H+A_(0,-.77,0); s.tubo([c+A_(math.cos(a)*.088,math.sin(a)*.105,0) for a in np.linspace(0,2*math.pi,17)],[.017]*17,"ouro",o,sub=2); [s.espinho(c+A_(math.cos(a)*.098,math.sin(a)*.115,0),(math.cos(a),math.sin(a),0),.065,.015,"ouro",o) for a in np.linspace(0,6.283,11)[:-1]]; G(.066,"gema",c)
    elif tipo=="orbe":
        s.cabo([(.006,-.52,0),(-.010,-.25,.006),(.008,.1,0),(-.004,.66,0)],[.024,.021,.020,.019]); c=H+A_(.010,-.72,0); s.tubo([H+A_(*p) for p in((0,-.48,0),(-.070,-.58,0),(-.110,-.71,0),(-.070,-.84,0),(.0,-.875,0))],[.026,.026,.022,.016,.005],"madeira",o); s.tubo([H+A_(*p) for p in((0,-.50,0),(.075,-.58,0),(.100,-.66,0))],[.022,.018,.005],"madeira",o); s.bola(c,(.078,.078,.078),"gema_a",o,lambda P,N:.25*np.clip(N[:,2]*.6-N[:,0]*.5,-1,1),h=.006); [s.bola(H+A_(0,b,.016),(.010,.018,.010),"runa",o,h=.004) for b in(-.40,-.33,-.26,.12,.19,.26)]
    elif tipo=="bruxa":
        s.cabo([(.010,-.50,0),(-.018,-.25,.010),(.012,0,0),(-.010,.30,.008),(.006,.62,0)],[.025,.021,.021,.020,.016]); s.tubo([H+A_(*p) for p in((0,-.46,0),(-.085,-.56,0),(-.105,-.70,.01),(-.030,-.82,.01),(.070,-.80,0),(.080,-.70,0))],[.026,.023,.021,.019,.015,.005],"madeira",o,lambda P,N:.14*ruido(P,(60,14,60),2)); G(.062,"cristal",H+A_(-.010,-.675,0)); s.tubo([H+A_(0,-.47,-.02),H+A_(-.04,-.45,-.10),H+A_(-.05,-.42,-.19)],[.008,.024,.004],"pena_b",o); s.tubo([H+A_(0,-.45,-.02),H+A_(.03,-.43,-.09),H+A_(.045,-.40,-.16)],[.008,.022,.004],"pena_b",o)
def cajado_runa(s):
    """bloco de pedra preso por aros de ouro, com uma runa acesa em cada face e o cristal na ponta"""
    H,o=s.H(); s.cabo([(0,-.52,0),(.004,-.2,0),(0,.60,0)],[.034,.030,.029]); c=H+A_(0,-.62,0)
    v=Vol(c-.17,c+.17,.006,False); v.caixa(c,(.080,.100,.080),.018); s.vol("bloco",v,o,lambda P,N:.14*ruido(P,(22,22,22),4)-.12*(ruido(P,(40,40,40),7)>.5),.6)
    for y in(-.098,.098): v=Vol(c-.17,c+.17,.006,False); v.caixa(c+A_(0,y,0),(.090,.017,.090),.004); s.vol("ouro",v,o)
    for f_ in(A_(0,0,1),A_(1,0,0)):
        for sg in(-1,1):
            q_=c+f_*sg*.083; e_=np.cross((0,-1,0),f_*sg); [s.tubo([q_+e_*x0+A_(0,y0,0),q_+e_*x1+A_(0,y1,0)],[.011,.011],"runa_l",o,h=.0045,sombra=False) for x0,y0,x1,y1 in((-.022,.060,-.022,-.060),(-.022,-.050,.036,-.022),(-.022,-.006,.030,.020))]
    [s.espinho(c+A_(math.cos(a)*.030,-.105,math.sin(a)*.030),(math.cos(a)*.30,-1,math.sin(a)*.30),L_,.030,"gema_l",o) for a,L_ in((0,.10),(2.1,.13),(4.2,.09))]; s.espinho(c+A_(0,-.100,0),(0,-1,0),.17,.040,"gema_l",o); s.bola(H+A_(0,.61,0),.042,"ouro",o)
def tricornio(s,C,mat="bota",barra="ouro",pena="pano"):
    """chapeu de tres pontas: aba larga dobrada para cima nos lados, uma ponta na frente"""
    c=A_(*C.p(0,0,0)); k=C.K; v=Vol(c-A_(.46,.46,.12),c+A_(.46,.52,.42),.008,False); X=(v.ax[0][:,None,None]-c[0])/k; Y=(v.ax[1][None,:,None]-c[1])/k-.018; Z=(v.ax[2][None,None,:]-c[2])/k
    r=np.sqrt(X*X+Y*Y)+1e-6; t=np.arctan2(X,-Y); u=(1-np.cos(3*t))/2; R_=.285-.045*u; h=.086+u*1.15*np.maximum(0,r-.150)-.10*(1-u)*np.maximum(0,r-.17); aba=np.maximum(r-R_,np.abs(Z-h)-.012); copa=np.maximum(np.sqrt((X/.150)**2+((Y)/.168)**2+((Z-.075)/.135)**2)-1,-(Z-.07)/.1)*.14
    P_=lambda P,N:.10*ruido(P,(16,16,16),5)-.05; s.vol(mat,v.copia((np.minimum(aba,copa)*k).astype(np.float32)),"Head",P_); s.vol(barra,v.copia((np.maximum(np.maximum(r-R_-.006,R_-.020-r),np.abs(Z-h)-.018)*k).astype(np.float32)),"Head",lambda P,N:.05); s.vol(barra,v.copia((np.maximum(copa-.006,np.abs(Z-.112)-.014)*k).astype(np.float32)),"Head",lambda P,N:.05)
    if pena: [s.tubo([C.p(-.15,.02,.11),C.p(-.20,.10,.24+d_),C.p(-.18,.24,.31+d_),C.p(-.13,.36,.25+d_)],[.010,.034,.036,.005],m_,"Head",lambda P,N:.16*np.sin(P[:,1]*120+P[:,2]*60)) for m_,d_ in((pena,0),("pena_b",-.05))]
def bacamarte(s):
    """coronha de madeira, cano de ferro com aros de ouro e boca larga"""
    H,o=s.H(); T=lambda P_,R_,m,**k:s.tubo([H+A_(*p) for p in P_],R_,m,o,**k); veio=lambda P,N:.14*ruido(P,(60,8,60),1)
    T(((0,-.46,-.010),(0,-.10,-.014),(0,.03,-.008),(0,.13,-.045),(0,.24,-.085)),[.034,.042,.038,.046,.068],"madeira",pinta=veio); T(((0,.235,-.083),(0,.275,-.093)),[.074,.070],"ouro")
    v=Vol(H+A_(-.16,-.82,-.13),H+A_(.16,.02,.19),.006,False); X=v.ax[0][:,None,None]-H[0]; t=-(v.ax[1][None,:,None]-H[1]); Z=v.ax[2][None,None,:]-H[2]-.036; r=np.sqrt(X*X+Z*Z); b=np.clip((t-.50)/.27,0,1); R_=.040+.070*b**1.6
    s.vol("aco",v.copia(np.maximum(np.maximum(r-R_,t-.54),-.02-t).astype(np.float32)),o); oco=np.maximum(r-R_+.020,.60-t); s.vol("ouro",v.copia(np.maximum(np.maximum(np.maximum(r-R_-.004,t-.77),.53-t),-oco).astype(np.float32)),o); s.vol("escuro",v.copia((np.maximum(np.maximum(r-R_+.014,t-.70),.60-t)*np.ones_like(v.f)).astype(np.float32)),o)
    aro=lambda y,l,e:s.vol("ouro",v.copia((np.maximum(np.maximum(r-R_-e,np.abs(t-y)-l),-oco)*np.ones_like(v.f)).astype(np.float32)),o); aro(.40,.014,.012); aro(.20,.014,.012); aro(.762,.012,.012)
    v=Vol(H+A_(-.10,-.12,-.06),H+A_(.10,.10,.14),.006,False); v.caixa(H+A_(0,-.01,.034),(.052,.060,.034),.004); s.vol("ouro",v,o); s.espinho(H+A_(0,.040,.062),(0,.45,1),.095,.024,"aco",o); T(((0,-.03,-.045),(0,.0,-.090),(0,.045,-.055)),[.010]*3,"ouro")
def clarao(s,mat="luz_l"):
    """jato de fogo que sai da boca da arma para a frente"""
    c=A_(*s.g.J["orbe"])+A_(0,.02,.036); s.bola(c,(.085,.15,.085),mat,"orbe",lambda P,N:.5-3.2*np.hypot(P[:,0]-c[0],P[:,2]-c[2]),h=.007); s.espinho(c+A_(0,-.08,0),(0,-1,0),.34,.070,mat,"orbe"); [s.espinho(c+A_(math.cos(a)*.03,-.04,math.sin(a)*.03),(math.cos(a)*q_,-1,math.sin(a)*q_),L_,.046,mat,"orbe") for k,a in enumerate(np.linspace(0,6.283,9)[:-1]) for q_,L_ in[((1.5,.24),(.75,.27))[k%2]]]
OSSOS_ARCO=lambda s_J:[]
def arco(s):
    """arco recurvo grosso na mao esquerda (osso arco); corda dobra no osso corda, flecha no osso flecha"""
    H=A_(*s.g.J["arco"]); N_=17; L_=[]
    for i in range(N_): t=i/(N_-1)*2-1; u=abs(t); L_.append(H+A_(0,.02+.20*u**1.6-.62*max(0,u-.80)**1.15,t*.66))
    s.tubo(L_,[.017+.019*(1-abs(i/(N_-1)*2-1))**.7 for i in range(N_)],"arco_m","arco",lambda P,N:.16*ruido(P,(30,30,8),1)+.10*np.clip(-N[:,1],-1,1),sub=4,h=.0055); s.bola(H+A_(0,.02,0),(.034,.040,.075),"bota","arco",lambda P,N:.22*np.sin(P[:,2]*200),h=.005)
    for i in(1,5,11,15): s.bola(L_[i],(.031,.033,.020) if i in(5,11) else (.024,.026,.018),"ferrugem" if i in(5,11) else "aco","arco",h=.005,sombra=True)
    a,m,b=L_[1],A_(*s.g.J["corda"]),L_[-2]; n=10; P=[];F=[];w=[]
    for k,(p,q_) in enumerate(((a,m),(m,b))):
        for i in range(n+1):
            t=i/n; c=p+(q_-p)*t; [P.append(c+A_(.0085*math.cos(u),.0085*math.sin(u),0)) for u in(0,2.1,4.2)]; w+= [t if k==0 else 1-t]*3
        b0=k*(n+1)*3; F+=[(b0+i*3+j,b0+i*3+(j+1)%3,b0+i*3+3+(j+1)%3,b0+i*3+3+j) for i in range(n) for j in range(3)]
    w=np.array(w); s.peca("pena_b",np.array(P),F,np.full(len(P),.75),lambda P_:{"arco":1-w,"corda":w}); s.tubo([m,m+A_(0,-.74,0)],[.0115,.0115],"creme","flecha",h=.0045); s.lamina([(-.040,0),(0,-.13),(.040,0),(0,-.025)],(0,1,2),"aco",osso="flecha",H=m+A_(0,-.71,0),esp=.022); folhas(s,[(m+A_(0,-.02,0),(math.cos(u)*.35,-1,math.sin(u)*.35),(math.cos(u+1.57),0,math.sin(u+1.57)),.15,.034,0,None) for u in(1.57,3.7,5.8)],"pena_b","flecha")
def BARCO(g_perna,ombro): return []
def aljava(s,mat="couro",y0=.245):
    dz=s.g.dz; a,b=A_(.11,y0-.01,.93+dz),A_(-.20,y0+.015,1.37+dz); s.tubo([a,(a+b)/2,b],[.058,.072,.080],mat,"spine_03",COURO,h=.007); u=nn(b-a); [s.tubo([a+(b-a)*t-u*.016,a+(b-a)*t+u*.016],[r,r],"bota","spine_03",h=.007) for t,r in((.12,.074),(.52,.084),(.97,.092))]; rg=np.random.default_rng(3); w=nn(np.cross(u,(0,1,0)))
    for i in range(6): p=b+w*(.045*math.cos(i*1.05))+A_(0,1,0)*(.040*math.sin(i*1.05)); e=p+u*rg.uniform(.15,.21); s.tubo([p,e],[.010,.010],"creme","spine_03",h=.0045,sombra=False); folhas(s,[(e-u*.045,u+w*c_*.30+A_(0,d_*.30,0),(d_,c_,0),.115,.034,0,None) for c_,d_ in((1,0),(-1,0),(0,1))],"pena_b","spine_03")
def gola(s,mat,x1=.34,z0=1.205,e=.036,fecho="aco"):
    """capuz abaixado: pano enrolado nos ombros, com ponta nas costas"""
    x,y,zz=s.b.xyz(); Z=zz-s.g.dz; gm=np.maximum(np.maximum(z0-.10*np.clip(y,0,.2)*3-Z+.018*np.cos(np.arctan2(y,s.b.ax[0][:,None,None])*7),Z-1.45),x-s.X(x1)); s.pele_m(mat,gm,e+.012*np.sin(Z*58+x*20+y*24),None,lambda P,N:.14*np.sin(P[:,2]*58+np.abs(P[:,0])*20+P[:,1]*24)); dz=s.g.dz
    [s.tubo([(-.150,.02,1.385+dz-k*.05),(-.120,.130,1.375+dz-k*.055),(0,.185+.02*k,1.345+dz-k*.07),(.120,.130,1.375+dz-k*.055),(.150,.02,1.385+dz-k*.05)],[.030,.044,.054,.044,.030],mat,"spine_03",lambda P,N:.14*np.sin(P[:,0]*70+P[:,2]*40),h=.007,sombra=True) for k in(0,1)]
    if fecho: c=s.frente(0,1.255+dz,.050); s.bola(c,(.034,.018,.034),fecho,"spine_03",lambda P,N:.12,h=.005)
def cabelo_solto(s,C,mat,comp=1.):
    """cabelo curto de homem: mechas largas que saem do redemoinho, descem em S e viram a ponta para fora"""
    T=[]; rg=np.random.default_rng(5); k=C.K
    for vo,(m,r,zf,al) in enumerate(((17,1.0,-.050,0.),(13,1.05,.035,.010),(9,1.02,.105,.022))):
        for i in range(m):
            a=(i+.5*vo)/m*2*math.pi-math.pi; fr=math.cos(a); sn=math.sin(a); j=rg.uniform(-.022,.022); frente=fr>.45
            if frente and vo==0: continue
            lado=1 if a>-.25 else -1; la=.060*lado*frente; z3=(.108+.02*vo+j if frente else zf-.040*(fr<-.2)+j*1.6)
            T.append(([C.p(.020*sn+.03,.010-.03*fr,.180+al),C.p(sn*.120*r+la*.5,.012-fr*.140*r,.168+al),C.p(sn*.168*r+la,.018-fr*.180*r,(.140 if frente else .070+.4*zf)),C.p(sn*(.205+j)*r+la*1.7,.018-fr*(.214+j)*r,z3+.012)],[.018*k,.031*k,.028*k,.003]))
    mechas(s,T,mat,"Head")
# ------------------------------------------------ pose fina: braco alcanca um ponto; arco e corda
import corpo3 as _c3
_foto=_c3.fotografa; EST=dict(i=-1)
def _quat(pb,Q): bpy.context.view_layer.update(); M=pb.matrix; pb.matrix=Matrix.Translation(M.translation)@Q.to_matrix().to_4x4()@M.to_quaternion().to_matrix().to_4x4()
def alcanca(arm,L,alvo,cot=(.6,.5,-.8)):
    """leva o punho ao ponto (espaco do corpo): dois ossos, cotovelo para o lado pedido"""
    B=arm.pose.bones; bpy.context.view_layer.update(); u,e,h=B["upperarm"+L],B["lowerarm"+L],B["hand"+L]; S_=u.matrix.translation.copy(); a=(e.matrix.translation-S_).length; b=(h.matrix.translation-e.matrix.translation).length; T=V(alvo); d=T-S_; l=min(d.length,(a+b)*.995); d.normalize(); k=(a*a-b*b+l*l)/(2*l); r=math.sqrt(max(0,a*a-k*k)); p=V((cot[0]*(1 if L=="_l" else -1),cot[1],cot[2])); p=(p-d*p.dot(d)).normalized(); E_=S_+d*k+p*r
    _quat(u,(e.matrix.translation-S_).rotation_difference(E_-S_)); bpy.context.view_layer.update(); e0=e.matrix.translation.copy(); _quat(e,(h.matrix.translation-e0).rotation_difference(S_+d*l-e0)); bpy.context.view_layer.update()
def absoluto(arm,n,rx,rz=0): bpy.context.view_layer.update(); pb=arm.pose.bones[n]; pb.matrix=Matrix.Translation(pb.matrix.translation)@((Quaternion((0,0,1),math.radians(rz))@Quaternion((1,0,0),math.radians(rx)))@arm.data.bones[n].matrix_local.to_quaternion()).to_matrix().to_4x4()
def punho(arm,L,rx,rz=0):
    """vira a mao para o furo do punho ficar no eixo da arma: o cabo passa por dentro dos dedos em vez de furar a mao"""
    bpy.context.view_layer.update(); B=arm.pose.bones; h=B["hand"+L]; g=Quaternion((0,0,1),math.radians(rz))@Quaternion((1,0,0),math.radians(rx))@V((0,-1,0)); f=(h.matrix.translation-B["lowerarm"+L].matrix.translation).normalized(); f=f-g*f.dot(g)
    if f.length<.2: return
    f.normalize(); x0=V((1 if L=="_l" else -1,0,0)); y0=V((0,-1,0)); M=Matrix((f,g,f.cross(g))).transposed()@Matrix((x0,y0,x0.cross(y0))); h.matrix=Matrix.Translation(h.matrix.translation)@(M.to_quaternion()@arm.data.bones["hand"+L].matrix_local.to_quaternion()).to_matrix().to_4x4(); bpy.context.view_layer.update()
def segunda(arm,k):
    """mao esquerda no cano: acha o punho que poe o furo da mao exatamente na arma"""
    B=arm.pose.bones; M=B["arma"].matrix; q_=M.to_quaternion()@arm.data.bones["arma"].matrix_local.to_quaternion().inverted(); alvo=M.translation+q_@V((0,k["duas"],.02)); furo=V((.10,-.03,-.06)); T=alvo+V((.05,.06,.04))
    for _ in range(4): alcanca(arm,"_l",T,k.get("cl",(.9,.2,-.7))); punho(arm,"_l",k["mira"],k.get("miz",0)); h=B["hand_l"]; r=h.matrix.to_quaternion()@arm.data.bones["hand_l"].matrix_local.to_quaternion().inverted(); T=alvo-r@furo
    if "MEDE" in os.environ: bpy.context.view_layer.update(); print("fim mao",EST["i"],k["duas"],round((h.matrix.translation+r@furo-alvo).length,3),round((h.matrix.translation-B["lowerarm_l"].matrix.translation).normalized().cross((q_@V((0,-1,0)))).length,2))
def capa_fora(s):
    """a capa nunca entra no corpo: um molde invisivel de tronco e saia empurra o pano para fora em todo quadro"""
    g=s.g; dz=g.dz; b=s.b; x,y,z=b.xyz(); Z=z-dz; cinto=int(np.argmin(np.abs(b.ax[2]-.80-dz))); fat=b.f[:,:,cinto]<0; xs=np.abs(b.ax[0][fat.any(1)]).max(); ys=b.ax[1][fat.any(0)]; cy,ry=(ys.max()+ys.min())/2,(ys.max()-ys.min())/2
    f=np.maximum(b.f-np.clip((1.24-Z)/.10,0,1)*.125+.02*(Z>1.24),np.maximum(x-s.X(.27),.78-Z)); q=np.clip((.86-Z)/.44,0,1); saia=np.maximum((np.sqrt((x/(xs+.09+.11*q))**2+((y-cy)/(ry+.12+.12*q))**2)-1)*ry,np.maximum(Z-.86,.36-Z)); v=b.copia(np.minimum(f,saia)*np.ones_like(b.f)); P,F=v.malha(); me=bpy.data.meshes.new("molde"); me.from_pydata([tuple(map(float,p)) for p in P],[],F); me.update()
    o=bpy.data.objects.new("molde",me); bpy.context.scene.collection.objects.link(o); W=dict(s.PB(P)); baixo=P[:,2]-dz<.84
    if "pelvis" not in W: W["pelvis"]=np.zeros(len(P))
    for n,w in W.items():
        w=np.where(baixo,1. if n=="pelvis" else 0.,w); vg=o.vertex_groups.new(name=n); [vg.add([int(i)],float(w[i]),"REPLACE") for i in np.nonzero(w>.01)[0]]
    capas=[c for c in g.arm.children_recursive if c.type=="MESH" and "capa1" in c.vertex_groups]; assert capas; o.parent=g.arm; o.matrix_world=g.mw; o.modifiers.new("a","ARMATURE").object=g.arm; o.hide_render=True
    for c in capas: m=c.modifiers.new("fora","SHRINKWRAP"); m.target=o; m.wrap_method="NEAREST_SURFACEPOINT"; m.wrap_mode="OUTSIDE"; m.offset=.012
def capa_costas(arm,morto):
    """cada parte da capa acompanha a coluna ali embaixo e nunca gira para dentro do corpo"""
    B=arm.pose.bones; dq=lambda b:b.matrix.to_quaternion()@arm.data.bones[b.name].matrix_local.to_quaternion().inverted()
    for n,ref in(("capa1","spine_02"),("capa2","spine_01"),("capa3","pelvis")):
        bpy.context.view_layer.update(); b=B[n]; R=dq(B[ref]); e=(R.inverted()@dq(b)).to_euler("XYZ")
        if morto: L=arm.data.bones; b.matrix=B[ref].matrix@L[ref].matrix_local.inverted()@L[n].matrix_local; continue
        if e.x<.05: e.x=.05
        else: continue
        b.matrix=Matrix.Translation(b.matrix.translation)@(R@e.to_quaternion()@arm.data.bones[n].matrix_local.to_quaternion()).to_matrix().to_4x4()
    bpy.context.view_layer.update()
def ajusta(arm,k):
    B=arm.pose.bones; tem="arco" in B
    if "capa1" in B and any(c.name.startswith("molde") for c in arm.children): capa_costas(arm,bool(k.get("mor")))
    if k.get("mor"):
        if "mag" in B: B["mag"].matrix_basis=Matrix.Scale(.001,4)
        return
    if "mag" in B: B["mag"].matrix_basis=Matrix.Scale(max(.001,k.get("mag",0)),4)
    if "me" in k: alcanca(arm,"_l",k["me"],k.get("cl",(.6,.4,-.8)))
    if "md" in k: alcanca(arm,"_r",k["md"],k.get("cr",(.6,.4,-.8)))
    if ("md" in k) and k.get("pg"): punho(arm,"_r",k["mira"],k.get("miz",0))
    if ("md" in k) and "mira" in k: absoluto(arm,"arma",k["mira"],k.get("miz",0))
    if "duas" in k and k.get("pg"): segunda(arm,k)
    elif "duas" in k: bpy.context.view_layer.update(); M=B["arma"].matrix; q_=M.to_quaternion()@arm.data.bones["arma"].matrix_local.to_quaternion().inverted(); alcanca(arm,"_l",M.translation+q_@V((0,k["duas"],0))+V((.03,.05,.05)),(.9,.2,-.7))
    if "cara" in k: absoluto(arm,"Head",k.get("nuca",-6),k["cara"])
    if tem:
        absoluto(arm,"arco",k.get("arco",-50),k.get("arz",0)); pu=k.get("puxa",0); B["corda"].matrix_basis=Matrix(); bpy.context.view_layer.update()
        if pu: Mc=B["corda"].matrix.copy(); q_=Mc.to_quaternion()@arm.data.bones["corda"].matrix_local.to_quaternion().inverted(); Mc.translation=Mc.translation+q_@V((0,pu,0)); B["corda"].matrix=Mc; bpy.context.view_layer.update(); alcanca(arm,"_r",B["corda"].matrix.translation+V((-.03,.10,.02)),(1.,.6,-.05))
        B["flecha"].matrix_basis=Matrix() if k.get("fle") else Matrix.Scale(.001,4)
    bpy.context.view_layer.update()
def foto(gg,mz,out,nome,*a):
    i=int(nome[1:])
    if i!=EST["i"] and "g" in EST: ajusta(EST["g"].arm,EST["T"][i]); EST["i"]=i
    return _foto(gg,mz,out,nome,*a)
_c3.fotografa=foto
_ef=_c3.efeitos
def efeitos(s,g,arm,n):
    """morte do arqueiro: antes de apoiar o corpo no chao, o arco vai deitando na horizontal para nao virar escora"""
    _ef(s,g,arm,n); B=arm.pose.bones
    if "arco" not in B: return
    B["flecha"].matrix_basis=Matrix.Scale(.001,4); B["corda"].matrix_basis=Matrix(); B["arco"].matrix_basis=Matrix(); t=min(1,max(0,(n-5)/3))
    if t:
        k=EST["T"][24+n]; bpy.context.view_layer.update(); pb=B["arco"]; r0=arm.data.bones["arco"].matrix_local.to_quaternion(); corpo=Quaternion((0,1,0),math.radians(k.get("rola",0)))@Quaternion((1,0,0),math.radians(k.get("pi",0)))
        pb.matrix=Matrix.Translation(pb.matrix.translation)@pb.matrix.to_quaternion().slerp(corpo.inverted()@Quaternion((0,1,0),math.radians(90))@r0,t).to_matrix().to_4x4(); bpy.context.view_layer.update()
_c3.efeitos=efeitos
def pronto(g,T): EST.update(g=g,T=T); return g,T
