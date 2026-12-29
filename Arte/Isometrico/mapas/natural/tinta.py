"""passes -> pixel art do cenario (mesma conta de luz do acaba.py dos personagens). tinta.py base saida.png [K x0 y0 largura altura]: os 4 ultimos dizem onde o pedaco fica no mapa inteiro"""
import sys,json,numpy as np
from PIL import Image
f,sai=sys.argv[1:3]; K=int(sys.argv[3]) if len(sys.argv)>3 else 3; T=json.load(open(f+".json")); HEX=lambda l:np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in l.split()],float)
a=np.load(f+"_a.npy",mmap_mode="r"); b=np.load(f+"_b.npy",mmap_mode="r"); c_=np.load(f+"_c.npy",mmap_mode="r"); Hh,Ww=a.shape[:2]; h,w=Hh//K,Ww//K; x0,y0,wt,ht=map(int,sys.argv[4:8]) if len(sys.argv)>4 else (0,0,w,h); bl=lambda q:np.asarray(q[:h*K,:w*K]).reshape(h,K,w,K).transpose(0,2,1,3).reshape(h,w,K*K)
op=bl(a[...,3])>.5; mt=np.where(op,np.rint(bl(a[...,0])).astype(np.int16)-1,-1); pc=np.rint(bl(c_[...,0])).astype(np.int32); fz=bl(b[...,2])
ch=(mt.astype(np.int32)+1)*1000+pc; g=(ch[...,None]==ch[...,None,:]).sum(-1).argmax(-1)[...,None]; vc=np.take_along_axis(ch,g,-1); m=ch==vc; n=m.sum(-1); md=lambda q:(q*m).sum(-1)/n; M=np.take_along_axis(mt,g,-1)[...,0]; ID=vc[...,0]
tom,luz=md(bl(a[...,1])),md(bl(a[...,2])); nx,ny=md(bl(b[...,0]))-2,md(bl(b[...,1]))-2; nx=np.clip(nx,-1,1); ny=np.clip(ny,-1,1); nz=np.sqrt(np.clip(1-nx**2-ny**2,0,1)); Z=np.where(M>=0,md(fz),99)
def viz(A_,dy,dx,v): return np.pad(A_,1,constant_values=v)[1+dy:1+dy+h,1+dx:1+dx+w]
D4=((0,-1),(0,1),(-1,0),(1,0)); Lz=np.array([-.52,.60,.61]); Hv=(Lz+[0,0,1])/np.linalg.norm(Lz+[0,0,1]); nd=np.stack([nx,ny,nz],-1); esp=np.clip(nd@Hv,0,1); wrap=np.clip(nd@Lz*.5+.5,0,1); ceu=ny*.5+.5; borda=np.clip(1-nz,0,1)**2.2*np.clip(ny*.6-nx*.5+.4,0,1); reb=np.clip(-ny*.5+nx*.35,0,1)
s1=np.zeros((h,w),bool); s2=s1.copy(); fr=s1.copy()
for d in D4: v=viz(Z,*d,99); df=(viz(ID,*d,-1)!=ID)&(v<90); s1|=df&(Z-v>.10); s2|=df&(Z-v>.30); fr|=df&(v-Z>.10)&(d in((0,-1),(-1,0)))
o=np.zeros((h,w,4),"uint8"); MOLE={"grama","folha","folha2","folha3","pinho","musgo","terra","trigo","areia","agua","queda","flor","florb","capim","neve","moitan","gelo","brasa","cogub"}
NO=[t[0] for t in T]; M0=M                                  # M0: o material de verdade, sem a neve por cima
if "neve" in NO:                                             # mundo de gelo: o que olha para cima ganha neve, em manchas
    g=np.random.default_rng(3); rd=lambda n:np.asarray(Image.fromarray(g.random((ht//n+3,wt//n+3)).astype(np.float32)).resize((wt+3*n,ht+3*n),3))[y0:y0+h,x0:x0+w]; no=rd(14)*.6+rd(6)*.4-.5; cima=.866*ny+.5*nz
    lim=np.full(len(T)+1,9.); 
    for n_ in("rocha","penhasco","muro","muroesc","meiofio","madeira","tora","couro","telha","folhat","marfim","marfimc","basalto","basaltoc","bronze","tronco","osso","ferro"): lim[NO.index(n_)]={"telha":.70,"folhat":.70,"couro":.72,"madeira":.70,"osso":.9,"ferro":.95}.get(n_,.84)
    nv=(cima+no*.55>lim[M])&(M>=0); M=np.where(nv,NO.index("neve"),M); tom=np.where(nv,.62+no*.2,tom)
for i,(nome,cor,(kl,kt,ke,pe,kb)) in enumerate(T):
    q=M==i
    if not q.any(): continue
    r=HEX(cor); k=len(r); t=.10+kl*.88*luz*(.55+.45*wrap)+.27*wrap+.07*ceu+kt*(tom-.5)+ke*esp**pe*(luz>.15)+kb*borda+.05*reb; t=np.where(fr,t+.09,t); c=np.clip(np.floor(t*k),0,k-1).astype(int)
    for _ in range(2 if nome not in("agua","queda") else 1): N=np.stack([np.where(viz(M,*d,-1)==i,viz(c,*d,0),-1) for d in D4]); so=(N==c).sum(0)==0; me=np.sort(np.where(N<0,c,N),0)[1]; c=np.where(so&q,me,c)
    if not nome.startswith("fx"): c=np.where(s1&q,np.maximum(c-(1 if nome in MOLE else 2),0),c); c=np.where(s2&q&(nome not in MOLE),0,c)
    o[q,:3]=r[c[q]]; o[q,3]=255
Image.fromarray(o).save(sai); np.save(f+"_z.npy",Z.astype(np.float32)); np.save(f+"_m.npy",M0.astype(np.int16)); print("tinta",w,h,"vazios",int((M<0).sum()))
