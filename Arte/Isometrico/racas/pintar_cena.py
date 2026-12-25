import numpy as np, json, sys
from PIL import Image
from pintar_fundo import pintar, ruido, I, viz
fr=lambda a:a-np.floor(a)
def onda(x,y,t,s=0):
    x,y=x/t+s*17.3,y/t+s*9.1; a,b=np.floor(x),np.floor(y); u,w=x-a,y-b; u,w=u*u*(3-2*u),w*w*(3-2*w); r=ruido
    return (r(a,b)*(1-u)+r(a+1,b)*u)*(1-w)+(r(a,b+1)*(1-u)+r(a+1,b+1)*u)*w
def celulas(x,y):                                     # lajotas irregulares: distancia ate a emenda e numero da lajota
    a,b=np.floor(x),np.floor(y); d1=np.full(x.shape,9.); d2=d1.copy(); n=np.zeros(x.shape)
    for i in (-1,0,1):
        for j in (-1,0,1):
            d=np.hypot(a+i+.15+.7*ruido(a+i,b+j,1)-x,b+j+.15+.7*ruido(a+i,b+j,2)-y); m=d<d1; d2=np.where(m,d1,np.minimum(d2,d)); n=np.where(m,ruido(a+i,b+j,3),n); d1=np.where(m,d,d1)
    return d2-d1,n
def textura(mat,parte,x,y,z,v,esc,cla,nor,prof):
    H,W=mat.shape; yy,xx=np.mgrid[0:H,0:W]; topo=nor[...,2]>.7
    m=(mat==I["pedra"])|(mat==I["pedraesc"]); f=np.floor(z/.26); u=(x+y)/.52+(f%2)*.5; h,w=fr(z/.26),fr(u); q=ruido(f,np.floor(u),parte); lado=m&~topo&~np.isin(parte,(122,125))
    v[lado]+=((q-.5)*.26)[lado]; esc[lado&((h<.15)|(w<.08))]=1; cla[lado&(h>.80)&(w>.14)&(q>.35)]=1                       # bloco com luz em cima e emenda embaixo
    a=lado&(q>.80)&(np.abs(h-.5+(w-.5)*.9)<.10)&(w>.3)&(w<.8); esc[a]=1; v[m&~lado]+=((ruido(np.floor(x*6),np.floor(y*6),np.floor(z*6))-.5)*.16)[m&~lado]
    for n_,al,la,fo in (("marmore",.36,.8,.10),("basalto",.42,.9,.22)):                                              # blocos maiores por raca
        k=(mat==I[n_])&~topo; f=np.floor(z/al); u=(x+y)/la+(f%2)*.5; h2,w2=fr(z/al),fr(u); q2=ruido(f,np.floor(u),parte); v[k]+=((q2-.5)*fo)[k]; esc[k&((h2<.09)|(w2<.045))]=1; cla[k&(h2>.86)&(w2>.1)&(q2>.4)]=1; a=k&(q2>.86)&(np.abs(h2-.5+(w2-.5)*.9)<.07)&(w2>.3)&(w2<.7); esc[a]=1
    s=m&(z<.12+onda(x+y,z,.6)*.35)&~topo&(parte<200); mat[s]=I["folha"]; v[s]=v[s]*.75; esc[s]=0
    for t_ in ("telha","telhaazul","telhaverde","telhaelfo"):
        m=mat==I[t_]; an=np.floor((x-y)*5.5); v[m]+=((ruido(an,np.floor(z/.2),parte)-.5)*.34)[m]; esc[m&(fr((x-y)*5.5)<.16)]=1
    for n in ("madeira","porta","tronco"): m=mat==I[n]; v[m]+=((ruido(np.floor((x+y)*11),np.floor(z*3),parte)-.5)*.34)[m]
    m=mat==I["porta"]; esc[m&(fr((x+y)*5)<.14)]=1
    m=mat==I["rocha"]; v[m]+=((ruido(np.floor(x*5),np.floor(y*5),np.floor(z*7))-.5)*.16)[m]; a=m&(nor[...,2]>.55)&(onda(x,y,.5,6)>.45); mat[a]=I["capim"]; v[a]=v[a]*.8
    m=mat==I["bandeira"]; v[m]+=(np.sin((x+y)*13)*.16+(z%1-.5)*.1)[m]
    m=mat==I["terra"]; v[m]+=((ruido(xx//3,yy//2)-.5)*.2-.15)[m]
    g=mat==I["grama"]; b=(onda(x,y,1.1)-.5)*1.0+(onda(x,y,.35,3)-.5)*.5+(ruido(xx//3,0*yy)-.5)*.28; lane=np.minimum(np.abs(x),np.abs(y)); longe=np.maximum(np.abs(x),np.abs(y)); d=np.minimum(lane-1.0-b*.6,longe-4.1-b*1.0)
    chao=g&(d<0); r=g&~chao; som=(v<.62)*.24                                                                   # som: sombra das coisas no chao
    e,n=celulas(x/.62,y/.62); laje=chao&(n>.30+.35*(longe>5.2)+.25*(d>-.35))
    v[chao]=(.62+(onda(x,y,.9,5)-.5)*.34-som)[chao]; a=chao&~laje&(xx%4==(yy//2%2)*2)&(yy%2==0); esc[a]=1                 # terra com pontilhado regular
    v[laje]=(.68+(n-.6)*.34-som)[laje]; esc[laje&(e<.10)]=1; cla[laje&(e>=.10)&(e<.24)&(viz(e,-1,0)<.12)]=1; a=laje&(ruido(xx,yy,4)>.975); esc[a]=1; mat[laje&(n>.62)]=I["pedra"]; v[laje&(n>.62)]-=.10
    mat[chao&~laje]=I["terra"]; k=laje&(mat==I["grama"]); mat[k]=I["terra"]
    p=chao&~laje&(ruido(xx//3,yy//2,7)>.985); mat[p]=I["rocha"]; v[p]=np.where(yy%2==0,.8,.45)[p]; b2=chao&(d>-.10); esc[b2]=1
    tom=.50+np.where(onda(x,y,2.4,2)+.25*onda(x,y,.5,4)>.62,.14,0)-som; v[r]=tom[r]
    li=yy//4; cx=xx+(li%2)*4+(ruido(li)*3).astype(int); c8=cx//8; px,py=cx%8,yy%4; vivo=r&(ruido(c8,li,5)>.66)                   # lamina de capim em V
    a=vivo&(((py==0)&((px==1)|(px==5)))|((py==1)&((px==2)|(px==4)))|((py==2)&(px==3))); cla[a]=1; a=vivo&(((py==1)&((px==1)|(px==5)))|((py==2)&((px==2)|(px==4)))|((py==3)&(px==3))); esc[a]=1
    a=r&(d<.12); v[a]+=.16; a=r&(d<.05); v[a]+=.10
    a=vivo&(ruido(c8,li,9)>.955)&(onda(x,y,1.6,8)>.5)&(py<2)&(px>2)&(px<5); mat[a]=I["flor"]; v[a]=np.where((py==0),.9,.45)[a]
    m=(mat==I["folha"])&(parte==121); v[m]+=.08
    m=(mat==I["folha"])|(mat==I["capim"]); v[m]=v[m]*.90-.10; m=mat==I["telha"]; v[m]=v[m]*.88-.04
if __name__=="__main__":
    es=[int(a) for a in sys.argv[1:]] or [0,1,2]; enf=json.load(open("dados/enfeites.json")); info={"enfeites":[],"luzes":[[x,y,1.62] for t,x,y,s in enf if t=="p"]}
    for e in es:
        P=np.load(f"dados/cena{e}.npz")["a"]; im=pintar(P,False,textura,.16,False); par=P[...,1]; c=(par>=100)&(par<200); b=np.zeros_like(c)
        for dy,dx in ((0,1),(0,-1),(-1,0)): b|=viz(c,dy,dx,False)
        o=np.zeros_like(c); d=par>=200
        for dy,dx in ((0,1),(0,-1),(-1,0),(1,0)): o|=viz(d,dy,dx,False)&(viz(P[...,2],dy,dx,999)<P[...,2])
        b&=~c&(par<100); im[b|(o&(par<200))]=(18,12,34,255)
        Image.fromarray(im).save(f"cena{e}.png"); k=im.copy(); k[~(c|b)]=0; Image.fromarray(k).save(f"castelo{e}.png")
        if e==0:
            for i,(t,x,y,s) in enumerate(enf):
                q=(par==200+i)|((par>=300+i*10)&(par<310+i*10))
                if not q.any(): continue
                ys,xs=np.where(q); bb=[int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1]; k=im.copy(); k[~q]=0; Image.fromarray(k[bb[1]:bb[3],bb[0]:bb[2]]).save(f"enf{len(info['enfeites'])}.png"); info["enfeites"].append(dict(x=x,y=y,bb=bb))
            json.dump(info,open("info.json","w"))
    Image.open(f"cena{es[-1]}.png").convert("RGB").save("ver_cena.png")
