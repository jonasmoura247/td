"""recursos das mortes: apoiar no chao, desmontar em pedacos, soltar particulas; e as coreografias (12 quadros, 0,1 s cada)"""
import numpy as np
from base3 import *
G_=9.8
def vivos(g): return [o for o in g.children_recursive if o.type=="MESH" and not o.hide_render and not o.get("solto")]
def assenta(g,inc,rola,al):
    """altura para o corpo girado encostar no chao (ignora a arma e 1% dos vertices)"""
    g.location=(0,0,0); g.rotation_euler=(math.radians(inc),math.radians(rola),0); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); Z=[]
    for o in vivos(g):
        e=o.evaluated_get(dg); me=e.data; a=np.empty(len(me.vertices)*3); me.vertices.foreach_get("co",a); M=np.array(e.matrix_world); z=a.reshape(-1,3)@M[2,:3]+M[2,3]; ar={v.index for v in o.vertex_groups if v.name=="arma"}
        if ar: z=z[[not any(q.group in ar for q in v.groups) for v in o.data.vertices]] if len(o.data.vertices)==len(z) else z
        Z.append(z)
    return al-float(np.percentile(np.concatenate(Z),1))
class Solto:
    """peca rigida com gravidade, quique e atrito"""
    def __init__(s,g,o,c,v,w,atraso=0,grav=1.,quica=.32,arrasto=0,achata=0,some=9): s.o,s.c,s.v,s.w,s.a,s.gr,s.q,s.ar,s.ac,s.some=o,V(c),V(v),V(w),atraso,grav,quica,arrasto,achata,some; o["solto"]=1; o.parent=g; o.matrix_parent_inverse=Matrix(); o.rotation_mode="QUATERNION"; s.P=[v.co.copy() for v in o.data.vertices][::max(1,len(o.data.vertices)//60)]
    def poe(s,t):
        t-=s.a; s.o.hide_render=t<0 and s.a>0 and s.ar>0 or t>s.some; p,v,w,R=s.c.copy(),s.v.copy(),s.w.copy(),Quaternion(); dt=.01; k=1.
        for _ in range(max(0,int(round(t/dt)))):
            v.z-=G_*s.gr*dt; v*=1-s.ar*dt; p+=v*dt
            if w.length>.01: R=Quaternion(w.normalized(),w.length*dt)@R
            b=min((R@q).z for q in s.P)*k
            if p.z+b<0: p.z=-b; v.z=-v.z*s.q if v.z<-.6 else 0; v.x*=.90; v.y*=.90; w*=.86
            if s.ac: k=max(s.ac,k-1.9*dt)
        s.o.location=p; s.o.rotation_quaternion=R; s.o.scale=(1+(1-k)*.35,1+(1-k)*.35,k)
def desmonta(g,arm,grupo,fis,semente=5):
    """congela a pose atual, separa a malha por osso dominante (grupo(osso)->nome da peca ou None) e devolve as pecas soltas"""
    random.seed(semente); g.location=(0,0,0); g.rotation_euler=(0,0,0); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); S=[]
    for o in vivos(g):
        N=[v.name for v in o.vertex_groups]; e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e); me.transform(e.matrix_world); PC=[]
        for v in o.data.vertices: q=max(v.groups,key=lambda x:x.weight,default=None); PC.append(grupo(N[q.group]) if q else None)
        for n in sorted({x for x in PC if x}):
            m2=me.copy(); b=bmesh.new(); b.from_mesh(m2); b.verts.ensure_lookup_table(); bmesh.ops.delete(b,geom=[f for f in b.faces if PC[f.verts[0].index]!=n],context="FACES"); bmesh.ops.delete(b,geom=[v for v in b.verts if not v.link_faces],context="VERTS")
            if b.verts:
                b.to_mesh(m2); S.append((n,m2))
            b.free()
    C={}
    for n,m in S: C.setdefault(n,[]).extend(v.co.copy() for v in m.vertices)
    C={n:(V([min(p[i] for p in P) for i in range(3)])+V([max(p[i] for p in P) for i in range(3)]))/2 for n,P in C.items()}; F={n:fis(n,C[n]) for n in C}; R=[]
    for n,m in S: m.transform(Matrix.Translation(-C[n])); o=bpy.data.objects.new("p_"+n,m); bpy.context.scene.collection.objects.link(o); R.append(Solto(g,o,C[n],**F[n]))
    for n in C:                                                # partes da mesma peca batem no chao juntas
        q=[r for r in R if r.o.name.startswith("p_"+n)]; P=[p for r in q for p in r.P]
        for r in q: r.P=P
    return R
def arranca(O,osso):
    """apaga da malha viva a parte presa a esse osso (ela ja virou peca solta)"""
    for o in O:
        N=[v.name for v in o.vertex_groups]; X={v.index for v in o.data.vertices if v.groups and N[max(v.groups,key=lambda q:q.weight).group]==osso}; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b,geom=[f for f in b.faces if f.verts[0].index in X],context="FACES"); bmesh.ops.delete(b,geom=[v for v in b.verts if not v.link_faces],context="VERTS"); b.to_mesh(o.data); b.free()
fx=lambda c: bpy.data.materials.get("fx_"+c) or tinta("fx_"+c,[c],0,liso=True)     # sem contorno no pixel.py
def fagulhas(g,mats,n,t0,z,r,vel,tam=.05,sobe=1.,grav=1.,arrasto=.6,dur=9,fino=.25,centro=(0,0),semente=9):
    random.seed(semente); R=[]
    for i in range(n):
        a=random.uniform(0,6.283); k=tam*random.uniform(.7,1.4); me=bpy.data.meshes.new("f"); me.from_pydata([(0,-k*1.7,0),(k,0,0),(0,k*1.7,0),(-k,0,0),(0,0,k*fino*2),(0,0,-k*fino*2)],[],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5)]); me.materials.append(mats[i%len(mats)]); me.attributes.new("repouso","FLOAT_VECTOR","POINT")
        o=bpy.data.objects.new("fag",me); bpy.context.scene.collection.objects.link(o); o.hide_render=True; q=random.uniform(.3,1)*r; R.append(Solto(g,o,(centro[0]+math.cos(a)*q,centro[1]+math.sin(a)*q,random.uniform(*z)),(math.cos(a)*vel*random.uniform(.4,1.2),math.sin(a)*vel*random.uniform(.4,1.2),sobe*random.uniform(.5,1.3)),[random.uniform(-9,9) for _ in range(3)],t0+random.uniform(0,.12),grav,.2,arrasto,0,dur*random.uniform(.7,1.2)))
    return R
# ---- coreografias: lista de 12 quadros por criatura
def K(a,f,**k): return dict(a=a,f=f,mor=1,chao=k.pop("al",0),bal=.3)|k
hum=lambda *n:[K(*x[:2],**x[2]) for x in n]
def cx(g,p=("Head",)): return lambda b: "cab" if b.startswith(("Head","cab")) else None
def membro(b):
    if b.startswith(("capa","rabo","cab")): return "Head" if b.startswith("cab") else "pelvis"
    for a,n in(("Head","Head"),("neck","spine"),("clav","upperarm"),("spine_03","spine"),("spine_02","spine"),("spine_01","pelvis"),("pelvis","pelvis"),("root","pelvis"),("arma","arma")):
        if b.startswith(a): return n+(b[-2:] if a=="clav" else "")
    L=b[-2:] if b[-2:] in("_l","_r") else ""
    for a,n in(("upperarm","upperarm"),("lowerarm","lowerarm"),("hand","lowerarm"),("thigh","thigh"),("calf","calf"),("foot","calf"),("ball","calf")):
        if b.startswith(a): return n+L
    return "lowerarm"+L                                         # dedos
U=random.uniform
def f_golem(n,c):
    d={"upper":.0,"lower":.0,"arma":0,"spine":.14,"Head":.24,"pelvi":.22,"thigh":.26,"calf_":.30}.get(n[:5],.1); s=1 if c.x>0 else -1
    return dict(v=(s*U(.5,1.1) if abs(c.x)>.08 else U(-.4,.4),U(-.9,.5) if n!="Head" else -1.5,U(-.2,.5)),w=(U(-3,3),U(-3,3),U(-2,2)),atraso=d,quica=.18)
def f_osso(n,c):
    s=1 if c.x>0 else -1
    if n=="Head": return dict(v=(.25,-1.1,2.0),w=(9,0,1),quica=.5)
    return dict(v=(s*U(.25,.8) if abs(c.x)>.06 else U(-.35,.35),U(-.6,.6),U(.6,2.0)),w=(U(-10,10),U(-10,10),U(-8,8)),quica=.42)
def f_palha(n,c):
    if n=="Head": return dict(v=(0,-.25,.9),w=(0,0,.6),grav=.75,quica=.15)
    s=1 if c.x>0 else -1
    return dict(v=(s*U(.2,.5) if abs(c.x)>.1 else 0,U(-.3,.3),0),w=(U(-1,1),s*2.2 if "arm" in n else 0,0),grav=.8,quica=0,achata=.42 if n in("spine","pelvis") else .6)
MORTES=dict(
 orc=lambda:hum(("Hit_Chest",3,dict(pi=-6)),("Hit_Chest",5,dict(pi=-9)),("Hit_Chest",7,dict(pi=2)),("Crouch_Fwd_Loop",0,{}),("Crouch_Fwd_Loop",7,{}),("Crouch_Fwd_Loop",7,dict(pi=3)),("Crouch_Fwd_Loop",7,dict(pi=12)),("Crouch_Fwd_Loop",7,dict(pi=38,av=.1)),("Swim_Fwd_Loop",5,dict(pi=12,av=.35)),("Swim_Fwd_Loop",7,dict(pi=-5,av=.4,al=.03)),("Swim_Fwd_Loop",8,dict(av=.4)),("Swim_Fwd_Loop",8,dict(av=.4))),
 ogro=lambda:hum(*[(a_,f,dict(pi=p,av=a,al=z)) for a_,f,p,a,z in(("Hit_Chest",4,3,0,0),("Hit_Chest",6,-5,0,0),("Idle_Loop",0,4,.0,0),("Idle_Loop",5,-4,.05,0),("Idle_Loop",10,-10,.12,0),("Idle_Loop",10,-20,.22,0),("Idle_Loop",10,-36,.4,0),("Idle_Loop",10,-60,.65,0),("Death01",30,0,-.0,0),("Death01",28,-6,-.0,.10),("Death01",34,0,-.0,0),("Death01",50,0,-.0,0))]),
 minotauro=lambda:hum(("Sprint_Loop",7,dict(av=-0.72,pi=8)),("Sprint_Loop",14,dict(av=-0.47,pi=12)),("Sprint_Loop",0,dict(av=-0.22,pi=20)),("OverhandThrow",12,dict(av=0.00,pi=14)),("Shield_Dash",2,dict(av=0.18,pi=22)),("Shield_Dash",2,dict(av=0.33,pi=32)),("Swim_Fwd_Loop",24,dict(av=0.48,pi=22)),("Swim_Fwd_Loop",25,dict(av=0.60,pi=16)),("Swim_Fwd_Loop",28,dict(av=0.68,pi=8)),("Swim_Fwd_Loop",12,dict(av=0.73,pi=2)),("Swim_Fwd_Loop",12,dict(av=0.74)),("Swim_Fwd_Loop",12,dict(av=0.74))),
 golem=lambda:hum(("Hit_Chest",3,dict(pi=-3)),("Hit_Chest",5,dict(rola=3)))+[K("Hit_Chest",5,t=.1*i+.05) for i in range(10)],
 espantalho=lambda:hum(("Hit_Chest",3,dict(pi=-5)),("Hit_Head",5,dict(pi=4,rola=5)))+[K("Hit_Head",5,t=.1*i+.05) for i in range(10)],
 esqueleto=lambda:hum(("Hit_Chest",3,dict(pi=-6)))+[K("Hit_Chest",5,t=.1*i+.02) for i in range(11)],
 zumbi=lambda:[K("Zombie_Walk_Fwd_Loop",0,pi=-6),K("Zombie_Walk_Fwd_Loop",2,t=.05)]+[K(a,f,t=.1*i+.15,**k) for i,(a,f,k) in enumerate((("Zombie_Walk_Fwd_Loop",5,dict(av=.05)),("Zombie_Walk_Fwd_Loop",9,dict(av=.1)),("Zombie_Walk_Fwd_Loop",14,dict(av=.15,rola=4)),("Zombie_Walk_Fwd_Loop",18,dict(av=.18,rola=-7)),("Zombie_Idle_Loop",4,dict(av=.18,pi=-8)),("Zombie_Idle_Loop",6,dict(av=.15,pi=8)),("Zombie_Idle_Loop",8,dict(av=.05,pi=36)),("Swim_Fwd_Loop",5,dict(av=.0,pi=6)),("Swim_Fwd_Loop",9,dict(av=.0,al=.05)),("Swim_Fwd_Loop",11,dict(av=.0))))],
 amazona=lambda:hum(("Hit_Chest",4,dict(pi=-5)),("Hit_Chest",7,dict(mira=-40)),("Crouch_Fwd_Loop",0,dict(mira=-80)),("Crouch_Fwd_Loop",7,dict(mira=-86)),("Crouch_Fwd_Loop",7,dict(mira=-86,pi=5)),("Crouch_Fwd_Loop",7,dict(mira=-86,pi=8)),("Crouch_Fwd_Loop",7,dict(mira=-82,pi=8,rola=6)),("Crouch_Fwd_Loop",8,dict(rola=24,mira=-60)),("Crouch_Fwd_Loop",8,dict(rola=58,mira=-20)),*[("Swim_Fwd_Loop",0,dict(rola=r,ya=0,al=z,mira=0)) for r,z in((70,0),(80,.03),(76,0))]),
 pirata=lambda:hum(("Hit_Chest",4,dict(pi=-5)),("Hit_Chest",6,dict(ya=60,rola=6)),("Hit_Chest",5,dict(ya=150,rola=-8,pi=-4)),("Hit_Chest",4,dict(ya=250,rola=9)),("Hit_Chest",5,dict(ya=335,rola=-9,pi=-6)),("Roll",22,dict(ya=360,pi=-10)),("Roll",19,dict(ya=360,av=-.1)),("Roll",17,dict(ya=360,av=-.2)),("Roll",16,dict(ya=360,av=-.2)),("Death01",25,dict(ya=360,av=.4)),("Death01",30,dict(ya=360,av=.4)),("Death01",34,dict(ya=360,av=.4))),
 chefe=lambda:hum(("Hit_Knockback",2,dict(av=0.22,al=.05)),("Hit_Knockback",5,dict(av=0.28,al=.35,pi=-14)),("Hit_Knockback",7,dict(av=0.30,al=.55,pi=-32)),("Hit_Knockback",8,dict(av=0.15,al=.50,pi=-52)),("Hit_Knockback",8,dict(av=0.00,al=.25,pi=-72)),("Death01",30,dict(av=0.35)),("Death01",28,dict(av=0.20,al=.14,pi=-8)),("Death01",30,dict(av=0.10,al=.10)),("Death01",32,dict(av=0.02)),("Death01",40,dict(av=-0.02)),("Death01",48,dict(av=-0.04)),("Death01",57,dict(av=-0.04))),
 tigre=lambda:hum(("Hit_Chest",3,dict(pi=-8)),("Crouch_Fwd_Loop",14,{}),("NinjaJump_Start",4,dict(al=.35,pi=-14)),("NinjaJump_Start",8,dict(al=.60,pi=-22,ya=60,rola=-15)),("NinjaJump_Start",10,dict(al=.62,pi=-10,ya=150,rola=-30)),("NinjaJump_Start",10,dict(al=.40,ya=230,pi=20,rola=-40)),*[("Swim_Fwd_Loop",f,dict(ya=300,rola=r,al=z)) for f,r,z in((18,-60,.05),(21,-95,0),(23,-80,.06),(24,-88,0),(24,-86,0),(24,-86,0))]),
 rato=lambda:hum(("Hit_Chest",4,dict(pi=-8)),("NinjaJump_Start",4,dict(al=.30,pi=-45,av=.1)),("Crouch_Fwd_Loop",14,dict(al=.55,pi=-130)),("Crouch_Fwd_Loop",14,dict(al=.62,pi=-215)),("Crouch_Fwd_Loop",14,dict(al=.45,pi=-300)),("Crouch_Fwd_Loop",14,dict(al=.12,pi=-400)),("Roll",16,dict(av=.0)),("Roll",15,dict(al=.05)),("Roll",17,{}),("Roll",15.3,{}),("Roll",16.6,{}),("Roll",16,{})),
 harpia=lambda:hum(("Jump_Loop",0,dict(al=.55,asa=55,pi=-14,mira=-30)),*[("Jump_Loop",0,dict(al=z,asa=a,asb=b,pi=p,ya=y,rola=r,solta=1)) for z,a,b,p,y,r in((.66,62,30,4,60,14),(.62,66,24,18,140,20),(.52,70,14,30,230,22),(.40,72,8,40,320,20),(.26,74,0,50,400,14),(.10,74,-6,60,460,8))],("Swim_Fwd_Loop",10,dict(asa=26,ya=480,solta=1,av=0,pi=12)),("Swim_Fwd_Loop",12,dict(asa=4,asb=12,ya=480,solta=1,al=.05)),("Swim_Fwd_Loop",13,dict(asa=-4,asb=0,ya=480,solta=1)),("Swim_Fwd_Loop",13,dict(asa=-8,asb=-2,ya=480,solta=1)),("Swim_Fwd_Loop",13,dict(asa=-8,asb=-2,ya=480,solta=1))),
 fada=lambda:hum(*[("Jump_Loop",i*5,dict(al=.42+.07*i,ya=i*i*22,asa=20+30*(i%2),pi=-6,esc=e,solta=i>1)) for i,e in enumerate((1,1,.96,.86,.68,.42,.001,.001,.001,.001,.001,.001))]))
for n,L in MORTES.items():
    def f(L=L):
        r=L(); [k.setdefault("t",.1*i) for i,k in enumerate(r)]; assert len(r)==12,len(r); return r
    MORTES[n]=f
def efeitos(s,g,arm,i):
    """chamado no quadro i (0..11) da morte, ja com a pose posta; cria na hora certa e move tudo o que esta solto"""
    n=s.n; m=lambda x:bpy.data.materials.get(x) or s.M[s.m(x)]; some=lambda:[setattr(o,"hide_render",True) for o in vivos(g)]
    if not hasattr(s,"sol"): s.sol=[]; s.ini=None
    if s.ini is None:
        if n=="golem" and i>=2: s.sol+=desmonta(g,arm,membro,f_golem); some(); s.sol+=fagulhas(g,[m("rocha"),m("rocha2")],16,0,(.6,1.7),.35,1.1,.055,.8,1,.1,fino=.7); s.ini=1
        if n=="espantalho" and i>=2: s.sol+=desmonta(g,arm,membro,f_palha); some(); s.sol+=fagulhas(g,[fx("ecc85c"),fx("c49434"),fx("fff0a0")],34,0,(.5,1.7),.18,1.3,.050,1.9,.35,1.6,fino=.12); s.ini=1
        if n=="esqueleto" and i>=1: s.sol+=desmonta(g,arm,membro,f_osso); some(); s.ini=1
        if n=="zumbi" and i>=1: s.sol+=desmonta(g,arm,cx(g),lambda a,c:dict(v=(-.45,-1.1,2.2),w=(7,2,0),quica=.45)); arranca(vivos(g),"Head"); s.ini=1
        if n=="harpia": s.sol+=fagulhas(g,[fx("48c8b0"),fx("208c8c"),fx("a0f0dc")],20,.1,(1.0,1.9),.3,.9,.060,.6,.30,1.5,fino=.08); s.ini=1
        if n=="fada": s.sol+=fagulhas(g,[fx("a8f060"),fx("ffb0e8"),fx("b8ecff"),fx("fff4b0")],46,.45,(1.3,1.9),.12,1.7,.060,1.3,.45,1.3,fino=.10); s.ini=1
        if n=="ogro": s.sol+=fagulhas(g,[m("terra")],18,.80,(.02,.10),.7,1.3,.06,1.7,1,.2,.5,fino=.6,centro=(0,-.2)); s.ini=1
        if n=="minotauro": s.sol+=fagulhas(g,[m("terra")],16,.42,(.02,.12),.3,1.2,.06,1.9,1,.2,.6,fino=.6,centro=(0,-.6)); s.ini=1
