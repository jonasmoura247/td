import pickle
from PIL import Image, ImageDraw, ImageFont
N=dict(orc="Orc",ogro="Orc Grande",tigre="Tigre",minotauro="Minotauro",golem="Golem de Pedra",lobo="Lobo",esqueleto="Esqueleto",zumbi="Zumbi",rato="Rato",aranha="Aranha",formiga="Formiga",espantalho="Espantalho",amazona="Amazona",harpia="Harpia",fada="Fada",pirata="Heroi Pirata",goblin_chefe="Chefe Goblin")
N["pirata"]="Herói Pirata"; F=3; cw,ch=310,176; P=[]; L=list(N); fo=ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf",34)
for pg in (L[:9],L[9:]):
    S=Image.new("RGB",(cw*3,ch*3),(120,132,84)); d=ImageDraw.Draw(S)
    for k,n in enumerate(pg):
        I={(a,b):(im,x,y) for a,b,im,x,y,c in pickle.load(open(f"dados/{n}_teste.pkl","rb"))}
        for j,c in enumerate([(0,0),(7,0)]):
            im,x,y=I[c]; ox,oy=k%3*cw+84+j*142,k//3*ch+138; g=28 if n in("ogro","golem","orc","minotauro","aranha") else 20; d.ellipse((ox-g,oy-g//3,ox+g,oy+g//3),fill=(80,94,72)); a=Image.fromarray(im); S.paste(a,(ox+x,oy+y),a)
    S=S.resize((cw*3*F,ch*3*F),0); d=ImageDraw.Draw(S)
    for k,n in enumerate(pg): d.text((k%3*cw*F+18,k//3*ch*F+8),N[n],font=fo,fill="white",stroke_width=3,stroke_fill=(20,13,32))
    p=f"criaturas_{len(P)+1}.png"; S.save(p); P.append(p); print(p,S.size)
