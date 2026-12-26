import sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw
from bicho import Bicho
import poses,patas,os,pickle,glob
ALT=dict(lobo=92,formiga=84,aranha=100)
C=poses.C
def pose(n,a,t): return patas.pose(n,a,t) if n in ALT else poses.pose(n,a,t)
def cria(n):                                               # o recorte demora; guarda pronto enquanto o codigo e a arte nao mudam
    c=f"cache/{n}.pkl"; os.makedirs("cache",exist_ok=True); F=["recorte.py","bicho.py"]+(["patas.py"] if n in ALT else ["sem_frente.py","sem_costas.py"])+glob.glob(n+"_*.png")
    if os.path.exists(c) and os.path.getmtime(c)>max(map(os.path.getmtime,F)): return pickle.load(open(c,"rb"))
    b=patas.Patas(n,ALT[n]) if n in ALT else Bicho(n,C[n][0]); pickle.dump(b,open(c,"wb")); return b
L=[("parado",0,0),("correr",.0,0),("correr",.25,0),("correr",.5,0),("atacar",.3,0),("atacar",.44,0),("atacar",.52,0),("morrer",.6,0),("parado",0,1),("correr",.125,1),("correr",.6,1),("atacar",.44,1),("atacar",.52,1)]
def um(n):
    b=cria(n); W,H=150,165; I=Image.new("RGB",(W*len(L),H),(70,110,62))
    for i,(a,t,c) in enumerate(L):
        p=pose(n,a,t); im=Image.fromarray(b.quadro(p,bool(c))); y=int(p["y"]/b.K); I.paste(im,(i*W+W//2-b.PW//2-6,H-14-(b.PH-20)+y),im)
    ImageDraw.Draw(I).text((4,2),n,fill="white",font_size=16); return I
if __name__=="__main__":
    out,*ns=sys.argv[1:]
    with ProcessPoolExecutor(6) as ex: Q=list(ex.map(um,ns))
    I=Image.new("RGB",(Q[0].width,sum(q.height for q in Q))); y=0
    for q in Q: I.paste(q,(0,y)); y+=q.height
    I.save(out)
