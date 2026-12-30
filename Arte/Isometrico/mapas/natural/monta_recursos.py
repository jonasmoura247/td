"""pecas do recursos.py -> Resources/Recursos/{mundo}.png + .json. monta_recursos.py pasta_dos_renders Assets"""
import sys,os,json,numpy as np
from PIL import Image
O,A=sys.argv[1:3]; os.makedirs(A+"/Resources/Recursos",exist_ok=True)
for m in("natural","gelo","magma","deserto","sombria"):
    F=np.array(Image.open(f"{O}/{m}.png").convert("RGBA")); P=json.load(open(f"{O}/{m}_pe.json")); C=[]
    for n,(X,Y) in P.items():
        X,Y=round(X),round(Y)
        if n=="pedra":                                       # vira o simbolo do trabalhador elfo na barra
            q=F[Y-70:Y+30,X-50:X+50]; r,c=np.nonzero(q[...,3]); q=Image.fromarray(q[r.min():r.max()+1,c.min():c.max()+1])
            for t in(46,41): e=min(1,t/max(q.size)); w=q.resize((round(q.width*e),round(q.height*e)),0); i=Image.new("RGBA",(t,t)); i.paste(w,((t-w.width)//2,(t-w.height)//2)); i.save(f"{A}/Resources/Hud/ElfoMineiro_{t}.png")
            print("pedra",q.size); continue
        mina=n.startswith("mina"); x0,x1=(X-168,X+168) if mina else (X-118,X+218); x0=max(0,x0); q=F[Y-233:Y+(110 if mina else 63 if n in("toco","lenha") else 95),x0:x1]; r,c=np.nonzero(q[...,3]); a=q[r.min():r.max()+1,c.min():c.max()+1]
        C.append((n.replace("arvore_","arvore_q"),a,X-x0-c.min(),233-r.min()))
    C.sort(key=lambda t:-t[1].shape[0]); x=y=h=0; L=[]
    for n,a,px,py in C:
        if x+a.shape[1]+2>1024: x=0; y+=h+2; h=0
        L.append((n,a,px,py,x,y)); x+=a.shape[1]+2; h=max(h,a.shape[0])
    G=np.zeros((y+h,1024,4),"uint8")
    for n,a,px,py,x,y in L: G[y:y+a.shape[0],x:x+a.shape[1]]=a
    assert set(np.unique(G[...,3]))<={0,255}; Image.fromarray(G).save(f"{A}/Resources/Recursos/{m}.png",optimize=True)
    json.dump(dict(pixelsPorUnidade=32,sprites=[dict(nome=n,x=int(x),y=int(y),w=a.shape[1],h=a.shape[0],pivoX=float(px),pivoY=float(py)) for n,a,px,py,x,y in sorted(L,key=lambda t:t[0])]),open(f"{A}/Resources/Recursos/{m}.json","w",newline="\n"),separators=(",",":")); print(m,G.shape,len(L))
