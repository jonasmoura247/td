"""oficina de cenario: pecas em lote (numpy) -> malhas com 'tom' e 'peca'; mesmos passes dos personagens (material, pintura, luz, normal, fundo)."""
import bpy, math, numpy as np, sys, os
rng=np.random.default_rng(7); A=lambda *v:np.array(v,float)
PPU=68; ESC=48.083; W,H=1920,1080                       # 1 unidade do chao = 48 px de lado; mesma camera dos personagens
def mundo(X,Y,z=0): s=(X-W/2)/ESC; d=(Y-H/2+z*58.89)/(ESC/2); return (s+d)/2,(s-d)/2
def tela(x,y,z=0): return W/2+(x+y)*ESC, H/2+(x-y)*ESC/2-z*58.89
PAL={}                                                    # nome -> (cores, (luz,pintura,brilho,aspereza,borda), textura (escala xyz, forca))
L={}; OID=[0]
def novo(): OID[0]+=1; return OID[0]
TROCA={}                                                  # troca de material enquanto se monta o castelo de cada raca
def add(mat,V,F,tom,oid=None,N=None,suave=False):
    mat=TROCA.get(mat,mat)
    V=np.asarray(V,np.float32).reshape(-1,3); n=len(V); d=L.setdefault((mat,N is not None,suave),dict(V=[],F=[],t=[],o=[],N=[],n=0))
    d["V"].append(V); d["F"].append([np.asarray(f,np.int32)+d["n"] for f in F]); d["t"].append(np.broadcast_to(np.asarray(tom,np.float32),(n,))); d["o"].append(np.broadcast_to(np.asarray(oid if oid is not None else novo(),np.float32),(n,))); d["n"]+=n
    if N is not None: d["N"].append(np.asarray(N,np.float32))
# ---------------- modelos
def _caixa():
    V=[];
    for sx in(-1,1):
        for sy in(-1,1):
            for sz in(-1,1):
                for k in range(3): V.append((sx,sy,sz,k))
    ix=lambda s,k:((s[0]>0)*4+(s[1]>0)*2+(s[2]>0))*3+k; Q=[];T=[]
    for k in range(3):
        a,b=[i for i in range(3) if i!=k]
        for s in(-1,1):
            q=[]
            for u,v in((-1,-1),(1,-1),(1,1),(-1,1)): p=[0,0,0]; p[k]=s;p[a]=u;p[b]=v; q.append(ix(p,k))
            Q.append(q if (s>0)==(k!=1) else q[::-1])
        for u in(-1,1):
            for v in(-1,1):
                p=[0,0,0]; p[a]=u;p[b]=v; p0=list(p);p1=list(p);p0[k]=-1;p1[k]=1; Q.append([ix(p0,a),ix(p1,a),ix(p1,b),ix(p0,b)])
    for i in range(8): T.append([i*3,i*3+1,i*3+2])
    return np.array(V,float),np.array(Q),np.array(T)
_CV,_CQ,_CT=_caixa()
def rotz(a): c,s=np.cos(a),np.sin(a); z=np.zeros_like(c); o=z+1; return np.stack([np.stack([c,-s,z],-1),np.stack([s,c,z],-1),np.stack([z,z,o],-1)],-2)
def blocos(mat,C,S,tom,ang=0.,b=.03,R=None,oid=None,treme=.0):
    """n pedras/tabuas chanfradas: centros, tamanhos, giro em z"""
    C=np.atleast_2d(np.asarray(C,float)); n=len(C); S=np.broadcast_to(np.asarray(S,float),(n,3)); tom=np.broadcast_to(np.asarray(tom,float),(n,)); ang=np.broadcast_to(np.asarray(ang,float),(n,)); R=rotz(ang) if R is None else np.broadcast_to(R,(n,3,3))
    sg=_CV[None,:,:3]; k=_CV[:,3].astype(int); bb=np.minimum(b,S.min(1)*.33)[:,None,None]; h=S[:,None]/2; corte=np.ones((1,24,3)); corte[0,np.arange(24),k]=0; P=sg*(h-bb*corte)
    if treme: P=P+np.repeat(rng.normal(0,treme,(n,8,3)),3,1)
    P=np.einsum("nij,nkj->nki",R,P)+C[:,None]; of=(np.arange(n)*24)[:,None,None]; o=np.repeat(np.arange(n)+novo(),24) if oid is None else oid; OID[0]+=n
    add(mat,P.reshape(-1,3),[(_CQ[None]+of).reshape(-1,4),(_CT[None]+of).reshape(-1,3)],np.repeat(tom,24)+np.tile(np.where(_CV[:,2]>0,.05,-.05),n),o)
def torno(mat,a,b,perfil,tom,n=10,oid=None,suave=True,giro=0.):
    a,b=A(*a),A(*b); e=b-a; e=e/np.linalg.norm(e); u=A(1,0,0) if abs(e[0])<.9 else A(0,1,0); u=u-e*(u@e); u/=np.linalg.norm(u); w=np.cross(e,u); g=np.arange(n)*2*np.pi/n+giro; V=[];T=[]
    for t,r in perfil: V.append(a+(b-a)*t+np.outer(np.cos(g)*r,u)+np.outer(np.sin(g)*r,w)); T.append(np.full(n,tom if np.isscalar(tom) else np.interp(t,[0,1],tom)))
    m=len(perfil); i,j=np.meshgrid(np.arange(m-1),np.arange(n),indexing="ij"); i,j=i.ravel(),j.ravel(); q=np.stack([i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j],-1); k=np.arange(1,n-1); c=(m-1)*n
    add(mat,np.concatenate(V),[q,np.stack([c+0*k,c+k,c+k+1],-1),np.stack([0*k,k+1,k],-1)],np.concatenate(T),oid,None,suave)
def bola(n,m=8):
    V=[(math.sin(math.pi*i/m)*math.cos(2*math.pi*j/n),math.sin(math.pi*i/m)*math.sin(2*math.pi*j/n),math.cos(math.pi*i/m)) for i in range(m+1) for j in range(n)]; i,j=[q.ravel() for q in np.meshgrid(np.arange(m),np.arange(n),indexing="ij")]
    return np.array(V),np.stack([i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n],-1)
_HS=rng.uniform(-1,1,(64,64,64))
def ruido(P,e=1.,s=0,oit=3):
    """ruido suave -1..1"""
    P=np.asarray(P,float)*e+17.3+s*5.71; r=0;am=1;tt=0
    for _ in range(oit):
        i=np.floor(P).astype(int); f=P-i; f=f*f*(3-2*f); v=0
        for dx in(0,1):
            for dy in(0,1):
                for dz in(0,1): v=v+_HS[(i[...,0]+dx)&63,(i[...,1]+dy)&63,(i[...,2]+dz)&63]*np.where(dx,f[...,0],1-f[...,0])*np.where(dy,f[...,1],1-f[...,1])*np.where(dz,f[...,2],1-f[...,2])
        r=r+v*am; tt+=am; am*=.5; P=P*2.03+3.1
    return r/tt*1.7
def rocha(c,r,mat="rocha",musgo=.55,oid=None,planos=11,s=None):
    """pedra lascada: esfera cortada por planos, topo com musgo"""
    s=int(rng.integers(999)) if s is None else s; g=np.random.default_rng(s); V,F=bola(26,16); D=g.normal(size=(planos,3)); D[:,2]=np.abs(D[:,2])*.8; D/=np.linalg.norm(D,axis=1,keepdims=True); d=g.uniform(.58,.86,planos); q=V@D.T; k=np.where(q>1e-3,d/np.maximum(q,1e-3),9).min(1); V=V*np.minimum(k,1)[:,None]; V=V*(1+.05*ruido(V,2.2,s))[:,None]
    P=V*np.asarray(r)+np.asarray(c); o=novo() if oid is None else oid; n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); n=n*np.sign((n*V[F].mean(1)).sum(1))[:,None]; cen=P[F].mean(1); topo=n[:,2]+.35*ruido(cen,2.6,s)>1-musgo*.55 if musgo else np.zeros(len(F),bool)
    for m,qs in((mat,F[~topo]),("musgo",F[topo])):
        if len(qs): u,i=np.unique(qs,return_inverse=True); add(m,P[u],[i.reshape(-1,4)],.5+.12*ruido(P[u],3,s)+.10*V[u,2],o)
def folhas(mat,C,Dr,comp,larg,tom,oid,N):
    """folhas em losango dobrado; N = normal da copa (luz em massa, nao folha a folha)"""
    n=len(C); D=Dr/np.linalg.norm(Dr,axis=1,keepdims=True); U=np.cross(D,rng.normal(size=(n,3))); U/=np.linalg.norm(U,axis=1,keepdims=True); K=np.cross(U,D); comp=np.broadcast_to(comp,(n,))[:,None]; larg=np.broadcast_to(larg,(n,))[:,None]
    P=np.stack([C,C+D*comp*.45+U*larg+K*larg*.35,C+D*comp-A(0,0,1)*comp*.18,C+D*comp*.45-U*larg+K*larg*.35],1); of=(np.arange(n)*4)[:,None]; t=np.stack([tom-.16,tom,tom+.10,tom-.03],1)
    add(mat,P.reshape(-1,3),[np.concatenate([np.array([[0,1,2]])+of,np.array([[0,2,3]])+of])],t.ravel(),np.repeat(np.broadcast_to(oid,(n,)),4),np.repeat(N,4,0),True)
def copa(c,r,mat,n=90,comp=.26,tom=.5,centro=None,oid=None):
    """um tufo da copa"""
    c=A(*c); r=A(*r) if np.ndim(r) else A(r,r,r*.82); k=np.arange(n); z=1-1.7*(k+.5)/n; a=k*2.39996+rng.uniform(0,.6,n); q=np.sqrt(np.maximum(0,1-z*z)); D=np.stack([q*np.cos(a),q*np.sin(a),z],-1); o=novo() if oid is None else oid
    V,F=bola(14,9); add(mat,V*r*.80+c,[F],.20+tom-.5+.16*V[:,2],o,V,True)
    Dr=D*[1,1,.55]+[0,0,-.38]+rng.normal(0,.20,(n,3)); folhas(mat,c+D*r*.78,Dr,comp*rng.uniform(.8,1.2,n),comp*.36,tom+.20*z+rng.uniform(-.08,.08,n),o,D*.8+[0,0,.2])
# ---------------- saida
def recorta(d,area,folga=420):
    """so as pecas que caem no pedaco da tela (com folga para a sombra); o chao, que e uma peca so, e cortado por face"""
    r=dict(V=[],F=[],t=[],o=[],N=[],n=0); n0=0; x0,y0,x1,y1=area; x0-=folga; y0-=folga; x1+=folga; y1+=folga
    for i,V in enumerate(d["V"]):
        n=len(V); X,Y=tela(V[:,0],V[:,1],V[:,2]); fs=[f-n0 for f in d["F"][i] if len(f)]; n0+=n
        if X.max()<x0 or X.min()>x1 or Y.max()<y0 or Y.min()>y1: continue
        q=slice(None)
        if n>50000: den=(X>x0)&(X<x1)&(Y>y0)&(Y<y1); fs=[f[den[f].any(1)] for f in fs]; q=np.zeros(n,bool); [q.__setitem__(f.ravel(),True) for f in fs]; nv=np.cumsum(q)-1; fs=[nv[f] for f in fs]
        if not sum(map(len,fs)): continue
        r["F"].append([f+r["n"] for f in fs]); r["V"].append(V[q]); r["n"]+=len(r["V"][-1]); [r[k].append(d[k][i][q]) for k in "to"]
        if d["N"]: r["N"].append(d["N"][i][q])
    return r
def monta(area=None):
    for (mat,cn,sv),d in L.items():
        if area: d=recorta(d,area)
        if not d["n"]: continue
        V=np.concatenate(d["V"]); fs=[f for F in d["F"] for f in F if len(f)]; me=bpy.data.meshes.new(mat); lt=np.concatenate([np.full(len(f),f.shape[1]) for f in fs]); ls=np.concatenate([[0],np.cumsum(lt)[:-1]]); li=np.concatenate([f.ravel() for f in fs])
        me.vertices.add(len(V)); me.vertices.foreach_set("co",V.ravel()); me.loops.add(len(li)); me.loops.foreach_set("vertex_index",li.astype(np.int32)); me.polygons.add(len(lt)); me.polygons.foreach_set("loop_start",ls.astype(np.int32)); me.polygons.foreach_set("loop_total",lt.astype(np.int32)); me.update(calc_edges=True)
        me.polygons.foreach_set("use_smooth",[sv]*len(lt))
        for k,nm in(("t","tom"),("o","peca")): a=me.attributes.new(nm,"FLOAT","POINT"); a.data.foreach_set("value",np.concatenate(d[k]).astype(np.float32))
        if cn: N=np.concatenate(d["N"]); N=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6); me.normals_split_custom_set_from_vertices(N.tolist())
        me.materials.append(material(mat)); o=bpy.data.objects.new(mat,me); bpy.context.scene.collection.objects.link(o)
    print("PECAS",OID[0],"vertices",sum(d["n"] for d in L.values()),flush=True)
def material(nome):
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    _,_,(esc,forca)=PAL[nome]; m=bpy.data.materials.new(nome); m.use_nodes=True; t=m.node_tree; N=t.nodes; N.clear(); K=t.links.new; out=N.new("ShaderNodeOutputMaterial"); e=N.new("ShaderNodeEmission"); c=N.new("ShaderNodeCombineColor"); K(c.outputs[0],e.inputs[0]); K(e.outputs[0],out.inputs[0]); c.inputs[0].default_value=list(PAL).index(nome)+1
    a=N.new("ShaderNodeAttribute"); a.attribute_name="tom"; g=N.new("ShaderNodeNewGeometry"); mp=N.new("ShaderNodeVectorMath"); mp.operation="MULTIPLY"; mp.inputs[1].default_value=esc; K(g.outputs["Position"],mp.inputs[0]); nz=N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=1; nz.inputs["Detail"].default_value=3; K(mp.outputs[0],nz.inputs["Vector"])
    ma=N.new("ShaderNodeMath"); ma.operation="MULTIPLY_ADD"; ma.inputs[1].default_value=forca*2; K(nz.outputs[0],ma.inputs[0]); sb=N.new("ShaderNodeMath"); sb.operation="SUBTRACT"; sb.inputs[1].default_value=forca; K(a.outputs["Fac"],sb.inputs[0]); K(sb.outputs[0],ma.inputs[2])
    ao=N.new("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value=.55; ao.samples=8; am=N.new("ShaderNodeMath"); am.operation="MULTIPLY_ADD"; am.inputs[1].default_value=.34; am.inputs[2].default_value=-.30; K(ao.outputs["AO"],am.inputs[0]); s2=N.new("ShaderNodeMath"); K(ma.outputs[0],s2.inputs[0]); K(am.outputs[0],s2.inputs[1]); mx=N.new("ShaderNodeMath"); mx.operation="MAXIMUM"; mx.inputs[1].default_value=0; K(s2.outputs[0],mx.inputs[0]); K(mx.outputs[0],c.inputs[1])
    d=N.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value=(1,1,1,1); s=N.new("ShaderNodeShaderToRGB"); K(d.outputs[0],s.inputs[0]); K(s.outputs[0],c.inputs[2]); return m
def passe_b():
    m=bpy.data.materials.new("b"); m.use_nodes=True; t=m.node_tree; N=t.nodes; N.clear(); K=t.links.new; out=N.new("ShaderNodeOutputMaterial"); e=N.new("ShaderNodeEmission"); K(e.outputs[0],out.inputs[0]); cb=N.new("ShaderNodeCombineXYZ"); g=N.new("ShaderNodeNewGeometry"); vt=N.new("ShaderNodeVectorTransform"); vt.vector_type="NORMAL"; vt.convert_from="WORLD"; vt.convert_to="CAMERA"; K(g.outputs["Normal"],vt.inputs[0]); sp=N.new("ShaderNodeSeparateXYZ"); K(vt.outputs[0],sp.inputs[0])
    for i in(0,1): q=N.new("ShaderNodeMath"); q.inputs[1].default_value=2; K(sp.outputs[i],q.inputs[0]); K(q.outputs[0],cb.inputs[i])
    z=N.new("ShaderNodeCameraData"); dv=N.new("ShaderNodeMath"); dv.operation="SUBTRACT"; dv.inputs[1].default_value=30; K(z.outputs["View Z Depth"],dv.inputs[0]); K(dv.outputs[0],cb.inputs[2]); K(cb.outputs[0],e.inputs[0]); return m
def passe_c():
    m=bpy.data.materials.new("c"); m.use_nodes=True; t=m.node_tree; N=t.nodes; N.clear(); K=t.links.new; out=N.new("ShaderNodeOutputMaterial"); e=N.new("ShaderNodeEmission"); K(e.outputs[0],out.inputs[0]); p=N.new("ShaderNodeAttribute"); p.attribute_name="peca"; ro=N.new("ShaderNodeMath"); ro.operation="ROUND"; fl=N.new("ShaderNodeMath"); fl.operation="MODULO"; fl.inputs[1].default_value=997; K(p.outputs["Fac"],ro.inputs[0]); K(ro.outputs[0],fl.inputs[0]); K(fl.outputs[0],e.inputs[0]); return m
def foto(saida,K_=3,area=None):
    from mathutils import Vector
    s=bpy.context.scene; r=s.render; r.engine="BLENDER_EEVEE"; r.film_transparent=True; s.view_settings.view_transform="Raw"; r.resolution_x,r.resolution_y,r.resolution_percentage=W*K_,H*K_,100; r.filter_size=.01; f=r.image_settings; f.file_format="OPEN_EXR"; f.color_mode="RGBA"; f.color_depth="32"; f.exr_codec="NONE"
    dr=Vector((math.sqrt(.375),-math.sqrt(.375),.5)); cam=bpy.data.cameras.new("c"); cam.type="ORTHO"; cam.ortho_scale=W/PPU; cam.clip_end=200; co=bpy.data.objects.new("c",cam); s.collection.objects.link(co); s.camera=co; co.rotation_euler=dr.to_track_quat("Z","Y").to_euler(); co.location=dr*70
    sol=bpy.data.lights.new("sol","SUN"); sol.energy=2.35; sol.angle=.02; so=bpy.data.objects.new("sol",sol); s.collection.objects.link(so); so.rotation_euler=Vector((-.30,-.72,.95)).to_track_quat("Z","Y").to_euler()
    s.world=bpy.data.worlds.new("w"); s.world.use_nodes=True; bg=s.world.node_tree.nodes["Background"]; bg.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value=.24
    if area:                                                 # leva a camera ate o pedaco (recortar longe do centro estraga a sombra do sol)
        x0,y0,x1,y1=area; r.resolution_x,r.resolution_y=(x1-x0)*K_,(y1-y0)*K_; cam.ortho_scale=max(x1-x0,y1-y0)/PPU; q=co.rotation_euler.to_matrix(); co.location+=(q@Vector(((x0+x1-W)/2,(H-y0-y1)/2,0)))/PPU
    vl=bpy.context.view_layer; mb=passe_b(); mc=passe_c()
    for nome,mt,am in(("a",None,8),("b",mb,1),("c",mc,1)): vl.material_override=mt; s.eevee.taa_render_samples=am; r.filepath=saida+"_"+nome+".exr"; bpy.ops.render.render(write_still=True); print("passe",nome,flush=True)
    import json; json.dump([[n,*v[:2]] for n,v in PAL.items()],open(saida+".json","w"))
    for nome in "abc":
        im=bpy.data.images.load(saida+"_"+nome+".exr"); im.colorspace_settings.name="Non-Color"; w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); np.save(saida+"_"+nome+".npy",a.reshape(h,w,4)[::-1]); bpy.data.images.remove(im); os.remove(saida+"_"+nome+".exr")
