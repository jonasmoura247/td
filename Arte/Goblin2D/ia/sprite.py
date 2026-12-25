"""Imagem da IA -> sprite: sem fundo, na grade, paleta curta, alfa so 0 ou 255."""
import sys
import numpy as np
from PIL import Image
def sprite(arq, altura, cores=32):
    a=np.asarray(Image.open(arq).convert("RGB")).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    solido=~(np.minimum(r,b)-g>45)
    ys,xs=np.where(solido); 
    lin=np.where(solido.sum(1)>6)[0]; col=np.where(solido.sum(0)>6)[0]
    y0,y1,x0,x1=lin[0],lin[-1]+1,col[0],col[-1]+1
    a,s=a[y0:y1,x0:x1],solido[y0:y1,x0:x1]; k=(y1-y0)/altura; w=round((x1-x0)/k)
    # paleta com peso de raiz: cor rara (olho vermelho) tambem ganha vaga
    u,n=np.unique(a[s]//8,axis=0,return_counts=True); u=np.repeat(u*8+4,np.ceil(np.sqrt(n)).astype(int),0).astype("uint8")
    p=Image.fromarray(u[None]).quantize(cores,method=Image.Quantize.MEDIANCUT,dither=0)
    pal=np.array(p.getpalette()[:cores*3]).reshape(-1,3); idx=((a[:,:,None]-pal)**2).sum(3).argmin(2)
    lum=pal@[.3,.59,.11]; out=np.zeros((altura,w,4),"uint8")
    for y in range(altura):
        for x in range(w):
            c=np.s_[int(y*k):max(int((y+1)*k),int(y*k)+1),int(x*k):max(int((x+1)*k),int(x*k)+1)]
            m=s[c]
            if m.mean()<.5: continue
            n=np.bincount(idx[c][m],minlength=cores).astype(float)
            n*=np.where(lum<45,1.35,1)          # contorno fino nao pode sumir
            out[y,x]=(*pal[n.argmax()],255)
    # so a figura principal: descarta ilhas soltas
    m=out[...,3]>0; rot=np.zeros(m.shape,int); tam=[0]
    for p in zip(*np.where(m)):
        if rot[p]: continue
        tam.append(0); f=[p]; rot[p]=len(tam)-1
        while f:
            y,x=f.pop(); tam[-1]+=1
            for d in ((y+1,x),(y-1,x),(y,x+1),(y,x-1),(y+1,x+1),(y-1,x-1),(y+1,x-1),(y-1,x+1)):
                if 0<=d[0]<m.shape[0] and 0<=d[1]<m.shape[1] and m[d] and not rot[d]: rot[d]=len(tam)-1; f.append(d)
    out[rot!=int(np.argmax(tam))]=0
    assert set(np.unique(out[...,3]))<={0,255}
    return Image.fromarray(out)
if __name__=="__main__":
    I=Image.new("RGB",(1800,1240),(58,84,72))
    for j,h in enumerate((96,150)):
        for i,n in enumerate(("a22","b22","c22")):
            s=sprite(n+".png",h); s.save(f"{n}_{h}.png"); z=600//h; g=s.resize((s.width*z,s.height*z),0); I.paste(g,(i*600+300-g.width//2,10+j*620),g)
    I.save("teste.png")
