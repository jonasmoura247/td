"""Goblin A recortado em pecas (1024px) e articulado; vira pixel so no fim, numa grade e paleta fixas."""
import math, numpy as np
from PIL import Image, ImageDraw
R=math.radians; CW,CH=1500,1200; OX,OY=700,1040          # tela de montagem; (OX,OY)=chao no centro
K=5.8; PW,PH=CW//6+8,CH//6+7                               # pixels da fonte por pixel do sprite
def abre(f): return np.asarray(Image.open(f).convert("RGB")).astype(int)
def solido(a): return ~(np.minimum(a[...,0],a[...,2])-a[...,1]>45)
A=abre("a22.png"); SOL=solido(A)
def poli(pts): m=Image.new("1",(1024,1024)); ImageDraw.Draw(m).polygon(pts,fill=1); return np.array(m)
def peca(pts,tira=None,fonte=None,capas=()):
    s=A if fonte is None else fonte; m=poli(pts)&solido(s)
    if tira is not None: m&=~poli(tira)
    I=np.zeros((1024,1024,4),"uint8"); I[m]=np.dstack([s,np.full(s.shape[:2],255)])[m]; I=Image.fromarray(I)
    if capas:
        F=Image.new("RGBA",I.size); d=ImageDraw.Draw(F)
        for x,y,r,c in capas:
            if isinstance(r,tuple): d.polygon(r,fill=c)
            else: d.ellipse((x-r,y-r,x+r,y+r),fill=(14,10,20,255)); d.ellipse((x-r+6,y-r+6,x+r-6,y+r-6),fill=c)
        F.alpha_composite(I); I=F
    return I
PEL=(133,158,92,255); PSO=(66,88,112,255); COU=(70,30,36,255); VER=(92,14,34,255)
CAB=[(295,150),(420,45),(520,90),(600,108),(680,180),(745,185),(700,255),(695,380),(655,410),(590,404),(520,378),(476,362),(470,316),(440,316),(380,300),(335,250)]
def cabeca(troca=None):
    a=A.copy()
    if troca:
        b=abre(troca); dy,dx={"k/d1.png":(0,40),"k/a3.png":(4,55)}[troca]; f=poli([(556,240),(676,240),(690,250),(695,330),(700,420),(600,420),(566,396),(552,384),(548,300)]); ys,xs=np.where(f); ys2=np.clip(ys+dy,0,1023); xs2=np.clip(xs+dx,0,1023); v=b[ys2,xs2]; g=lambda q:(q[:,1]>q[:,0]+12)&(q[:,1]>100); v=np.clip(v*(a[ys,xs][g(a[ys,xs])].mean(0)/v[g(v)].mean(0)),0,255); a[ys,xs]=v
    return peca(CAB,fonte=a)
BRP=[(348,352),(400,352),(432,392),(434,440),(402,446),(392,470),(345,500),(252,498),(258,470),(300,430),(340,408)]
P=dict(
 pano=peca([(80,420),(150,330),(165,225),(300,225),(350,285),(470,300),(470,350),(400,375),(350,372),(338,410),(298,432),(262,470),(245,480),(160,520),(80,500)]),
 cab=cabeca(), grito=cabeca("k/a3.png"), dor=cabeca("k/d1.png"),
 tronco=peca([(350,340),(400,318),(470,318),(480,364),(590,404),(634,404),(612,440),(600,490),(580,540),(576,600),(385,600),(395,540),(372,470),(350,410)],capas=[(0,0,((440,330),(560,300),(640,400),(600,440),(480,400)),VER),(0,0,((355,372),(420,372),(440,440),(400,480),(372,470)),PSO)]),
 bp1=peca(BRP,capas=[(388,402,38,PEL),(298,482,40,PSO)]), bp2=peca([(242,494),(345,494),(348,560),(374,600),(374,652),(330,674),(262,668),(252,600),(242,560)],capas=[(295,500,38,PSO)]),
 bt1=peca([(600,404),(632,404),(655,470),(664,500),(655,562),(620,552),(600,490)],capas=[(612,432,36,PSO),(645,515,32,PSO)]), bt2=peca([(640,498),(660,476),(702,478),(730,506),(738,520),(738,590),(716,608),(694,602),(690,574),(650,568),(638,540)],capas=[(655,522,30,COU)]),
 faca=peca([(727,488),(752,488),(768,502),(850,488),(925,400),(950,420),(922,515),(850,580),(772,582),(758,602),(734,597),(727,560)]),
 quadril=peca([(382,558),(470,580),(576,560),(582,600),(630,622),(592,662),(580,720),(572,755),(545,765),(540,785),(495,810),(440,790),(438,690),(400,682),(380,650),(376,606)]),
 coxa=peca([(345,680),(395,648),(412,690),(442,690),(442,735),(412,780),(376,798),(345,800),(290,775),(288,755),(335,742)],capas=[(405,672,48,PEL),(328,766,40,PSO)]),
 canela=peca([(596,762),(622,742),(700,742),(708,775),(700,805),(690,860),(686,882),(598,882)],capas=[(658,752,42,PSO),(642,868,34,COU)]),
 pe=peca([(596,850),(690,850),(704,872),(770,880),(785,920),(745,938),(592,928)]))
esc=lambda im,f: Image.merge("RGBA",[c.point(lambda v:int(v*k)) for c,k in zip(im.split()[:3],f)]+[im.split()[3]])
LON=(.70,.74,.86); P["coxa_t"],P["canela_t"],P["pe_t"]=(esc(P[n],LON) for n in ("coxa","canela","pe"))
def rot(v,a): c,s=math.cos(a),math.sin(a); return v[0]*c-v[1]*s,v[0]*s+v[1]*c
def poe(T,im,piv,pos,ang):                                  # gira 'im' em volta de piv e poe piv em pos
    c,s=math.cos(ang),math.sin(ang); x,y=OX+pos[0],OY+pos[1]
    q=im.transform((CW,CH),Image.Transform.AFFINE,(c,s,piv[0]-c*x-s*y,-s,c,piv[1]+s*x-c*y)); T.alpha_composite(q)
def ik(a,b,l1,l2,lado):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=max(1,math.hypot(dx,dy)); m=min(d,l1+l2-2); m=max(m,abs(l1-l2)+2); b=(a[0]+dx/d*m,a[1]+dy/d*m)
    k=math.acos(max(-1,min(1,(l1*l1+m*m-l2*l2)/(2*l1*m)))); t=math.atan2(dy,dx)+lado*k; j=(a[0]+math.cos(t)*l1,a[1]+math.sin(t)*l1); return j,b
ang=lambda a,b: math.atan2(b[1]-a[1],b[0]-a[0])
def membro(T,ps,pv,a,b,lado,fim=None,D=None):                      # duas pecas entre a e b
    D=D or P; (p1,p2),(o,j,e)=ps,pv; j2,b2=ik(a,b,math.dist(o,j),math.dist(j,e),lado); poe(T,D[p2],j,j2,ang(j2,b2)-ang(j,e)); 
    if fim: fim(b2)
    poe(T,D[p1],o,a,ang(a,j2)-ang(o,j)); return b2
def ondula(im,fase,forca,puxa):                             # cachecol: onda que cresce da raiz para a ponta
    a=np.asarray(im); o=np.zeros_like(a); x=np.arange(1024); d=np.clip((400-x)/310,0,1); dy=(np.sin(fase+d*4.6)*forca*d+puxa*d**1.4).round().astype(int); y=np.arange(1024)[:,None]-dy[None]
    ok=(y>=0)&(y<1024); o[ok]=a[np.clip(y,0,1023),x[None]][ok]; return Image.fromarray(o)
BASE=dict(hx=-10,hy=-275,inc=0,cab=0,cx=0,cy=0,np=(-215,-62),na=0,fp=(140,-62),fa=0,nh=(-188,-305),fh=(212,-365),fc=0,cara="cab",fase=0,forca=10,puxa=0,qd=(-62,42),x=0,y=0,saia=0,giro=0,ln=1,lf=1)
def perna(T,h,q,pe,a,l,D):
    f=R(a); pe=(pe[0],min(pe[1],-max(rot((125,60),f)[1],rot((-45,60),f)[1])))   # bico e salto nunca furam o chao
    o=(h[0]+q,h[1]+14); j,b=ik(o,pe,129,127,-1); poe(T,D["pe"+l],(642,865),b,R(a)); poe(T,D["canela"+l],(660,745),j,ang(j,b)-ang((660,745),(642,870))); poe(T,D["coxa"+l],(400,665),o,ang(o,j)-ang((400,665),(325,770)))
def monta(p):
    T=Image.new("RGBA",(CW,CH)); h=(p["hx"],p["hy"]); i=R(p["inc"]); s=lambda v:(h[0]+rot(v,i)[0],h[1]+rot(v,i)[1])  # v relativo ao centro do quadril (490,650)
    r=lambda x,y:s((x-490,y-650)); c=(r(545,385)[0]+p["cx"],r(545,385)[1]+p["cy"])
    poe(T,ondula(P["pano"],p["fase"],p["forca"],p["puxa"]),(400,330),r(400,330),i*.6)
    def faca(b): poe(T,P["faca"],(712,552),b,R(p["fc"]))
    membro(T,("bt1","bt2"),((612,432),(645,520),(712,555)),r(612,432),p["fh"],p["lf"],faca)
    perna(T,h,p["qd"][1],p["fp"],p["fa"],"_t",P); perna(T,h,p["qd"][0],p["np"],p["na"],"",P)
    poe(T,P["tronco"],(490,650),h,i); poe(T,P["quadril"],(490,600),r(490,600),i*.5+R(p["saia"]))
    poe(T,P[p["cara"]],(545,385),c,i*.35+R(p["cab"])); membro(T,("bp1","bp2"),((388,402),(295,490),(314,622)),r(388,402),p["nh"],p["ln"])
    return T
# ---- de costas: mesmas poses, outra arte. Quem segura a adaga fica na frente do tronco.
B=abre("k/v3.png"); _p=lambda pts,**k: peca(pts,fonte=B,**k)
C=dict(
 pano=_p([(80,420),(150,330),(165,225),(300,225),(350,285),(412,292),(412,330),(396,388),(362,396),(334,425),(302,500),(256,506),(250,480),(160,520),(80,500)]),
 cab=_p([(295,150),(420,45),(520,90),(600,108),(665,180),(745,185),(720,250),(662,310),(655,385),(628,390),(600,363),(574,330),(500,297),(420,297),(405,300),(340,262)]),
 tronco=_p([(396,292),(500,292),(572,326),(604,362),(560,440),(590,500),(576,560),(580,600),(395,600),(405,560),(395,520),(362,500),(356,440),(382,396)],capas=[(590,412,42,PSO),(0,0,((420,300),(580,300),(600,370),(440,380)),VER)]),
 bt1=_p([(362,396),(392,386),(384,450),(374,470),(372,502),(362,520),(350,552),(300,556),(284,540),(290,510),(305,490),(332,438)],capas=[(372,425,34,PSO),(328,530,34,PSO)]), bt2=_p([(280,505),(312,535),(350,535),(366,505),(374,520),(362,592),(384,625),(374,652),(350,662),(290,657),(288,600)],capas=[(328,532,34,PSO)]),
 bp1=_p([(556,440),(540,400),(556,366),(602,358),(632,382),(648,440),(662,490),(690,500),(652,542),(626,564),(600,534),(576,490)],capas=[(592,408,38,PEL),(645,528,34,PSO)]), bp2=_p([(655,542),(676,494),(702,498),(736,545),(768,560),(774,592),(762,626),(700,632),(684,610),(690,595),(618,560)],capas=[(650,532,30,COU)]),
 faca=_p([(733,533),(752,526),(777,545),(850,528),(945,440),(955,460),(922,542),(780,606),(776,626),(757,624),(764,590),(742,560)]),
 quadril=_p([(388,556),(520,555),(592,574),(593,612),(646,640),(640,656),(595,682),(577,745),(545,782),(495,814),(438,790),(428,745),(398,702),(345,696),(345,680),(390,620)]),
 canela=_p([(598,745),(632,728),(682,728),(684,775),(693,780),(690,805),(682,862),(678,884),(600,884),(594,800),(582,796),(582,778),(597,772)],capas=[(648,752,40,PEL),(640,868,34,COU)]),
 pe=_p([(598,852),(690,852),(732,852),(747,890),(737,922),(650,937),(598,932)]))
C["coxa"]=P["coxa"]
for n in ("coxa","canela","pe"): C[n+"_t"]=esc(C[n],LON)
for n in ("grito","dor"): C[n]=C["cab"]
def monta_costas(p):
    T=Image.new("RGBA",(CW,CH)); h=(p["hx"],p["hy"]); i=R(p["inc"]); s=lambda v:(h[0]+rot(v,i)[0],h[1]+rot(v,i)[1]); r=lambda x,y:s((x-490,y-650)); c=(r(530,340)[0]+p["cx"],r(530,340)[1]+p["cy"])
    membro(T,("bt1","bt2"),((375,425),(328,532),(330,630)),r(375,425),p["nh"],p["ln"],D=C)
    perna(T,h,p["qd"][1],p["fp"],p["fa"],"_t",C); perna(T,h,p["qd"][0],p["np"],p["na"],"",C)
    poe(T,C["tronco"],(490,650),h,i); poe(T,C["quadril"],(490,590),r(490,590),i*.5+R(p["saia"])); poe(T,ondula(C["pano"],p["fase"],p["forca"],p["puxa"]),(405,330),r(405,330),i*.6)
    poe(T,C[p["cara"]],(530,340),c,i*.35+R(p["cab"])); m=(p["fh"][0]+18,p["fh"][1]+38)
    membro(T,("bp1","bp2"),((592,408),(648,530),(735,592)),r(592,408),m,p["lf"],lambda b: poe(T,C["faca"],(735,592),b,R(p["fc"])),D=C); return T
def paleta(n=36):
    v=np.concatenate([A[SOL],B[solido(B)]]+[np.asarray(P[k])[...,:3][np.asarray(P[k])[...,3]>0].astype(int) for k in ("grito","dor","coxa_t","canela_t")]); u,c=np.unique(v//8,axis=0,return_counts=True)
    q=Image.fromarray(np.repeat(u*8+4,np.ceil(np.sqrt(c)).astype(int),0).astype("uint8")[None]).quantize(n,method=Image.Quantize.MEDIANCUT,dither=0); p=np.array(q.getpalette()[:n*3]).reshape(-1,3).astype(float); w=np.sqrt(c); u=u*8+4
    for _ in range(12):                                     # k-medias: cores mais vivas que a media do corte
        i=((u[:,None]-p)**2).sum(-1).argmin(1); s=np.bincount(i,w,n); p=np.where(s[:,None]>0,np.stack([np.bincount(i,w*u[:,k],n) for k in range(3)],1)/np.maximum(s,1e-9)[:,None],p)
    return p.round().astype(int)
PAL=paleta(); LUM=PAL@[.3,.59,.11]; ESC=PAL[LUM.argmin()]
_c=np.arange(32)*8+4; LUT=((np.stack(np.meshgrid(_c,_c,_c,indexing="ij"),-1)[...,None,:]-PAL)**2).sum(-1).argmin(-1)
def pixela(T):                                              # T RGBA -> sprite PWxPH; alfa so 0/255
    a=np.asarray(T); op=a[...,3]>127; ix=LUT[a[...,0]>>3,a[...,1]>>3,a[...,2]>>3]; H,W=a.shape[:2]
    gy=np.minimum(((np.arange(H)-OY)/K+PH-20).astype(int),PH-1); gx=np.minimum(((np.arange(W)-OX)/K+PW/2).astype(int),PW-1); cel=gy[:,None]*PW+gx[None]
    tot=np.bincount(cel.ravel(),minlength=PW*PH); n=np.bincount((cel*len(PAL)+ix)[op],minlength=PW*PH*len(PAL)).reshape(-1,len(PAL)).astype(float); cheio=(n.sum(1)>=tot*.5)&(tot>0)
    n*=np.where(LUM<45,1.35,1); o=np.zeros((PW*PH,4),"uint8"); o[cheio,:3]=PAL[n.argmax(1)][cheio]; o[cheio,3]=255; o=o.reshape(PH,PW,4)
    m=np.pad(o[...,3]>0,1); viz=m[:-2,1:-1]&m[2:,1:-1]&m[1:-1,:-2]&m[1:-1,2:]; o[(o[...,3]>0)&~viz,:3]=ESC   # contorno fechado
    return o
if __name__=="__main__":
    I=Image.new("RGB",(1800,1300),(52,74,66)); g=lambda im,x,y,z: I.paste(im.resize((im.width*z,im.height*z),0),(x,y),im.resize((im.width*z,im.height*z),0))
    for k,p in enumerate((BASE,BASE|dict(np=(-190,-120),na=60,fp=(150,-90),fa=-20,qd=(-30,20),inc=16,hy=-285,nh=(60,-420),fh=(-60,-380),fc=-30,puxa=-40,cara="grito"),BASE|dict(inc=-8,fh=(-40,-760),fc=-120,cara="grito",lf=-1),BASE|dict(inc=26,hy=-220,fh=(330,-250),fc=50,cara="dor"))): g(Image.fromarray(pixela(monta(p))),k%2*900+60,k//2*650,3)
    I.save("corpo.png")
