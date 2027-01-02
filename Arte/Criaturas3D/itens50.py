"""itens50.py <Resources/Herois>: junta os 14 icones que ja estao no jogo com os 36 novos, em casas de 56"""
import sys,json; from PIL import Image; from folha22 import icone; from ids36 import IDS
R=sys.argv[1]; J=json.load(open(R+"/itens.json")); F=Image.open(R+"/itens.png").convert("RGBA"); ic=dict(bota_conves=('c',3),greva_ferro=('f',3)); novos={i for s in IDS.values() for i in s}
I=[(s["nome"],icone(*ic[s["nome"]]) if s["nome"] in ic else F.crop((s["x"],s["y"],s["x"]+s["w"],s["y"]+s["h"]))) for s in J["sprites"] if s["nome"] not in novos]+[(n,icone(l,i)) for l,s in IDS.items() for i,n in enumerate(s)]
assert len(I)==50; O=Image.new("RGBA",(8*56,7*56)); S=[]
for k,(n,a) in enumerate(I):
    x,y=1+k%8*56,1+k//8*56; O.paste(a,(x,y)); S.append(dict(nome=n,x=x,y=y,w=a.width,h=a.height,pivoX=a.width/2,pivoY=a.height/2))
O.save("itens50.png"); json.dump(dict(J,sprites=S),open("itens50.json","w")); print(O.size,len(S),"maior",max(max(s["w"],s["h"]) for s in S))
