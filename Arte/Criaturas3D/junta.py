"""camada = so os pixels da propria peca: mudou em relacao ao corpo nu e a cor nao e de pele, cabelo nem do short"""
import numpy as np
CORPO="2c1218 5a2a26 8e4a38 bc7050 dc9668 f0ba88 fcdcb0 3a4058 6a7690 9ca8bc c8d2dc e8eef0 ffffff"; CALCA="16141a 2e2a2e 4c4542 6c6256 8e8268 b0a482"
def cores(t):
    r=[tuple(int(h[i:i+2],16) for i in(0,2,4)) for h in t.split()]; return r+[tuple(int(c*.55) for c in r[0])]
cod=lambda a:(a[...,0].astype(np.int32)<<16)|(a[...,1].astype(np.int32)<<8)|a[...,2]
FORA=lambda calca:np.array([(r<<16)|(g<<8)|b for r,g,b in cores(CORPO)+[(0x18,0x09,0x0d),(0x1f,0x23,0x30)]+([] if calca else cores(CALCA)+[(0x0c,0x0b,0x0e)])])
CABELO=np.array([(r<<16)|(g<<8)|b for r,g,b in cores(" ".join(CORPO.split()[7:]))+[(0x1f,0x23,0x30)]])
def peca(a,b,calca=False,arma=False):
    """arma ou escudo: branco e cinza fora do cabelo sao da lamina, nao da barba"""
    m=(a!=b).any(-1)&(a[...,3]>0); f=~np.isin(cod(a),FORA(calca))
    return m&(f|(np.isin(cod(a),CABELO)&~((b[...,3]>0)&np.isin(cod(b),CABELO)))) if arma else m&f
def junta(b,L):
    """L=[(imagem,eh_calca)] de baixo para cima"""
    r=b.copy()
    for a,c,*x in L: m=peca(a,b,c,*x); r[m]=a[m]
    return r
