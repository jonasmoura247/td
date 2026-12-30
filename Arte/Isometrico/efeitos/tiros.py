"""Tiros das torres de gelo, vento e óleo, a poça e o respingo de óleo, em pixel art. python tiros.py <pasta Resources/Efeitos>"""
import sys,math,random
from elementos import Tela,GELO,VENTO,OLEO,poca
from impacto import grava,batida
def rumo(d):                                                 # direção d (de 16) no chão, vista na tela: a mesma conta das armas
    a=d*math.pi/8; c,s=math.cos(a),math.sin(a); return math.atan2((c-s)*24.04,(c+s)*48.08)
def desenhos():
    D={}
    def pega(nome,n,w,h,c,fn):
        q=[]
        for f in range(n): t=Tela(w,h,*c); fn(t,f,n); q.append((t.img(),t.c))
        D[nome]=q
    for d in range(16):
        g=rumo(d); c,s=math.cos(g),math.sin(g)
        def gelo(t,f,n):
            for i,(u,v,k) in enumerate(((-15,-3,2.6),(-21,3,2.),(-27,-1,1.4))): t.bola(c*(u-f*3)-s*v,s*(u-f*3)+c*v,k,GELO[3:],-5)
            t.cristal(-c*13,-s*13,g+math.pi/2,30,11,5); t.cristal(-c*10+s*4,-s*10-c*4,g+math.pi/2+.34,15,6,4); t.cristal(-c*10-s*4,-s*10+c*4,g+math.pi/2-.34,15,6,4)
            p=(4+f*7); t.bola(c*p-s*1,s*p+c*1,1.6,[(255,255,255)],40); t.contorno(GELO[0])
        pega(f'gelo_d{d:02}',2,72,72,(36,36),gelo)
        def oleo(t,f,n):
            for i in range(5,-1,-1): u=i/5; w=math.sin(i*1.9+f*2.4)*2.4*u; t.bola(-c*24*u-s*w,-s*24*u+c*w,9.5*(1-.72*u),OLEO,20-i,1,.10,f+i)
            t.bola(-3,-4,2.2,[OLEO[-1],(214,206,236)],60); t.contorno((6,4,10))
        pega(f'oleo_d{d:02}',2,64,64,(32,32),oleo)
    def vento(t,f,n):
        fase=2*math.pi*f/n
        for k in range(3):
            a0=fase+k*2.094
            for i in range(26): u=i/25; r=4+13*u; a=a0+u*2.5; t.bola(math.cos(a)*r,math.sin(a)*r*.8,3.4*(1-u)+.9,VENTO[1:],10-i*.1)
        t.bola(0,0,4.2,VENTO[2:],30); t.contorno(VENTO[0])
    pega('vento',6,52,46,(26,23),vento)
    def chao(t,f,n): poca(t,78,38,OLEO,f/n,0,1.3); [poca(t,x,y,OLEO[:4],0,z,i) for i,(x,y,z) in enumerate(())]; [t.bola(math.cos(i*1.9)*52,math.sin(i*1.9)*22-2*math.sin(math.pi*((f/n+i*.27)%1)),3.6*math.sin(math.pi*((f/n+i*.27)%1))+.4,OLEO[1:],i) for i in range(5)]; t.contorno((6,4,10))
    pega('poca',8,190,100,(95,50),chao)
    D['splash']=batida(OLEO[1:],'gota',9,True)
    return D
if __name__=='__main__': grava(desenhos(),sys.argv[1],'tiros')
