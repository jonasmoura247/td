"""tira as pas do moinho dos mapas prontos e monta a folha delas girando. moinho.py 1 3 6 7 8   (depois de campo.py ... moinho e do tinta.py)
Troca so o pedaco em volta do moinho e refaz a sombra com o sombra.py; o _base de f/ fica guardado em _compas."""
import sys,os,json,shutil,numpy as np
from PIL import Image
AQUI=os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI+"/.."); A_=sys.argv[1:]; sys.argv=["sombra.py"]; exec(open("sombra.py",encoding="utf8").read()); _antes=antes; TROCADAS={}
def antes(n): return TROCADAS[n].copy() if n in TROCADAS else _antes(n)
CHATO=("grama","terra","laje","agua","queda","capim","flor","florb","neve","gelo"); LUG=[]
for f in A_:
    B=f"natural/f/c{f}"; N=f"Natural{f}"; o=json.load(open(B+"_moinho_onde.json")); x0,y0,x1,y1=o["area"]
    for s in("base.png","base_z.npy","base_m.npy"): os.path.exists(f"{B}_compas_{s}") or shutil.copy(f"{B}_{s}",f"{B}_compas_{s}")
    b=np.asarray(Image.open(B+"_compas_base.png").convert("RGBA")).copy(); z=np.load(B+"_compas_base_z.npy"); M=np.load(B+"_compas_base_m.npy")
    p=np.asarray(Image.open(B+"_moinho.png").convert("RGBA")); pz=np.load(B+"_moinho_z.npy"); pm=np.load(B+"_moinho_m.npy"); cy,cx=np.mgrid[y0:y1,x0:x1]; ex,ey=o["eixo"]
    perto=((cx-ex)**2+(cy-ey)**2<185**2)|((abs(cx-ex)<170)&(cy>ey)&(cy<y1-4)); d=perto&((p[...,:3]!=b[y0:y1,x0:x1,:3]).any(-1)); fora=~perto&((p[...,:3]!=b[y0:y1,x0:x1,:3]).any(-1)); print(N,"trocados",d.sum(),"diferentes longe do moinho",fora.sum())
    T0=[t[0] for t in json.load(open(B+"_p0.json"))]; T1=[t[0] for t in json.load(open(B+"_moinho.json"))]; assert T0==T1
    b[y0:y1,x0:x1][d]=p[d]; z[y0:y1,x0:x1][d]=pz[d]; M[y0:y1,x0:x1][d]=pm[d]; Image.fromarray(b[...,:3]).save(B+"_base.png"); np.save(B+"_base_z.npy",z); np.save(B+"_base_m.npy",M)
    ch=_antes("Chao"+N); ch[...,:3]=b[...,:3]; TROCADAS["Chao"+N]=ch
    alt=lugar(z[y0:y1,x0:x1].astype("float32"),x0,y0)[2]; alto=(alt>.20)&~np.isin(M[y0:y1,x0:x1],[T0.index(n) for n in CHATO if n in T0]); g=np.zeros((H,W),bool); g[y0:y1,x0:x1]=d; ga=np.zeros((H,W),bool); ga[y0:y1,x0:x1]=alto
    j=folha("Mapa"+N); a=_antes("Mapa"+N); P={q["nome"]:q for q in j["posicoes"]}
    for q in j["sprites"]:
        r=P[q["nome"]]; X,Y=round(r["x"]*32+W/2-q["pivoX"]),round(H/2-r["y"]*32-q["pivoY"])
        if X>x1 or Y>y1 or X+q["w"]<x0 or Y+q["h"]<y0: continue
        s=(slice(Y,Y+q["h"]),slice(X,X+q["w"])); t=a[q["y"]:q["y"]+q["h"],q["x"]:q["x"]+q["w"]]; m=g[s]&(t[...,3]>0); t[m]=np.where(ga[s][m][:,None],b[s][m],0)
    TROCADAS["Mapa"+N]=a; m,claro=mapa(N); LUG.append((f"natural_{f}",o))
    if f==A_[0]:
        F=[]; Q=[np.asarray(Image.open(f"{B}_pas{i}.png").convert("RGBA")).copy() for i in range(12)]; v=np.any([q[...,3]>0 for q in Q],0); r,c=np.nonzero(v); a0,a1,c0,c1=map(int,(r.min(),r.max()+1,c.min(),c.max()+1))
        L=[]; h,w=a1-a0,c1-c0; FO=np.zeros((h*3+4,w*4+6,4),"uint8")
        for i,q in enumerate(Q): q=tinge(q,np.zeros(q.shape[:2],bool),np.zeros(q.shape[:2],bool),claro)[a0:a1,c0:c1]; q[q[...,3]==0]=0; x,y=(i%4)*(w+2),(i//4)*(h+2); FO[y:y+h,x:x+w]=q; L.append(dict(nome=f"pas_{i:02}",x=x,y=y,w=w,h=h,pivoX=round(float(ex-x0-c0),2),pivoY=round(ey-y0-a0,2)))
Image.fromarray(FO).save(OUT+"Moinho.png",optimize=True); json.dump(dict(pixelsPorUnidade=32,sprites=L,posicoes=[dict(nome=n,x=round((o["eixo"][0]-W/2)/32,4),y=round((H/2-o["eixo"][1])/32,4),pe=round((H/2-o["pe"][1])/32-1,4)) for n,o in LUG]),open(OUT+"Moinho.json","w")); print("folha",FO.shape)
