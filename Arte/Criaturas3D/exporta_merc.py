"""heroi em camadas do mesmo tamanho: exporta_heroi.py <Assets/Resources/Herois/Pirata>. corpo = sem arma e sem chapeu; cada camada = os pixels que mudam em relacao ao corpo"""
import sys,os,json,glob,numpy as np
from PIL import Image
from junta import peca,junta
from exporta import PPU,B,ACOES,GOLPE
from ids36 import IDS
C=dict(corpo="mer_nnnnnn",calca_listrada="mer_nncnnn",calca_malha="mer_nnfnnn",bota_conves="mer_nnncnn",greva_ferro="mer_nnnfnn",casaco_capitao="mer_ncnnnn",peitoral_ferro="mer_nfnnnn",tricornio_capitao="mer_cnnnnn",elmo_ferro="mer_fnnnnn",mascara_osso="mer_onnnnn",broquel_capitao="mer_nnnnnc",escudo_ferro="mer_nnnnnf",espada_capitao="mer_nnnncn",machado_lenha="mer_nnnnfn",**{i:"mer_"+"n"*k+l+"n"*(5-k) for l,ids in IDS.items() if l in "gjdkv" for k,i in enumerate(ids) if l!="g" or k<4}); out=sys.argv[1]; os.makedirs(out,exist_ok=True)
VAZIO=np.zeros
def le_quadro(n,m,s,q,d):
    """a pose de duas maos ganha 24 pixels de cada lado: a ponta do espadao erguido passava do quadro (FOLGA=36 na pasta _mF)"""
    p=f"novos/px_{n}{s}/q{q:02}_d{d}.png"; F=p.replace("_m/","_mF/")
    if not os.path.exists(p): return m,VAZIO(FORMA[s],np.uint8),None
    t=json.load(open(f"novos/px_{n}{s}/tela.json"))
    if s!="_m": return m,np.asarray(Image.open(p).convert("RGBA")),t
    w,h,c=t; t=[w+72,h+72,(c*h+36)/(h+72)]
    return m,np.asarray(Image.open(F).convert("RGBA")) if os.path.exists(F) else np.pad(np.asarray(Image.open(p).convert("RGBA")),((24,24),(24,24),(0,0))),t
def quadros(n):
    """288 normais, 12 da danca e 272 da pose de duas maos (34 por direcao: parado, andar, corte, tiro). O que a peca nao usa fica vazio"""
    o=[]
    le=lambda m,s,q,d:lambda:le_quadro(n,m,s,q,d)
    for g in range(8):
        for q in range(36): o.append(le(f"d{g}_q{q:02}","",q,(g+1)%8))
    for q in range(12): o.append(le(f"danca{q:02}","_z",q,0))
    for g in range(8):
        for k in range(34): o.append(le(f"maos{g}_{k:02}","_m",k,(g+1)%8))
    return Leitor(o)
class Leitor(list):
    """36 camadas x 572 quadros nao cabem na memoria: le do disco so quando pede"""
    def __getitem__(s,i): return list.__getitem__(s,i)()
    def __iter__(s): return (f() for f in list.__iter__(s))
FORMA={s:np.asarray(Image.open(sorted(glob.glob(f"novos/px_mer_nnnnnn{s}/q*.png"))[0])).shape for s in("","_z","_m")}; FORMA["_m"]=(FORMA["_m"][0]+48,FORMA["_m"][1]+48,4)
Q={k:quadros(n) for k,n in C.items()}; N=len(Q["corpo"]); caixa=[]; sumiu=0
for i in range(N):
    A=[Q[k][i][1] for k in C]; assert len({a.shape for a in A})==1; u=np.any([a[...,3]>0 for a in A],0)
    if u[0].any() or u[-1].any() or u[:,0].any() or u[:,-1].any(): print("ENCOSTA NA BORDA",Q["corpo"][i][0])
    sumiu=0 if i>=288 else max(sumiu,max(int(((A[0][...,3]>0)&(a[...,3]==0)).sum()) for a in A if a.any())); r,c=np.nonzero(u); caixa.append((r.min(),r.max()+1,c.min(),c.max()+1))
W=4096; x=y=1; h=0; P=[None]*N
for i in sorted(range(N),key=lambda i:caixa[i][0]-caixa[i][1]):
    y0,y1,x0,x1=caixa[i]
    if x+x1-x0+1>W: x=1; y+=h+2; h=0
    h=max(h,y1-y0); P[i]=(int(x),int(y)); x+=x1-x0+2
H=y+h+1; assert H<=4096,H; S=[]
for k,n in C.items():
    tem=sum(bool(x[1].any()) for x in Q[k]); quer=284+20 if n=="mer_nnnndn" else 300 if n[8:]!="nn" else 572; quer=300 if n=="mer_nnnnvn" else quer; tem>=min(quer,300 if n[8:]!="nn" else 572)*.9 or print("FALTA QUADRO",k,tem,quer)
    F=np.zeros((H,W,4),np.uint8)
    for i,((y0,y1,x0,x1),(x,y)) in enumerate(zip(caixa,P)):
        m,a,t=Q[k][i]; b=Q["corpo"][i][1]; a=a.copy()
        if k!="corpo" and a.any(): a[~peca(a,b,k.startswith("calca"),C[k][8:]!="nn")]=0
        F[y:y+y1-y0,x:x+x1-x0]=a[y0:y1,x0:x1]
        if k=="corpo": (w,hh,c)=t; S.append(dict(nome=m,x=x,y=y,w=int(x1-x0),h=int(y1-y0),pivoX=round(float(a.shape[1]/2-x0),2),pivoY=round(float((hh-hh*c)*4/B+(a.shape[0]-round(hh*4/B))/2-y0),2)))
    Image.fromarray(F).save(f"{out}/{k}.png",optimize=True); print(k,F.shape,int((F[...,3]>0).sum()),os.path.getsize(f"{out}/{k}.png")//1024,"KB")
v=json.load(open(sys.argv[2]))["velocidadeDoPasso"]; json.dump(dict(pixelsPorUnidade=PPU,sprites=S,quadrosPorDirecao=36,quadroDoGolpe=GOLPE,velocidadeDoPasso=v,acoes=[dict(inicio=a,quantidade=b,tempo=t) for _,a,b,t in ACOES]),open(out+"/corpo.json","w"))
print("pixels do corpo que alguma camada apaga, no pior quadro:",sumiu)
ORDEM=("calca","bota","armadura","elmo","escudo","arma"); PROVA={"mer_"+(l*5+"n" if l in "dv" else l*6):tuple(ids[i] for i in((2,3,1,0,4) if l in "dv" else (2,3,1,0,5,4))) for l,ids in dict(IDS,c="tricornio_capitao casaco_capitao calca_listrada bota_conves espada_capitao broquel_capitao".split(),f="elmo_ferro peitoral_ferro calca_malha greva_ferro machado_lenha escudo_ferro".split()).items() if l in "cfjdkv"}; _g=IDS["g"]; PROVA.update(mer_ggggcc=(_g[2],_g[3],_g[1],_g[0],"broquel_capitao","espada_capitao"),mer_ggggvn=(_g[2],_g[3],_g[1],_g[0],"espadao_lich"))
pior={}
for par,ks in PROVA.items():   # prova: juntar as camadas da o mesmo desenho aprovado?
    V=quadros(par); d=t=0; W=[]
    for i in range(N):
        if not V[i][1].any(): continue   # a prova desenha so alguns quadros
        b=Q["corpo"][i][1]; a=junta(b,[(Q[k][i][1],k.startswith("calca"),C[k][8:]!="nn") for k in ks])
        f=V[i][1]; assert f.shape==a.shape; e=int((a!=f).any(-1).sum()); n=int((f[...,3]>0).sum()); d+=e; t+=n; W.append((e/n,i))
    W.sort(reverse=True); print(par,f"{100*d/t:.2f}% diferente do desenho aprovado; piores",[(Q["corpo"][i][0],f"{100*e:.0f}%") for e,i in W[:6]])
    L=[]
    for _,i in W[:4]+[w for w in W if w[1]>=288][:3]:
        b=Q["corpo"][i][1]; a=junta(b,[(Q[k][i][1],k.startswith("calca"),C[k][8:]!="nn") for k in ks])
        L.append(np.concatenate([a,V[i][1]],0))
    h=max(x.shape[0] for x in L); w=max(x.shape[1] for x in L); I=Image.new("RGB",(w*len(L),h),(90,72,106))
    for n,x in enumerate(L): y=Image.fromarray(x); I.paste(y,(n*w,0),y)
    I.save(f"prova_{par}.png")
