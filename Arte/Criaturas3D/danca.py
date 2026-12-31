"""a comemoracao de cada classe: 12 quadros, de frente. faz.py com DANCA=1 usa isto no lugar das poses do personagem.
md/me = onde vai a mao direita/esquerda (x, y para a frente negativo, altura); mira = arma (-90 para cima, 0 para a frente); ya = giro; al = pulo"""
import math
from corpo3 import q
N=12
def lista(f): return [f(i,2*math.pi*i/N) for i in range(N)]
s_,c_=math.sin,math.cos
def pulo(t,h=.16,v=1): return h*max(0,s_(t*v))
def guerreiro(dz):            # espada para o ceu, pulando, com o punho esquerdo
    def f(i,t): u=max(0,s_(2*t)); return q("Jump_Loop" if u>.3 else "Crouch_Idle_Loop" if s_(2*t)<-.4 else "Idle_Loop",4+i,fase=i/N,al=.22*u,ya=20*s_(t),rola=-7*s_(t),md=(-.26,-.10,1.62+dz+.22*u),mira=-90,miz=0,cr=(.9,.2,-.4),me=(.34,-.26,1.10+dz+.55*u),cl=(.9,.3,-.5),nuca=-16)
    return lista(f)
def arqueiro(dz):             # arco no alto e rodopio, com a outra mao na cintura
    return lista(lambda i,t:q("Walk_Loop",i*32/N,fase=i/N,ya=30*i,al=pulo(t,.07,2),me=(.24,-.08,1.78+dz+.05*s_(2*t)),cl=(.8,.3,-.4),arco=-90,arz=0,md=(-.30,-.06,.98+dz),cr=(1.,.5,.1),vento=16))
def mago(dz):                 # flutua com o cajado no alto e a luz acesa
    return lista(lambda i,t:q("Jump_Loop",6,fase=i/N,al=.22+.09*s_(t),ya=14*s_(t),md=(-.34,-.12,1.62+dz+.06*s_(t)),mira=-90,miz=0,cr=(.9,.4,-.5),me=(.42,-.10,1.45+dz-.12*s_(t)),cl=(.8,.4,-.6),orb=1.+.4*s_(t),mag=1.+.4*s_(t),vento=16+8*s_(t)))
def gob_guerreiro(dz):        # doido: pula de um pe para o outro e sacode os dois bracos
    return lista(lambda i,t:q("Jog_Fwd_Loop",i*22/N,fase=i/N,al=.05+pulo(2*t,.12),rola=13*s_(t),ya=16*s_(t),md=(-.34,-.12,1.50+dz+.22*s_(2*t)),mira=-90+34*s_(2*t),miz=0,cr=(.9,.3,-.4),me=(.36,-.12,1.50+dz-.22*s_(2*t)),cl=(.9,.3,-.4)))
def gob_lanceiro(dz):         # roda em volta da lanca fincada, levantando os joelhos
    return lista(lambda i,t:q("Jog_Fwd_Loop",i*44/N%22,fase=i/N,ya=-30*i,al=pulo(2*t,.06),md=(-.34,-.30,1.12+dz),mira=-90,miz=0,cr=(.9,.5,-.5),me=(.46,.02,1.52+dz+.10*s_(2*t)),cl=(.8,.4,-.5),rola=6))
def gob_bruxo(dz):            # danca de xama: agachado, vai e volta, cajado chacoalhando
    return lista(lambda i,t:q("Crouch_Fwd_Loop",i*30/N,fase=i/N,ya=34*s_(t),pi=7+7*c_(2*t),al=pulo(2*t,.05),md=(-.36,-.30,1.20+dz+.16*s_(2*t)),mira=-86+18*s_(2*t),miz=0,cr=(.9,.5,-.5),me=(.44,-.26,1.20+dz-.20*s_(2*t)),cl=(.9,.3,-.4),orb=.7+.5*s_(2*t),mag=.7+.5*s_(2*t)))
def assassino(dz):            # pirueta com as duas adagas abertas
    def f(i,t):
        u=max(0,s_(t)); w=(i-6)/6*2*math.pi if i>6 else 0; b=s_(w)   # depois da pirueta, uma adaga sobe e a outra desce
        return q("NinjaJump_Idle_Loop" if u>.2 else "Crouch_Idle_Loop" if i in(6,7,11,0) else "Walk_Loop",6+4*(i>6)*(i-6),fase=i/N,ya=60*i if i<=6 else 360+26*b,rola=10*b,al=.34*u+.05*abs(b),md=(-.52+.14*(u<.2),-.10,1.34+dz+.34*b),me=(.52-.14*(u<.2),-.10,1.34+dz-.34*b),cr=(.6,.6,-.4),cl=(.6,.6,-.4),vento=24*u)
    return lista(f)
def elfo_mago(dz):            # reverencia elegante, depois ergue o cajado aceso
    def f(i,t):
        u=(1-c_(t))/2; return q("Idle_Loop",i*5,fase=i/N,pi=20*(1-u)-4*u,ya=-10+20*u,md=(-.36,-.18,1.10+dz+.56*u),mira=-88,miz=0,cr=(.9,.5,-.5),me=(.50-.36*(1-u),-.10-.22*(1-u),1.05+dz+.50*u),cl=(.8,.4,-.5),orb=1.4*u,mag=1.4*u,vento=10)
    return lista(f)
def anao_guerreiro(dz):       # bate os pes, pesado, e soca o peito
    return lista(lambda i,t:q("Crouch_Idle_Loop" if c_(2*t)<0 else "Walk_Loop",i*32/N,fase=i/N,rola=14*s_(t),al=.05*max(0,c_(2*t)),md=(-.44,-.16,1.12+dz+.10*s_(t)),mira=-78,miz=0,cr=(.9,.5,-.5),me=(.10+.16*max(0,s_(2*t)),-.30,1.16+dz),cl=(1.,.2,-.3),nuca=-14))
def bucaneiro(dz):            # tiro para o alto e gingado
    def f(i,t): b=i in(3,4,9,10); return q("Walk_Loop",i*32/N,fase=i/N,rola=9*s_(t),pi=-6*b,al=.06*b,pg=1,md=(-.40,-.14,1.22+dz-.10*b),mira=-80,miz=0,duas=-.32,cr=(1.,.5,-.35),orb=1.1 if i in(3,9) else 0,nuca=-18)
    return lista(f)
def anao_mago(dz):            # jiga: pula trocando as pernas e o cajado bate no chao
    return lista(lambda i,t:q("Jog_Fwd_Loop",i*22/N,fase=i/N,al=.03+.12*abs(s_(t)),ya=20*s_(t),pg=1,md=(-.48,-.18,.82+dz+.24*abs(s_(t))),mira=-88,miz=0,cr=(.9,.5,-.5),me=(.34,-.06,1.02+dz+.40*abs(s_(t))),cl=(1.,.3,-.2),orb=1.2*abs(s_(t)),mag=1.2*abs(s_(t)),rola=-8*s_(t)))
def mineiro(dz):              # rebolado com a picareta subindo e descendo
    return lista(lambda i,t:q("Dance_Loop",i*24/N,fase=i/N,rola=7*s_(t),md=(-.38,-.18,1.40+dz+.18*s_(2*t)),mira=-90+22*s_(t),miz=0,cr=(.9,.5,-.5),me=(.38,-.16,1.40+dz-.18*s_(2*t)),cl=(.9,.5,-.5)))
def lenhador(dz):             # agacha e levanta com o machado atravessado acima da cabeca
    def f(i,t): u=(1+c_(2*t))/2; return q("Crouch_Idle_Loop" if u<.45 else "Idle_Loop",5,fase=i/N,ya=18*s_(t),al=.05*u,md=(-.36,-.12,1.40+dz+.36*u),mira=0,miz=88,cr=(.9,.3,-.5),me=(.36,-.12,1.40+dz+.36*u),cl=(.9,.3,-.5),nuca=-14)
    return lista(f)
def pedreiro(dz):             # mineiro elfo: gira devagar com a pedra de luz no alto
    return lista(lambda i,t:q("Walk_Formal_Loop",i*32/N,fase=i/N,ya=30*i,al=.10+.06*s_(2*t),md=(-.18,-.12,1.72+dz),mira=-88,miz=0,cr=(.8,.5,-.6),me=(.18,-.12,1.66+dz),cl=(.8,.5,-.6),orb=1.2+.3*s_(2*t),mag=1.2+.3*s_(2*t),vento=20))
def pirata(dz):               # hornpipe: braco cruzado, pernas pulando, arma no alto
    return lista(lambda i,t:q("Jog_Fwd_Loop",i*22/N,fase=i/N,al=.02+pulo(2*t,.10),ya=24*s_(t),md=(-.36,-.12,1.66+dz+.08*s_(2*t)),mira=-90+20*s_(t),miz=0,cr=(.9,.3,-.4),me=(-.02,-.30,1.12+dz),cl=(1.,.1,-.3),nuca=-10))
DE=dict(hum_g=guerreiro,hum_a=arqueiro,hum_f=mago,gob_g=gob_guerreiro,gob_l=gob_lanceiro,gob_b=gob_bruxo,elfo_a=assassino,elfo_c=elfo_mago,elfo_x=pedreiro,anao_g=anao_guerreiro,anao_b=bucaneiro,anao_f=anao_mago,pir=pirata)
def da(nome):
    p=nome.split("_"); k="_".join(p[:2]); 
    if p[0].startswith("pir"): return pirata
    if p[0]=="mer": return lambda dz:[k|dict(guarda=True,esc_m=(.16,-.72,-.44)) for k in pirata(dz)]   # mesma pose com e sem escudo
    if p[1][0]=="w": return (lambda dz: lenhador(dz+.14)) if p[0]=="elfo" else lenhador   # o elfo tem o rosto mais alto: sem isto o machado tapa os olhos
    if k not in DE and p[1][0]=="m": return mineiro
    return gob_bruxo if k=="gob_bm" else next(DE[k[:n]] for n in(len(k),-1,-2) if k[:n] in DE)
