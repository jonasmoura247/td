"""dancas prontas (novos/px_*_z) -> <Nome>Danca.png/.json, 12 quadros de frente. exporta_danca.py <Assets/Sprites/Isometrico> [nomes]"""
import sys,json,numpy as np
from PIL import Image
from exporta import NOME,PPU,B
def um(n,out):
    w,h,c=json.load(open(f"novos/t_{n}_z/tela.json")); T=[]
    for q in range(12):
        a=np.asarray(Image.open(f"novos/px_{n}_z/q{q:02}_d0.png").convert("RGBA")); assert set(np.unique(a[...,3]))<={0,255} and not(a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any()),("cortado",n,q)
        r,k=np.nonzero(a[...,3]); y0,y1,x0,x1=r.min(),r.max()+1,k.min(),k.max()+1; T.append((a[y0:y1,x0:x1],a.shape[1]/2-x0,(h-h*c)*4/B+(a.shape[0]-round(h*4/B))/2-y0))
    L=max(t[0].shape[1] for t in T)+2; H=max(t[0].shape[0] for t in T)+2; F=np.zeros((H*3,L*4,4),np.uint8); S=[]
    for i,(a,px,py) in enumerate(T): x,y=i%4*L+1,i//4*H+1; F[y:y+a.shape[0],x:x+a.shape[1]]=a; S.append(dict(nome=f"danca{i:02}",x=x,y=y,w=a.shape[1],h=a.shape[0],pivoX=round(float(px),2),pivoY=round(float(py),2)))
    s=f"{out}/{NOME[n]}Danca"; Image.fromarray(F).save(s+".png",optimize=True); json.dump(dict(pixelsPorUnidade=PPU,sprites=S),open(s+".json","w")); return n,NOME[n],F.shape,round(min(t[0].shape[0]-t[2] for t in T),1)
if __name__=="__main__":
    for n in sys.argv[2:] or [n for n in NOME if n.split("_")[0] in("hum","anao","elfo","gob")]: print(*um(n,sys.argv[1]))
