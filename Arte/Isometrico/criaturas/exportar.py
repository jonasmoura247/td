import pickle,os
import numpy as np
from PIL import Image
O="entrega"; os.makedirs(O,exist_ok=True); I=[]
for n in "lobo esqueleto zumbi rato aranha".split():
    d=pickle.load(open(f"dados/{n}_teste.pkl","rb"))[0]; assert not d[5],n; im=Image.fromarray(d[2]); im=im.resize((im.width*2,im.height*2),0); q=Image.new("RGBA",(im.width+32,im.height+32)); q.paste(im,(16,16)); q.save(f"{O}/{n}.png"); I.append(im)
S=Image.new("RGBA",(sum(i.width for i in I)+48*6,max(i.height for i in I)+64)); x=48
for i in I: S.paste(i,(x,S.height-32-i.height)); x+=i.width+48
S.save(f"{O}/sprite_sheet.png")
for f in sorted(os.listdir(O)):                      # revisao tecnica
    a=np.array(Image.open(f"{O}/{f}")); al=a[...,3]; assert a.shape[2]==4 and set(np.unique(al))<={0,255},f; b=np.concatenate([al[0],al[-1],al[:,0],al[:,-1]]); assert not b.any(),f; assert (a[::2,::2]==a[1::2,1::2]).all(),f
    ys,xs=np.where(al>0); print(f,a.shape[1::-1],"desenho",xs.max()-xs.min()+1,"x",ys.max()-ys.min()+1,"cores",len(np.unique(a[al>0][:,:3],axis=0)))
V=Image.new("RGBA",S.size,(96,110,80,255)); V.alpha_composite(S); V.save("ver.png")
