"""os 24 aliados: anoes, elfos, goblins e humanos, homem e mulher de cada classe"""
from pecas import *
# ================================================================ mortes: comeco + meio + fim, cada um com a sua combinacao
C_,S_,H_,HH="Crouch_Fwd_Loop","Swim_Fwd_Loop","Hit_Chest","Hit_Head"
INI=dict(peito=((H_,3,dict(pi=-6)),(H_,5,dict(pi=-10)),(H_,7,dict(pi=2))),cabeca=((HH,3,dict(pi=-5)),(HH,6,dict(pi=-12,rola=6)),(HH,9,dict(rola=10))),giro=((H_,4,dict(ya=50)),(H_,5,dict(ya=140,rola=6)),(H_,5,dict(ya=240,rola=-8))),voa=(("Hit_Knockback",2,dict(av=.24,al=.06)),("Hit_Knockback",5,dict(av=.28,al=.34,pi=-14)),("Hit_Knockback",7,dict(av=.26,al=.48,pi=-32))),tonto=(("Walk_Loop",4,dict(pi=-8,rola=7)),("Walk_Loop",12,dict(rola=-9)),("Walk_Loop",22,dict(pi=6,rola=8))),barriga=(("Punch_Cross",17,dict(pi=8)),(C_,0,dict(pi=10)),(C_,3,dict(pi=14))))
MEI=dict(joelhos=((C_,0,{}),(C_,7,dict(pi=2)),(C_,7,dict(pi=6)),(C_,7,dict(pi=10))),recuo=(("Idle_Loop",0,dict(pi=-6,av=.08)),("Idle_Loop",5,dict(pi=-13,av=.18)),("Idle_Loop",10,dict(pi=-22,av=.28)),("Idle_Loop",10,dict(pi=-38,av=.42))),rodopio=((H_,5,dict(ya=310,rola=8)),(H_,4,dict(ya=360,rola=-10)),(C_,3,dict(ya=360,pi=4)),(C_,7,dict(ya=360,pi=8))),pirueta=(("NinjaJump_Start",4,dict(al=.25,pi=-50)),(C_,14,dict(al=.48,pi=-130)),(C_,14,dict(al=.50,pi=-220)),(C_,14,dict(al=.20,pi=-310))),cai=(("Hit_Knockback",8,dict(av=.14,al=.46,pi=-50)),("Hit_Knockback",8,dict(av=.0,al=.24,pi=-72)),("Death01",30,dict(av=.32)),("Death01",28,dict(av=.18,al=.13,pi=-8))),reza=((C_,7,dict(pi=-4)),(C_,7,dict(pi=-8)),(C_,7,dict(pi=0)),(C_,7,dict(pi=16))))
FIM=dict(costas=(("Death01",24,{}),("Death01",30,{}),("Death01",36,{}),("Death01",48,{}),("Death01",57,{})),brucos=((C_,7,dict(pi=34)),(S_,5,dict(pi=12)),(S_,7,dict(pi=-5,al=.03)),(S_,8,{}),(S_,8,{})),direita=((C_,8,dict(rola=26)),(C_,8,dict(rola=60)),(C_,8,dict(rola=88,pi=-14)),(C_,9,dict(rola=80,al=.03,pi=-18)),(C_,8,dict(rola=86,pi=-20))),esquerda=((C_,8,dict(rola=-26)),(C_,8,dict(rola=-60)),(C_,18,dict(rola=-88,pi=-14)),(C_,17,dict(rola=-80,al=.03,pi=-18)),(C_,18,dict(rola=-86,pi=-20))),encolhe=(("Roll",22,dict(pi=-6)),("Roll",19,{}),("Roll",17,dict(al=.04)),("Roll",16,{}),("Roll",16,{})),deita=(("Death01",30,dict(al=.10,pi=-6)),("Death01",34,{}),("Death01",40,{}),("Death01",50,{}),("Death01",57,{})))
def queda(a,b,c,ya=0):
    def f():
        L=[(x[0],x[1],dict(x[2])) for x in INI[a]+MEI[b]+FIM[c]]; g_=max(k.get("ya",0) for _,_,k in L)
        for i,(_,_,k) in enumerate(L):
            if g_ and i>=7: k["ya"]=360+ya
            elif ya and i>=7: k["ya"]=ya
        for a_,_,k in L:
            if a_==C_: k.setdefault("vento",-38)
        r=hum(*L); [k.setdefault("t",.1*i) for i,k in enumerate(r)]; assert len(r)==12; return r
    return f
for n_,t_ in dict(anao_g="peito recuo costas",anao_gf="barriga joelhos esquerda",anao_m="tonto recuo deita",anao_mf="cabeca joelhos brucos",elfo_c="peito reza direita",elfo_cf="tonto reza costas",elfo_a="voa pirueta encolhe",elfo_af="giro rodopio brucos",elfo_m="cabeca recuo costas",elfo_mf="barriga joelhos direita",gob_g="voa cai costas",gob_gf="cabeca joelhos costas",gob_bm="giro recuo deita",gob_b="giro rodopio encolhe",gob_l="peito pirueta encolhe",gob_lf="voa cai deita",gob_m="tonto joelhos esquerda",gob_mf="cabeca pirueta deita",hum_g="barriga reza brucos",hum_gf="peito joelhos direita",hum_m="giro rodopio esquerda",hum_mf="tonto joelhos brucos",hum_a="peito joelhos encolhe",hum_af="giro rodopio direita",hum_f="cabeca reza esquerda",hum_ff="barriga reza costas",anao_f="tonto reza direita",anao_ff="giro joelhos deita",anao_b="giro recuo costas",anao_bf="peito joelhos esquerda").items(): MORTES[n_]=queda(*t_.split())
# ================================================================ golpes (o quadro 6 e o do acerto)
def G_corte(f): return [q("Sword_Regular_A",1.5),q("Sword_Regular_A",3.6,av=-.05),q("Sword_Regular_A",4.6,av=-.02),q("Sword_Regular_A",5.6,av=.06),q("Sword_Regular_A",6.2,av=.12),q("Sword_Regular_A",6.6,av=.2),q("Sword_Regular_A",7.4,av=.26),q("Sword_Regular_A",9,av=.28),q("Sword_Regular_A_Rec",6,av=.18),q("Sword_Regular_A_Rec",16,av=.05)] if f==0 else [q("Sword_Regular_B",.5,av=.02),q("Sword_Regular_B",1.5,av=.0),q("Sword_Regular_B",2.5,av=.05),q("Sword_Regular_B",3.6,av=.12),q("Sword_Regular_B",4.4,av=.2),q("Sword_Regular_B",5.2,av=.27),q("Sword_Regular_B",6.,av=.32),q("Sword_Regular_B",7.5,av=.34),q("Sword_Regular_B_Rec",9,av=.2),q("Sword_Regular_B_Rec",21,av=.04)] if f==1 else [q("Sword_Heavy_Combo",x,av=a) for x,a in((4,0),(9,.05),(14,.12),(18,.18),(24,.2),(39,.28),(43,.35),(48,.35),(92,.2),(100,0))]
def G_esmaga(): return [q(O_,2,av=-.05,roda=30),q(O_,4.5,av=-.06,wa=20),q(O_,6,av=-.06,wa=35,pi=-6),q(O_,6.6,av=-.06,wa=40,pi=-9),q(O_,8,av=.05,wa=20),q(O_,9,av=.14,pi=2),q(O_,10.4,av=.2,pi=5),q(O_,14,av=.22,pi=5),q(O_,22,av=.14),q(O_,29,roda=60)]
T_="TreeChopping_Loop"
def G_mina(m=0,f=False):
    """cada raca minera do seu jeito: anao corta de lado, humano bate por cima, goblin da duas rapidas, elfo faz o arco com uma mao"""
    if m==0: L=((9,3,.05),(13,0,.0),(18,-4,-.03),(22,-7,-.04),(0,-9,-.04),(2.6,-2,.05),(5.6,10,.13),(6.4,11,.13),(8,8,.10),(10,3,.04)) if not f else ((9,3,.0),(14,-2,-.06),(20,-8,-.10),(0,-12,-.12),(1.6,-6,-.04),(3.8,4,.10),(6,14,.20),(6.6,14,.20),(8,9,.14),(10,3,.05)); return [q(T_,a,pi=p,duas=.17,av=v,vento=6) for a,p,v in L]
    if m==1: return [q(O_,2,duas=.2),q(O_,4.5,av=-.05,wa=10,duas=.2),q(O_,6,av=-.06,wa=30,pi=-6,duas=.2),q(O_,6.6,av=-.06,wa=40,pi=-10,duas=.2),q(O_,7.6,av=.0,wa=30,pi=-4,al=.0 if not f else .12,duas=.2),q(O_,9,av=.10,wa=10,pi=4,al=.0 if not f else .08,duas=.2),q(O_,10.6,av=.16,pi=8,duas=.2),q(O_,13,av=.17,pi=8,duas=.2),q(O_,22,av=.10,duas=.2),q(O_,28,duas=.2)]
    if m==2: L=((13,0,0),(0,-6,-.02),(3.4,3,.05),(5.8,10,.10),(14,0,.04),(1.,-8,.02),(5.8,13,.14),(6.4,13,.14),(9,6,.08),(12,1,.02)) if not f else ((10,2,0),(18,-5,0),(0,-10,.02),(1.6,-8,.05),(2.6,-3,.09),(4,5,.14),(6,15,.18),(5.2,9,.17),(6.2,16,.18),(11,3,.05)); return [q(T_,a,pi=p,av=v) for a,p,v in L]
    A_1="Sword_Regular_A"; return G_corte(1) if f else [q(A_1,6.4,av=.0),q(A_1,7.4,av=.0),q(A_1,9,av=-.02),q(A_1,9,av=-.04,pi=-4),q(A_1,7.2,av=.02),q(A_1,6.3,av=.08),q(A_1,5.6,av=.14,pi=4),q(A_1,5.5,av=.15,pi=5),q(A_1,4.8,av=.08),q("Sword_Regular_A_Rec",18,av=.02)]
def G_joga(f=False): r=[q(O_,2,wa=-20),q(O_,4.5,av=-.08,wa=-20),q(O_,6,av=-.12,pi=-5,wa=-20),q(O_,6.4,av=-.14,pi=-8,wa=-20),q(O_,6.8,av=-.10,pi=-8,wa=-20),q(O_,8.2,av=.06,wa=-20)]+[q(O_,9.8,av=.18,pi=4,solta=1),q(O_,13,av=.22,pi=6,solta=1),q(O_,22,av=.1,solta=1),q(O_,29,solta=1)]; return [k|dict(ya=a) for k,a in zip(r,(0,70,170,260,330,360,360,360,360,360))] if f else r
def G_lanca(f=False): r=[q(O_,2,mira=-20),q(O_,4.5,av=-.08,mira=-8),q(O_,6,av=-.14,mira=-2,pi=-6),q(O_,6.4,av=-.18,mira=2,pi=-9),q(O_,6.6,av=-.18,mira=4,pi=-10),q(O_,8.2,av=0,mira=8)]+[q(O_,9.6,av=.14,solta=1,pi=3),q(O_,13,av=.18,solta=1,pi=6),q(O_,22,av=.08,solta=1),q(O_,29,mira=-50)]; return [k|dict(al=a,av=k.get("av",0)+a*.6) for k,a in zip(r,(0,0,.10,.24,.34,.36,.24,.04,0,0))] if f else r
def G_magia(): X="Spell_Simple_Shoot"; return [q("Spell_Simple_Enter",4,mira=-86),q("Spell_Simple_Enter",9,mira=-84,orb=.0),q("Spell_Simple_Idle_Loop",0,mira=-82,pi=-3,mag=.35),q("Spell_Simple_Idle_Loop",8,mira=-80,pi=-5,mag=.65),q("Spell_Simple_Idle_Loop",16,mira=-78,pi=-6,mag=1.),q(X,2,mira=-74,pi=-3,mag=1.15),q(X,5,mira=-62,av=.10,pi=5,vento=18),q(X,8,mira=-60,av=.12,pi=6,vento=14),q(X,14,mira=-72,av=.06),q(X,20,mira=-84)]
def G_ergue(z):
    P_=lambda f,x,y,dz_,m,**k:q("Idle_Torch_Loop",f,md=(-x,-y,z+dz_),mira=m,**k); return [P_(0,.30,.26,-.25,-84),P_(4,.28,.24,-.05,-88,pi=-2,orb=.25),P_(8,.24,.20,.16,-94,pi=-4,orb=.5),P_(12,.22,.16,.26,-98,pi=-6,orb=.8),P_(16,.22,.16,.30,-100,pi=-7,orb=1.05),P_(18,.22,.26,.26,-84,av=.03,orb=1.2),P_(20,.20,.46,.10,-52,av=.12,pi=5,vento=18),P_(24,.20,.48,.04,-46,av=.14,pi=6,vento=14),P_(28,.26,.38,-.12,-66,av=.06),P_(32,.30,.28,-.24,-82)]
def G_bate(z):
    """ergue o cajado em pe e bate a base no chao: a runa acende no golpe"""
    P_=lambda f,y,dz_,m,**k:q("Idle_Torch_Loop",f,md=(-.50,-y+.04,z+dz_),mira=m,cr=(.9,.5,-.5),**k); return [P_(0,.24,-.66,-88),P_(4,.24,-.45,-90,pi=-2,orb=.2),P_(8,.24,-.18,-90,pi=-4,orb=.4),P_(12,.24,.0,-92,pi=-7,orb=.6),P_(14,.26,.04,-92,pi=-8,orb=.8),P_(18,.32,-.40,-90,av=.05,pi=4,orb=1.),P_(20,.34,-.74,-90,av=.08,pi=9,vento=18,orb=1.5),P_(24,.34,-.74,-90,av=.08,pi=9,vento=12,orb=1.2),P_(28,.30,-.70,-90,av=.04,pi=5,orb=.6),P_(32,.26,-.68,-88)]
def G_tiro(dz,ombro=False):
    """bacamarte: ergue, mira, dispara (o clarao sai da boca) e o coice joga o cano para cima"""
    h=(1.13 if ombro else .90)+dz; x=-.15 if ombro else -.20; P_=lambda f,y,z,m,**k:q("Idle_Torch_Loop",f,**(dict(pg=1,md=(x,-y,h+z),mira=m,duas=-.32,cr=(1.,.5,-.35))|k)); return [P_(0,.20,-.10,-38,miz=14),P_(4,.21,-.05,-20,miz=8),P_(8,.22,.0,-5,av=.02),P_(12,.22,.0,0,av=.03,pi=2),P_(12,.22,.0,0,av=.03,pi=2),P_(12,.23,.0,0,av=.04,pi=3),P_(14,.20,.01,-3,av=.02,pi=-2,orb=1.15,vento=10),P_(16,.11,-.06,-20,av=-.07,pi=-10,vento=-14),P_(20,.15,-.05,-20,av=-.05,pi=-6),P_(26,.19,-.06,-34,miz=8)]
def mira_arco(f,ya,dist,dz_,pu,z,arco=0,fre=.20,**k):
    """corpo gira ya para ficar de lado; arco, flecha e rosto continuam no alvo"""
    A=math.radians(-ya); s_,c_=math.sin(A),math.cos(A); ox,oy=.17,-.01; return q("Punch_Jab",f,ya=ya,me=(ox+dist*s_-fre*c_*(ya<-40),oy-dist*c_-fre*s_*(ya<-40),z+dz_),cl=(.35,.5,-.8),puxa=pu,arco=arco,arz=-ya,cara=-ya*.94,**k)
def G_flecha(z,f=0):
    e=-16 if f else 0; al=.15 if f else .02; M=lambda *a,**k:mira_arco(*a,**k); pi=-5 if f else 0
    return [M(3,-30,.36,-.22,0,z,26,md=(-.20,.12,z+.24),cr=(.9,-.2,.3)),M(5,-55,.44,-.10,.05,z,14,fle=1),M(7,-68,.52,al,.20,z,e,fle=1,av=.02),M(8,-70,.53,al,.34,z,e,fle=1,av=.0,pi=pi*.5),M(8,-70,.53,al,.44,z,e,fle=1,av=-.02,pi=pi),M(8,-70,.53,al,.47,z,e,fle=1,av=-.03,pi=pi),M(8,-70,.54,al,0,z,e-4,av=.03,pi=pi*.4,md=(-.50,.05,z+.02),cr=(.5,.5,-.7)),M(8,-68,.54,al-.03,0,z,e+8,av=.04,md=(-.54,.08,z-.10),cr=(.5,.5,-.7)),M(6,-48,.44,-.12,0,z,20,md=(-.30,.04,z-.20)),M(3,-20,.36,-.24,0,z,28)]
# ================================================================ corpos de cada raca
RACA=dict(anao=dict(perna=.62,ombro=.085,quadril=.062,ppu=88),humano=dict(perna=.86,ombro=.055,quadril=.036,ppu=78),elfo=dict(perna=.94,ombro=.040,quadril=.030,ppu=76),goblin=dict(perna=.68,ombro=.030,quadril=.044,ppu=84))
def base(nome,raca,fem,capa=0,tranca_=0,arc=0,mag=None,pele=None,**k):
    r=RACA[raca]; ab=.93*(1-r["perna"]); dz=.186-ab; os_=(CAPA(1.25,.17) if capa else [])+([("cab1","Head",(0,.10,1.50+dz)),("cab2","cab1",(0,.18,1.36+dz)),("cab3","cab2",(0,.21,1.20+dz))] if tranca_ else [])
    if arc: J0=(.0,0,0)
    g=ossatura(nome,"fem" if fem else "ual",ombro=r["ombro"]*(.55 if fem else 1),quadril=r["quadril"]*(.8 if fem else 1),perna=r["perna"],ossos=os_)
    if mag:
        bpy.context.view_layer.objects.active=g.arm; bpy.ops.object.mode_set(mode="EDIT"); eb=g.arm.data.edit_bones; b=eb.new("mag"); t=g.J["hand_l"]+V((.27,-.02,.02)); b.head=t; b.tail=t+V((0,0,.1)); b.parent=eb["hand_l"]; g.J["mag"]=t.copy(); bpy.ops.object.mode_set(mode="OBJECT")
    if arc: # arco preso a mao esquerda
        bpy.context.view_layer.objects.active=g.arm; bpy.ops.object.mode_set(mode="EDIT"); eb=g.arm.data.edit_bones
        for n,p,t in(("arco","hand_l",g.he),("corda","arco",g.he+V((0,.16,0))),("flecha","corda",g.he+V((0,.16,0)))): b=eb.new(n); b.head=t; b.tail=t+V((0,0,.1)); b.parent=eb[p]; g.J[n]=t.copy()
        bpy.ops.object.mode_set(mode="OBJECT")
    g.ppu=r["ppu"]; g.H=(400,312,.29); s=Bicho(g); C=dict(anao=dict(tw=1.12,td=1.16,br=1.06,pn=1.12,musc=.7,mao=1.14,pe=1.14,pesc=1.2,barriga=.12),humano=dict(tw=.94,td=1.0,cint=.94,br=.88,pn=.96,musc=.8,mao=1.,pe=1.05),elfo=dict(tw=.86,td=.92,cint=.88,br=.78,pn=.88,musc=.5,mao=.94,pe=1.0,pesc=.9),goblin=dict(tw=.80,td=.92,cint=.88,br=.72,pn=.80,musc=.5,mao=1.05,pe=1.10))[raca] if not fem else dict(anao=dict(tw=.92,td=1.0,cint=.95,quad=1.12,br=.90,pn=1.04,mao=1.04,pe=1.06,seio=.5,pesc=.95),humano=dict(tw=.76,td=.84,cint=.86,br=.72,pn=.90,mao=.92,pe=.95,seio=.45),elfo=dict(tw=.70,td=.78,br=.66,pn=.84,seio=.42),goblin=dict(tw=.70,td=.82,cint=.86,br=.64,pn=.78,mao=1.,pe=1.04,seio=.42))[raca]
    (dama if fem else s.corpo)(*([s] if fem else []),**(C|k)); pele=pele or dict(anao="p_anao",humano="p_hum",elfo="p_elfo",goblin="p_goba" if fem else "p_gob")[raca]; s.vol(pele,s.b.copy() if 0 else s.b.copia(s.b.f+0),s.PB,lambda P,N:PELE(P,N,dz)*(.6 if fem else .85)); return g,s,pele
def mulher(s,K,z,pele,iris,sob,orelha=0,**k): C=moca(s,K,z,orelha,pele); s.olho_h(C,.055,-.136,.006,.029,iris,"cilio",.95,sob,k.get("inc",2)); return C
def fim(g,s,par,anda,ataque,fio=((0,-.7,0),(0,-.2,0))): s.fecha(); g.fio=fio; return pronto(g,par+anda+ataque+MORTES[g.n]())
def brilho(s,osso,mat,r=.10):
    c=A_(*s.g.J[osso]); s.bola(c,r,mat,osso,lambda P,N:.45*np.clip(1.2-np.hypot(P[:,0]-c[0]+.3*r,P[:,2]-c[2]-.3*r)/r,0,1)+.10*np.sin(np.hypot(P[:,0]-c[0],P[:,2]-c[2])*90),h=.008); [s.espinho(c+A_(math.cos(a),math.sin(a*2)*.3,math.sin(a))*r*.9,(math.cos(a),math.sin(a*2)*.3,math.sin(a)),r*.75,r*.20,mat,osso) for a in np.linspace(0,6.28,6)[:-1]]
# ================================================================ ANOES
def anao_corpo(nome,fem): return base(nome,"anao",fem)
def anao_g(fem=False,nome="anao_g"):
    g,s,pele=anao_corpo(nome,fem); dz=g.dz; calca(s,"marrom",.22); cota(s,.56,.70); peitoral(s); 
    if fem: C=mulher(s,1.28,1.545,pele,"iris_m","cab_a"); cabeleira(s,C,"cab_a",franja=0); cachos(s,C,"cab_a",comp=.4); [tranca(s,[C.p(sg*.140,-.040,-.02),C.p(sg*.158,-.080,-.12),C.p(sg*.140,-.120,-.23)],"cab_a",.030,fim="aco") for sg in(-1,1)]
    else: C=rosto(s,1.34,1.515,pele,"anao",sob="cab_a"); cabeleira(s,C,"cab_a",franja=0); cachos(s,C,"cab_a",20,.8,.10); barba(s,C,"cab_a")
    tiara(s,C,e=.030); s.bola(C.p(0,-.185,.098),(.026,.014,.026),"aco","Head",lambda P,N:.15,h=.004)
    ombro_aco(s,(.178,.186,.160) if not fem else (.150,.160,.134)); s.bracad(.650,.835,"placa","aco",e=.020); luvas(s,"couro",.840,.010); s.saiote("couro",.800,lambda f:.17+.03*max(0,f),9,.10,.045,.040,barra=("aco",.10)); s.cinto(.830,"couro",.046,None,"aco",.040); c=s.frente(0,.830+dz,.055); s.bola(c,(.050,.026,.052),"osso","pelvis",h=.005,sombra=True); [s.bola(c+A_(a,-.022,.008),(.014,.010,.015),"vazio","pelvis",h=.004) for a in(-.020,.020)]; bolsa(s,-52)
    s.botas(.26,"bota",None,True,.026); s.pele_m("placa",np.maximum(np.abs(s.b.xyz()[2]-s.Zp(.27))-.026,.02-s.b.xyz()[0]),.044,lado_osso("calf")); joelho(s); clava(s)
    return fim(g,s,PAR(),AND(),G_esmaga() if not fem else G_corte(2))
def anao_gf(): return anao_g(True,"anao_gf")
def anao_m(fem=False,nome="anao_m"):
    g,s,pele=anao_corpo(nome,fem); calca(s,"calca_h",.22); tunica(s,"tunica",manga=.60); colete(s,"marrom",ab=0,costura=not fem)
    if fem: C=mulher(s,1.28,1.545,pele,"iris_v","cab_r"); cabeleira(s,C,"cab_r",franja=0); nuca(s,C,"cab_r",.06); [tranca(s,[C.p(sg*.140,-.040,-.03),C.p(sg*.160,-.085,-.13),C.p(sg*.140,-.120,-.24)],"cab_r",.030) for sg in(-1,1)]; s.correia(False,"couro",.030,"aco",lado=-1,e=.036)
    else: C=rosto(s,1.34,1.515,pele,"anao",sob="cab_a"); cabeleira(s,C,"cab_a",franja=0); nuca(s,C,"cab_a",.06); barba(s,C,"cab_a",.95,metal="ferrugem")
    capacete(s,C); luvas(s,"couro",.665,.016); s.saiote("marrom",.800,lambda f:.17+.12*max(0,f)**4,9,.22,.045,.026); s.cinto(.830,"couro",.040,"aco","aco",.036); bolsa(s,-48); bolsa(s,-85); rolo(s,62)
    s.botas(.25,"bota",None,True,.028); picareta(s)
    if not fem: frasco(s,30,"aco",.74)
    return fim(g,s,PAR(wa=10),AND(),G_mina(0,fem))
def anao_mf(): return anao_m(True,"anao_mf")
def cajado_na_mao(L,dz,sobe=0,m=-88,bob=0): return [k|dict(md=(-.50,-.17,.78+dz+sobe+bob*math.cos(i*1.57)),mira=m,miz=0,cr=(.9,.5,-.5),pg=1) for i,k in enumerate(L)]
def anao_f(fem=False,nome="anao_f"):
    g,s,pele=base(nome,"anao",fem,capa=1,mag=1); dz=g.dz; calca(s,"marrom",.22); tunica(s,"grafite",manga=.80)
    if fem:
        C=mulher(s,1.28,1.545,pele,"iris_m","cab_r"); cabeleira(s,C,"cab_r",franja=0); nuca(s,C,"cab_r",.08); [tranca(s,[C.p(sg*.140,-.040,-.02),C.p(sg*.162,-.085,-.13),C.p(sg*.150,-.125,-.26),C.p(sg*.130,-.140,-.38)],"cab_r",.034,fim="ouro") for sg in(-1,1)]
        tiara(s,C,"ouro",.100,.015,.030); c=C.p(0,-.150,.100); s.bola(c,(.030,.024,.030),"ouro","Head",h=.005); s.bola(c+A_(0,-.020,0),(.019,.014,.021),"gema_l","Head",h=.004)
    else: C=rosto(s,1.34,1.515,pele,"anao",sob="cab_b"); cabeleira(s,C,"cab_b",franja=0); barba(s,C,"cab_b",1.25,metal="ouro"); capuz(s,C,"grafite","ouro")
    s.capa("pano","ouro",1.29+dz,.76,.19,.38,.215,.10); gola(s,"pelo",.40,1.225,.050,None); s.bracad(.660,.835,"marrom","ouro",e=.022); luvas(s,"couro",.840,.010)
    s.saiote("grafite",.808,lambda f:.40+.03*f,13,.06,.075,.026,barra=("ouro",.08),seg=.85); s.saiote("pano",.815,lambda f:.38*(1-abs(f)*.25),2,.0,.04,.048,arco=(17,17),NA=34,barra=("ouro",.10)); s.cinto(.834,"couro",.042,"ouro",None,.044)
    bolsa(s,-42); frasco(s,48,"gema_l",.75); s.botas(.25,"bota",None,True,.026); cajado_runa(s); brilho(s,"mag" if fem else "orbe","luz_l",.10 if fem else .13); r=fim(g,s,cajado_na_mao(PAR(),dz),cajado_na_mao(AND(),dz,.10,-76,.03),[k|dict(pg=1) for k in (cajado_na_mao(G_magia(),dz) if fem else G_bate(1.52+dz))]); capa_fora(s); return r
def anao_ff(): return anao_f(True,"anao_ff")
def anao_b(fem=False,nome="anao_b"):
    g,s,pele=base(nome,"anao",fem); dz=g.dz; cab="cab_l" if fem else "cab_n"; calca(s,"marrom",.22); tunica(s,"creme",manga=.72); colete(s,"pano",.84,1.33,e=.030,reb="ouro")
    if fem: C=mulher(s,1.28,1.545,pele,"iris_v",cab); cabeleira(s,C,cab,franja=0); nuca(s,C,cab,.10); [tranca(s,[C.p(sg*.140,-.040,-.03),C.p(sg*.160,-.085,-.14),C.p(sg*.145,-.120,-.26)],cab,.034,fim="ouro") for sg in(-1,1)]
    else:
        C=rosto(s,1.34,1.515,pele,"anao",sob=cab); cabeleira(s,C,cab,franja=0); nuca(s,C,cab,.10); barba(s,C,cab,1.05,metal="ouro"); s.bola(C.p(.057,-.158,.012),(.044,.018,.040),"escuro","Head",h=.005); [s.tubo([C.p(*p) for p in L_],[.008]*3,"escuro","Head",h=.004) for L_ in(((.075,-.158,.03),(.112,-.110,.055),(.140,-.03,.075)),((.03,-.172,.03),(-.03,-.166,.060),(-.10,-.120,.085)))]
    tricornio(s,C,"bota","ouro","pano" if not fem else "azul"); s.correia(False,"couro",.040,"ouro",e=.044)
    for i in range(5): z_=1.00+.055*i; c=s.frente((z_-1.105)*1.02,z_+dz,.066); s.tubo([c+A_(0,0,-.030),c+A_(0,0,.026)],[.017,.017],"madeira","spine_02",h=.005); s.bola(c+A_(0,0,.032),(.018,.018,.010),"ouro","spine_02",h=.005)
    s.bracad(.690,.835,"pano","ouro",e=.030); luvas(s,"couro",.840,.010); s.saiote("pano",.820,lambda f:.42,13,.05,.080,.030,arco=(322,-38),barra=("ouro",.07),NR=30,seg=.6); s.cinto(.836,"couro",.044,"ouro",None,.046,1.2)
    c=s.frente(-.120,.850+dz,.075); s.tubo([c+A_(.045,0,-.10),c+A_(0,-.01,.01)],[.017,.019],"aco","pelvis"); s.tubo([c+A_(0,-.01,.01),c+A_(-.02,-.02,.06),c+A_(-.065,-.02,.085)],[.022,.020,.026],"madeira","pelvis"); s.bola(c+A_(-.075,-.02,.088),(.024,.022,.024),"ouro","pelvis",h=.005)
    bolsa(s,60); bolsa(s,-85); s.botas(.27,"bota",None,True,.028); s.pele_m("bota",np.maximum(np.abs(s.b.xyz()[2]-s.Zp(.27))-.030,.02-s.b.xyz()[0]),.050,lado_osso("calf")); bacamarte(s); clarao(s)
    pega=lambda L,bob:[k|dict(md=(-.20,-.20,.80+dz+bob*math.cos(i*1.57)),pg=1,mira=-42,miz=26,duas=-.32,cr=(1.,.5,-.35)) for i,k in enumerate(L)]; return fim(g,s,pega(PAR(),.006),pega(AND(),.025),G_tiro(dz,fem))
def anao_bf(): return anao_b(True,"anao_bf")
# ================================================================ ELFOS
def elfo_cab(s,fem,K,z,cab,iris,curto=True):
    pele="p_elfo"
    if fem: C=mulher(s,K+.04,z+.01,pele,iris,cab,.085); cabeleira(s,C,cab,franja=0); franja_lado(s,C,cab,-1); tiara(s,C,cab,.120,.013,.034); tranca(s,[C.p(-.140,-.030,-.04),C.p(-.155,-.080,-.14),C.p(-.120,-.125,-.27)],cab,.030); nuca(s,C,cab)
    else: C=rosto(s,K,z,pele,"elfo",iris,cab,abre=.85); cabeleira(s,C,cab,franja=0); cachos(s,C,cab,18,.45,.05); franja_lado(s,C,cab,1)
    return C
def elfo_c(fem=False,nome="elfo_c"):
    g,s,pele=base(nome,"elfo",fem,capa=1,mag=1); dz=g.dz; cab="cab_l" if fem else "cab_n"; calca(s,"azul_e",.24); tunica(s,"azul",manga=.62); x,y,z=s.b.xyz(); Z=z-dz; s.pele_m("ouro",np.maximum(np.maximum(np.abs(x-.075+.02*np.sin(Z*30))-.008,y),np.maximum(.86-Z,Z-1.27)),.024); C=elfo_cab(s,fem,1.20,1.560,cab,"iris")
    manto(s,"creme","ouro",.92,.30); s.bracad(.660,.835,"azul","ouro",e=.018); luvas(s,"couro",.845,.010); s.saiote("azul",.805,lambda f:.24+.04*f,13,.10,.055,.026,barra=("ouro",.07)); s.saiote("azul_e",.812,lambda f:.40*(1-abs(f)*.45),2,.0,.03,.040,arco=(17,17),NA=30,barra=("ouro",.12)); s.cinto(.832,"couro",.034,"aco",None,.036,.9); bolsa(s,-50); frasco(s,-26,"gema",.75); lanterna(s,s.na_pele(56,.72+dz,.075)[0],"pelvis",.85); s.botas(.30,"bota",None,True,.020)
    cajado(s,"sol"); brilho(s,"mag" if fem else "orbe","luz_v",.11 if fem else .13); return fim(g,s,PAR(mira=-86),JOG(mira=-62,vento=22),G_magia() if fem else G_ergue(1.52+dz))
def elfo_cf(): return elfo_c(True,"elfo_cf")
def elfo_a(fem=False,nome="elfo_a"):
    g,s,pele=base(nome,"elfo",fem,capa=1); dz=g.dz; calca(s,"preto",.26); tunica(s,"verde_e",manga=.64); colete(s,"marrom",.84,1.27,e=.022,reb=None); s.correia(False,"couro",.028,"aco",e=.036)
    if fem: C=mulher(s,1.24,1.570,pele,"iris_v","cab_n",.085); franja_lado(s,C,"cab_n",1,.150); tranca(s,[C.p(-.120,-.080,-.05),C.p(-.140,-.125,-.16),C.p(-.115,-.150,-.28)],"cab_n",.028)
    else: C=rosto(s,1.20,1.560,pele,"elfo","iris_v","cab_n",abre=.72); mechas(s,[([C.p(a*.05,-.105,.130),C.p(a*.085,-.140,.085),C.p(a*.112,-.128,.030)],[.022,.022,.004]) for a in(-1,-.4,.3,1)],"cab_n","Head")
    manto(s,"verde_e",None,.90,.36,.22,.46,fecho="aco",rasgo=.30); capuz(s,C,"verde_e","verde_c"); s.bracad(.650,.835,"marrom","aco",e=.018); luvas(s,"bota",.845,.010); s.saiote("verde_e",.805,lambda f:.26-.03*f,13,.34,.050,.024); s.cinto(.832,"couro",.034,"aco",None,.036,.9); bolsa(s,-50); frasco(s,-26,"gema",.75); s.botas(.31,"bota",None,True,.018)
    if fem: rolo(s,58)
    else: lanterna(s,s.na_pele(56,.72+dz,.075)[0],"pelvis",.85)
    adaga(s,False,1.1); adaga(s,True,1.1); return fim(g,s,PAR(wa=-10),SPR(wa=-20,vento=34),G_joga(fem))
def elfo_af(): return elfo_a(True,"elfo_af")
def elfo_m(fem=False,nome="elfo_m"):
    g,s,pele=base(nome,"elfo",fem,capa=1); dz=g.dz; calca(s,"calca_h",.26); tunica(s,"verde_c",manga=.66); colete(s,"marrom",.84,1.28,e=.024); C=elfo_cab(s,fem,1.20,1.560,"cab_l" if fem else "cab_r","iris_v")
    manto(s,"creme",None,.84,.30,.20,.40,fecho="couro"); luvas(s,"couro",.660,.016); s.saiote("tunica",.805,lambda f:.22,11,.14,.050,.026); s.saiote("verde_c",.812,lambda f:.36*(1-abs(f)*.45),2,.0,.03,.040,arco=(15,15),NA=28); s.cinto(.832,"couro",.034,"aco",None,.036,.9); bolsa(s,-50); s.botas(.30,"bota",None,True,.020)
    if fem: rolo(s,58)
    else: lanterna(s,s.na_pele(56,.72+dz,.075)[0],"pelvis",.85)
    picareta(s,.96,"gema" if 0 else "aco"); return fim(g,s,PAR(wa=10),JOG(vento=22),G_mina(3,fem))
def elfo_mf(): return elfo_m(True,"elfo_mf")
# ================================================================ GOBLINS
def gob_elmo(s,C):
    X_,Y_,Zc=C.xyz(); k=C.K; c=C.v.copia(np.full_like(C.v.f,.25)); c.elip(C.p(0,.020,.045),[q_*k for q_ in(.144,.154,.120)],.01); fr=np.where(Y_<-.03,.068-Zc,np.where(np.abs(X_)>.10,-.085-Zc,-.070-Zc)); orelha=np.sqrt((Y_-.03)**2+(Zc-.02)**2)-.052; m=np.maximum(fr,np.where(np.abs(X_)>.10,-orelha,-1)); s.vol("couro",c.copia(np.maximum(np.maximum(np.minimum(c.f-.016*k,C.v.f-.018*k),m*k),(np.abs(X_)-.172)*k)),"Head",COURO); s.vol("ferro_e",c.copia(np.maximum(c.f-.028*k,(np.abs(Zc-.080)-.020)*k)),"Head",lambda P,N:.12); s.vol("ferro_e",c.copia(np.maximum(c.f-.026*k,np.maximum((.06-Zc)*k,(np.abs(X_)-.016)*k))),"Head",lambda P,N:.14); s.espinho(C.p(0,.0,.158),(0,-.12,1),.13,.034,"aco","Head"); pregos(s,[(C.p(math.sin(a)*.170,.02-math.cos(a)*.182,.080),0) for a in np.linspace(.3,6.0,9)],.011,"Head","aco")
def gob_g(lan=False,nome="gob_g"):
    g,s,pele=base(nome,"goblin",False); dz=g.dz; calca(s,"calca_e",.24); colete(s,"couro",.83,1.29,e=.024); C=cara_gob(s,1.42,1.490); gob_elmo(s,C); s.ombreira("couro","ferro_e",(-1,1) if not lan else (-1,),(.112,.122,.100),(0,0,0,0,1.4),"aco",None,desc=(0,0,-.01)); s.bracad(.640,.835,"couro","aco",e=.020); s.saiote("couro",.800,lambda f:.17+.07*max(0,f)**4,9,.32,.045,.024); s.cinto(.830,"bota",.040,"aco","aco",.034,1.1); s.botas(.23,"bota",None,True,.026); bolsa(s,60)
    if lan: s.correia(False,"bota",.030,"aco",e=.036); lanca(s); return fim(g,s,PAR(),JOG(wa=-25),G_lanca())
    s.cabo([(0,-.09,0),(0,.11,0)],[.018,.020],"bota"); H,o=s.H(); v=Vol(H+A_(-.10,-.15,-.05),H+A_(.10,-.06,.05),.006,False); v.caixa(H+A_(0,-.10,0),(.062,.016,.026),.004); s.vol("ferro_e",v,o); s.lamina([(-.036,-.11),(-.050,-.34),(-.030,-.47),(.034,-.56),(.052,-.34),(.036,-.11)],(0,1,2),"aco",esp=.018); return fim(g,s,PAR(),JOG(),G_corte(1))
def gob_l(): return gob_g(True,"gob_l")
def gob_f(s,cab,iris,sob,K=1.40):
    C=mulher(s,K,1.545,"p_goba",iris,sob,.03,inc=12); [folhas(s,[(C.p(sg*.118,.020,.000),(sg*1,.30,.34),(sg*.25,-1,.1),.34,.092,-.10,None)],"p_goba","Head",14,9,lambda t,a:.62-.34*(abs(a)<.45)*(t<.75)+.10*t) for sg in(-1,1)]; [s.bola(C.p(sg*.235,.036,-.005),(.013,.013,.013),"ouro","Head",h=.004) for sg in(-1,1)]; return C
def gob_gf():
    g,s,pele=base("gob_gf","goblin",True,tranca_=1); dz=g.dz; calca(s,"calca_e",.24); tunica(s,"farrapo",.80,.34,.014); colete(s,"couro",.83,1.27,e=.026); C=gob_f(s,"cab_n","iris_m","cab_n"); nuca(s,C,"cab_n",.04); gob_elmo(s,C); mechas(s,[([C.p(a*.085,-.120,.066),C.p(a*.110,-.150,.035),C.p(a*.135,-.125,-.02)],[.020,.022,.004]) for a in(-1,-.55,.5,1)],"cab_n","Head"); [tranca(s,[C.p(sg*.130,-.055,-.05),C.p(sg*.150,-.100,-.15),C.p(sg*.130,-.130,-.27)],"cab_n",.030,fim="aco") for sg in(-1,1)]; tranca(s,[C.p(0,.165,-.02),C.p(0,.225,-.13),C.p(0,.240,-.28)],"cab_n",.038,WCAB(s,0,0),fim="aco")
    s.ombreira("couro","ferro_e",(-1,1),(.098,.108,.086),(0,0,0,0,1.2),"aco",None,desc=(-.01,0,-.01)); s.correia(False,"bota",.028,"aco",e=.040); s.bracad(.640,.835,"couro","aco",e=.020); s.saiote("couro",.802,lambda f:.20+.05*max(0,f)**4,9,.32,.050,.024); s.cinto(.832,"bota",.038,"aco","aco",.034); s.botas(.26,"bota",None,True,.024); bolsa(s,58)
    s.cabo([(0,-.09,0),(0,.11,0)],[.018,.020],"bota"); H,o=s.H(); v=Vol(H+A_(-.10,-.15,-.05),H+A_(.10,-.06,.05),.006,False); v.caixa(H+A_(0,-.10,0),(.062,.016,.026),.004); s.vol("ferro_e",v,o); s.lamina([(-.036,-.11),(-.050,-.34),(-.030,-.47),(.034,-.56),(.052,-.34),(.036,-.11)],(0,1,2),"aco",esp=.018); return fim(g,s,PAR(wa=8),SPR(vento=20),[k|dict(ya=a,al=h) for k,a,h in zip(G_corte(0),(0,-30,60,150,240,310,360,372,366,360),(0,0,.05,.10,.10,.05,0,0,0,0))])
def gob_bm():
    g,s,pele=base("gob_bm","goblin",False,capa=1,mag=1); dz=g.dz; calca(s,"roxo",.10); tunica(s,"roxo",manga=.74,W=lambda P,N:WR(P)-.08); colete(s,"couro",.84,1.24,e=.026,reb=None); C=cara_gob(s,1.40,1.490,"olho_a","branco"); manto(s,"roxo",None,.84,.34,.24,.46,fecho=None,rasgo=.30); capuz(s,C,"roxo","ouro"); [s.espinho(s.frente(a,1.265+dz+abs(a)*.5,.046),(a*1.2,-.35,-1),.066,.016,"osso","spine_03") for a in(-.075,-.05,-.025,0,.025,.05,.075)]
    s.bracad(.660,.835,"couro",None,e=.018); s.saiote("roxo",.812,lambda f:.46+.03*f,13,.24,.095,.022,seg=.8); s.saiote("farrapo",.820,lambda f:.36*(1-abs(f)*.4),4,.45,.05,.050,arco=(26,26),NA=50); s.cinto(.836,"couro",.040,"aco",None,.040)
    for a0 in(-42,40): c=s.na_pele(a0,.760+dz,.080)[0]; s.bola(c,(.042,.036,.046),"osso","pelvis",h=.005,sombra=True); [s.bola(c+A_(a,-.032,.004),(.012,.010,.014),"vazio","pelvis",h=.004) for a in(-.017,.017)]
    bolsa(s,-80); cajado(s,"bruxa"); brilho(s,"orbe","cristal",.12); return fim(g,s,PAR(mira=-86),AND(mira=-80,vento=10),[k|dict(al=h) for k,h in zip(G_ergue(1.40+dz),(0,0,.04,.12,.18,.16,0,0,0,0))])
def gob_lf():
    g,s,pele=base("gob_lf","goblin",True,tranca_=1); calca(s,"calca_e",.24); tunica(s,"tunica",manga=.58); colete(s,"couro",.84,1.28,e=.024); C=gob_f(s,"cab_n","iris_m","cab_n"); cabeleira(s,C,"cab_n",franja=7); cachos(s,C,"cab_n",22,1.3,.03); tranca(s,[C.p(.05,.150,.02),C.p(.09,.215,-.09),C.p(.12,.235,-.24)],"cab_n",.036,WCAB(s,0,0)); s.faixas("braco",.640,.835,"faixa",.012,24); luvas(s,"couro",.845,.010); s.saiote("tunica",.805,lambda f:.20,9,.45,.050,.022); s.cinto(.832,"couro",.036,"aco",None,.034); bolsa(s,52); rolo(s,-58); s.botas(.27,"bota",None,True,.024); lanca(s,"aco","pano"); return fim(g,s,PAR(wa=8),SPR(wa=-25,vento=20),G_lanca(True))
def gob_b():
    g,s,pele=base("gob_b","goblin",True,tranca_=1,mag=1); dz=g.dz; calca(s,"verde_e",.10); tunica(s,"verde_e",manga=.80,W=lambda P,N:WR(P)); colete(s,"farrapo",.84,1.22,e=.022,reb=None,costura=False); C=gob_f(s,"cab_n","iris_l","cab_n"); cabeleira(s,C,"cab_n",franja=7); cachos(s,C,"cab_n",30,1.9,.12,WCAB(s,0,0)); [s.tubo([C.p(*p) for p in L_],[.012,.009,.012],"osso","Head") for L_ in(((.02,-.02,.225),(.08,-.0,.240),(.13,.01,.215)),((-.15,-.02,.13),(-.17,.02,.09),(-.175,.05,.04)))]
    [tranca(s,[C.p(sg*.135,-.060,-.04),C.p(sg*.150,-.095,-.15),C.p(sg*.135,-.120,-.27)],"cab_n",.026,fim="osso") for sg in(-1,1)]; [s.espinho(s.frente(a,1.275+dz+abs(a)*.5,.020),(a*1.2,-.35,-1),.060,.014,"osso","spine_03") for a in(-.075,-.05,-.025,0,.025,.05,.075)]
    for sg,L_ in((1,"_l"),(-1,"_r")):    # manga larga
        x0,x1=s.X(.66),s.X(.86); [s.tubo([(sg*(x0+(x1-x0)*t),.065,s.az-.012*t*t*4) for t in(0,.5,1)],[.062,.082,.108],"verde_e","lowerarm"+L_,lambda P,N:WR(P),h=.008)]
    s.saiote("verde_e",.812,lambda f:.50+.03*f,15,.22,.110,.022,seg=.8); s.saiote("farrapo",.820,lambda f:.40*(1-abs(f)*.4),4,.45,.05,.050,arco=(28,28),NA=50); s.cinto(.836,"couro",.036,None,None,.040); c=s.frente(0,.836+dz,.060); s.bola(c,(.042,.024,.044),"osso","pelvis",h=.005,sombra=True); [s.bola(c+A_(a,-.020,.006),(.012,.010,.013),"vazio","pelvis",h=.004) for a in(-.017,.017)]; bolsa(s,-55); rolo(s,-85); q_=s.na_pele(48,.70+dz,.085)[0]; lanterna(s,q_,"pelvis",.8); cajado(s,"bruxa"); brilho(s,"mag","cristal"); return fim(g,s,PAR(mira=-86),AND(mira=-80),G_magia())
def gob_m():
    g,s,pele=base("gob_m","goblin",False,pes="pe"); dz=g.dz; calca(s,"calca_e",.34); C=cara_gob(s,1.40,1.490,"olho_a","branco"); T=[]
    for i in range(9): u=i/8; y_=-.10+.26*u; T.append(([C.p(0,y_,.130+.04*math.sin(u*3.1)),C.p(.015*math.sin(i*2),y_+.01,.215+.04*math.sin(u*3.1)),C.p(.03*math.sin(i*2),y_+.06,.290+.03*math.sin(u*3.1))],[.036,.034,.004]))
    mechas(s,T,"cab_v","Head"); colete(s,"farrapo",.83,1.31,ab=0,e=.024,lado=.27); s.correia(False,"couro",.032,"aco",e=.036); luvas(s,"couro",.660,.014); s.faixas("perna",.10,.24,"couro",.014,26); s.saiote("farrapo",.803,lambda f:.18+.20*max(0,f)**4,9,.45,.045,.026); s.cinto(.830,"bota",.038,"aco",None,.036); bolsa(s,-55); rolo(s,62); lanterna(s,s.na_pele(-20,.70+dz,.090)[0],"pelvis",.9); picareta(s,.94,"ferrugem"); return fim(g,s,PAR(wa=10),JOG(),G_mina(2))
def gob_mf():
    g,s,pele=base("gob_mf","goblin",True,tranca_=1); dz=g.dz; calca(s,"calca_h",.26); tunica(s,"couro",.80,.30,.016); colete(s,"marrom",.84,1.27,e=.028); s.ombreira("couro","bota",(-1,1),(.092,.102,.080),(0,)*5,"aco",None,desc=(-.01,0,-.01)); C=gob_f(s,"cab_v","iris_v","cab_v"); cabeleira(s,C,"cab_v",franja=8,lado=.02); W=WCAB(s,0,0); b=C.p(0,.150,.130); s.bola(b,(.042,.042,.042),"couro","Head"); mechas(s,[([b+A_(dx*.3,dy*.3,0),b+A_(dx*1.5,.080+dy,.050),b+A_(dx*2.4,.150+dy*1.4,-.070),b+A_(dx*2.2+.03*math.sin(i*2),.180+dy*2,-.26-.03*(i%4))],[.024,.042,.040,.005]) for i in range(10) for a,r in[(i*2.4,.055*math.sqrt(i/9))] for dx,dy in[(math.cos(a)*r,math.sin(a)*r)]],"cab_v",W)
    luvas(s,"couro",.660,.014); s.saiote("marrom",.805,lambda f:.17+.20*max(0,f)**6,9,.30,.045,.026); s.cinto(.832,"bota",.036,"aco",None,.036); bolsa(s,-50); rolo(s,-85); c=s.na_pele(22,.755+dz,.070)[0]; [s.espinho(c+A_(a,0,-.03),(a*5,-.1,1),l,.017,"gema","pelvis") for a,l in((0,.105),(-.026,.075),(.026,.080))]; s.botas(.28,"bota",None,True,.022); H,_=s.H(True); lanterna(s,H+A_(0,0,-.15),"hand_l",1.15); picareta(s,.92,"ferrugem"); return fim(g,s,PAR(wa=10),JOG(vento=18),G_mina(2,True))
# ================================================================ HUMANOS
def barba_curta(s,C,mat): X_,Y_,Zc=C.xyz(); s.vol(mat,C.v.copia(np.maximum(C.v.f-(.010+.004*np.sin(X_*120+Zc*60))*C.K,np.maximum(np.maximum((Zc+.048+.5*np.maximum(np.abs(X_)-.03,0)*-.6)*C.K,(Y_-.02)*C.K),-np.maximum(np.abs(X_)/.036,np.abs(Zc+.088)/.014)*.01*C.K+.01*C.K))),"Head",lambda P,N:.12*np.sin(P[:,2]*170+P[:,0]*110))
def hum_cab(s,fem,cab,iris,K=1.30,barb=False,tr=True):
    if fem:
        C=mulher(s,K+.02,1.560,"p_hum",iris,cab); cabeleira(s,C,cab,franja=0); franja_lado(s,C,cab,-1); franja_lado(s,C,cab,1,.165); nuca(s,C,cab,.08)
        if tr: tranca(s,[C.p(.130,.020,.02),C.p(.160,-.040,-.09),C.p(.150,-.095,-.20),C.p(.125,-.120,-.30)],cab,.034)
        return C
    C=rosto(s,K,1.540,"p_hum","humano",iris,cab,abre=.9); cabeleira(s,C,cab,franja=0)
    if barb: barba_curta(s,C,cab)
    return C
def hum_g(fem=False,nome="hum_g"):
    g,s,pele=base(nome,"humano",fem,pele=None if fem else "p_negro"); dz=g.dz; calca(s,"calca_h",.24); cota(s,.54 if fem else .47,.68); colete(s,"marrom",.83,1.29,e=.028); s.correia(False,"couro",.028,"aco",e=.042)
    C=mulher(s,1.30,1.560,pele,"iris","cab_r") if fem else rosto(s,1.28,1.540,pele,"humano",sob="cab_p")
    if fem: tranca(s,[C.p(-.120,-.075,-.06),C.p(-.135,-.120,-.16),C.p(-.110,-.145,-.27)],"cab_r",.030)
    elmo(s,C,face=fem); ombro_aco(s,(.150,.160,.134) if not fem else (.122,.132,.112)); s.bracad(.650,.835,"placa","aco",e=.020); luvas(s,"couro",.840,.010); s.saiote("marrom",.800,lambda f:.17+.04*abs(f),9,.10,.045,.030); s.cinto(.830,"couro",.040,"aco","aco",.040); joelho(s); s.botas(.28,"bota",None,True,.022)
    a=A_(-.10,.215,1.42+dz); R_=lambda p:(a+(b_-a)*p); b_=A_(.14,.225,.92+dz); s.tubo([a,b_],[.030,.022],"pano","spine_03",COURO,h=.006); u=nn(a-b_); s.tubo([a,a+u*.17],[.017,.018],"couro","spine_03"); w=nn(np.cross(u,(0,1,0))); s.tubo([a+u*.02-w*.085,a+u*.02+w*.085],[.016,.016],"aco","spine_03"); s.bola(a+u*.185,.027,"aco","spine_03")
    espada(s,.98 if not fem else .92); return fim(g,s,PAR(),JOG(),G_corte(1) if fem else G_corte(0))
def hum_gf(): return hum_g(True,"hum_gf")
def hum_m(fem=False,nome="hum_m"):
    g,s,pele=base(nome,"humano",fem); dz=g.dz; calca(s,"calca_h",.26); tunica(s,"tunica",manga=.60); C=hum_cab(s,fem,"cab_a" if fem else "cab_l","iris_m"); colete(s,"marrom",.83,1.27 if fem else 1.31,e=.026,costura=False)
    if not fem: cachos(s,C,"cab_l",30,1.25,.06); franja_lado(s,C,"cab_l",1,.176); franja_lado(s,C,"cab_l",-1,.170); s.correia(False,"couro",.028,"aco",e=.040); s.saiote("tunica",.805,lambda f:.18,11,.08,.045,.024); s.faixas("perna",.24,.34,"faixa",.016,30)
    else: s.saiote("tunica",.805,lambda f:.30,13,.06,.070,.022); s.saiote("marrom",.812,lambda f:.27*(1-abs(f)*.15),3,.0,.05,.042,arco=(48,48),NA=60); bolsa(s,52)
    luvas(s,"couro",.665,.016); s.cinto(.832,"couro",.036,"aco",None,.040); rolo(s,-62) ; s.botas(.24,"bota",None,True,.024); q_=s.na_pele(100,.80+dz,.055)[0]; machado(s,.50,osso="pelvis",H=q_+A_(0,0,0)); picareta(s); return fim(g,s,PAR(wa=10),JOG(),G_mina(1,fem))
def hum_mf(): return hum_m(True,"hum_mf")
def hum_a(fem=False,nome="hum_a"):
    g,s,pele=base(nome,"humano",fem,arc=1); dz=g.dz; calca(s,"calca_h",.28); tunica(s,"tunica",manga=.60,e=.018); colete(s,"marrom",.84,1.25 if fem else 1.29,e=.030,reb=None if fem else "aco"); cab="cab_a" if fem else "cab_l"
    C=hum_cab(s,fem,cab,"iris_m") if fem else rosto(s,1.30,1.540,pele,"humano","iris_m",cab,abre=.9)
    if not fem: cabelo_solto(s,C,cab); s.ombreira("couro","bota",(1,),(.118,.126,.100),(0,)*5,"aco",None,desc=(-.01,0,-.01))
    gola(s,"verde_c",.30 if fem else .33); s.correia(not fem,"couro",.030,"aco",e=.044); s.bracad(.620,.835,"couro","aco",e=.024); luvas(s,"bota",.840,.014); s.saiote("tunica",.805,lambda f:.25 if fem else .21,11,.06,.055,.024,barra=("marrom",.10)); s.saiote("marrom",.812,lambda f:.17*(1-abs(f)*.2),3,.0,.04,.042,arco=(50,50),NA=60) if fem else 0
    s.cinto(.832,"couro",.038,"aco",None,.044); bolsa(s,-52); bolsa(s,60); s.botas(.31,"bota",None,True,.026); aljava(s); arco(s); z=1.20+dz
    rep=[k|dict(me=(.30,-.27,.86+dz+.012*math.sin(i*1.05)),cl=(.8,.5,-.5),puxa=.03,fle=1,arco=38,arz=24) for i,k in enumerate(PAR())]
    cor=[k|dict(me=(.36,-.16-.09*math.sin(i*.785),.99+dz+.03*math.cos(i*1.57)),cl=(.8,.6,-.4),arco=28+7*math.sin(i*1.57),arz=16) for i,k in enumerate(JOG(vento=14))]; return fim(g,s,rep,cor,G_flecha(z,fem))
def hum_af(): return hum_a(True,"hum_af")
def hum_f(fem=False,nome="hum_f"):
    g,s,pele=base(nome,"humano",fem,capa=1,mag=1); dz=g.dz; calca(s,"azul_e",.26); tunica(s,"azul_e",manga=.80); colete(s,"marrom",.84,1.27,e=.024,reb=None); C=hum_cab(s,fem,"cab_a" if fem else "cab_n","iris",barb=True)
    if fem: tiara(s,C,"cab_a",.120,.014,.034)
    else: cachos(s,C,"cab_n",20,.55,.05); franja_lado(s,C,"cab_n",1,.172)
    manto(s,"verde_c" if 0 else "verde_e","ouro" if fem else None,.92,.36,.22,.46,fecho="aco"); s.bracad(.660,.835,"marrom",None,e=.022); s.saiote("azul_e",.808,lambda f:(.46 if fem else .32),13,.05,.075,.026,barra=("couro",.06),seg=.85); s.saiote("verde_c",.815,lambda f:(.42 if fem else .30)*(1-abs(f)*.3),2,.0,.04,.044,arco=(18,18),NA=34,barra=("ouro",.10)); s.cinto(.834,"couro",.036,"aco",None,.044)
    c,d=s.na_pele(-48,.74+dz,.070); 
    if fem: s.tubo([c+A_(-.02,0,-.075),c+A_(.02,0,.085)],[.024,.024],"papel","pelvis",lambda P,N:.10*np.sin(P[:,2]*120))
    else: v=Vol(c-.12,c+.12,.006,False); v.caixa(c,(.050,.022,.064),.004,(0,0,-48)); s.vol("couro",v,"pelvis",COURO); v=Vol(c-.12,c+.12,.006,False); v.caixa(c+A_(.008,.0,0),(.052,.014,.056),.003,(0,0,-48)); s.vol("papel",v,"pelvis"); s.bola(c+d*.026,(.014,.012,.016),"gema_a","pelvis",h=.004)
    s.botas(.26,"bota",None,True,.022); cajado(s,"orbe"); brilho(s,"orbe" if fem else "mag","luz_a",.13 if fem else .10); return fim(g,s,PAR(mira=-86),JOG(mira=-64,vento=22),G_ergue(1.52+dz) if fem else G_magia())
def hum_ff(): return hum_f(True,"hum_ff")
