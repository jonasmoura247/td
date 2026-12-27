"""orc esculpido do zero (referencia: folha 1). blender ... orc4.py -- <pasta tresd> <saida> <quadros|tudo> <direcoes>"""
import sys,os,time; AQ=os.path.dirname(os.path.abspath(__file__)); ARG=sys.argv[sys.argv.index("--")+1:]; sys.path[:0]=[AQ,ARG[0]]
import corpo3; from corpo3 import *; from vol import *
EIX=float(os.environ.get('EIX','-13')); T0=time.time(); diz=lambda *a:print("ORC4",round(time.time()-T0,1),*a,flush=True)
# ------------------------------------------------ esqueleto: pernas curtas, ombro largo
def carrega():
    s=Gente.__new__(Gente); s.n="orc"; random.seed(7); s.arm,(o,)=abre(Q+"ual/ual.glb"); s.o=o; antes=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=Q+"ual2/ual2.glb"); [bpy.data.objects.remove(x) for x in set(bpy.data.objects)-antes]
    bpy.context.view_layer.objects.active=s.arm; bpy.ops.object.mode_set(mode="EDIT"); eb=s.arm.data.edit_bones
    for b in eb: b.use_connect=False
    fz=lambda z: z*.80 if z<.93 else z-.186
    for b in eb:
        q=b.name; sg=1 if q.endswith("_l") else -1; d=.108*sg if q.startswith(("upper","lower","hand")+DED) else .046*sg if q.startswith(("thigh","calf","foot","ball")) else 0; h,t=b.head.copy(),b.tail.copy(); dz=fz(h.z)-h.z
        b.head=V((h.x+d,h.y,h.z+dz)); b.tail=V((t.x+d,t.y,t.z+dz))
    s.J={b.name:b.head.copy() for b in eb}; s.hd=s.J["hand_r"]+V((-.10,-.03,-.06))
    for nome,pai,p in(("arma","hand_r",s.hd),("orbe","arma",s.hd+V((0,-.9,0)))): b=eb.new(nome); b.head=p; b.tail=p+V((0,0,.1)); b.parent=eb[pai]; s.J[nome]=p
    bpy.ops.object.mode_set(mode="OBJECT"); s.mw=o.matrix_world.copy(); s.mods=[(m.type,m.object) for m in o.modifiers]; o.hide_render=True; s.o=o; return s
MATS=["pele","couro","bota","pelo","aco","pano","madeira","dente","olho","brilho"]
class Obra:
    """guarda as pecas (malha + pintura + pesos) e cria os objetos"""
    def __init__(s,g): s.g=g; s.vols=[]; s.pecas=[]
    def peca(s,mat,P,F,tom,ossos,suave=True): s.pecas.append((mat,np.asarray(P,np.float32),F,np.asarray(tom,np.float32),ossos,suave))
    def vol(s,mat,v,ossos,pinta=None,cav=1.,sombra=True):
        P,F=v.malha();
        if not len(P): diz("VAZIO",mat); return
        N=v.normal(P); suav=v.copia(borra3(v.f,3)); c=np.clip((suav.le(P)-v.le(P))/v.h*1.6,-1,1); t=.5+c*np.where(c>0,.16,.30)*cav      # quina clara, dobra escura
        if pinta: t=t+pinta(P,N)
        s.peca(mat,P,F,t,ossos);
        if sombra: s.vols.append(v)
    def fecha(s):
        g=s.g; inv=np.array(g.mw.inverted()); n=0
        for mat,P,F,tom,os_,suave in s.pecas:
            N=normais_malha(P,F); ao=np.zeros(len(P))
            for d,w in((.02,.5),(.05,.3),(.10,.2)):              # oclusao: quanto ha de volume logo acima da superficie
                q=np.full(len(P),9.)
                for v in s.vols:
                    dentro=((P>v.lo+.01)&(P<v.lo+(np.array(v.n)-1)*v.h-.01)).all(1); e=np.full(len(P),9.); e[dentro]=v.le((P+N*d)[dentro]); q=np.minimum(q,e)
                ao+=w*np.clip(1-np.clip(q,0,d)/d,0,1)
            tom=np.clip(tom-.42*ao,0,1); me=bpy.data.meshes.new(mat); me.from_pydata((P@inv[:3,:3].T+inv[:3,3]).tolist(),[],F); o=bpy.data.objects.new(f"{mat}_{n}",me); n+=1; bpy.context.scene.collection.objects.link(o); o.matrix_world=g.mw
            a=me.attributes.new("tom","FLOAT","POINT"); a.data.foreach_set("value",tom.astype(np.float32)); me.polygons.foreach_set("use_smooth",[suave]*len(me.polygons)); me.materials.append(material(mat))
            W=os_(P) if callable(os_) else {os_:np.ones(len(P))}
            for b,w in W.items():
                vg=o.vertex_groups.new(name=b); qz=np.round(w,2)
                for k in np.unique(qz):
                    if k>0: vg.add(np.nonzero(qz==k)[0].tolist(),float(k),"REPLACE")
            o.parent=g.arm; o.matrix_world=g.mw; o.modifiers.new("a","ARMATURE").object=g.arm
        diz("pecas",len(s.pecas),"vertices",sum(len(p[1]) for p in s.pecas))
def normais_malha(P,F):
    N=np.zeros_like(P)
    for k in(3,4):
        f=np.array([x for x in F if len(x)==k])
        if len(f):
            n=np.cross(P[f[:,1]]-P[f[:,0]],P[f[:,2]]-P[f[:,0]]);
            for j in range(k): np.add.at(N,f[:,j],n)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def material(nome):
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    m=bpy.data.materials.new(nome); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); L=m.node_tree.links.new; out=N.new("ShaderNodeOutputMaterial"); e=N.new("ShaderNodeEmission"); c=N.new("ShaderNodeCombineColor"); L(c.outputs[0],e.inputs[0]); L(e.outputs[0],out.inputs[0])
    c.inputs[0].default_value=(MATS.index(nome)+1)/16; a=N.new("ShaderNodeAttribute"); a.attribute_name="tom"; L(a.outputs["Fac"],c.inputs[1]); d=N.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value=(1,1,1,1); s=N.new("ShaderNodeShaderToRGB"); L(d.outputs[0],s.inputs[0]); L(s.outputs[0],c.inputs[2]); return m
# ------------------------------------------------ pesos por distancia aos ossos
def pesos_de(J,quais=None):
    seg=[]
    def ad(b,a,c,r): seg.append((b,A_(*a),A_(*c),r))
    for L,sg in(("_l",1),("_r",-1)):
        u,e,h=J["upperarm"+L],J["lowerarm"+L],J["hand"+L]; ad("clavicle"+L,V((sg*.08,.03,1.30)),V((sg*.22,.05,1.29)),.09); ad("upperarm"+L,u,e,.085); ad("lowerarm"+L,e,h,.075); ad("hand"+L,h,h+V((sg*.16,0,0)),.08)
        t,c,f=J["thigh"+L],J["calf"+L],J["foot"+L]; ad("thigh"+L,t,c,.105); ad("calf"+L,c,f,.07); ad("foot"+L,f,V((f.x,-.06,.04)),.06); ad("ball"+L,V((f.x,-.12,.03)),V((f.x,-.22,.03)),.05)
    ad("pelvis",(0,.03,.72),(0,.03,.82),.16); ad("spine_01",(0,.01,.86),(0,.01,.96),.17); ad("spine_02",(0,0,.99),(0,0,1.08),.18); ad("spine_03",(0,.01,1.13),(0,.02,1.26),.20); ad("neck_01",(0,.0,1.33),(0,-.04,1.40),.12)
    if quais: seg=[x for x in seg if x[0].startswith(quais)]
    def f(P):
        D=[]
        for b,a,c,r in seg:
            d=c-a; t=np.clip(((P-a)@d)/float(d@d),0,1); q=np.linalg.norm(P-a-t[:,None]*d,axis=1)-r; q=np.maximum(q,0)+.022
            if b.endswith("_l"): q=q+np.maximum(-P[:,0],0)*4
            if b.endswith("_r"): q=q+np.maximum(P[:,0],0)*4
            D.append(q**-5.)
        D=np.array(D); D/=D.sum(0); D[D<.03]=0; D/=D.sum(0); return {seg[i][0]:D[i] for i in range(len(seg)) if D[i].max()>0}
    return f
def lado_osso(b): return lambda P: {b+"_l":(P[:,0]>=0)*1.,b+"_r":(P[:,0]<0)*1.}
# ------------------------------------------------ corpo
def corpo():
    v=Vol((-1.10,-.32,-.03),(1.10,.32,1.52),.0085); E,C=v.elip,v.cap
    E((0,.03,.79),(.205,.155,.13)); E((0,.005,.95),(.205,.150,.17)); E((0,.015,1.14),(.275,.185,.19)); C((0,.05,1.35),(.25,.06,1.285),.105,.09,.06); C((0,.02,1.28),(0,-.05,1.42),.135,.12,.05)
    E((.10,.13,.765),(.115,.09,.115),.03); E((.215,.06,1.10),(.10,.105,.17),.04)
    E((.130,-.130,1.195),(.140,.075,.092),.022,(0,14,-10))                                          # peito
    for z,l in((1.055,.050),(.978,.050),(.900,.046)): E((.050,-.148,z),(l,.032,.037),.014)            # abdomen
    E((.165,-.075,.965),(.065,.080,.115),.025,(0,12,0));
    for i in range(3): E((.205,-.085+.012*i,1.075-.050*i),(.045,.045,.020),.015,(0,30,0))            # serratil
    E((.135,.150,1.205),(.115,.060,.110),.03,(0,-20,0)); C((0,.215,.86),(0,.235,1.26),.016,.02,.035,sub=True)
    E((.325,.060,1.285),(.130,.130,.125),.035); C((.30,.065,1.262),(.575,.07,1.258),.088,.070,.03)
    E((.455,.005,1.262),(.115,.072,.080),.018); E((.440,.125,1.250),(.125,.066,.082),.018)            # biceps, triceps
    C((.575,.07,1.255),(.845,.065,1.255),.076,.058,.03); E((.655,.045,1.262),(.110,.082,.076),.022); E((.645,.115,1.245),(.095,.050,.062),.018)
    # punho fechado em volta do cabo (eixo y)
    E((.915,.055,1.262),(.090,.085,.055),.03)
    for i,y in enumerate((-.012,.034,.080,.122)): r=.030-.002*abs(i-1); v.linha([(.930,y,1.272),(.992,y,1.262),(1.000,y,1.205),(.945,y,1.172)],[r,r*1.08,r,r*.9],.007)
    v.linha([(.870,-.010,1.225),(.925,-.050,1.200),(.975,-.040,1.178)],[.038,.032,.026],.012)
    # pernas
    C((.138,.0,.74),(.142,.0,.43),.128,.082,.03); E((.165,-.055,.60),(.085,.078,.150),.018,(0,6,0)); E((.092,-.050,.55),(.050,.060,.105),.016); E((.142,.075,.60),(.090,.066,.140),.02); E((.142,-.072,.432),(.056,.040,.052),.014)
    C((.142,.0,.43),(.138,.03,.08),.078,.060,.03); E((.150,.055,.315),(.078,.066,.115),.02); E((.138,-.065,.045),(.082,.170,.058),.03); v.sim=False; v.cap((.955,-.022,1.222),(.955,.130,1.222),.040,.040,.012); v.sim=True; return v
def cabeca():
    """rosto do desenho: cranio careca, testa carregada, olhos pequenos, nariz largo, queixo pesado"""
    H=A_(0,-.105,1.535); K=1.16; v=Vol((-.42,-.44,1.20),(.42,.22,1.88),.0062); p=lambda x,y,z:(H[0]+x*K,H[1]+y*K,H[2]+z*K); r=lambda *q:tuple(x*K for x in q)
    E=lambda c,q,k=.03,rot=(0,0,0),sub=False:v.elip(p(*c),r(*q),k,rot,sub); L=lambda pts,rs,k=.015,sub=False:v.linha([p(*c) for c in pts],r(*rs),k,sub)
    E((0,.020,.060),(.146,.168,.122)); E((0,-.040,-.085),(.146,.134,.100),.05); E((0,-.142,-.142),(.098,.056,.050),.035); E((.108,-.070,-.118),(.054,.078,.064),.03)
    E((.098,-.112,-.012),(.046,.045,.032),.022); L([(.012,-.178,.036),(.060,-.168,.052),(.120,-.115,.082)],[.030,.033,.024],.016); E((0,-.165,.052),(.030,.022,.024),.015)
    E((.062,-.172,.012),(.044,.036,.024),.008,(0,-14,0),True)
    L([(0,-.172,.030),(0,-.206,-.012)],[.018,.024],.015); E((0,-.208,-.026),(.030,.026,.024),.012); E((.030,-.190,-.032),(.021,.024,.018),.008); E((.020,-.222,-.044),(.010,.012,.007),.004,sub=True)
    E((0,-.140,-.075),(.096,.066,.052),.03); L([(0,-.214,-.082),(.040,-.202,-.086),(.088,-.158,-.098)],[.010,.010,.008],.010,True); L([(0,-.196,-.112),(.045,-.186,-.112),(.085,-.150,-.112)],[.021,.020,.014],.014)
    L([(.045,-.190,.112),(0,-.196,.106)],[.004,.004],.012,True); L([(.075,-.165,-.030),(.100,-.142,-.080)],[.005,.004],.012,True)     # ruga da testa e da bochecha
    L([(.140,.030,.030),(.205,.050,.070),(.285,.075,.135)],[.040,.034,.006],.018); L([(.165,.018,.040),(.215,.028,.075),(.258,.050,.112)],[.018,.016,.006],.010,True); return v,p,r
def casca(b,e,mascara):
    """couro que nasce da superficie do corpo: engorda e, e recorta pela mascara (campo <0 = dentro)"""
    f=b.f-e if np.isscalar(e) else b.f-e.astype(np.float32); return b.copia(np.maximum(f,mascara.astype(np.float32)))
def tufos(o,pts,mat,ossos,lados=5):
    """mechas: (raiz,direcao,normal,comprimento,largura) com raiz escura e ponta clara"""
    P=[];F=[];Tm=[]
    for p,d,n,c,l in pts:
        p,d,n=V(p),V(d).normalized(),V(n).normalized(); u=d.cross(n).normalized(); n=u.cross(d); b=len(P); tn=random.uniform(-.10,.10)
        for t,r,ton in((0,.8,.34),(.35,1,.60),(.72,.60,.80)):
            q=p+d*c*t-n*c*.22*t*t
            for i in range(lados): a=2*math.pi*i/lados; P.append(q+u*math.cos(a)*l*r+n*math.sin(a)*l*r*.6); Tm.append(ton+tn+.10*math.sin(a))
        P.append(p+d*c-n*c*.22); Tm.append(.92+tn); L=lados
        for k in(0,1): F+=[(b+k*L+i,b+k*L+(i+1)%L,b+(k+1)*L+(i+1)%L,b+(k+1)*L+i) for i in range(L)]
        F+=[(b+2*L+i,b+2*L+(i+1)%L,b+3*L) for i in range(L)]
    o.peca(mat,np.array(P),F,Tm,ossos)
def pregos(o,pts,r,ossos,mat="aco",h=.006):
    for c,n in pts:
        c=A_(*c); R=r*1.6; v=Vol(c-R,c+R,r/3.2,False); v.elip(c,(r,r,r),.001); o.vol(mat,v,ossos,lambda P,N:.18+0*P[:,0],0,False)
# ------------------------------------------------ montagem
def monta():
    g=carrega(); J=g.J; o=Obra(g); b=corpo(); diz("corpo"); x,y,z=b.xyz(); PB=pesos_de(J); n1=lambda P,e,s=0:ruido(P,e,s)
    def pele(P,N):                                              # manchas grandes, pintas, veias claras e barriga mais clara
        t=.09*n1(P,(9,9,9),1)+.06*n1(P,(26,26,26),2)+.05*np.clip(N[:,2],-1,1); return t+.07*np.exp(-((P[:,2]-1.0)/.22)**2)*(N[:,1]<-.4)-.10*np.clip((.52-P[:,2])*3,0,1)*(P[:,2]>.3)
    escond=((np.abs(z-.0)<.20)&(z<.25)); bb=b.copia(b.f+0); o.vol("pele",bb,PB,pele)
    hv,p,r=cabeca(); diz("cabeca")
    def rosto(P,N):
        q=(P-A_(0,-.105,1.535))/1.16; X=np.abs(q[:,0]); t=.07*n1(P,(16,16,16),3)+.05*n1(P,(45,45,45),4)
        t+=.16*np.exp(-((X-0)/.08)**2-((q[:,2]-.135)/.055)**2)*(q[:,1]<0)+.10*np.exp(-((X-.10)/.035)**2-((q[:,2]+.008)/.025)**2)           # brilho da testa e macas
        t-=.30*np.exp(-((X-.062)/.045)**2-((q[:,2]-.016)/.024)**2)*(q[:,1]<-.10); return t-.16*np.clip((-q[:,2]-.12)*8,0,1)
    o.vol("pele",hv,"Head",rosto)
    for sg in(-1,1):
        c=A_(*p(sg*.062,-.166,.013)); v=Vol(c-.04,c+.04,.004,False); v.elip(c,r(.031,.018,.0175),.001,(0,-14*-sg,0)); o.vol("olho",v,"Head",lambda P,N:0*P[:,0],0,False)
        c=A_(*p(sg*.058,-.180,.014)); v=Vol(c-.02,c+.02,.003,False); v.elip(c,r(.010,.008,.009),.001); o.vol("brilho",v,"Head",lambda P,N:.4+0*P[:,0],0,False)
        for (a,m,t),rr in((((.056,-.186,-.112),(.076,-.222,-.066),(.070,-.216,.000)),(.029,.025,.006)),(((.022,-.196,-.104),(.023,-.216,-.086),(.022,-.216,-.060)),(.015,.014,.006))):
            q=[A_(*p(sg*k[0],k[1],k[2])) for k in(a,m,t)]; lo,hi=np.min(q,0)-.03,np.max(q,0)+.03; v=Vol(lo,hi,.0045,False); v.linha(q,r(*rr),.006); zz=q[0][2]; o.vol("dente",v,"Head",lambda P,N,zz=zz,h=q[2][2]-q[0][2]:-.25+.55*np.clip((P[:,2]-zz)/h,0,1),0)
    diz("rosto")
    couro=lambda P,N:.10*n1(P,(14,14,14),5)+.09*n1(P,(60,60,25),6)
    # correias em X, com pesponto claro nas bordas
    d=np.abs(np.abs(x)-np.abs(z-1.105)*1.02)/1.43; frente=np.where(y<.02,0,0); m=np.maximum(d-.036,np.maximum(.875-z,z-1.36)); m=np.maximum(m,np.abs(x)-.29)
    t_=casca(b,.017+.007*(d>.026),np.broadcast_to(m,b.f.shape)); o.vol("couro",t_,PB,lambda P,N:couro(P,N)+.05)
    # fivela em losango no peito
    fy=lambda X,Z,e=0:min((yy for yy in np.arange(-.31,0,.004) if b.le(np.array([[X,yy,Z]],np.float32))[0]<0),default=-.2)-e
    c=(0,fy(0,1.105,.022),1.105); v=Vol(A_(*c)-.09,A_(*c)+.09,.0055,False); v.caixa(c,(.044,.012,.044),.004,(0,45,0)); v.caixa(c,(.026,.05,.026),.004,(0,45,0),sub=True); o.vol("aco",v,"spine_02",lambda P,N:.12+0*P[:,0])
    # cinto + fivela
    m=np.abs(z-.835)-.040; t_=casca(b,.024+.007*(np.abs(z-.835)>.029),np.broadcast_to(m,b.f.shape)*1.); t_.f=np.maximum(t_.f,np.abs(x)-.30); o.vol("couro",t_,{"pelvis":1} and (lambda P:{"pelvis":np.full(len(P),.6),"spine_01":np.full(len(P),.4)}),couro)
    c=(0,fy(0,.835,.034),.835); v=Vol(A_(*c)-.11,A_(*c)+.11,.006,False); v.caixa(c,(.062,.014,.052),.004); v.caixa(c,(.040,.05,.030),.004,sub=True); v.cap((c[0]-.04,c[1]-.006,c[2]),(c[0]+.012,c[1]-.012,c[2]),.009,.008,.006); o.vol("aco",v,"pelvis",lambda P,N:.10+.06*n1(P,(30,30,30),7))
    def na_pele(ang,Z,e):                                       # ponto na superficie do tronco, por angulo
        a=math.radians(ang); d_=A_(math.sin(a),-math.cos(a),0); rr=next((q for q in np.arange(.05,.40,.004) if b.le((A_(0,.01,Z)+d_*q)[None])[0]>e),.3); return A_(0,.01,Z)+d_*rr,d_
    pregos(o,[na_pele(a,.835,.028) for a in(-75,-52,-32,32,52,75,110,140,180,-110,-140)],.011,"pelvis")
    # bracadeiras: couro + friso + rebites, com pelo do lado do cotovelo
    ax_=np.abs(x); m=np.maximum(.655-ax_,ax_-.835); t_=casca(b,.018+.010*((ax_<.672)|(ax_>.815)),np.broadcast_to(m,b.f.shape)); LA=lado_osso("lowerarm"); o.vol("couro",t_,LA,couro); BR=t_
    def braco(X,a,e):
        d_=A_(0,math.cos(a),math.sin(a)); c=A_(X,.065,1.255); rr=next((q for q in np.arange(.02,.2,.003) if b.le((c+d_*q)[None])[0]>e),.1); return c+d_*rr,d_
    P_=[]
    for sg in(-1,1):
        for X in(.705,.780):
            for k in range(8): q,nn=braco(X,2*math.pi*k/8+X*5,.022); q=q*A_(sg,1,1); P_.append((q,nn))
    pregos(o,P_,.0115,LA)
    T_=[]
    for sg in(-1,1):
        for ln,(X,cp) in enumerate(((.650,.070),(.640,.055))):
            for k in range(15): q,nn=braco(X,2*math.pi*(k+.5*ln)/15,.016+.012*ln); T_.append((q*A_(sg,1,1),V((-sg*.55,nn[1]*.75,nn[2]*.75)),V((sg*.3,nn[1],nn[2])),cp*random.uniform(.8,1.25),.021))
    tufos(o,T_,"pelo",LA)
    # botas: cano enrugado, sola, e dobra de couro cru em cima
    dob=.006*np.sin(z*95+3*np.sin(x*20)+y*14); m=z-.265; t_=casca(b,.024+dob*(z>.07)*(z<.22),np.broadcast_to(m,b.f.shape)); PF=pesos_de(J,("calf","foot","ball")); t_.elip((.138,-.150,.058),(.092,.100,.060),.02); o.vol("bota",t_,PF,lambda P,N:couro(P,N)+.05*np.sin(P[:,2]*95))
    s_=b.copia(np.maximum(b.f-.034,np.broadcast_to(np.abs(z-.004)-.022,b.f.shape))); o.vol("bota",s_,PF,lambda P,N:-.28+0*P[:,0])
    T_=[]
    for sg in(-1,1):
        for ln in(0,1):
            for k in range(13):
                a=2*math.pi*(k+.5*ln)/13; d_=A_(math.cos(a),math.sin(a),0); c=A_(.142,.022,.272-.012*ln); rr=next((q for q in np.arange(.02,.2,.003) if b.le((c+d_*q)[None])[0]>.026+.010*ln),.1); q=c+d_*rr; T_.append((q*A_(sg,1,1)+A_(0,0,.018),V((d_[0]*sg*.42,d_[1]*.42,-1)),V((d_[0]*sg,d_[1],.2)),random.uniform(.065,.105),.031))
    tufos(o,T_,"pelo",lado_osso("calf"))
    m=np.abs(z-.283)-.024; t_=casca(b,.042,np.broadcast_to(m,b.f.shape)); t_.f=np.maximum(t_.f,.10-np.abs(x)*9); o.vol("pelo",t_,lado_osso("calf"),lambda P,N:.14*n1(P,(40,40,12),8)-.02)
    diz("couros")
    # ombreiras: domo de couro, friso de aco grosso, espinhos, pelo por baixo
    OM=lambda P:{**{f"upperarm{L}":((P[:,0]>0)==(L=="_l"))*.52 for L in("_l","_r")},**{f"clavicle{L}":((P[:,0]>0)==(L=="_l"))*.48 for L in("_l","_r")}}
    ce=A_(.322,.050,1.285); nn=A_(-.06,-.10,1.); nn=nn/np.linalg.norm(nn); R_=(.158,.172,.150); v=Vol((-.60,-.22,1.10),(.60,.34,1.56),.0075); v.elip(ce,R_,.001); X,Y_,Z_=v.xyz(); h=(X-ce[0])*nn[0]+(Y_-ce[1])*nn[1]+(Z_-ce[2])*nn[2]
    ond=.012*np.cos(np.arctan2(Y_-ce[1],X-ce[0])*2); cort=.012+ond; d0=v.f.copy(); dom=v.copia(np.maximum(np.maximum(d0,-(d0+.024)),cort-h)); sulco=np.abs(np.sqrt((X-ce[0]+.02)**2+(Y_-ce[1])**2)-.088)
    dom.f=np.maximum(dom.f,d0+.010*np.clip(1-sulco/.010,0,1)); o.vol("couro",dom,OM,lambda P,N:couro(P,N)+.06*N[:,2])
    fr=v.copia(np.maximum(np.maximum(d0-.013,-(d0+.028)),np.abs(h-cort-.012)-.022)); o.vol("aco",fr,OM,lambda P,N:.05+.09*n1(P,(28,28,28),9)-.22*(n1(P,(55,55,55),10)>.62))
    dirs=[(-.05,-.60,.55),(.55,-.30,.60),(.45,.45,.60),(-.35,.10,.95),(.05,.05,1)]; C_=[];
    for sg in(-1,1):
        for i,dd in enumerate(dirs):
            dd=A_(*dd)/np.linalg.norm(dd); q=ce+dd*A_(*R_)*.98; q=q*A_(sg,1,1); dd=dd*A_(sg,1,1); L_=.075 if i in(1,2,3) else .035; lo=np.minimum(q,q+dd*L_)-.035; hi=np.maximum(q,q+dd*L_)+.035; w=Vol(lo,hi,.006,False); w.cap(q,q+dd*L_,.024,.003,.001); o.vol("aco",w,OM,lambda P,N:.14+0*P[:,0],.4)
    T_=[]
    for sg in(-1,1):
        for ln in(0,1):
            for k in range(20):
                a=2*math.pi*(k+.5*ln)/20; d_=A_(math.cos(a),math.sin(a),0); q=ce+d_*A_(*R_)*(1.02-.06*ln)+nn*(.006+.012*math.cos(2*a)-.010*ln); T_.append((q*A_(sg,1,1),V((d_[0]*sg*.75,d_[1]*.75,-.62 if ln==0 else -.95)),V((d_[0]*sg,d_[1],.5)),random.uniform(.095,.135),.032))
    tufos(o,T_,"pelo",OM); o.vols.append(dom); diz("ombreiras")
    # argola entre a ombreira e a correia
    # saiote: superficie com dobras, barra rasgada, presa as coxas
    NA,NR=150,26; Pp=[];Tt=[];U=[]; rng=np.random.default_rng(3); jag=rng.uniform(0,1,NA)
    for j in range(NA):
        a=2*math.pi*j/NA; ang=math.degrees(a); q0,d_=na_pele(ang,.805,.020); fr_=math.cos(a); comp=.175+.105*max(0,fr_)**6+.06*max(0,-fr_)**2; dente=abs((j/5.)%2-1); comp*=1-.30*dente*(.45+.55*jag[j//10*10%NA]); comp-=.03*jag[j]
        for i in range(NR):
            u=i/(NR-1); dobra=math.sin(a*17+1.3*math.sin(a*3))*.014*min(1,u*2.2); q=q0+d_*(.020*u+.045*math.sin(u*1.6)*(1-.5*abs(fr_))+dobra)+A_(0,0,-comp*u); Pp.append(q); U.append(u); Tt.append(.52+.17*math.sin(a*17+1.3*math.sin(a*3))-.22*(1-u)**3-.12*u**4+.07*math.sin(j*2.4+u*3))
    Pp=np.array(Pp,np.float32); U=np.array(U); F=[(j*NR+i,((j+1)%NA)*NR+i,((j+1)%NA)*NR+i+1,j*NR+i+1) for j in range(NA) for i in range(NR-1)]
    def psaia(P): k=np.clip(U*1.15,0,.86); s_=np.clip(.5+P[:,0]/.20,0,1); return {"pelvis":1-k,"thigh_l":k*s_,"thigh_r":k*(1-s_)}
    o.peca("pano",Pp,F,np.array(Tt)+.06*n1(Pp,(20,20,20),11),psaia)
    machado4(o,g); diz("saiote e machado"); o.fecha(); return g
def machado4(o,g):
    """perfil do desenho: lamina grande com dentes gastos, esporao atras, colar de aco"""
    H=A_(*g.hd); fr=lambda a,b_,c=0:(H[0]+a,H[1]+b_,H[2]+c)
    v=Vol(fr(-.05,-.62,-.05),fr(.05,.24,.05),.0065,False); v.linha([fr(0,-.58),fr(.006,-.2),fr(0,.20)],[.021,.021,.023],.004); o.vol("madeira",v,"arma",lambda P,N:.14*ruido(P,(90,6,90),1)+.10*ruido(P,(30,14,30),2))
    v=Vol(fr(-.06,.12,-.06),fr(.06,.27,.06),.0065,False); v.elip(fr(0,.20),(.032,.034,.032),.004); o.vol("aco",v,"arma")
    v=Vol(fr(-.06,-.60,-.06),fr(.06,-.26,.06),.0065,False); v.caixa(fr(0,-.43),(.036,.085,.034),.004); [v.caixa(fr(0,k),(.042,.014,.040),.004) for k in(-.505,-.355)]; o.vol("aco",v,"arma",lambda P,N:.05*ruido(P,(30,30,30),3))
    def lam(pts,fio,nome):
        pts=np.array(pts,np.float32); lo=pts.min(0)-.03; hi=pts.max(0)+.03; w=Vol(fr(lo[0],lo[1],-.05),fr(hi[0],hi[1],.05),.0062,False); x,y=np.meshgrid(w.ax[0]-H[0],w.ax[1]-H[1],indexing="ij"); d=np.full(x.shape,9.); dentro=np.zeros(x.shape,bool); n=len(pts); df=np.full(x.shape,9.)
        for i in range(n):
            a,b_=pts[i],pts[(i+1)%n]; e=b_-a; t=np.clip(((x-a[0])*e[0]+(y-a[1])*e[1])/(e@e),0,1); q=np.hypot(x-a[0]-t*e[0],y-a[1]-t*e[1]); d=np.minimum(d,q); df=np.minimum(df,q) if i in fio else df; c=((a[1]>y)!=(b_[1]>y))&(x<(b_[0]-a[0])*(y-a[1])/(b_[1]-a[1]+1e-9)+a[0]); dentro^=c
        d=np.where(dentro,-d,d); esp=np.minimum(.022,.004+df*.34); w.f=np.maximum(d[:,:,None],np.abs(w.ax[2][None,None,:]-H[2])-esp[:,:,None]).astype(np.float32); fx=lambda P: df[np.clip(((P[:,0]-w.lo[0])/w.h).round().astype(int),0,df.shape[0]-1),np.clip(((P[:,1]-w.lo[1])/w.h).round().astype(int),0,df.shape[1]-1)]
        o.vol("aco",w,"arma",lambda P,N:np.where(fx(P)<.045,.26,-.22)+.08*ruido(P,(22,22,22),4)-.14*(ruido(P,(60,14,60),5)>.6),.6)
    lam([(-.02,-.515),(-.10,-.555),(-.20,-.640),(-.275,-.690),(-.290,-.600),(-.268,-.585),(-.285,-.520),(-.283,-.440),(-.262,-.425),(-.270,-.370),(-.235,-.290),(-.180,-.200),(-.150,-.275),(-.105,-.330),(-.02,-.350)],range(3,11),"grande")
    lam([(.02,-.500),(.075,-.520),(.135,-.575),(.150,-.470),(.140,-.385),(.115,-.320),(.075,-.380),(.02,-.385)],(2,3,4),"esporao")
# ------------------------------------------------ camera e passes: A=(material,pintura,luz) B=(normal x,y,profundidade)
def prepara4(arm,ppu,W,H,chao=.18,elev=22,esc=4,z0=0):
    s=bpy.context.scene; arm.data.pose_position="POSE"; g=bpy.data.objects.new("giro",None); s.collection.objects.link(g)
    for o in list(bpy.data.objects):
        if o.parent is None and o is not g: o.parent=g
    e=math.radians(elev); D=V((0,-math.cos(e),math.sin(e))); cam=bpy.data.cameras.new("c"); cam.type="ORTHO"; cam.ortho_scale=max(W,H)/ppu; cam.clip_end=1000; c=bpy.data.objects.new("c",cam); s.collection.objects.link(c); s.camera=c; c.rotation_euler=D.to_track_quat("Z","Y").to_euler(); up=V((0,math.sin(e),math.cos(e))); c.location=D*100+up*(H*(.5-chao)/ppu)
    l=bpy.data.lights.new("s","SUN"); l.energy=math.pi; l.angle=.03; q=bpy.data.objects.new("s",l); s.collection.objects.link(q); q.rotation_euler=V((-.75,-.62,1.0)).to_track_quat("Z","Y").to_euler()
    s.world=bpy.data.worlds.new("w"); s.world.use_nodes=True; s.world.node_tree.nodes["Background"].inputs[1].default_value=0
    s.render.engine=[i.identifier for i in s.render.bl_rna.properties["engine"].enum_items if "EEVEE" in i.identifier][0]; s.render.resolution_x,s.render.resolution_y=W*esc,H*esc; s.render.film_transparent=True; s.view_settings.view_transform="Raw"; s.eevee.taa_render_samples=1; s.render.filter_size=0; s.render.dither_intensity=0; s.render.image_settings.color_mode="RGBA"; s.render.image_settings.compression=15
    m=bpy.data.materials.new("passeB"); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); L=m.node_tree.links.new; o=N.new("ShaderNodeOutputMaterial"); em=N.new("ShaderNodeEmission"); ge=N.new("ShaderNodeNewGeometry"); vt=N.new("ShaderNodeVectorTransform"); vt.vector_type="NORMAL"; vt.convert_from="WORLD"; vt.convert_to="CAMERA"; L(ge.outputs["Normal"],vt.inputs[0]); sp=N.new("ShaderNodeSeparateXYZ"); L(vt.outputs[0],sp.inputs[0]); cc=N.new("ShaderNodeCombineColor")
    for i in(0,1): k=N.new("ShaderNodeMath"); k.operation="MULTIPLY_ADD"; k.inputs[1].default_value=k.inputs[2].default_value=.5; L(sp.outputs[i],k.inputs[0]); L(k.outputs[0],cc.inputs[i])
    cd=N.new("ShaderNodeCameraData"); mr=N.new("ShaderNodeMapRange"); mr.inputs[1].default_value=96; mr.inputs[2].default_value=104; L(cd.outputs["View Z Depth"],mr.inputs[0]); L(mr.outputs[0],cc.inputs[2]); L(cc.outputs[0],em.inputs[0]); L(em.outputs[0],o.inputs[0]); return g,m
def fotografa4(g,m,out,nome,dirs,g0=0,inc=0,gira=0,rola=0):
    s=bpy.context.scene; v=bpy.context.view_layer; r=s.render; RAS=ARG[2]=="rastro"; [setattr(o.animation_data,"action",None) for o in bpy.data.objects if o.type=="ARMATURE" and o.animation_data]   # senao a foto reaplica a animacao e perde os ajustes de pose
    for d in dirs:
        g.rotation_euler=(math.radians(inc),math.radians(rola),math.radians(g0+45*d+gira))
        bpy.context.view_layer.update()
        for mt,suf,cb in () if RAS else ((None,"a","8"),(m,"b","16")): v.material_override=mt; r.image_settings.color_depth=cb; r.filepath=f"{out}/{nome}_d{d}_{suf}.png"; bpy.ops.render.render(write_still=True)
    v.material_override=None
    if 'hd' not in next(o for o in bpy.data.objects if o.type=="ARMATURE"): return
    arm=next(o for o in bpy.data.objects if o.type=="ARMATURE"); b=arm.pose.bones["arma"]; M=arm.matrix_world@b.matrix@arm.data.bones["arma"].matrix_local.inverted(); H=V(arm["hd"]); from bpy_extras.object_utils import world_to_camera_view as wc; json.dump([[wc(s,s.camera,M@(H+V(k)))[:3] for k in((-.27,-.66,0),(-.20,-.24,0))]],open(f"{out}/{nome}_d{dirs[-1]}.json","w"))
corpo3.prepara=prepara4; corpo3.fotografa=fotografa4
ERETO={'spine_01':(EIX,0,0),'spine_02':(EIX,0,0)}
def quadros():
    P=[q("Sword_Idle",i*40/6,fase=i/6,roda=float(os.environ.get("RODA","150")),nuca=-7,osso=ERETO) for i in range(6)]; R=ciclo("Sprint_Loop",16,8,nuca=-8,roda=60)
    A=[q("Sword_Attack",f,av=a,nuca=-8,roda=r) for f,a,r in((2,0,75),(6,-.04,20),(7.3,-.07,0),(8.3,-.05,0),(9,.05,0),(9.6,.16,0),(10.4,.28,0),(12,.32,0),(18,.22,30),(28,.05,110))]; from morte import MORTES; return P+R+A+MORTES["orc"]()
if __name__=="__main__":
    import morte; _e=corpo3.efeitos
    def efeitos(s,g,arm,i):
        _e(s,g,arm,i)
        if i>=7: [setattr(o,"hide_render",True) for o in bpy.data.objects if o.name.startswith(("olho","brilho"))]
    corpo3.efeitos=efeitos; g=monta(); g.arm["hd"]=list(g.hd); g.ppu=84; g.H=(400,312,.29); g.nuca=-6; os.makedirs(ARG[1],exist_ok=True); g.fotos([q("Sword_Attack",f,av=float(np.interp(f,(8.3,9,9.6,10.4),(-.05,.05,.16,.28))),nuca=-8) for f in np.linspace(8.3,10.9,26)] if ARG[2]=="rastro" else [q(os.environ["ACAO"],float(f),nuca=-8) for f in os.environ["FS"].split(",")] if "FS" in os.environ else quadros(),ARG[1],"tudo" if ARG[2]=="rastro" else ARG[2],[int(d) for d in ARG[3].split(",")],wa0=-28,punho=False); diz("fim")
