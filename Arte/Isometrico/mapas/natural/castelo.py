"""castelo humano: muralha de blocos soltos, torres redondas, portao em arco, telhado de telhas uma a uma"""
def parede(p0,p1,z0,z1,esp=.5,alt=.27,mat="muro",fora=None,buracos=(),oid=None):
    """fiadas de pedra desencontradas de p0 a p1"""
    p0,p1=A(*p0),A(*p1); c=np.linalg.norm(p1-p0); d=(p1-p0)/c; an=math.atan2(d[1],d[0]); nz=max(1,round((z1-z0)/alt)); hz=(z1-z0)/nz; C=[];S=[];Tm=[]
    for i in range(nz):
        s=-(i%2)*.24*rng.uniform(.8,1.2)
        while s<c-.02:
            l=rng.uniform(.38,.62); a_,b_=max(s,0),min(s+l,c); s+=l
            if b_-a_<.08: continue
            m_=(a_+b_)/2; z=z0+(i+.5)*hz
            if any(x0<m_<x1 and z<zt for x0,x1,zt in buracos): continue
            q=p0+d*m_; sal=rng.uniform(-.018,.03); C.append([q[0],q[1],z]); S.append([(b_-a_)-.022,esp+sal,hz-.022]); Tm.append(.52+rng.uniform(-.13,.13)-.10*(1-min(1,i/3))+(.12 if rng.random()<.08 else 0))
    blocos(mat,C,S,Tm,an,.032,treme=.006); q=(p0+p1)/2; miolo(p0,d,c,z0,z1,esp,an)if not buracos else None
def miolo(p0,d,c,z0,z1,esp,an):
    z1-=.12
    n=max(1,round(c/.6)); m=max(1,round((z1-z0)/.5)); s,h=[q.ravel() for q in np.meshgrid((np.arange(n)+.5)*c/n,z0+(np.arange(m)+.5)*(z1-z0)/m)]; blocos("escuro",np.c_[p0+np.outer(s,d),h],(c/n+.004,esp-.10,(z1-z0)/m+.004),.3,an,.001)
def ameias(p0,p1,z,esp=.56,l=.36,v=.24):
    p0,p1=A(*p0),A(*p1); c=np.linalg.norm(p1-p0); d=(p1-p0)/c; an=math.atan2(d[1],d[0]); q=(p0+p1)/2; m=max(2,round(c/.5)); s=(np.arange(m)+.5)*c/m; blocos("meiofio",np.c_[p0+np.outer(s,d),np.full(m,z+.05)],(c/m-.015,esp+.16,.13),.62+rng.uniform(-.07,.07,m),an,.03)
    n=max(2,round((c+v)/(l+v))); s=(np.arange(n)+.5)*c/n; blocos("muro",np.c_[p0+np.outer(s,d),np.full(n,z+.26)],(l,esp,.32),.58+rng.uniform(-.08,.08,n),an,.04); blocos("meiofio",np.c_[p0+np.outer(s,d),np.full(n,z+.45)],(l+.07,esp+.07,.08),.72,an,.025)
def cilindro(x,y,z0,z1,r,alt=.27,mat="muro"):
    nz=max(1,round((z1-z0)/alt)); hz=(z1-z0)/nz; n=max(8,round(2*math.pi*r/.44)); C=[];S=[];T_=[];An=[]
    for i in range(nz):
        for k in range(n):
            a=2*math.pi*(k+.5*(i%2)+rng.uniform(-.07,.07))/n; q=r-.12+rng.uniform(-.01,.022); C.append([x+q*math.cos(a),y+q*math.sin(a),z0+(i+.5)*hz]); S.append([.26,2*math.pi*r/n*.985,hz-.022]); An.append(a); T_.append(.52+rng.uniform(-.13,.13)-.10*(1-min(1,i/3))+(.12 if rng.random()<.08 else 0))
    blocos(mat,C,S,T_,An,.032,treme=.006); 
    m=max(1,round((z1-z0)/.5)); zz=np.linspace(z0,z1,m+1)
    for a_,b_ in zip(zz,zz[1:]): torno("escuro",(x,y,a_),(x,y,b_),[(0,r-.12),(1,r-.12)],.3,16)
def coroa(x,y,z,r):
    n=round(2*math.pi*r/.36); a=np.arange(n)*2*np.pi/n
    blocos("muro",np.c_[x+(r+.03)*np.cos(a),y+(r+.03)*np.sin(a),np.full(n,z-.12)],(.20,.17,.22),.46,a,.03)          # cachorros
    blocos("meiofio",np.c_[x+(r+.02)*np.cos(a),y+(r+.02)*np.sin(a),np.full(n,z+.06)],(.34,2*math.pi*(r+.16)/n*.98,.15),.64+rng.uniform(-.06,.06,n),a,.03); torno("laje",(x,y,z),(x,y,z+.12),[(0,r),(1,r)],.42,18,suave=False)
    m=round(2*math.pi*r/.58); a=np.arange(m)*2*np.pi/m+.2; blocos("muro",np.c_[x+(r+.03)*np.cos(a),y+(r+.03)*np.sin(a),np.full(m,z+.30)],(.24,.36,.36),.58+rng.uniform(-.08,.08,m),a,.04); blocos("meiofio",np.c_[x+(r+.03)*np.cos(a),y+(r+.03)*np.sin(a),np.full(m,z+.51)],(.31,.43,.08),.74,a,.025)
def telhado(x,y,z,r,h,flag=False,perfil=None,tl=.24,fl=.25):
    """cone de telhas, beiral que abre, ponta de ouro"""
    nf=max(6,round(h/fl)); R_=(lambda t:r*perfil(t)+.02) if perfil else lambda t:r*((1-t)**1.12*.94+.06*(1-t)**6)+.02; C=[];S=[];Rr=[];T_=[]
    torno("escuro",(x,y,z-.03),(x,y,z+h),[(0,r*.93)]+[(t,max(.01,R_(t)-.06)) for t in(.15,.3,.5,.7,.85)]+[(1,.01)],.3,18)
    for i in range(nf):
        t=i/nf; q=R_(t); n=max(5,round(2*math.pi*q/tl)); dz=h/nf; inc=math.atan2(dz,max(R_(t)-R_(t+1/nf),1e-3))-.13; 
        for k in range(n):
            a=2*math.pi*(k+.5*(i%2))/n; ca,sa=math.cos(a),math.sin(a); ci,si=math.cos(inc),math.sin(inc); ex=A(-ca*ci,-sa*ci,si); ey=A(-sa,ca,0); ez=A(ca*si,sa*si,ci); C.append(A(x+q*ca,y+q*sa,z+t*h)+ex*dz*.62+ez*.05); S.append([dz*1.35/max(si,.4),2*math.pi*q/n*.95,.075]); Rr.append(np.stack([ex,ey,ez],-1)); T_.append(.50+rng.uniform(-.12,.12)+.10*t+(.14 if rng.random()<.05 else 0))
    blocos("telha",C,S,T_,R=np.array(Rr),b=.022); torno("ouro",(x,y,z-.05),(x,y,z+.03),[(0,r*1.0),(1,r*1.03)],.55,22,suave=False)
    torno("ouro",(x,y,z+h-.16),(x,y,z+h+.36),[(0,.10),(.25,.05),(.40,.045),(.52,.095),(.66,.085),(.78,.03),(1,.008)],.62,9)
    if flag:
        torno("ouro",(x,y,z+h),(x,y,z+h+1.25),[(0,.03),(1,.022)],.6,6); m=9; u=np.linspace(0,1,m); xx=x+.72*u*.7071+.05*np.sin(u*6)*.7; yy=y+.72*u*.7071-.05*np.sin(u*6)*.7; hh=.40-.12*u; V=np.concatenate([np.c_[xx,yy,z+h+1.2-.10*u],np.c_[xx,yy,z+h+1.2-.10*u-hh]]); k=np.arange(m-1); add("azul",V,[np.stack([k,k+1,k+1+m,k+m],-1)],np.r_[.62+.16*np.sin(u*6),.5+.16*np.sin(u*6)],None,None,True)
def janela(x,y,z,a,l=.26,h=.5,luz=True):
    """janela em arco com moldura; a = para onde olha"""
    f=A(math.cos(a),math.sin(a),0); u=A(-math.sin(a),math.cos(a),0); c=A(x,y,z); o=novo(); m=7; arc=[(-l/2,-h/2),(l/2,-h/2)]+[(l/2*math.cos(t),h/2-l/2+l/2*math.sin(t)) for t in np.linspace(0,math.pi,m)]; V=np.array([c+f*.05+u*p+A(0,0,1)*q for p,q in arc]); k=np.arange(1,len(arc)-1); add("fxjanela" if luz else "escuro",V,[np.stack([0*k,k,k+1],-1)],np.clip(.85-(V[:,2]-z)/h*.9,.1,1) if luz else .5,o)
    blocos("ferro",[c+f*.07],(.03,.03,h*.96),.4,a); blocos("ferro",[c+f*.07-A(0,0,h*.08)],(.03,l,.03),.4,a)
    R0=np.stack([f,u,A(0,0,1)],-1)
    for s in(-1,1):
        for q in(-.32,0,.22): blocos("meiofio",[c+f*.05+u*s*(l/2+.045)+A(0,0,q*h)],(.12,.10,h*.26),.62+rng.uniform(-.08,.08),a,.02)
    for t in np.linspace(.25,math.pi-.25,5): e=u*math.cos(t)+A(0,0,1)*math.sin(t); blocos("meiofio",[c+f*.05+A(0,0,h/2-l/2)+e*(l/2+.055)],(.13,.105,.13),.66+rng.uniform(-.08,.08),R=np.stack([f,np.cross(e,f),e],-1),b=.02)
    blocos("meiofio",[c+f*.08-A(0,0,h/2+.04)],(.18,l+.24,.09),.70,a,.025)
def estandarte(x,y,z,a,l=.52,h=1.35):
    f=A(math.cos(a),math.sin(a),0); u=A(-math.sin(a),math.cos(a),0); c=A(x,y,z); nu,nv=9,12; V=[];T_=[]
    for i in range(nu):
        for j in range(nv): p=i/(nu-1)*2-1; q=j/(nv-1); w=math.sin(p*4.2+q*1.6)*.045*(.3+q); lim=h*(1-.22*abs(p)); V.append(c+f*(.09+w+.05*q)+u*p*l/2-A(0,0,1)*q*lim); T_.append(.58+w*4.5-.10*q)
    i,j=[q.ravel() for q in np.meshgrid(np.arange(nu-1),np.arange(nv-1),indexing="ij")]; o=novo(); add("azul",V,[np.stack([i*nv+j,i*nv+j+1,(i+1)*nv+j+1,(i+1)*nv+j],-1)],T_,o,None,True)
    for s in(-1,1): blocos("ouro",[c+f*.13+u*s*(l/2-.035)-A(0,0,h*.40)],(.03,.045,h*.76),.6,a,.01,oid=np.full(24,o))
    torno("ouro",c+f*.12-u*(l/2+.10)+A(0,0,.02),c+f*.12+u*(l/2+.10)+A(0,0,.02),[(0,.05),(.04,.03),(.96,.03),(1,.05)],.6,7); k=c+f*.18-A(0,0,h*.42); s_=.15; e=[k+A(0,0,s_*1.35),k+u*s_,k-A(0,0,s_*1.35),k-u*s_,k+f*.05]; add("ouro",e,[np.array([[0,1,4],[1,2,4],[2,3,4],[3,0,4]])],[.8,.6,.5,.6,.85],o)
def hera(x,y,z,a,larg,h,n=60):
    f=A(math.cos(a),math.sin(a),0); u=A(-math.sin(a),math.cos(a),0); t=rng.random(n)**.8; w=rng.normal(0,.36,n)*(1-.7*t); C=A(x,y,z)+np.outer(w*larg,u)+np.outer(t*h,[0,0,1])+f*.05; D=f*.6+np.outer(rng.normal(0,.5,n),u)+A(0,0,-.5); folhas("folha",C,D,.19,.075,.50+.15*t+rng.uniform(-.1,.1,n),novo(),np.tile(f+A(0,0,.6),(n,1)))
def torre(x,y,z,r,h,teto=None,flag=False,jan=(-math.pi/2,0.)):
    cilindro(x,y,z,z+.5,r+.10,.25,"muroesc"); cilindro(x,y,z+.5,z+h,r); coroa(x,y,z+h,r)
    for a in jan: janela(x+(r-.01)*math.cos(a),y+(r-.01)*math.sin(a),z+h-.80,a)
    if teto: q=r-.13; cilindro(x,y,z+h+.1,z+h+.62,q,.26); telhado(x,y,z+h+.60,q+.24,teto,flag)
def castelo(x,y,z):
    e=2.36; m=2.85                                                                    # meia largura e altura da muralha
    # patamar de pedra + piso
    for s0,s1 in(((-e-.45,-e-.45),(-.95,-e-.45)),((.95,-e-.45),(e+.45,-e-.45)),((e+.45,-e-.45),(e+.45,e+.45))): parede((x+s0[0],y+s0[1]),(x+s1[0],y+s1[1]),z-.75,z+.10,.40,.28,"muroesc")
    g=np.arange(-e-.2,e+.5,.55); gx,gy=np.meshgrid(g,g); blocos("laje",np.c_[x+gx.ravel(),y+gy.ravel(),np.full(gx.size,z+.02)],(.53,.53,.16),.56+rng.uniform(-.1,.1,gx.size),0,.03,treme=.008)
    # muralhas (as duas de tras aparecem por dentro)
    parede((x-e,y-e),(x+e,y-e),z,z+m*.62,.50,buracos=((e-.62,e+.62,z+1.35),)); parede((x+e,y-e),(x+e,y+e),z,z+m*.62,.50); parede((x-e,y+e),(x+e,y+e),z,z+m*.62,.50); parede((x-e,y-e),(x-e,y+e),z,z+m*.62,.50)
    for a_,b_ in(((-e,-e),(e,-e)),((e,-e),(e,e)),((-e,e),(e,e)),((-e,-e),(-e,e))): ameias((x+a_[0],y+a_[1]),(x+b_[0],y+b_[1]),z+m*.62)
    # casa do portao
    yg=y-e-.30
    for s in(-1,1): torre(x+s*1.02,yg,z,.50,2.55,1.35,jan=(-math.pi/2,))
    parede((x-.60,yg+.02),(x+.60,yg+.02),z+1.55,z+2.45,.62); ameias((x-.6,yg+.02),(x+.6,yg+.02),z+2.45,.66,.26,.16)
    for t in np.linspace(0,math.pi,11): c_=A(x+math.cos(t)*.60,yg-.30,z+.95+math.sin(t)*.60); er=A(math.cos(t),0,math.sin(t)); blocos("meiofio",[c_],(.24,.20,.20),.66+rng.uniform(-.1,.1),R=np.stack([er,A(0,1,0),np.cross(er,A(0,1,0))],-1),b=.03)
    for s in(-1,1):
        for q in range(4): blocos("meiofio",[x+s*.60,yg-.30,z+.12+q*.24],(.24,.20,.22),.60+rng.uniform(-.1,.1),0,.03)
    blocos("escuro",[x,yg+.18,z+.75],(1.2,.1,1.6),.2)
    for i in range(-3,4):                                                              # portas de madeira abertas pela metade: tabuas + grade levantada
        blocos("madeira",[x+i*.155,yg-.06,z+.62+.42*math.sqrt(max(0,1-(i/3.6)**2))-.1],(.145,.09,1.05+.55*math.sqrt(max(0,1-(i/3.6)**2))-.25),.50+rng.uniform(-.1,.1),0,.02)
    for q in(.36,.88): blocos("ferro",[x,yg-.12,z+q],(1.08,.04,.09),.55,0,.015); blocos("ouro",np.c_[x+np.linspace(-.45,.45,6),np.full(6,yg-.15),np.full(6,z+q)],(.055,.04,.055),.7)
    estandarte(x,yg-.30,z+2.32,-math.pi/2,.46,.72)
    for s in(-1,1): tocha(x+s*.80,yg-.60,z+1.25,.8); torno("ferro",(x+s*.80,yg-.3,z+1.1),(x+s*.80,yg-.60,z+1.28),[(0,.03),(1,.03)],.5,6)
    # escadaria larga em rampa
    # torres dos cantos
    torre(x-e,y-e,z,.66,2.75,1.8,jan=(-math.pi/2,-math.pi*.25)); torre(x+e,y-e,z,.66,2.75,1.8,jan=(-math.pi*.42,-.12)); torre(x+e,y+e,z,.66,2.75,1.8,jan=(0.,-.8)); torre(x-e,y+e,z,.66,2.75,1.8,jan=(-1.2,))
    for a_,b_,w in((-1.72,-e-.25,-math.pi/2),(1.72,-e-.25,-math.pi/2),(e+.25,-1.1,0),(e+.25,1.1,0)): estandarte(x+a_,y+b_,z+1.72,w,.50,1.25)
    janela(x+e+.25,y,z+1.05,0.,.26,.55)
    # torre principal
    k=1.25; kz=3.25; kx,ky=x-.15,y+.35; Q=((-k,-k),(k,-k),(k,k),(-k,k))
    for a_,b_ in zip(Q,Q[1:]+Q[:1]): parede((kx+a_[0],ky+a_[1]),(kx+b_[0],ky+b_[1]),z,z+kz,.42); ameias((kx+a_[0],ky+a_[1]),(kx+b_[0],ky+b_[1]),z+kz,.52)
    blocos("laje",[kx,ky,z+kz-.02],(2*k,2*k,.1),.5)
    for sx,sy in Q[:3]: torre(kx+sx,ky+sy,z+2.0,.33,1.65,1.0,jan=())
    for q in(-.62,.62): janela(kx+q,ky-k-.21,z+2.55,-math.pi/2,.26,.56); janela(kx+k+.21,ky+q,z+2.55,0,.26,.56)
    estandarte(kx,ky-k-.21,z+3.05,-math.pi/2,.52,1.15); estandarte(kx+k+.21,ky,z+3.05,0,.52,1.15)
    torre(kx,ky,z+kz,.84,.95,2.15,True,jan=(-math.pi/2,-math.pi/4,0.))
    for a_,b_,w,l,h in((-e+.75,-e-.26,-math.pi/2,.9,1.3),(e+.26,-e+.85,0,.8,1.1),(e+.26,e-.9,0,1.,1.5),(-e-.2,-e-.76,-math.pi/2,.7,1.7)): hera(x+a_,y+b_,z,w,l,h,75)
