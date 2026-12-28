"""junta corpos, armas e efeitos nas folhas que o jogo carrega. monta_torres.py pasta_torres pasta_fx gas.png gas.json assets -> Resources/Torres/{raca} e Resources/Efeitos/efeitos (.png + .json)"""
import sys,json,os
import numpy as np
from PIL import Image
T,FX,GAS,GJ,A=sys.argv[1:6]; op=lambda p:np.array(Image.open(p).convert("RGBA")); J=lambda p:json.load(open(p))
# comprimento da arma, inclinacao e altura do eixo: mesmas medidas do armas.py, para o tiro sair da boca
BOCA=dict(besta=dict(anao=(1.2,.14,.62)),fogo=dict(goblin=(1.15,.2,.64),humano=(1.35,.17,.64),elfo=(1.4,.17,.66),anao=(.95,.42,.6)),veneno=dict(goblin=(1,.4,.62),humano=(1.3,.17,.64),elfo=(1.4,.17,.66),anao=(1.15,.17,.62)))
def salva(caminho,itens,L,**extra):                          # itens: nome, imagem, pivo x, pivo y
    c=[]
    for n,a,px,py in itens:
        ys,xs=np.nonzero(a[...,3]); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; c.append((n,a[y0:y1,x0:x1],px-x0,py-y0))
    c.sort(key=lambda q:-q[1].shape[0]); x=y=h=0; S=[]
    for n,a,px,py in c:
        if x+a.shape[1]+2>L: x=0; y+=h+2; h=0
        S.append(dict(nome=n,x=x,y=y,w=a.shape[1],h=a.shape[0],pivoX=float(px),pivoY=float(py),_a=a)); x+=a.shape[1]+2; h=max(h,a.shape[0])
    F=np.zeros((y+h,L,4),np.uint8)
    for s in S: a=s.pop("_a"); F[s["y"]:s["y"]+s["h"],s["x"]:s["x"]+s["w"]]=a
    for s in S: s.update({k:int(s[k]) for k in "xywh"})
    assert y+h<=4096 and not ((F[...,3]>0)&(F[...,3]<255)).any(),(caminho,F.shape); S.sort(key=lambda s:s["nome"]); os.makedirs(os.path.dirname(caminho),exist_ok=True)
    Image.fromarray(F).save(caminho+".png",optimize=True); json.dump(dict(pixelsPorUnidade=32,sprites=S,**extra),open(caminho+".json","w",newline="\n"),separators=(",",":")); print(os.path.basename(caminho),F.shape,len(S))
C=op(T+"/corpo.png"); CP=J(T+"/corpo_pe.json"); AR=[(op(f"{T}/armas_{n}.png"),J(f"{T}/armas_{n}.json")) for n in range(4)]
for r in ("goblin","humano","elfo","anao"):
    it=[];bo=[]
    for n,(F,D) in enumerate(AR):
        e=.92+.02*n
        for t in ("besta","fogo","veneno"):
            X,Y,alt,_=CP[f"torre_{r}_{t}_{n}"]; piso=round(alt*58.89); it.append((f"corpo_{t}_{n}",C[max(0,Y-275):Y+45,X-90:X+90],90,min(275,Y))); L,inc,al=BOCA[t].get(r,(1.3,.1,.8)); bo.append(dict(nome=f"{t}_{n}",piso=piso/32,altura=al*e*58.89/32,comprimento=L*e,inclinacao=inc))
            for k,q in D.items():
                if k.startswith(f"{r}_{t}_{n}_"): it.append((f"arma_{t}_{n}_"+k.split("_",3)[3],F[q["y"]:q["y"]+210,q["x"]:q["x"]+240],120,165+piso))
    salva(f"{A}/Resources/Torres/{r}",it,3072,bocas=bo)
it=[]
for f,cx,cy,w,h in (("tiros",36,36,72,72),("impactos",135,165,270,210),("combos",216,250,432,315)):
    F=op(f"{FX}/{f}.png")
    for k,(X,Y) in J(f"{FX}/{f}_pe.json").items(): 
        q=F[Y-cy:Y-cy+h,X-cx:X-cx+w]
        if q[...,3].any(): it.append(({"marca_q00":"marcafica_q00"}.get(k,k.replace("marca_","marcasome_")),q,cx,cy))
        else: print("quadro vazio",k)
g=op(GAS); j=J(GJ)["humano_veneno_impacto"]; it+=[(f"gas_q{i:02d}",g[:,i*j["w"]:(i+1)*j["w"]],round(j["px"]),round(j["py"])) for i in range(j["n"]) if g[:,i*j["w"]:(i+1)*j["w"],3].any()]
yy,xx=np.mgrid[-70:71,-140:141]; d=np.hypot(xx,yy*2)
for i,R in enumerate((138,83)): a=np.full((141,281,4),255,np.uint8); a[...,3]=np.where(d<R,255,0); it.append((("luzfora","luzdentro")[i]+"_q0",a,140,70))
salva(f"{A}/Resources/Efeitos/efeitos",it,2048)
