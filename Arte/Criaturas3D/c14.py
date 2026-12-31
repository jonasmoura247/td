"""itens dos herois, vistos no personagem. Teste no Pirata: 2 armas e 2 cabecas no lugar da glaive e da bandana"""
import c1; from c1 import *; _b=PAL["cab_b"]
from pecas import elmo
PAL["cab_b"]=_b
PAL.update({"rubi":("5c0818 a81428 f04848 ffc0a8",(.30,.95,.5,20,.3)),"folha":("12240e 27481a 47752a 74a63e b0d468",A_PELO),"cabo_v":("1a080c 40101a 6c1c26 983432 c45c48",(.46,.95,.18,16,.2))})
def espada_capitao(s):
    """sabre largo e curvo, copo dourado fechando a mao e rubi no punho"""
    H,o=s.H(); s.cabo([(0,-.12,0),(0,.13,0)],[.021,.022],"cabo_v"); s.lamina([(-.050,-.13),(-.062,-.40),(-.105,-.66),(-.190,-.90),(-.255,-1.02),(-.115,-.95),(.010,-.76),(.062,-.50),(.056,-.13)],(4,5,6,7),"aco",esp=.024)
    v=Vol(H+A_(-.16,-.22,-.13),H+A_(.16,.20,.13),.0065,False); v.elip(H+A_(0,-.125,0),(.105,.030,.080),.008); v.linha([H+A_(.085,-.125,0),H+A_(.118,-.03,0),H+A_(.085,.09,0),H+A_(.010,.135,0)],[.018,.020,.017,.014],.008); v.linha([H+A_(-.08,-.125,0),H+A_(-.125,-.165,0)],[.018,.022],.008); s.vol("ouro",v,o); s.bola(H+A_(0,.150,0),(.036,.034,.036),"ouro",o,h=.005); s.bola(H+A_(0,.182,0),(.022,.022,.022),"rubi",o,h=.004); s.bola(H+A_(0,-.135,.030),(.028,.018,.060),"rubi",o,h=.004)
def machado_lenha(s):
    """machado de lenhador: cabo grosso, lamina larga, corda com folhas"""
    H,o=s.H(); s.cabo([(0,-.80,0),(.010,-.40,0),(-.004,0,0),(.016,.34,0)],[.026,.024,.024,.032]); s.lamina([(.115,-.80),(.02,-.79),(-.11,-.83),(-.245,-.96),(-.300,-.74),(-.265,-.50),(-.11,-.645),(.02,-.665),(.115,-.655)],(3,4),"aco",esp=.036)
    s.bola(H+A_(.012,-.725,0),(.050,.082,.046),"ferrugem",o,h=.006); s.bola(H+A_(0,-.825,0),(.030,.022,.030),"madeira",o,h=.005); [s.bola(H+A_(0,y,0),(.036,.017,.036),"corda",o,h=.005) for y in(-.60,-.565,-.53)]; s.tubo([H+A_(0,.02,0),H+A_(.008,.22,0)],[.029,.031],"couro",o,lambda P,N:.2*np.sin(P[:,1]*160),h=.005)
    for a,b,c in((.08,-.52,.05),(-.07,-.50,.05),(.03,-.46,-.07)): s.tubo([H+A_(0,-.565,0),H+A_(a*.6,(b-.565)/2,c*.7),H+A_(a*1.3,b+.02,c*1.2)],[.010,.030,.004],"folha",o,h=.005)
def elmo_ferro(s,C,W):
    elmo(s,C,"placa",True,True); X_,Y_,Zc=C.xyz(); k=C.K; c=C.v.copia(np.full_like(C.v.f,.25)); c.elip(C.p(0,.018,.048),[q_*k for q_ in(.140,.158,.130)],.01)
    s.vol("ferrugem",c.copia(np.maximum(c.f-.040*k,(np.abs(Zc-.060+.16*np.clip(Y_,-.05,.2))-.020)*k)),"Head",lambda P,N:.06*ruido(P,(30,30,30),1))
    s.tubo([C.p(0,-.150,.100),C.p(0,-.105,.158),C.p(0,-.040,.190),C.p(0,.040,.196),C.p(0,.120,.168),C.p(0,.180,.090)],[.014,.024,.028,.028,.024,.012],"aco","Head",lambda P,N:.10+0*P[:,0])
    for sg in(-1,1): s.bola(C.p(sg*.168,.018,.050),(.022,.040,.040),"aco","Head",h=.005,sombra=True)
def mascara_osso(s,C,W):
    """cranio de fera por cima do rosto, preso na bandana, com dois chifres"""
    bandana(s,C,W); X_,Y_,Zc=C.xyz(); k=C.K; O=lambda P,N:.10*ruido(P,(20,20,20),1)+.08*ruido(P,(55,55,55),2)-.18*(ruido(P,(34,34,34),7)>.62)
    m=C.v.copia(np.maximum(C.v.f-.030*k,np.maximum(np.maximum((Y_+.045)*k,(-.062-Zc)*k),(Zc-.150+.5*X_**2)*k))); m.linha([C.p(0,-.178,.052),C.p(.060,-.170,.060),C.p(.120,-.115,.056)],[.024*k,.026*k,.018*k],.014); m.linha([C.p(0,-.176,.03),C.p(0,-.218,-.030)],[.024*k,.022*k],.014)
    m.elip(C.p(.058,-.185,.010),(.044*k,.066*k,.036*k),.006,(0,-14,0),True); m.elip(C.p(.012,-.246,-.026),(.009*k,.022*k,.014*k),.004,sub=True); s.vol("osso",m,"Head",O)
    for sg in(-1,1):
        s.bola(C.p(sg*.058,-.152,.010),(.042*k,.020,.034*k),"vazio","Head",h=.004); s.bola(C.p(sg*.054,-.172,.008),(.013*k,.008,.012*k),"brasa","Head",lambda P,N:.3+0*P[:,0],h=.003)
        s.tubo([C.p(sg*.095,-.080,.130),C.p(sg*.165,-.100,.185),C.p(sg*.200,-.125,.265),C.p(sg*.170,-.165,.330)],[.034*k,.030*k,.020*k,.004],"osso","Head",lambda P,N:-.12+.16*np.sin(P[:,2]*170),h=.005)
    s.dentes(C,[((x,-.185+x*.45,-.050),(x,-.190+x*.45,-.078),(x*.98,-.186+x*.45,-.104)) for x in(.022,.052,.082)],(.013,.011,.003),"osso")
def _p(a,c): return lambda: pirata(a,c)
def nada(*a): pass   # para separar as camadas: corpo sem arma e sem chapeu
A2=dict(n=nada,e=espada_capitao,m=machado_lenha,g=glaive); C2=dict(n=nada,f=elmo_ferro,o=mascara_osso,b=bandana)
for a in A2:
    for c in C2: globals()[f"pir_{a}{c}"]=_p(A2[a],C2[c])

# ---- icones: so o item, sem o heroi. ico_<item>
def _ico(arma=None,cabeca=None,ppu=80):
    def F():
        def cab(s,C,W): s.pecas.clear(); (cabeca or nada)(s,C,W); s.guarda=list(s.pecas)
        def arm(s): s.pecas[:]=s.guarda; (arma or nada)(s)
        g,T=pirata(arm,cab); w,h,c=g.H; g.ppu=ppu; g.H=(int(w*1.6),600,c); return g,T
    return F
ico_espada=_ico(espada_capitao,None,71); ico_machado=_ico(machado_lenha,None,65); ico_elmo=_ico(None,elmo_ferro,170); ico_mascara=_ico(None,mascara_osso,150)
