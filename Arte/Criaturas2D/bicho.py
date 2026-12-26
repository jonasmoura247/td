"""Criatura de duas pernas: recorta sozinha, articula em 1024px e so no fim vira pixel."""
import math, numpy as np
from PIL import Image
import recorte as r, sem_frente, sem_costas
R=math.radians; CW,CH=1500,1240; OX,OY=700,1060
LON=(.70,.74,.86)
def esc(im,f): return Image.merge("RGBA",[c.point(lambda v,k=k:int(v*k)) for c,k in zip(im.split()[:3],f)]+[im.split()[3]])
def rot(v,a): c,s=math.cos(a),math.sin(a); return v[0]*c-v[1]*s,v[0]*s+v[1]*c
def poe(T,im,piv,pos,ang):
    c,s=math.cos(ang),math.sin(ang); x,y=OX+pos[0],OY+pos[1]
    T.alpha_composite(im.transform((CW,CH),Image.Transform.AFFINE,(c,s,piv[0]-c*x-s*y,-s,c,piv[1]+s*x-c*y)))
def ik(a,b,l1,l2,lado):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=max(1,math.hypot(dx,dy)); m=max(min(d,l1+l2-2),abs(l1-l2)+2); b=(a[0]+dx/d*m,a[1]+dy/d*m)
    k=math.acos(max(-1,min(1,(l1*l1+m*m-l2*l2)/(2*l1*m)))); t=math.atan2(dy,dx)+lado*k; return (a[0]+math.cos(t)*l1,a[1]+math.sin(t)*l1),b
ang=lambda a,b: math.atan2(b[1]-a[1],b[0]-a[0])
def ondula(im,fase,forca,puxa):
    a=np.asarray(im); o=np.zeros_like(a); x=np.arange(1024); d=np.clip((400-x)/310,0,1); dy=(np.sin(fase+d*4.6)*forca*d+puxa*d**1.4).round().astype(int); y=np.arange(1024)[:,None]-dy[None]
    ok=(y>=0)&(y<1024); o[ok]=a[np.clip(y,0,1023),x[None]][ok]; return Image.fromarray(o)
# juntas nos desenhos: ombro, cotovelo, mao (b=braco livre, a=braco da arma), pescoco, quadril/joelho/tornozelo
JF=dict(b=((360,385),(290,500),(305,625)),a=((625,425),(655,520),(735,555)),pes=(535,335),coxa=((400,665),(325,770)),can=((660,752),(642,870)),pano=(400,330),asa=(400,330),asa2=(640,360))
JC=dict(b=((350,395),(315,540),(320,632)),a=((610,395),(672,535),(738,603)),pes=(515,310),coxa=((400,665),(325,770)),can=((650,765),(640,870)),pano=(400,330),asa=(470,370),asa2=(545,370))
JX=dict(golem=(dict(b=((300,360),(235,480),(290,650)),a=((680,400),(690,500),(815,570)),coxa=((440,610),(370,745)),can=((655,760),(640,878)),pes=(520,325)),dict(b=((290,370),(245,500),(260,655)),a=((715,370),(765,500),(790,660)),pes=(510,280))),
        ogro=({},dict(b=((310,390),(260,520),(290,630)),a=((680,400),(755,525),(750,640)))),
        tigre=(dict(pano=(330,740)),dict(pano=(400,700))),rato=(dict(pano=(330,690)),dict(pano=(450,640))))
ARMA_DA_FRENTE={"ogro","espantalho","amazona","fada"}
HASTE={"espantalho","amazona","tigre","rato","harpia","fada"}
TPC=[(405,330),(450,285),(590,285),(610,340),(620,460),(600,625),(395,625),(400,440)]
TP=[(350,330),(450,285),(600,285),(650,360),(650,460),(600,625),(390,625),(340,440)]
def pecas(nome,costas=False):
    mod=sem_costas if costas else sem_frente; f,t=mod.V[nome]; S=mod.BASE|t; J=(JC if costas else JF)|(JX.get(nome,({},{}))[costas]); a=r.abre(f+".png"); M,lum=r.rotula(a,S)
    z=np.zeros((r.N,r.N),bool); g=lambda n: M.get(n,z)
    r.contorno(M,lum,[n for n in(("ombro","a1","bp1","bp2","arma","pano","cab","asa","asa2","saia","tronco","coxat","coxa","bota","canela") if costas else ("ombro","bp1","bp2","cab","saia","tronco","coxa","bota","coxat","canela","bt1","bt2","arma","pano","asa","asa2")) if n in M])
    L,A=("bt","bp") if costas else ("bp","bt"); dono=r.solido(a)[2::4,2::4]; o,c,m=J["b"]; oa,ca,ma=J["a"]; Y=np.arange(r.N)[:,None]*r.F
    golem=nome=="golem"; k=1.35 if golem else 1.15 if nome in("orc","ogro","minotauro") else 1
    D=lambda p,q: r.disco(*p,q*k); im=lambda n,x=None,**w: r.imagem(a,g(n) if isinstance(n,str) else n,x,**w)
    P=dict(cab=im("cab"),ombro=im("ombro"),tronco=im("tronco",r.area(TPC if costas and not golem else TP)&dono&~g("pano")),saia=im("saia",r.area([(390,570),(595,570),(615,670),(378,670)])&dono),
      b1=im(L+"1",D(o,46)|D(c,30)),b2=im(L+"2",D(c,30)),a1=im(A+"1",D(oa,40)|D(ca,30)),a2=im(A+"2",D(ca,30)),
      arma=im("arma",r.risca([(690,625),(600,730)] if costas else [(705,605),(520,790)],6) if nome in HASTE and g("arma").any() else None),
      canela=im(g("canela")&(Y<=886)&~((Y>840)&(Y.T>(715 if golem else 690))),D((655,775),40)|D((645,868),32)),pe=im(g("canela")&(Y>=848)),
      asa=im("asa",r.area([(300,300),(450,280),(480,420),(330,470)])&dono),asa2=im("asa2",r.area([(540,300),(660,300),(660,420),(550,420)])&dono))
    if g("pano").any(): P["pano"]=im("pano",r.risca([(285,745) if nome=="tigre" else (305,705),J["pano"],(430,660)],8 if nome=="tigre" else 6) if nome in("tigre","rato") and not costas else r.area([(250,420),(400,390),(420,790),(215,770)])&dono if not costas else None)
    if not costas: P["coxa"]=im("coxa",D(J["coxa"][0],50)|D(J["coxa"][1],38))
    if costas and nome in ARMA_DA_FRENTE: _,Q,K=pecas(nome); P["arma"]=Q["arma"]; J=J|dict(arma=K["a"][2])
    P={n:v for n,v in P.items() if v.getbbox()}; return a,P,J
SO_CORPO={"golem","zumbi","ogro"}                             # a arma desenhada no chao nao e a deles
def maior(m):
    c=m[2::4,2::4]; f=c.copy(); m2=np.zeros_like(c); n=0
    while f.any():
        p=[tuple(np.argwhere(f)[0])]; f[p[0]]=False; k=[]
        while p:
            y,x=p.pop(); k.append((y,x))
            for dy,dx in r.VIZ:
                q=(y+dy,x+dx)
                if 0<=q[0]<r.N and 0<=q[1]<r.N and f[q]: f[q]=False; p.append(q)
        if len(k)>n: n=len(k); m2[:]=False; m2[tuple(np.array(k).T)]=True
    return m&np.kron(m2,np.ones((4,4),bool))
class Bicho:
    def __init__(s,nome,al,cores=40):
        s.nome=nome; s.K=870/al; s.PW,s.PH=int(CW/s.K)+8,int(CH/s.K)+12; s.d=[pecas(nome),pecas(nome,True)]; s.d[1][1]["coxa"]=s.d[0][1]["coxa"]; s.d[1][2]["coxa"]=s.d[0][2]["coxa"]
        for _,P,_ in s.d:
            for n in("coxa","canela","pe"): P[n+"_t"]=esc(P[n],LON)
        s.paleta(cores); s._c=None
    def paleta(s,n):
        v=np.concatenate([a[r.solido(a)] for a,_,_ in s.d]+[np.asarray(s.d[0][1][k])[...,:3][np.asarray(s.d[0][1][k])[...,3]>0].astype(int) for k in("coxa_t","canela_t")]); u,c=np.unique(v//8,axis=0,return_counts=True)
        q=Image.fromarray(np.repeat(u*8+4,np.ceil(np.sqrt(c)).astype(int),0).astype("uint8")[None]).quantize(n,method=Image.Quantize.MEDIANCUT,dither=0); p=np.array(q.getpalette()[:n*3]).reshape(-1,3).astype(float); w=np.sqrt(c); u=u*8+4
        for _ in range(12): i=((u[:,None]-p)**2).sum(-1).argmin(1); t=np.bincount(i,w,n); p=np.where(t[:,None]>0,np.stack([np.bincount(i,w*u[:,k],n) for k in range(3)],1)/np.maximum(t,1e-9)[:,None],p)
        s.PAL=p.round().astype(int); s.LUM=s.PAL@[.3,.59,.11]; s.ESC=s.PAL[s.LUM.argmin()]; c=np.arange(32)*8+4; s.LUT=((np.stack(np.meshgrid(c,c,c,indexing="ij"),-1)[...,None,:]-s.PAL)**2).sum(-1).argmin(-1)
    def membro(s,T,P,J,q,a,b,lado,fim=None):
        o,j,e=J[q]; j2,b2=ik(a,b,math.dist(o,j),math.dist(j,e),lado); poe(T,P[q+"2"],j,j2,ang(j2,b2)-ang(j,e))
        if fim: fim(b2)
        poe(T,P[q+"1"],o,a,ang(a,j2)-ang(o,j))
    def perna(s,T,P,J,h,q,pe,a,l):
        f=R(a); pe=(pe[0],min(pe[1],-max(rot((125,60),f)[1],rot((-45,60),f)[1]))); (q0,k0),(k1,t1)=J["coxa"],J["can"]
        o=(h[0]+q,h[1]+14); j,b=ik(o,pe,129,127,-1); poe(T,P["pe"+l],(642,865),b,f); poe(T,P["canela"+l],k1,j,ang(j,b)-ang(k1,t1)); poe(T,P["coxa"+l],q0,o,ang(o,j)-ang(q0,k0))
    def monta(s,p,costas=False):
        _,P,J=s.d[costas]; T=Image.new("RGBA",(CW,CH)); h=(p["hx"],p["hy"]); i=R(p["inc"]); S=lambda v:(h[0]+rot(v,i)[0],h[1]+rot(v,i)[1]); q=lambda v:S((v[0]-490,v[1]-650)); fl=R(p.get("asa",0))
        def tras():
            if "pano" in P: poe(T,ondula(P["pano"],p["fase"],p["forca"],p["puxa"]),J["pano"],q(J["pano"]),i*.6)
        def asas():
            for n,g in(("asa2",-fl),("asa",fl)):
                if n in P: poe(T,P[n],J[n],q(J[n]),i+g)
        def cab(): c=q(J["pes"]); poe(T,P["cab"],J["pes"],(c[0]+p["cx"],c[1]+p["cy"]),i*.35+R(p["cab"]))
        def arma(b):
            if "arma" in P: poe(T,P["arma"],J.get("arma",J["a"][2]),b,R(p["fc"]))
        def ombro():
            if "ombro" in P: poe(T,P["ombro"],(490,650),h,i)
        pernas=lambda:(s.perna(T,P,J,h,p["qd"][1],p["fp"],p["fa"],"_t"),s.perna(T,P,J,h,p["qd"][0],p["np"],p["na"],""))
        corpo=lambda:(poe(T,P["tronco"],(490,650),h,i),poe(T,P["saia"],(490,600),q((490,600)),i*.5+R(p["saia"])))
        if costas:
            s.membro(T,P,J,"b",q(J["b"][0]),p["nh"],p["ln"]); pernas(); corpo(); asas(); tras(); cab(); s.membro(T,P,J,"a",q(J["a"][0]),(p["fh"][0]+18,p["fh"][1]+38),p["lf"],arma); ombro()
        else:
            asas(); tras(); s.membro(T,P,J,"a",q(J["a"][0]),p["fh"],p["lf"],arma); pernas(); corpo(); cab(); s.membro(T,P,J,"b",q(J["b"][0]),p["nh"],p["ln"]); ombro()
        return T
    def pixela(s,T):
        a=np.asarray(T); op=a[...,3]>127; n=len(s.PAL); ix=s.LUT[a[...,0]>>3,a[...,1]>>3,a[...,2]>>3]; PW,PH=s.PW,s.PH
        gy=np.clip(((np.arange(CH)-OY)/s.K+PH-20).astype(int),0,PH-1); gx=np.minimum(((np.arange(CW)-OX)/s.K+PW/2).astype(int),PW-1); cel=gy[:,None]*PW+gx[None]
        tot=np.bincount(cel.ravel(),minlength=PW*PH); k=np.bincount((cel*n+ix)[op],minlength=PW*PH*n).reshape(-1,n).astype(float); cheio=(k.sum(1)>=tot*.5)&(tot>0)
        k*=np.where(s.LUM<45,1.3,1); o=np.zeros((PW*PH,4),"uint8"); o[cheio,:3]=s.PAL[k.argmax(1)][cheio]; o[cheio,3]=255; o=o.reshape(PH,PW,4)
        m=np.pad(o[...,3]>0,1); viz=m[:-2,1:-1]&m[2:,1:-1]&m[1:-1,:-2]&m[1:-1,2:]; o[(o[...,3]>0)&~viz,:3]=s.ESC
        return o
    def caido(s):
        if s._c is None:
            b=r.abre(s.nome+"_m.png"); m=maior(r.solido(b)) if s.nome in SO_CORPO else r.solido(b); l=np.where(m.sum(1)>8)[0]; x=np.where(m.sum(0)>8)[0]; q=np.dstack([b,np.where(m,255,0)]).astype("uint8")[l[0]:l[-1]+1,x[0]:x[-1]+1]; T=np.zeros((CH,CW,4),"uint8"); y=OY+62-q.shape[0]; X=OX-q.shape[1]//2+40; T[y:y+q.shape[0],X:X+q.shape[1]]=q; s._c=s.pixela(Image.fromarray(T))
        return s._c
    def quadro(s,p,costas=False): return s.caido() if p.get("caido") else s.pixela(s.monta(p,costas))
