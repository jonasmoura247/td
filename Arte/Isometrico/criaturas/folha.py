import pickle,sys
from PIL import Image
N=sys.argv[2:] or "lobo esqueleto zumbi rato aranha".split(); I=[]
for n in N: a=pickle.load(open(f"dados/{n}_teste.pkl","rb"))[0]; print(n,a[2].shape,"CORTADO" if a[5] else ""); im=Image.fromarray(a[2]); I.append(im.resize((im.width*int(sys.argv[1]),im.height*int(sys.argv[1])),0))
S=Image.new("RGB",(sum(i.width+40 for i in I)+40,max(i.height for i in I)+80),(96,110,80)); x=40
for i in I: S.paste(i,(x,S.height-40-i.height),i); x+=i.width+40
S.save("ver.png")
