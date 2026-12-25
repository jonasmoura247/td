import pickle, sys
from PIL import Image, ImageDraw
out, *ns = sys.argv[1:]; f=3; cw, ch = 100, 92; cols=[(0,0),(7,0),(0,3)]; lin=(len(ns)+2)//3
S=Image.new("RGB",(cw*9,ch*lin),(150,112,92)); d=ImageDraw.Draw(S)
for k,n in enumerate(ns):
    I={(a,b):(im,x,y,c) for a,b,im,x,y,c in pickle.load(open(f"dados/{n}_teste.pkl","rb"))}
    print(n, "altura", I[0,0][0].shape[0], "CORTADO" if any(v[3] for v in I.values()) else "")
    for j,c in enumerate(cols):
        im,x,y,_=I[c]; ox=(k%3*3+j)*cw+45; oy=k//3*ch+76; d.ellipse((ox-14,oy-5,ox+14,oy+6),fill=(106,74,70)); a=Image.fromarray(im); S.paste(a,(ox+x,oy+y),a)
S=S.resize((S.width*f,S.height*f),0); d=ImageDraw.Draw(S)
for k,n in enumerate(ns): d.text((k%3*300*f//1+6,k//3*ch*f+4),n,fill="white")
S.save(out)
