"""passes 3D -> pixel art: luz por material em poucos tons, contorno colorido, brilho de borda. acaba.py pasta [saida]"""
import sys,os,glob,numpy as np
from PIL import Image
E=int(os.environ.get('BLOCO','4')); HEX=lambda l:np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in l.split()],float)
R={"pele":HEX("14231f 213c2b 315a33 47793a 649642 86b24c b2cf66"),"couro":HEX("1a0f13 331c19 502d1f 6f4228 925c36 b97f4c dcab70"),"bota":HEX("160e12 2c1a1a 472a20 633d2a 825436 a57549"),"pelo":HEX("2e1b18 573624 86603a b48c58 d9b983 f6e3b4"),"aco":HEX("1b1c2a 34374a 565b70 7f8596 abb1ba d6dad9 fcfbf2"),"pano":HEX("1f0b14 41141b 661f20 8a2f27 ad4631 cf6a44"),"madeira":HEX("1f1013 41211a 693922 91552f b87a46"),"dente":HEX("5a3b2c a27a4c d6b478 f3e0ac fffbe2"),"olho":HEX("c01016 ff2a1c"),"brilho":HEX("ff8a50 ffd9a0")}
MATS=["pele","couro","bota","pelo","aco","pano","madeira","dente","olho","brilho"]
#         luz  pintura brilho aspereza borda
AJ=dict(pele=(.50,.95,.16,14,.20),couro=(.46,.95,.24,18,.24),bota=(.44,.95,.20,16,.18),pelo=(.36,.95,0,1,.16),aco=(.38,.95,.34,30,.30),pano=(.46,.95,0,1,.14),madeira=(.44,.95,.10,10,.14),dente=(.34,.80,.25,20,.1),olho=(0,1,0,1,0),brilho=(0,1,0,1,0))
L=np.array([-.52,.60,.61]); Hv=(L+[0,0,1])/np.linalg.norm(L+[0,0,1])
def viz(A,dy,dx,v): h,w=A.shape[:2]; return np.pad(A,1,constant_values=v)[1+dy:1+dy+h,1+dx:1+dx+w]
D4=((0,-1),(0,1),(-1,0),(1,0))
def le16(f):
    import subprocess
    p=subprocess.run(["ffmpeg","-v","error","-i",f,"-f","rawvideo","-pix_fmt","rgba64le","-"],capture_output=True).stdout; return np.frombuffer(p,"<u2").astype(np.float32)/65535
def acaba(f):
    global R,MATS,AJ; DV=16; j=os.path.dirname(f)+"/mats.json"
    if os.path.exists(j): import json; T=json.load(open(j)); MATS=[t[0] for t in T]; R={t[0]:HEX(t[1]) for t in T}; AJ={t[0]:t[2] for t in T}; DV=32
    a=np.asarray(Image.open(f+"_a.png")).astype(np.float32)/255; Hh,Ww=a.shape[:2]; b=le16(f+"_b.png").reshape(Hh,Ww,4); h,w=Hh//E,Ww//E; bl=lambda q:q[:h*E,:w*E].reshape(h,E,w,E,-1).transpose(0,2,1,3,4).reshape(h,w,E*E,-1)
    A,B=bl(a),bl(b); op=A[...,3]>.5; mt=np.where(op,np.rint(A[...,0]*DV).astype(int)-1,-1); cont=np.stack([(mt==i).sum(-1)*(1.5 if R[MATS[i]].shape[0]<3 or MATS[i]=="dente" else 1) for i in range(len(MATS))],-1); M=np.where(op.sum(-1)>=E*E*.45,cont.argmax(-1),-1); al=M>=0
    m=(mt==M[...,None])&op; n=np.maximum(m.sum(-1),1); md=lambda q:(q*m).sum(-1)/n; tom,luz=md(A[...,1]),md(A[...,2]); nx,ny=md(B[...,0])*2-1,md(B[...,1])*2-1; nz=np.sqrt(np.clip(1-nx**2-ny**2,0,1)); Z=np.where(al,np.where(m,B[...,2],9).min(-1)*8,99)
    o=np.zeros((h,w,4),"uint8"); T=np.zeros((h,w)); nd=np.stack([nx,ny,nz],-1); esp=np.clip(nd@Hv,0,1); wrap=np.clip(nd@L*.5+.5,0,1); ceu=ny*.5+.5; borda=np.clip(1-nz,0,1)**2.2*np.clip(ny*.6-nx*.5+.4,0,1); rebate=np.clip(-ny*.5+nx*.35,0,1)
    fora=al&(np.stack([viz(Z,*d,99) for d in D4])>50).any(0); salto=np.zeros((h,w),bool); frente=np.zeros((h,w),bool)
    for d in D4: v=viz(Z,*d,99); salto|=al&(Z-v>.055)&(v<50); frente|=al&(v-Z>.055)&(v<50)&(d in((0,-1),(-1,0)))
    for i,nome in enumerate(MATS):
        q=M==i
        if not q.any(): continue
        kl,kt,ke,pe,kb=AJ[nome]; r=R[nome]; K=len(r); t=.10+kl*.88*luz*(.55+.45*wrap)+.27*wrap+.07*ceu+kt*(tom-.5)+ke*esp**pe*(luz>.15)+kb*borda+.05*rebate
        t=np.maximum(t+.10,.36+.5*(tom-.4)) if ke>=.33 else t; t=np.where(frente,t+.10,t); T=np.where(q,t,T); c=np.clip(np.floor(t*K),0,K-1).astype(int)
        for _ in range(2):                                       # pixel orfao entra no grupo vizinho
            N=np.stack([np.where(viz(M,*d,-1)==i,viz(c,*d,0),-1) for d in D4]); so=(N==c).sum(0)==0; med=np.sort(np.where(N<0,c,N),0)[1]; c=np.where(so&q,med,c)
        c=np.where(salto&q&(K>=3)&(nome!="dente"),0,c); o[q,:3]=r[c[q]]; o[q,3]=255
        s=fora&q&(not nome.startswith('fx')); o[s,:3]=r[0]*.55
    return o
if __name__=="__main__":
    p=sys.argv[1]; s=sys.argv[2] if len(sys.argv)>2 else p; os.makedirs(s,exist_ok=True)
    from concurrent.futures import ProcessPoolExecutor
    F=sorted(x[:-6] for x in glob.glob(p+"/*_a.png"))
    with ProcessPoolExecutor(6) as x:
        for f,o in zip(F,x.map(acaba,F)): Image.fromarray(o).save(s+"/"+os.path.basename(f)+".png")
