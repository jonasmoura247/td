import sys,colorsys,importlib,numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw
import recorte as r
def um(x):
    mod,n=x; m=importlib.import_module(mod); f,t=m.V[n]; s=m.BASE|t; a=r.abre(f+".png"); M,lum=r.rotula(a,s); c=(a[2::4,2::4]*.45).astype(float)
    for i,k in enumerate(s): c[M[k]]+=np.array(colorsys.hsv_to_rgb((i*.382)%1,.9,1))*140
    im=Image.fromarray(np.clip(c,0,255).astype("uint8")).resize((640,640),0); d=ImageDraw.Draw(im)
    for k,L in s.items():
        for p in L: d.line([(x*.625,y*.625) for x,y in p],fill="white",width=2)
        if L: d.text((L[0][0][0]*.625,L[0][0][1]*.625),k,fill="yellow",font_size=16)
    d.text((5,5),n,fill="white",font_size=24); return im
if __name__=="__main__":
    mod,out,*ns=sys.argv[1:]
    with ProcessPoolExecutor(6) as ex: Q=list(ex.map(um,[(mod,n) for n in ns]))
    I=Image.new("RGB",(1920,640*((len(Q)+2)//3)))
    for i,q in enumerate(Q): I.paste(q,(i%3*640,i//3*640))
    I.save(out)
