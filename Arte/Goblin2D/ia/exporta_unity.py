"""Goblin 2D -> folha de 8 direcoes do jogo. exporta_unity.py <pasta de saida> [altura em px]"""
import sys, os, importlib.util as u, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import corpo as c, folha_anim as f
from anima import pose
AL=int(sys.argv[2]) if len(sys.argv)>2 else 84
c.K=870/AL; c.PW,c.PH=int(c.CW/c.K)+8,int(c.CH/c.K)+12
T=dict(parado=[i/6 for i in range(6)],correr=[i/8 for i in range(8)],atacar=(.08,.2,.30,.37,.44,.485,.52,.66,.82,.93),morrer=(.10,.26,.40,.5,.62,.72,.765,.9))
ACOES=(("parado",.2),("correr",.072),("atacar",.09),("morrer",.1))
def um(x):
    v,n,t=x; p=pose(n,t); q=f.quadro(p) if p.get("caido") or v=="frente" else c.pixela(c.monta_costas(p)); assert set(np.unique(q[...,3]))<={0,255}
    q=q.copy(); q[...,:3]=np.where(q[...,:3].max(-1,keepdims=True)>40,np.clip(q[...,:3]*1.14,0,255),q[...,:3])   # o mapa e claro; o contorno continua escuro
    assert not (q[0].any() or q[:,0].any() or q[:,-1].any() or q[-1].any()),("cortado",x); return q,p.get("x",0)*.4/c.K,p.get("y",0)/c.K   # no jogo o alvo esta colado: pulo mais curto
def tudo():
    L=[(v,n,t) for v in("frente","costas") for n,_ in ACOES for t in T[n]]
    with ProcessPoolExecutor(8) as ex: Q=list(ex.map(um,L))
    n=len(L)//2; it=[]
    for d,(v,e) in enumerate(((0,0),(0,0),(1,0),(1,0),(1,1),(0,1),(0,1),(0,0))):   # ordem de DirecaoIsometrica; e=espelhado
        for i,(q,x,y) in enumerate(Q[v*n:v*n+n]):
            px=c.PW/2; q=q[:,::-1] if e else q; px=q.shape[1]-px if e else px; it.append((f"d{d}_q{i:02}",q,round(px-(-x if e else x)),round(c.PH-20-y)))
    return it,n
if __name__=="__main__":
    a=os.path.dirname(os.path.abspath(__file__)); r=next(p for p in (a+"/../../Isometrico/racas/exporta_unity.py",a+"/../racas/exporta_unity.py") if os.path.exists(p)); sys.path[:0]=[os.path.dirname(r),os.path.dirname(r)+"/../criaturas"]; s=u.spec_from_file_location("racas_exp",r); B=u.module_from_spec(s); s.loader.exec_module(B); B.OUT=sys.argv[1]
    it,n=tudo(); ac=[]; k=0
    for nome,t in ACOES: ac.append(dict(inicio=k,quantidade=len(T[nome]),tempo=t)); k+=len(T[nome])
    B.junta("GoblinIsometrico",it,quadrosPorDirecao=n,quadroDoGolpe=6,velocidadeDoPasso=3.1,acoes=ac)
    W,H=150,110; I=Image.new("RGB",(12*W,6*H),(70,110,62)); z=0
    for d in (0,2):
        for i in range(n): _,q,px,py=it[d*n+i]; im=Image.fromarray(q); I.paste(im,(z%12*W+W//2-px,z//12*H+H-14-py),im); z+=1
        z+=4
    I.save(a+"/jogo.png")
