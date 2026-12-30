"""sombra.py Natural1 [Gelo Gelo2 Magma3 ...] | castelos : sombra de verdade (sol baixo, da esquerda e de tras) nas folhas prontas do Unity, pela profundidade guardada em f/.
Sempre parte das folhas do commit ANTES, entao pode rodar de novo. Tamanhos, nomes e .json nao mudam. Mapa refeito pelo recorte.py: commitar sem sombra e trocar ANTES."""
import sys,io,json,re,subprocess,numpy as np
from PIL import Image,ImageFilter
ANTES="8a7bf03f"; OUT="../../../TD/Assets/Sprites/Isometrico/"; E=48.083; W,H=3840,2160
def antes(n): return np.asarray(Image.open(io.BytesIO(subprocess.run(["git","show",f"{ANTES}:TD/Assets/Sprites/Isometrico/{n}.png"],capture_output=True,check=True).stdout)).convert("RGBA")).copy()
folha=lambda n:json.load(open(OUT+n+".json"))
def salva(a,n):
    if n.startswith("Chao"): a=a[...,:3]
    c,i=np.unique(a.reshape(-1,a.shape[2]),axis=0,return_inverse=True)
    if len(c)>256: Image.fromarray(a).save(OUT+n+".png",optimize=True); return
    I=Image.fromarray(i.reshape(a.shape[:2]).astype("uint8"),"P"); I.putpalette(c[:,:3].tobytes()); I.save(OUT+n+".png",optimize=True,**(dict(transparency=bytes(c[:,3].tolist())) if a.shape[2]==4 else {}))
def lugar(z,x0,y0):
    """profundidade -> (s,w,altura) de cada pixel; x0,y0 = canto do pedaco no mapa"""
    yy,xx=np.mgrid[0:z.shape[0],0:z.shape[1]].astype("float32"); u=(yy+y0+.5-H/2)/(E/2); alt=(70-(z+30)-.6124*u)/2; return (xx+x0+.5-W/2)/E,u+58.89/(E/2)*alt,alt
R=24; celula=lambda s,w:(np.clip(((w+70)*R).astype(int),0,140*R-1),np.clip(((s+45)*R).astype(int),0,90*R-1))
def sombra(quem,onde=None):
    """quem = pontos que fazem sombra; onde = pontos que recebem. A altura da sombra e calculada na grade, nao pixel a pixel"""
    G=np.full((140*R,90*R),-99,"float32")
    for s,w,alt in quem: np.maximum.at(G,celula(s,w),alt)
    G=np.asarray(Image.fromarray(G).filter(ImageFilter.MaxFilter(3))); S=np.full_like(G,-99)
    for t in np.arange(.12,4.6,.06): i,j=round(t*.55*R),round(t*R); np.maximum(S[i:,j:],G[:G.shape[0]-i,:G.shape[1]-j]-t*.62,out=S[i:,j:])
    s,w,alt=onde or quem[0]; m=S[celula(s,w)]>alt+.10
    return np.asarray(Image.fromarray((m*255).astype("uint8")).filter(ImageFilter.ModeFilter(7)))>127
def tinge(a,m,brilha,claro):
    """mundo que ja e escuro escurece menos, senao some"""
    k=np.clip((112-claro)/30,0,1); geral=np.array((.78,.79,.88))*(1-k)+np.array((.93,.93,.97))*k; som=np.array((.48,.55,.76))*(1-k)+np.array((.60,.64,.80))*k
    v=a[...,:3].astype(float)*geral; L=v.mean(-1,keepdims=True); v=L+(v-L)*1.05; v=np.where(m[...,None],v*som,v); v=np.where(brilha[...,None],a[...,:3],v); o=a.copy(); o[...,:3]=np.clip(v,0,255); return o
def fonte(N): return "gelo/f/b" if N=="Gelo" else f"natural/f/c{'gelo_' if N.startswith('Gelo') else ''}{N[4:] if N.startswith('Gelo') else re.sub(r'([a-z])(\d)',r'\1_\2',N.lower()).replace('natural_','')}"
def materiais(B,sufixo):
    try: return np.load(f"{B}_{sufixo}_m.npy")
    except FileNotFoundError: M=np.zeros((H,W),"uint8")
    for i,(x,y) in enumerate([(0,0),(1888,0),(0,1048),(1888,1048)]): p=np.load(f"{B}_p{i}_m.npy"); d=M[y:y+p.shape[0],x:x+p.shape[1]]; d[:]=p[:d.shape[0],:d.shape[1]]
    return M
def brilho(B,sufixo,lava):
    T=[t[0] for t in json.load(open(f"{B}_{'p0' if sufixo=='base' else sufixo}.json"))]; return np.isin(materiais(B,sufixo),[i for i,n in enumerate(T) if n.startswith("fx") or n=="brasa" or lava and n in("agua","queda")])
def mapa(N):
    B=fonte(N); chao=antes("Chao"+N); assert (chao[...,:3]==np.asarray(Image.open(B+"_base.png").convert("RGB"))).all(),"outra foto: "+N
    z=np.load(B+"_base_z.npy").astype("float32"); g=json.load(open(B+"_fogos.json")); ax,ay=g.get("ac",(2850,200)); c=np.load(B+"_goblin0_z.npy"); p=z[ay:ay+c.shape[0],ax:ax+c.shape[1]]; np.minimum(p,c[:p.shape[0],:p.shape[1]],out=p)
    # o castelo faz sombra, mas o chao embaixo dele continua chao
    chaoz=lugar(np.load(B+"_base_z.npy").astype("float32"),0,0); m=sombra([lugar(z,0,0),chaoz],chaoz)
    lava=N.startswith("Magma"); br=brilho(B,"base",lava); claro=chao[...,:3].mean(); novo=tinge(chao,m,br,claro); salva(novo,"Chao"+N); fora=0
    def pecas(n,quadros=None):
        nonlocal fora
        try: j=folha(n)
        except FileNotFoundError: return
        a=antes(n); o=a.copy(); P={q["nome"]:q for q in j["posicoes"]}
        for q in j["sprites"]:
            nome=q["nome"]; pos=P["castelo"] if nome.startswith("sombra") else P[nome.rsplit("_",1)[0]] if n.startswith("Agua") else P.get(nome)
            x0,y0=round(pos["x"]*32+W/2-q["pivoX"]),round(H/2-pos["y"]*32-q["pivoY"]); t=a[q["y"]:q["y"]+q["h"],q["x"]:q["x"]+q["w"]]
            ys,xs=np.clip(np.arange(y0,y0+q["h"]),0,H-1),np.clip(np.arange(x0,x0+q["w"]),0,W-1); M=m[np.ix_(ys,xs)]
            if n.startswith("Mapa"): assert (t[t[...,3]>0]==chao[np.ix_(ys,xs)][t[...,3]>0]).all(),(n,nome)
            luz=np.full(M.shape,lava) if n.startswith("Agua") else br[np.ix_(ys,xs)] if n.startswith("Mapa") else np.zeros(M.shape,bool)
            o[q["y"]:q["y"]+q["h"],q["x"]:q["x"]+q["w"]]=tinge(t,M,luz,claro); fora+=1
        o[a[...,3]==0]=0; salva(o,n)
    pecas("Mapa"+N); pecas("Agua"+N)
    if N not in("Natural1","Gelo"): pecas("Sombras"+N)
    print(N,"sombra %.0f%%"%(m.mean()*100),"luz %.0f -> %.0f"%(claro,novo[...,:3].mean()),"pecas",fora,flush=True); return m,claro
def castelos(n,N):
    """o castelo faz sombra nele mesmo; a sombra no chao da primeira fase mora na mesma folha"""
    B=fonte(N); g=json.load(open(B+"_fogos.json")); ax,ay=g.get("ac",(2850,200)); j=folha(n); a=antes(n); o=a.copy(); m0,claro=mapa(N); pos=j["posicoes"][0]; claro=120; B="gelo/f/j" if N=="Gelo" else B
    for q in j["sprites"]:
        r=q["nome"].split("_"); t=a[q["y"]:q["y"]+q["h"],q["x"]:q["x"]+q["w"]]; x0,y0=round(pos["x"]*32+W/2-q["pivoX"]),round(H/2-pos["y"]*32-q["pivoY"])
        if r[0]=="sombra": M=m0[y0:y0+q["h"],x0:x0+q["w"]]; br=np.zeros(M.shape,bool)
        elif r[0]=="castelo":
            S=f"{r[1]}{r[2]}"; z=np.load(f"{B}_{S}_z.npy").astype("float32"); M=sombra([lugar(z,ax,ay)])[y0-ay:y0-ay+q["h"],x0-ax:x0-ax+q["w"]]; br=brilho(B,S,False)[y0-ay:y0-ay+q["h"],x0-ax:x0-ax+q["w"]]
        else: continue
        o[q["y"]:q["y"]+q["h"],q["x"]:q["x"]+q["w"]]=tinge(t,M,br,claro)
    o[a[...,3]==0]=0; salva(o,n); print(n,"ok",flush=True)
for a in sys.argv[1:]:
    if a=="castelos1": castelos("CastelosNatural1","Natural1")
    elif a=="castelos2": castelos("CastelosGelo","Gelo")
    else: mapa(a)
