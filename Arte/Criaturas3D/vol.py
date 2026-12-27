"""escultura por volume: formas organicas fundidas (campo de distancia) -> malha limpa, com pintura e oclusao calculadas do volume"""
import numpy as np, openvdb, bpy, math
A_=lambda *p: np.array(p,np.float32)
class Vol:
    def __init__(s,lo,hi,h,sim=True):
        s.lo,s.h,s.sim=A_(*lo),h,sim; s.n=tuple(int(math.ceil((b-a)/h))+1 for a,b in zip(lo,hi)); s.f=np.full(s.n,.25,np.float32); s.ax=[s.lo[i]+np.arange(s.n[i],dtype=np.float32)*h for i in range(3)]
    def copia(s,f): v=Vol.__new__(Vol); v.__dict__.update(s.__dict__); v.f=f.astype(np.float32); return v
    def xyz(s): x=s.ax[0][:,None,None]; return (np.abs(x) if s.sim else x),s.ax[1][None,:,None],s.ax[2][None,None,:]
    def _op(s,c,R,fn,k,sub):
        """so mexe na caixa em volta da peca (e no espelho dela)"""
        R=R+k+.05; ix=[]
        for i in range(3):
            a=np.abs(s.ax[0]) if i==0 and s.sim else s.ax[i]; w=np.nonzero(np.abs(a-c[i])<R)[0]
            if not len(w): return s
            ix.append(slice(w[0],w[-1]+1))
        x=s.ax[0][ix[0]][:,None,None]; x=np.abs(x) if s.sim else x; b=fn(x,s.ax[1][ix[1]][None,:,None],s.ax[2][ix[2]][None,None,:]).astype(np.float32); a=s.f[tuple(ix)]
        if sub: b=-b; h=np.clip(.5-.5*(b-a)/k,0,1); r=b*(1-h)+a*h; r=a*(h)+b*(1-h)+k*h*(1-h)
        else: h=np.clip(.5+.5*(b-a)/k,0,1); r=b*(1-h)+a*h-k*h*(1-h)
        s.f[tuple(ix)]=r; return s
    def elip(s,c,r,k=.04,rot=(0,0,0),sub=False):
        c,r=A_(*c),A_(*r); M=euler(rot)
        def fn(x,y,z):
            p=[x-c[0],y-c[1],z-c[2]]; q=[M[0][i]*p[0]+M[1][i]*p[1]+M[2][i]*p[2] for i in range(3)]; k0=np.sqrt(sum((q[i]/r[i])**2 for i in range(3))); k1=np.sqrt(sum((q[i]/r[i]**2)**2 for i in range(3))); return k0*(k0-1)/np.maximum(k1,1e-5)
        return s._op(c,float(r.max()),fn,k,sub)
    def cap(s,a,b,ra,rb=None,k=.04,sub=False):
        a,b=A_(*a),A_(*b); rb=ra if rb is None else rb; d=b-a; L=float(d@d)+1e-9
        def fn(x,y,z): t=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1]+(z-a[2])*d[2])/L,0,1); return np.sqrt((x-a[0]-t*d[0])**2+(y-a[1]-t*d[1])**2+(z-a[2]-t*d[2])**2)-(ra+(rb-ra)*t)
        return s._op((a+b)/2,float(np.linalg.norm(d))/2+max(ra,rb),fn,k,sub)
    def linha(s,pts,rs,k=.02,sub=False):
        for i in range(len(pts)-1): s.cap(pts[i],pts[i+1],rs[i],rs[i+1],k,sub)
        return s
    def caixa(s,c,t,k=.01,rot=(0,0,0),arr=.008,sub=False):
        c,t=A_(*c),A_(*t); M=euler(rot)
        def fn(x,y,z): p=[x-c[0],y-c[1],z-c[2]]; q=[np.abs(M[0][i]*p[0]+M[1][i]*p[1]+M[2][i]*p[2])-t[i]+arr for i in range(3)]; return np.sqrt(sum(np.maximum(u,0)**2 for u in q))+np.minimum(np.maximum(np.maximum(q[0],q[1]),q[2]),0)-arr
        return s._op(c,float(np.linalg.norm(t)),fn,k,sub)
    def le(s,P):
        """valor do campo em pontos quaisquer (trilinear)"""
        q=(P-s.lo)/s.h; q=np.clip(q,0,np.array(s.n)-1.001); i=q.astype(int); f=q-i; o=0
        for a in(0,1):
            for b in(0,1):
                for c in(0,1): o=o+s.f[i[:,0]+a,i[:,1]+b,i[:,2]+c]*(f[:,0] if a else 1-f[:,0])*(f[:,1] if b else 1-f[:,1])*(f[:,2] if c else 1-f[:,2])
        return o
    def malha(s):
        g=openvdb.FloatGrid(1.); g.copyFromArray(s.f); p,t,q=g.convertToPolygons(isovalue=0.,adaptivity=0.); P=np.asarray(p,np.float32)*s.h+s.lo; F=[tuple(map(int,x)) for x in q]+[tuple(map(int,x)) for x in t]; return P,F
    def normal(s,P):
        e=s.h; G=np.stack([s.le(P+e*np.eye(3,dtype=np.float32)[i])-s.le(P-e*np.eye(3,dtype=np.float32)[i]) for i in range(3)],-1); return G/np.maximum(np.linalg.norm(G,axis=1,keepdims=True),1e-6)
def euler(r):
    a,b,c=[math.radians(x) for x in r]; X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); Y=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]); Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]); return Z@Y@X
def ruido(P,esc,s=0):
    """ruido de valor suave 3D (-1..1)"""
    q=P*np.asarray(esc,np.float32)+37.7*s+100; i=np.floor(q).astype(np.int64); f=q-i; f=f*f*(3-2*f); o=0
    H=lambda x,y,z:((np.sin(x*127.1+y*311.7+z*74.7+s*19.19)*43758.5453)%1)*2-1
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): o=o+H(i[:,0]+a,i[:,1]+b,i[:,2]+c)*(f[:,0] if a else 1-f[:,0])*(f[:,1] if b else 1-f[:,1])*(f[:,2] if c else 1-f[:,2])
    return o
def borra3(f,n):
    for _ in range(n):
        for ax in range(3): f=(np.roll(f,1,ax)+np.roll(f,-1,ax)+2*f)/4
    return f
