"""pecas comuns aos mundos: tracado, estrada, tochas, arvores, castelo por raca. Precisa de ROTA, RIO, ALT, cliff no mundo que chama."""
OCUP=[]
def cabe(x,y,r): return all(math.hypot(x-a,y-b)>r+c for a,b,c in OCUP)
def curva(P,r,passo=.12):
    """linha quebrada com os cantos arredondados"""
    P=[A(*p) for p in P]; Q=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        u=(a-b)/np.linalg.norm(a-b); v=(c-b)/np.linalg.norm(c-b); p0=b+u*r; p2=b+v*r; Q+=[(1-t)**2*p0+2*t*(1-t)*b+t*t*p2 for t in np.linspace(0,1,44)]
    Q.append(P[-1]); Q=np.array(Q); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]); t=np.arange(0,s[-1],passo); return np.stack([np.interp(t,s,Q[:,i]) for i in(0,1)],-1)
def dist(P,C):
    """distancia a linha e posicao ao longo dela"""
    P=np.atleast_2d(P); d=np.empty(len(P)); k=np.empty(len(P),int)
    for i in range(0,len(P),20000): p=P[i:i+20000]; j=((C**2).sum(1)-2*p@C.T).argmin(1); k[i:i+20000]=j; d[i:i+20000]=np.linalg.norm(p-C[j],axis=1)
    return d,k
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# ---------------- estrada: lajes irregulares e meio-fio
def poligono(mat,pts,z0,h,tom,b=.045,oid=None):
    pts=np.asarray(pts); c=pts.mean(0); n=len(pts); d=c-pts; l=np.linalg.norm(d,axis=1,keepdims=True); den=pts+d/np.maximum(l,1e-6)*np.minimum(b,l*.4); z=ALT(pts[:,0],pts[:,1])*0+z0
    V=np.concatenate([np.c_[pts,z-.05],np.c_[pts,z+h*.55],np.c_[den,z+h]]); k=np.arange(n); k1=(k+1)%n; add(mat,V,[np.concatenate([np.stack([k,k1,k1+n,k+n],-1),np.stack([k+n,k1+n,k1+2*n,k+2*n],-1)]),np.stack([0*k[1:-1]+2*n,2*n+k[1:-1],2*n+k[1:-1]+1],-1)],np.r_[np.full(2*n,tom-.12),np.full(n,tom)],oid)
def corta(pol,a,n):
    out=[]
    for p,q in zip(pol,pol[1:]+pol[:1]):
        s,t=(p-a)@n,(q-a)@n
        if s<=0: out.append(p)
        if s*t<0: out.append(p+(q-p)*(s/(s-t)))
    return out
def estrada(rotas,fora):
    """lajes irregulares e meio-fio; fora(p,folga) diz onde nao tem estrada"""
    ant=[]
    for R_ in rotas:
        T=np.gradient(R_,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); Nn=np.stack([-T[:,1],T[:,0]],-1); st=np.arange(len(R_))*.12; S=[]
        for a_ in np.arange(0,st[-1],.52):
            for l in np.arange(-.72,.8,.48): S.append((a_+rng.uniform(-.17,.17)+.26*(int(round(l/.48))%2),l+rng.uniform(-.13,.13)))
        S=np.array(S); k=np.clip((S[:,0]/.12).astype(int),0,len(R_)-1); C=R_[k]+Nn[k]*S[:,1:2]
        for i,c in enumerate(C):
            if fora(c,1.4) or any(dist(c,q)[0][0]<.95 for q in ant): continue
            fal=ruido(A([c[0],c[1],0]),.9,31)[0]
            if fal>.42+.0*abs(S[i,1]) or rng.random()<.04: continue
            pol=[c+A(*o) for o in((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]
            for j in np.nonzero(np.abs(C-c).max(1)<1.1)[0]:
                if j!=i and len(pol)>2: v=C[j]-c; l=np.linalg.norm(v); pol=corta(pol,c+v/2-v/max(l,1e-6)*.035,v/max(l,1e-6)) if l>.05 else pol
            if len(pol)>2:
                pp=np.array(pol); dd,kk=dist(pp,ROTA); f_=np.minimum(1,(LR-.13)/np.maximum(dd,1e-6))[:,None]; pol=ROTA[kk]+(pp-ROTA[kk])*f_
                poligono("laje",pol,ALT(*c)[0],.05,.56+rng.uniform(-.14,.14)+.06*fal)
        for lado in(-1,1):
            s=.2
            while s<st[-1]-.3:
                c=rng.uniform(.30,.52); k=min(int((s+c/2)/.12),len(R_)-1); p=R_[k]+Nn[k]*lado*(LR-.02+rng.uniform(-.04,.04)); s+=c*.98
                if fora(p,1.5): continue
                if dist(p,ROTA)[0][0]<LR-.20: continue
                blocos("meiofio",[p[0],p[1],ALT(*p)[0]+.07],(c*.96,.25,.25+rng.uniform(0,.07)),.55+rng.uniform(-.12,.12),math.atan2(T[k,1],T[k,0])+rng.uniform(-.08,.08),.05,treme=.012)
        ant.append(R_)
def tocha(x,y,z,e=1.):
    torno("ferro",(x,y,z),(x,y,z+.16*e),[(0,.05*e),(.5,.07*e),(1,.17*e)],.55,8,suave=False); chama(x,y,z+.14*e,e)
def chama(x,y,z,e=1.):
    o=novo(); torno("fxfogo",(x,y,z),(x-.03*e,y+.02*e,z+.44*e),[(0,.08*e),(.22,.13*e),(.6,.075*e),(1,.005)],(.62,.30),7,o); torno("fxfogo",(x+.09*e,y-.09*e,z),(x+.07*e,y-.07*e,z+.26*e),[(0,.05*e),(.3,.085*e),(1,.005)],(1.3,.95),7,o)
def pilar(x,y,z,l,h,fogo=False,mat="muro"):
    blocos(mat,[x,y,z+.07],(l*1.25,l*1.25,.26),.42,0,.04); n=max(1,round((h-.2)/.24))
    for i in range(n): blocos(mat,[x,y,z+.2+(i+.5)*(h-.2)/n],(l,l,(h-.2)/n*.95),.52+rng.uniform(-.1,.1),0,.035)
    blocos("meiofio",[x,y,z+h+.05],(l*1.28,l*1.28,.12),.66,0,.03)
    if fogo: tocha(x,y,z+h+.10,1.1)
exec(open(os.path.join(AQUI,"castelo.py"),encoding="utf8").read()); exec(open(os.path.join(AQUI,"racas.py"),encoding="utf8").read())
FOGOS=[]; _chama=chama
def chama(x,y,z,e=1.): FOGOS.append((x,y,z)); _chama(x,y,z,e)
def limpa(luz=True):
    for o in [o for o in bpy.data.objects if o.type in("CAMERA","LIGHT")]: bpy.data.objects.remove(o)
def faz(r,est):
    """monta so o castelo; devolve os objetos e as chamas"""
    global rng; L.clear(); FOGOS.clear(); s=rng.bit_generator.state; rng.bit_generator.state=RS; RACAS[r](CX,CY,PLAT); rng.bit_generator.state=s; estrago(est,CX,CY,PLAT,r); [L.pop(c) for c in list(L) if c[0]=="fxfogo"]; a=set(bpy.data.objects); monta(); return [o for o in bpy.data.objects if o not in a]
def arvore(x,y,e,mat="folha",z=None):
    z=ALT(x,y)[0] if z is None else z; o=novo(); tx,ty=x+rng.uniform(-.12,.12),y+rng.uniform(-.12,.12); torno("tronco",(x,y,z-.05),(tx,ty,z+1.5*e),[(0,.27*e),(.10,.20*e),(.4,.145*e),(1,.12*e)],(.42,.6),9,o)
    for k in range(5): a=k*1.256+rng.random(); torno("tronco",(x+.06*math.cos(a),y+.06*math.sin(a),z+.24*e),(x+.52*e*math.cos(a),y+.52*e*math.sin(a),z-.04),[(0,.10*e),(.6,.06*e),(1,.015)],.5,6,o)
    for k in range(4): a=k*1.57+rng.random(); torno("tronco",(tx,ty,z+1.15*e),(tx+.55*e*math.cos(a),ty+.55*e*math.sin(a),z+1.75*e),[(0,.075*e),(1,.04*e)],.45,6,o)
    b=rng.uniform(-.05,.05); copa((tx,ty,z+2.62*e),(.62*e,.62*e,.50*e),mat,85,.25,.60+b)
    for k in range(5): a=k*1.2566+rng.uniform(-.25,.25); d=.60*e; copa((tx+d*math.cos(a),ty+d*math.sin(a),z+(2.12+.12*(k%2))*e),(.55*e,.55*e,.43*e),mat,75,.25,.53+b)
    for k in range(6): a=k*1.047+.5+rng.uniform(-.25,.25); d=.86*e; copa((tx+d*math.cos(a),ty+d*math.sin(a),z+(1.62+.14*(k%2))*e),(.46*e,.46*e,.35*e),mat,60,.24,.44+b)
    OCUP.append((x,y,.75*e))
def pinheiro(x,y,e,z=None):
    z=ALT(x,y)[0] if z is None else z; torno("tronco",(x,y,z-.05),(x,y,z+1.0*e),[(0,.18*e),(.2,.12*e),(1,.09*e)],.5,8); nc=6; b=rng.uniform(-.06,.06)
    for c in range(nc):
        t=c/(nc-1); r=(.95*(1-t)+.14)*e; zc=z+(.75+2.55*t)*e; n=int(46*(1-t)+14); a=np.arange(n)*2*np.pi/n+rng.uniform(0,.2,n); D=np.stack([np.cos(a),np.sin(a),0*a-.42],-1); o=novo(); torno("pinho",(x,y,zc-.22*e),(x,y,zc+.62*e),[(0,r*.72),(1,.02)],(.10,.45),12,o)
        for w,q,to in((0,.40,.46),(.5,.22,.62),(.2,.05,.72)): C=np.stack([x+r*q*np.cos(a+w*.2),y+r*q*np.sin(a+w*.2),np.full(n,zc+(.42-q*.8)*e+.12*w)],-1); folhas("pinho",C,D,r*.62,.085*e,to+b+rng.uniform(-.09,.09,n),o,np.stack([np.cos(a),np.sin(a),0*a+.75],-1))
    OCUP.append((x,y,.7*e))
def moita(x,y,e,mat="folha"):
    z=ALT(x,y)[0]
    for k in range(4): a=k*1.57+rng.random(); r=rng.uniform(.26,.38)*e; copa((x+.28*e*math.cos(a),y+.28*e*math.sin(a),z+r*.6),(r,r,r*.85),mat,42,.19,.50)
    OCUP.append((x,y,.45*e))
pos=lambda X_,Y_:mundo(X_,Y_)
def cerca(p0,p1):
    p0,p1=A(*p0),A(*p1); c=np.linalg.norm(p1-p0); n=max(2,round(c/.62)); d=(p1-p0)/c; an=math.atan2(d[1],d[0])
    for i in range(n+1): q=p0+d*c*i/n; z=ALT(*q)[0]; torno("madeira",(*q,z-.05),(q[0]+rng.uniform(-.03,.03),q[1]+rng.uniform(-.03,.03),z+.62),[(0,.065),(.85,.06),(1,.02)],.55,7,suave=False)
    for i in range(n):
        q=p0+d*c*(i+.5)/n; z=ALT(*q)[0]
        for h in(.24,.45): blocos("madeira",[*q,z+h+rng.uniform(-.03,.03)],(c/n+.08,.05,.09),.56+rng.uniform(-.1,.1),an+rng.uniform(-.03,.03),.02)
def lampiao(X_,Y_,lado=1):
    x,y=pos(X_,Y_); z=ALT(x,y)[0]; rocha((x,y,z),(.20,.20,.16),"rocha",.3); torno("madeira",(x,y,z),(x,y,z+1.45),[(0,.075),(1,.055)],.52,8,suave=False); w=A(lado*.5,lado*.5,0)*.62; torno("madeira",(x,y,z+1.36),(x+w[0],y+w[1],z+1.40),[(0,.045),(1,.035)],.55,6); q=A(x,y,z+1.12)+w; blocos("ferro",[q+A(0,0,.17)],(.22,.22,.06),.6,0,.02); blocos("fxjanela",[q],(.14,.14,.22),.7,0,.02); blocos("ferro",[q-A(0,0,.14)],(.20,.20,.05),.5,0,.02)
    for sx,sy in((-1,-1),(-1,1),(1,-1),(1,1)): blocos("ferro",[q+A(sx*.085,sy*.085,0)],(.025,.025,.26),.5)
    OCUP.append((x,y,.3))
def vigia(X_,Y_,e=1.,neve=False):
    """torre de vigia abandonada; neve: com pingentes e monte (pecas do mundo de gelo)"""
    x,y=pos(X_,Y_); z=ALT(x,y)[0]; h=1.75*e; k=.62*e
    for sx in(-1,1):
        for sy in(-1,1): torno("madeira",(x+sx*k*1.25,y+sy*k*1.25,z-.1),(x+sx*k*.9,y+sy*k*.9,z+h+(.95 if (sx,sy)!=(1,-1) else .35)*e),[(0,.10*e),(1,.075*e)],.5,7,None,False)
    for hz,g in((.25,1.18),(.62,1.05)):
        for a,b in(((-1,-1),(1,-1)),((1,-1),(1,1)),((-1,1),(1,1)),((-1,-1),(-1,1))): torno("madeira",(x+a[0]*k*g,y+a[1]*k*g,z+h*(hz-.2)),(x+b[0]*k*(g-.08),y+b[1]*k*(g-.08),z+h*(hz+.16)),[(0,.05*e),(1,.05*e)],.46,6,None,False)
    for i in range(-4,5): 
        if i!=3: blocos("madeira",[x+i*.18*e,y,z+h],(.165*e,1.62*e,.08),.52+rng.uniform(-.12,.12),0,.015)
    for a_ in(-1,1):
        blocos("madeira",[x,y+a_*.80*e,z+h+.36*e],(1.62*e,.06,.10),.5+rng.uniform(-.1,.1),0,.015); blocos("madeira",[x+a_*.80*e,y,z+h+.36*e],(.06,1.62*e,.10),.5+rng.uniform(-.1,.1),0,.015)
        for u in np.linspace(-.7,.7,6): 
            if rng.random()<.8: blocos("madeira",[[x+u*e,y+a_*.80*e,z+h+.18*e],[x+a_*.80*e,y+u*e,z+h+.18*e]],(.10,.07,.40*e),.48+rng.uniform(-.1,.1),0,.012)
    zt=z+h+.92*e
    TROCA.update(telha="madeira",ouro="madeira"); telhado(x,y,zt,1.16*e,1.05*e,tl=.20,fl=.20); TROCA.clear()
    if neve:
        for a in np.arange(0,6.28,.33): pingente(x+1.12*e*math.cos(a),y+1.12*e*math.sin(a),zt,rng.uniform(.10,.30)*e,.035*e)
    if neve: monte(x,y,1.05*e,.14)
    OCUP.append((x,y,1.3*e))
