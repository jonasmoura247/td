import numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import corpo as c
from anima import pose
def _caido():
    b=c.abre("k/m2_7.png"); s=c.solido(b); l=np.where(s.sum(1)>8)[0]; x=np.where(s.sum(0)>8)[0]; T=np.zeros((c.CH,c.CW,4),"uint8"); q=np.dstack([b,np.where(s,255,0)]).astype("uint8")[l[0]:l[-1]+1,x[0]:x[-1]+1]
    y=c.OY+62-q.shape[0]; X=c.OX-300; T[y:y+q.shape[0],X:X+q.shape[1]]=q; return c.pixela(T)
_C=None
def quadro(p):
    global _C
    if p.get("caido"):
        if _C is None: _C=_caido()
        return _C
    return c.pixela(c.monta(p))
if __name__=="__main__":
    L=[(n,t) for n,ts in dict(parado=(0,.25,.5,.75),correr=[i/8 for i in range(8)],atacar=(.12,.25,.34,.44,.485,.52,.68,.8,.9),dano=(.16,.4,.72),morrer=(.15,.3,.46,.62,.72,.9)).items() for t in ts]
    with ProcessPoolExecutor(8) as ex: Q=list(ex.map(quadro,[pose(*l) for l in L]))
    W,H=230,205; I=Image.new("RGB",(8*W,4*H),(52,74,66))
    for i,q in enumerate(Q): im=Image.fromarray(q).crop((c.PW//2-115,c.PH-15-H,c.PW//2+115,c.PH-15)); I.paste(im,(i%8*W,i//8*H),im)
    I.save("anim.png"); print(I.size)
