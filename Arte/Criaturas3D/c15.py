"""mercenario com set de 6 lugares (elmo, armadura, calca, bota, arma, escudo). Teste no Pirata"""
import c1; from c1 import *; _b=PAL["cab_b"]
import pecas as K; from pecas import peitoral,ombro_aco,joelho,cota,tricornio,colete,tunica
from c14 import espada_capitao,machado_lenha,elmo_ferro,nada
PAL["cab_b"]=_b
def sem_calca(s): x,y,z=s.b.xyz(); s.pele_m("calca",np.maximum(z-.80-s.g.dz,s.Zp(.47)+.02*np.sin(x*60+y*50)-z),.018+.006*np.sin(z*46+x*34),None,lambda P,N:.10*np.sin(P[:,2]*46+P[:,0]*34)-.08)
# --- Capitao (couro)
def cap_elmo(s,C,W): tricornio(s,C,"bota_p","ouro","casaco")
def cap_arm(s):
    tunica(s,"casaco",.80,.60,.020,1.34); colete(s,"bota_p",.82,1.25,.045,.030,.20,None); s.bracad(.640,.845,"bota_p","ouro",e=.030)
    s.saiote("casaco",.830,lambda f:.60,15,.05,.10,.036,arco=(322,-38),barra=("ouro",.055),NR=34,seg=.55)
    [s.bola(s.frente(sg*.075,zz+s.g.dz,.034),(.013,.008,.013),"ouro","spine_02" if zz<1.08 else "spine_03",h=.004) for zz in(.92,1.02,1.12) for sg in(-1,1)]; s.cinto(.850,"bota_p",.046,"ouro","ouro",.044,1.25)
def cap_calca(s): x,y,z=s.b.xyz(); s.pele_m("calca",np.maximum(z-.80-s.g.dz,s.Zp(.14)-z),np.where(z<s.Zp(.26),.008,.020+.020*np.exp(-((z-s.Zp(.34))/.10)**2)+.007*np.sin(z*46+x*34+y*12)),None,lambda P,N:.10*np.sin(P[:,2]*46+np.abs(P[:,0])*34+P[:,1]*12)+.05*ruido(P,(30,30,30),2))
def cap_bota(s): x,y,z=s.b.xyz(); s.botas(.24,"bota_p",None,True,.030,.005); s.pele_m("bota_p",np.maximum(np.abs(z-s.Zp(.235))-.030,.02-x),.048,lado_osso("calf"))
def esc(s,tipo,R_,n=(0,-1,0)):
    """escudo redondo no osso "escudo": a pose guarda (tresd/corpo3.py, a mesma dos chefes do Gelo) o deixa em pe, na frente e por fora do braco"""
    e,h=A_(*s.g.J["lowerarm_l"]),A_(*s.g.J["hand_l"]); n=nn(n); u=A_(1.,0,0); w=np.cross(n,u); c=(e+h)/2+A_(.02,0,0)+n*.17; L=R_+.12; v=Vol(c-L,c+L,.0085,False); D=[v.ax[0][:,None,None]-c[0],v.ax[1][None,:,None]-c[1],v.ax[2][None,None,:]-c[2]]; pj=lambda a:D[0]*a[0]+D[1]*a[1]+D[2]*a[2]
    X,Z,Y=pj(u),pj(w),-pj(n); r=np.sqrt(X*X+Z*Z); cur=Y-.45*r*r; O="escudo"; pon=lambda a,b,alt:c+u*a+w*b+n*alt
    tab=np.abs(((X/.082)%1)-.5); s.vol("madeira",v.copia(np.maximum(r-R_,np.abs(cur)-.016)+.008*(tab>.44)),O,lambda P,N:.12*ruido(P,(12,40,12),1)+.10*ruido(P,(60,10,60),2)); aro=lambda q_,l,es=.028:s.vol("placa",v.copia(np.maximum(q_-l,np.abs(cur)-es)),O,lambda P,N:.06+.10*ruido(P,(30,30,30),3))
    aro(np.abs(r-R_+.012),.024); s.vol("ouro" if tipo==0 else "placa",v.copia(np.sqrt(r*r+((Y+.02)*1.4)**2)-.068),O)
    if tipo: aro(np.abs(r-R_*.58),.011,.026); aro(np.maximum(np.minimum(np.abs(X),np.abs(Z)),r-R_),.015,.025)
    pregos(s,[(pon(math.cos(a)*(R_-.012),math.sin(a)*(R_-.012),.022-.45*R_*R_),0) for a in np.linspace(0,2*math.pi,13)[:-1]],.011,O,"aco")
def cap_esc(s): esc(s,0,.21)
# --- Ferro (placa)
def fer_arm(s): cota(s,.50,.70); peitoral(s,"placa",.86,1.32,.036); ombro_aco(s); s.bracad(.600,.845,"placa","ferrugem",e=.022); s.cinto(.850,"couro",.046,"aco","aco",.044,1.2)
def fer_calca(s): x,y,z=s.b.xyz(); s.pele_m("malha",np.maximum(z-.80-s.g.dz,s.Zp(.14)-z),np.where(z<s.Zp(.26),.008,.016),None,K.MALHA); s.pele_m("placa",np.maximum(np.maximum(s.Zp(.52)-z,z-s.Zp(.80)),np.maximum(.02-x,y-.05)),.032,lado_osso("thigh"),lambda P,N:.08*ruido(P,(18,18,18),5)); joelho(s)
def fer_bota(s): x,y,z=s.b.xyz(); s.botas(.30,"bota_p",None,True,.022,.003); s.pele_m("placa",np.maximum(np.maximum(s.Zp(.07)-z,z-s.Zp(.33)),np.maximum(.02-x,y-.07)),.036,lado_osso("calf"),lambda P,N:.08*ruido(P,(18,18,18),5)); s.pele_m("placa",np.maximum(np.maximum(z-.085,.02-x),y+.06),.034,s.PF,lambda P,N:.10*np.sin(P[:,1]*110))
def fer_esc(s): esc(s,1,.26)
SETS=dict(n=(nada,)*6,c=(cap_elmo,cap_arm,cap_calca,cap_bota,espada_capitao,cap_esc),f=(elmo_ferro,fer_arm,fer_calca,fer_bota,machado_lenha,fer_esc))
# golpe sem giro do tronco (o mesmo da Morsa Almirante): o escudo fica por fora o tempo todo
GOLPE_ESC=[q("Sword_Attack",f,av=a,pi=p) for f,a,p in((1,0,0),(3,.02,-6),(5,.03,-10),(7,.05,-10),(8.5,.10,-6),(9.6,.18,4),(10.3,.25,10),(10.7,.27,13),(24,.14,6),(28,.05,0))]
import json,os; _a=os.path.join(os.path.dirname(os.path.abspath(__file__)),"assento_mer.json"); ASSENTO=json.load(open(_a)) if os.path.exists(_a) else {}   # altura do corpo nu na queda: igual em todas as camadas
def veste(cod):
    """cod: 6 letras, uma por lugar (elmo armadura calca bota arma escudo)"""
    def F():
        p=[SETS[l][i] for i,l in enumerate(cod)]; g,T=c1.pirata(p[4],p[0],lambda s:((p[2] if cod[2]!="n" else sem_calca)(s),p[3](s),p[1](s),p[5](s))); T[14:24]=GOLPE_ESC; T[24:]=[k|(dict(assento=ASSENTO[str(24+j)]) if ASSENTO else {}) for j,k in enumerate(T[24:])]; return g,[k|dict(guarda=True,esc_m=(.16,-.72,-.44),**(dict(esc_g=0) if 14<=i<24 else {})) for i,k in enumerate(T)]   # braco sempre em guarda: as camadas tem a mesma pose com e sem escudo
    return F
for _c in("nnnnnn","cccccc","ffffff","fcfcfc")+tuple("n"*i+l+"n"*(5-i) for i in range(6) for l in "cf"): globals()["mer_"+_c]=veste(_c)
# --- icones: so a peca, sem o corpo. pec_<set><lugar>
def mago_elmo(s,C,W):
    """chapeu de mago: aba larga, ponta mole caindo, faixa dourada"""
    PAL.setdefault("roxo",("12081e 2a1444 482470 6c3c9c 9660c4 c49ae4",A_PANO)); k=C.K; WR_=lambda P,N:.12*np.sin(P[:,2]*60+P[:,0]*30)+.05*ruido(P,(20,20,20),1)
    X_,Y_,Zc=C.xyz(); r=np.sqrt(X_**2+(Y_-.018)**2); s.vol("roxo",C.v.copia(np.maximum((r-.270)*k,(np.abs(Zc-.085+.25*np.maximum(r-.15,0)-.02*np.sin(np.arctan2(Y_,X_)*3))-.013)*k)),"Head",WR_)
    s.tubo([C.p(0,.018,.085),C.p(0,.02,.20),C.p(.02,.05,.33),C.p(.09,.09,.43),C.p(.19,.10,.44)],[.172*k,.128*k,.082*k,.044*k,.006],"roxo","Head",WR_,h=.007); s.tubo([C.p(0,.018,.108),C.p(0,.019,.140)],[.172*k,.163*k],"ouro","Head",h=.006); s.bola(C.p(0,-.158,.125),(.034,.016,.038),"gema_a","Head",h=.004)
SETS["m"]=(mago_elmo,nada,nada,nada,nada,nada); from c14 import mascara_osso; SETS["o"]=(mascara_osso,nada,nada,nada,nada,nada); mer_onnnnn=veste("onnnnn")
def pec(l,i,ppu):
    def F():
        G=[]
        def so(f):
            def h(s,*a): n=len(s.pecas); f(s,*a); G[:]=s.pecas[n:]
            return h
        P=[so(SETS[l][i]) if j==i else nada for j in range(6)]
        def fim(s): (P[4](s) if i==4 else None); s.pecas[:]=G
        g,T=c1.pirata(fim,P[0],lambda s:[P[j](s) for j in(2,3,1,5)]); w,h,c=g.H; g.ppu=ppu; g.H=(640,640,.29); return g,T
    return F
for l in "cf":
    for i,p in((0,150 if l=="f" else 122),(1,82 if l=="f" else 60),(2,92),(3,92),(5,135)): globals()[f"pec_{l}{i}"]=pec(l,i,p)
pec_m0=pec("m",0,118)
mer_cfffcf=veste("cfffcf")   # mistura pedida: chapeu e espada do Capitao com o set de Ferro
