"""mesmo render, outra pintura: negro.py <passes de origem> <passes de destino> <hum_w|anao_w|hum_m|anao_m>; troca as paletas de pele, cabelo e roupa"""
import sys,os,json
o,d,t=sys.argv[1:]; C=dict(p_negro=("12080a 28140f 41241a 5e3826 7b4e35 9c6b4a c4966e",(.46,.95,.14,14,.18)),cab_p=("08080c 15131a 25212a 3a343e 575060",None),iris_m=("5a3418 9a6434",None),azul_t=("101c2c 1c344e 2c5478 447aa0 74a8c4",(.46,.95,0,1,.16)),ocre=("2c1c0c 583814 8c5c1e bc862e e0b050",(.46,.95,0,1,.16)),verde_c=("0c1c12 163620 22562f 388044 5ca45e 90c684",None))
T=dict(p_hum="p_negro",p_anao="p_negro",cab_l="cab_p",cab_a="cab_p",cab_r="cab_p",cab_n="cab_p",iris_v="iris_m")|dict(hum_w=dict(rubro="azul_t"),anao_w=dict(ocre="verde_c"),hum_m=dict(tunica="ocre",marrom="azul_t"),anao_m=dict(tunica="azul_t"))[t]
os.makedirs(d,exist_ok=True); [os.path.exists(f"{d}/{f}") or os.link(f"{o}/{f}",f"{d}/{f}") for f in os.listdir(o) if f.endswith(".png") or f=="tela.json"]
M=json.load(open(o+"/mats.json")); json.dump([[n,C[T[n]][0],C[T[n]][1] or a] if n in T else [n,p,a] for n,p,a in M],open(d+"/mats.json","w")); print(d,[n for n,_,_ in M if n in T])
