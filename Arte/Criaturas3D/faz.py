"""blender ... faz.py -- <tresd> <saida> <quadros|tudo> <direcoes> <criatura>"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mol import *; import importlib
nome=ARG[4]; F=None
for m in("c23","c22","c15","c14","c13","c1","c2","c3","c4","c5","c6","c7","c8","c9","c10","c11","c12","c16","c17","c18","c19","c20","c21"):
    if os.path.exists(AQ+f"/{m}.py"):
        M=importlib.import_module(m); F=getattr(M,nome,None)
        if F: break
g,T=F(); assert len(T) in(36,50,51),len(T); os.makedirs(ARG[1],exist_ok=True)
if "FS" in os.environ: T=[eval(x,vars(M)) for x in os.environ["FS"].split(";")]
if "DANCA" in os.environ: import danca; T=[k|dict(bal=k.get("bal",.8)) for k in danca.da(nome)(g.dz)]; w,h,c=g.H; g.H=(w+80,h+120,(c*h+20)/(h+120))   # pulo e arma no alto pedem tela maior
if "FOLGA" in os.environ: p=int(os.environ["FOLGA"]); w,h,c=g.H; g.H=(w+2*p,h+2*p,(c*h+p)/(h+2*p))   # tela maior, mesmo chao
import json; json.dump(list(map(float,g.H)),open(ARG[1]+"/tela.json","w"))   # largura, altura e fracao do chao
if 'pecas' in sys.modules: sys.modules['pecas'].EST.update(T=T)
if hasattr(g,"roda_tudo"): g.roda_tudo(T,ARG[1],ARG[2],[int(d) for d in ARG[3].split(",")])
else: g.arm["hd"]=list(g.hd); g.fotos(T,ARG[1],ARG[2],[int(d) for d in ARG[3].split(",")],wa0=-28,punho=False)
grava_mats(ARG[1]); diz("fim",nome)
