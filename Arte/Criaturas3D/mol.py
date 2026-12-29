"""oficina das criaturas: esqueleto e corpo ajustaveis + roupa, armadura, pelo, capa, cabelo, asa e armas. Mesmo metodo do orc aprovado."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import orc4,morte; from orc4 import *; from paleta import *
PAL=dict(B); USO=[]
def material(n):
    if n in bpy.data.materials: return bpy.data.materials[n]
    if n not in PAL: raise KeyError("sem cor: "+n)
    USO.append(n); m=bpy.data.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); L=m.node_tree.links.new; out=N.new("ShaderNodeOutputMaterial"); e=N.new("ShaderNodeEmission"); c=N.new("ShaderNodeCombineColor"); L(c.outputs[0],e.inputs[0]); L(e.outputs[0],out.inputs[0])
    c.inputs[0].default_value=len(USO)/32; assert len(USO)<32; a=N.new("ShaderNodeAttribute"); a.attribute_name="tom"; L(a.outputs["Fac"],c.inputs[1]); d=N.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value=(1,1,1,1); s=N.new("ShaderNodeShaderToRGB"); L(d.outputs[0],s.inputs[0]); L(s.outputs[0],c.inputs[2]); return m
def fx(c): PAL.setdefault("fx_"+c,(c,A_LUZ)); return material("fx_"+c)
orc4.material=material; morte.fx=fx
def grava_mats(out): json.dump([[n,*PAL[n]] for n in USO],open(out+"/mats.json","w"))
def nn(v): v=np.asarray(v,float); return v/max(1e-9,np.linalg.norm(v))
sm=lambda x,a,b: (lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# ------------------------------------------------ esqueleto
def ossatura(n,base="ual",ombro=.108,quadril=.046,perna=.80,ossos=(),nuca=-6):
    s=Gente.__new__(Gente); s.n=n; s.nuca=nuca; random.seed(7); s.arm,(o,)=abre(Q+("ual2/fem.glb" if base=="fem" else "ual/ual.glb"))
    for f in(["ual/ual.glb"] if base=="fem" else [])+["ual2/ual2.glb"]: antes=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=Q+f); [bpy.data.objects.remove(x) for x in set(bpy.data.objects)-antes]
    bpy.context.view_layer.objects.active=s.arm; bpy.ops.object.mode_set(mode="EDIT"); eb=s.arm.data.edit_bones; ab=.93*(1-perna)
    for b in eb: b.use_connect=False
    fz=lambda z: z*perna if z<.93 else z-ab
    for b in eb:
        q_=b.name; sg=1 if q_.endswith("_l") else -1; d=ombro*sg if q_.startswith(("upper","lower","hand")+DED) else quadril*sg if q_.startswith(("thigh","calf","foot","ball")) else 0; h,t=b.head.copy(),b.tail.copy(); dz=fz(h.z)-h.z; b.head=V((h.x+d,h.y,h.z+dz)); b.tail=V((t.x+d,t.y,t.z+dz))
    s.J={b.name:b.head.copy() for b in eb}; s.dz=.186-ab; s.perna=perna; s.hd=s.J["hand_r"]+V((-.10,-.03,-.06)); s.he=s.J["hand_l"]+V((.10,-.03,-.06))
    for nome,pai,p in [("arma","hand_r",s.hd),("orbe","arma",s.hd+V((0,-.9,0))),("escudo","lowerarm_l",(s.J["lowerarm_l"]+s.J["hand_l"])/2)]+list(ossos): b=eb.new(nome); p=V(p); b.head=p; b.tail=p+V((0,0,.1)); b.parent=eb[pai]; s.J[nome]=p
    bpy.ops.object.mode_set(mode="OBJECT"); s.mw=o.matrix_world.copy(); s.mods=[]; o.hide_render=True; s.o=o; s.M=[]; return s
def RABO(z,y=.17,n=4,passo=.16,cai=.10): return [(f"rabo{i+1}","pelvis" if i==0 else f"rabo{i}",(0,y+passo*i,z-cai*i+.045*max(0,i-1)**2)) for i in range(n)]
def CAPA(z,y=.15): return [(f"capa{i+1}","spine_03" if i==0 else f"capa{i}",(0,y+.03*i,z-.30*i)) for i in range(3)]
def CAB(y,z,d=.13): return [(f"cab{i+1}","Head" if i==0 else f"cab{i}",(0,y+.05*i,z-d*i)) for i in range(3)]
def ASA(z,y=.16,x=.40,s=.20): return [("asa_l","spine_03",(.07,y,z)),("asb_l","asa_l",(x,y+.09,z+s)),("asa_r","spine_03",(-.07,y,z)),("asb_r","asa_r",(-x,y+.09,z+s))]
# ------------------------------------------------ oficina
class Bicho(Obra):
    def __init__(s,g): super().__init__(g); s.b=None; s.ox=0
    # --- pecas com divisao de cor: div=[(material, fn(centros)->mascara)]
    def peca(s,mat,P,F,tom,ossos,suave=True,div=()):
        P=np.asarray(P,np.float32); tom=np.asarray(tom,np.float32)
        if not div: return super().peca(mat,P,F,tom,ossos,suave)
        W=ossos(P) if callable(ossos) else {ossos:np.ones(len(P))}; C=np.array([P[list(f)].mean(0) for f in F]); falta=np.ones(len(F),bool)
        for m,fn in list(div)+[(mat,lambda C:np.ones(len(C),bool))]:
            k=np.asarray(fn(C),bool)&falta; falta&=~k
            if not k.any(): continue
            f2=[F[i] for i in np.nonzero(k)[0]]; u=np.unique(np.concatenate([np.array(f) for f in f2])); mp=np.zeros(len(P),int); mp[u]=np.arange(len(u)); w2={b:np.asarray(w)[u] for b,w in W.items()}; super().peca(m,P[u],[tuple(int(x) for x in mp[list(f)]) for f in f2],tom[u],lambda P,w2=w2:w2,suave)
    def vol(s,mat,v,ossos,pinta=None,cav=1.,sombra=True,div=()):
        P,F=v.malha()
        if not len(P): diz("VAZIO",mat); return
        N=v.normal(P); suav=v.copia(borra3(v.f,3)); c=np.clip((suav.le(P)-v.le(P))/v.h*1.6,-1,1); t=.5+c*np.where(c>0,.16,.30)*cav
        s.peca(mat,P,F,t+(pinta(P,N) if pinta else 0),ossos,True,div)
        if sombra: s.vols.append(v)
    # --- corpo: medidas do orc remapeadas para as juntas deste esqueleto
    def corpo(s,tw=1,td=1,cint=1,quad=1,br=1,pn=1,musc=1,barriga=0,seio=0,mao=1,pe=1,mos="punho",pes="bota",pesc=1,h=.0085,pet=1):
        J=s.g.J; dz=s.g.dz; ux,ex,wx=J["upperarm_l"].x,J["lowerarm_l"].x,J["hand_l"].x; tx=J["thigh_l"].x-.136; kz=s.g.perna/.80; g=s.g
        s.X=X=lambda x: x*ux/.298 if x<=.298 else ux+(x-.298)/.28*(ex-ux) if x<.578 else ex+(x-.578)/.27*(wx-ex) if x<.848 else wx+(x-.848)*mao
        s.Zp=Zp=lambda z: z*kz if z>.12 else z; s.tx=tx; s.az=1.255+dz; s.wx=wx
        v=Vol((-X(1.10),-.42 if barriga or seio else -.34,-.03),(X(1.10),.34,1.52+dz),h); mz=.6+.4*musc
        T=lambda c,r,k=.04,rot=(0,0,0):v.elip((c[0]*tw,c[1]*td,c[2]+dz),(r[0]*tw,r[1]*td,r[2]),k,rot); ka=np.mean([(ex-ux)/.28,(wx-ex)/.27])
        B_=lambda c,r,k:v.elip((X(c[0]),c[1],c[2]+dz),(r[0]*ka,r[1]*br,r[2]*br),k); Pn=lambda c,r,k,rot=(0,0,0):v.elip((c[0]+tx,c[1],Zp(c[2])),(r[0]*pn,r[1]*pn,r[2]*kz),k,rot)
        v.elip((0,.03*td,.79+dz),(.205*tw*quad,.155*td,.13)); v.elip((0,.005,.95+dz),(.205*tw*cint,.150*td*(.5+.5*cint),.17)); T((0,.015,1.14),(.275*pet,.185,.19)); v.cap((0,.05,1.35+dz),(.25*tw*pet,.06,1.285+dz),.105*td,.09*td,.06); v.cap((0,.02,1.28+dz),(0,-.05,1.42+dz),.135*pesc,.12*pesc,.05)
        v.elip((.10*tw*quad,.13*td,.765+dz),(.115*tw*quad,.09*td,.115),.03)
        if musc>.3:
            T((.215*pet,.06,1.10),(.10,.105,.17)); T((.130*pet,-.130,1.195),(.140*pet,.075*mz,.092),.022,(0,14,-10))
            if not barriga: [T((.050,-.148,z),(l,.032*mz,.037),.014) for z,l in((1.055,.050),(.978,.050),(.900,.046))]; T((.165*cint,-.075,.965),(.065,.080,.115),.025,(0,12,0)); [T((.205,-.085+.012*i,1.075-.050*i),(.045,.045,.020),.015,(0,30,0)) for i in range(3)]
            T((.135,.150,1.205),(.115,.060,.110),.03,(0,-20,0)); v.cap((0,.215*td,.86+dz),(0,.235*td,1.26+dz),.016,.02,.035,sub=True)
        if barriga: v.elip((0,-.10*td-.10*barriga,.93+dz),(.215*tw*(1+.12*barriga),.155*td+.05*barriga,.175),.05); v.elip((0,-.262*td-.145*barriga,.90+dz),(.014,.03,.016),.012,sub=True)
        if seio: v.elip((.080*tw,-.115*td,1.165+dz),(.082*tw,.070*seio+.030,.080),.025); v.elip((.16*tw*cint,-.02,.96+dz),(.03,.03,.03),.05)
        B_((.325,.060,1.285),(.130,.130,.125),.035); v.cap((X(.30),.065,1.262+dz),(X(.575),.07,1.258+dz),.088*br,.070*br,.03)
        if musc>.3: B_((.455,.005,1.262),(.115,.072*mz,.080),.018); B_((.440,.125,1.250),(.125,.066*mz,.082),.018)
        v.cap((X(.575),.07,1.255+dz),(X(.845),.065,1.255+dz),.076*br,.058*br,.03); B_((.655,.045,1.262),(.110,.082*mz,.076),.022); B_((.645,.115,1.245),(.095,.050*mz,.062),.018)
        M_=lambda p:(wx+(p[0]-.848)*mao,.065+(p[1]-.065)*mao,1.255+dz+(p[2]-1.255)*mao); m_=lambda *r:[q_*mao for q_ in r]; gx,gy,gz=g.J["hand_l"].x+.10,.04,g.J["hand_l"].z-.06; s.furo=(gx,gy,gz)
        if mos=="punho":
            v.elip(M_((.915,.055,1.262)),m_(.090,.085,.055),.03)
            for i,y in enumerate((-.012,.034,.080,.122)): r=.030-.002*abs(i-1); v.linha([M_(p) for p in((.930,y,1.272),(.992,y,1.262),(1.000,y,1.205),(.945,y,1.172))],m_(r,r*1.08,r,r*.9),.007)
            v.linha([M_(p) for p in((.870,-.010,1.225),(.925,-.050,1.200),(.975,-.040,1.178))],m_(.038,.032,.026),.012)
        elif mos=="aberta":
            v.elip(M_((.915,.060,1.252)),m_(.085,.080,.042),.03); s.unhas=[]
            for i,y in enumerate((-.022,.032,.085,.132)): l=(.155,.180,.172,.135)[i]; p=[M_(q_) for q_ in((.960,y,1.256),(.960+l*.52,y+(y-.055)*.25,1.268),(.960+l*.95,y+(y-.055)*.40,1.225))]; v.linha(p,m_(.027,.023,.017),.008); s.unhas.append((p[2],nn(np.array(p[2])-p[1])))
            p=[M_(q_) for q_ in((.880,-.005,1.240),(.930,-.070,1.228),(.985,-.098,1.200))]; v.linha(p,m_(.034,.027,.019),.012); s.unhas.append((p[2],nn(np.array(p[2])-p[1])))
        v.cap((.138+tx,.0,Zp(.74)),(.142+tx,.0,Zp(.43)),.128*pn,.082*pn,.03); v.cap((.142+tx,.0,Zp(.43)),(.138+tx,.03,Zp(.121)),.078*pn,.060*pn,.03)
        if musc>.3: Pn((.165,-.055,.60),(.085,.078*mz,.150),.018,(0,6,0)); Pn((.092,-.050,.55),(.050,.060,.105),.016); Pn((.142,.075,.60),(.090,.066*mz,.140),.02); Pn((.142,-.072,.432),(.056,.040,.052),.014)
        Pn((.150,.055,.315),(.078,.066*mz,.115),.02); fx_=.138+tx; q_=lambda x,y,z:(fx_+x*pe,y*pe,z*pe); r_=lambda *r:[a*pe for a in r]; v.cap((fx_,.03,Zp(.125)),q_(0,.02,.06),.058*pn,.055*pe,.03)
        if pes=="bota": v.elip(q_(0,-.065,.045),r_(.082,.170,.058),.03)
        elif pes in("pe","pata"):
            v.elip(q_(0,-.045,.042),r_(.070,.130,.050),.03); s.dedos=[]; k=5 if pes=="pe" else 4
            for i in range(k):
                a=(i/(k-1)*2-1); r=(.030,.025,.023,.021,.019)[i] if pes=="pe" else (.038,.044,.044,.038)[i]; c=q_(a*.064,-.185+.022*a+.03*a*a if pes=="pe" else -.170+.04*a*a,.028 if pes=="pe" else .036); v.elip(c,r_(r,r*1.5,r),.008); s.dedos.append((c,r*pe))
        elif pes=="casco": v.cap((fx_,.02,.12),(fx_,-.02,.06),.062*pn,.075,.02)
        elif pes=="garra": s.dedos=[]; v.elip((fx_,.0,.06),(.045,.055,.045),.02); [(v.linha([(fx_,.0,.055),(fx_+a*.05,-.10+.03*abs(a),.045),(fx_+a*.085,-.19+.05*abs(a),.024)],(.034,.026,.020),.012),s.dedos.append(((fx_+a*.085,-.19+.05*abs(a),.024),.02))) for a in(-1,0,1)]; v.linha([(fx_,.02,.05),(fx_,.13,.026)],(.030,.018),.012)
        if mos=="punho": v.sim=False; [v.cap((sg*gx,-.022*mao,gz+.002),(sg*gx,.130*mao+.02,gz+.002),.030*(.4+.6*mao),.030*(.4+.6*mao),.012) for sg in(-1,1)]; v.sim=True
        s.b=v; s.PB=pesos_g(g); s.fenda(v); return v
    def fenda(s,v,e=.010):
        """separa a perna esquerda da direita, senao a malha gruda uma na outra"""
        if hasattr(s,'Zp'): x,y,Z=v.xyz(); v.f=np.maximum(v.f,np.minimum(e-x,s.Zp(.60)-Z)).astype(np.float32)
    # --- medidas na superficie
    def raio(s,c,d,e,rmax=.5): c,d=A_(*c),A_(*nn(d)); t=np.arange(.02,rmax,.004,dtype=np.float32); k=np.nonzero(s.b.le(c+d*t[:,None])>e)[0]; r=t[k[0]] if len(k) else .1; return c+d*r,d
    def na_pele(s,ang,z,e=0,cy=.01): a=math.radians(ang); return s.raio((0,cy,z),(math.sin(a),-math.cos(a),0),e)
    def frente(s,x,z,e=0): return s.raio((x,.02,z),(0,-1,0),e)[0]
    def braco(s,x,a,e): return s.raio((s.X(x),.065,s.az),(0,math.cos(a),math.sin(a)),e)
    def perna(s,z,a,e):
        q,d=s.raio((.142+s.tx,.018,z),(math.cos(a),math.sin(a),0),e); c=A_(.142+s.tx,.018,z); return (c+(q-c)*(c[0]-.040)/(c[0]-q[0]) if q[0]<.040 else q),d
    def pele_m(s,mat,m,e,ossos=None,pinta=None,relevo=0,div=(),cav=1.): b=s.b; t=casca(b,e+relevo,np.broadcast_to(m,b.f.shape)); s.fenda(t,.007); s.vol(mat,t,ossos or s.PB,pinta or COURO,cav,True,div); return t
    # --- roupa
    def cinto(s,z=.835,mat="couro",larg=.040,fivela="aco",reb="aco",esp=.024,tam=1.):
        x,y,Z=s.b.xyz(); z=z+s.g.dz; m=np.maximum(np.abs(Z-z)-larg,np.abs(x)-s.ox if s.ox else -1.); s.pele_m(mat,np.maximum(m,np.abs(x)-s.X(.30)),esp+.007*(np.abs(Z-z)>larg-.011),CINT)
        if fivela: c=s.frente(0,z,esp+.010); v=Vol(c-.11*tam,c+.11*tam,.006,False); v.caixa(c,(.062*tam,.014,.052*tam),.004); v.caixa(c,(.040*tam,.05,.030*tam),.004,sub=True); v.cap((c[0]-.04*tam,c[1]-.006,c[2]),(c[0]+.012,c[1]-.012,c[2]),.009,.008,.006); s.vol(fivela,v,"pelvis",lambda P,N:.10+.06*ruido(P,(30,30,30),7))
        if reb: pregos(s,[s.na_pele(a,z,esp+.004) for a in(-75,-52,-32,32,52,75,110,140,180,-110,-140)],.011,"pelvis",reb)
    def correia(s,cruz=True,mat="couro",larg=.036,fivela="aco",zc=1.105,inc=1.02,e=.017,lado=1):
        x,y,Z=s.b.xyz(); xs=s.b.ax[0][:,None,None]; zc+=s.g.dz; d=np.abs(np.abs(x)-np.abs(Z-zc)*inc)/1.43 if cruz else np.abs(xs*lado-(Z-zc)*inc)/math.hypot(1,inc); m=np.maximum(d-larg,np.maximum(.875+s.g.dz-Z,Z-1.36-s.g.dz)); m=np.maximum(m,np.abs(x)-s.X(.29)); s.pele_m(mat,m,e+.007*(d>larg-.010),None,lambda P,N:COURO(P,N)+.05)
        if fivela: c=s.frente(0,zc,e+.005); v=Vol(c-.09,c+.09,.0055,False); v.caixa(c,(.044,.012,.044),.004,(0,45,0)); v.caixa(c,(.026,.05,.026),.004,(0,45,0),sub=True); s.vol(fivela,v,"spine_02",lambda P,N:.12+0*P[:,0])
    def bracad(s,x0=.655,x1=.835,mat="couro",reb="aco",pelo=None,lado=0,e=.018):
        x=s.b.xyz()[0]; a,b_=s.X(x0),s.X(x1); f=(b_-a)*.10; m=np.maximum(a-x,x-b_); xs=s.b.ax[0][:,None,None]; m=np.maximum(m,-xs*lado) if lado else m; s.pele_m(mat,m,e+.010*((x<a+f)|(x>b_-f)),lado_osso("lowerarm")); sg_=(lado,) if lado else (-1,1); S3=lambda q,sg:q*A_(sg,1,1)
        if reb: pregos(s,[(S3(q,sg),n) for sg in sg_ for xx in(x0+.28*(x1-x0),x0+.70*(x1-x0)) for k in range(8) for q,n in[s.braco(xx,2*math.pi*k/8+xx*5,e+.004)]],.0115,lado_osso("lowerarm"),reb)
        if pelo:
            T=[]
            for sg in sg_:
                for ln,(xx,cp) in enumerate(((x0-.005,.070),(x0-.015,.055))):
                    for k in range(15): q,n=s.braco(xx,2*math.pi*(k+.5*ln)/15,.016+.012*ln); T.append((S3(q,sg),V((-sg*.55,n[1]*.75,n[2]*.75)),V((sg*.3,n[1],n[2])),cp*random.uniform(.8,1.25),.021))
            tufos(s,T,pelo,lado_osso("lowerarm"))
    def faixas(s,parte,a,b,mat="faixa",e=.012,passo=26):
        """tiras enroladas (antebraco ou canela)"""
        x,y,Z=s.b.xyz()
        if parte=="braco": c=x; a,b=s.X(a),s.X(b); O=lado_osso("lowerarm"); fz=lambda P:np.abs(P[:,0])+.10*P[:,2]+.12*P[:,1]; r=x+.10*Z+.12*y
        else: c=Z; a,b=s.Zp(a),s.Zp(b); O=s.PF; fz=lambda P:P[:,2]+.16*np.abs(P[:,0])+.10*P[:,1]; r=Z+.16*x+.10*y
        m=np.maximum(a-c,c-b); m=np.maximum(m,.06-x) if parte!="braco" else np.maximum(m,-1); s.pele_m(mat,m,e+.006*np.abs(((r*passo)%1)*2-1),O,lambda P,N:.20*np.abs(((fz(P)*passo)%1)*2-1)-.10+.08*ruido(P,(40,40,40),5))
    @property
    def PF(s): return pesos_g(s.g,("calf","foot","ball"))
    def botas(s,z=.265,mat="bota",pelo="pelo",sola=True,e=.024,rug=.006,ep=.042):
        b=s.b; x,y,Z=b.xyz(); z=s.Zp(z); s.pele_m(mat,np.maximum(Z-z,.02-x),e+rug*np.sin(Z*95+3*np.sin(x*20)+y*14)*(Z>.07)*(Z<z-.04),s.PF,lambda P,N:COURO(P,N)+.05*np.sin(P[:,2]*95))
        if sola: s.pele_m(mat,np.maximum(np.abs(Z-.004)-.022,.02-x),e+.010,s.PF,lambda P,N:-.28+0*P[:,0])
        if pelo:
            T=[]
            for sg in(-1,1):
                for ln in(0,1):
                    for k in range(13): q,d=s.perna(z+.007-.012*ln,2*math.pi*(k+.5*ln)/13,.026+.010*ln); T.append((q*A_(sg,1,1)+A_(0,0,.018),V((d[0]*sg*.42,d[1]*.42,-1)),V((d[0]*sg,d[1],.2)),random.uniform(.065,.105),.031))
            tufos(s,T,pelo,lado_osso("calf")); s.pele_m(pelo,np.maximum(np.abs(Z-z-.018)-.024,.02-x),ep,lado_osso("calf"),lambda P,N:.14*ruido(P,(40,40,12),8)-.02)
    def OM(s,P,k=.52): r={}; [r.update({f"upperarm{L}":((P[:,0]>0)==(L=="_l"))*k,f"clavicle{L}":((P[:,0]>0)==(L=="_l"))*(1-k)}) for L in("_l","_r")]; return r
    def ombreira(s,mat="couro",friso="aco",lados=(-1,1),R_=(.158,.172,.150),espinhos=(1,1,1,1,1),me="aco",pelo="pelo",desc=(0,0,0),tamE=.075,div=(),sulco=True,pinta=None):
        dz=s.g.dz; ce=A_(s.X(.322)+desc[0],.050+desc[1],1.285+dz+desc[2]); n=nn((-.06,-.10,1)); r=max(R_)+.12; OM=s.OM
        v=Vol((-ce[0]-r,ce[1]-r,ce[2]-r),(ce[0]+r,ce[1]+r,ce[2]+r),.0075); v.elip(ce,R_,.001); X,Y,Z=v.xyz(); h=(X-ce[0])*n[0]+(Y-ce[1])*n[1]+(Z-ce[2])*n[2]; cort=.012+.012*np.cos(np.arctan2(Y-ce[1],X-ce[0])*2); d0=v.f.copy(); fora=v.ax[0][:,None,None]*lados[0]*-1-.001 if len(lados)==1 else np.full((1,1,1),-1.); dom=v.copia(np.maximum(np.maximum(np.maximum(d0,-(d0+.024)),cort-h),fora))
        if sulco: su=np.abs(np.sqrt((X-ce[0]+.02)**2+(Y-ce[1])**2)-R_[0]*.56); dom.f=np.maximum(dom.f,d0+.010*np.clip(1-su/.010,0,1)).astype(np.float32)
        s.vol(mat,dom,OM,pinta or (lambda P,N:COURO(P,N)+.06*N[:,2]),div=div)
        if friso: s.vol(friso,v.copia(np.maximum(np.maximum(np.maximum(d0-.013,-(d0+.028)),np.abs(h-cort-.012)-.022),fora)),OM,lambda P,N:.05+.09*ruido(P,(28,28,28),9)-.22*(ruido(P,(55,55,55),10)>.62))
        for sg in lados:
            for i,dd in enumerate([(-.05,-.60,.55),(.55,-.30,.60),(.45,.45,.60),(-.35,.10,.95),(.05,.05,1)]):
                if not espinhos or not espinhos[i]: continue
                dd=nn(dd); q=(ce+dd*A_(*R_)*.98)*A_(sg,1,1); dd=dd*A_(sg,1,1); L_=tamE*espinhos[i] if i in(1,2,3) else tamE*.47*espinhos[i]; s.espinho(q,dd,L_,.024+.10*max(0,L_-.075),me,OM)
        if pelo:
            T=[]
            for sg in lados:
                for ln in(0,1):
                    for k in range(20): a=2*math.pi*(k+.5*ln)/20; d=A_(math.cos(a),math.sin(a),0); q=ce+d*A_(*R_)*(1.02-.06*ln)+n*(.006+.012*math.cos(2*a)-.010*ln); T.append((q*A_(sg,1,1),V((d[0]*sg*.75,d[1]*.75,-.62 if ln==0 else -.95)),V((d[0]*sg,d[1],.5)),random.uniform(.095,.135),.032))
            tufos(s,T,pelo,OM)
        s.vols.append(dom); return ce
    def espinho(s,p,d,L,r,mat,osso,curva=None,rp=.003):
        p,d=np.asarray(p,float),nn(d); pts=[p,p+d*L] if curva is None else [p,p+d*L*.5+np.asarray(curva)*.35,p+d*L*.92+np.asarray(curva)]; rs=(r,rp) if curva is None else (r,r*.72,rp); s.tubo(pts,rs,mat,osso,lambda P,N,p=p,d=d,L=L:-.10+.34*np.clip(((P-p)@d)/L,0,1))
    def tubo(s,pts,rs,mat,osso,pinta=None,k=.006,h=None,sub=8,sombra=True,div=()):
        """tubo suave por pontos (curva de Catmull) com raios"""
        p=np.array(pts,float); r=np.array(rs,float)
        if len(p)>2:
            e=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); Q_=[];Rr=[]
            for i in range(len(p)-1):
                for t in np.linspace(0,1,sub,endpoint=False): a,b,c,d=e[i:i+4]; Q_.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)); Rr.append(r[i]+(r[i+1]-r[i])*t)
            p=np.array(Q_+[p[-1]]); r=np.array(Rr+[r[-1]])
        m=max(r.max(),.004); h=h or max(.0045,min(.009,m/4)); v=Vol(p.min(0)-m-.03,p.max(0)+m+.03,h,False); v.linha(p,np.maximum(r,.002),k); s.vol(mat,v,osso,pinta,1.,sombra,div); return p
    def bola(s,c,r,mat,osso,pinta=None,rot=(0,0,0),h=None,sombra=False,div=()):
        r=(r,)*3 if np.isscalar(r) else r; R=max(r)+.02; v=Vol(A_(*c)-R,A_(*c)+R,h or max(.003,min(r)/4),False); v.elip(c,r,.001,rot); s.vol(mat,v,osso,pinta or (lambda P,N:0*P[:,0]),.3,sombra,div)
    def saiote(s,mat="pano",z=.805,comp=lambda f:.175+.105*max(0,f)**6+.06*max(0,-f)**2,dobras=17,rasgo=.30,roda=.045,e=.020,div=(),NA=150,NR=26,arco=None,seg=1.,barra=None,osso="pelvis",liso=False,pinta=None):
        """superficie com dobras presa as coxas. arco: so de -arco a +arco graus (tanga). barra: (mat,fracao)"""
        z+=s.g.dz; rng=np.random.default_rng(3); jag=rng.uniform(0,1,NA+1); Pp=[];Tt=[];U=[];Vv=[]; n=NA+1 if arco else NA
        for j in range(n):
            a=(-arco[1]+(arco[0]+arco[1])*j/NA)*math.pi/180 if arco else 2*math.pi*j/NA; q0,d=s.na_pele(math.degrees(a),z,e); f=math.cos(a); c=comp(f) if not arco else comp(j/NA*2-1); den=abs((j/5.)%2-1); c*=1-rasgo*den*(.45+.55*jag[(j//10*10)%NA]); c-=.10*rasgo*jag[j%NA]; ph=a*dobras+1.3*math.sin(a*3)
            for i in range(NR): u=i/(NR-1); q=q0+d*(.020*u+roda*math.sin(u*1.6)*(1-.5*abs(f))+(0 if liso else math.sin(ph)*.014*min(1,u*2.2)))+A_(0,0,-c*u); Pp.append(q); U.append(u); Vv.append(j/NA); Tt.append(.52+(0 if liso else .17*math.sin(ph))-.22*(1-u)**3-.12*u**4+.07*math.sin(j*2.4+u*3))
        Pp=np.array(Pp,np.float32); U=np.array(U); Vv=np.array(Vv); F=[(j*NR+i,((j+1)%n)*NR+i,((j+1)%n)*NR+i+1,j*NR+i+1) for j in range(NA) for i in range(NR-1)]; k=np.clip(U*1.15,0,.86)*seg; l=np.clip(.5+Pp[:,0]/.20,0,1); W={osso:1-k,"thigh_l":k*l,"thigh_r":k*(1-l)}
        if barra or div: Fc=np.array(F); uc,vc=U[Fc].mean(1),Vv[Fc].mean(1); dv=([(barra[0],lambda C:(uc>1-barra[1])|((np.abs(vc-.5)>.5-barra[1]*.5) if arco else False))] if barra else [])+[(m,(lambda C,fn=fn:fn(uc,vc))) for m,fn in div]
        else: dv=()
        s.peca(mat,Pp,F,np.array(Tt)+(pinta(U,Vv) if pinta else .06*ruido(Pp,(20,20,20),11)),lambda P:W,True,dv)
    def capa(s,mat,barra=None,z0=None,comp=.80,la0=.20,la1=.36,y0=.17,rasgo=.12,ombros=True,NA=70,NR=40,gola=None):
        """pano com dobras fundas, preso aos ossos da capa"""
        dz=s.g.dz; z0=z0 or 1.33+dz; z1=max(.10,z0-comp); rng=np.random.default_rng(4); jag=rng.uniform(0,1,NA+1); P=[];U=[];Vv=[];T=[];W=[]
        for j in range(NA+1):
            a=j/NA*2-1; den=abs((j/4.)%2-1); fim=rasgo*(den*.6+.4*jag[j//8*8])
            for i in range(NR):
                u=i/(NR-1); la=la0+(la1-la0)*u**.8; ph=a*13+.8*math.sin(a*5+u*2); P.append((a*la,y0+.10*u**1.2+.05*(1-a*a)-(.22*abs(a)**3)*(1-u)**2-.03*abs(a)+.024*math.sin(ph)*min(1,.25+u*1.6),z0-.05*abs(a)**2*(1-u)+(z1-z0)*u*(1-fim*u))); U.append(u); Vv.append(j/NA); T.append(.50+.24*math.sin(ph)*min(1,.3+u*1.4)+.10*(1-u)-.08*u**3)
        P=np.array(P,np.float32); U=np.array(U); Vv=np.array(Vv); p=U*3; b0=np.clip(p.astype(int),0,2); f=p-b0; W={"spine_03":(U<.03)*1.,**{f"capa{k+1}":np.zeros(len(P)) for k in range(3)}}
        for k in range(3): m=(b0==k)&(U>=.03); W[f"capa{k+1}"][m]+=1-f[m]*(k<2); W[f"capa{min(2,k+1)+1}"][m]+=f[m]*(k<2)
        F=[(j*NR+i,(j+1)*NR+i,(j+1)*NR+i+1,j*NR+i+1) for j in range(NA) for i in range(NR-1)]; Fc=np.array(F); uc,vc=U[Fc].mean(1),Vv[Fc].mean(1); s.peca(mat,P,F,np.array(T)+.06*ruido(P,(18,18,18),12),lambda P:W,True,[(barra,lambda C:(np.abs(vc-.5)>.465)|(uc>.955))] if barra else ())
        if gola: # manto dobrado sobre os ombros e o pescoco
            x,y,Z=s.b.xyz(); h=Z-(1.225+dz+.10*np.clip(-y*0+np.abs(x)*-.4,-1,1)); m=np.maximum(-h+.05*np.sin(np.arctan2(y,s.b.ax[0][:,None,None])*3)*.3,np.maximum(np.abs(x)-s.X(gola),Z-1.45-dz)); s.pele_m(mat,m,.026+.012*np.sin(Z*70+np.abs(x)*30+y*20),lambda P:MANTO(P,s),lambda P,N:.10*np.sin(P[:,2]*70+np.abs(P[:,0])*30+P[:,1]*20)+.06*ruido(P,(16,16,16),3))
    def rabo(s,pts,rs,mat,div=(),pinta=None,n=4):
        """tubo curvo com peso ao longo dos ossos rabo1..n"""
        C=np.array([s.g.J[f"rabo{i+1}"] for i in range(n)]); 
        def W(P): D=np.linalg.norm(P[:,None]-C[None],axis=2); i=D.argmin(1); D=1/np.maximum(D,.03)**3; D/=D.sum(1,keepdims=True); D[D<.08]=0; D/=D.sum(1,keepdims=True); return {f"rabo{k+1}":D[:,k] for k in range(n)}
        s.tubo(pts,rs,mat,W,pinta,div=div); return W
    # --- pelo: mechas seguindo a superficie de um volume
    def pelagem(s,v,cond,passo,comp,larg,dire,mat,ossos,ergue=.45,jit=.25,n=6000,semente=1,lados=4):
        """cond(P,N)->mascara; dire(P,N)->direcao"""
        P,F=v.malha(); N=v.normal(P); rg=np.random.default_rng(semente); i=np.nonzero(cond(P,N))[0]; i=rg.permutation(i)[:n]; g=set(); T=[]; D=dire(P,N) if callable(dire) else np.broadcast_to(np.asarray(dire,float),P.shape)
        for k in i:
            c=tuple(np.floor(P[k]/passo).astype(int))
            if c in g: continue
            g.add(c); T.append((P[k]-N[k]*larg*.6,V(nn(D[k])+N[k]*ergue+rg.uniform(-jit,jit,3)),V(N[k]),comp*rg.uniform(.75,1.3),larg*rg.uniform(.85,1.2)))
        if T: tufos(s,T,mat,ossos,lados)
        return len(T)
    # --- armas: cabo no eixo y, ponta em -y, a partir do furo da mao
    def H(s,esq=False): return A_(*(s.g.he if esq else s.g.hd)),("hand_l" if esq else "arma")
    def cabo(s,pts,rs,mat="madeira",esq=False): H,o=s.H(esq); s.tubo([H+A_(*p) for p in pts],rs,mat,o,lambda P,N:.14*ruido(P,(90,6,90),1)+.10*ruido(P,(30,14,30),2),.004)
    def lamina(s,pts,fio,mat="aco",esq=False,esp=.022,inc=.34,z=0,osso=None,H=None,pinta=None,div=(),h=.0062,fb=.045,ton=(.26,-.22)):
        H0,o0=s.H(esq); H=H0 if H is None else A_(*H); osso=osso or o0; pts=np.array(pts,np.float32); lo=pts.min(0)-.03; hi=pts.max(0)+.03; w=Vol(H+A_(lo[0],lo[1],z-esp-.03),H+A_(hi[0],hi[1],z+esp+.03),h,False); x,y=np.meshgrid(w.ax[0]-H[0],w.ax[1]-H[1],indexing="ij"); d=np.full(x.shape,9.); dentro=np.zeros(x.shape,bool); n=len(pts); df=np.full(x.shape,9.)
        for i in range(n): a,b=pts[i],pts[(i+1)%n]; e=b-a; t=np.clip(((x-a[0])*e[0]+(y-a[1])*e[1])/(e@e),0,1); q=np.hypot(x-a[0]-t*e[0],y-a[1]-t*e[1]); d=np.minimum(d,q); df=np.minimum(df,q) if i in fio else df; dentro^=((a[1]>y)!=(b[1]>y))&(x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1]+1e-9)+a[0])
        d=np.where(dentro,-d,d); es=np.minimum(esp,.004+df*inc); w.f=np.maximum(d[:,:,None],np.abs(w.ax[2][None,None,:]-H[2]-z)-es[:,:,None]).astype(np.float32); fx_=lambda P: df[np.clip(((P[:,0]-w.lo[0])/w.h).round().astype(int),0,df.shape[0]-1),np.clip(((P[:,1]-w.lo[1])/w.h).round().astype(int),0,df.shape[1]-1)]
        s.vol(mat,w,osso,lambda P,N:np.where(fx_(P)<fb,ton[0],ton[1])+.08*ruido(P,(22,22,22),4)-.14*(ruido(P,(60,14,60),5)>.6)+(pinta(P,N) if pinta else 0),.6,True,div)
    def olho(s,C,x,y,z,r,mat="olho",brilho="brilho",rot=14,rb=.33):
        for sg in(-1,1):
            c=C.p(sg*x,y,z); s.bola(c,[q*C.K for q in r],mat,"Head",rot=(0,-rot*sg,0),h=.004)
            if brilho: s.bola(C.p(sg*x*.94,y-r[1]*.8,z+r[2]*.1),[r[0]*rb*C.K,r[1]*.45*C.K,r[2]*.5*C.K],brilho,"Head",lambda P,N:.4+0*P[:,0],h=.003)
    def olho_h(s,C,x,y,z,r=.030,iris="iris",cil="cilio",abre=1.,sob=None,inc=8):
        """olho humano de desenho: branco, iris, brilho, cilio grosso e sobrancelha"""
        for sg in(-1,1):
            B_=lambda dx,dy,dz_,q,m,t=0.,rot=0:s.bola(C.p(sg*(x+dx),y+dy,z+dz_),[u*C.K for u in q],m,"Head",lambda P,N:t+0*P[:,0],(0,-rot*sg,12*sg),.003)
            B_(0,0,0,(r,.010,r*.80*abre),"branco"); B_(-.004,-.007,0,(r*.56,.008,r*.76*abre),iris,.1); B_(-.004,-.012,-.002,(r*.26,.006,r*.42*abre),"pupila"); B_(-.012,-.015,r*.34,(r*.20,.005,r*.20),"branco",.4)
            s.tubo([C.p(sg*(x+a),y+b,z+c) for a,b,c in((-r*.95,-.004,r*.45*abre),(0,-.010,r*.92*abre),(r*1.15,.010,r*.55*abre))],[.007*C.K,.010*C.K,.006*C.K],cil,"Head",lambda P,N:-.1+0*P[:,0],h=.0035,sombra=False)
            if sob: s.tubo([C.p(sg*(x+a),y+b,z+c) for a,b,c in((-r*1.0,-.004,r*1.55),(r*.2,-.004,r*1.55+inc*.002),(r*1.3,.014,r*1.45+inc*.0025))],[.008*C.K,.009*C.K,.004*C.K],sob,"Head",None,h=.0035,sombra=False)
    def dentes(s,C,L,rs,mat="dente"):
        for pts in L:
            for sg in(-1,1):
                q=[C.p(sg*k[0],k[1],k[2]) for k in pts]; a,b=q[0][2],q[-1][2]; s.tubo(q,[r*C.K for r in rs][:len(q)],mat,"Head",lambda P,N,a=a,b=b:-.25+.55*np.clip((P[:,2]-a)/(b-a),0,1),h=.0042)
class Cab:
    """cabeca em medidas locais (raio ~ .15), centro H e escala K"""
    def __init__(s,g,K=1.16,H=(0,-.105,1.535),lo=(-.36,-.29,-.29),hi=(.36,.29,.30),h=.0062): s.K=K; s.g=g; s.H=A_(H[0],H[1],H[2]+g.dz); s.v=Vol(s.H+A_(*lo)*K,s.H+A_(*hi)*K,h)
    def p(s,x,y,z): return s.H+A_(x,y,z)*s.K
    def E(s,c,r,k=.03,rot=(0,0,0),sub=False): s.v.elip(s.p(*c),[q*s.K for q in r],k,rot,sub); return s
    def L(s,pts,rs,k=.015,sub=False): s.v.linha([s.p(*c) for c in pts],[q*s.K for q in rs],k,sub); return s
    def Q(s,c,t,k=.01,rot=(0,0,0),sub=False): s.v.caixa(s.p(*c),[q*s.K for q in t],k,rot,.012,sub); return s
    def l(s,P): return (P-s.H)/s.K
    def xyz(s): x,y,z=s.v.xyz(); return (x-s.H[0])/s.K,(y-s.H[1])/s.K,(z-s.H[2])/s.K
def COURO(P,N): return .10*ruido(P,(14,14,14),5)+.09*ruido(P,(60,60,25),6)
def CINT(P): return {"pelvis":np.full(len(P),.6),"spine_01":np.full(len(P),.4)}
def MANTO(P,s): r=s.PB(P); tot=0; k=np.clip((np.abs(P[:,0])-s.X(.20))/(s.X(.40)-s.X(.20)),0,.6); return {"spine_03":1-k,"upperarm_l":k*(P[:,0]>0),"upperarm_r":k*(P[:,0]<=0)}
def PELE(P,N,dz=0): return .09*ruido(P,(9,9,9),1)+.06*ruido(P,(26,26,26),2)+.05*np.clip(N[:,2],-1,1)+.05*np.exp(-((P[:,2]-1.0-dz)/.22)**2)*(N[:,1]<-.4)
def PELO_T(dirz=(18,18,7),f=.16): return lambda P,N: f*ruido(P,(dirz[0]*2.2,dirz[1]*2.2,dirz[2]*1.4),3)+f*.7*ruido(P,dirz,4)+.05*N[:,2]
def pesos_g(g,quais=None):
    J=g.J; dz=g.dz; seg=[]; tx=J["thigh_l"].x; ux=J["upperarm_l"].x
    def ad(b,a,c,r): seg.append((b,A_(*a),A_(*c),r))
    for L,sg in(("_l",1),("_r",-1)):
        u,e,h=J["upperarm"+L],J["lowerarm"+L],J["hand"+L]; ad("clavicle"+L,(sg*.27*ux,.03,1.30+dz),(sg*.74*ux,.05,1.29+dz),.09); ad("upperarm"+L,u,e,.085); ad("lowerarm"+L,e,h,.075); ad("hand"+L,h,h+V((sg*.16,0,0)),.08); t,c,f=J["thigh"+L],J["calf"+L],J["foot"+L]; ad("thigh"+L,t,c,.105); ad("calf"+L,c,f,.07); ad("foot"+L,f,(f.x,-.06,.04),.06); ad("ball"+L,(f.x,-.12,.03),(f.x,-.22,.03),.05)
    ad("pelvis",(0,.03,.72+dz),(0,.03,.82+dz),.16); ad("spine_01",(0,.01,.86+dz),(0,.01,.96+dz),.17); ad("spine_02",(0,0,.99+dz),(0,0,1.08+dz),.18); ad("spine_03",(0,.01,1.13+dz),(0,.02,1.26+dz),.20); ad("neck_01",(0,0,1.33+dz),(0,-.04,1.40+dz),.12)
    return pesos_seg([x for x in seg if not quais or x[0].startswith(quais)],forca=60 if quais else 4)
def pesos_seg(seg,pot=-5.,sep=True,forca=4):
    def f(P):
        D=[]
        for b,a,c,r in seg:
            d=c-a; t=np.clip(((P-a)@d)/max(1e-9,float(d@d)),0,1); q=np.maximum(np.linalg.norm(P-a-t[:,None]*d,axis=1)-r,0)+.022
            if sep and b.endswith(("_l",".L")): q=q+np.maximum(-P[:,0],0)*forca
            if sep and b.endswith(("_r",".R")): q=q+np.maximum(P[:,0],0)*forca
            D.append(q**pot)
        D=np.array(D); D/=D.sum(0); D[D<.03]=0; D/=D.sum(0); R={}
        for i in range(len(seg)):
            if D[i].max()>0: R[seg[i][0]]=R.get(seg[i][0],0)+D[i]
        return R
    return f
O_="OverhandThrow"
JOG=lambda **k: ciclo("Jog_Fwd_Loop",22,8,**({"nuca":-8,"roda":60}|k)); SPR=lambda **k: ciclo("Sprint_Loop",16,8,**({"nuca":-8,"roda":60}|k)); AND=lambda **k: ciclo("Walk_Loop",32,8,**({"nuca":-7,"roda":60}|k)); PAR=lambda n="Sword_Idle",f=40,**k: ciclo(n,f,6,**({"bal":.5,"roda":150,"nuca":-7,"osso":ERETO}|k)); from morte import MORTES
# --- morte: estilhaco com tom claro; olho fecha / brasa apaga depois da queda
_fag=morte.fagulhas; _efe=morte.efeitos; APAGA=("olho","brilho","branco","iris","pupila","brasa","luz")
def fagulhas(*a,**k):
    R=_fag(*a,**k)
    for z in R: me=z.o.data; t=me.attributes.new("tom","FLOAT","POINT"); t.data.foreach_set("value",[.62]*len(me.vertices))
    return R
def apaga(sol=()):
    for o in bpy.data.objects:
        if o.type=="MESH" and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(APAGA): o.hide_render=True
    for z in sol:
        if z.o.data.materials[0].name.startswith(APAGA): z.some=-1
def efeitos(s,g,arm,i):
    _efe(s,g,arm,i)
    if i>=7: apaga(s.sol)
morte.fagulhas=fagulhas; corpo3.efeitos=efeitos
