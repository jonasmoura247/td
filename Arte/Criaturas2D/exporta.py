"""Todas as criaturas 2D -> folhas de 8 direcoes do jogo. exporta.py <pasta de saida> [nomes]"""
import sys, os, json, numpy as np, importlib.util as u
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
from folha import cria, pose, ALT
from poses import C
import patas
NOME=dict(orc="Orc",ogro="Ogro",minotauro="Minotauro",golem="Golem",espantalho="Espantalho",amazona="Amazona",pirata="Pirata",chefe="ChefeGoblin",esqueleto="Esqueleto",zumbi="Zumbi",tigre="Tigre",rato="Rato",harpia="Harpia",fada="Fada",lobo="Lobo",formiga="Formiga",aranha="Aranha")
T=dict(parado=[i/6 for i in range(6)],correr=[i/8 for i in range(8)],atacar=(.08,.2,.30,.37,.44,.485,.52,.66,.82,.93),morrer=(.10,.26,.40,.5,.62,.72,.765,.9))
def um(x):
    n,out=x; b=cria(n); Q=[]
    for c in(0,1):
        for a in T:
            for t in T[a]:
                p=pose(n,a,t); q=b.quadro(p,bool(c)).copy(); assert not(q[0].any() or q[:,0].any() or q[:,-1].any() or q[-1].any()),("cortado",n,a,t,c); assert set(np.unique(q[...,3]))<={0,255}
                q[...,:3]=np.where(q[...,:3].max(-1,keepdims=True)>40,np.clip(q[...,:3]*1.14,0,255),q[...,:3]); Q.append((q,p["x"]*.4/b.K,p["y"]/b.K))
        if n not in("harpia","fada"):                          # parado o pe encosta no chao: desce o lado todo se estiver flutuando
            i=len(Q)//(c+1)*c; q,_,y=Q[i]; o=max(0,round(b.PH-20-y)-1-int(np.nonzero(q[...,3].any(1))[0][-1])); Q[i:]=[(q,x,y+o) for q,x,y in Q[i:]]
    k=len(Q)//2; it=[]
    for d,(v,e) in enumerate(((0,0),(0,0),(1,0),(1,0),(1,1),(0,1),(0,1),(0,0))):
        for i,(q,x,y) in enumerate(Q[v*k:v*k+k]): q=q[:,::-1] if e else q; px=q.shape[1]-b.PW/2 if e else b.PW/2; it.append((f"d{d}_q{i:02}",q,round(px-(-x if e else x)),round(b.PH-20-y)))
    if n in ALT: J=patas.JEITO[n]; tp=J["tempo"]; v=.83*J["passo"]/(.55*8*tp)/b.K/32
    else: tp=C[n][4]; L=C[n][3][2]; v=.83*L/(.42*8*tp)/b.K/32 if L else 3.
    ac=[]; z=0
    for a,t in(("parado",.2),("correr",tp),("atacar",.09),("morrer",.1)): ac.append(dict(inicio=z,quantidade=len(T[a]),tempo=t)); z+=len(T[a])
    aqui=os.path.dirname(os.path.abspath(__file__)); r=next(p for p in(aqui+"/../Isometrico/racas/exporta_unity.py",aqui+"/../racas/exporta_unity.py") if os.path.exists(p)); sys.path[:0]=[os.path.dirname(r),os.path.dirname(r)+"/../criaturas"]
    s=u.spec_from_file_location("racas_exp",r); B=u.module_from_spec(s); s.loader.exec_module(B); B.OUT=out; B.junta(NOME[n]+"Isometrico",it,quadrosPorDirecao=k,quadroDoGolpe=6,velocidadeDoPasso=round(v,2),acoes=ac); return n
if __name__=="__main__":
    out=sys.argv[1]; os.makedirs(out,exist_ok=True)
    with ProcessPoolExecutor(6) as ex: print(*ex.map(um,[(n,out) for n in (sys.argv[2:] or NOME)]))
