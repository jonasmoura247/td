"""vitrine.py Mundo cor saida nome=Titulo ... -> imagem (parado/atacando/morrendo) e video das criaturas"""
import sys,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
M,cor,out=sys.argv[1:4]; C=[a.lstrip("+~").split("=")[:2] for a in sys.argv[4:]]; GR={a.lstrip("+~").split("=")[0] for a in sys.argv[4:] if a[0]=="+"}; VOA={a.lstrip("+~").split("=")[0] for a in sys.argv[4:] if "~" in a[:2]}; TIRO={a.lstrip("+~").split("=")[0]:a.split("=")[2] for a in sys.argv[4:] if a.count("=")>1}   ; F="C:/Users/Jonas/Desktop/Projetos/Jogos/TD/td-visual-novo/TD/Assets/Resources/Hud/Fonte/Jersey10.ttf"; f1,f2=ImageFont.truetype(F,56),ImageFont.truetype(F,110); c0=np.array([int(cor[i:i+2],16) for i in(0,2,4)])
def bala(cor):
    """projetil de pixel: nucleo claro, borda escura e rastro"""
    cor,_,zz=cor.partition(":"); zz=int(zz or 2); e=[tuple(int(h[i:i+2],16) for i in(0,2,4)) for h in cor.split(",")]; o=Image.new("RGBA",(30,20)); d=ImageDraw.Draw(o)
    for i,(x,y,r) in enumerate(((5,4,2),(10,7,3),(15,9,4))): d.ellipse((x-r,y-r,x+r,y+r),fill=e[1])
    d.ellipse((14,4,28,18),fill=e[0]); d.ellipse((16,6,26,16),fill=e[1]); d.ellipse((18,8,25,14),fill=e[2]); return o.resize((30*zz,20*zz),0)
def fundo(w,h):
    r=np.random.default_rng(1).normal(0,1,(h//4,w//4,1)); a=np.clip(c0+np.where(np.abs(r)>1.9,r*6,0),0,255).astype(np.uint8); return Image.fromarray(a).resize((w,h),0).convert("RGBA")
def txt(d,x,y,s,f): d.text((x,y),s,font=f,fill="white",stroke_width=5,stroke_fill=(24,24,40),anchor="mm")
Q={n:[Image.open(f"novos/px_{n}/q{q:02}_d1.png").convert("RGBA") for q in range(36)] for n,_ in C}
def cx(L): b=[f.getbbox() for f in L if f.getbbox()]; return min(x[0] for x in b),min(x[1] for x in b),max(x[2] for x in b),max(x[3] for x in b)
def poe(o,f,x,yb,z,mx=None,base=None):
    b=f.getbbox(); s=f.crop(b); z=min(z,mx/s.width) if mx else z; z=max(1,int(z)); s=s.resize((s.width*z,s.height*z),0); o.alpha_composite(s,(int(x-s.width/2),int(yb-s.height)))
# imagem: grande parado, pequeno andando/atacando/morrendo
W,H=3840,2160; o=fundo(W,H); d=ImageDraw.Draw(o); txt(d,W//2,80,f"Criaturas novas - {M}",f2); cw,ch=W//5,(H-160)//((len(C)+4)//5)
for i,(n,t) in enumerate(C):
    x,y=(i%5)*cw,160+(i//5)*ch; cx_=x+cw//2; d.ellipse((cx_-190,y+585,cx_+190,y+665),fill=tuple(int(v*.72) for v in c0)); poe(o,Q[n][0],cx_,y+640,3,720); txt(d,cx_,y+715,t,f1)
    for k,q in enumerate((8,20,35)):
        f=Q[n][q] if Q[n][q].getbbox() else Q[n][30]; b=f.getbbox(); s=f.crop(b); m=min(1,250/s.width); s=s.resize((int(s.width*m),int(s.height*m)),0) if m<1 else s; o.alpha_composite(s,(int(x+cw*(k+.5)/3-s.width/2),y+ch-20-s.height))
o.convert("RGB").save(f"{out}/{M}_criaturas.png")
# video: 6 pequenos ou 3 grandes por tela
W,H=1920,1080; seq=[*range(6)]*2+[*range(6,14)]*3+[*range(14,24)]*2+[*range(24,36)]+[35]*8; p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","10","-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","17","-r","30",f"{out}/{M}_criaturas.mp4"],stdin=subprocess.PIPE)
pq=[c for c in C if c[0] not in GR]; gr=[c for c in C if c[0] in GR]; np_=-(-len(pq)//max(1,-(-len(pq)//6))); T=[pq[i:i+np_] for i in range(0,len(pq),np_)]+[gr[i:i+3] for i in range(0,len(gr),3)]
for t in T:
    gd=t[0][0] in GR; lin=[t[:3],t[3:]] if len(t)>3 else [t]; pos=[((250,820,1400)[k],0) for k in range(3)] if gd and len(t)==3 else [(int(1920*(k+.5)/len(l_)),j) for j,l_ in enumerate(lin) for k in range(len(l_))]; bg=fundo(W,H); d=ImageDraw.Draw(bg); R=[]
    for (n,nm),(x,l) in zip(t,pos):
        b=cx(Q[n]); z=2; i0=cx(Q[n][:6]); by=(880 if gd else 700) if len(lin)==1 else 475+l*505; R.append((n,z,x-(i0[0]+i0[2])/2*z,by-(95 if n in VOA else 0)-i0[3]*z)); r=min(150,(i0[2]-i0[0])*z*.42); d.ellipse((x-r,by-34,x+r,by+22),fill=tuple(int(v*.72) for v in c0)); txt(d,x,by+62+(70 if n in VOA else 0)*0,nm,f1)
    P={(n,q):Q[n][q].resize((Q[n][q].width*z,Q[n][q].height*z),0) for n,z,_,_ in R for q in range(36)}
    for q in seq:
        o=bg.copy()
        for n,z,x,y in R: g=P[n,q]; x_,y_=int(x),int(y); o.alpha_composite(g.crop((max(0,-x_),max(0,-y_),min(g.width,W-x_),min(g.height,H-y_))),(max(0,x_),max(0,y_)))
        for (n,z,x,y),(x0,l) in zip(R,pos):
            if n in TIRO and 19<=q<=23: b=bala(TIRO[n]); k=q-19; i0=cx(Q[n][20:21]); o.alpha_composite(b,(min(W-b.width-1,int(x+i0[2]*z-30+k*46)),min(H-b.height-1,int(y+(i0[1]*.45+i0[3]*.55)*z-20+k*22))))
        p.stdin.write(o.convert("RGB").tobytes())
p.stdin.close(); p.wait(); print("ok")
