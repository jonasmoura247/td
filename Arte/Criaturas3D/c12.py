"""elfos que extraem com magia: pedra runica numa mao, luz na outra (no lugar da picareta)"""
from c5 import *
import pecas; pecas._c3.fotografa=pecas.foto; pecas._c3.efeitos=pecas.efeitos   # c6 a c11 trocam a foto e desligam a pose das maos
MORTES["elfo_x"]=queda("cabeca","recuo","costas"); MORTES["elfo_xf"]=queda("barriga","joelhos","direita")
def pedra(s):
    """pedra bruta com cristais verdes brotando e uma runa acesa; o brilho nasce em volta dela"""
    H,o=s.H(); c=H+A_(0,-.155,0); v=Vol(c-.24,c+.24,.007,False); v.elip(c,(.145,.120,.136),.015); v.caixa(c+A_(.018,.026,-.018),(.108,.080,.102),.03)
    s.vol("bloco",v,o,lambda P,N:.16*ruido(P,(20,20,20),4)-.14*(ruido(P,(38,38,38),7)>.5),.6)
    [s.espinho(c+nn(d)*.080,d,L_,r,"gema",o) for d,L_,r in(((.05,-1,.1),.270,.058),((.75,-.8,.2),.190,.044),((-.7,-.85,-.1),.210,.046),((.1,-.8,.8),.170,.040),((-.1,-.7,-.9),.160,.040))]
    for f_ in(A_(0,0,1),A_(1,0,0),A_(-1,0,0),A_(0,0,-1)):
        q_=c+f_*(.138 if f_[2] else .146); e_=np.cross((0,-1,0),f_); s.tubo([q_+e_*.050+A_(0,.050,0),q_+A_(0,-.020,0),q_+e_*-.050+A_(0,.050,0)],[.015,.016,.015],"luz_v",o,h=.0045,sombra=False)
def orbe_na_pedra(g):
    bpy.context.view_layer.objects.active=g.arm; bpy.ops.object.mode_set(mode="EDIT"); b=g.arm.data.edit_bones["orbe"]; t=V(tuple(g.hd))+V((0,-.50,0)); b.head=t; b.tail=t+V((0,0,.1)); g.J["orbe"]=t.copy(); bpy.ops.object.mode_set(mode="OBJECT")
def leva(L,dz,z,bob,frente=.34): return [k|dict(md=(-.24,-frente,z+dz+bob*math.cos(i*1.57)),mira=-86,miz=0,cr=(.8,.5,-.6),pg=1) for i,k in enumerate(L)]
def G_puxa(dz):
    """ele: ergue a pedra, ela acende, e puxa o minerio de volta para perto"""
    P_=lambda f,x,y,z,m,**k:q("Idle_Torch_Loop",f,**(dict(md=(-x,-y,z+dz),mira=m,cr=(.8,.5,-.6))|k)); return [P_(0,.24,.36,.95,-86),P_(4,.23,.34,1.18,-88,pi=-2,orb=.3),P_(8,.18,.24,1.60,-90,pi=-4,orb=.5),P_(12,.20,.18,1.78,-94,pi=-6,orb=.75),P_(14,.20,.18,1.82,-94,pi=-7,orb=1.,vento=12),P_(18,.20,.28,1.78,-84,av=.03,orb=1.2,vento=18),P_(20,.18,.46,1.56,-56,av=.12,pi=5,orb=1.5,vento=22),P_(24,.18,.44,1.50,-60,av=.10,pi=4,orb=1.2,vento=16),P_(28,.22,.40,1.20,-76,av=.04,orb=.6),P_(32,.24,.36,1.00,-84,orb=.2)]
def G_chama(dz):
    """ela: segura a pedra junto do peito e chama o minerio com a outra mao"""
    return [k|dict(md=(-.25,-.32,.95+dz+.06*(i in(3,4,5,6))),mira=-88,cr=(.8,.5,-.6),pg=1,mag=o) for i,(k,o) in enumerate(zip(G_magia(),(0,.3,.5,.8,1.1,1.3,1.5,1.2,.6,.2)))]
def elfo_x(fem=False,nome="elfo_x"):
    g,s,pele=base(nome,"elfo",fem,capa=1,mag=1); orbe_na_pedra(g); dz=g.dz; calca(s,"calca_h",.26); tunica(s,"verde_c",manga=.66); colete(s,"marrom",.84,1.28,e=.024); C=elfo_cab(s,fem,1.20,1.560,"cab_l" if fem else "cab_r","iris_v")
    manto(s,"creme","verde_c",.84,.30,.20,.40,fecho="gema"); luvas(s,"couro",.660,.016); s.saiote("tunica",.805,lambda f:.22,11,.14,.050,.026); s.saiote("verde_c",.812,lambda f:.36*(1-abs(f)*.45),2,.0,.03,.040,arco=(15,15),NA=28,barra=("ouro",.10)); s.cinto(.832,"couro",.034,"aco",None,.036,.9); bolsa(s,-50); c=s.na_pele(-50,.80+dz,.095)[0]; [s.espinho(c+A_(a,0,.02),(a*5,-.15,1),l,.017,"gema","pelvis") for a,l in((0,.095),(-.028,.070),(.028,.075))]; s.botas(.30,"bota",None,True,.020)
    if fem: rolo(s,58)
    else: frasco(s,56,"gema",.75)
    pedra(s); brilho(s,"mag" if fem else "orbe","luz_v",.10 if fem else .075); return fim(g,s,leva(PAR(),dz,.93,.008),leva(JOG(vento=22),dz,.98,.03,.38),G_chama(dz) if fem else G_puxa(dz))
def elfo_xf(): return elfo_x(True,"elfo_xf")
