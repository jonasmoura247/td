"""lenhadores das 4 racas, mineiros negros, e a volta carregada: saco de ouro ou tora no ombro (quadros 36 a 43) e o gesto de largar no castelo (44 a 49)"""
from c5 import *
import c12, pecas
PAL["casca"]=("1c100a 38200f 5a3719 7e5226 a47238 c89858",(.44,.95,.06,8,.18)); PAL["cerne"]=("7a4c22 b88444 e0b46c f8dc9c",(.40,.95,0,1,.10)); PAL["lona"]=("3a2a18 6a5030 98784a c4a26c e4cc98 f8ecc8",(.46,.95,0,1,.16))
PAL["azul_t"]=("101c2c 1c344e 2c5478 447aa0 74a8c4",(.46,.95,0,1,.16)); PAL["ocre"]=("2c1c0c 583814 8c5c1e bc862e e0b050",(.46,.95,0,1,.16)); PAL["rubro"]=("240c0e 4c161a 7c2426 aa3a32 d06448",(.46,.95,0,1,.16))
_aj=pecas.ajusta
def ajusta(arm,k):
    B=arm.pose.bones
    if "carga" in B and not k.get("cpos"): B["carga"].matrix_basis=Matrix() if k.get("carga") else Matrix.Scale(.001,4)
    _aj(arm,k)
    if "carga" in B and k.get("reta"): absoluto(arm,"carga",k["reta"])
    if k.get("so"): [setattr(b,"matrix_basis",Matrix.Scale(.001,4)) for b in B if b.parent is None]   # so a carga no chao
    if "carga" in B and k.get("cpos"):
        bpy.context.view_layer.update(); rx,rz=k.get("crot",(0,0)); B["carga"].matrix=Matrix.Translation(V(k["cpos"]))@((Quaternion((0,0,1),math.radians(rz))@Quaternion((1,0,0),math.radians(rx)))@arm.data.bones["carga"].matrix_local.to_quaternion()).to_matrix().to_4x4(); bpy.context.view_layer.update()
pecas.ajusta=ajusta
def osso_carga(g,p):
    bpy.context.view_layer.objects.active=g.arm; bpy.ops.object.mode_set(mode="EDIT"); eb=g.arm.data.edit_bones; b=eb.new("carga"); b.head=V(tuple(p)); b.tail=V(tuple(p))+V((0,0,.1)); b.parent=eb["spine_03"]; g.J["carga"]=V(tuple(p)); bpy.ops.object.mode_set(mode="OBJECT")
def saco(s,atras=.0):
    """saco de lona cheio, amarrado com corda, com o ouro aparecendo na boca; nas costas, a mao segura o pescoco dele no ombro"""
    o=A_(*s.g.J["upperarm_r"]); c=o+A_(.075,.265+atras,-.080); osso_carga(s.g,c); v=Vol(c-.36,c+.36,.008,False); v.elip(c+A_(0,.03,-.045),(.210,.180,.205),.02); v.elip(c+A_(.03,.04,-.15),(.190,.165,.105),.04); n0=c+A_(0,-.070,.135); v.linha([tuple(c+A_(0,-.03,.09)),tuple(n0),tuple(n0+A_(-.005,-.085,.055))],(.105,.046,.060),.03)
    ph=lambda P:np.arctan2(P[:,1]-c[1],P[:,0]-c[0]); s.vol("lona",v,"carga",lambda P,N:.13*np.sin(ph(P)*9+P[:,2]*8)*np.clip((P[:,2]-c[2]+.06)/.16,.15,1)+.10*ruido(P,(16,16,16),4))
    s.tubo([n0+A_(math.cos(a)*.052,math.sin(a)*.042,math.sin(a)*.03) for a in np.linspace(0,6.283,13)],[.017]*13,"rubro","carga",h=.0045); b=n0+A_(-.005,-.110,.072); [s.bola(b+A_(x,y,z),r,"ouro","carga",h=.005) for x,y,z,r in((0,0,.004,.050),(.050,.014,.004,.038),(-.048,.012,.002,.040),(.006,-.030,.016,.034),(.012,.030,.030,.034))]
    rem=c+A_(-.07,.135,-.03); s.lamina([(-.05,-.04),(.05,-.05),(.055,.045),(-.045,.05)],(),"marrom",osso="carga",H=rem,esp=.012) if 0 else None; return c
def tora(s,mat="casca"):
    """tora com casca, dois cortes claros com aneis e um toco de galho; vai deitada no ombro"""
    o=A_(*s.g.J["upperarm_r"]); c=o+A_(.010,.03,.172); osso_carga(s.g,c); R_=.092; L_=.46; v=Vol(c-A_(.16,L_+.06,.16),c+A_(.16,L_+.06,.16),.008,False); v.cap(tuple(c+A_(0,-L_+.03,0)),tuple(c+A_(0,L_-.03,0)),R_,R_*1.08,.004); y=v.ax[1][None,:,None]-c[1]; ang=np.arctan2(v.ax[2][None,None,:]-c[2],v.ax[0][:,None,None]-c[0]); cor=np.maximum(v.f,np.abs(y)-L_+.02); s.vol(mat,v.copia(cor-.006*np.abs(np.sin(ang*7+3*np.sin(y*9)))),"carga",lambda P,N:.20*np.sin(np.arctan2(P[:,2]-c[2],P[:,0]-c[0])*14+4*np.sin(P[:,1]*11))+.12*ruido(P,(26,8,26),3))
    miolo=np.maximum(v.f+.016,np.abs(y)-L_+.006); s.vol("cerne",v.copia(miolo),"carga",lambda P,N:.26*np.sin(np.hypot(P[:,0]-c[0],P[:,2]-c[2])*190)*(np.abs(N[:,1])>.6)); s.tubo([c+A_(.03,.16,.06),c+A_(.07,.13,.150),c+A_(.08,.12,.175)],[.034,.030,.026],mat,"carga",h=.006); s.bola(c+A_(.083,.117,.182),(.024,.022,.010),"cerne","carga",h=.004); return c
def volta(g,c,tipo,anda):
    """14 quadros: 8 andando com a carga no ombro e 6 largando"""
    o=A_(*g.J["upperarm_r"]); dz=g.dz; z=o[2]; ox=o[0]; it=[]
    for i,k in enumerate(anda):
        b=.012*math.cos(i*1.57); k={a:b_ for a,b_ in k.items() if a not in("mira","miz","mag","orb","pg","duas","wa","roda","md","me")}
        m=(ox-.015,-.215,z+.075+b) if tipo=="saco" else (ox-.055,-.27,z+.21+b); it.append(k|dict(solta=1,carga=1,reta=0 if tipo=="saco" else 12,md=m,cr=(.75,-.25,-.8),pi=k.get("pi",0)+(9 if tipo=="saco" else 5)))
    I,C="Idle_Loop","Crouch_Fwd_Loop"; r=.250 if tipo=="saco" else .095; w=.17 if tipo=="saco" else .30; P=lambda a,f,cx,cy,cz,rot,abre=1.,**k: q(a,f,**(dict(solta=1,cpos=(cx,cy,cz),crot=rot,md=(cx-w*abre,cy+.05,cz+.02),me=(cx+w*abre,cy+.05,cz+.02),cr=(.9,.35,-.5),cl=(.9,.35,-.5))|k)); G=90 if tipo=="tora" else 0
    it+=[P(I,0,ox*.55,-.30,z-.12,(0,G*.5),pi=-3,),P(I,4,0,-.42,z-.30,(0,G),pi=6),P(C,0,0,-.47,.62*z,(0,G),pi=12),P(C,7,0,-.52,r+.10,(0,G),pi=26),P(C,7,0,-.54,r,(0,G),abre=1.15,pi=22),P(I,6,0,-.54,r,(0,G),md=(-.30,-.20,z-.42),me=(.30,-.20,z-.42),pi=2)]
    return it+[it[-1]|dict(so=1)]
def com_carga(r,s,tipo,anda,atras=0): g,T=r; return pronto(g,T+volta(g,g.carga,tipo,anda))
# a carga e feita antes de fechar a malha: fim() chama fecha()
import c5 as _c5
_fim=_c5.fim
def _fim_carga(tipo,atras):
    def f(g,s,par,anda,ataque,**k): g.carga=(saco(s,atras) if tipo=="saco" else tora(s)); g,T=_fim(g,s,par,anda,ataque,**k); return pronto(g,T+volta(g,g.carga,tipo,anda))
    return f
def leva_carga(fn,nome,tipo,morte,atras=0,negro=False,troca=None):
    """refaz um personagem que ja existe com a carga; negro troca pele e cabelo; troca: tecido -> tecido"""
    def f():
        MORTES[nome]=MORTES[morte]; T=dict(troca or {})
        if negro: T.update(p_hum="p_negro",p_anao="p_negro",cab_l="cab_p",cab_a="cab_p",cab_r="cab_p",cab_n="cab_p",iris_v="iris_m")
        a=mol_vol(); m0,b0=a.vol,a.peca
        def peca(s,mat,*x,**k): return b0(s,T.get(mat,mat),*x,**k)
        a.peca=peca; velho={}
        for M in(_c5,c12): velho[M]=M.fim; M.fim=_fim_carga(tipo,atras)
        try: return fn()
        finally:
            for M,v in velho.items(): M.fim=v
    return f
def mol_vol():
    import mol; return next(c for c in Bicho.__mro__ if "peca" in vars(c))
def machadao(s,k=1.,mat="aco"):
    """machado de lenhador: cabo comprido e lamina larga, com a cunha atras"""
    H,o=s.H(); s.tubo([H+A_(0,-.74*k,0),H+A_(.008,-.35*k,0),H+A_(-.004,.0,0),H+A_(.012,.30*k,0)],[.022,.021,.021,.027],"madeira",o,lambda P,N:.14*ruido(P,(90,6,90),1)); s.lamina([(.075*k,-.735*k),(.02*k,-.745*k),(-.10*k,-.765*k),(-.215*k,-.86*k),(-.262*k,-.68*k),(-.235*k,-.50*k),(-.10*k,-.615*k),(.02*k,-.625*k),(.075*k,-.635*k)],(3,4),mat,osso=o,H=H,esp=.030); s.bola(H+A_(.005,-.685*k,0),(.040*k,.070*k,.036*k),"ferrugem",o,h=.006); s.tubo([H+A_(0,-.56*k,0),H+A_(0,-.50*k,0)],[.027,.027],"couro",o,h=.005)
def lenha(raca):
    def f(fem=False,nome=None):
        g,s,pele=base(nome,raca,fem,capa=0); dz=g.dz
        if raca=="humano":
            calca(s,"calca_h",.28); tunica(s,"rubro",manga=.52,e=.018); colete(s,"marrom",.83,1.24 if fem else 1.27,e=.030,reb=None,costura=False); cab="cab_r" if fem else "cab_a"; C=hum_cab(s,fem,cab,"iris_v" if fem else "iris_m")
            if not fem: cabelo_solto(s,C,cab); barba(s,C,cab,.35,tran=False)
            s.bracad(.640,.835,"couro","aco",e=.022); luvas(s,"couro",.840,.012); s.saiote("rubro",.805,lambda f_:.24 if fem else .18,11,.07,.060,.024); s.cinto(.832,"couro",.040,"aco",None,.042); rolo(s,-70); bolsa(s,56); s.botas(.31,"bota",None,True,.026); machadao(s,1.02 if not fem else .95); G=[k for k in G_mina(0,fem)]; A=JOG()
        elif raca=="anao":
            calca(s,"calca_h",.22); tunica(s,"ocre",manga=.58); colete(s,"couro",ab=0,costura=not fem); s.pele_m("pelo",np.maximum(np.abs(s.b.xyz()[2]-dz-1.335)-.034,s.b.xyz()[0]-s.X(.20)),.052,"spine_03",lambda P,N:.16*ruido(P,(40,40,14),8))
            if fem: C=mulher(s,1.28,1.545,pele,"iris_m","cab_a"); cabeleira(s,C,"cab_a",franja=0); nuca(s,C,"cab_a",.06); [tranca(s,[C.p(sg*.140,-.040,-.03),C.p(sg*.165,-.085,-.13),C.p(sg*.150,-.120,-.26)],"cab_a",.034) for sg in(-1,1)]; tiara(s,C,"cab_a",.120,.014,.034) if 0 else None
            else: C=rosto(s,1.34,1.515,pele,"anao",sob="cab_r"); cabeleira(s,C,"cab_r",franja=0); nuca(s,C,"cab_r",.06); barba(s,C,"cab_r",1.0,metal="couro")
            luvas(s,"couro",.665,.018); s.saiote("ocre",.800,lambda f_:.18+.08*max(0,f_)**4,9,.12,.050,.026); s.cinto(.830,"bota",.044,"aco","aco",.036); rolo(s,64); bolsa(s,-60); s.botas(.26,"bota","pelo",True,.028); machadao(s,1.0 if not fem else .92); G=G_mina(0,fem); A=AND()
        elif raca=="elfo":
            calca(s,"calca_h",.26); tunica(s,"azul_t",manga=.66); colete(s,"verde_c",.84,1.28,e=.024,reb=None); C=elfo_cab(s,fem,1.20,1.560,"cab_n" if fem else "cab_l","iris_v"); gola(s,"verde_e",.30,fecho="gema"); s.bracad(.640,.835,"couro",None,e=.020); luvas(s,"couro",.840,.010); s.saiote("azul_t",.805,lambda f_:.24,11,.10,.050,.026); s.saiote("verde_c",.812,lambda f_:.32*(1-abs(f_)*.4),2,.0,.03,.040,arco=(15,15),NA=28,barra=("ouro",.10)); s.cinto(.832,"couro",.034,"aco",None,.036,.9); bolsa(s,-50); rolo(s,60); s.botas(.31,"bota",None,True,.020)
            H,o=s.H(); s.cabo([(0,-.60,0),(.006,-.2,0),(-.004,.24,0)],[.018,.019,.021]); s.espinho(H+A_(.02,-.50,0),(.6,-.5,0),.11,.028,"gema",o); s.lamina([(.02,-.56),(-.09,-.62),(-.19,-.70),(-.235,-.56),(-.20,-.38),(-.13,-.30),(-.08,-.42),(.02,-.46)],(2,3,4),"gema",osso=o,H=H,esp=.028); s.bola(H+A_(.02,-.51,0),(.038,.060,.032),"gema",o,h=.006); s.bola(H+A_(0,.24,0),.026,"gema",o); G=G_mina(3,fem); A=JOG(vento=16)
        else:
            if not fem:
                calca(s,"calca_e",.34); C=cara_gob(s,1.40,1.490,"olho_a","branco"); mechas(s,[([C.p(0,y_,.130),C.p(.01*(-1)**i,y_+.03,.225),C.p(.02*(-1)**i,y_+.09,.285)],[.040,.034,.004]) for i,y_ in enumerate(np.linspace(-.11,.15,8))],"cab_r","Head"); colete(s,"rubro",.83,1.31,ab=0,e=.024,lado=.27); s.correia(False,"couro",.032,"aco",e=.036)
            else: calca(s,"calca_h",.26); tunica(s,"rubro",.80,.30,.016); colete(s,"marrom",.84,1.27,e=.028); C=gob_f(s,"cab_r","iris_v","cab_r"); cabeleira(s,C,"cab_r",franja=8,lado=.02); [tranca(s,[C.p(sg*.140,.010,-.02),C.p(sg*.170,-.030,-.13),C.p(sg*.150,-.070,-.25)],"cab_r",.030) for sg in(-1,1)]
            luvas(s,"couro",.660,.014); s.saiote("couro",.803,lambda f_:.18+.16*max(0,f_)**4,9,.40,.045,.026); s.cinto(.830,"bota",.038,"aco",None,.036); bolsa(s,-55); rolo(s,62); s.botas(.24,"bota",None,True,.024); machadao(s,.88,"ferrugem" if not fem else "aco"); G=G_mina(2,fem); A=JOG()
        g.carga=tora(s); g,T=fim(g,s,PAR(wa=60,roda=60),A,G); return pronto(g,T+volta(g,g.carga,"tora",A))
    return f
_L=dict(hum=lenha("humano"),anao=lenha("anao"),elfo=lenha("elfo"),gob=lenha("goblin"))
MORTES.update(hum_w=queda("voa","cai","deita"),hum_wf=queda("cabeca","reza","direita"),anao_w=queda("barriga","reza","brucos"),anao_wf=queda("tonto","recuo","costas"),elfo_w=queda("giro","joelhos","esquerda"),elfo_wf=queda("peito","rodopio","encolhe"),gob_w=queda("cabeca","rodopio","brucos"),gob_wf=queda("tonto","recuo","encolhe"))
def _w(r,fem,nome,**k): b=lambda:_L[r](fem,nome); return b
NEGRO=dict(hum=dict(rubro="azul_t"),anao=dict(ocre="verde_c"))
def _negro(r,fem,nome):
    def f():
        MORTES[nome]=MORTES[nome.replace("_wn","_w")]; T=dict(p_hum="p_negro",p_anao="p_negro",cab_l="cab_p",cab_a="cab_p",cab_r="cab_p",cab_n="cab_p",iris_v="iris_m")|NEGRO[r]; a=mol_vol(); b0=a.peca
        a.peca=lambda s,mat,*x,**k:b0(s,T.get(mat,mat),*x,**k); return _L[r](fem,nome)
    return f
for _r in("hum","anao","elfo","gob"):
    for _f in(False,True):
        _s="f" if _f else ""; globals()[f"{_r}_w{_s}"]=_w(_r,_f,f"{_r}_w{_s}")
        if _r in NEGRO: globals()[f"{_r}_wn{_s}"]=_negro(_r,_f,f"{_r}_wn{_s}")
for _n,_fn,_at in(("hum_m",_c5.hum_m,0),("hum_mf",_c5.hum_mf,0),("anao_m",_c5.anao_m,.03),("anao_mf",_c5.anao_mf,.03),("gob_m",_c5.gob_m,0),("gob_mf",_c5.gob_mf,.06),("elfo_x",c12.elfo_x,.07),("elfo_xf",c12.elfo_xf,.07)): globals()[_n+"c"]=leva_carga(_fn,_n+"c",*("saco",_n),_at)
def _mn(fn,nome,morte,troca,at=0): 
    def h(): return leva_carga(fn,nome,"saco",morte,at,True,troca)()
    return h
hum_mn=_mn(_c5.hum_m,"hum_mn","hum_m",dict(tunica="ocre",marrom="azul_t")); hum_mnf=_mn(_c5.hum_mf,"hum_mnf","hum_mf",dict(tunica="ocre",marrom="azul_t")); anao_mn=_mn(_c5.anao_m,"anao_mn","anao_m",dict(tunica="azul_t"),.03); anao_mnf=_mn(_c5.anao_mf,"anao_mnf","anao_mf",dict(tunica="azul_t"),.03)
