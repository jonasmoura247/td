"""O que os chefes do Natural largam na estrada: o ovo da Formiga Rainha e o ninho da Rainha Vespa. Inteiro no osso fx1; os cacos em fx2.. so aparecem quebrados"""
from c16 import *
from novo import tela,roda2,so_fx
CACOS=3
def largado(nome,faz,mat,pinta,oco,altura,raio,chao,cor_fagulha):
    A=[2*math.pi*k/CACOS+.5 for k in range(CACOS)]; J=[("fx1",None,(0,0,.02))]+[(f"fx{k+2}",None,(math.sin(a)*raio*.75,-math.cos(a)*raio*.75,.04)) for k,a in enumerate(A)]+[("base",None,(0,0,0))]
    g,s=esq(nome,J,84,tela(0,300)); v=faz(); s.vol(mat,v,"fx1",pinta); x,y,z=v.xyz(); o=v.copia(v.f); o.elip((0,0,altura*.5),oco,.004,(0,0,0),True)
    ang=np.arctan2(x,-y)
    for k,a in enumerate(A):
        d=np.abs((ang-a+math.pi)%(2*math.pi)-math.pi); r=np.sqrt(x*x+y*y); c=o.copia(np.maximum(np.maximum(o.f,(d-math.pi/CACOS)*np.maximum(r,.03)+.008),z-altura*(.80-.10*k)-.045*np.abs(((z*0+ang*4)%2)-1)).astype(np.float32)); s.vol(mat,c,f"fx{k+2}",pinta)
    chao(s); s.fecha(); g.fio=((0,-.3,0),(0,0,0)); fx1=("fx1",); fc=tuple(f"fx{k+2}" for k in range(CACOS))
    def F(ro=0,pi=0,esc=1.,al=0,**k): return dict(p={"fx1":(pi,ro,0)},esc=esc,al=al,fx=fx1,**k)
    def Q(k,sobe=0): return dict(p={f"fx{i+2}":(*[math.degrees(e) for e in Matrix.Rotation(math.radians(84*k),3,V((math.cos(a),math.sin(a),0))).to_euler("XYZ")],math.sin(a)*.05*k,-math.cos(a)*.05*k,sobe) for i,a in enumerate(A)},fx=fc)
    ID=[F(esc=1+.018*sn(i*math.pi/3)) for i in range(6)]; AN=[F(esc=1+.018*sn(i*math.pi/4)) for i in range(8)]
    AT=[F(5),F(-7),F(8,3),F(-10,-3),F(11,4,1.03),F(-12,-4,1.04),F(12,3,1.05),F(-9,0,1.07),F(6,0,1.05),F(0)]
    MO=[F(9,-6),F(-10,5,.97),Q(.10,.03),Q(.30,.07),Q(.55,.05),Q(.80,.01),Q(.95),Q(1)]+[Q(1) for _ in range(4)]
    EFE[nome]=lambda s_,g_,arm,i:fagulhas(g_,[material(m) for m in cor_fagulha],26,.06,(.3,.9),.25,1.2,.055,2.4,.6,.25,fino=.4) if i>=2 else None
    [m.update(t=max(0,.1*(i-2))) for i,m in enumerate(MO)]; return roda2(g,s,ID+AN+AT+MO)
def ovo():
    def faz(): v=Vol((-.36,-.36,-.02),(.36,.36,.86),.0085,False); v.elip((0,0,.36),(.265,.265,.36),.02); v.elip((0,0,.50),(.205,.205,.30),.10); v.f=np.maximum(v.f,-v.xyz()[2]).astype(np.float32); return v
    def chao(s):
        w=Vol((-.55,-.55,-.02),(.55,.55,.10),.011,False); [w.elip((math.sin(a)*r,math.cos(a)*r,0),(t,t*.9,.040),.05) for a,r,t in((0,0,.33),(.6,.26,.15),(2.4,.27,.17),(4.1,.28,.14),(5.3,.25,.16))]; w.f=np.maximum(w.f,-w.xyz()[2]).astype(np.float32); s.vol("mel",w,"base",lambda P,N:.12*ruido(P,(12,12,12),4))     # gosma que segura o ovo no chao
    veia=lambda P,N:.09*ruido(P,(10,10,10),1)+.16*N[:,2]-.30*(np.abs(np.sin(P[:,2]*9+2.2*np.sin(np.arctan2(P[:,1],P[:,0])*2+P[:,2]*5)))<.13)
    return largado("ovo",faz,"ovo",veia,(.215,.215,.30),.76,.27,chao,("mel","ovo"))
def ninho():
    furos=[(a,z,r) for a,z,r in((.2,.56,.068),(1.1,.36,.060),(1.7,.66,.058),(2.6,.50,.068),(3.4,.30,.058),(4.0,.62,.062),(4.9,.42,.068),(5.7,.70,.052),(5.6,.28,.054),(2.1,.20,.050))]
    def faz():
        v=Vol((-.46,-.46,-.02),(.46,.46,1.04),.0098,False); v.elip((0,0,.44),(.340,.340,.46),.02); X,Y,Z=v.xyz(); v.f=(v.f+.024*np.abs(np.sin(Z*27))).astype(np.float32); R_=lambda z:.340*math.sqrt(max(0,1-((z-.44)/.46)**2))
        for a,z,r in furos: v.elip((math.sin(a)*R_(z),-math.cos(a)*R_(z),z),(r*1.35,r*1.35,r*1.2),.004,(0,0,0),True)
        v.f=np.maximum(v.f,-Z).astype(np.float32); return v
    def chao(s):
        w=Vol((-.60,-.60,-.02),(.60,.60,.12),.012,False); [w.elip((math.sin(a)*r,math.cos(a)*r,0),(t,t*.9,.045),.05) for a,r,t in((0,0,.38),(.9,.30,.16),(2.8,.31,.18),(4.4,.32,.15),(5.6,.30,.15))]; w.f=np.maximum(w.f,-w.xyz()[2]).astype(np.float32); s.vol("mel",w,"base",lambda P,N:.12*ruido(P,(12,12,12),4))     # cera derretida
    return largado("ninho",faz,"favo",lambda P,N:.16*np.sin(P[:,2]*54)+.08*ruido(P,(14,14,14),2),(.270,.270,.38),.90,.34,chao,("mel","favo"))
