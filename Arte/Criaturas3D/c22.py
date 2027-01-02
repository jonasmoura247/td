"""itens dos chefes do Magma (j Forja, z Cinza), do Deserto (d Dunas, h Farao) e da Sombria (k Corsario Fantasma, v Cavaleiro Negro). z e h sao de tecido: so icone ate existir um mago"""
import c15; from c15 import *
from c3 import folhas
from pecas import TOPO
from c14 import _ico
from novo import chamas
import pecas; pecas._c3.fotografa=pecas.foto; pecas._c3.efeitos=pecas.efeitos   # novo troca a foto e desliga a pose das maos
PL=(.50,.95,.34,22,.28)
PAL.update({"obs":("08060c 16101c 281f30 3e3246 5c4e66 94849c",PL),"fogo_ab":("ffd040 fff4a0",A_LUZ),"lava_i":("e04810 ff9020 ffe060 fffbd0",A_LUZ),"cinza":("1c1a22 38343e 5a545e 827a80 aca4a4 d6cec8",A_PANO),"brasa_p":("3c0c0c 701c14 a8341c d85c24 f49040",A_PANO),"carvao":("0e0c10 1e1a1e 322c30 4a4244 685c5a",A_PANO),
 "areia_p":("4a3018 7c5830 a87c44 cca05c e8c480 f8e0a8",A_PANO),"couro_d":("2c1610 54301c 80502c ac7440 d09c5c",(.46,.95,.18,16,.2)),"turq":("0c343c 145c60 2c8c88 5cbcb0 a4e4d4",A_PANO),"escar":("08202c 0c4458 14748c 30acb8 88e0d8",PL),"ouro_d":("3a1c10 7c4814 b87c1c e4b434 fce470 fffcd0",(.40,.95,.42,26,.30)),"lapis_d":("0c1444 183080 2858b8 508ce0 98c8f8",A_PANO),"linho_d":("5c5048 948470 c8bca0 ece4cc ffffff",A_PANO),"atad_d":("4a3828 7c6448 ac9068 d0b88c ecdcb4 fcf4dc",A_PANO),"quit_d":("2c1008 5c2410 983c14 d06c20 f0a848",PL),
 "fant":("081c24 103848 1c5c6c 3c8c94 80c4c0 d0f4e8",A_PANO),"fant_e":("0a1018 142430 203c4a 345866 54808a",A_PANO),"couro_f":("0c1014 1c262c 303e44 4a5c60 708484",(.46,.95,.20,16,.2)),"alma_i":("28c8b8 88f8e0 f0fff8",A_LUZ),"osso_i":("4a3428 947450 d0b080 f4e4bc fffbe8",(.44,.95,.14,14,.16)),
 "negra":("0a0a12 1c1c2a 343a4e 565e7a 8690ac c8d0e4",PL),"rubra":("240814 501024 8c1c34 c83c44 f07860",A_PANO),"abob_i":("5c1c08 9c3c0c d8681c f49838 fcc870",(.48,.95,.16,14,.2)),"garg":("1c1e28 383c4a 5c6272 8a90a0 b8bec8 e0e4e8",A_PEDRA)})
GA=lambda P,N:.07*ruido(P,(20,20,20),5)-.12*(ruido(P,(40,40,40),6)>.58)
def racha(esc=(9,9,9),l=.045,sd=3): return lambda c:np.abs(ruido(c,esc,sd))<l      # veios de lava
V_=lambda *m:[(a,f) for a,f in m]
LUZ_=lambda P,N:.15+.3*N[:,2]
def mx(*a):
    r=a[0]
    for b in a[1:]: r=np.maximum(r,b)
    return r
def fino(s,k=.024): x,y,z=s.b.xyz(); return k*(y>.03)*(x<.20)
def coxa(s,mat,pinta=None,div=(),e=.032): x,y,z=s.b.xyz(); s.pele_m(mat,mx(s.Zp(.52)-z,z-s.Zp(.80),.02-x,y-.05),e,lado_osso("thigh"),pinta or GA,div=div)
def perna_pano(s,mat,fim=.14,larg=.020,bar=.020,pinta=None,div=()): x,y,z=s.b.xyz(); s.pele_m(mat,mx(z-.80-s.g.dz,s.Zp(fim)-z),np.where(z<s.Zp(.26),.008 if fim<.2 else larg,larg+bar*np.exp(-((z-s.Zp(.34))/.10)**2)+.007*np.sin(z*46+x*34+y*12)),None,pinta or (lambda P,N:.10*np.sin(P[:,2]*46+np.abs(P[:,0])*34+P[:,1]*12)+.05*ruido(P,(30,30,30),2)),div=div)
def canela(s,mat,z1=.33,e=.036,barra=None,div=()):
    x,y,z=s.b.xyz(); s.pele_m(mat,mx(s.Zp(.07)-z,z-s.Zp(z1),.02-x,y-.07),e,s.PF,GA,div=div); s.pele_m(mat,mx(z-.085,.02-x,y+.06),e-.002,s.PF,lambda P,N:.10*np.sin(P[:,1]*110))
    if barra: s.pele_m(barra,mx(np.abs(z-s.Zp(z1))-.014,.02-x),e+.010,lado_osso("calf"))
def na_esc(s,R_,cu=.45):
    """base do escudo no osso "escudo", igual a do esc(): devolve volume, coordenadas e o ponto na face"""
    e,h=A_(*s.g.J["lowerarm_l"]),A_(*s.g.J["hand_l"]); n=A_(0.,-1,0); u=A_(1.,0,0); w=np.cross(n,u); c=(e+h)/2+A_(.02,0,0)+n*.17; L=R_+.14; v=Vol(c-L,c+L,.0085,False); D=[v.ax[0][:,None,None]-c[0],v.ax[1][None,:,None]-c[1],v.ax[2][None,None,:]-c[2]]; X,Z,Y=D[0],D[2]*w[2],-D[1]*-n[1]*-1
    Y=D[1]; X=X+0*Y+0*Z; r=np.sqrt(X*X+Z*Z); return v,c,X,Z,Y-cu*r*r,r,(lambda a,b,alt=0:c+u*a+w*b+n*alt+A_(0,cu*(a*a+b*b),0))
XZ=lambda P,c:(P[:,0]-c[0],P[:,2]-c[2])
def face(a,b): return np.clip(a,-9,9)
# ================================================================ FORJA (placa, machado)
VEIO=racha((9,9,9),.05)
def jo_elmo(s,C,W):
    n=len(s.pecas); elmo_ferro(s,C,W); T={"placa":"obs","aco":"obs","ferrugem":"lava_i"}; s.pecas[n:]=[(T.get(p[0],p[0]),*p[1:]) for p in s.pecas[n:]]
    for sg in(-1,1): s.tubo([C.p(sg*.145,.0,.110),C.p(sg*.235,-.015,.150),C.p(sg*.275,-.040,.235),C.p(sg*.235,-.070,.315)],[.050,.044,.030,.005],"obs","Head",lambda P,N:.06+.16*np.sin(P[:,2]*120),h=.006); s.tubo([C.p(sg*.255,-.052,.285),C.p(sg*.235,-.070,.318)],[.020,.006],"lava_i","Head",LUZ_,h=.004)
def jo_arm(s):
    cota(s,.50,.70); x,y,z=s.b.xyz(); Z=z-s.g.dz; s.pele_m("obs",mx(.86-Z,Z-1.32+.09*np.exp(-(x/.08)**2)*(y<0),x-s.X(.262)),.036+.010*np.exp(-(x/.018)**2)*(y<0)-fino(s),None,GA,div=V_(("lava_i",VEIO)))
    s.ombreira("obs","ferrugem",(-1,1),(.150,.165,.135),(0,1.2,1.3,0,0),"obs",None,pinta=GA,tamE=.09); c=s.frente(0,1.17+s.g.dz,.050); s.bola(c,(.066,.030,.066),"ferrugem","spine_03",h=.006); s.bola(c+A_(0,-.018,0),(.046,.026,.046),"lava_i","spine_03",LUZ_,h=.005)
    s.bracad(.600,.845,"obs","ferrugem",e=.024); s.saiote("carvao",.800,lambda f:.20,11,.12,.030,.030,barra=("brasa_p",.16)); s.cinto(.850,"couro",.046,"ferrugem","ferrugem",.046,1.2)
def jo_calca(s): perna_pano(s,"carvao",bar=.006); coxa(s,"obs",div=V_(("lava_i",VEIO))); joelho(s,"ferrugem")
def jo_bota(s):
    x,y,z=s.b.xyz(); s.botas(.30,"carvao",None,True,.022,.003); canela(s,"obs",.33,.038,"ferrugem",V_(("lava_i",racha((13,13,13),.07)))); s.pele_m("lava_i",mx(np.abs(z-.030)-.012,.02-x),.044,s.PF,LUZ_)
def jo_arma(s):
    """martelo de pedra negra com veios de lava"""
    H,o=s.H(); s.cabo([(0,-.66,0),(.006,-.2,0),(0,.30,0)],[.024,.023,.026]); v=Vol(H+A_(-.27,-.92,-.20),H+A_(.27,-.50,.20),.0075,False); v.caixa(H+A_(0,-.71,0),(.200,.105,.105),.03); s.vol("obs",v,o,GA,div=V_(("lava_i",racha((8,8,8),.07,5))))
    for a in(-.205,.205): v=Vol(H+A_(a-.06,-.86,-.16),H+A_(a+.06,-.56,.16),.0065,False); v.caixa(H+A_(a,-.71,0),(.030,.124,.124),.012); s.vol("aco",v,o,GA,div=V_(("lava_i",lambda P,a=a:(np.abs(P[:,0]-H[0])>.222)&(np.hypot(P[:,1]-H[1]+.71,P[:,2]-H[2])<.062))))
    v=Vol(H+A_(-.08,-.86,-.16),H+A_(.08,-.56,.16),.0065,False); v.caixa(H+A_(0,-.71,0),(.034,.116,.116),.008); s.vol("ferrugem",v,o,GA); s.espinho(H+A_(0,-.80,0),(0,-1,0),.13,.036,"obs",o); s.tubo([H+A_(0,-.02,0),H+A_(0,.20,0)],[.030,.031],"couro",o,lambda P,N:.2*np.sin(P[:,1]*160),h=.005); s.bola(H+A_(0,.32,0),.036,"ferrugem",o,h=.006)
def jo_esc(s):
    """casco da tartaruga: placas altas separadas por lava"""
    R_=.25; v,c,X,Z,Y,r,pon=na_esc(s,R_); t=np.arctan2(Z,X); cen=[(0,0)]+[(.150*math.cos(a),.150*math.sin(a)) for a in np.arange(6)*math.pi/3+.52]; D=np.stack([np.hypot(X-a,Z-b) for a,b in cen]); D.sort(0); sul=(D[1]-D[0]); alto=.060*np.clip(1-(r/R_)**2,0,1)+.022*np.clip(sul/.05,0,1)
    def fenda_(P):
        a,b=XZ(P,c); d=np.sort(np.stack([np.hypot(a-p,b-q_) for p,q_ in cen]),0); return (d[1]-d[0]<.026)&(np.hypot(a,b)<R_-.03)
    s.vol("rocha2",v.copia(mx(r-R_+.006,Y-.02,-Y-.018-alto).astype(np.float32)),"escudo",lambda P,N:.12*ruido(P,(22,22,22),4),div=V_(("lava_i",fenda_))); s.vol("obs",v.copia(mx(np.abs(r-R_+.006)-.026,np.abs(Y)-.030).astype(np.float32)),"escudo",GA); [s.espinho(pon(math.cos(a)*R_,math.sin(a)*R_,.0),(math.cos(a),-.35,math.sin(a)),.055,.026,"obs","escudo") for a in np.arange(8)*math.pi/4+.39]
# ================================================================ CINZA (tecido, magia): so icone
def ci_elmo(s,C,W):
    X_,Y_,Zc=C.xyz(); k=C.K; s.vol("vazio",C.v.copia(C.v.f-.004*k),"Head"); cz=C.v.copia(mx(C.v.f-(.034+.008*np.sin(Zc*30))*k,-(.080+Y_+.12*np.clip(np.abs(Zc)-.05,0,1)+.16*np.clip(X_*0+np.abs(X_)-.075,0,1))*k)); s.vol("cinza",cz,"Head",lambda P,N:.12*np.sin(C.l(P)[:,2]*46+np.abs(C.l(P)[:,0])*30),div=V_(("brasa_p",lambda q_:(lambda l:l[:,1]<-.052-.12*np.clip(np.abs(l[:,2])-.05,0,1)-.16*np.clip(np.abs(l[:,0])-.075,0,1))(C.l(q_)))))
    s.tubo([C.p(0,.05,.150),C.p(0,.13,.225),C.p(0,.24,.215)],[.100,.066,.008],"cinza","Head"); [s.bola(C.p(sg*.046,-.150,.012),(.024,.016,.016),"lava_i","Head",LUZ_,(0,-20*sg,0),.004) for sg in(-1,1)]; [s.tubo([C.p(sg*.095,-.050,.135),C.p(sg*.165,-.070,.200),C.p(sg*.150,-.110,.280)],[.040,.030,.005],"obs","Head",h=.005) for sg in(-1,1)]
def manto_(s,mat,bar,comp=.62,manga=.80,frente=None):
    tunica(s,mat,.80,manga-.02,.024,1.345); x,y,z=s.b.xyz(); s.pele_m(mat,mx(s.X(.56)-x,x-s.X(manga)),.040+.05*np.clip((x-s.X(.56))/.2,0,1),lado_osso("lowerarm"),lambda P,N:.12*np.sin(P[:,0]*70)); s.pele_m(bar,np.abs(x-s.X(manga-.010))-.016,.100,lado_osso("lowerarm")); s.saiote(mat,.825,lambda f:comp,15,.08,.060,.030,barra=(bar,.10)); frente and s.saiote(frente,.825,lambda f:comp-.04,1,.04,.045,.050,arco=(13,13),NA=30,barra=(bar,.06))
def gola_(s,mat,bar,z0=1.20,e=.048): x,y,z=s.b.xyz(); Z=z-s.g.dz; a=np.arctan2(y,s.b.ax[0][:,None,None]); q_=z0-Z+.05*np.cos(a*3)*.5; s.pele_m(mat,mx(q_,Z-1.44,x-s.X(.36)),e+.006*np.sin(Z*50),lambda P:MANTO(P,s)); s.pele_m(bar,mx(np.abs(q_+.005)-.014,x-s.X(.36)),e+.008,lambda P:MANTO(P,s))
def ci_arm(s): manto_(s,"cinza","brasa_p",frente="carvao"); gola_(s,"carvao","brasa_p"); s.cinto(.835,"brasa_p",.040,"ouro",None,.044,1.1); c=s.frente(0,1.20+s.g.dz,.062); s.bola(c,(.044,.024,.044),"ouro","spine_03",h=.005); s.bola(c+A_(0,-.02,0),(.026,.014,.026),"lava_i","spine_03",LUZ_,h=.004)
def ci_calca(s): dz=s.g.dz; perna_pano(s,"cinza",.17,.018,.016,div=V_(("lava_i",lambda c:np.abs(c[:,2]-s.Zp(.255)-.030*ruido(c,(18,18,18),4))<.010),("carvao",lambda c:c[:,2]<s.Zp(.255)+.030*ruido(c,(18,18,18),4)),("carvao",lambda c:ruido(c,(11,11,11),8)>.52)))
def sandalia(s,mat,bar,sola,brilho=None):
    """sola e tiras ocas: o pe aparece entre elas"""
    x,y,z=s.b.xyz(); oco=-.014-s.b.f; P2=lambda P,N:-.05+0*P[:,0]; s.pele_m("couro_d",mx(z-s.Zp(.285),.02-x),-.004,s.PF,lambda P,N:-.1+0*P[:,0]); s.pele_m(sola,mx(z-.030,.02-x),.026,s.PF,P2)
    xf=s.g.J["foot_l"].x; AN=np.arctan2(y-.02,x-xf); T_=lambda m,*a:s.pele_m(m,mx(.02-x,.015-z,oco,*a),.022,s.PF)
    T_(mat,np.abs(y+.135)-.024,z-.16); T_(mat,np.abs(y+.045)-.016,z-.16); T_(mat,np.abs(x-xf)-.014,y+.02,z-.16)
    for zz,m,l in((.150,mat,.015),(.275,bar,.016)): s.pele_m(m,mx(np.abs(z-s.Zp(zz)-.014*np.sin(AN*2))-l,.02-x,oco),.026,lado_osso("calf"))
    for sg in(-1,1): q_=s.perna(.090,-math.pi/2,.040)[0]; s.bola(q_*A_(sg,1,1),(.032,.018,.032),brilho or bar,lado_osso("foot"),LUZ_ if brilho else None,h=.004)
def ci_bota(s): sandalia(s,"carvao","brasa_p","obs",brilho="lava_i")
def livro(s,capa,bar,selo,brilho):
    """livro aberto para a frente, no osso do escudo"""
    v,c,X,Z,Y,r,pon=na_esc(s,.24,0.); dob=.05*np.abs(X)/.2; s.vol(capa,v.copia(mx(np.abs(X)-.150,np.abs(Z)-.195,np.abs(Y)-.052).astype(np.float32)),"escudo",lambda P,N:.10*ruido(P,(30,30,30),3)); s.vol("linho_d",v.copia(mx(np.abs(X+0)-.158,np.abs(Z)-.178,np.abs(Y)-.036).astype(np.float32)),"escudo",lambda P,N:.22*np.sin(P[:,1]*420))
    for a in(-1,1):
        for b in(-1,1): s.vol(bar,v.copia(mx(.060-(np.abs(X-a*.155)*-1+.060)*0-9*0+np.abs(X-a*.150)+np.abs(Z-b*.195)-.125,np.abs(X)-.156,np.abs(Z)-.201,np.abs(Y)-.058).astype(np.float32)),"escudo")
    s.vol(bar,v.copia(mx(np.abs(X+.120)-.012,np.abs(Z)-.200,np.abs(Y)-.060).astype(np.float32)),"escudo"); selo(s,c+A_(0,-.056,0),brilho)
def _chama(s,c,m): folhas(s,[(c+A_(a,0,-.075),(d,0,1),(0,-1,0),l,w,0,None) for a,d,l,w in((0,0,.19,.062),(-.035,-.35,.12,.040),(.035,.35,.12,.040))],m,"escudo"); s.bola(c+A_(0,0,-.055),(.052,.016,.045),m,"escudo",LUZ_,h=.005)
def ci_esc(s): livro(s,"brasa_p","ouro",_chama,"lava_i")
def ci_arma(s):
    H,o=s.H(); s.cabo([(.008,-.52,0),(-.012,-.25,0),(.008,.1,0),(-.004,.64,0)],[.025,.022,.021,.019],"carvao"); [s.tubo([H+A_(0,-.48,0),H+A_(math.cos(a)*.09,-.58,math.sin(a)*.09),H+A_(math.cos(a)*.115,-.70,math.sin(a)*.115),H+A_(math.cos(a)*.060,-.82,math.sin(a)*.060)],[.026,.024,.020,.005],"obs",o,h=.0055) for a in(0,2.09,4.19)]; s.bola(H+A_(0,-.69,0),.070,"lava_i",o,LUZ_,h=.006); chamas(s,[(H+A_(0,-.72,0),(0,-1,.05),.24,.060)],o,5,"fogo",2); [s.bola(H+A_(0,y,0),(.034,.014,.034),"ouro",o,h=.005) for y in(-.47,.64)]
# ================================================================ DUNAS (couro, arma de fogo)
def du_elmo(s,C,W):
    """turbante de faixas cruzadas, com joia e ponta de pano caindo"""
    X_,Y_,Zc=C.xyz(); k=C.K; c=C.v.copia(np.full_like(C.v.f,.25)); c.elip(C.p(0,.022,.088),[q_*k for q_ in(.172,.186,.128)],.01); f=c.f+.010*k*np.sin(Zc*78+np.abs(X_)*46*np.sign(-Y_)); s.vol("areia_p",C.v.copia(mx(f,(.030-Zc-.10*np.clip(Y_,-.2,.2))*k).astype(np.float32)),"Head",lambda P,N:(lambda l:.20*np.sin(l[:,2]*78+np.abs(l[:,0])*46*np.sign(-l[:,1])))(C.l(P)),div=V_(("turq",lambda P:(lambda l:np.sin(l[:,2]*39+np.abs(l[:,0])*23*np.sign(-l[:,1])+1.)>.86)(C.l(P)))))
    s.bola(C.p(0,-.160,.105),(.034,.018,.040),"ouro","Head",h=.005); s.bola(C.p(0,-.176,.105),(.020,.012,.026),"turq","Head",lambda P,N:.2,h=.004); folhas(s,[(C.p(0,-.150,.125),(.12,.25,1),(0,-1,0),.25,.060,.05,None)],"turq","Head",pena=True)
    s.tubo([C.p(.10,.150,.060),C.p(.135,.200,-.05),C.p(.120,.215,-.13),C.p(.135,.235,-.19)],[.040,.046,.040,.012],"areia_p",W,lambda P,N:.16*np.sin(P[:,0]*120))
def du_arm(s):
    dz=s.g.dz; tunica(s,"linho_d",.80,.60,.016,1.34); colete(s,"couro_d",.80,1.30,.060,.032,.27,None); s.bracad(.640,.845,"couro_d","ouro",e=.022); s.correia(False,"bota_p",.042,"ouro",e=.050)
    for i in range(7): z_=.985+.042*i; c=s.frente((z_-1.105)*1.02,z_+dz,.066); W="spine_02" if z_<1.1 else "spine_03"; s.tubo([c+A_(0,0,-.026),c+A_(0,0,.020)],[.015,.015],"ouro",W,h=.0045); s.bola(c+A_(0,0,.026),(.013,.013,.013),"ferrugem",W,h=.004)
    s.saiote("turq",.828,lambda f:.20+.05*abs(f),13,.10,.040,.036,barra=("ouro",.10)); s.cinto(.850,"couro_d",.046,"ouro","ouro",.050,1.25)
def du_calca(s): perna_pano(s,"areia_p",.14,.024,.046); x,y,z=s.b.xyz(); s.pele_m("turq",mx(np.abs(z-s.Zp(.265))-.016,.02-x),.030,lado_osso("calf"))
def du_bota(s):
    x,y,z=s.b.xyz(); s.botas(.25,"couro_d",None,True,.028,.004); s.pele_m("quit_d",mx(np.abs(z-s.Zp(.250))-.022,.02-x),.046,lado_osso("calf")); [s.pele_m("quit_d",mx(np.abs(z-s.Zp(zz))-.022,.02-x,y-.02),.036,s.PF,lambda P,N:.1) for zz in(.13,.19)]
    for sg,L_ in((1,"_l"),(-1,"_r")):
        f=A_(*s.g.J["foot"+L_]); p=[A_(f[0],b,c) for b,c in((.085,.055),(.150,.075),(.185,.130),(.165,.190),(.115,.215))]; [s.bola(a,(r,r*.9,r),"quit_d","foot"+L_,h=.005,sombra=True) for a,r in zip(p,(.032,.030,.027,.024,.022))]; s.espinho(p[-1],(0,-1,-.15),.075,.018,"obs","foot"+L_)
        for k in(-1,1): s.tubo([(f[0]+k*.045,-.150,.060),(f[0]+k*.070,-.215,.070),(f[0]+k*.022,-.262,.066)],[.018,.022,.004],"quit_d","ball"+L_,h=.005)
def pistola(s):
    """pistola longa de pederneira: coronha curva, cano de bronze e boca larga"""
    H,o=s.H(); T=lambda P_,R_,m,**k:s.tubo([H+A_(*p) for p in P_],R_,m,o,**k); veio=lambda P,N:.14*ruido(P,(60,8,60),1)
    T(((0,-.50,.006),(0,-.30,.0),(0,-.10,-.004),(0,.02,-.014),(0,.10,-.070),(0,.13,-.150)),[.026,.040,.048,.050,.046,.054],"couro_d",pinta=veio); s.bola(H+A_(0,.138,-.176),(.060,.056,.034),"ouro",o,h=.005); T(((0,-.02,.050),(0,-.30,.050),(0,-.56,.050)),[.044,.040,.037],"obs",pinta=lambda P,N:.12); T(((0,-.56,.050),(0,-.60,.050),(0,-.635,.050)),[.042,.048,.060],"ferrugem"); s.bola(H+A_(0,-.640,.050),(.046,.010,.046),"escuro",o,h=.004)
    [T(((0,y-.012,.046),(0,y+.012,.046)),[.056,.056],"ouro") for y in(-.20,)]; s.bola(H+A_(.040,-.03,.050),(.022,.050,.026),"ouro",o,h=.005); s.tubo([H+A_(.045,.01,.07),H+A_(.045,.035,.115),H+A_(.045,-.005,.135)],[.014,.013,.008],"aco",o,h=.0045); T(((0,-.05,-.040),(0,-.01,-.085),(0,.04,-.060)),[.010]*3,"ouro"); s.bola(H+A_(0,.02,.055),(.026,.018,.020),"turq",o,h=.004)
def esc_escar(s):
    """broquel: escaravelho de esmalte azul segurando o sol"""
    R_=.21; v,c,X,Z,Y,r,pon=na_esc(s,R_); O="escudo"; s.vol("couro_d",v.copia(mx(r-R_,np.abs(Y)-.016).astype(np.float32)),O,lambda P,N:.14*np.cos(np.arctan2(P[:,2]-c[2],P[:,0]-c[0])*16)); s.vol("ouro_d",v.copia(mx(np.abs(r-R_+.012)-.024,np.abs(Y)-.030).astype(np.float32)),O)
    sep=lambda P:(lambda a,b:(np.abs(a)<.008)&(b<.045)|(np.abs(b-.045+.3*a*a)<.009))(*XZ(P,c)); s.bola(pon(0,-.022,.030),(.092,.050,.105),"escar",O,lambda P,N:.10*np.sin(np.abs(P[:,0]-c[0])*130),h=.006,sombra=True,div=V_(("ouro_d",sep))); s.bola(pon(0,.085,.036),(.048,.036,.032),"escar",O,h=.005); s.bola(pon(0,.145,.022),(.036,.026,.036),"lava_i",O,LUZ_,h=.005)
    for sg in(-1,1): [s.tubo([pon(sg*a[0],a[1],.030),pon(sg*b[0],b[1],.036),pon(sg*d[0],d[1],.024)],[.014,.013,.007],"ouro_d",O,h=.0045) for a,b,d in(((.06,.05),(.120,.085),(.060,.150)),((.08,-.01),(.145,.005),(.160,.050)),((.07,-.07),(.125,-.090),(.135,-.135)))]
# ================================================================ FARAO (tecido, magia): so icone
def fa_elmo(s,C,W):
    X_,Y_,Z_=C.xyz(); lst=lambda c:np.sin(C.l(c)[:,2]*105+np.abs(C.l(c)[:,0])*30)>.15; s.vol("ouro_d",C.v.copia(mx(C.v.f-(.034+.05*np.clip(np.abs(X_)-.09,0,1))*C.K,-(.070+Y_-.9*np.clip(Z_-.075,0,1))*C.K)),"Head",None,div=[("lapis_d",lst)])
    for sg in(-1,1): w=Vol(C.p(sg*.16-.12,-.18,-.38),C.p(sg*.16+.12,.16,.14),.0075,False); w.linha([C.p(sg*.135,-.02,.08),C.p(sg*.175,-.03,-.06),C.p(sg*.165,-.075,-.18),C.p(sg*.125,-.115,-.28)],[q_*C.K for q_ in(.060,.066,.056,.044)],.02); s.vol("ouro_d",w,"Head",None,div=[("lapis_d",lst)])
    s.vol("ouro_d",C.v.copia(mx(C.v.f-.046*C.K,(np.abs(Z_-.085)-.016)*C.K,(Y_-.02)*C.K)),"Head"); s.tubo([C.p(0,-.165,.100),C.p(0,-.215,.140),C.p(0,-.190,.205),C.p(0,-.225,.250)],[.022,.032,.036,.010],"ouro_d","Head"); s.bola(C.p(0,-.218,.195),(.018,.010,.018),"lava_i","Head",LUZ_,h=.004)
def fa_arm(s):
    BD=lambda P,N:.24*(np.abs(((P[:,2]*15+.10*np.sin(P[:,0]*20)+P[:,0]*3)%1)-.5)*2-.62); x,y,z=s.b.xyz(); Z=z-s.g.dz; s.pele_m("atad_d",mx(.80-Z,TOPO(x,Z,1.345),x-s.X(.84)),.016+.006*np.abs(((Z*15+x*3)%1)*2-1),None,BD); R_=np.hypot(x*.9,Z-1.46); m=mx(1.20-Z,Z-1.45,x-s.X(.33)); s.pele_m("ouro_d",m,.044,lambda P:MANTO(P,s)); s.pele_m("lapis_d",mx(np.abs((R_*17)%1-.5)*.058-.014,m+.012),.052,lambda P:MANTO(P,s))
    s.pele_m("ouro_d",mx(s.X(.40)-x,x-s.X(.45)),.030,lado_osso("upperarm")); s.bracad(.70,.84,"ouro_d","lapis_d",e=.026); s.saiote("atad_d",.815,lambda f:.17+.02*np.cos(f*7),13,.10,.030,.030,barra=("ouro_d",.08)); s.cinto(.835,"ouro_d",.044,"lapis_d","ouro_d",.046,1.3); [s.tubo([s.frente(a,.80+s.g.dz,.05),s.frente(a,.80+s.g.dz,.05)+A_(a*.3,-.02,-.12),s.frente(a,.80+s.g.dz,.05)+A_(a*.5,-.01,-.24)],[.030,.036,.012],"lapis_d","pelvis") for a in(-.06,.07)]
def fa_calca(s): s.saiote("linho_d",.830,lambda f:.40+.02*np.cos(f*6),19,.02,.050,.030,barra=("ouro_d",.07)); s.saiote("lapis_d",.838,lambda f:.46*(1-abs(f)*.12),1,.02,.045,.056,arco=(14,14),NA=30,barra=("ouro_d",.06)); s.cinto(.850,"ouro_d",.040,"lapis_d","lapis_d",.046,1.2)
def fa_bota(s): sandalia(s,"ouro_d","lapis_d","ouro_d",brilho="lapis_d")
def _olho(s,c,m): [s.tubo([c+A_(*p) for p in L_],R_,"ouro_d","escudo",h=.0045) for L_,R_ in((((-.085,0,.0),(-.03,0,.040),(.035,0,.036),(.085,0,-.004)),[.006,.012,.012,.007]),(((-.085,0,.0),(-.02,0,-.030),(.040,0,-.026),(.085,0,-.004)),[.006,.010,.010,.006]),(((-.010,0,-.030),(-.020,0,-.085)),[.010,.006]),(((.02,0,-.030),(.050,0,-.080),(.085,0,-.070)),[.009,.009,.005]),(((-.080,0,.050),(.0,0,.080),(.085,0,.050)),[.006,.011,.006]))]; s.bola(c+A_(.0,0,.004),(.026,.014,.026),m,"escudo",LUZ_,h=.004)
def fa_esc(s): livro(s,"lapis_d","ouro_d",_olho,"alma_i")
def fa_arma(s):
    H,o=s.H(); s.cabo([(0,-.66,0),(0,-.2,0),(0,.62,0)],[.021,.020,.019],"ouro_d"); c=H+A_(0,-.83,0); s.tubo([c+A_(math.sin(a)*.115,-math.cos(a)*.115,0) for a in np.linspace(-2.8,2.8,16)],[.022]*16,"ouro_d",o); s.bola(c,(.066,.066,.050),"lava_i",o,LUZ_,h=.006); [s.espinho(c+A_(math.cos(a)*.125,math.sin(a)*.125,0),(math.cos(a),math.sin(a),0),.085,.024,"ouro_d",o) for a in np.arange(8)*math.pi/4+.39]; [s.lamina([(k*.05,-.60),(k*.16,-.58),(k*.25,-.66),(k*.14,-.68),(k*.05,-.68)],(1,2),"lapis_d",esp=.016) for k in(-1,1)]; [s.bola(H+A_(0,y,0),(.032,.018,.032),"lapis_d",o,h=.005) for y in(-.56,-.14,.20,.62)]
# ================================================================ CORSARIO FANTASMA (couro, espada)
def co_elmo(s,C,W):
    """bandana rasgada, com caveira na testa e tiras compridas que brilham na ponta"""
    X_,Y_,Z_=C.xyz(); s.vol("fant",C.v.copia(mx(C.v.f-.022-.006*np.sin(Z_*70+Y_*40),(.056-.06*np.clip(Y_,-.2,.2)-.016*np.sin(np.arctan2(Y_,X_)*9)-Z_)*C.K).astype(np.float32)),"Head",lambda P,N:.10*np.sin(P[:,2]*110+P[:,1]*60),div=V_(("fant_e",lambda c:(lambda l:np.abs(l[:,2]-.084)<.014)(C.l(c)))))
    c=C.p(0,-.172,.120); s.bola(c,(.058,.028,.052),"osso_i","Head",h=.004,sombra=True); s.bola(c+A_(0,-.006,-.050),(.034,.022,.022),"osso_i","Head",h=.004); [s.bola(c+A_(sg*.023,-.026,.0),(.016,.009,.017),"vazio","Head",h=.003) for sg in(-1,1)]; s.bola(C.p(0,.180,.075),(.034,.032,.030),"fant","Head")
    for a,l,m in((.06,.34,"fant"),(-.05,.42,"fant_e"),(.0,.28,"fant")): p=[C.p(a*.2,.185,.07),C.p(a,.26,.0),C.p(a*1.4,.30,-.12),C.p(a*1.1,.33,-l)]; s.tubo(p,[.020,.032,.028,.006],m,W,lambda P,N:.14*np.sin(P[:,0]*200)); s.tubo([p[2]*.3+p[3]*.7,p[3]],[.016,.005],"alma_i",W,LUZ_,h=.004)
def co_arm(s):
    tunica(s,"fant_e",.80,.60,.016,1.34); colete(s,"fant",.80,1.32,.060,.036,.27,None); x,y,z=s.b.xyz(); s.pele_m("fant",mx(s.X(.24)-x,x-s.X(.60)),.030,None,lambda P,N:.12*np.sin(P[:,0]*60)); s.bracad(.600,.830,"fant","prata_i",e=.046); s.saiote("fant",.830,lambda f:.60+.05*np.sin(f*9),15,.45,.10,.036,arco=(322,-38),NR=34,seg=.55,div=V_(("alma_i",lambda u,v:u>.955)))
    gola_(s,"fant_e","fant_e",1.27,.044); [s.bola(s.frente(sg*.085,zz+s.g.dz,.044),(.014,.008,.014),"prata_i","spine_02" if zz<1.08 else "spine_03",h=.004) for zz in(.92,1.02,1.12) for sg in(-1,1)]; s.cinto(.850,"couro_f",.046,None,"prata_i",.046,1.2); c=s.frente(0,.850+s.g.dz,.055); s.bola(c,(.046,.024,.042),"osso_i","pelvis",h=.004,sombra=True); [s.bola(c+A_(sg*.018,-.022,.004),(.013,.008,.013),"alma_i","pelvis",LUZ_,h=.003) for sg in(-1,1)]
PAL["prata_i"]=("20242c 4c5468 8c98b0 c8d4e4 ffffff",PL)
def co_calca(s): perna_pano(s,"fant_e",.14,.020,.016,div=V_(("alma_i",lambda c:np.abs(c[:,2]-s.Zp(.27)-.05*ruido(c,(12,12,12),4))<.008),("fant",lambda c:c[:,2]<s.Zp(.27)+.05*ruido(c,(12,12,12),4))))
def co_bota(s):
    x,y,z=s.b.xyz(); s.botas(.24,"couro_f",None,False,.026,.003); s.faixas("perna",.10,.22,"fant",.030,30); s.pele_m("couro_f",mx(np.abs(z-s.Zp(.240))-.032,.02-x),.048,lado_osso("calf")); [s.bola(s.perna(s.Zp(.16),-math.pi/2,.044)[0]*A_(sg,1,1),(.024,.014,.026),"prata_i",lado_osso("calf"),h=.004) for sg in(-1,1)]
def co_arma(s):
    """sabre serrilhado com alma presa no gume"""
    H,o=s.H(); s.cabo([(0,-.12,0),(0,.13,0)],[.021,.022],"couro_f"); s.lamina([(-.046,-.13),(-.066,-.34),(-.050,-.38),(-.090,-.56),(-.072,-.60),(-.140,-.78),(-.118,-.81),(-.235,-1.02),(-.090,-.93),(.018,-.74),(.058,-.50),(.050,-.13)],(7,8,9,10),"prata_i",esp=.024,div=V_(("alma_i",lambda P:(lambda a,b:np.abs(a+.004+.16*np.clip(-b-.35,0,1)**1.5*1.3-.01)<.011)(P[:,0]-H[0],P[:,1]-H[1]))))
    v=Vol(H+A_(-.16,-.22,-.13),H+A_(.16,.20,.13),.0065,False); v.linha([H+A_(-.100,-.155,0),H+A_(0,-.120,0),H+A_(.085,-.125,0),H+A_(.118,-.03,0),H+A_(.085,.09,0),H+A_(.010,.135,0)],[.014,.030,.022,.019,.016,.013],.008); s.vol("osso_i",v,o); s.bola(H+A_(0,-.150,0),(.050,.046,.040),"osso_i",o,h=.005); [s.bola(H+A_(sg*.020,-.160,k*.036),(.013,.015,.010),"alma_i",o,LUZ_,h=.003) for sg in(-1,1) for k in(-1,1)]; s.bola(H+A_(0,.158,0),(.030,.028,.030),"osso_i",o,h=.005)
def co_esc(s):
    """broquel de ossos: costelas em roda e cranio no meio"""
    R_=.21; v,c,X,Z,Y,r,pon=na_esc(s,R_); O="escudo"; OS=lambda P,N:.10*ruido(P,(24,24,24),1)-.16*(ruido(P,(34,34,34),7)>.62); s.vol("couro_f",v.copia(mx(r-R_+.006,np.abs(Y)-.014).astype(np.float32)),O,lambda P,N:.12*ruido(P,(20,20,20),2))
    for a in np.arange(12)*math.pi/6: s.tubo([pon(math.cos(a)*q_,math.sin(a)*q_,h_) for q_,h_ in((.10,.016),(.15,.020),(.205,.014))],[.013,.013,.022],"osso_i",O,OS,h=.005)
    s.tubo([pon(math.cos(a)*(R_-.004),math.sin(a)*(R_-.004),.006) for a in np.linspace(0,2*math.pi,25)],[.019]*25,"osso_i",O,lambda P,N:.18*np.sin(np.arctan2(P[:,2]-c[2],P[:,0]-c[0])*20),sub=3); k=pon(0,.026,.040); s.bola(k,(.108,.062,.098),"osso_i",O,OS,h=.005,sombra=True); s.bola(k+A_(0,-.008,-.090),(.064,.048,.042),"osso_i",O,OS,h=.005); [(s.bola(k+A_(sg*.042,-.048,-.004),(.031,.022,.032),"vazio",O,h=.004),s.bola(k+A_(sg*.042,-.066,-.004),(.014,.010,.014),"alma_i",O,LUZ_,h=.003)) for sg in(-1,1)]; s.bola(k+A_(0,-.056,-.046),(.012,.012,.018),"vazio",O,h=.003)
# ================================================================ CAVALEIRO NEGRO (placa, espada)
def cn_elmo(s,C,W):
    """abobora inteira na cabeca: gomos, cara recortada com fogo dentro e coroa de ferro"""
    k=C.K; X_,Y_,Z_=C.xyz(); an=np.arctan2(Y_+.008,X_); f=(np.sqrt((X_/1.06)**2+((Y_+.008)/1.12)**2+((Z_-.040)/.94)**2)-.198-.013*np.abs(np.cos(an*4.5))+.04*np.exp(-(np.hypot(X_,Y_+.008)/.05)**2)*(Z_>.1))*k
    def cara(P,g=0): q=C.l(P); a=np.abs(q[:,0]); b=q[:,2]-.040; return (q[:,1]<-.05)&(((np.abs(a-.082)<.050+g-.60*np.abs(b-.044+.25*(a-.082)))&(b>.006-g))|((np.abs(b+.052-3.2*q[:,0]**2)<.022+g+.011*np.sign(np.sin(q[:,0]*105)))&(a<.130+g))|((a<.016+g)&(np.abs(b+.004)<.012+g*.5)))
    s.vol("abob_i",C.v.copia(f.astype(np.float32)),"Head",lambda P,N:(lambda q:.16*np.abs(np.cos(np.arctan2(q[:,1]+.008,q[:,0])*4.5))-.09)(C.l(P)),div=[("fogo_ab",cara),("vazio",lambda P:cara(P,.013))]); s.tubo([C.p(0,0,.195),C.p(.01,.01,.255),C.p(.055,.02,.290)],[.040,.030,.026],"musgo","Head",h=.005); folhas(s,[(C.p(.01,-.01,.225),(-1,-.5,.15),(0,0,1),.12,.045,.02,None)],"folha","Head")
    s.vol("negra",C.v.copia(mx(f-.014*k,(np.abs(Z_-.168)-.014)*k).astype(np.float32)),"Head",GA); [s.espinho(C.p(math.sin(a)*.150,-.008-math.cos(a)*.155,.178),(math.sin(a)*.35,-math.cos(a)*.35,1),.065,.026,"negra","Head") for a in np.arange(8)*math.pi/4+.39]
def cn_arm(s):
    cota(s,.50,.70); x,y,z=s.b.xyz(); Z=z-s.g.dz; s.pele_m("negra",mx(.86-Z,Z-1.33+.09*np.exp(-(x/.08)**2)*(y<0),x-s.X(.262)),.036+.014*np.exp(-(x/.024)**2)*(y<0)-fino(s),None,GA); s.pele_m("ouro",mx(np.abs(Z-1.315+.09*np.exp(-(x/.08)**2)*(y<0))-.014,x-s.X(.262)),.046); [s.pele_m("negra",mx(np.abs(Z-z0)-.026,x-s.X(.27)),.040+.4*np.clip(z0+.03-Z,0,.05)-fino(s),None,GA) for z0 in(.945,.885)]
    s.ombreira("negra","ouro",(-1,1),(.155,.170,.140),(0,1.3,1.5,0,0),"negra",None,pinta=GA,tamE=.10); s.bracad(.600,.845,"negra","ouro",e=.024); s.saiote("rubra",.805,lambda f:.34+.05*max(0,f)**2,11,.38,.045,.028,barra=("ouro",.05)); c=s.frente(0,1.16+s.g.dz,.056); s.bola(c,(.034,.020,.042),"ouro","spine_03",h=.005); s.bola(c+A_(0,-.016,0),(.020,.012,.028),"rubi","spine_03",lambda P,N:.2,h=.004); s.cinto(.845,"couro",.044,"ouro","ouro",.050,1.2)
def cn_calca(s):
    """calca de ossos: placas de osso por cima do pano escuro"""
    OS=lambda P,N:.10*ruido(P,(24,24,24),1)-.16*(ruido(P,(34,34,34),7)>.62); perna_pano(s,"carvao",bar=.004)
    for sg,L_ in((1,"_l"),(-1,"_r")):
        for a in(-2.25,-1.57,-.89): p=[s.perna(s.Zp(zz),a,e)[0]*A_(sg,1,1) for zz,e in((.74,.030),(.63,.034),(.52,.028))]; s.tubo(p,[.030,.019,.028],"osso_i","thigh"+L_,OS,h=.0055)
        q_,n=s.perna(s.Zp(.445),-math.pi/2,.024); s.bola(q_*A_(sg,1,1),(.064,.036,.062),"osso_i","calf"+L_,OS,h=.006,sombra=True); [s.bola(q_*A_(sg,1,1)+A_(k*.024,-.032,.004),(.014,.010,.016),"vazio","calf"+L_,h=.0035) for k in(-1,1)]
    x,y,z=s.b.xyz(); s.pele_m("osso_i",mx(np.abs(z-.795-s.g.dz)-.022,x-s.X(.30)),.030,CINT,OS)
def cn_bota(s):
    s.botas(.30,"carvao",None,True,.022,.003); canela(s,"negra",.36,.038,"ouro"); [s.espinho(s.perna(s.Zp(zz),-math.pi/2,.034)[0]*A_(sg,1,1),(0,-1,.7),.050,.022,"negra",lado_osso("calf")) for zz in(.20,.28) for sg in(-1,1)]; [s.espinho((sg*(s.g.J["foot_l"].x),-.235,.050),(0,-1,.1),.070,.034,"negra",lado_osso("ball")) for sg in(-1,1)]
def cn_arma(s):
    """espadao do Lich: lamina larga negra com runa de alma"""
    hd=s.g.hd; s.g.hd=hd+V((0,-.30,0)); H,o=s.H(); s.cabo([(0,-.14,0),(0,.42,0)],[.024,.024],"couro"); s.bola(H+A_(0,.445,0),.036,"ouro",o,h=.006); s.lamina([(-.070,-.16),(-.078,-.60),(-.100,-.72),(-.062,-.86),(0,-1.12),(.062,-.86),(.100,-.72),(.078,-.60),(.070,-.16)],range(8),"negra",esp=.028,ton=(.26,-.10),div=V_(("alma_i",lambda P:(lambda a,b:(np.abs(a)<.010)&(b<-.24)&(b>-.86)|(np.abs(np.abs(a)+np.abs(b+.44)-.040)<.009)|(np.abs(np.abs(a)+np.abs(b+.66)-.034)<.009))(P[:,0]-H[0],P[:,1]-H[1]))))
    v=Vol(H+A_(-.24,-.28,-.06),H+A_(.24,-.06,.06),.007,False); v.linha([H+A_(-.18,-.235,0),H+A_(-.10,-.165,0),H+A_(0,-.150,0),H+A_(.10,-.165,0),H+A_(.18,-.235,0)],[.008,.022,.032,.022,.008],.01); s.vol("ouro",v,o,GA); s.bola(H+A_(0,-.155,0),(.040,.036,.042),"osso_i",o,h=.005); [s.bola(H+A_(sg*.016,-.160,k*.038),(.011,.012,.009),"alma_i",o,LUZ_,h=.003) for sg in(-1,1) for k in(-1,1)]; s.bola(H+A_(0,.15,0),(.030,.012,.030),"ouro",o,h=.005); s.g.hd=hd
def cn_esc(s):
    """escudo de torre em pedra com a cara da gargula"""
    R_=.27; v,c,X,Z,Y,r,pon=na_esc(s,R_+.06,.30); O="escudo"; PE=lambda P,N:.12*ruido(P,(18,18,18),3)-.14*(ruido(P,(30,30,30),6)>.55); W_=.205*np.clip(1-np.maximum(0,-Z-.05)**1.7*5.2,0,1); d=mx(np.abs(X)-W_,Z-.270-.06*np.abs(X),-Z-.330); s.vol("garg",v.copia(mx(d,np.abs(Y)-.020).astype(np.float32)),O,PE); s.vol("negra",v.copia(mx(np.abs(d+.016)-.018,np.abs(Y)-.032).astype(np.float32)),O,GA)
    k=pon(0,.040,.040); s.bola(k,(.088,.056,.084),"garg",O,PE,h=.006,sombra=True); s.bola(k+A_(0,-.030,-.055),(.058,.044,.040),"garg",O,PE,h=.006,sombra=True); s.tubo([k+A_(-.070,-.045,.030),k+A_(0,-.066,.012),k+A_(.070,-.045,.030)],[.014,.020,.014],"garg",O,h=.005); s.tubo([k+A_(-.044,-.068,-.064),k+A_(0,-.080,-.070),k+A_(.044,-.068,-.064)],[.008,.011,.008],"vazio",O,h=.004)
    for sg in(-1,1): s.bola(k+A_(sg*.036,-.056,.002),(.018,.010,.012),"alma_i",O,LUZ_,h=.0035); s.tubo([k+A_(sg*.055,-.01,.060),k+A_(sg*.110,-.025,.105),k+A_(sg*.120,-.045,.165)],[.026,.021,.004],"garg",O,h=.005); s.espinho(k+A_(sg*.026,-.076,-.066),(0,-.1,-1),.034,.010,"osso_i",O)
    pregos(s,[(pon(a,b,.034),0) for a,b in((-.165,.225),(.165,.225),(-.165,-.02),(.165,-.02),(0,-.255))],.014,O,"ouro")
SETS.update(j=(jo_elmo,jo_arm,jo_calca,jo_bota,jo_arma,jo_esc),z=(ci_elmo,ci_arm,ci_calca,ci_bota,ci_arma,ci_esc),d=(du_elmo,du_arm,du_calca,du_bota,pistola,esc_escar),h=(fa_elmo,fa_arm,fa_calca,fa_bota,fa_arma,fa_esc),k=(co_elmo,co_arm,co_calca,co_bota,co_arma,co_esc),v=(cn_elmo,cn_arm,cn_calca,cn_bota,cn_arma,cn_esc))
def duas_maos(g,T):
    """0-5 parado, 6-13 andando, 14-23 golpe de espadao, 24-33 tiro. As duas maos ficam no mesmo cabo, a esquerda na frente: serve para a espada e para a arma de fogo"""
    dz=g.dz; G_=dict(pg=1,duas=-.32,cr=(1.,.5,-.35),cl=(.9,.2,-.7)); P_=lambda f,y,z,m,**k:q("Idle_Torch_Loop",f,**(G_|dict(md=(-.16,-y,z+dz),mira=m)|k))
    pega=lambda L,bob:[{a:b for a,b in k.items() if a not in("guarda","esc_m","esc_g")}|G_|dict(duas=-.25,md=(-.12,-.25,.90+dz+bob*math.cos(i*1.57)),mira=34,miz=18) for i,k in enumerate(L)]
    D_=dict(duas=-.22); corte=[P_(0,.18,.96,0,miz=30,duas=-.24),P_(4,.24,1.12,-45,miz=6,pi=-3),P_(8,.16,1.38,-95,pi=-7,av=.02),P_(10,.10,1.48,-118,pi=-10,av=.03),P_(11,.10,1.49,-122,pi=-10,av=.05),P_(12,.28,1.32,-50,pi=0,av=.14,**D_),P_(14,.26,1.04,16,pi=10,av=.24,vento=12,**D_),P_(16,.22,.94,34,pi=13,av=.26,vento=8,**D_),P_(20,.20,.92,36,pi=8,av=.16,miz=20,**D_),P_(26,.17,.90,32,miz=40,pi=2,av=.05,**D_)]
    h=1.19; tiro=[P_(0,.24,.95,20,miz=16),P_(4,.26,1.08,4,miz=8),P_(8,.28,h,0,av=.02),P_(12,.29,h+.01,0,av=.03,pi=2),P_(12,.29,h+.01,0,av=.03,pi=2),P_(12,.30,h+.01,0,av=.04,pi=3),P_(14,.25,h+.02,-3,av=.02,pi=-2,orb=1.05,vento=10),P_(16,.16,h+.01,-24,av=-.05,pi=-9,vento=-12),P_(20,.20,h-.04,-14,av=-.03,pi=-5),P_(26,.24,1.0,18,miz=12)]
    parado=[P_(a,.17,.90+.008*math.cos(i*1.05),30,miz=44,duas=-.24) for i,a in enumerate((0,6,13,20,26,33))]
    return parado+pega(T[6:14],.022)+corte+tiro+T[34:]
PES={}; ABRE=14   # graus que cada pe pode abrir para fora
def rumo_do_pe(arm,L):
    B=arm.pose.bones; d=B["ball"+L].matrix.translation-B["foot"+L].matrix.translation; return d,math.degrees(math.atan2(d.x,-d.y))
def alinha_pes(arm,i):
    """parado, andando e batendo, a ponta do pe acompanha a frente do corpo; na queda fica como caiu"""
    if i>=24 and "MAOS" not in os.environ or "DANCA" in os.environ: return
    for L,sg in(("_l",1),("_r",-1)):
        d,a=rumo_do_pe(arm,L)
        if -d.y<.35*d.length: continue   # no ar, de ponta: sem rumo no chao
        alvo=sg*min(PES.get("abre",ABRE),max(0,sg*a)); pb=arm.pose.bones["foot"+L]; M=pb.matrix.copy(); t=M.translation.copy(); pb.matrix=Matrix.Translation(t)@Matrix.Rotation(math.radians(alvo-a),4,"Z")@Matrix.Translation(-t)@M; bpy.context.view_layer.update()
        if "MEDE" in os.environ: print("fim pe",i,L,round(a),"->",round(rumo_do_pe(arm,L)[1]))
import pecas as _pc; _foto0=_pc._c3.fotografa
def _foto_pes(gg,mz,out,nome,*a):
    if "arm" in PES: alinha_pes(PES["arm"],int(nome[1:]))
    return _foto0(gg,mz,out,nome,*a)
_pc._c3.fotografa=_foto_pes
def veste2(cod):
    """MAOS=1 troca tudo pela pose de duas maos (ver duas_maos): toda camada menos escudo e arma de uma mao precisa existir nela"""
    def F():
        from pecas import clarao; import pecas; arma=SETS["d"][4]
        if cod[4]=="d": SETS["d"]=SETS["d"][:4]+((lambda s:(arma(s),clarao(s,"lava_i"))),)+SETS["d"][5:]
        g,T=veste(cod)(); PES["arm"]=g.arm
        if "MAOS" in os.environ: return pecas.pronto(g,duas_maos(g,T))
        return g,T
    return F
for _c in ("nnnnnn","cfcfdc","vjkcdf","cccccc","ffffff","jjjjjj","dddddd","kkkkkk","vvvvvv","onnnnn","vvvvvn","dddddn")+tuple("n"*i+l+"n"*(5-i) for i in range(6) for l in "cfjdkv"): globals()["mer_"+_c]=veste2(_c)
def _ico_arma(arma,ppu,perfil=False):
    """arma sozinha, em diagonal, com a face (ou o perfil, na pistola) virada para a camera"""
    def F():
        import pecas; g,T=_ico(arma,None,ppu)(); g.H=(900,900,.35); a=.5**.5; f=V((a,0,a)); p=V((-a,0,a)); y=-f
        x,z=(y.cross(p),p) if perfil else (-p,(-p).cross(y)); M=Matrix.Rotation(math.radians(-32),3,"X")@Matrix((x,y,z)).transposed(); aj=pecas.ajusta
        def ajusta(arm,k): aj(arm,k); pb=arm.pose.bones["arma"]; pb.matrix=Matrix.Translation(pb.matrix.translation)@(M.to_quaternion()@arm.data.bones["arma"].matrix_local.to_quaternion()).to_matrix().to_4x4(); bpy.context.view_layer.update()
        pecas.ajusta=ajusta; return pecas.pronto(g,T)
    return F
# tamanho de cada icone: cabe em 54 pontos, como os do Natural
PPU=dict(j=(90,40,60,69,52,95),z=(92,39,62,69,45,118),d=(104,41,58,67,67,118),h=(82,41,58,69,43,118),k=(86,38,60,74,53,115),v=(94,41,60,71,45,82))   # bota: o par e juntado depois (junta_ic.py)
for _l,_p in PPU.items():
    for _i in range(6): globals()[f"pec_{_l}{_i}"]=_ico_arma(SETS[_l][4],_p[4],_l=="d") if _i==4 else pec(_l,_i,_p[_i])
def par_reto(f):
    """icone de bota: os dois pes retos, lado a lado"""
    def F(): g,T=f(); PES.update(arm=g.arm,abre=0); return g,T
    return F
pec_c3,pec_f3=pec("c",3,72),pec("f",3,72)
for _l in "cfjzdhkv": globals()[f"pec_{_l}3"]=par_reto(globals()[f"pec_{_l}3"])
