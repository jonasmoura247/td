"""Poca de lava: a poca de gosma com as cores da lava e uma borda de crosta. Pode rodar de novo. lava.py <TD/Assets/Resources/Efeitos/poderes>"""
import sys,json,numpy as np
from PIL import Image
P=sys.argv[1]; T={(74,140,24):(214,66,18),(120,192,36):(250,136,34),(176,232,56):(255,184,60),(228,255,132):(255,232,132)}; CROSTA=(96,24,16)
d=json.load(open(P+'.json',encoding='utf8')); S=[s for s in d['sprites'] if not s['nome'].startswith('lava_')]; h=max(s['y']+s['h'] for s in S)+1
G=[s for s in S if s['nome'].startswith('gosma_')]; I=np.array(Image.open(P+'.png').convert('RGBA'))[:h]; L=I.shape[1]; w,a=G[0]['w'],G[0]['h']; c=L//(w+2); n=-(-len(G)//c)
o=np.zeros((h+n*(a+2),L,4),np.uint8); o[:h]=I
for i,s in enumerate(G):
    q=I[s['y']:s['y']+a,s['x']:s['x']+w].copy(); m=q[...,3]>0; v=np.pad(m,3); r=q.copy()
    for k,cor in T.items(): r[(q[...,:3]==k).all(-1)&m,:3]=cor
    dentro=np.logical_and.reduce([v[3+y:3+y+a,3+x:3+x+w] for y,x in((3,0),(-3,0),(0,3),(0,-3))]); r[m&~dentro,:3]=CROSTA
    x,y=1+i%c*(w+2),h+1+i//c*(a+2); o[y:y+a,x:x+w]=r; S.append(dict(s,nome=s['nome'].replace('gosma','lava'),x=x,y=y))
Image.fromarray(o).save(P+'.png'); d['sprites']=S; json.dump(d,open(P+'.json','w',encoding='utf8'),separators=(',',':')); print(o.shape,len(S))
