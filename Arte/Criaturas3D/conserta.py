# refaz com tela maior so os quadros cortados; os outros ganham borda transparente (mesmo chao)
import glob,os,subprocess,sys,numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
P=40
def cortados(d):
    c=set()
    for f in glob.glob(d+"/*.png"):
        a=np.asarray(Image.open(f))[...,3]>0
        if a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any(): c.add(os.path.basename(f)[:-4])
    return c
def faz(n):
    c=cortados(f"novos/px_{n}")
    if not c: return n,"ok"
    ja=(Image.open(glob.glob(f"novos/px_{n}/*.png")[0]).height-(344 if n in("harpia","fada") else 312))//2   # folga que ja tem
    for g in glob.glob(f"novos/*_{n}_m/*"): os.remove(g)
    q=",".join(sorted({str(int(x[1:3])) for x in c},key=int)); d=",".join(sorted({x[-1] for x in c}))
    e=dict(os.environ,FOLGA=str(ja+P),SUF="_m",SEM="1"); r=subprocess.run(["C:/Program Files/Git/bin/bash.exe","um.sh",n,q,d],env=e,capture_output=True,text=True).stdout
    for p,b,k in(("px","4",P),("pj","10",P*4//10)):
        subprocess.run([sys.executable,"acaba.py",f"novos/t_{n}_m",f"novos/{p}_{n}_m"],env=dict(e,BLOCO=b),check=True)
        novo={os.path.basename(f):Image.open(f).convert("RGBA") for f in glob.glob(f"novos/{p}_{n}_m/*.png")}; assert novo,r
        for f in glob.glob(f"novos/{p}_{n}/*.png"):
            s=Image.open(f).convert("RGBA"); s.load(); W=next(iter(novo.values())).size
            t=Image.new("RGBA",W); t.paste(s,(k,k)); b_=os.path.basename(f); (novo[b_] if b_[:-4] in c else t).save(f)
    return n,q,"ainda cortados",sorted(cortados(f"novos/px_{n}"))
if __name__=="__main__":
    with ThreadPoolExecutor(2) as x:
        for r in x.map(faz,sys.argv[1:]): print(*r,flush=True)
