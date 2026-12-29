"""junta os 4 pedacos do mapa grande. cola4.py base [raca:estado...] -> base_base.png, _base_z.npy, _base_m.npy e uma vista com o castelo"""
import sys,json,numpy as np
from PIL import Image
g=sys.argv[1]; I=np.zeros((2160,3840,4),"uint8"); Z=np.zeros((2160,3840),np.float32); M=np.zeros((2160,3840),np.int16)
for i,(x,y) in enumerate(((0,0),(1920,0),(0,1080),(1920,1080))): c=(slice(32*(y>0),32*(y>0)+1080),slice(32*(x>0),32*(x>0)+1920)); I[y:y+1080,x:x+1920]=np.asarray(Image.open(f"{g}_p{i}.png"))[c]; Z[y:y+1080,x:x+1920]=np.load(f"{g}_p{i}_z.npy")[c]; M[y:y+1080,x:x+1920]=np.load(f"{g}_p{i}_m.npy")[c]
print("furos",int((I[...,3]==0).sum())); Image.fromarray(I).save(g+"_base.png"); np.save(g+"_base_z.npy",Z); np.save(g+"_base_m.npy",M)
for q in sys.argv[2:]: q=q.replace(":",""); J=I.copy(); x,y=json.load(open(g+"_fogos.json")).get("ac",(2850,200)); J[y:y+1160,x:x+990]=np.asarray(Image.open(f"{g}_{q}.png")); Image.fromarray(J[...,:3]).save(f"{g}_vista_{q}.png")
