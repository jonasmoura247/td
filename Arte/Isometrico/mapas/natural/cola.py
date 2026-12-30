"""encaixa as armas no corpo: esconde o que fica atras da ameia, faz contorno e sombra no piso. cola.py pasta estagio -> armas_N.png + .json
cada arma vira uma celula 240x210 com o pe em (120,165); no jogo, esse ponto vai em (pe da torre - altura do piso)"""
import sys,json,numpy as np
from PIL import Image,ImageFilter
O,n=sys.argv[1],int(sys.argv[2]); PPU=68; q3=np.sqrt(.375); DR=np.array([q3,-q3,.5]); RI=np.array([1,1,0])/2**.5; CI=np.cross(DR,RI); SOL=np.array([-.30,-.72,.95])
C=np.array(Image.open(O+"/corpo.png")); CZ=np.load(O+"/corpo_z.npy"); CP=json.load(open(O+"/corpo_pe.json")); S=[];J={}
yy,xx=np.mgrid[-165:45,-120:120]
def frente(z,X,Y,W,H,k):                                     # distancia em direcao a camera, contada do pe
    s=(X-W/2)/48.083; d=(Y-H/2)/24.0415; return 40-z-((s+d)/2*DR[0]+(s-d)/2*DR[1])-(14*k-20)
for parte in range(len(__import__("glob").glob(f"{O}/a{n}_*_z.npy"))):
    im=np.array(Image.open(f"{O}/a{n}_{parte}.png")); z=np.load(f"{O}/a{n}_{parte}_z.npy"); pe=json.load(open(f"{O}/a{n}_{parte}_pe.json")); H,W=z.shape
    for nome,(X,Y,k) in pe.items():
        r,t=nome.split("_")[:2]; BX,BY,alt,bk=CP[f"torre_{r}_{t}_{n}"]; sl=np.s_[Y-165:Y+45,X-120:X+120]; a=im[sl].copy(); az=frente(z[sl],X,Y,W,H,k); by=BY-round(alt*58.89); bs=np.s_[by-165:by+45,BX-90:BX+90]; b=np.zeros((210,240,4),np.uint8); b[:,30:210]=C[bs]; cz=np.full((210,240),99.); cz[:,30:210]=CZ[bs]; bz=frente(cz,BX,BY,*CZ.shape[::-1],bk)-alt*.5      # -alt*DR.z: mesmo zero da arma (piso)
        arm=(a[...,3]>0)&(np.abs(az)<6);   # sobra de celula vizinha esta em outra profundidade
        tem=b[...,3]>0; vis=arm&~(tem&(bz>az+.03)); P=lambda f:(xx/PPU)[...,None]*RI-(yy/PPU)[...,None]*CI+f[...,None]*DR
        w=P(az)[arm]; w=w-SOL*(np.maximum(w[:,2],0)/SOL[2])[:,None]; sx=np.rint(w@RI*PPU).astype(int)+120; sy=np.rint(-w@CI*PPU).astype(int)+165; ok=(sx>=0)&(sx<240)&(sy>=0)&(sy<210); som=np.zeros(arm.shape,bool); som[sy[ok],sx[ok]]=True; som=np.array(Image.fromarray(som).convert("L").filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)))>0
        chao=tem&(np.abs(P(bz)[...,2])<.16); o=np.zeros_like(a); som&=chao; o[som]=np.c_[(b[som][:,:3]*[.60,.60,.74]).astype(np.uint8),np.full(som.sum(),255)]
        v=np.pad(vis,1); viz=v[:-2,1:-1]|v[2:,1:-1]|v[1:-1,:-2]|v[1:-1,2:]; cont=viz&~vis&tem&~arm; o[cont]=np.c_[(b[cont][:,:3]*.34).astype(np.uint8),np.full(cont.sum(),255)]; o[vis]=a[vis]
        J[nome]=dict(i=len(S)); S.append(o)
L=20; F=np.zeros((-(-len(S)//L)*210,L*240,4),np.uint8)
for i,o in enumerate(S): y,x=i//L*210,i%L*240; F[y:y+210,x:x+240]=o; J[list(J)[i]]=dict(x=x,y=y)
Image.fromarray(F).save(f"{O}/armas_{n}.png"); json.dump(J,open(f"{O}/armas_{n}.json","w")); a=F[...,3]; print("armas",n,len(S),"meio transparente",int(((a>0)&(a<255)).sum()))
