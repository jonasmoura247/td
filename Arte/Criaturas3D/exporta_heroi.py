"""heroi em camadas do mesmo tamanho: exporta_heroi.py <Assets/Resources/Herois/Pirata>. corpo = sem arma e sem chapeu; cada camada = os pixels que mudam em relacao ao corpo"""
import sys,os,json,numpy as np
from PIL import Image
from exporta import PPU,B,ACOES,GOLPE
C=dict(corpo="pir_nn",cabeca="pir_nb",elmo_ferro="pir_nf",mascara_osso="pir_no",arma="pir_gn",espada_capitao="pir_en",machado_lenha="pir_mn"); out=sys.argv[1]; os.makedirs(out,exist_ok=True)
def quadros(n):
    F=[(f"d{g}_q{q:02}",f"novos/px_{n}/q{q:02}_d{(g+1)%8}.png",f"novos/px_{n}/tela.json") for g in range(8) for q in range(36)]+[(f"danca{q:02}",f"novos/px_{n}_z/q{q:02}_d0.png",f"novos/px_{n}_z/tela.json") for q in range(12)]
    return [(m,np.asarray(Image.open(f).convert("RGBA")),json.load(open(t))) for m,f,t in F]
Q={k:quadros(n) for k,n in C.items()}; N=len(Q["corpo"]); caixa=[]; sumiu=0
for i in range(N):
    A=[Q[k][i][1] for k in C]; assert len({a.shape for a in A})==1; u=np.any([a[...,3]>0 for a in A],0)
    if u[0].any() or u[-1].any() or u[:,0].any() or u[:,-1].any(): print("ENCOSTA NA BORDA",Q["corpo"][i][0])
    sumiu=max(sumiu,max(int(((A[0][...,3]>0)&(a[...,3]==0)).sum()) for a in A)); r,c=np.nonzero(u); caixa.append((r.min(),r.max()+1,c.min(),c.max()+1))
W=4096; x=y=1; h=0; P=[None]*N
for i in sorted(range(N),key=lambda i:caixa[i][0]-caixa[i][1]):
    y0,y1,x0,x1=caixa[i]
    if x+x1-x0+1>W: x=1; y+=h+2; h=0
    h=max(h,y1-y0); P[i]=(int(x),int(y)); x+=x1-x0+2
H=y+h+1; assert H<=4096,H; S=[]
for k in C:
    F=np.zeros((H,W,4),np.uint8)
    for i,((y0,y1,x0,x1),(x,y)) in enumerate(zip(caixa,P)):
        m,a,(w,hh,c)=Q[k][i]; b=Q["corpo"][i][1]; a=a.copy()
        if k!="corpo": a[(a==b).all(-1)]=0
        F[y:y+y1-y0,x:x+x1-x0]=a[y0:y1,x0:x1]
        if k=="corpo": S.append(dict(nome=m,x=x,y=y,w=int(x1-x0),h=int(y1-y0),pivoX=round(float(a.shape[1]/2-x0),2),pivoY=round(float((hh-hh*c)*4/B+(a.shape[0]-round(hh*4/B))/2-y0),2)))
    Image.fromarray(F).save(f"{out}/{k}.png",optimize=True); print(k,F.shape,int((F[...,3]>0).sum()),os.path.getsize(f"{out}/{k}.png")//1024,"KB")
v=json.load(open(sys.argv[2]))["velocidadeDoPasso"]; json.dump(dict(pixelsPorUnidade=PPU,sprites=S,quadrosPorDirecao=36,quadroDoGolpe=GOLPE,velocidadeDoPasso=v,acoes=[dict(inicio=a,quantidade=b,tempo=t) for _,a,b,t in ACOES]),open(out+"/corpo.json","w"))
print("pixels do corpo que alguma camada apaga, no pior quadro:",sumiu)
for par,(k1,k2) in dict(pir_ef=("elmo_ferro","espada_capitao"),pir_mo=("mascara_osso","machado_lenha")).items():   # prova: juntar as camadas da o mesmo desenho aprovado?
    d=t=0
    for i in range(288):
        a=Q["corpo"][i][1].copy()
        for k in(k1,k2): b=Q[k][i][1]; m=(b!=Q["corpo"][i][1]).any(-1); a[m]=b[m]
        f=np.asarray(Image.open(f"novos/px_{par}/{'q%02d_d%d'%(i%36,(i//36+1)%8)}.png").convert("RGBA"))
        if f.shape!=a.shape: print("tamanho diferente",f.shape,a.shape); break
        d+=int((a!=f).any(-1).sum()); t+=int((f[...,3]>0).sum())
    print(par,f"{100*d/max(1,t):.2f}% dos pixels diferentes do desenho aprovado")
