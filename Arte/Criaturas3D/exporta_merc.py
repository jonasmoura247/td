"""heroi em camadas do mesmo tamanho: exporta_heroi.py <Assets/Resources/Herois/Pirata>. corpo = sem arma e sem chapeu; cada camada = os pixels que mudam em relacao ao corpo"""
import sys,os,json,numpy as np
from PIL import Image
from junta import peca,junta
from exporta import PPU,B,ACOES,GOLPE
C=dict(corpo="mer_nnnnnn",calca_listrada="mer_nncnnn",calca_malha="mer_nnfnnn",bota_conves="mer_nnncnn",greva_ferro="mer_nnnfnn",casaco_capitao="mer_ncnnnn",peitoral_ferro="mer_nfnnnn",tricornio_capitao="mer_cnnnnn",elmo_ferro="mer_fnnnnn",mascara_osso="mer_onnnnn",broquel_capitao="mer_nnnnnc",escudo_ferro="mer_nnnnnf",espada_capitao="mer_nnnncn",machado_lenha="mer_nnnnfn"); out=sys.argv[1]; os.makedirs(out,exist_ok=True)
def quadros(n):
    F=[(f"d{g}_q{q:02}",f"novos/px_{n}/q{q:02}_d{(g+1)%8}.png",f"novos/px_{n}/tela.json") for g in range(8) for q in range(36)]+[(f"danca{q:02}",f"novos/px_{n}_z/q{q:02}_d0.png",f"novos/px_{n}_z/tela.json") for q in range(12)]
    return [(m,np.asarray(Image.open(f).convert("RGBA")),json.load(open(t))) for m,f,t in F]
Q={k:quadros(n) for k,n in C.items()}; N=len(Q["corpo"]); caixa=[]; sumiu=0
for i in range(N):
    A=[Q[k][i][1] for k in C]; assert len({a.shape for a in A})==1; u=np.any([a[...,3]>0 for a in A],0)
    if u[0].any() or u[-1].any() or u[:,0].any() or u[:,-1].any(): print("ENCOSTA NA BORDA",Q["corpo"][i][0])
    sumiu=0 if i>=288 else max(sumiu,max(int(((A[0][...,3]>0)&(a[...,3]==0)).sum()) for a in A)); r,c=np.nonzero(u); caixa.append((r.min(),r.max()+1,c.min(),c.max()+1))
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
        if k!="corpo": a[~peca(a,b,k.startswith("calca"))]=0
        F[y:y+y1-y0,x:x+x1-x0]=a[y0:y1,x0:x1]
        if k=="corpo": S.append(dict(nome=m,x=x,y=y,w=int(x1-x0),h=int(y1-y0),pivoX=round(float(a.shape[1]/2-x0),2),pivoY=round(float((hh-hh*c)*4/B+(a.shape[0]-round(hh*4/B))/2-y0),2)))
    Image.fromarray(F).save(f"{out}/{k}.png",optimize=True); print(k,F.shape,int((F[...,3]>0).sum()),os.path.getsize(f"{out}/{k}.png")//1024,"KB")
v=json.load(open(sys.argv[2]))["velocidadeDoPasso"]; json.dump(dict(pixelsPorUnidade=PPU,sprites=S,quadrosPorDirecao=36,quadroDoGolpe=GOLPE,velocidadeDoPasso=v,acoes=[dict(inicio=a,quantidade=b,tempo=t) for _,a,b,t in ACOES]),open(out+"/corpo.json","w"))
print("pixels do corpo que alguma camada apaga, no pior quadro:",sumiu)
ORDEM=("calca","bota","armadura","elmo","escudo","arma"); PROVA=dict(mer_cccccc=("calca_listrada","bota_conves","casaco_capitao","tricornio_capitao","broquel_capitao","espada_capitao"),mer_ffffff=("calca_malha","greva_ferro","peitoral_ferro","elmo_ferro","escudo_ferro","machado_lenha"))
pior={}
for par,ks in PROVA.items():   # prova: juntar as camadas da o mesmo desenho aprovado?
    V=quadros(par); d=t=0; W=[]
    for i in range(N):
        b=Q["corpo"][i][1]; a=junta(b,[(Q[k][i][1],k.startswith("calca")) for k in ks])
        f=V[i][1]; assert f.shape==a.shape; e=int((a!=f).any(-1).sum()); n=int((f[...,3]>0).sum()); d+=e; t+=n; W.append((e/n,i))
    W.sort(reverse=True); print(par,f"{100*d/t:.2f}% diferente do desenho aprovado; piores",[(Q["corpo"][i][0],f"{100*e:.0f}%") for e,i in W[:6]])
    L=[]
    for _,i in W[:4]+[w for w in W if w[1]>=288][:3]:
        b=Q["corpo"][i][1]; a=junta(b,[(Q[k][i][1],k.startswith("calca")) for k in ks])
        L.append(np.concatenate([a,V[i][1]],0))
    h=max(x.shape[0] for x in L); w=max(x.shape[1] for x in L); I=Image.new("RGB",(w*len(L),h),(90,72,106))
    for n,x in enumerate(L): y=Image.fromarray(x); I.paste(y,(n*w,0),y)
    I.save(f"prova_{par}.png")
