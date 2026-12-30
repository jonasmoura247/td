"""Junta os 88 ícones em uma folha para o jogo: nome = raca_caminho_ordem (goblin_0_3)."""
import json,os
from PIL import Image
from icones import todos,I,T
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../TD/Assets/Resources/Talentos/icones')
P=T+2; f=Image.new('RGBA',(11*P,8*P)); L=[]
for n,(r,cam,k,h,i) in enumerate(todos()):
    x,y=n%11*P+1,n//11*P+1; f.paste(i,(x,y)); L.append(dict(nome=f"{r}_{[c[0] for c in I[r]].index(cam)}_{k}",x=x,y=y,w=T,h=T,pivoX=T//2,pivoY=T//2))
assert len({q['nome'] for q in L})==88
f.save(D+'.png'); json.dump(dict(pixelsPorUnidade=32,sprites=L),open(D+'.json','w'),separators=(',',':'))
