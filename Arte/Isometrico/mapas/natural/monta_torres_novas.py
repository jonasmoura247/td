"""tira da folha de cada raca as torres que ela nao usa mais e poe as de elemento. monta_torres_novas.py pasta_torres_novas Assets"""
import sys,json; import numpy as np; from PIL import Image
T,A=sys.argv[1:3]; op=lambda p:np.array(Image.open(p).convert("RGBA")); J=lambda p:json.load(open(p))
FICA=dict(goblin=("besta","fogo","veneno"),humano=("besta","fogo"),elfo=("besta",),anao=("besta","fogo")); NOVAS=dict(raio="humano",gelo="elfo",vento="elfo",oleo="anao")
BOCA=dict(raio=(1.08,.34,.78),gelo=(1.5,.17,.66),vento=(1.2,.17,.66),oleo=(.98,.30,.62))   # comprimento, inclinacao e altura do eixo, do recursos.py
C=op(T+"/corpo.png"); CP=J(T+"/corpo_pe.json"); AR=[(op(f"{T}/armas_{n}.png"),J(f"{T}/armas_{n}.json")) for n in range(4)]
import os; _s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"monta_torres.py"),encoding="utf8").read(); exec(_s[_s.index("def salva("):_s.index("C=op(")])
for r,fica in FICA.items():
    if r=="goblin": continue
    p=f"{A}/Resources/Torres/{r}"; F=op(p+".png"); d=J(p+".json"); bo=[b for b in d["bocas"] if b["nome"].split("_")[0] in fica]
    it=[(s["nome"],F[s["y"]:s["y"]+s["h"],s["x"]:s["x"]+s["w"]],s["pivoX"],s["pivoY"]) for s in d["sprites"] if s["nome"].split("_")[1] in fica]
    for t in (t for t,q in NOVAS.items() if q==r):
        L,inc,al=BOCA[t]
        for n,(G,D) in enumerate(AR):
            e=.92+.02*n; X,Y,alt,_=CP[f"torre_{r}_{t}_{n}"]; piso=round(alt*58.89); it.append((f"corpo_{t}_{n}",C[max(0,Y-275):Y+45,X-90:X+90],90,min(275,Y))); bo.append(dict(nome=f"{t}_{n}",piso=piso/32,altura=al*e*58.89/32,comprimento=L*e,inclinacao=inc))
            for k,q in D.items():
                if k.startswith(f"{r}_{t}_{n}_"): it.append((f"arma_{t}_{n}_"+k.split("_",3)[3],G[q["y"]:q["y"]+210,q["x"]:q["x"]+240],120,165+piso))
    salva(p,it,3072,bocas=bo)
